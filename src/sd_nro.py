"""SD-NRO v2.1: 5D State-Dependent Nonlinear RO with 6-Month WP Preconditioning Memory.

Augmented physical state z = [T_E (1 K), T_C (1 K), h_E (10 m), h_W (10 m),
                              tau_x (1e-2 N/m^2), m_W (10 m)]
where m_W obeys the strictly linear preconditioning memory ODE (zero extra free params):
  dm_W / dt = (h_W - m_W) / TAU_M,   TAU_M = 6.0 months.

Replacing instantaneous h_W with m_W in phi_nl(m_W) and mu_eff(T_E, T_C, m_W)
eliminates the pi/2 recharge-discharge phase dead-zone while preserving the exact
conditional-Gaussian structure for u_2 = [h_E, h_W, m_W]^T in Step 4 IMM GM-CGNS.
"""
from __future__ import annotations
import math
import numpy as np
from numba import njit

OMEGA_A = 2.0 * math.pi / 12.0
TAU_M = 6.0     # Fixed physical preconditioning lag (months); zero extra DOF
KH_GATE = 3.0   # smooth gate steepness for m_W (10 m units)
KC_GATE = 3.0   # smooth gate steepness for T_C (1 K units)
KT_GATE = 3.0   # smooth gate steepness for tau_x (1e-2 N/m^2 units)
KW_GATE = 2.0   # smooth gate steepness for WWB noise
TC_WWB = 0.0    # WWB onset threshold in T_C (K)

PARAM_NAMES = (
    # Eq 1 (T_E): 0..6
    "d_E0", "d_Ec", "d_Es", "gamma_E0", "gamma_Ec", "gamma_Es", "beta_E",
    # Eq 2 (T_C): 7..13
    "d_C0", "d_Cc", "d_Cs", "gamma_C", "gamma_CE", "beta_C", "alpha_CE",
    # Eq 3-4 (h_E, h_W): 14..18  (alpha_W0 = mean recharge > delta_E)
    "r_E", "r_W", "delta_E", "alpha_W0", "kappa",
    # Eq 5 (tau_x): 19..25
    "d_tau", "mu_10", "mu_1c", "mu_1s", "mu_20", "mu_2c", "mu_2s",
    # Diffusion (5D physical state): 26..32
    "sigma_E", "sigma_C", "sigma_hE", "sigma_hW", "sigma_tau0", "sigma_tau1", "sigma_tau2",
    # Core 6 Nonlinear & Decoupling params: 33..38 (mW_crit replaces instantaneous hW_crit)
    "c_E", "phi_min", "delta_phi", "mu_dec", "mW_crit", "eta_alpha",
)
IDX = {name: i for i, name in enumerate(PARAM_NAMES)}
NL_INDICES = np.array([33, 34, 35, 36, 37, 38], dtype=np.int64)


def default_params() -> np.ndarray:
    """Physically grounded monthly-scale initial guess in O(1) scaled units."""
    p = np.zeros(len(PARAM_NAMES), dtype=np.float64)
    p[0:7] = [0.22, 0.06, -0.04, 0.18, 0.05, 0.03, 0.22]
    p[7:14] = [0.20, 0.04, -0.02, 0.06, 0.04, 0.18, 0.08]
    p[14:19] = [0.06, 0.06, 0.28, 0.70, 0.14]
    p[19:26] = [1.40, 0.65, 0.08, -0.05, 0.75, 0.08, 0.05]
    p[26:33] = [0.28, 0.20, 0.28, 0.24, 0.55, 0.25, 0.15]
    p[33:39] = [0.04, 0.015, 0.045, 0.45, 0.55, 0.60]
    return p


def project_m2_static(p: np.ndarray) -> np.ndarray:
    """Exact nested reduction of SD-NRO v2.1 to M2 (static coupling, symmetric recharge)."""
    q = p.copy()
    q[35] = 0.0   # delta_phi = 0 -> phi_nl(m_W) == phi_min
    q[36] = 0.0   # mu_dec = 0 -> no m_W decoupling
    q[38] = 1.0   # eta_alpha = 1 -> alpha_W+ == alpha_W- == alpha_W0
    return q


def compute_mW_causal(hW: np.ndarray, tau_m: float = TAU_M, m0: float = 0.0) -> np.ndarray:
    """Exact causal piecewise-linear solution of dm_W/dt = (h_W - m_W) / tau_m.

    Uses only hW[:k+1] to produce mW[k] (strictly zero future leakage).
    Start from 1980-01 (60-month warmup -> exp(-10) = 4.5e-5 initial memory by 1985-01).
    """
    h = np.asarray(hW, dtype=np.float64)
    n = h.shape[0]
    out = np.empty(n, dtype=np.float64)
    lam = 1.0 / float(tau_m)
    a = math.exp(-lam)
    w1 = 1.0 - (1.0 - a) / lam
    w0 = (1.0 - a) - w1
    m = float(m0) if not np.isfinite(h[0]) else float(h[0])
    out[0] = m
    for k in range(1, n):
        hk = h[k]
        hprev = h[k - 1]
        if np.isfinite(hk) and np.isfinite(hprev):
            m = a * m + w0 * hprev + w1 * hk
        elif np.isfinite(hk):
            m = a * m + (1.0 - a) * hk
        else:
            m = a * m
        out[k] = m
    return out


@njit(cache=True)
def _sigmoid(z: float, k: float) -> float:
    kz = k * z
    if kz >= 0.0:
        return 1.0 / (1.0 + math.exp(-kz))
    ez = math.exp(kz)
    return ez / (1.0 + ez)


@njit(cache=True)
def _softplus(z: float, k: float) -> float:
    kz = k * z
    if kz >= 0.0:
        return z + math.log1p(math.exp(-kz)) / k
    return math.log1p(math.exp(kz)) / k


@njit(cache=True)
def _recharge_bounds(delta_E: float, alpha_W0: float, eta_alpha: float):
    """Orthogonal parameterization enforcing alpha_W+ >= alpha_W- > delta_E > 0."""
    u = alpha_W0 - delta_E
    if u < 1e-4:
        u = 1e-4
    eta = eta_alpha
    if eta < 0.02:
        eta = 0.02
    elif eta > 1.0:
        eta = 1.0
    a_plus = delta_E + 2.0 * u / (1.0 + eta)
    a_minus = delta_E + 2.0 * eta * u / (1.0 + eta)
    return a_plus, a_minus


@njit(cache=True)
def drift_and_jac(z: np.ndarray, t: float, p: np.ndarray):
    """Return 6D drift vector f(z,t) and exact 6x6 Jacobian df/dz."""
    TE, TC, hE, hW, tx, mW = z[0], z[1], z[2], z[3], z[4], z[5]
    c = math.cos(OMEGA_A * t)
    s = math.sin(OMEGA_A * t)

    dE = p[0] + p[1] * c + p[2] * s
    if dE < 0.02:
        dE = 0.02
    gE = p[3] + p[4] * c + p[5] * s
    beta_E = p[6]

    dC = p[7] + p[8] * c + p[9] * s
    if dC < 0.02:
        dC = 0.02
    gC, gCE, beta_C, aCE = p[10], p[11], p[12], p[13]

    rE, rW, delta_E, alpha_W0, kappa = p[14], p[15], p[16], p[17], p[18]
    d_tau = p[19]
    mu1 = p[20] + p[21] * c + p[22] * s
    mu2 = p[23] + p[24] * c + p[25] * s

    c_E, phi_min, d_phi, mu_dec, mW_crit, eta_alpha = (
        p[33], p[34], p[35], p[36], p[37], p[38]
    )

    s_m = _sigmoid(mW - mW_crit, KH_GATE)
    p_m = _softplus(mW - mW_crit, KH_GATE)
    s_c = _sigmoid(TC, KC_GATE)
    p_c = _softplus(TC, KC_GATE)
    s_t = _sigmoid(tx, KT_GATE)

    phi_nl = phi_min + d_phi * (1.0 - s_m)
    a_plus, a_minus = _recharge_bounds(delta_E, alpha_W0, eta_alpha)
    aW = a_minus + (a_plus - a_minus) * s_t
    inv_tm = 1.0 / TAU_M

    f = np.empty(6, dtype=np.float64)
    f[0] = -dE * TE + gE * hE + beta_E * tx + c_E * TE * TE - phi_nl * TE * TE * TE
    f[1] = -dC * TC + gC * hW + gCE * hE + beta_C * tx + aCE * (TE - TC)
    f[2] = -rE * hE + delta_E * tx + kappa * (hW - hE)
    f[3] = -rW * hW - aW * tx - kappa * (hW - hE)
    f[4] = -d_tau * tx + mu1 * TE + mu2 * TC - mu_dec * p_m * p_c
    f[5] = inv_tm * (hW - mW)

    J = np.zeros((6, 6), dtype=np.float64)
    J[0, 0] = -dE + 2.0 * c_E * TE - 3.0 * phi_nl * TE * TE
    J[0, 2] = gE
    J[0, 4] = beta_E
    J[0, 5] = d_phi * KH_GATE * s_m * (1.0 - s_m) * TE * TE * TE

    J[1, 0] = aCE
    J[1, 1] = -dC - aCE
    J[1, 2] = gCE
    J[1, 3] = gC
    J[1, 4] = beta_C

    J[2, 2] = -rE - kappa
    J[2, 3] = kappa
    J[2, 4] = delta_E

    J[3, 2] = kappa
    J[3, 3] = -rW - kappa
    J[3, 4] = -(aW + (a_plus - a_minus) * KT_GATE * s_t * (1.0 - s_t) * tx)

    J[4, 0] = mu1
    J[4, 1] = mu2 - mu_dec * p_m * s_c
    J[4, 4] = -d_tau
    J[4, 5] = -mu_dec * s_m * p_c

    J[5, 3] = inv_tm
    J[5, 5] = -inv_tm
    return f, J


@njit(cache=True)
def diffusion_diag(z: np.ndarray, p: np.ndarray) -> np.ndarray:
    """5D state-dependent diffusion depending ONLY on observable (T_E, T_C); sigma_mW == 0."""
    sig = np.empty(5, dtype=np.float64)
    sig[0] = p[26]
    sig[1] = p[27]
    sig[2] = p[28]
    sig[3] = p[29]
    sig[4] = p[30] + p[31] * _softplus(z[1] - TC_WWB, KW_GATE) + p[32] * _softplus(z[0], KW_GATE)
    return sig


@njit(cache=True)
def _integrate_chunk(z0: np.ndarray, t0: float, n_sub: int, noise: np.ndarray,
                     p: np.ndarray, record: bool, monthly_mean: bool):
    """Strong order-1.0 Euler-Maruyama (Milstein == 0). Non-mutating; midpoint season."""
    dt = 1.0 / n_sub
    sq_dt = math.sqrt(dt)
    n_steps = noise.shape[0]
    n_save = (n_steps // n_sub) if record else 0
    out = np.empty((n_save, 6), dtype=np.float64)
    z = z0.copy()
    acc = np.zeros(6, dtype=np.float64)
    k_out = 0
    for step in range(n_steps):
        t_mid = t0 + (step + 0.5) * dt
        f, _ = drift_and_jac(z, t_mid, p)
        sig = diffusion_diag(z, p)
        for i in range(6):
            prev = z[i]
            zi = prev + f[i] * dt + (sig[i] * sq_dt * noise[step, i] if i < 5 else 0.0)
            if zi > 25.0 or zi < -25.0 or math.isnan(zi) or math.isinf(zi):
                if record:
                    out[k_out:, :] = np.nan
                return out, z, False
            z[i] = zi
            if record and monthly_mean:
                acc[i] += 0.5 * (prev + zi)
        if record and (step + 1) % n_sub == 0:
            if monthly_mean:
                inv_n = 1.0 / n_sub
                for i in range(6):
                    out[k_out, i] = acc[i] * inv_n
                    acc[i] = 0.0
            else:
                for i in range(6):
                    out[k_out, i] = z[i]
            k_out += 1
    return out, z, True


def simulate_monthly(p: np.ndarray, n_months: int, seed: int = 20261201,
                     x0: np.ndarray | None = None, t0: float = 0.0,
                     burnin_months: int = 120, n_sub: int = 20,
                     monthly_mean: bool = True, return_mW: bool = False) -> tuple[np.ndarray, bool]:
    """Chunked Euler-Maruyama simulation.
    - monthly_mean=True (default for Exp 1 climate stats): out[k] is monthly average over [t0+k, t0+k+1).
    - monthly_mean=False (point snapshots for Twin/forecast): out[k] is point state at t0+k.
    """
    assert n_months >= 1 and burnin_months >= 0 and n_sub >= 1
    rng = np.random.default_rng(seed)
    z = np.zeros(6, dtype=np.float64)
    if x0 is not None:
        arr = np.asarray(x0, dtype=np.float64)
        z[:arr.shape[0]] = arr
        if arr.shape[0] == 5:
            z[5] = arr[3]
    chunk_m = 600

    # Burn-in lands strictly at t == t0
    t_cur = float(t0) - float(burnin_months)
    rem = burnin_months
    while rem > 0:
        cm = min(chunk_m, rem)
        _, z, ok = _integrate_chunk(z, t_cur, n_sub, rng.standard_normal((cm * n_sub, 5)), p, False, False)
        if not ok:
            cols = 6 if return_mW else 5
            return np.full((n_months, cols), np.nan), False
        t_cur += cm
        rem -= cm

    out_all = np.empty((n_months, 6), dtype=np.float64)
    if monthly_mean:
        pos, rem = 0, n_months
    else:
        out_all[0, :] = z
        pos, rem = 1, n_months - 1
    t_cur = float(t0)
    while rem > 0:
        cm = min(chunk_m, rem)
        chunk, z, ok = _integrate_chunk(
            z, t_cur, n_sub, rng.standard_normal((cm * n_sub, 5)), p, True, monthly_mean
        )
        if not ok:
            cols = 6 if return_mW else 5
            return np.full((n_months, cols), np.nan), False
        out_all[pos:pos + cm, :] = chunk
        pos += cm
        t_cur += cm
        rem -= cm
    return (out_all if return_mW else out_all[:, :5]), True


@njit(cache=True)
def _chol5_nll(P: np.ndarray, r: np.ndarray) -> float:
    L = np.zeros((5, 5), dtype=np.float64)
    for i in range(5):
        for j in range(i + 1):
            s = P[i, j]
            for k in range(j):
                s -= L[i, k] * L[j, k]
            if i == j:
                if s <= 1e-12 or math.isnan(s) or math.isinf(s):
                    return 1e9
                L[i, j] = math.sqrt(s)
            else:
                L[i, j] = s / L[j, j]
    y = np.empty(5, dtype=np.float64)
    quad = 0.0
    logdet = 0.0
    for i in range(5):
        s = r[i]
        for k in range(i):
            s -= L[i, k] * y[k]
        y[i] = s / L[i, i]
        quad += y[i] * y[i]
        logdet += 2.0 * math.log(L[i, i])
    if math.isnan(quad) or math.isinf(quad):
        return 1e9
    return 0.5 * (5.0 * math.log(2.0 * math.pi) + logdet + quad)


@njit(cache=True)
def monthly_transition_nll(X5: np.ndarray, mW: np.ndarray, t_months: np.ndarray,
                           valid_step: np.ndarray, p: np.ndarray, n_sub: int = 20) -> float:
    """6D internal propagation with exact 5D physical observation Gaussian NLL."""
    dt = 1.0 / n_sub
    total = 0.0
    I6 = np.eye(6, dtype=np.float64)
    n_trans = X5.shape[0] - 1
    m = np.empty(6, dtype=np.float64)
    for k in range(n_trans):
        if not valid_step[k]:
            continue
        if abs((t_months[k + 1] - t_months[k]) - 1.0) > 1e-5:
            continue
        if math.isnan(mW[k]):
            return 1e12
        for i in range(5):
            if math.isnan(X5[k, i]) or math.isnan(X5[k + 1, i]):
                return 1e12
            m[i] = X5[k, i]
        m[5] = mW[k]
        P = np.zeros((6, 6), dtype=np.float64)
        for sub in range(n_sub):
            tc = t_months[k] + sub * dt
            f0, J = drift_and_jac(m, tc, p)
            sig = diffusion_diag(m, p)
            m_pred = m + f0 * dt
            f1, _ = drift_and_jac(m_pred, tc + dt, p)
            m = m + 0.5 * (f0 + f1) * dt
            for i in range(6):
                if m[i] > 25.0 or m[i] < -25.0 or math.isnan(m[i]) or math.isinf(m[i]):
                    return 1e12
            A = I6 + J * dt
            P = A @ P @ A.T
            for i in range(5):
                P[i, i] += sig[i] * sig[i] * dt
            P = 0.5 * (P + P.T)
        P5 = P[:5, :5].copy()
        for i in range(5):
            P5[i, i] += 1e-8
        nll = _chol5_nll(P5, X5[k + 1] - m[:5])
        if nll >= 1e8:
            return 1e12
        total += nll
    return total


def self_test() -> dict:
    """Verify 6x6 Jacobian, conservation, causal m_W zero-leakage, and 1000-yr stability."""
    p = default_params()
    z = np.array([1.2, 0.7, -0.5, -0.4, 0.4, 1.1], dtype=np.float64)
    f0, J_ana = drift_and_jac(z, 3.5, p)
    J_fd = np.zeros((6, 6))
    eps = 1e-6
    for j in range(6):
        zp, zm = z.copy(), z.copy()
        zp[j] += eps
        zm[j] -= eps
        fp, _ = drift_and_jac(zp, 3.5, p)
        fm, _ = drift_and_jac(zm, 3.5, p)
        J_fd[:, j] = (fp - fm) / (2.0 * eps)
    jac_err = float(np.max(np.abs(J_ana - J_fd)))
    assert jac_err < 1e-6, f"6x6 Jacobian mismatch: {jac_err}"

    p2 = p.copy()
    p2[18] *= 2.5
    f_alt, _ = drift_and_jac(z, 3.5, p2)
    cons_err = abs((f0[2] + f0[3]) - (f_alt[2] + f_alt[3]))
    assert cons_err < 1e-12, f"Kappa conservation violated: {cons_err}"

    # Verify causal mW constant preservation & zero future leakage
    h_test = np.sin(np.linspace(0.0, 20.0, 120))
    m_base = compute_mW_causal(h_test)
    h_pert = h_test.copy()
    h_pert[80:] += 100.0
    m_pert = compute_mW_causal(h_pert)
    leak_err = float(np.max(np.abs(m_base[:80] - m_pert[:80])))
    assert leak_err == 0.0, f"mW future leakage: {leak_err}"
    assert np.max(np.abs(compute_mW_causal(np.full(50, 2.5)) - 2.5)) < 1e-12

    sim_m, ok_m = simulate_monthly(p, 12000, seed=42, burnin_months=120, monthly_mean=True)
    sim_p, ok_p = simulate_monthly(p, 240, seed=42, burnin_months=120, monthly_mean=False, return_mW=True)
    assert ok_m and ok_p and np.all(np.isfinite(sim_m)) and np.all(np.isfinite(sim_p))
    t_arr = np.arange(240, dtype=np.float64)
    nll_chk = monthly_transition_nll(sim_p[:, :5], sim_p[:, 5], t_arr, np.ones(239, dtype=np.bool_), p)
    assert np.isfinite(nll_chk) and nll_chk < 1e6
    return {
        "jac_max_err": jac_err, "kappa_cons_err": cons_err, "mW_leak_err": leak_err,
        "sim_1000yr_TE_std": float(np.std(sim_m[:, 0])),
        "sim_1000yr_tau_std": float(np.std(sim_m[:, 4])),
        "nll_240m_check": float(nll_chk),
    }


if __name__ == "__main__":
    print("SD-NRO v2.1 self_test PASS:", self_test())
"""Orthogonal Step 3 baselines: M1 (2D seasonal linear RO) & M3 (1D Zebiak-Cane).
M2 (5D static nonlinear RO) is an exact nested restriction in src/sd_nro.py.

Time convention: t = 0.0 -> Jan (t % 12 == 0). All simulate_*_monthly return
sim[k] strictly at physical time t0 + k (k = 0..n_months-1).
"""
from __future__ import annotations
import math
import numpy as np
from numba import njit
from scipy.optimize import minimize

OMEGA_A = 2.0 * math.pi / 12.0


# ===================== M1: 2D Seasonal Linear RO =====================
# State: y = [T_E (1 K), h_basin = 0.5*(h_W + h_E) (10 m)]
# Params (10): [a11_0, a11_c, a11_s, a12_0, a12_c, a12_s, a21, a22, sig_T, sig_h]
# Note: diagonal process noise (Cov(dW_T, dW_h) = 0) as minimal 2D RO baseline.
@njit(cache=True)
def m1_monthly_nll(Y: np.ndarray, t_months: np.ndarray,
                   valid_step: np.ndarray, p: np.ndarray, n_sub: int = 20) -> float:
    dt = 1.0 / n_sub
    total = 0.0
    sT2, sh2 = p[8] * p[8], p[9] * p[9]
    if p[8] <= 1e-4 or p[9] <= 1e-4 or p[6] <= 0.0 or p[7] <= 0.0:
        return 1e12
    n_trans = Y.shape[0] - 1
    for k in range(n_trans):
        if not valid_step[k]:
            continue
        if abs((t_months[k + 1] - t_months[k]) - 1.0) > 1e-5:
            continue
        m0, m1 = Y[k, 0], Y[k, 1]
        y1_0, y1_1 = Y[k + 1, 0], Y[k + 1, 1]
        if (math.isnan(m0) or math.isnan(m1) or math.isnan(y1_0) or math.isnan(y1_1)):
            return 1e12
        p00, p01, p11 = 0.0, 0.0, 0.0
        for sub in range(n_sub):
            tc0 = t_months[k] + sub * dt
            tc1 = tc0 + dt
            t_mid = tc0 + 0.5 * dt
            # Heun (RK2) mean propagation
            c0, s0 = math.cos(OMEGA_A * tc0), math.sin(OMEGA_A * tc0)
            a11_0 = p[0] + p[1] * c0 + p[2] * s0
            a12_0 = p[3] + p[4] * c0 + p[5] * s0
            f0_0 = a11_0 * m0 + a12_0 * m1
            f1_0 = -p[6] * m0 - p[7] * m1
            mp0, mp1 = m0 + f0_0 * dt, m1 + f1_0 * dt

            c1, s1 = math.cos(OMEGA_A * tc1), math.sin(OMEGA_A * tc1)
            a11_1 = p[0] + p[1] * c1 + p[2] * s1
            a12_1 = p[3] + p[4] * c1 + p[5] * s1
            f0_1 = a11_1 * mp0 + a12_1 * mp1
            f1_1 = -p[6] * mp0 - p[7] * mp1
            m0 += 0.5 * (f0_0 + f0_1) * dt
            m1 += 0.5 * (f1_0 + f1_1) * dt

            # Midpoint covariance step
            cm, sm = math.cos(OMEGA_A * t_mid), math.sin(OMEGA_A * t_mid)
            a11 = p[0] + p[1] * cm + p[2] * sm
            a12 = p[3] + p[4] * cm + p[5] * sm
            F00, F01 = 1.0 + a11 * dt, a12 * dt
            F10, F11 = -p[6] * dt, 1.0 - p[7] * dt
            n00 = F00 * (F00 * p00 + F01 * p01) + F01 * (F00 * p01 + F01 * p11) + sT2 * dt
            n01 = F00 * (F10 * p00 + F11 * p01) + F01 * (F10 * p01 + F11 * p11)
            n11 = F10 * (F10 * p00 + F11 * p01) + F11 * (F10 * p01 + F11 * p11) + sh2 * dt
            p00, p01, p11 = n00, n01, n11
        p00 += 1e-8
        p11 += 1e-8
        det = p00 * p11 - p01 * p01
        if det <= 1e-12 or math.isnan(det) or math.isinf(det):
            return 1e12
        r0, r1 = y1_0 - m0, y1_1 - m1
        quad = (p11 * r0 * r0 - 2.0 * p01 * r0 * r1 + p00 * r1 * r1) / det
        if math.isnan(quad) or math.isinf(quad):
            return 1e12
        total += 0.5 * (2.0 * math.log(2.0 * math.pi) + math.log(det) + quad)
    return total


def fit_m1_ro(Y: np.ndarray, t_months: np.ndarray, valid_step: np.ndarray,
              n_sub: int = 20) -> dict:
    n_trans = Y.shape[0] - 1
    vs = np.asarray(valid_step[:n_trans], dtype=np.bool_).copy()
    dt_ok = np.abs(np.diff(t_months) - 1.0) <= 1e-5
    fin_ok = np.all(np.isfinite(Y[:-1]), axis=1) & np.all(np.isfinite(Y[1:]), axis=1)
    vs &= dt_ok & fin_ok

    starts = [
        np.array([-0.15, 0.05, -0.05, 0.20, 0.04, 0.04, 0.12, 0.08, 0.35, 0.30]),
        np.array([-0.25, 0.02, -0.02, 0.14, 0.02, 0.02, 0.08, 0.05, 0.28, 0.25]),
        np.array([-0.08, 0.08, -0.08, 0.28, 0.06, 0.06, 0.18, 0.12, 0.42, 0.35]),
    ]
    bounds = [(-1.5, 0.5), (-0.8, 0.8), (-0.8, 0.8), (0.01, 1.5), (-0.8, 0.8),
              (-0.8, 0.8), (0.005, 1.5), (0.005, 1.5), (0.02, 2.0), (0.02, 2.0)]
    best = None
    for p0 in starts:
        res = minimize(lambda p: m1_monthly_nll(Y, t_months, vs, p, n_sub), p0,
                       method="L-BFGS-B", bounds=bounds)
        if best is None or res.fun < best.fun:
            best = res
    n_obs = int(np.sum(vs))
    nll = float(best.fun)
    k_par = len(starts[0])
    return {"params": best.x, "nll": nll, "n_transitions": n_obs, "k_params": k_par,
            "aic_2d": 2.0 * k_par + 2.0 * nll,
            "bic_2d": k_par * math.log(max(n_obs, 1)) + 2.0 * nll,
            "success": bool(best.success)}


@njit(cache=True)
def _sim_m1_chunk(y0: np.ndarray, t0: float, n_sub: int, noise: np.ndarray,
                  p: np.ndarray, record: bool):
    dt = 1.0 / n_sub
    sq_dt = math.sqrt(dt)
    n_steps = noise.shape[0]
    out = np.empty(((n_steps // n_sub) if record else 0, 2), dtype=np.float64)
    y0_, y1_ = y0[0], y0[1]
    k = 0
    for step in range(n_steps):
        t_mid = t0 + (step + 0.5) * dt
        c, s = math.cos(OMEGA_A * t_mid), math.sin(OMEGA_A * t_mid)
        a11 = p[0] + p[1] * c + p[2] * s
        a12 = p[3] + p[4] * c + p[5] * s
        dy0 = (a11 * y0_ + a12 * y1_) * dt + p[8] * sq_dt * noise[step, 0]
        dy1 = (-p[6] * y0_ - p[7] * y1_) * dt + p[9] * sq_dt * noise[step, 1]
        y0_ += dy0
        y1_ += dy1
        if (abs(y0_) > 25.0 or abs(y1_) > 25.0
                or math.isnan(y0_) or math.isnan(y1_)
                or math.isinf(y0_) or math.isinf(y1_)):
            if record:
                out[k:, :] = np.nan
            return out, np.array([y0_, y1_]), False
        if record and (step + 1) % n_sub == 0:
            out[k, 0], out[k, 1] = y0_, y1_
            k += 1
    return out, np.array([y0_, y1_]), True


def simulate_m1_monthly(p: np.ndarray, n_months: int, seed: int = 20261202,
                        y0: np.ndarray | None = None, t0: float = 0.0,
                        burnin_months: int = 120, n_sub: int = 20) -> tuple[np.ndarray, bool]:
    assert n_months >= 1 and burnin_months >= 0 and n_sub >= 1
    rng = np.random.default_rng(seed)
    y = np.zeros(2, dtype=np.float64) if y0 is None else np.asarray(y0, dtype=np.float64).copy()
    t_cur = float(t0) - float(burnin_months)
    rem = burnin_months
    while rem > 0:
        cm = min(600, rem)
        _, y, ok = _sim_m1_chunk(y, t_cur, n_sub, rng.standard_normal((cm * n_sub, 2)), p, False)
        if not ok:
            return np.full((n_months, 2), np.nan), False
        t_cur += cm
        rem -= cm
    out_all = np.empty((n_months, 2), dtype=np.float64)
    out_all[0, :] = y
    t_cur, pos, rem = float(t0), 1, n_months - 1
    while rem > 0:
        cm = min(600, rem)
        chunk, y, ok = _sim_m1_chunk(y, t_cur, n_sub, rng.standard_normal((cm * n_sub, 2)), p, True)
        if not ok:
            return np.full((n_months, 2), np.nan), False
        out_all[pos:pos + cm, :] = chunk
        pos += cm
        t_cur += cm
        rem -= cm
    return out_all, True


# ============== M3: 1D Equatorial Zebiak-Cane (ZC) Benchmark ==============
# Domain: 120E -> 80W (160 deg), xi in [0, 1], Nx = 33 (5 deg uniform grid)
# Wave advection: cubic Semi-Lagrangian (O(dx^3), minimal numerical dissipation).
def build_zc_grid(nx: int = 33):
    xi = np.linspace(0.0, 1.0, nx)
    lon = 120.0 + 160.0 * xi  # exact 120E .. 280E (80W)
    dx = 1.0 / (nx - 1)
    # Matsuno-Gill Green's function with midpoint jump at d==0 and trapezoidal endpoints
    G = np.zeros((nx, nx), dtype=np.float64)
    for i in range(nx):
        for j in range(nx):
            w_trap = 0.5 if (j == 0 or j == nx - 1) else 1.0
            d = xi[j] - xi[i]
            if d > 0.0:
                val = math.exp(-d / 0.28)
            elif d < 0.0:
                val = -0.30 * math.exp(d / 0.45)
            else:
                val = 0.5 * (1.0 - 0.30)
            G[i, j] = val * dx * w_trap
    h_bar = 16.5 - 12.0 * xi
    w_prof = 0.15 + 0.85 / (1.0 + np.exp(-8.0 * (xi - 0.50)))
    beta_u = 0.25 * (np.sin(np.pi * xi) ** 1.5)  # vanishes at western & eastern coasts
    m_TE = (lon >= 210.0) & (lon <= 270.0)  # Nino 3: 150W-90W
    m_TC = (lon >= 160.0) & (lon <= 210.0)  # Nino 4: 160E-150W
    m_hW = (lon >= 120.0) & (lon <= 205.0)  # West box: 120E-155W
    m_hE = (lon >= 205.0) & (lon <= 280.0)  # East box: 155W-80W
    m_tx = (lon >= 140.0) & (lon <= 220.0)  # Wind core: 140E-140W
    return xi, dx, G, h_bar, w_prof, beta_u, m_TE, m_TC, m_hE, m_hW, m_tx


def default_zc_params() -> np.ndarray:
    """[mu_zc, alpha_T, gamma_w, b_K, b_R, sig_wind, A_sub, b_sub, h0_sub].
    h0_sub=10.5 > h_bar(Nino3)~7.5 yields positive skewness (El Nino > La Nina).
    """
    return np.array([4.2, 0.24, 0.36, 1.00, 1.0 / 3.0, 0.95, 4.0, 0.25, 10.5], dtype=np.float64)


@njit(cache=True)
def _sl_advect_east(q: np.ndarray, s: float, inflow: float, out: np.ndarray):
    """Cubic Lagrange Semi-Lagrangian eastward advection for s = c_K * dt / dx in (0, 1)."""
    nx = q.shape[0]
    out[0] = inflow
    v0 = 0.5 * s * (s + 1.0)
    v1 = 1.0 - s * s
    v2 = -0.5 * s * (1.0 - s)
    out[1] = v0 * q[0] + v1 * q[1] + v2 * q[2]
    wm2 = s * (s * s - 1.0) / 6.0
    wm1 = 0.5 * s * (s + 1.0) * (2.0 - s)
    w0 = 0.5 * (2.0 - s) * (1.0 - s * s)
    wp1 = -s * (1.0 - s) * (2.0 - s) / 6.0
    for i in range(2, nx - 1):
        out[i] = wm2 * q[i - 2] + wm1 * q[i - 1] + w0 * q[i] + wp1 * q[i + 1]
    u0 = -0.5 * s * (1.0 - s)
    u1 = s * (2.0 - s)
    u2 = 0.5 * (2.0 - s) * (1.0 - s)
    out[nx - 1] = u0 * q[nx - 3] + u1 * q[nx - 2] + u2 * q[nx - 1]


@njit(cache=True)
def _sl_advect_west(q: np.ndarray, s: float, inflow: float, out: np.ndarray):
    """Cubic Lagrange Semi-Lagrangian westward advection for s = c_R * dt / dx in (0, 1)."""
    nx = q.shape[0]
    out[nx - 1] = inflow
    v0 = 0.5 * s * (s + 1.0)
    v1 = 1.0 - s * s
    v2 = -0.5 * s * (1.0 - s)
    out[nx - 2] = v0 * q[nx - 1] + v1 * q[nx - 2] + v2 * q[nx - 3]
    wm2 = s * (s * s - 1.0) / 6.0
    wm1 = 0.5 * s * (s + 1.0) * (2.0 - s)
    w0 = 0.5 * (2.0 - s) * (1.0 - s * s)
    wp1 = -s * (1.0 - s) * (2.0 - s) / 6.0
    for i in range(1, nx - 2):
        out[i] = wm2 * q[i + 2] + wm1 * q[i + 1] + w0 * q[i] + wp1 * q[i - 1]
    u0 = -0.5 * s * (1.0 - s)
    u1 = s * (2.0 - s)
    u2 = 0.5 * (2.0 - s) * (1.0 - s)
    out[0] = u0 * q[2] + u1 * q[1] + u2 * q[0]


@njit(cache=True)
def _sim_zc_chunk(qK_in, qR_in, T_in, tau_in, t0, n_sub, G, h_bar, w_prof, beta_u,
                  m_TE, m_TC, m_hE, m_hW, m_tx, noise_w, p, record):
    nx = T_in.shape[0]
    dx = 1.0 / (nx - 1)
    dt = 1.0 / n_sub
    cfl_K = 0.36 * dt / dx
    cfl_R = 0.12 * dt / dx
    r_o, r_W, r_E, d_tau, nu_T = 0.045, 0.70, 0.50, 2.5, 0.003
    damp = math.exp(-r_o * dt)
    mu_zc, alpha_T, gamma_w, b_K, b_R, sig_w, A_sub, b_sub, h0 = (
        p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7], p[8]
    )
    sq_dt = math.sqrt(dt)
    n_steps = noise_w.shape[0]
    out = np.empty(((n_steps // n_sub) if record else 0, 5), dtype=np.float64)
    qK = qK_in.copy()
    qR = qR_in.copy()
    T = T_in.copy()
    tau = tau_in.copy()
    qK_n = np.empty(nx, dtype=np.float64)
    qR_n = np.empty(nx, dtype=np.float64)
    T_n = np.empty(nx, dtype=np.float64)
    k_out = 0
    for step in range(n_steps):
        t_mid = t0 + (step + 0.5) * dt
        seas = 1.0 + 0.30 * math.cos(OMEGA_A * (t_mid - 7.5))
        # 1. Cubic Semi-Lagrangian Kelvin & Rossby waves + exact damping + forcing
        _sl_advect_east(qK, cfl_K, r_W * qR[0], qK_n)
        _sl_advect_west(qR, cfl_R, r_E * qK[nx - 1], qR_n)
        for i in range(1, nx):
            qK_n[i] = damp * qK_n[i] + dt * b_K * tau[i]
        for i in range(0, nx - 1):
            qR_n[i] = damp * qR_n[i] - dt * b_R * tau[i]
        qK_n[0] = r_W * qR_n[0]
        qR_n[nx - 1] = r_E * qK_n[nx - 1]
        qK[:] = qK_n
        qR[:] = qR_n
        # 2. Asymmetric ZC tanh subsurface temp + SST update
        for i in range(nx):
            h_tot = qK[i] + qR[i]
            t_sub = A_sub * (
                math.tanh(b_sub * (h_bar[i] + h_tot - h0))
                - math.tanh(b_sub * (h_bar[i] - h0))
            )
            if i == 0:
                lap = (T[1] - T[0]) / (dx * dx)
            elif i == nx - 1:
                lap = (T[nx - 2] - T[nx - 1]) / (dx * dx)
            else:
                lap = (T[i + 1] - 2.0 * T[i] + T[i - 1]) / (dx * dx)
            w_eff = w_prof[i] * seas
            T_n[i] = T[i] + dt * (
                -alpha_T * T[i] + w_eff * gamma_w * (t_sub - T[i])
                + beta_u[i] * tau[i] + nu_T * lap
            )
            if (abs(T_n[i]) > 20.0 or abs(qK[i]) > 40.0 or abs(qR[i]) > 40.0
                    or math.isnan(T_n[i]) or math.isnan(qK[i]) or math.isnan(qR[i])):
                if record:
                    out[k_out:, :] = np.nan
                return out, qK, qR, T, tau, False
        T[:] = T_n
        # 3. Standard relaxation toward tau_eq = mu_zc * (G @ T) + stochastic wind
        tau_eq = mu_zc * (G @ T)
        w_n0, w_n1 = noise_w[step, 0], noise_w[step, 1]
        for i in range(nx):
            xi_i = i * dx
            w_pat = (math.exp(-((xi_i - 0.35) / 0.25) ** 2) * w_n0
                     + 0.5 * math.exp(-((xi_i - 0.65) / 0.25) ** 2) * w_n1)
            ti = tau[i] + dt * d_tau * (tau_eq[i] - tau[i]) + sig_w * sq_dt * w_pat
            if abs(ti) > 25.0 or math.isnan(ti) or math.isinf(ti):
                if record:
                    out[k_out:, :] = np.nan
                return out, qK, qR, T, tau, False
            tau[i] = ti
        if record and (step + 1) % n_sub == 0:
            h_all = qK + qR
            out[k_out, 0] = np.mean(T[m_TE])
            out[k_out, 1] = np.mean(T[m_TC])
            out[k_out, 2] = np.mean(h_all[m_hE])
            out[k_out, 3] = np.mean(h_all[m_hW])
            out[k_out, 4] = np.mean(tau[m_tx])
            k_out += 1
    return out, qK, qR, T, tau, True


def simulate_zc_monthly(p: np.ndarray, n_months: int, seed: int = 20261203,
                        t0: float = 0.0, burnin_months: int = 120,
                        n_sub: int = 20, nx: int = 33) -> tuple[np.ndarray, bool]:
    assert n_months >= 1 and burnin_months >= 0 and n_sub >= 1 and nx >= 9
    dx = 1.0 / (nx - 1)
    dt = 1.0 / n_sub
    assert 0.36 * dt / dx < 1.0, "Kelvin CFL >= 1"
    assert 0.12 * dt / dx < 1.0, "Rossby CFL >= 1"
    assert 0.003 * dt / (dx * dx) < 0.45, "Explicit thermal diffusion unstable"

    _, _, G, h_bar, w_prof, beta_u, m_TE, m_TC, m_hE, m_hW, m_tx = build_zc_grid(nx)
    rng = np.random.default_rng(seed)
    qK = np.zeros(nx, dtype=np.float64)
    qR = np.zeros(nx, dtype=np.float64)
    T = np.zeros(nx, dtype=np.float64)
    tau = np.zeros(nx, dtype=np.float64)

    t_cur = float(t0) - float(burnin_months)
    rem = burnin_months
    while rem > 0:
        cm = min(600, rem)
        _, qK, qR, T, tau, ok = _sim_zc_chunk(
            qK, qR, T, tau, t_cur, n_sub, G, h_bar, w_prof, beta_u,
            m_TE, m_TC, m_hE, m_hW, m_tx, rng.standard_normal((cm * n_sub, 2)), p, False
        )
        if not ok:
            return np.full((n_months, 5), np.nan), False
        t_cur += cm
        rem -= cm

    out_all = np.empty((n_months, 5), dtype=np.float64)
    h_all = qK + qR
    out_all[0, 0] = np.mean(T[m_TE])
    out_all[0, 1] = np.mean(T[m_TC])
    out_all[0, 2] = np.mean(h_all[m_hE])
    out_all[0, 3] = np.mean(h_all[m_hW])
    out_all[0, 4] = np.mean(tau[m_tx])

    t_cur, pos, rem = float(t0), 1, n_months - 1
    while rem > 0:
        cm = min(600, rem)
        chunk, qK, qR, T, tau, ok = _sim_zc_chunk(
            qK, qR, T, tau, t_cur, n_sub, G, h_bar, w_prof, beta_u,
            m_TE, m_TC, m_hE, m_hW, m_tx, rng.standard_normal((cm * n_sub, 2)), p, True
        )
        if not ok:
            return np.full((n_months, 5), np.nan), False
        out_all[pos:pos + cm, :] = chunk
        pos += cm
        t_cur += cm
        rem -= cm
    return out_all, True


if __name__ == "__main__":
    zc_out, ok = simulate_zc_monthly(default_zc_params(), 6000, seed=7)
    assert ok and np.all(np.isfinite(zc_out))
    te = zc_out[:, 0] - np.mean(zc_out[:, 0])
    skew_te = float(np.mean((te / np.std(te)) ** 3))
    print("M3 ZC self_test PASS: TE_std=%.3f K, TE_skew=%.3f, tau_std=%.3f (1e-2 N/m^2)" % (
        np.std(te), skew_te, np.std(zc_out[:, 4])))
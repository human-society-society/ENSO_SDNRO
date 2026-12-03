"""Step 3 标定内核 v2.2：纯月度 5D 转移似然两阶段 MAP、mW 预条件门控、界内 Laplace 协方差（SE<=先验 SD）、
孪生、零泄漏 LOEO-CV、joint u_alpha 诊断与 4 参数 M3 校准。"""
from __future__ import annotations

import numpy as np
from scipy.optimize import minimize

import baselines as B
import sd_nro as S
NL_NAMES = ("c_E", "phi_min", "delta_phi", "mu_dec", "mW_crit", "eta_alpha")
SUB5 = ("c_E", "phi_min", "delta_phi", "mu_dec", "eta_alpha")
NL_FREEZE = dict(zip(NL_NAMES, (0.0, 0.015, 0.0, 0.0, 0.90, 1.0)))
NL_BOUNDS = dict(zip(NL_NAMES, ((-0.15, 0.25), (0.003, 0.15), (0.0, 0.25), (0.0, 3.5), (-0.30, 1.50), (0.05, 1.0))))
NL_PRIOR = dict(zip(NL_NAMES, ((0.04, 0.15), (0.015, 0.03), (0.045, 0.08), (0.50, 1.50), (0.50, 0.80), (0.60, 0.35))))
PROFILE_GRID = (-0.20, 0.00, 0.25, 0.55, 0.90)
LOEO_WINDOWS = (("1997-01", "1998-12"), ("2015-01", "2016-12"), ("2020-01", "2022-12"), ("2023-01", "2024-12"))
B1 = [(0.05, 0.80), (-0.35, 0.35), (-0.35, 0.35), (0.02, 0.80), (-0.35, 0.35), (-0.35, 0.35), (0.0, 1.0),
      (0.05, 0.80), (-0.35, 0.35), (-0.35, 0.35), (-0.20, 0.60), (-0.20, 0.60), (0.0, 1.0), (0.0, 0.60),
      (0.01, 0.40), (0.01, 0.40), (0.05, 1.00), (0.05, 1.50), (0.02, 0.80), (0.40, 3.50), (0.0, 3.0),
      (-1.20, 1.20), (-1.20, 1.20), (0.0, 3.0), (-1.20, 1.20), (-1.20, 1.20)] + [(0.03, 1.50)] * 4 + [(0.05, 1.50), (0.0, 1.0), (0.0, 1.0)]
SEASON_IDX = (1, 2, 4, 5, 8, 9, 21, 22, 24, 25)
U_MEAN = S.default_params()[:33].copy()
U_MEAN[17] = S.default_params()[17] - S.default_params()[16]   # u_alpha = alpha_W0 - delta_E
U_SD = np.array([0.15 if i in SEASON_IDX else 1.0 for i in range(33)])


OPTS = lambda maxiter, maxfun=25000, ftol=1e-9: {"maxiter": maxiter, "maxfun": maxfun, "ftol": ftol, "gtol": 1e-8}  # noqa: E731


def _to_p(u):
    """重参数化还原 p[17] = delta_E + u_alpha，代数保证 alpha_W0 >= delta_E + 0.05。"""
    p = np.zeros(39, dtype=np.float64)
    p[:33] = u
    p[17] = u[16] + u[17]
    p[33:] = [NL_FREEZE[n] for n in NL_NAMES]
    return p


def _ridge(u):
    """温和物理岭惩罚：O(1) 单位下 1 SD 尺度，仅抑制漂移、不主导似然。"""
    r = (u - U_MEAN) / U_SD
    return 0.5 * float(r @ r)


def _full(skel33, th):
    p = np.zeros(39, dtype=np.float64)
    p[:33], p[33:] = skel33, th
    return p


def _obj_stage1(u, X, mW, t_m, vs):
    """纯月度 5D 转移似然 + 岭惩罚；日尺度高频资料不参与月度有效模型标定。"""
    nll = S.monthly_transition_nll(X, mW, t_m, vs, _to_p(u), 20)
    return 1e12 if nll >= 1e11 else nll + _ridge(u)


def fit_stage1_linear(X, mW, t_m, vs, n_starts=3, seed=20261201, maxiter=400):
    """Stage 1：锁定线性季节骨架与扩散幅值（非线性通道冻结），多起点 L-BFGS-B 取最优。"""
    X, mW = np.ascontiguousarray(X, np.float64), np.ascontiguousarray(mW, np.float64)
    rng, lo, hi = np.random.default_rng(seed), np.array([b[0] for b in B1]), np.array([b[1] for b in B1])
    starts = [U_MEAN.copy()]
    for _ in range(n_starts - 1):
        u = np.clip(U_MEAN * (1.0 + rng.uniform(-0.30, 0.30, 33)), lo + 1e-5, hi - 1e-5)
        u[list(SEASON_IDX)] = rng.uniform(-0.08, 0.08, len(SEASON_IDX))
        starts.append(u)
    best, trace = None, []
    for k, u0 in enumerate(starts):
        res = minimize(_obj_stage1, u0, args=(X, mW, t_m, vs), method="L-BFGS-B",
                       bounds=B1, options=OPTS(maxiter))
        jac = getattr(res, "jac", None)
        trace.append({"start": k, "obj": float(res.fun), "nit": int(res.nit), "nfev": int(res.nfev),
                      "success": bool(res.success), "msg": str(res.message)[:70],
                      "grad_inf": float(np.max(np.abs(jac))) if jac is not None else None})
        if best is None or res.fun < best.fun:
            best = res
    p, jb = _to_p(best.x), getattr(best, "jac", None)
    return {"u": best.x, "params": p, "skeleton": p[:33].copy(), "starts": trace, "maxiter": maxiter,
            "nll_monthly": float(S.monthly_transition_nll(X, mW, t_m, vs, p, 20)),
            "obj_total": float(_obj_stage1(best.x, X, mW, t_m, vs)), "ridge": float(_ridge(best.x)),
            "success": bool(best.success), "nit": int(best.nit), "nfev": int(best.nfev),
            "n_transitions": int(np.sum(vs)),
            "grad_inf": float(np.max(np.abs(jb))) if jb is not None else None}


def _mk_stage2(free, skel33, fixed=None):
    idx = [NL_NAMES.index(n) for n in free]
    base = np.array([NL_FREEZE[n] for n in NL_NAMES], dtype=np.float64)
    for n, v in (fixed or {}).items():
        base[NL_NAMES.index(n)] = v

    def obj(z, X, mW, t_m, vs):
        th = base.copy(); th[idx] = z
        nll = S.monthly_transition_nll(X, mW, t_m, vs, _full(skel33, th), 20)
        if nll >= 1e11:
            return 1e12
        for n, zi in zip(free, z):  # 弱信息物理高斯先验（数据似然主导后验）
            mu, sd = NL_PRIOR[n]
            nll += 0.5 * ((zi - mu) / sd) ** 2
        return nll

    return obj, base, idx


def laplace_cov(obj, z, bounds, prior_sd=None, h=1e-3):
    """Consistent in-bounds numerical Hessian -> PSD posterior covariance Sigma.

    - Strictly never evaluates outside `bounds`.
    - Uses uniform same-side second differences for boundary-active coordinates
      so diagonal and off-diagonal terms are evaluated on a consistent stencil.
    - Guarantees posterior variance cannot exceed prior variance due to stencil noise.
    """
    z = np.asarray(z, dtype=np.float64)
    n = z.size
    lo = np.array([b[0] for b in bounds], dtype=np.float64)
    hi = np.array([b[1] for b in bounds], dtype=np.float64)
    s = np.maximum(h * np.abs(z), 5e-4 * (hi - lo))
    s = np.minimum(s, 0.20 * (hi - lo))

    at_lo = (z - lo) < 1.5 * s
    at_hi = (hi - z) < 1.5 * s
    at_b = at_lo | at_hi
    # Direction d[i] in {+1, -1} strictly pointing into the feasible box
    d = np.where(at_hi, -1.0, 1.0)

    f0 = float(obj(z))
    H = np.zeros((n, n), dtype=np.float64)

    # Diagonal second derivatives (strictly in-bounds)
    f_plus = np.empty(n, dtype=np.float64)
    for i in range(n):
        ei = np.zeros(n); ei[i] = d[i] * s[i]
        if not at_b[i]:
            fp = float(obj(z + ei))
            fm = float(obj(z - ei))
            f_plus[i] = fp
            H[i, i] = (fp - 2.0 * f0 + fm) / (s[i] * s[i])
        else:
            fp1 = float(obj(z + ei))
            fp2 = float(obj(z + 2.0 * ei))
            f_plus[i] = fp1
            H[i, i] = (fp2 - 2.0 * fp1 + f0) / (s[i] * s[i])

    # Off-diagonal mixed partials (strictly in-bounds, sign-consistent)
    for i in range(n):
        ei = np.zeros(n); ei[i] = d[i] * s[i]
        for j in range(i + 1, n):
            ej = np.zeros(n); ej[j] = d[j] * s[j]
            if (not at_b[i]) and (not at_b[j]):
                # Both interior: standard 4-point central difference (d[i]=d[j]=+1)
                hij = (float(obj(z + ei + ej)) - float(obj(z + ei - ej))
                       - float(obj(z - ei + ej)) + float(obj(z - ei - ej))) / (4.0 * s[i] * s[j])
            else:
                # At least one boundary-active: strictly in-bounds 1-sided mixed difference
                fij = float(obj(z + ei + ej))
                hij = (fij - f_plus[i] - f_plus[j] + f0) / (d[i] * s[i] * d[j] * s[j])
            H[i, j] = H[j, i] = hij

    H = 0.5 * (H + H.T)
    # Regularize negative/noisy boundary curvature toward prior precision floor if needed
    if prior_sd is not None:
        P_prior = np.diag(1.0 / (np.asarray(prior_sd, dtype=np.float64) ** 2))
        H_data = H - P_prior
        wd, Vd = np.linalg.eigh(0.5 * (H_data + H_data.T))
        H_psd = Vd @ np.diag(np.maximum(wd, 0.0)) @ Vd.T + P_prior
    else:
        H_psd = H

    w, V = np.linalg.eigh(0.5 * (H_psd + H_psd.T))
    wc = np.clip(w, 1e-6, None)
    Sg = V @ np.diag(1.0 / wc) @ V.T
    Sigma = 0.5 * (Sg + Sg.T)
    se = np.sqrt(np.diag(Sigma))
    corr = Sigma / np.outer(se, se)
    return {
        "Sigma": Sigma, "se": se, "corr": corr, "hess_eig": w,
        "raw_hess_min_eig": float(np.min(np.linalg.eigvalsh(H))),
        "at_bound": at_b.tolist(),
        "min_eig": float(np.min(w)), "min_eig_Sigma": float(1.0 / np.max(wc)),
        "max_corr": float(np.abs(corr - np.diag(np.diag(corr))).max()),
        "cond": float(np.max(wc) / np.min(wc)), "cond_corr": float(np.linalg.cond(corr)),
    }


def fit_stage2_nonlinear(X, mW, t_m, vs, skel33, model="M6", z0=None, profile_grid=PROFILE_GRID,
                         maxiter=300):
    """Stage 2：M2(2 参数) / M6(6 参数) 严格嵌套 MAP；无暴力 polish，Sigma 在最终落盘点精确计算。"""
    X, mW = np.ascontiguousarray(X, np.float64), np.ascontiguousarray(mW, np.float64)
    free = ["c_E", "phi_min"] if model == "M2" else list(NL_NAMES)
    bounds, profile = [NL_BOUNDS[n] for n in free], []
    if model == "M6" and z0 is None:   # 5 点 Profile Likelihood 网格初始化
        sb, best = [NL_BOUNDS[n] for n in SUB5], None
        z_sub = np.array([NL_PRIOR[n][0] for n in SUB5])
        for mc in profile_grid:
            obj, base, idx = _mk_stage2(SUB5, skel33, {"mW_crit": mc})
            r = minimize(obj, z_sub, args=(X, mW, t_m, vs), method="L-BFGS-B",
                         bounds=sb, options=OPTS(120))
            th = base.copy(); th[idx] = r.x
            nq = float(S.monthly_transition_nll(X, mW, t_m, vs, _full(skel33, th), 20))
            profile.append({"mW_crit": float(mc), "obj": float(r.fun), "nll_profile": nq})
            if best is None or nq < best[0]:
                best = (nq, th)
        z0 = np.array([best[1][NL_NAMES.index(n)] for n in free])
    if z0 is None:
        z0 = np.array([NL_PRIOR[n][0] for n in free])
    obj, base, idx = _mk_stage2(free, skel33)
    res = minimize(obj, np.asarray(z0, float), args=(X, mW, t_m, vs), method="L-BFGS-B",
                   bounds=bounds, options=OPTS(maxiter))
    th = base.copy(); th[idx] = res.x
    p, n, k = _full(skel33, th), int(np.sum(vs)), 33 + len(free)
    nll, pen = float(S.monthly_transition_nll(X, mW, t_m, vs, p, 20)), float(res.fun)
    assert pen >= nll - 1e-9, f"penalized objective below pure NLL: {pen} < {nll}"
    prior_sd = [NL_PRIOR[n][1] for n in free]
    lap = laplace_cov(lambda z: obj(z, X, mW, t_m, vs), res.x, bounds, prior_sd=prior_sd)
    se_free = {nm: float(lap["se"][free.index(nm)]) for nm in free}
    for nm in free:  # 硬断言：后验 SE 不得超过先验 SD（PSD 投影 + P_prior 的结构保证）
        assert se_free[nm] <= NL_PRIOR[nm][1] + 1e-6, \
            f"[{model}] Laplace SE exceeds prior sd: {nm} se={se_free[nm]:.6f} > {NL_PRIOR[nm][1]:.6f}"
    prof, jb = [q["nll_profile"] for q in profile], getattr(res, "jac", None)
    return {"model": model, "params": p, "theta": th, "free": free, "nll_5d": nll, "k_eff": k,
            "nll_total_pen": pen, "penalty": pen - nll, "n_transitions": n,
            "profile": profile, "aic_5d": 2.0 * k + 2.0 * nll, "bic_5d": k * np.log(max(n, 1)) + 2.0 * nll,
            "profile_argmin": int(np.argmin(prof)) if prof else None, "profile_range": (max(prof) - min(prof)) if prof else None,
            "profile_boundary": (bool(np.argmin(prof) in (0, len(prof) - 1)) if prof else None),
            "theta_nl": {nm: float(th[i]) for i, nm in enumerate(NL_NAMES)}, "Sigma": lap["Sigma"],
            "se_nl": {nm: (float(lap["se"][free.index(nm)]) if nm in free else None) for nm in NL_NAMES},
            "se_prior_cap": {nm: [se_free[nm], NL_PRIOR[nm][1]] for nm in free},
            "se_prior_cap_ok": True, "raw_hess_min_eig": lap["raw_hess_min_eig"],
            "laplace": {q: lap[q] for q in ("se", "corr", "hess_eig", "min_eig", "max_corr", "at_bound", "cond",
                                            "raw_hess_min_eig")},
            "Sigma_names": free, "cond_Sigma": lap["cond"], "cond_corr_Sigma": lap["cond_corr"],
            "min_eig_Sigma": lap["min_eig_Sigma"], "nit": int(res.nit), "nfev": int(res.nfev), "success": bool(res.success),
            "grad_inf": float(np.max(np.abs(jb))) if jb is not None else None}


def check_joint_u_alpha(X, mW, t_m, vs, s1_u, maxiter=200):
    """方法学诊断（不替换主嵌套模型）：在 Stage 1 骨架上仅额外放开 u_alpha（等价于允许 alpha_W0 同步调整），
    联合重估 M2 与 M6，回答"两阶段冻结骨架是否把 u_alpha/alpha_W0 的调整挤压进 eta_alpha"。
    其余 32 个骨架坐标仍冻结于 Stage 1 MAP；u_alpha 沿用 Stage 1 同一岭惩罚口径。
    """
    X, mW = np.ascontiguousarray(X, np.float64), np.ascontiguousarray(mW, np.float64)
    s1_u = np.asarray(s1_u, np.float64)
    dE, ua0 = float(s1_u[16]), float(s1_u[17])
    free_nl = {"M2": ["c_E", "phi_min"], "M6": list(NL_NAMES)}

    def _p(ua, th):
        p = np.zeros(39, dtype=np.float64)
        p[:33] = s1_u
        p[17] = dE + ua          # alpha_W0 = delta_E + u_alpha（与 _to_p 同一代数约束）
        p[33:] = th
        return p

    out, nlls = {}, {}
    for model, fl in free_nl.items():
        idx = [NL_NAMES.index(n) for n in fl]
        base = np.array([NL_FREEZE[n] for n in NL_NAMES], dtype=np.float64)

        def obj(z, X=X, mW=mW, t_m=t_m, vs=vs, fl=fl, idx=idx, base=base):
            th = base.copy(); th[idx] = z[1:]
            nll = S.monthly_transition_nll(X, mW, t_m, vs, _p(z[0], th), 20)
            if nll >= 1e11:
                return 1e12
            pen = 0.5 * ((z[0] - U_MEAN[17]) / U_SD[17]) ** 2
            for n, zi in zip(fl, z[1:]):
                mu, sd = NL_PRIOR[n]
                pen += 0.5 * ((zi - mu) / sd) ** 2
            return nll + pen

        z0 = np.r_[ua0, [NL_PRIOR[n][0] for n in fl]]
        bnd = [B1[17]] + [NL_BOUNDS[n] for n in fl]
        r = minimize(obj, z0, args=(X, mW, t_m, vs), method="L-BFGS-B", bounds=bnd, options=OPTS(maxiter))
        th = base.copy(); th[idx] = r.x[1:]
        nll = float(S.monthly_transition_nll(X, mW, t_m, vs, _p(r.x[0], th), 20))
        jb = getattr(r, "jac", None)
        nlls[model] = nll
        out[model] = {"nll_5d": nll, "u_alpha": float(r.x[0]), "alpha_W0": dE + float(r.x[0]),
                      "eta_alpha": float(th[NL_NAMES.index("eta_alpha")]),
                      "theta_nl": {n: float(th[i]) for i, n in enumerate(NL_NAMES)},
                      "nll_total_pen": float(r.fun), "success": bool(r.success), "nit": int(r.nit),
                      "grad_inf": float(np.max(np.abs(jb))) if jb is not None else None}
    for model in out:
        out[model]["gain_2dNLL"] = float(2.0 * (nlls["M2"] - nlls[model]))  # 联合口径下相对 M2 的 LR 增益
    return {"definition": "gain_2dNLL = 2*(nll_5d_M2_joint - nll_5d_model_joint)；M2 自身为 0；"
                          "u_alpha 与 alpha_W0 同步放开，其余 32 个骨架坐标冻结于 Stage 1 MAP。",
            "does_not_replace_main_model": True, "u_alpha_main": ua0, "delta_E": dE,
            "alpha_W0_main": dE + ua0, "M2": out["M2"], "M6": out["M6"],
            "gain_2dNLL_M6_vs_M2": float(2.0 * (nlls["M2"] - nlls["M6"])),
            "maxiter": int(maxiter)}


def _t_win(win):
    return tuple(12 * (int(w[:4]) - 1985) + int(w[5:7]) - 1 for w in win)


def run_twin_experiment(truth, n_months, seed=20261205, smoke=False, perturb=0.30):
    """双尺度孪生：点采样（monthly_mean=False）生成序列，锁定真值线性骨架，仅打乱 6 个非线性初值。"""
    sim, ok = S.simulate_monthly(truth, n_months, seed=seed, burnin_months=120, monthly_mean=False, return_mW=True)
    if not ok:
        return {"n_months": int(n_months), "ok": False}
    t_m = np.arange(n_months, dtype=float)
    rng = np.random.default_rng(seed + 1)
    z0 = truth[33:] * rng.uniform(1 - perturb, 1 + perturb, 6)
    z0 = np.clip(z0, [NL_BOUNDS[n][0] + 1e-3 for n in NL_NAMES], [NL_BOUNDS[n][1] - 1e-3 for n in NL_NAMES])
    fit = fit_stage2_nonlinear(sim[:, :5], sim[:, 5], t_m, np.ones(n_months - 1, np.bool_),
                               truth[:33].copy(), "M6", z0=z0, maxiter=60 if smoke else 300)
    se, rec, tru = np.array([fit["se_nl"][n] for n in NL_NAMES]), fit["theta"], truth[33:]
    zs = (rec - tru) / se
    return {"n_months": int(n_months), "ok": True, "seed": int(seed), "n_params": 6, "truth": tru.tolist(),
            "recovered": rec.tolist(), "se": se.tolist(), "nll_5d": fit["nll_5d"], "z_score": zs.tolist(),
            "rel_err": ((rec - tru) / np.abs(tru)).tolist(), "n_at_bound": int(sum(fit["laplace"]["at_bound"])),
            "n_within_2p5se": int(np.sum(np.abs(zs) <= 2.5)),
            "init_perturbed": z0.tolist(), "at_bound": fit["laplace"]["at_bound"],
            "sigma_cond": fit["cond_Sigma"], "sigma_min_eig": fit["min_eig_Sigma"]}


def attribution_decomp(X, mW, t_m, vs, skel33):
    """5D-NLL 增益通道归因：在最终 Stage-1 骨架上逐通道放开（其余冻结），供 audit_notes 定量引用。"""
    spec = {"base_M2": (["c_E", "phi_min"], {}), "+eta_alpha": (["c_E", "phi_min", "eta_alpha"], {"delta_phi": 0.0, "mu_dec": 0.0}),
            "+mu_dec": (["c_E", "phi_min", "mu_dec", "mW_crit"], {"eta_alpha": 1.0, "delta_phi": 0.0}),
            "+delta_phi": (["c_E", "phi_min", "delta_phi", "mW_crit"], {"eta_alpha": 1.0, "mu_dec": 0.0})}
    out = {}
    for k, (free, fixed) in spec.items():
        obj, base, idx = _mk_stage2(free, skel33, fixed)
        r = minimize(obj, np.array([NL_PRIOR[n][0] for n in free]), args=(X, mW, t_m, vs),
                     method="L-BFGS-B", bounds=[NL_BOUNDS[n] for n in free], options=OPTS(300))
        th = base.copy(); th[idx] = r.x
        out[k] = {"nll_5d": float(S.monthly_transition_nll(X, mW, t_m, vs, _full(skel33, th), 20)),
                  "theta_nl": {n: round(float(th[i]), 4) for i, n in enumerate(NL_NAMES)}}
    return out


def run_loeo_cv(X, mW, t_m, vs, windows=LOEO_WINDOWS, smoke=False):
    """严格零泄漏 4 事件嵌套 LOEO-CV：留出窗内全部转移置 valid=False 后重跑收敛的 Stage1+Stage2。"""
    folds = []
    for win in windows:
        a, b = _t_win(win)
        inside = lambda tt: (tt >= a) & (tt <= b)
        in_m = inside(t_m[:-1]) | inside(t_m[1:])  # 留出窗内全部转移
        vs_tr, vs_oos = vs & ~in_m, vs & in_m
        s1 = fit_stage1_linear(X, mW, t_m, vs_tr, 2 if smoke else 3, 20261201, 80 if smoke else 300)
        m2 = fit_stage2_nonlinear(X, mW, t_m, vs_tr, s1["skeleton"], "M2", maxiter=60 if smoke else 300)
        m6 = fit_stage2_nonlinear(X, mW, t_m, vs_tr, s1["skeleton"], "M6", None,
                                  (0.8, 1.2) if smoke else PROFILE_GRID, 80 if smoke else 300)
        n2 = float(S.monthly_transition_nll(X, mW, t_m, vs_oos, m2["params"], 20))
        n6 = float(S.monthly_transition_nll(X, mW, t_m, vs_oos, m6["params"], 20))
        folds.append({"window": list(win), "n_train": int(vs_tr.sum()), "dNLL_OOS": n6 - n2,
                      "n_oos": int(vs_oos.sum()), "nll_oos_M2": n2, "nll_oos_M6": n6,
                      "train_leak_in_window": int(np.sum(vs_tr & in_m)), "theta_M6": m6["theta_nl"],
                      "stage1_success": s1["success"], "stage1_grad_inf": s1["grad_inf"]})
    return {"folds": folds, "total_dNLL_OOS": float(sum(f["dNLL_OOS"] for f in folds)),
            "n_folds_M6_better": int(sum(f["dNLL_OOS"] < 0 for f in folds)),
            "zero_leakage": all(f["train_leak_in_window"] == 0 for f in folds)}


def _skew(x):
    n = x.size
    return float(np.mean(((x - x.mean()) / x.std(ddof=1)) ** 3)) * np.sqrt(n * (n - 1.0)) / (n - 2.0)


def _exkurt(x):
    """超额峰度（ddof=1 标准化，无偏化修正与 _moments 同量级）。"""
    n = x.size
    zn = (x - x.mean()) / x.std(ddof=1)
    g2 = float(np.mean(zn ** 4)) - 3.0
    return float(((n - 1.0) / ((n - 2.0) * (n - 3.0))) * ((n + 1.0) * g2 + 6.0))


def calibrate_m3_zc(obs_te, obs_tx, obs_ac1, n_months=3000, seed=11, smoke=False):
    """M3 (ZC) CRN 校准：4 参数 [mu_zc, alpha_T, gamma_w, sig_w] 在物理域内综合匹配 ENSO 方差/自相关/
    偏度/峰度——既避免尖峰爆破（skew>1.3、exkurt>4 起罚），又必须达到真实振幅（不再靠贴边压方差）。"""
    lo, hi = np.array([2.5, 0.14, 0.30, 0.50]), np.array([6.5, 0.36, 0.70, 2.20])

    def loss(par):
        p = B.default_zc_params()
        p[0], p[1], p[2], p[5] = par          # mu_zc, alpha_T, gamma_w, sig_w
        s, ok = B.simulate_zc_monthly(p, n_months, seed=seed)
        if not ok:
            return 1e3   # 数值爆破 -> 重罚，留在可行域内
        te, tx = s[:, 0] - s[:, 0].mean(), s[:, 4] - s[:, 4].mean()
        r0, r1 = te.std() / obs_te - 1.0, tx.std() / obs_tx - 1.0
        r2 = float(np.corrcoef(te[:-1], te[1:])[0, 1]) / obs_ac1 - 1.0
        r3 = max(0.0, _skew(te) - 1.3)
        r4 = max(0.0, _exkurt(te) - 4.0)
        return float(r0 * r0 + r1 * r1 + 0.5 * r2 * r2 + 0.3 * r3 * r3 + 0.05 * r4 * r4)

    best, hist = None, []
    grid = [(m, a, w, sg) for m in (2.8, 4.2, 5.6, 6.5) for a in (0.16, 0.24, 0.32)
            for w in (0.34, 0.50, 0.66) for sg in (0.65, 1.15, 1.85)]
    pool = grid[::9] if smoke else grid
    scored = []
    for g in pool:
        v = loss(np.array(g))
        hist.append({"par": list(g), "loss": float(v)})
        scored.append((float(v), np.array(g)))
        if best is None or v < best[0]:
            best = (v, np.array(g))
    # 多起点 Powell：取网格前 3 名（四参数损失面存在 CRN 粗糙度，单起点易早停）
    scored.sort(key=lambda q: q[0])
    ms, cand = [], [best]
    for v0, x0 in scored[:3]:
        r = minimize(loss, x0, method="Powell", bounds=list(zip(lo, hi)),
                     options={"maxiter": 6 if smoke else 12, "xtol": 1e-3, "ftol": 1e-4})
        xr = np.clip(r.x, lo, hi)
        vr = float(r.fun)
        p = B.default_zc_params(); p[0], p[1], p[2], p[5] = xr
        s, ok = B.simulate_zc_monthly(p, n_months, seed=seed)
        te = (s[:, 0] - s[:, 0].mean()) if ok else np.zeros(1)
        ms.append({"start_loss": float(v0), "par": [float(q) for q in xr], "loss": vr,
                   "nfev": int(r.nfev), "TE_ratio": float(te.std() / obs_te),
                   "TAU_ratio": float((s[:, 4] - s[:, 4].mean()).std() / obs_tx) if ok else None})
        cand.append((vr, xr))
    cand.sort(key=lambda q: q[0])
    val, par = cand[0][0], cand[0][1]
    p = B.default_zc_params(); p[0], p[1], p[2], p[5] = par = np.clip(par, lo, hi)
    s, _ = B.simulate_zc_monthly(p, n_months, seed=seed); te = s[:, 0] - s[:, 0].mean()
    ab = [bool(abs(par[i] - lo[i]) < 1e-6 or abs(par[i] - hi[i]) < 1e-6) for i in range(4)]
    return {"params": p, "loss": val, "n_evals": len(hist) + sum(q["nfev"] for q in ms),
            "bounds": [lo.tolist(), hi.tolist()], "grid_best_loss": float(best[0]),
            "multistart": ms, "n_starts": len(ms),
            "calibrated": dict(zip(("mu_zc", "alpha_T", "gamma_w", "sig_w"), map(float, par))),
            "loss_tail": hist[-4:], "at_bound": ab,
            "achieved": {"std_TE_ratio": float(te.std() / obs_te), "skew_TE": float(_skew(te)),
                         "exkurt_TE": float(_exkurt(te)),
                         "std_tau_ratio": float((s[:, 4] - s[:, 4].mean()).std() / obs_tx),
                         "ac1_TE_ratio": float(np.corrcoef(te[:-1], te[1:])[0, 1] / obs_ac1)},
            "n_months": int(n_months), "seed": int(seed)}

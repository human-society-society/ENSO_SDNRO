"""Step 3 Exp-1 指标库：双轨数据加载、mW 预条件记忆、多年拉尼娜/非高斯/解耦诊断与 Eq.9 SOI 归因。

全部量纲沿用 PROJECT_RECORD.md §2.1 的内部 O(1) 缩放单位：
[T_E, T_C] = 1 K，[h_E, h_W] = 10 m，[tau_x] = 1e-2 N/m^2，时间 = 1 month（1 月 <-> t % 12 == 0）。
分布距离一律采用居中距平口径（各自减去本序列均值），仅比较形状，消除观测年代际均值偏移。
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

import sd_nro as S

VAR5 = ("TE", "TC", "hE", "hW", "tau")
MONTHLY = "data_processed/monthly_state_causal.parquet"
DAILY = "data_processed/daily_surface_causal.parquet"
M_SCALED = ("T_E_anom_causal_scaled", "T_C_anom_causal_scaled", "h_E_anom_causal_scaled",
            "h_W_anom_causal_scaled", "tau_x_anom_causal_scaled")
WARMUP_M, TAU_M = 60, 6.0   # 1980-01..1984-12 因果预热；m_W 固定滞后


def _mW_series(hW_full: np.ndarray) -> np.ndarray:
    """自 1980-01 起算 5 年预热后严格因果的 m_W；并做内存零泄漏单测。"""
    m_full = S.compute_mW_causal(hW_full, tau_m=TAU_M)
    h_p = hW_full.copy()
    rng = np.random.default_rng(7)
    h_p[480:] += 100.0 * rng.standard_normal(h_p.size - 480) * (1.0 + np.abs(h_p[480:]))
    leak = float(np.max(np.abs(S.compute_mW_causal(h_p, tau_m=TAU_M)[:480] - m_full[:480])))
    assert leak == 0.0, f"mW future leakage: {leak}"
    return m_full[WARMUP_M:], leak


def load_step3_datasets(root: str = ".") -> dict:
    """月表轨道 A/B（1985-01..2026-02, 494 月）+ dt=0.05 逐日对齐子表（1987-01-01..2026-02-27）。"""
    m = pd.read_parquet(f"{root}/{MONTHLY}")
    hw = m[(m["time"] >= pd.Timestamp("1980-01-01")) & (m["time"] <= pd.Timestamp("2026-02-28"))]
    hw = hw.reset_index(drop=True)
    assert hw.shape[0] == 554, hw.shape
    mW, leak = _mW_series(hw["h_W_anom_causal_scaled"].to_numpy(np.float64))

    w = m[(m["time"] >= pd.Timestamp("1985-01-01")) & (m["time"] <= pd.Timestamp("2026-02-28"))]
    w = w.reset_index(drop=True)
    yr, mo = w["time"].dt.year.to_numpy(), w["time"].dt.month.to_numpy()
    t_m = ((yr - 1985) * 12 + (mo - 1)).astype(np.float64)
    assert w.shape[0] == 494 and np.all(np.diff(t_m) == 1.0) and t_m[0] == 0.0
    assert np.max(np.abs(t_m - (w["time_month"].to_numpy() - 1985.0) * 12.0)) < 1e-6
    assert mW.size == 494 and np.all(np.isfinite(mW))

    A = np.column_stack([w[c].to_numpy(np.float64) for c in M_SCALED])
    B = A.copy()
    B[:, 0] = w["T_E_rel_anom_causal_scaled"].to_numpy(np.float64)
    B[:, 1] = w["T_C_rel_anom_causal_scaled"].to_numpy(np.float64)
    assert np.all(np.isfinite(A)) and np.all(np.isfinite(B))

    d = pd.read_parquet(f"{root}/{DAILY}", columns=[
        "grid", "time", "time_month", "T_E_oisst_anom_causal_scaled",
        "T_C_oisst_anom_causal_scaled", "tau_x_main_anom_causal_scaled"])
    d = d[d["grid"] == "dt0.05month"]
    d = d[(d["time"] >= pd.Timestamp("1987-01-01")) & (d["time"] <= pd.Timestamp("2026-02-27"))]
    d = d.reset_index(drop=True)
    t_d = (d["time_month"].to_numpy(np.float64) - 1985.0) * 12.0
    TE_d, TC_d = d["T_E_oisst_anom_causal_scaled"].to_numpy(np.float64), \
        d["T_C_oisst_anom_causal_scaled"].to_numpy(np.float64)
    tx_d = d["tau_x_main_anom_causal_scaled"].to_numpy(np.float64)
    fin = np.isfinite(TE_d) & np.isfinite(TC_d) & np.isfinite(tx_d)
    dt_ok = np.abs(np.diff(t_d) - 0.05) <= 2e-3
    valid_d = fin[:-1] & fin[1:] & dt_ok
    assert abs(t_d[0] % 12.0) < 1e-6 and abs(t_d[0] - 24.0) < 1e-3

    scales = {"TE": float(np.std(A[:, 0], ddof=1)), "TAU": float(np.std(A[:, 4], ddof=1)),
              "TC": float(np.std(A[:, 1], ddof=1)), "hE": float(np.std(A[:, 2], ddof=1)),
              "hW": float(np.std(A[:, 3], ddof=1))}
    means = {k: float(np.mean(A[:, i])) for i, k in enumerate(VAR5)}
    return {
        "A": A, "B": B, "t_m": t_m, "mW": mW, "dates": w["time"].dt.strftime("%Y-%m").to_numpy(),
        "soi": w["SOI_official"].to_numpy(np.float64),
        "dT_WP": w["deltaT_WP_anom_causal_scaled"].to_numpy(np.float64),
        "obs_scales": scales, "obs_means": means,
        "daily": {"TE": TE_d, "TC": TC_d, "tau": tx_d, "t": t_d, "valid": valid_d,
                  "n": int(t_d.size), "n_valid": int(valid_d.sum())},
        "meta": {"monthly_window": ["1985-01", "2026-02"], "n_months": int(t_m.size),
                 "mW_warmup": ["1980-01", "1984-12"], "mW_warmup_months": WARMUP_M,
                 "mW_tau_months": TAU_M, "mW_leak_err": leak, "mW_mean": float(np.mean(mW)),
                 "mW_std": float(np.std(mW)),
                 "daily_window": [str(d["time"].iloc[0]), str(d["time"].iloc[-1])],
                 "daily_n": int(t_d.size), "daily_n_valid_steps": int(valid_d.sum()),
                 "n_soi_missing": int(np.sum(~np.isfinite(w["SOI_official"].to_numpy(np.float64))))},
    }


def valid_monthly(X: np.ndarray, t_m: np.ndarray) -> np.ndarray:
    """月转移可用性掩膜：步长严格 1.0 且两端状态有限。"""
    ok = np.all(np.isfinite(X[:-1]), axis=1) & np.all(np.isfinite(X[1:]), axis=1)
    return ok & (np.abs(np.diff(t_m) - 1.0) <= 1e-5)


def _moments(x: np.ndarray) -> dict:
    n = x.size
    z = x - np.mean(x)
    s = np.std(z, ddof=1)
    zn = z / s
    g1 = float(float(np.mean(zn ** 3)) * np.sqrt(n * (n - 1.0)) / (n - 2.0))
    g2 = float(np.mean(zn ** 4)) - 3.0
    g2 = ((n - 1.0) / ((n - 2.0) * (n - 3.0))) * ((n + 1.0) * g2 + 6.0)
    return {"std": float(s), "skew": g1, "exkurt": float(g2)}


def _c(x):
    """居中距平：一维去均值 / 二维逐列去均值。"""
    x = np.asarray(x, float)
    return x - (x.mean(axis=0, keepdims=True) if x.ndim == 2 else x.mean())


def _ndj(series: np.ndarray, t0_mod12: int) -> tuple[np.ndarray, np.ndarray]:
    """按 t%12 in {10,11,0} 组装每个 NDJ 冬季均值，返回 (年份, 冬季均值)。

    时间轴连续，故 (年 y, 月 m) 的样本下标恒为 12y+m-t0，直接向量化定位（万年序列 O(1)/年）。
    """
    n, t0 = series.size, int(t0_mod12)
    yrs = np.arange(t0 // 12, (n + t0) // 12)
    i10 = 12 * yrs + 10 - t0
    keep = (i10 >= 0) & (i10 + 2 < n)
    yrs, i10 = yrs[keep], i10[keep]
    return yrs, (series[i10] + series[i10 + 1] + series[i10 + 2]) / 3.0


def _lanina_stats(series: np.ndarray, t0_mod12: int, thr: float = -0.5) -> dict:
    _, v = _ndj(series, t0_mod12)
    cold = v <= thr
    runs, i = [], 0
    while i < cold.size:
        if cold[i]:
            j = i
            while j + 1 < cold.size and cold[j + 1]:
                j += 1
            runs.append(j - i + 1)
            i = j + 1
        else:
            i += 1
    runs = np.asarray(runs, dtype=float) if runs else np.zeros(1)
    return {"n_years": int(v.size), "n_cold_winters": int(cold.sum()),
            "n_events": int(runs.size), "event_lengths": runs.astype(int).tolist(),
            "multi_year_lanina_rate": float(np.mean(runs >= 2)),
            "triple_dip_rate": float(np.mean(runs >= 3)),
            "cold_winter_freq": float(np.mean(cold))}


def _kl1d(a, b, lo, hi, nb, eps=1e-6) -> float:
    pa = np.histogram(a, bins=nb, range=(lo, hi))[0].astype(float) + eps
    pb = np.histogram(b, bins=nb, range=(lo, hi))[0].astype(float) + eps
    pa, pb = pa / pa.sum(), pb / pb.sum()
    return float(np.sum(pa * np.log(pa / pb)))


def _kl2d(a, b, nb, xlo, xhi, ylo, yhi, eps=1e-6) -> float:
    bx, by = np.linspace(xlo, xhi, nb + 1), np.linspace(ylo, yhi, nb + 1)
    pa = np.histogram2d(a[:, 0], a[:, 1], bins=[bx, by])[0].astype(float) + eps
    pb = np.histogram2d(b[:, 0], b[:, 1], bins=[bx, by])[0].astype(float) + eps
    pa, pb = pa / pa.sum(), pb / pb.sum()
    return float(np.sum(pa * np.log(pa / pb)))


def _sliced_w2(a, b, n_ang=64, n_q=512) -> float:
    qq = (np.arange(n_q) + 0.5) / n_q
    ang = np.linspace(0.0, np.pi, n_ang, endpoint=False)
    tot = 0.0
    for th in ang:
        pa = a[:, 0] * np.cos(th) + a[:, 1] * np.sin(th)
        pb = b[:, 0] * np.cos(th) + b[:, 1] * np.sin(th)
        tot += float(np.mean((np.quantile(pa, qq) - np.quantile(pb, qq)) ** 2))
    return float(np.sqrt(tot / n_ang))


def compute_exp1_metrics(X_sim: np.ndarray, t0_mod12: int, X_obs: np.ndarray,
                         obs_scales: dict, demean: bool = False, mW: np.ndarray | None = None) -> dict:
    """Exp 1 统一指标。X_sim 列序 [T_E,T_C,h_E,h_W,tau_x]；仅 2 列时安全降级为 M1 可算项。"""
    X = np.asarray(X_sim, dtype=float)
    names = list(VAR5) if X.shape[1] == 5 else ["TE", "h_basin"]
    if demean:
        X = X - np.nanmean(X, axis=0, keepdims=True)
    out = {"n_months": int(X.shape[0]), "state_names": names,
           "moments": {n: _moments(X[:, i]) for i, n in enumerate(names)},
           "means": {n: float(np.mean(X[:, i])) for i, n in enumerate(names)}}
    te = X[:, 0]
    out["TE_kl_1d"] = _kl1d(_c(te), _c(X_obs[:, 0]), -3.5, 4.5, 32)
    out["TE_wasserstein_1d"] = float(stats.wasserstein_distance(_c(te), _c(X_obs[:, 0])))
    out["lanina_TE"] = _lanina_stats(te, t0_mod12)
    out["Idec_kl_1d"] = out["Idec_wasserstein_1d"] = None
    out["joint_TE_tau_kl_2d"] = out["joint_TE_tau_sliced_w2"] = None
    out["cond"] = None
    if X.shape[1] < 5:
        out["lanina_T34"] = None
        return out
    t34 = 0.5 * (X[:, 0] + X[:, 1])
    out["lanina_T34"] = _lanina_stats(t34, t0_mod12)
    idec = X[:, 0] / obs_scales["TE"] - X[:, 4] / obs_scales["TAU"]
    idec_obs = X_obs[:, 0] / obs_scales["TE"] - X_obs[:, 4] / obs_scales["TAU"]
    out["Idec_kl_1d"] = _kl1d(_c(idec), _c(idec_obs), -4.5, 4.5, 36)
    out["Idec_wasserstein_1d"] = float(stats.wasserstein_distance(_c(idec), _c(idec_obs)))
    pair, pair_obs = _c(X[:, [0, 4]]), _c(X_obs[:, [0, 4]])
    out["joint_TE_tau_kl_2d"] = _kl2d(pair, pair_obs, 16, -3.5, 4.5, -4.0, 4.0)
    out["joint_TE_tau_sliced_w2"] = _sliced_w2(pair, pair_obs)
    if mW is None:
        mW = S.compute_mW_causal(X[:, 3], tau_m=TAU_M)
    hi, lo, hm, lm = _cond_masks(X, np.asarray(mW, float))
    d_mW = float(np.mean(idec[hm]) - np.mean(idec[lm])) if hm.any() and lm.any() else None
    out["cond"] = {
        "cond_Idec_high_hW": float(np.mean(idec[hi])) if hi.any() else None,
        "cond_Idec_low_hW": float(np.mean(idec[lo])) if lo.any() else None,
        "delta_cond_Idec": (float(np.mean(idec[hi]) - np.mean(idec[lo]))
                            if hi.any() and lo.any() else None),
        "delta_cond_Idec_mW": d_mW,
        "cond_Idec_high_mW": float(np.mean(idec[hm])) if hm.any() else None,
        "cond_Idec_low_mW": float(np.mean(idec[lm])) if lm.any() else None,
        "n_high": int(hi.sum()), "n_low": int(lo.sum()),
        "n_high_mW": int(hm.sum()), "n_low_mW": int(lm.sum()),
        "n_warm": int(np.sum(X[:, 0] > 1.0))}
    return out


def _rolmax(x: np.ndarray, s_lo: int, s_hi: int) -> np.ndarray:
    """f[k] = max(x[k-s]) for s in [s_lo, s_hi]（严格不回卷，越界置 -inf）。"""
    st = [np.concatenate([np.full(s, -np.inf), x[:-s]]) for s in range(s_lo, s_hi + 1)]
    return np.max(np.stack(st), axis=0)


def _cond_masks(X: np.ndarray, mW: np.ndarray | None = None):
    """高/低预条件暖事件：T_E>1.0 K 且前 6-12 月最大 h_W 分别 > / <= 0.8 (=+8 m)；mW 版同期门控。"""
    n, te = X.shape[0], X[:, 0]
    valid = np.arange(n) >= 12
    warm = (te > 1.0) & valid
    pre = _rolmax(X[:, 3], 6, 12)
    hi, lo = warm & (pre > 0.8), warm & (pre <= 0.8)
    if mW is None:
        return hi, lo, np.zeros(n, bool), np.zeros(n, bool)
    return hi, lo, warm & (mW > 0.5), warm & (mW <= 0.5)


def fit_soi_attribution(tau_x, dT_WP, soi, dates, window=("2023-07", "2024-02")) -> dict:
    """Eq.9：SOI = c0 - lambda_SOI*tau_x + beta_bg*dT_WP + eps（OLS + 弱 SOI 期均值精确分解）。"""
    ok = np.isfinite(soi) & np.isfinite(tau_x) & np.isfinite(dT_WP)
    y, X = soi[ok], np.column_stack([np.ones(ok.sum()), tau_x[ok], dT_WP[ok]])
    n, k = X.shape
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    s2 = float(resid @ resid) / (n - k)
    cov = s2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    tval = beta / se
    pval = 2.0 * stats.t.sf(np.abs(tval), n - k)
    r2 = 1.0 - float(resid @ resid) / float(np.sum((y - y.mean()) ** 2))
    sel = (dates >= window[0]) & (dates <= window[1]) & ok
    mw, mt, mp = float(soi[sel].mean()), float(tau_x[sel].mean()), float(dT_WP[sel].mean())
    mt0, mp0 = float(tau_x[ok].mean()), float(dT_WP[ok].mean())
    term_w = beta[1] * (mt - mt0)          # dSOI = beta_tau * d(tau_x)，beta_tau = -lambda_SOI
    term_b = beta[2] * (mp - mp0)
    tot = mw - float(soi[ok].mean())
    resid_w = tot - term_w - term_b
    sh = (lambda v: float(v / tot) if abs(tot) > 1e-8 else None)
    return {
        "n": int(n), "dropped_nan": int(np.sum(~ok)),
        "coef": {"c0": float(beta[0]), "lam_SOI": float(-beta[1]), "beta_bg": float(beta[2])},
        "se": {"c0": float(se[0]), "lam_SOI": float(se[1]), "beta_bg": float(se[2])},
        "p_value": {"c0": float(pval[0]), "lam_SOI": float(pval[1]), "beta_bg": float(pval[2])},
        "t_stat": {"c0": float(tval[0]), "lam_SOI": float(-tval[1]), "beta_bg": float(tval[2])},
        "r2": float(r2),
        "window": list(window),
        "window_mean_soi": mw, "window_mean_tau": mt, "window_mean_dT_WP": mp,
        "mean_soi_anomaly": tot, "term_wind": term_w, "term_bg_warming": term_b,
        "term_residual": resid_w,
        "share_wind": sh(term_w), "share_bg_warming": sh(term_b),
        "share_residual": sh(resid_w),
        "pct_of_mean_soi": {"wind": sh(term_w), "bg_warming": sh(term_b),
                            "residual": sh(resid_w)},
    }

"""Step 4 Exp-2 quantitative evaluation: subsurface reconstruction diagnostics,
1--24 month deterministic/probabilistic scores, spring-predictability-barrier
gradients, four extreme-event case studies, and moving-block-bootstrap paired
significance tests.

All numbers are reported as computed; no validation-period tuning and no
redefinition of the scoring convention is performed anywhere in this module.
"""
from __future__ import annotations

import math
import numpy as np
import pandas as pd

__all__ = [
    "VAR_NAMES", "CASES", "fair_crps", "score_lead", "compute_scores",
    "spb_metrics", "case_studies", "reconstruction_diagnostics",
    "moving_block_bootstrap", "evaluate_all",
]

VAR_NAMES = ("T_E", "T_C", "tau_x", "h_E", "h_W", "T34", "I_dec")
BOOT_LEADS = (3, 6, 9, 12, 18)
BOOT_BLOCK = 12
BOOT_B = 2000
BOOT_SEED = 20261212

# Four landmark events (the triple-dip La Nina contains two sub-windows).
CASES = {
    "1997_98_super_elnino": {
        "start": ("1996-11", "1997-05"), "target": ("1997-11", "1998-01"),
        "event": "super El Nino", "sign": +1,
    },
    "2015_16_mixed_elnino": {
        "start": ("2014-11", "2015-05"), "target": ("2015-11", "2016-01"),
        "event": "strong mixed El Nino", "sign": +1,
    },
    "2021_22_triple_dip_year2": {
        "start": ("2021-01", "2021-05"), "target": ("2021-11", "2022-01"),
        "event": "triple-dip La Nina year 2", "sign": -1,
    },
    "2022_23_triple_dip_year3": {
        "start": ("2022-01", "2022-05"), "target": ("2022-11", "2023-01"),
        "event": "triple-dip La Nina year 3", "sign": -1,
    },
    "2023_24_weak_so_strong_elnino_decoupling": {
        "start": ("2022-11", "2023-05"), "target": ("2023-07", "2024-02"),
        "event": "weak SO / strong El Nino decoupling", "sign": +1,
        "extra_vars": ("tau_x", "I_dec"),
    },
}

PERIODS = {
    "full_1995_2026": ("1995-01", "2026-02"),
    "full_array_1995_2010": ("1995-01", "2010-12"),
    "degraded_2011_2026": ("2011-01", "2026-02"),
    "severe_degraded_2020_2024": ("2020-01", "2024-12"),
}


# ---------------------------------------------------------------------
# Variable extraction (model state layouts differ; never silently mix them)
# ---------------------------------------------------------------------
def extract_var(fc: np.ndarray, kind: str, var: str, scales):
    """Return (n_starts,n_members,Lmax) or None if the model has no such field."""
    if var == "T_E":
        return fc[..., 0]
    if kind == "m1":
        return None                      # M1 has only [T_E, h_basin]
    if var == "T_C":
        return fc[..., 1]
    if var == "T34":
        return 0.5 * (fc[..., 0] + fc[..., 1])
    if var == "tau_x":
        return fc[..., 4]
    if var in ("h_E", "h_W"):
        return None
    if var == "I_dec":
        return fc[..., 0] / scales[0] - fc[..., 4] / scales[1]
    raise KeyError(var)


def fair_crps(ens: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Exact unbiased (fair) CRPS for an ensemble, sorted-form O(N log N).

    CRPS = mean_i |x_i - y| - (1/(2 n (n-1))) sum_{i,j} |x_i - x_j|.
    For sorted x: sum_{i,j}|x_i-x_j| = 2 sum_k x_k (2k - n + 1).
    """
    ens = np.asarray(ens, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    n = ens.shape[1]
    xs = np.sort(ens, axis=1)
    k = np.arange(n, dtype=np.float64)
    pair = np.sum(xs * (2.0 * k - n + 1.0)[None, :], axis=1) / (n * (n - 1.0))
    return np.mean(np.abs(ens - y[:, None]), axis=1) - pair


def _acc(a: np.ndarray, b: np.ndarray) -> float:
    ok = np.isfinite(a) & np.isfinite(b)
    if ok.sum() < 3 or np.std(a[ok]) < 1e-12 or np.std(b[ok]) < 1e-12:
        return float("nan")
    return float(np.corrcoef(a[ok], b[ok])[0, 1])


def score_lead(fc_v: np.ndarray, obs_v: np.ndarray) -> dict:
    """All scores at one lead; fc_v (S,N), obs_v (S,)."""
    ok = np.isfinite(obs_v) & np.all(np.isfinite(fc_v), axis=1)
    n_valid = int(ok.sum())
    if n_valid < 3:
        return {"n_valid": n_valid, "acc": None, "rmse": None, "crps": None,
                "spread": None, "skill": None, "spread_skill_ratio": None,
                "coverage95": None}
    x, y = fc_v[ok], obs_v[ok]
    mu = x.mean(axis=1)
    resid = mu - y
    rmse = float(np.sqrt(np.mean(resid ** 2)))
    crps = float(np.mean(fair_crps(x, y)))
    lo, hi = np.quantile(x, 0.025, axis=1), np.quantile(x, 0.975, axis=1)
    cov = float(np.mean((y >= lo) & (y <= hi)))
    spread = float(np.mean(np.std(x, axis=1, ddof=1)))
    ratio = float(spread / rmse) if rmse > 1e-12 else None
    return {
        "n_valid": n_valid, "acc": _acc(mu, y), "rmse": rmse, "crps": crps,
        "spread": spread, "skill": rmse, "spread_skill_ratio": ratio,
        "coverage95": cov,
    }


def compute_scores(forecasts: dict, kinds: dict, obs: np.ndarray,
                   obs_dates: pd.DatetimeIndex, start_dates: pd.DatetimeIndex,
                   scales, Lmax: int = 24, obs_trackB: np.ndarray | None = None,
                   same_caliber_t34: bool = True) -> dict:
    """Full scores; M6B verifies against Track-B surface temperatures.

    `same_caliber_t34` must be True only when the verification array's T34 column
    is defined exactly as 0.5*(T_E_obs + T_C_obs), i.e. the same functional as
    the T34 forecast.  Cross-caliber comparisons (e.g. official CPC Nino3.4)
    cannot satisfy the Cauchy-Schwarz bound and are reported under their own key.
    """
    pos = pd.Series(np.arange(len(obs_dates)), index=obs_dates)
    out = {}
    for model, fc in forecasts.items():
        kind = kinds[model]
        truth = obs_trackB if model == "M6B" and obs_trackB is not None else obs
        per_var = {}
        for var in VAR_NAMES:
            fv = extract_var(fc, kind, var, scales)
            if fv is None:
                per_var[var] = None
                continue
            S, N, L = fv.shape
            obs_v = np.full((S, L), np.nan, dtype=np.float64)
            for j, d in enumerate(start_dates):
                for l in range(L):
                    tgt = d + pd.DateOffset(months=l + 1)
                    q = pos.get(tgt, np.nan)
                    if np.isfinite(q):
                        obs_v[j, l] = truth[int(q), VAR_NAMES.index(var)]
            per_var[var] = [score_lead(fv[:, :, l], obs_v[:, l]) for l in range(L)]
        if same_caliber_t34 and all(per_var[v] is not None for v in ("T_E", "T_C", "T34")):
            qe, qc, qt = (per_var[v][0]["rmse"] for v in ("T_E", "T_C", "T34"))
            if None not in (qe, qc, qt):
                bound = 0.5 * (qe + qc) + 1e-9
                assert qt <= bound, f"T34 Cauchy-Schwarz violated: {qt} > {bound}"
                per_var["T34_cauchy_schwarz"] = {
                    "lead": 1, "rmse": qt, "upper_bound": bound,
                    "slack": bound - qt, "pass": bool(qt <= bound),
                }
            else:
                per_var["T34_cauchy_schwarz"] = {
                    "lead": 1, "rmse": qt, "upper_bound": None,
                    "slack": None, "pass": None,
                    "note": "insufficient valid pairs at lead 1",
                }
        out[model] = per_var
    return out


def spb_metrics(scores: dict, start_dates: pd.DatetimeIndex,
                Lmax: int = 24, models: tuple = ("M1", "M2", "M3", "M4", "M5", "M6"),
                forecasts: dict | None = None, kinds: dict | None = None,
                obs: np.ndarray | None = None, obs_dates: pd.DatetimeIndex | None = None,
                scales=(1.0, 1.0), obs_trackB: np.ndarray | None = None) -> dict:
    """Target-calendar-month ACC gradients and truly sliced JFM/FMA starts."""
    out = {"mam_vs_nonmam_max_acc_drop": {}, "spring_start_group": {}}
    months = np.array([d.month for d in start_dates])
    pos = pd.Series(np.arange(len(obs_dates)), index=obs_dates) if obs_dates is not None else None
    for model in models:
        if model not in scores or scores[model]["T_E"] is None:
            continue
        fv = extract_var(forecasts[model], kinds[model], "T_E", scales)
        truth = obs_trackB if model == "M6B" and obs_trackB is not None else obs
        mam, non, drops = [], [], []
        for L in range(2, Lmax + 1):
            for month in range(1, 13):
                sel = np.array([(d + pd.DateOffset(months=L)).month == month for d in start_dates])
                if sel.sum() < 3:
                    continue
                yr = np.array([truth[int(pos[d + pd.DateOffset(months=L)]), 0]
                               if d + pd.DateOffset(months=L) in pos.index else np.nan
                               for d in start_dates])
                a_now = _acc(fv[sel, :, L - 1].mean(axis=1), yr[sel])
                a_prev = _acc(fv[sel, :, L - 2].mean(axis=1),
                              np.array([truth[int(pos[d + pd.DateOffset(months=L - 1)]), 0]
                                        if d + pd.DateOffset(months=L - 1) in pos.index else np.nan
                                        for d in start_dates])[sel])
                if not (np.isfinite(a_now) and np.isfinite(a_prev)):
                    continue
                delta = float(a_now - a_prev)
                drops.append({"lead": L, "target_month": month, "delta_acc": delta})
                (mam if month in (3, 4, 5) else non).append(delta)
        out["mam_vs_nonmam_max_acc_drop"][model] = {
            "mam_min_drop": float(np.min(mam)) if mam else None,
            "nonmam_min_drop": float(np.min(non)) if non else None,
            "mam_mean_drop": float(np.mean(mam)) if mam else None,
            "nonmam_mean_drop": float(np.mean(non)) if non else None,
            "gap": float(np.mean(mam) - np.mean(non)) if mam and non else None,
            "n_mam": len(mam), "n_nonmam": len(non), "drops": drops,
        }
        sel = np.isin(months, (1, 2, 3, 4))
        grp = {}
        for L in (6, 9, 12):
            yr = np.array([truth[int(pos[d + pd.DateOffset(months=L)]), 0]
                           if d + pd.DateOffset(months=L) in pos.index else np.nan
                           for d in start_dates])
            grp[f"L{L}"] = score_lead(fv[sel, :, L - 1], yr[sel])
        full_n = scores[model]["T_E"][5]["n_valid"]
        assert all(q["n_valid"] <= int(sel.sum()) and q["n_valid"] < full_n
                   for q in grp.values())
        out["spring_start_group"][model] = {
            "n_spring_starts": int(sel.sum()), "months": "January-April",
            "full_season_n_valid": full_n, "scores": grp,
        }
    return out


def case_studies(forecasts: dict, kinds: dict, obs: np.ndarray,
                 obs_dates: pd.DatetimeIndex, start_dates: pd.DatetimeIndex,
                 scales, Lmax: int = 24, obs_trackB: np.ndarray | None = None) -> dict:
    """Four landmark events, with target-window (start,lead) pair aggregation."""
    pos = pd.Series(np.arange(len(obs_dates)), index=obs_dates)
    out = {}
    for case, spec in CASES.items():
        s0, s1 = pd.Timestamp(spec["start"][0]), pd.Timestamp(spec["start"][1])
        t0, t1 = pd.Timestamp(spec["target"][0]), pd.Timestamp(spec["target"][1])
        sel_s = np.array([(s0 <= d <= s1) for d in start_dates])
        per_model = {}
        for model, fc in forecasts.items():
            kind = kinds[model]
            truth = obs_trackB if model == "M6B" and obs_trackB is not None else obs
            rec = {"n_start_months": int(sel_s.sum()), "n_pairs": 0,
                   "cold_or_warm_hit_rate": None, "T_E": {}, "T34": {}}
            for extra in spec.get("extra_vars", ()):
                rec[extra] = {}
            for var in list(rec.keys()):
                if var in ("n_start_months", "n_pairs", "cold_or_warm_hit_rate"):
                    continue
                fv = extract_var(fc, kind, var, scales)
                if fv is None:
                    rec[var] = None
                    continue
                ens_l, obs_l, hit = [], [], []
                for j in np.flatnonzero(sel_s):
                    for l in range(Lmax):
                        tgt = start_dates[j] + pd.DateOffset(months=l + 1)
                        if not (t0 <= tgt <= t1) or tgt not in pos.index:
                            continue
                        q = int(pos[tgt])
                        y = truth[q, VAR_NAMES.index(var)]
                        if not np.isfinite(y):
                            continue
                        x = fv[j, :, l]
                        if not np.all(np.isfinite(x)):
                            continue
                        ens_l.append(x)
                        obs_l.append(y)
                        if var == "T_E":
                            hit.append(float((np.mean(x) * spec["sign"] > 0) == (y * spec["sign"] > 0)))
                if not ens_l:
                    rec[var] = None
                    continue
                X = np.asarray(ens_l)
                Y = np.asarray(obs_l)
                mu = X.mean(axis=1)
                lo, hi = np.quantile(X, 0.025, axis=1), np.quantile(X, 0.975, axis=1)
                rec[var] = {
                    "n_pairs": int(len(Y)),
                    "rmse": float(np.sqrt(np.mean((mu - Y) ** 2))),
                    "crps": float(np.mean(fair_crps(X, Y))),
                    "coverage95": float(np.mean((Y >= lo) & (Y <= hi))),
                    "bias": float(np.mean(mu - Y)),
                }
                if var == "T_E":
                    rec["n_pairs"] = int(len(Y))
                    rec["cold_or_warm_hit_rate"] = float(np.mean(hit)) if hit else None
            per_model[model] = rec
        out[case] = {"spec": spec, "models": per_model}
    return out


def reconstruction_diagnostics(assim: dict, truth: dict, dates: pd.DatetimeIndex,
                               models: tuple = ("M2", "M4", "M5", "M6")) -> dict:
    """RMSE / r / 95% coverage / posterior NLL of h_E,h_W,m_W vs GODAS truth."""
    d = pd.DatetimeIndex(dates)
    out = {}
    for pname, (a, b) in PERIODS.items():
        sel = (d >= pd.Timestamp(a)) & (d <= pd.Timestamp(b))
        per = {}
        for model in models:
            if model not in assim:
                continue
            A = assim[model]
            mu, cov = A["mean"], A["cov"]
            rec = {}
            for vname, idx in (("h_E", 2), ("h_W", 3), ("m_W", 5)):
                tv = truth[vname]
                valid = sel & np.isfinite(tv) & np.isfinite(mu[:, idx])
                if valid.sum() < 3:
                    rec[vname] = None
                    continue
                err = mu[valid, idx] - tv[valid]
                sd = np.sqrt(np.maximum(cov[valid, idx, idx], 1e-12))
                nll = float(np.mean(0.5 * (np.log(2.0 * np.pi * sd ** 2) + (err / sd) ** 2)))
                rec[vname] = {
                    "n": int(valid.sum()),
                    "rmse": float(np.sqrt(np.mean(err ** 2))),
                    "pearson_r": _acc(mu[valid, idx], tv[valid]),
                    "coverage95": float(np.mean(np.abs(err) <= 1.96 * sd)),
                    "posterior_nll": nll,
                }
            pi = A.get("pi")
            if pi is not None and pi.shape[1] >= 3:
                w2 = pi[sel, 2]
                w2 = w2[np.isfinite(w2)]
                rec["pi2_evolution"] = ({
                    "mean": float(np.mean(w2)), "std": float(np.std(w2)),
                    "min": float(np.min(w2)), "max": float(np.max(w2)),
                    "median": float(np.median(w2)), "n": int(w2.size),
                } if w2.size else None)
            per[model] = rec
        out[pname] = per
    return out


def _block_indices(n: int, b: int, rng: np.random.Generator) -> np.ndarray:
    nblk = int(math.ceil(n / b))
    starts = rng.integers(0, max(n - b + 1, 1), size=nblk)
    return np.concatenate([np.arange(s, s + b) for s in starts])[:n]


def moving_block_bootstrap(forecasts: dict, kinds: dict, obs: np.ndarray,
                           obs_dates: pd.DatetimeIndex, start_dates: pd.DatetimeIndex,
                           scales, ref: str = "M6",
                           leads: tuple = BOOT_LEADS, B: int = BOOT_B,
                           block: int = BOOT_BLOCK, seed: int = BOOT_SEED,
                           var: str = "T_E", obs_trackB: np.ndarray | None = None) -> dict:
    """Paired moving-block bootstrap for (ref - other) ACC/RMSE/CRPS differences."""
    pos = pd.Series(np.arange(len(obs_dates)), index=obs_dates)
    rng = np.random.default_rng(seed)
    out = {}
    models = [m for m in forecasts if m != ref and extract_var(forecasts[m], kinds[m], var, scales) is not None]
    fref = extract_var(forecasts[ref], kinds[ref], var, scales)
    for L in leads:
        yr = []
        for j, d in enumerate(start_dates):
            tgt = d + pd.DateOffset(months=L)
            q = pos.get(tgt, np.nan)
            yr.append(obs[int(q), VAR_NAMES.index(var)] if np.isfinite(q) else np.nan)
        yr = np.asarray(yr)
        ok = np.isfinite(yr)
        f0 = fref[:, :, L - 1]
        mu0 = np.mean(f0, axis=1)
        se0 = (mu0 - yr) ** 2
        cr0 = fair_crps(f0, yr)
        for m in models:
            obs_m = obs_trackB if m == "M6B" and obs_trackB is not None else obs
            yr_m = []
            for d in start_dates:
                tgt = d + pd.DateOffset(months=L)
                q = pos.get(tgt, np.nan)
                yr_m.append(obs_m[int(q), VAR_NAMES.index(var)] if np.isfinite(q) else np.nan)
            yr_m = np.asarray(yr_m)
            ok_m = np.isfinite(yr_m)
            fm = extract_var(forecasts[m], kinds[m], var, scales)[:, :, L - 1]
            mum = np.mean(fm, axis=1)
            sem = (mum - yr_m) ** 2
            crm = fair_crps(fm, yr_m)
            # Both members of the paired difference must be verified on the same
            # start months: M6 against its own track-A truth, M6B against track-B.
            ok_both = ok & ok_m
            d_acc, d_rmse, d_crps = [], [], []
            for _ in range(B):
                idx = _block_indices(int(ok_both.sum()), block, rng)
                ii = np.flatnonzero(ok_both)[idx]
                d_acc.append(_acc(mu0[ii], yr[ii]) - _acc(mum[ii], yr_m[ii]))
                d_rmse.append(math.sqrt(max(np.mean(se0[ii]), 0.0))
                              - math.sqrt(max(np.mean(sem[ii]), 0.0)))
                d_crps.append(float(np.mean(cr0[ii] - crm[ii])))
            entry = {}
            for nm, arr in (("dACC", d_acc), ("dRMSE", d_rmse), ("dCRPS", d_crps)):
                a = np.asarray(arr)
                a = a[np.isfinite(a)]
                lo, hi = (float(np.quantile(a, 0.025)), float(np.quantile(a, 0.975))) if a.size else (None, None)
                p = float(min(1.0, 2.0 * min(np.mean(a <= 0.0), np.mean(a >= 0.0)))) if a.size else None
                entry[nm] = {"mean": float(np.mean(a)) if a.size else None,
                             "ci95": [lo, hi], "p_two_sided": p,
                             "n_boot": int(a.size), "p_resolution": 1.0 / B}
            out[f"{ref}_minus_{m}_L{L}"] = entry
    return {"var": var, "ref": ref, "comparisons": out,
            "block_length": block, "B": B, "seed": seed,
            "T34_proxy_definition": "0.5*(T_E+T_C)",
            "I_dec_definition": "T_E/sigma_TE_1985_1994 - tau_x/sigma_tau_x_1985_1994"}


def evaluate_all(forecasts: dict, kinds: dict, obs: np.ndarray,
                 obs_dates: pd.DatetimeIndex, start_dates: pd.DatetimeIndex,
                 scales, assim: dict, truth: dict,
                 assim_dates: pd.DatetimeIndex,
                 Lmax: int = 24, boot_B: int = BOOT_B,
                 obs_trackB: np.ndarray | None = None,
                 obs_cpc: np.ndarray | None = None) -> dict:
    """One-call full evaluation; returns a JSON-serialisable dictionary."""
    scores = compute_scores(forecasts, kinds, obs, obs_dates, start_dates, scales, Lmax,
                            obs_trackB=obs_trackB)
    cpc = None
    if obs_cpc is not None:
        cpc = compute_scores(forecasts, kinds, obs_cpc, obs_dates, start_dates,
                             scales, Lmax, same_caliber_t34=False)
        cpc = {m: q["T34"] for m, q in cpc.items() if q.get("T34") is not None}
    return {
        "scores": scores,
        "T34_vs_cpc_nino34": cpc,
        "spb": spb_metrics(scores, start_dates, Lmax, forecasts=forecasts, kinds=kinds,
                           obs=obs, obs_dates=obs_dates, scales=scales,
                           obs_trackB=obs_trackB),
        "cases": case_studies(forecasts, kinds, obs, obs_dates, start_dates, scales, Lmax,
                              obs_trackB=obs_trackB),
        "reconstruction": reconstruction_diagnostics(assim, truth, assim_dates),
        "bootstrap": moving_block_bootstrap(forecasts, kinds, obs, obs_dates,
                                            start_dates, scales, B=boot_B,
                                            obs_trackB=obs_trackB),
        "definitions": {
            "ACC": "Pearson r of ensemble-mean forecast vs verifying anomaly over start months",
            "RMSE": "sqrt(mean((ensemble mean - obs)^2))",
            "CRPS": "unbiased fair CRPS = mean|x_i-y| - sum_{i<j}|x_i-x_j|/(n(n-1))",
            "SpreadSkill": "mean ensemble std / RMSE",
            "coverage95": "empirical 2.5--97.5% ensemble quantile coverage",
            "T34_proxy": "forecast and truth both 0.5*(T_E+T_C)",
            "I_dec": "T_E/sigma_TE_1985_1994 - tau_x/sigma_tau_x_1985_1994",
            "SPB": "ACC(m_target,L)-ACC(m_target,L-1), target months 3/4/5 vs 1/2/6-12",
            "bootstrap": "moving block b=12, B=2000, fixed seed, paired differences",
        },
    }

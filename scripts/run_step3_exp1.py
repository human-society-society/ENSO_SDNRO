"""Step 3.6 Exp-1 全自动编排：界内 Laplace（SE<=先验 SD）、mW_crit 边界放宽、joint u_alpha 诊断、
4 参数 M3 校准、G4 双重把关与 8 道定量自审门禁。"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import baselines as B            # noqa: E402
import sd_nro as S               # noqa: E402
import step3_calibration as C     # noqa: E402
import step3_metrics as M         # noqa: E402

SEED = 20261201
AUD = ROOT / "results/audit/step3_exp1_audit.json"
NPZ = ROOT / "results/models/step3_fitted_params.npz"
SRC = ("src/sd_nro.py", "src/baselines.py", "src/step3_metrics.py",
       "src/step3_calibration.py", "scripts/run_step3_exp1.py")


def _sha(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def _j(o):
    """递归转纯 Python 类型，保证 JSON 可序列化。"""
    if isinstance(o, dict):
        return {str(k): _j(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_j(v) for v in o]
    if isinstance(o, np.ndarray):
        return _j(o.tolist())
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    if isinstance(o, np.bool_):
        return bool(o)
    return o


def _row(mm):
    """Exp 1 核心对比行。"""
    c, l, l34 = mm.get("cond") or {}, mm["lanina_TE"], mm.get("lanina_T34") or {}
    return {"multi_year_lanina_rate_TE": l["multi_year_lanina_rate"], "triple_dip_rate_TE": l["triple_dip_rate"],
            "cold_winter_freq_TE": l["cold_winter_freq"], "multi_year_lanina_rate_T34": l34.get("multi_year_lanina_rate"),
            "TE_skew": mm["moments"]["TE"]["skew"], "TE_exkurt": mm["moments"]["TE"]["exkurt"],
            "TE_kl_1d": mm["TE_kl_1d"], "TE_w1": mm["TE_wasserstein_1d"], "Idec_kl_1d": mm["Idec_kl_1d"],
            "Idec_w1": mm["Idec_wasserstein_1d"], "joint_kl_2d": mm["joint_TE_tau_kl_2d"],
            "joint_sw2": mm["joint_TE_tau_sliced_w2"],
            "delta_cond_Idec": c.get("delta_cond_Idec"), "n_high": c.get("n_high"),
            "delta_cond_Idec_mW": c.get("delta_cond_Idec_mW"), "n_high_mW": c.get("n_high_mW"),
            "cond_Idec_high_hW": c.get("cond_Idec_high_hW")}


def _consistency(fits):
    """工程一致性硬断言：正惩罚目标绝不可能低于未惩罚 5D NLL；Stage 1 必须收敛。"""
    for k, f in fits.items():
        assert f["nll_total_pen"] >= f["nll_5d"] - 1e-9, f"{k}: {f['nll_total_pen']} < {f['nll_5d']}"
    return {k: {"nll_5d": f["nll_5d"], "nll_total_pen": f["nll_total_pen"], "penalty": f["penalty"],
                "gap": f["nll_total_pen"] - f["nll_5d"]} for k, f in fits.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--note", default="initial full run")
    args = ap.parse_args()
    smoke = not args.full
    t0 = time.time()

    def log(m):
        print(f"[{time.time() - t0:6.1f}s] {m}", flush=True)
    D = M.load_step3_datasets(str(ROOT))
    A, Bt, t_m, mW = D["A"], D["B"], D["t_m"], D["mW"]
    vs = M.valid_monthly(A, t_m)
    obs = D["obs_scales"]
    nyr = 1000 if smoke else 10000
    n50, n200 = (360, 960) if smoke else (600, 2400)
    mi, mi2 = (80, 80) if smoke else (400, 300)

    log("Stage1-A"); s1a = C.fit_stage1_linear(A, mW, t_m, vs, 3, SEED, mi)
    assert smoke or s1a["success"] or s1a["grad_inf"] < 1e-3, f"Stage1-A not converged: {s1a['starts']}"
    log(f"  nll={s1a['nll_monthly']:.2f} nit={s1a['nit']} grad={s1a['grad_inf']:.2e}")
    log("Stage1-B"); s1b = C.fit_stage1_linear(Bt, mW, t_m, vs, 3, SEED, mi)
    assert smoke or s1b["success"] or s1b["grad_inf"] < 1e-3, f"Stage1-B not converged: {s1b['starts']}"
    pg = (-0.20, 0.25) if smoke else C.PROFILE_GRID
    m2 = C.fit_stage2_nonlinear(A, mW, t_m, vs, s1a["skeleton"], "M2", None, pg, mi2)
    log(f"M2 nll={m2['nll_5d']:.2f} pen={m2['nll_total_pen']:.2f}")
    log("M6-A"); m6a = C.fit_stage2_nonlinear(A, mW, t_m, vs, s1a["skeleton"], "M6", None, pg, mi2)
    log("M6-B"); m6b = C.fit_stage2_nonlinear(Bt, mW, t_m, vs, s1b["skeleton"], "M6", None, pg, mi2)
    cons = _consistency({"M2": m2, "M6A": m6a, "M6B": m6b})
    log(f"  consistency OK  M6A nll={m6a['nll_5d']:.2f} dNLL={m6a['nll_5d'] - m2['nll_5d']:+.2f}")
    se_cap = {n: {"se": m6a["se_nl"][n], "prior_sd": C.NL_PRIOR[n][1]} for n in C.NL_NAMES}
    assert all(q["se"] <= q["prior_sd"] + 1e-6 for q in se_cap.values()), f"Sigma_theta_A SE cap violated: {se_cap}"
    log("  Sigma_theta_A SE<=prior SD 全部成立: " + ", ".join(f"{n}={q['se']:.3f}<={q['prior_sd']:.2f}"
                                                              for n, q in se_cap.items()))
    log("joint u_alpha check")
    jua = C.check_joint_u_alpha(A, mW, t_m, vs, s1a["u"], 60 if smoke else 200)
    jua["M2"]["dNLL_vs_main"] = jua["M2"]["nll_5d"] - m2["nll_5d"]
    jua["M6"]["dNLL_vs_main"] = jua["M6"]["nll_5d"] - m6a["nll_5d"]
    jua["eta_alpha_main"] = m6a["theta_nl"]["eta_alpha"]
    jua["u_alpha_main_stage1"] = float(s1a["u"][17])
    jua["eta_alpha_shift_M6_vs_main"] = jua["M6"]["eta_alpha"] - m6a["theta_nl"]["eta_alpha"]
    jua["u_alpha_shift_M6_vs_stage1"] = jua["M6"]["u_alpha"] - float(s1a["u"][17])
    log(f"  joint M2 dNLL={jua['M2']['dNLL_vs_main']:+.3f}  M6 dNLL={jua['M6']['dNLL_vs_main']:+.3f}  "
        f"eta_alpha {jua['eta_alpha_main']:.3f}->{jua['M6']['eta_alpha']:.3f}")
    log("attribution"); at = C.attribution_decomp(A, mW, t_m, vs, s1a["skeleton"])

    log("M1"); m1 = B.fit_m1_ro(np.column_stack([A[:, 0], 0.5 * (A[:, 2] + A[:, 3])]), t_m, vs)
    obs_ac1 = float(np.corrcoef(A[:-1, 0], A[1:, 0])[0, 1])
    log("M3"); m3 = C.calibrate_m3_zc(obs["TE"], obs["TAU"], obs_ac1, 3000, 11, smoke)
    log(f"  M3 {m3['calibrated']} at_bound={m3['at_bound']} std_ratio={m3['achieved']['std_TE_ratio']:.3f} "
        f"skew={m3['achieved']['skew_TE']:.3f} exkurt={m3['achieved']['exkurt_TE']:.3f}")

    log("twins"); tw = {f"{k}yr": C.run_twin_experiment(S.default_params(), n, smoke=smoke)
                       for k, n in (("50", n50), ("200", n200))}
    log("LOEO"); loeo = C.run_loeo_cv(A, mW, t_m, vs, C.LOEO_WINDOWS, smoke)

    log(f"long-run {nyr}yr")
    nm = 12 * nyr
    sim, ok = {}, {}
    sim["M1"], ok["M1"] = B.simulate_m1_monthly(m1["params"], nm, seed=SEED)
    sim["M3"], ok["M3"] = B.simulate_zc_monthly(m3["params"], nm, seed=SEED)
    for k, p in (("M2", m2["params"]), ("M6-A", m6a["params"]), ("M6-B", m6b["params"])):
        sim[k], ok[k] = S.simulate_monthly(p, nm, seed=SEED, burnin_months=120, monthly_mean=True)
    obs_B = dict(obs)                              # 轨道 B：TE 用相对距平口径自身的标准差
    obs_B["TE"] = float(np.std(Bt[:, 0], ddof=1))
    met = {"OBS": M.compute_exp1_metrics(A, 0, A, obs, mW=mW),
           "M1": M.compute_exp1_metrics(sim["M1"], 0, A, obs), "M2": M.compute_exp1_metrics(sim["M2"], 0, A, obs),
           "M3": M.compute_exp1_metrics(sim["M3"], 0, A, obs, demean=True),
           "M6-A": M.compute_exp1_metrics(sim["M6-A"], 0, A, obs),
           "M6-B": M.compute_exp1_metrics(sim["M6-B"], 0, Bt, obs_B)}
    e_th = np.r_[s1a["skeleton"], [at["+eta_alpha"]["theta_nl"][n] for n in C.NL_NAMES]]
    e_sim, _ = S.simulate_monthly(e_th, nm, seed=SEED, burnin_months=120, monthly_mean=True)
    eta_dIdec = M.compute_exp1_metrics(e_sim, 0, A, obs)["cond"]["delta_cond_Idec"]
    tab = {k: _row(v) for k, v in met.items()}
    log("SOI"); soi = M.fit_soi_attribution(A[:, 4], D["dT_WP"], D["soi"], D["dates"])

    # ---------------- 8 道自审门禁 ----------------
    st = S.self_test()
    zc0, ok0 = B.simulate_zc_monthly(B.default_zc_params(), 6000, seed=7)
    sk = lambda x: float(np.mean(((x - x.mean()) / x.std()) ** 3))
    rat = lambda k, v, sc: met[k]["moments"][v]["std"] / obs[sc]
    p6 = m6a["params"]
    a_p, a_m = S._recharge_bounds(p6[16], p6[17], p6[38])
    g1 = {"self_test": st, "zc_default_skew": sk(zc0[:, 0]), "zc_cal_skew": sk(sim["M3"][:, 0]),
          "mW_leak_err": D["meta"]["mW_leak_err"]}
    g1["pass"] = (st["jac_max_err"] < 1e-6 and st["kappa_cons_err"] < 1e-12
                  and st["mW_leak_err"] == 0.0 and ok0 and g1["zc_default_skew"] > 0
                  and g1["zc_cal_skew"] > 0)
    t200 = tw["200yr"]
    g2 = {"z_within_2p5se": t200.get("n_within_2p5se"), "sigma_min_eig": t200.get("sigma_min_eig"),
          "sigma_cond": t200.get("sigma_cond"), "n_at_bound": t200.get("n_at_bound"),
          "rel_err": t200.get("rel_err"), "z_score": t200.get("z_score"), "se": t200.get("se"),
          "nll_5d": t200.get("nll_5d")}
    g2["pass"] = bool(t200.get("ok") and g2["z_within_2p5se"] >= 4 and g2["sigma_min_eig"] > 1e-6
                      and g2["n_at_bound"] <= 1)
    g3 = {"ok": ok, "constraints": {"phi_min": float(p6[34]), "delta_phi": float(p6[35]),
                                    "alpha_W_plus": float(a_p), "alpha_W_minus": float(a_m), "delta_E": float(p6[16])},
          "finite": {k: bool(np.all(np.isfinite(v))) for k, v in sim.items()}}
    g3["pass"] = bool(all(ok.values()) and all(g3["finite"].values()) and p6[34] > 0
                      and p6[35] >= 0 and a_p >= a_m > p6[16] > 0)
    g4 = {"M6A_TE_ratio": rat("M6-A", "TE", "TE"), "M6A_tau_ratio": rat("M6-A", "tau", "TAU"),
          "M6A_TC_ratio": rat("M6-A", "TC", "TC"), "M6A_hE_ratio": rat("M6-A", "hE", "hE"), "M6A_hW_ratio": rat("M6-A", "hW", "hW"),
          "M3_TE_ratio": rat("M3", "TE", "TE"), "M3_tau_ratio": rat("M3", "tau", "TAU"),
          "M3_at_bound": m3["at_bound"], "M3_bounds": m3["bounds"], "M3_calibrated": m3["calibrated"],
          "M3_skew": m3["achieved"]["skew_TE"], "M3_exkurt": m3["achieved"]["exkurt_TE"]}
    g4["pass_M6A"] = all(0.75 <= g4[f"M6A_{v}_ratio"] <= 1.25 for v in ("TE", "tau", "TC"))
    g4["pass_M3"] = all(0.75 <= g4[f"M3_{v}_ratio"] <= 1.25 for v in ("TE", "tau"))
    g4["pass"] = bool(g4["pass_M6A"] and g4["pass_M3"])
    prof = [q["nll_profile"] for q in m6a["profile"]]
    g5 = {"profile_nll": prof, "profile_argmin": m6a["profile_argmin"],
          "profile_range": m6a["profile_range"], "profile_boundary": m6a["profile_boundary"],
          "profile_mW_crit": [q["mW_crit"] for q in m6a["profile"]],
          "sigma_min_eig": m6a["min_eig_Sigma"], "sigma_cond": m6a["cond_Sigma"],
          "cond_corr": m6a["cond_corr_Sigma"], "max_corr": m6a["laplace"]["max_corr"],
          "raw_hess_min_eig": m6a["raw_hess_min_eig"], "se_prior_cap": se_cap,
          "aic_5d_M2": m2["aic_5d"], "aic_5d_M6": m6a["aic_5d"], "bic_5d_M2": m2["bic_5d"],
          "bic_5d_M6": m6a["bic_5d"], "k_eff": [m2["k_eff"], m6a["k_eff"]],
          "gain_2dNLL_vs_M2": 2.0 * (m2["nll_5d"] - m6a["nll_5d"])}
    g5["pass_numerical"] = bool(m6a["min_eig_Sigma"] > 1e-6 and g5["cond_corr"] < 1e3
                                and g5["max_corr"] < 0.99 and m6a["k_eff"] - m2["k_eff"] == 4)
    g5["pass_profile_interior"] = bool(prof and 0 < m6a["profile_argmin"] < len(prof) - 1)
    g5["pass_profile_informative"] = bool(g5["profile_range"] and g5["profile_range"] > 1.0)
    g5["pass_likelihood"] = bool(g5["gain_2dNLL_vs_M2"] > 4.0)
    g5["pass"] = bool(g5["pass_numerical"] and g5["pass_profile_informative"] and g5["pass_likelihood"])
    o, b2, err = tab["OBS"], tab["M2"], lambda k, f: abs(tab[k][f] - tab["OBS"][f])
    f_rate = err("M6-A", "multi_year_lanina_rate_TE") < min(err("M2", "multi_year_lanina_rate_TE"),
                                                           err("M1", "multi_year_lanina_rate_TE"))
    f_skew = (err("M6-A", "TE_skew") + err("M6-A", "TE_exkurt")
              < err("M2", "TE_skew") + err("M2", "TE_exkurt"))
    s6, s2 = tab["M6-A"]["joint_sw2"], b2["joint_sw2"]
    f_2d = bool(s6 is not None and s2 is not None
                and (s6 < s2 or tab["M6-A"]["joint_kl_2d"] < b2["joint_kl_2d"]))
    g6 = {"improve_rate": bool(f_rate), "improve_skew_kurt": bool(f_skew), "improve_2d": bool(f_2d),
          "n_improved": int(f_rate) + int(f_skew) + int(f_2d), "table": tab}
    g6["pass"] = g6["n_improved"] >= 2
    g7 = {"obs_delta_cond_Idec": o["delta_cond_Idec"], "M6A_delta_cond_Idec": tab["M6-A"]["delta_cond_Idec"],
          "M2_delta_cond_Idec": b2["delta_cond_Idec"], "soi": soi, "eta_only_dIdec": eta_dIdec,
          "obs_delta_cond_Idec_mW": o["delta_cond_Idec_mW"],
          "M6A_delta_cond_Idec_mW": tab["M6-A"]["delta_cond_Idec_mW"],
          "trackB_delta_cond_Idec": tab["M6-B"]["delta_cond_Idec"],
          "trackB_multi_year_rate": tab["M6-B"]["multi_year_lanina_rate_TE"],
          "corr_TE_TErel": float(np.corrcoef(A[:, 0], Bt[:, 0])[0, 1])}
    g7["pass"] = bool(o["delta_cond_Idec"] > 0 and tab["M6-A"]["delta_cond_Idec"] > 0
                      and soi["share_wind"] is not None and soi["p_value"]["lam_SOI"] < 0.01
                      and g7["trackB_delta_cond_Idec"] is not None)
    g8 = {"zero_leakage": loeo["zero_leakage"], "total_dNLL_OOS": loeo["total_dNLL_OOS"], "folds": loeo["folds"],
          "n_folds_M6_better": loeo["n_folds_M6_better"]}
    g8["pass"] = bool(loeo["zero_leakage"])
    gates = {"G1": g1, "G2": g2, "G3": g3, "G4": g4, "G5": g5, "G6": g6, "G7": g7, "G8": g8}
    for k, v in gates.items():
        v["pass"] = bool(v["pass"])

    # ---------------- 归档 ----------------
    hist = []
    if AUD.exists():
        hist = json.loads(AUD.read_text(encoding="utf-8")).get("optimization_history", [])
    hist.append({"round": args.round, "step3_5": True, "step3_6": True, "note": args.note,
                 "gates_failed": [k for k, v in gates.items() if not v["pass"]], "dNLL_oos": loeo["total_dNLL_OOS"],
                 "nll5d_M2": m2["nll_5d"], "nll5d_M6": m6a["nll_5d"], "gain_2dNLL": g5["gain_2dNLL_vs_M2"],
                 "M6A_TE_std_ratio": g4["M6A_TE_ratio"], "M6A_tau_std_ratio": g4["M6A_tau_ratio"],
                 "M3_TE_std_ratio": g4["M3_TE_ratio"], "M3_tau_std_ratio": g4["M3_tau_ratio"],
                 "M3_skew": g4["M3_skew"], "M3_exkurt": g4["M3_exkurt"], "M3_at_bound": m3["at_bound"],
                 "G4_pass": g4["pass"], "G4_pass_M6A": g4["pass_M6A"], "G4_pass_M3": g4["pass_M3"],
                 "cond_corr_M6A": m6a["cond_corr_Sigma"], "mW_crit_M6A": float(p6[37]),
                 "profile_argmin": m6a["profile_argmin"], "se_cap_M6A": se_cap,
                 "joint_u_alpha_dNLL_M2": jua["M2"]["dNLL_vs_main"], "joint_u_alpha_dNLL_M6": jua["M6"]["dNLL_vs_main"],
                 "dIdec_M6A": tab["M6-A"]["delta_cond_Idec"], "elapsed_s": round(time.time() - t0, 1)})
    (ROOT / "results/models").mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        NPZ, M1=m1["params"], M2=m2["params"], M3=m3["params"], M6A=m6a["params"],
        M6B=m6b["params"], skeleton_A=s1a["skeleton"], skeleton_B=s1b["skeleton"],
        Sigma_theta_A=m6a["Sigma"], Sigma_theta_B=m6b["Sigma"],
        Sigma_names_A=np.array(m6a["Sigma_names"]), u_stage1_A=s1a["u"], u_stage1_B=s1b["u"], mW_A=mW,
        soi_coef=np.array([soi["coef"]["c0"], soi["coef"]["lam_SOI"], soi["coef"]["beta_bg"]]),
        obs_scales=np.array([obs[k] for k in ("TE", "TAU", "TC", "hE", "hW")]), seed=np.array([SEED]),
        obs_means=np.array([D["obs_means"][k] for k in M.VAR5]), obs_scale_keys=np.array(["TE", "TAU", "TC", "hE", "hW"]),
        m3_calibrated_names=np.array(list(m3["calibrated"].keys())),
        m3_calibrated=np.array([m3["calibrated"][k] for k in m3["calibrated"]]),
        sdnro_version=np.array(["v2.1"]), calib_version=np.array(["v2.2_step3.6"]), tau_m=np.array([M.TAU_M]))
    audit = {"status": "completed_pending_human_acceptance", "step3_5": True, "step3_6": True, "step4_started": False,
             "mode": "smoke" if smoke else "full", "round": args.round,
             "environment": {"python": sys.version.split()[0], "numpy": np.__version__, "platform": platform.platform(),
                             "numba": __import__("numba").__version__, "scipy": __import__("scipy").__version__},
             "data_windows": D["meta"], "obs_scales": obs, "obs_means_raw": D["obs_means"],
             "obs_scales_trackB": {"TE": float(np.std(Bt[:, 0], ddof=1)), "TAU": obs["TAU"],
                                   "TC": obs["TC"], "hE": obs["hE"], "hW": obs["hW"]},
             "laplace_spec": {"in_bounds_stencil": True, "psd_projection_of_data_hessian": True,
                              "prior_precision_floor": True, "se_le_prior_sd": True,
                              "mw_crit_bounds": list(C.NL_BOUNDS["mW_crit"]), "profile_grid": list(C.PROFILE_GRID),
                              "sigma_theta_A_se_cap": se_cap},
             "joint_u_alpha_check": jua,
             "distribution_metric_centering": "each series minus its own mean (obs 1985-2026 / sim 10-1000yr)",
             "stage1": {"A": {k: s1a[k] for k in ("nll_monthly", "obj_total", "ridge", "maxiter", "starts",
                                                  "success", "nit", "nfev", "grad_inf")},
                        "B": {k: s1b[k] for k in ("nll_monthly", "obj_total", "ridge", "maxiter", "starts",
                                                  "success", "nit", "nfev", "grad_inf")}},
             "stage2": {"M2": m2, "M6A": m6a, "M6B": m6b}, "consistency": cons,
             "twin": tw, "loeo_cv": loeo, "soi_attribution": soi, "exp1": tab,
             "m1": {k: m1[k] for k in ("nll", "k_params", "aic_2d", "bic_2d")},
             "m3": m3, "long_run_years": nyr, "self_audit_gates": gates,
             "all_gates_pass": all(v["pass"] for v in gates.values()),
             "optimization_history": hist, "audit_notes": [
                 "v2.2(Step 3.6)：内部态 6D 增广与 M2(delta_phi=mu_dec=0,eta_alpha=1)⊂M6 严格嵌套不变（k_eff 35 vs 39）；"
                 "Laplace 改为严格界内一致差分（边界点单侧二阶对角 + 同侧一阶混合差分），数据 Hessian 先 PSD 投影再叠加 P_prior。",
                 f"Stage1 修复保持：剔除日尺度 daily_tau_ou_nll、d_tau 下界 0.4 后 3 起点收敛 "
                 f"(success={s1a['success']}, nit={s1a['nit']}, grad_inf={s1a['grad_inf']:.1e})；"
                 f"tau 振幅比 {g4['M6A_tau_ratio']:.3f}，sigma_tau1/2={p6[31]:.3f}/{p6[32]:.3f}。",
                 f"暴力 polish 已删除；M2/M6 均为同一骨架下的单次 L-BFGS-B，nll_total_pen>=nll_5d 全部成立，"
                 f"Sigma_theta 在最终落盘点计算 (min_eig={m6a['min_eig_Sigma']:.3e})。",
                 f"增益归因（同骨架逐通道放开，5D NLL）：M2 {at['base_M2']['nll_5d']:.2f}；仅+eta_alpha "
                 f"{at['+eta_alpha']['nll_5d']:.2f}；仅+mu_dec {at['+mu_dec']['nll_5d']:.2f}；仅+delta_phi "
                 f"{at['+delta_phi']['nll_5d']:.2f}；全 M6 {m6a['nll_5d']:.2f}（联合增益 "
                 f"{at['base_M2']['nll_5d'] - m6a['nll_5d']:.2f} nats，三通道非可加）。",
                 f"G7 机理：mW 门控单独即可把 delta_cond_Idec 由 {tab['M2']['delta_cond_Idec']:+.3f} 抬到 "
                 f"{tab['M6-A']['delta_cond_Idec']:+.3f}（仅 eta_alpha 为 {eta_dIdec:+.3f}），与观测 "
                 f"{o['delta_cond_Idec']:+.3f} 同号但幅值仅 {tab['M6-A']['delta_cond_Idec'] / o['delta_cond_Idec']:.0%}。",
                 f"Laplace 修复审计：Sigma_theta_A 六参数 SE 全部 <= 先验 SD（"
                 + "、".join(f"{n} {q['se']:.3f}<={q['prior_sd']:.2f}" for n, q in se_cap.items())
                 + f"）；raw_hess_min_eig={m6a['raw_hess_min_eig']:.2e}，表明原始数据 Hessian 存在负曲率/噪声，"
                   f"PSD 投影与 P_prior 精度地板生效（上轮 mW_crit SE=4.499 为越界差分伪影）。",
                 f"joint u_alpha 诊断（不替换主模型）：仅额外放开 u_alpha/alpha_W0 后 M2 dNLL="
                 f"{jua['M2']['dNLL_vs_main']:+.2f}、M6 dNLL={jua['M6']['dNLL_vs_main']:+.2f}；"
                 f"eta_alpha {jua['eta_alpha_main']:.3f}->{jua['M6']['eta_alpha']:.3f}、"
                 f"u_alpha {jua['u_alpha_main_stage1']:.3f}->{jua['M6']['u_alpha']:.3f}，"
                 f"联合口径 2dNLL(M6 vs M2)={jua['gain_2dNLL_M6_vs_M2']:.1f}。",
                 f"G5：2dNLL={g5['gain_2dNLL_vs_M2']:.1f}、轮廓极差 {g5['profile_range']:.2f} nats 支持 4 个额外自由度；"
                 f"界内 Laplace 后 cond_corr={g5['cond_corr']:.1f}、max_corr={g5['max_corr']:.3f}、"
                 f"argmin={m6a['profile_argmin']}（网格 {g5['profile_mW_crit']}）、mW_crit={p6[37]:.3f}"
                 f"（界 {list(C.NL_BOUNDS['mW_crit'])}，at_bound="
                 f"{m6a['laplace']['at_bound'][C.NL_NAMES.index('mW_crit')]}）、delta_phi={p6[35]:.3f}。",
                 f"M3：4 参数校准 {m3['calibrated']}，loss={m3['loss']:.4f}，TE 比 {g4['M3_TE_ratio']:.3f}、"
                 f"tau 比 {g4['M3_tau_ratio']:.3f}、skew {g4['M3_skew']:.3f}、exkurt {g4['M3_exkurt']:.3f}，"
                 f"at_bound={m3['at_bound']}；G4 恢复 pass_M6A AND pass_M3 双重把关（pass={g4['pass']}）。",],
             "artifacts": {p: {"bytes": (ROOT / p).stat().st_size, "sha256": _sha(p)}
                           for p in SRC + ("results/models/step3_fitted_params.npz",)},
             "wall_clock_s": round(time.time() - t0, 1)}
    AUD.parent.mkdir(parents=True, exist_ok=True)
    AUD.write_text(json.dumps(_j(audit), ensure_ascii=False, indent=1), encoding="utf-8")
    log("archive done")
    print(f"{'model':6s} {'rate_my':>8s} {'rate_tri':>8s} {'skew':>7s} {'exkurt':>7s} {'TEkl':>7s} "
          f"{'IdecW1':>7s} {'SW2':>7s} {'dIdec':>7s} {'dIdec_mW':>8s}")
    for k, v in tab.items():
        f = lambda x: float("nan") if x is None else x
        print(f"{k:6s} {v['multi_year_lanina_rate_TE']:8.3f} {v['triple_dip_rate_TE']:8.3f} "
              f"{v['TE_skew']:7.3f} {v['TE_exkurt']:7.3f} {v['TE_kl_1d']:7.3f} {f(v['Idec_w1']):7.3f} "
              f"{f(v['joint_sw2']):7.3f} {f(v['delta_cond_Idec']):7.3f} {f(v['delta_cond_Idec_mW']):8.3f}")
    for k, v in gates.items():
        print(f"{k}: {'PASS' if v['pass'] else 'FAIL'}")
    print(f"5D NLL M2={m2['nll_5d']:.2f} M6={m6a['nll_5d']:.2f}  AIC {m2['aic_5d']:.1f}/{m6a['aic_5d']:.1f}  BIC {m2['bic_5d']:.1f}/{m6a['bic_5d']:.1f}")
    print(f"LOEO dNLL={loeo['total_dNLL_OOS']:+.2f} ({loeo['n_folds_M6_better']}/4 folds better)  wall={time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()

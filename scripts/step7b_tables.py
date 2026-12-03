# -*- coding: utf-8 -*-
"""Step 7B 出版级表格（3 主表 + 4 SI 附表），每表同时输出 .csv 与 booktabs .tex。

所有数值单元格一律取自 REG（冻结来源登记），小数位与来源一致。
"""
from __future__ import annotations

import numpy as np

from step7b_common import LBL, REG, TABDIR, SITABDIR, write_table


def _f(x, nd=3):
    return f"{float(x):.{nd}f}"


# ===========================================================================
# Table 1 — 模型标定与气候分布
# ===========================================================================
def table1(A):
    au3 = A.au3
    st = au3["stage2"]
    exp1 = au3["exp1"]
    # 2D Linear RO AIC/BIC（m1 节点；先登记后引用）
    REG.reg("tab1_aic_M1", "Table 1", A.au3["m1"]["aic_2d"], "nats", 1,
            "json:results/audit/step3_exp1_audit.json#m1.aic_2d", "2D Linear RO AIC")
    REG.reg("tab1_bic_M1", "Table 1", A.au3["m1"]["bic_2d"], "nats", 1,
            "json:results/audit/step3_exp1_audit.json#m1.bic_2d", "2D Linear RO BIC")
    rows = []
    spec = [
        # (显示名, stage2键或None, exp1键, 备注)
        ("SD-NRO (IMM-CGNS, Mode A)", "M6A", "M6-A", "full 39-param posterior"),
        ("SD-NRO (Mode B)", "M6B", "M6-B", "alternative posterior mode"),
        ("Static 5D RO", "M2", "M2", "nested null ($\\Delta\\phi=\\mu_{dec}=0, \\eta_\\alpha=1$)"),
        ("2D Linear RO", None, "M1", "10-param linear recharge oscillator"),
        ("1D ZC Analog", None, "M3", "4-param moment-calibrated analog"),
    ]
    for disp, sk, ek, note in spec:
        if sk is not None:
            nll = st[sk]["nll_5d"]
            aic = st[sk]["aic_5d"]
            bic = st[sk]["bic_5d"]
            REG.reg(f"tab1_nll_{sk}", "Table 1", nll, "nats", 2,
                    f"json:results/audit/step3_exp1_audit.json#stage2.{sk}.nll_5d",
                    f"{disp} 5D-NLL")
            REG.reg(f"tab1_aic_{sk}", "Table 1", aic, "nats", 1,
                    f"json:results/audit/step3_exp1_audit.json#stage2.{sk}.aic_5d",
                    f"{disp} AIC")
            REG.reg(f"tab1_bic_{sk}", "Table 1", bic, "nats", 1,
                    f"json:results/audit/step3_exp1_audit.json#stage2.{sk}.bic_5d",
                    f"{disp} BIC")
            nll_s, aic_s, bic_s = REG.fmt(f"tab1_nll_{sk}"), REG.fmt(f"tab1_aic_{sk}"), REG.fmt(f"tab1_bic_{sk}")
        elif disp == "2D Linear RO":
            nll_s, aic_s, bic_s = "—", REG.fmt("tab1_aic_M1"), REG.fmt("tab1_bic_M1")
        else:
            nll_s, aic_s, bic_s = "—", "—", "—"
        e = exp1[ek]
        for metric, tag in (("multi_year_lanina_rate_TE", "rate"), ("triple_dip_rate_TE", "triple"),
                            ("TE_skew", "skew"), ("TE_kl_1d", "kl"), ("joint_sw2", "sw2"),
                            ("delta_cond_Idec", "dIdec")):
            v = e[metric]
            if v is not None:
                REG.reg(f"tab1_{tag}_{ek}", "Table 1", v, "dimensionless", 3,
                        f"json:results/audit/step3_exp1_audit.json#exp1.{ek}.{metric}",
                        f"{disp} {metric}")
        rows.append([
            disp, nll_s, aic_s, bic_s,
            REG.fmt(f"tab1_rate_{ek}"), REG.fmt(f"tab1_triple_{ek}"),
            REG.fmt(f"tab1_skew_{ek}"), REG.fmt(f"tab1_kl_{ek}"),
            REG.fmt(f"tab1_sw2_{ek}") if e["joint_sw2"] is not None else "—",
            REG.fmt(f"tab1_dIdec_{ek}") if e["delta_cond_Idec"] is not None else "—",
        ])
    # 2D Linear RO AIC/BIC 已在循环前登记
    # 观测行
    obs = exp1["OBS"]
    for metric, tag in (("multi_year_lanina_rate_TE", "rate"), ("triple_dip_rate_TE", "triple"),
                        ("TE_skew", "skew"), ("delta_cond_Idec", "dIdec")):
        REG.reg(f"tab1_{tag}_OBS", "Table 1", obs[metric], "dimensionless", 3,
                f"json:results/audit/step3_exp1_audit.json#exp1.OBS.{metric}",
                f"Observed {metric}")
    rows.insert(0, ["Observed", "—", "—", "—",
                    REG.fmt("tab1_rate_OBS"), REG.fmt("tab1_triple_OBS"),
                    REG.fmt("tab1_skew_OBS"), "—", "0 (by definition)",
                    REG.fmt("tab1_dIdec_OBS")])
    # LOEO 与嵌套增益注记数值登记
    REG.reg("tab1_loeo_dNLL", "Table 1", au3["loeo_cv"]["total_dNLL_OOS"], "nats", 2,
            "json:results/audit/step3_exp1_audit.json#loeo_cv.total_dNLL_OOS",
            "LOEO 4 折样本外 dNLL（M6 相对 M2，3/4 折更优）")
    REG.reg("tab1_M3_TE_ratio", "Table 1", au3["self_audit_gates"]["G4"]["M3_TE_ratio"],
            "dimensionless", 3,
            "json:results/audit/step3_exp1_audit.json#self_audit_gates.G4.M3_TE_ratio",
            "1D ZC Analog 10,000-yr Exp 1 T_E 振幅比权威上限 (0.609)")
    header = ["Model", "5D-NLL (nats)", "AIC", "BIC", "Multi-yr La Niña rate",
              "Triple-dip rate", "Skew(T$_E$)", "KL$_{1D}$(T$_E$)", "SW$_2$", "$\\Delta I_{dec}$"]
    tex_header = ["Model", "5D-NLL (nats)", "AIC", "BIC", "Multi-yr La Niña rate",
                  "Triple-dip rate", "Skew($T_E$)", "KL$_{1D}$($T_E$)", "SW$_2$", "$\\Delta I_{dec}$"]
    caption = ("Model calibration and 10,000-year climatology. "
               "Observed rates use the 1985–2026 index record; model rates use 10,000-year "
               "ensembles (120,000 months, monthly mean). NLL/AIC/BIC are the 5D transfer-likelihood "
               "values (2D Linear RO reports its own 2D information criteria). "
               f"LOEO 4-fold out-of-sample $\\Delta$NLL (SD-NRO vs Static 5D RO) = "
               f"{REG.fmt('tab1_loeo_dNLL')} nats (better in 3/4 folds). "
               "KL$_{1D}$ and SW$_2$ are centered distribution distances to the observed "
               "T$_E$ / joint (T$_E$, I$_{dec}$) marginals. The 1D ZC analog carries a frozen "
               f"structural amplitude cap of {REG.fmt('tab1_M3_TE_ratio')} x on T$_E$ "
               "(fixed tanh subsurface parameterization), so its rates and distances are "
               "reported as a lower bound on structural skill.")
    write_table(TABDIR / "Table1_Model_Calibration_and_Climatology", header, rows,
                caption, "tab:table1", colspec="lrrrrrrrrr", tex_header=tex_header)


# ===========================================================================
# Table 2 — 因果回报与外部基线
# ===========================================================================
def table2(A):
    ms = A.au7a["taskA"]["metrics_all_systems"]
    pc = A.au7a["taskA"]["paired_comparisons_M6_minus_X"]["spring_starts_JFMAM"]
    rows = []
    spec = [("M6", "SD-NRO (IMM-CGNS)"), ("M2", "Static 5D RO"),
            ("M1", "2D Linear RO"), ("E2_tau1", "5D LIM"), ("E1", "Damped AR(1)")]
    for key, name in spec:
        for L in (3, 6, 9, 12):
            e = ms[key]["T_E"][f"L{L}"]
            REG.reg(f"tab2_acc_{key}_L{L}", "Table 2", e["acc"], "dimensionless", 3,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.{key}.T_E.L{L}.acc",
                    f"{name} T$_E$ ACC @ L={L}")
            REG.reg(f"tab2_rmse_{key}_L{L}", "Table 2", e["rmse"], "K", 3,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.{key}.T_E.L{L}.rmse",
                    f"{name} T$_E$ RMSE @ L={L}")
            REG.reg(f"tab2_crps_{key}_L{L}", "Table 2", e["crps_gauss"], "K", 3,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.{key}.T_E.L{L}.crps_gauss",
                    f"{name} T$_E$ CRPS_Gauss @ L={L}")
            REG.reg(f"tab2_cov_{key}_L{L}", "Table 2", e["coverage_gauss"], "dimensionless", 3,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.{key}.T_E.L{L}.coverage_gauss",
                    f"{name} T$_E$ Gaussian 95% coverage @ L={L}")
            rows.append([name, str(L), REG.fmt(f"tab2_acc_{key}_L{L}"),
                         REG.fmt(f"tab2_rmse_{key}_L{L}"),
                         REG.fmt(f"tab2_crps_{key}_L{L}"),
                         REG.fmt(f"tab2_cov_{key}_L{L}")])
    dacc = pc["M6_minus_M2|I_dec|L6"]["dACC"]
    REG.reg("tab2_spring_dacc", "Table 2", dacc["mean"], "dimensionless", 3,
            "json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.spring_starts_JFMAM.M6_minus_M2|I_dec|L6.dACC.mean",
            "春季起报 I_dec|L6：SD-NRO − Static 5D RO ΔACC")
    REG.reg("tab2_spring_p", "Table 2", dacc["p_two_sided"], "dimensionless", 3,
            "json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.spring_starts_JFMAM.M6_minus_M2|I_dec|L6.dACC.p_two_sided",
            "春季 I_dec|L6 增益双侧 p 值")
    header = ["System", "Lead L (months)", "ACC", "RMSE (K)", "CRPS$_{Gauss}$ (K)", "Coverage$_{95}$"]
    tex_header = ["System", "Lead $L$ (months)", "ACC", "RMSE (K)", "CRPS$_{Gauss}$ (K)", "Coverage$_{95}$"]
    caption = ("Causal hindcast verification 1995–2026 (373 start months, 100 members, "
               "strict zero-future-leakage). ACC/RMSE/CRPS/coverage for T$_E$ at leads "
               "L = 3, 6, 9, 12 months. CRPS$_{Gauss}$ is the analytic Gaussian score "
               "computed from each system's ensemble mean/std; it is deliberately distinct "
               "from the member-level fair-CRPS frozen in the assimilation audit (the two "
               "must never be interchanged). External baselines (5D LIM, Damped AR(1)) were "
               "refit causally at 16 nodes with the identical training windows. "
               f"Spring-start (JFMAM) I$_{{dec}}$|L6: SD-NRO minus Static 5D RO "
               f"$\\Delta$ACC = +{REG.fmt('tab2_spring_dacc')} "
               f"(p = {REG.fmt('tab2_spring_p')}, moving-block bootstrap, block = 12, B = 2000).")
    write_table(TABDIR / "Table2_Causal_Hindcast_and_External_Baselines", header, rows,
                caption, "tab:table2", colspec="lrrrrr", tex_header=tex_header)


# ===========================================================================
# Table 3 — CNOP 与观测目标选定摘要
# ===========================================================================
def table3(A):
    au5 = A.au5
    au56 = A.au56
    au7a = A.au7a
    au6 = A.au6
    rows = []
    # Block 1: 9 组主矩阵
    for bg in ("B1", "B2", "B3"):
        for obj in ("enso", "dec", "cvar"):
            share = au5["physics_diagnostics"]["energy_shares"][f"{bg}_{obj}_I_I"]["subsurface_hE_hW_mW"]
            REG.reg(f"tab3_share_{bg}_{obj}", "Table 3", share, "dimensionless", 3,
                    f"json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.{bg}_{obj}_I_I.subsurface_hE_hW_mW",
                    f"{bg} {obj}: CNOP-I 次表层能量占比")
            if obj in ("enso", "dec"):
                g = au5["lsv_comparison"][f"{bg}_{obj}_I"]["gamma_NL"]
                REG.reg(f"tab3_gamma_{bg}_{obj}", "Table 3", g, "dimensionless", 3,
                        f"json:results/audit/step5_exp3_audit.json#lsv_comparison.{bg}_{obj}_I.gamma_NL",
                        f"{bg} {obj}: 非线性放大 γ_NL(τ=9)")
                g_s = REG.fmt(f"tab3_gamma_{bg}_{obj}")
            else:
                g_s = "—"
            sip = au56["check_A_cvar_caliber"]["groups"][f"{bg}_{obj}"]["S_IP_RMS_obj"]
            REG.reg(f"tab3_sip_{bg}_{obj}", "Table 3", sip, "dimensionless", 4,
                    f"json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.{bg}_{obj}.S_IP_RMS_obj",
                    f"{bg} {obj}: Step 5.6 权威协同度 sqrt(CVaR) 口径")
            rows.append([f"{LBL[bg]} — {LBL[obj]}", REG.fmt(f"tab3_share_{bg}_{obj}"),
                         g_s, REG.fmt(f"tab3_sip_{bg}_{obj}")])
    # Block 2: TAO 退化西太缺测危害比（从冻结 50 组 OSSE 独立整簇自助计算危害比自身 95% CI）
    g4 = au6["self_audit_gates"]["S6-G4_asymmetry_diagnostic"]
    hr = g4["hazard_ratio_west_over_equal_count_random"]
    _z4a = A.z4a
    _tr = _z4a["t4b/truth"].astype(np.float64)[:, int(_z4a["t4b/n_warm"]):int(_z4a["t4b/n_assim"]), 3]
    _mf = _z4a["t4b/MC_full_core67/M6/mean"].astype(np.float64)[:, int(_z4a["t4b/n_warm"]):int(_z4a["t4b/n_assim"]), 3]
    _mw = _z4a["t4b/MC_west_drop/M6/mean"].astype(np.float64)[:, int(_z4a["t4b/n_warm"]):int(_z4a["t4b/n_assim"]), 3]
    _mr = _z4a["t4b/MC_rand_match_west/M6/mean"].astype(np.float64)[:, int(_z4a["t4b/n_warm"]):int(_z4a["t4b/n_assim"]), 3]
    _rf = np.sqrt(np.mean((_mf - _tr) ** 2, axis=1))
    _rw = np.sqrt(np.mean((_mw - _tr) ** 2, axis=1))
    _rr = np.sqrt(np.mean((_mr - _tr) ** 2, axis=1))
    _rng_hr = np.random.default_rng(20261212)
    _idx_hr = _rng_hr.integers(0, _tr.shape[0], size=(2000, _tr.shape[0]))
    _b_hr = (_rw[_idx_hr].mean(axis=1) - _rf[_idx_hr].mean(axis=1)) / (_rr[_idx_hr].mean(axis=1) - _rf[_idx_hr].mean(axis=1))
    hr_lo, hr_hi = float(np.quantile(_b_hr, 0.025)), float(np.quantile(_b_hr, 0.975))
    REG.reg("tab3_hazard", "Table 3", hr, "dimensionless", 2,
            "json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.hazard_ratio_west_over_equal_count_random",
            "TAO Degradation: 西太缺测相对等站数随机缺测的 h_W 危害比")
    REG.reg("tab3_hazard_ci_lo", "Table 3", hr_lo, "dimensionless", 2,
            "calc:step6_exp4_osse_results.npz 50-group whole-cluster bootstrap(B=2000,seed=20261212) hazard_ratio q025",
            "TAO Degradation: 危害比自身 95% 整簇自助 CI 下界")
    REG.reg("tab3_hazard_ci_hi", "Table 3", hr_hi, "dimensionless", 2,
            "calc:step6_exp4_osse_results.npz 50-group whole-cluster bootstrap(B=2000,seed=20261212) hazard_ratio q975",
            "TAO Degradation: 危害比自身 95% 整簇自助 CI 上界")
    rows.append(["TAO Degradation: West-drop hazard ratio (h$_W$ recon, 50-group MC)",
                 f"{REG.fmt('tab3_hazard')} [95% CI {REG.fmt('tab3_hazard_ci_lo')}, {REG.fmt('tab3_hazard_ci_hi')}], p < 0.0005", "—", "—"])
    # Block 3: Exp 5 紧预算 k=1,3 绝对差值 Pareto + p
    tc = au7a["taskC"]
    pareto = tc["exp5_pareto_absolute_deltas"]
    boot = au6["exp5"]["osse"]["bootstrap"]
    for sk, nm in (("P0", "Random"), ("P1", "Uniform Grid"), ("P2", "OI-Trace"),
                   ("P3", "LSV-Targeted"), ("P4", "CNOP-ENSO"),
                   ("P5a", "CNOP-Decoupling"), ("P5b", "CNOP-Adaptive")):
        key = {"P0": "P0_Random", "P1": "P1_Uniform_Grid", "P2": "P2_Trace_OI",
               "P3": "P3_LSV_Targeted", "P4": "P4_CNOP_ENSO",
               "P5a": "P5a_CNOP_Dec_pure", "P5b": "P5b_CNOP_Adaptive_Switch"}[sk]
        cells = [f"TPOS Targeting: {nm}"]
        for k in ("1", "3"):
            dte = pareto[key][k]["forecast|T_E|L6"]["dRMSE_vs_deg"]
            dhw = pareto[key][k]["recon|h_W"]["dRMSE_vs_deg"]
            REG.reg(f"tab3_pareto_TE_{sk}_k{k}", "Table 3", dte, "K", 4,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.{key}.{k}.forecast|T_E|L6.dRMSE_vs_deg",
                    f"Exp 5 {nm} k={k}: T_E|L6 ΔRMSE vs 退化基座（K）")
            REG.reg(f"tab3_pareto_hW_{sk}_k{k}", "Table 3", dhw, "m", 3,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.{key}.{k}.recon|h_W.dRMSE_vs_deg",
                    f"Exp 5 {nm} k={k}: h_W ΔRMSE vs 退化基座（内部 ×10 → m）", convert=10.0)
            cells.append(f"T$_E$ {REG.fmt(f'tab3_pareto_TE_{sk}_k{k}')} K / "
                         f"h$_W$ {REG.fmt(f'tab3_pareto_hW_{sk}_k{k}')} m")
        # p 值（CNOP 策略 vs Random，T_E|L6 sq_err）
        if sk in ("P4", "P5a", "P5b"):
            pv = boot[{"P4": "P4_CNOP_ENSO", "P5a": "P5a_CNOP_Dec_pure",
                       "P5b": "P5b_CNOP_Adaptive_Switch"}[sk]]["P0_Random"]["3"]["T_E|L6|sq_err"]["p_value"]
            REG.reg(f"tab3_p_{sk}", "Table 3", pv, "dimensionless", 4,
                    f"json:results/audit/step6_exp4_exp5_audit.json#exp5.osse.bootstrap.{ {'P4':'P4_CNOP_ENSO','P5a':'P5a_CNOP_Dec_pure','P5b':'P5b_CNOP_Adaptive_Switch'}[sk] }.P0_Random.3.T_E|L6|sq_err.p_value",
                    f"Exp 5 {nm} k=3 预报改善 vs Random 的整簇自助 p 值（p_floor=0.0005）")
            p_s = f"p {REG.fmt(f'tab3_p_{sk}')}" + (" (<0.0005)" if pv == 0.0 else "")
        else:
            p_s = "—"
        cells.append(p_s)
        rows.append(cells)
    header = ["Group / experiment", "Subsurface share / k=1 Pareto",
              "$\\gamma_{NL}$ ($\\tau$=9) / k=3 Pareto",
              "$S_{IP}^{RMS,obj}$ / k=3 p vs Random"]
    tex_header = ["Group / experiment", "Subsurface share / $k=1$ Pareto",
                  "$\\gamma_{NL}$ ($\\tau=9$) / $k=3$ Pareto",
                  "$S_{IP}^{RMS,obj}$ / $k=3$ $p$ vs Random"]
    caption = ("CNOP and observation-targeting summary. Block 1: CNOP-I subsurface "
               "(h$_E$, h$_W$, m$_W$) energy share, nonlinear amplification at $\\tau$=9 "
               "months, and the authoritative synergy "
               "$S_{IP}^{RMS,obj} = (\\sqrt{J_{IP}} - \\sqrt{J_I} - \\sqrt{J_P}) / "
               "(\\sqrt{J_I} + \\sqrt{J_P})$ (for the CVaR rows this is the sqrt(CVaR) "
               "caliber; all three CVaR values are negative). Block 2: TAO degradation west-drop "
               "hazard ratio with 95% cluster-bootstrap CI. Block 3: TPOS targeting tight-budget "
               "Pareto absolute deltas vs the degraded baseline (negative = improvement), "
               "with k=1/k=3 forecast T$_E$|L6 and reconstruction h$_W$ values and the "
               "k=3 cluster-bootstrap p against Random (p-floor 0.0005).")
    write_table(TABDIR / "Table3_CNOP_and_Observation_Targeting_Summary", header, rows,
                caption, "tab:table3", colspec="lccc", tex_header=tex_header)


# ===========================================================================
# Table S1 — 完整参数与可辨识性
# ===========================================================================
def tableS1(A):
    import sys as _sys
    from pathlib import Path as _P
    _sys.path.insert(0, str(_P(__file__).resolve().parent.parent / "src"))
    import sd_nro as S          # 冻结模块：参数名（只读）
    import step3_calibration as SC  # 冻结模块：物理边界（只读）
    P = A.P
    au3 = A.au3
    names = [str(x) for x in S.PARAM_NAMES]
    seA = {k: (au3["stage2"]["M6A"]["se_nl"][k] if au3["stage2"]["M6A"]["se_nl"][k] is not None else None)
           for k in ("c_E", "phi_min", "delta_phi", "mu_dec", "mW_crit", "eta_alpha")}
    rows = []
    for i, nm in enumerate(names):
        va = float(P["M6A"][i])
        vb = float(P["M6B"][i])
        if nm in seA:
            REG.reg(f"tabS1_A_{nm}", "Table S1", va, "internal units", 4,
                    f"npz:results/models/step3_fitted_params.npz#M6A[{i}]",
                    f"Mode A 参数 {nm}（第 {i} 分量）")
            REG.reg(f"tabS1_B_{nm}", "Table S1", vb, "internal units", 4,
                    f"npz:results/models/step3_fitted_params.npz#M6B[{i}]",
                    f"Mode B 参数 {nm}（第 {i} 分量）")
            REG.reg(f"tabS1_SE_{nm}", "Table S1", seA[nm], "internal units", 4,
                    f"json:results/audit/step3_exp1_audit.json#stage2.M6A.se_nl.{nm}",
                    f"Mode A Laplace SE：{nm}")
            se_s = REG.fmt(f"tabS1_SE_{nm}")
            bnd = SC.NL_BOUNDS[nm]
            bound_s = f"[{bnd[0]:g}, {bnd[1]:g}]"
        else:
            REG.reg(f"tabS1_A_{nm}", "Table S1", va, "internal units", 4,
                    f"npz:results/models/step3_fitted_params.npz#M6A[{i}]",
                    f"Mode A 骨架参数 {nm}（第 {i} 分量）")
            REG.reg(f"tabS1_B_{nm}", "Table S1", vb, "internal units", 4,
                    f"npz:results/models/step3_fitted_params.npz#M6B[{i}]",
                    f"Mode B 骨架参数 {nm}（第 {i} 分量）")
            se_s = "—"
            bnd = SC.B1[i] if i < len(SC.B1) else ("—", "—")
            bound_s = f"[{bnd[0]:g}, {bnd[1]:g}]"
        rows.append([nm, REG.fmt(f"tabS1_A_{nm}"), REG.fmt(f"tabS1_B_{nm}"),
                     se_s, bound_s])
    # 轮廓似然注记数值
    prof = au3["stage2"]["M6A"]["profile"]
    for pi, p in enumerate(prof):
        REG.reg(f"tabS1_profile_{p['mW_crit']:+.2f}", "Table S1", p["nll_profile"], "nats", 3,
                f"json:results/audit/step3_exp1_audit.json#stage2.M6A.profile.{pi}.nll_profile",
                f"m_W_crit = {p['mW_crit']:+.2f} 处的轮廓 5D-NLL")
    header = ["Parameter", "Mode A", "Mode B", "Laplace SE (A)", "Physical bounds"]
    REG.reg("tabS1_profile_range", "Table S1", au3["stage2"]["M6A"]["profile_range"],
            "nats", 2, "json:results/audit/step3_exp1_audit.json#stage2.M6A.profile_range",
            "m_W_crit 轮廓似然极差")
    caption = ("Full posterior parameters and identifiability. Mode A / Mode B are the two "
               "frozen posterior modes of the 39-parameter state-dependent nonlinear "
               "recharge oscillator (33 backbone + 6 nonlinear). Laplace SE is reported "
               "for the six free nonlinear parameters (in-bounds difference Hessian with "
               "PSD projection and prior-precision floor); all six SEs are at or below "
               "their prior SD. Internal scaling: 1 SST unit = 1 K, 1 thermocline/memory ($h_E, h_W, m_W$) unit = 10 m, 1 wind-stress unit = $10^{-2}$ N m$^{-2}$. Internal scaling: 1 SST unit = 1 K, 1 thermocline/memory ($h_E, h_W, m_W$) unit = 10 m, 1 wind-stress unit = $10^{-2}$ N m$^{-2}$. m$_W^{crit}$ sits at its lower bound with a monotone "
               "profile likelihood over the scanned grid [-0.20, 0.90]: profile 5D-NLL = "
               f"{REG.fmt('tabS1_profile_-0.20')} / {REG.fmt('tabS1_profile_+0.00')} / "
               f"{REG.fmt('tabS1_profile_+0.25')} / {REG.fmt('tabS1_profile_+0.55')} / "
               f"{REG.fmt('tabS1_profile_+0.90')} nats "
               f"(range {REG.fmt('tabS1_profile_range')} nats) — the threshold "
               "is weakly identified in isolation, which motivates the CNOP-P gate analysis.")
    write_table(SITABDIR / "TableS1_Full_Parameters_and_Identifiability", header, rows,
                caption, "tab:tableS1", colspec="lrrrl")


# ===========================================================================
# Table S2 — CNOP 全矩阵与锚点
# ===========================================================================
def tableS2(A):
    au5 = A.au5
    rows = []
    for bg in ("B1", "B2", "B3"):
        for obj in ("enso", "dec", "cvar"):
            _u = "K^2" if obj in ("enso", "cvar") else "dimensionless"
            for kd, klbl in (("I", "$J_I$"), ("P", "$J_P$"), ("IP", "$J_{IP}$")):
                e = au5["oos"][f"{bg}_{obj}_{kd}"]
                REG.reg(f"tabS2_oos_{bg}_{obj}_{kd}", "Table S2", e["oos_mean"], _u, 4,
                        f"json:results/audit/step5_exp3_audit.json#oos.{bg}_{obj}_{kd}.oos_mean",
                        f"{bg} {obj} {klbl} OOS 权威值（{_u}）")
                REG.reg(f"tabS2_is_{bg}_{obj}_{kd}", "Table S2", e["is"], _u, 4,
                        f"json:results/audit/step5_exp3_audit.json#oos.{bg}_{obj}_{kd}.is",
                        f"{bg} {obj} {klbl} IS 值（{_u}，白化偏移 0）")
                REG.reg(f"tabS2_ci_{bg}_{obj}_{kd}_lo", "Table S2", e["oos_ci95"][0], _u, 4,
                        f"json:results/audit/step5_exp3_audit.json#oos.{bg}_{obj}_{kd}.oos_ci95.0",
                        f"{bg} {obj} {klbl} OOS CI 下界（{_u}）")
                REG.reg(f"tabS2_ci_{bg}_{obj}_{kd}_hi", "Table S2", e["oos_ci95"][1], _u, 4,
                        f"json:results/audit/step5_exp3_audit.json#oos.{bg}_{obj}_{kd}.oos_ci95.1",
                        f"{bg} {obj} {klbl} OOS CI 上界（{_u}）")
                rows.append([f"{LBL[bg]} — {LBL[obj]}", klbl,
                             REG.fmt(f"tabS2_oos_{bg}_{obj}_{kd}"),
                             f"[{REG.fmt(f'tabS2_ci_{bg}_{obj}_{kd}_lo')}, {REG.fmt(f'tabS2_ci_{bg}_{obj}_{kd}_hi')}]",
                             REG.fmt(f"tabS2_is_{bg}_{obj}_{kd}")])
    # 锚点双口径
    for h in ("H1", "H2", "H3"):
        for obj in ("enso", "dec"):
            _ua = "K^2" if obj == "enso" else "dimensionless"
            for met in ("D", "Pa"):
                e = au5["anchor_bridge"][f"{h}_{obj}_I_{met}"]
                REG.reg(f"tabS2_anchor_JI_{h}_{obj}_{met}", "Table S2", e["J_CNOP_I"], _ua, 4,
                        f"json:results/audit/step5_exp3_audit.json#anchor_bridge.{h}_{obj}_I_{met}.J_CNOP_I",
                        f"锚点 {h} {obj} {met}: CNOP-I（{_ua}）")
                REG.reg(f"tabS2_anchor_LSVnl_{h}_{obj}_{met}", "Table S2", e["J_LSV_nonlinear"], _ua, 5,
                        f"json:results/audit/step5_exp3_audit.json#anchor_bridge.{h}_{obj}_I_{met}.J_LSV_nonlinear",
                        f"锚点 {h} {obj} {met}: 非线性 LSV 基线（{_ua}）")
                REG.reg(f"tabS2_anchor_lin_{h}_{obj}_{met}", "Table S2", e["J_star_linear_tangent"], _ua, 5,
                        f"json:results/audit/step5_exp3_audit.json#anchor_bridge.{h}_{obj}_I_{met}.J_star_linear_tangent",
                        f"锚点 {h} {obj} {met}: 线性切线")
                REG.reg(f"tabS2_anchor_gamma_{h}_{obj}_{met}", "Table S2", e["gamma_NL"], "dimensionless", 3,
                        f"json:results/audit/step5_exp3_audit.json#anchor_bridge.{h}_{obj}_I_{met}.gamma_NL",
                        f"锚点 {h} {obj} {met}: γ_NL")
                rows.append([f"Anchor {LBL[h]} — {LBL[obj]} ({met})",
                             f"$J_I$ = {REG.fmt(f'tabS2_anchor_JI_{h}_{obj}_{met}')}",
                             f"$J_{{LSV,nl}}$ = {REG.fmt(f'tabS2_anchor_LSVnl_{h}_{obj}_{met}')}",
                             f"$J_{{lin}}$ = {REG.fmt(f'tabS2_anchor_lin_{h}_{obj}_{met}')}",
                             f"$\\gamma_{{NL}}$ = {REG.fmt(f'tabS2_anchor_gamma_{h}_{obj}_{met}')}"])
    header = ["Background — objective", "Quantity", "OOS authoritative (K$^2$ / dimless)", "OOS 95% CI", "IS value"]
    caption = ("Full out-of-sample (OOS) authoritative CNOP matrix (27 problems, K_eval = 1000; ""physical units: K$^2$ for ENSO and CVaR$_{0.95}$ SST squared-error objectives, dimensionless for Decoupling; "
               "block-bootstrap 95% CI) with symmetric whitening offset 0 "
               "(oos_ci95_center_offset = 0 for all 27 rows; the IS value reproduces each "
               "OOS optimum bitwise). Lower block: the three real-analysis anchors "
               "(Mar 1997, Mar 2022, Mar 2023) under both metrics D and P$_a$, with the "
               "nonlinear LSV baseline and the linear-tangent value quoted separately — "
               "the two calibers must never be mixed. Supplementary-audit note: of the "
               "134 audited problems, 132 have at least 2 same-basin starts; 2 diagnostic "
               "problems have n_same_basin = 1 (relative-spread check vacuous there) and "
               "are flagged accordingly.")
    write_table(SITABDIR / "TableS2_CNOP_Full_Matrix_and_Anchors", header, rows,
                caption, "tab:tableS2", colspec="lllll")


# ===========================================================================
# Table S3 — Exp 4 分层退化账本
# ===========================================================================
def tableS3(A):
    au6 = A.au6
    au7a = A.au7a
    t4a = au7a["taskC"]["track4a"]
    t4b = au7a["taskC"]["track4b"]
    z4a = A.z4a
    dates_s = np.array([d.strftime("%Y-%m") for d in A.dates])
    mask_2011 = (dates_s >= "2011-01") & (dates_s <= "2026-02")
    mask_strong = mask_2011 & (A.mW >= 0.5)
    mask_neutral = mask_2011 & (np.abs(A.mW) < 0.5)

    rows = []
    # Track 4A：6 情景 × 3 系统，各系统自有强预条件/中性分层（不再把 M6 错拷给 M5/M4）
    sc4a = [("S0_real_hist", "Real History"), ("S1_no_tao", "No TAO"),
            ("S2_west_blackout", "West Blackout"), ("S3_east_blackout", "East Blackout"),
            ("S4_equatorial_only", "Equatorial Only"), ("S5_off_eq_only", "Off-Equatorial Only")]
    for sc, slbl in sc4a:
        for sysk, sname in (("M6", "SD-NRO (IMM-CGNS)"), ("M5", "SD-NRO (Single-Gauss)"),
                            ("M4", "SD-NRO (EnKF)")):
            if sysk not in au6["track4a"]["systems_by_scenario"][sc]:
                continue
            rec = au6["track4a"]["results"]["scenarios"][sc][sysk]["reconstruction"]
            hw = rec["degraded_2011_2026"]["h_W"]["rmse"]
            hw_s = rec["severe_degraded_2020_2024"]["h_W"]["rmse"]
            acc = au6["track4a"]["results"]["scenarios"][sc][sysk]["forecast"]["T_E"]["L6"]["acc"]
            REG.reg(f"tabS3_4a_hW_{sc}_{sysk}", "Table S3", hw, "m", 3,
                    f"json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.{sc}.{sysk}.reconstruction.degraded_2011_2026.h_W.rmse",
                    f"Track 4A {slbl} {sname}: h_W RMSE 2011–2026（内部 ×10 → m）", convert=10.0)
            REG.reg(f"tabS3_4a_hWsev_{sc}_{sysk}", "Table S3", hw_s, "m", 3,
                    f"json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.{sc}.{sysk}.reconstruction.severe_degraded_2020_2024.h_W.rmse",
                    f"Track 4A {slbl} {sname}: h_W RMSE 2020–2024（内部 ×10 → m）", convert=10.0)
            REG.reg(f"tabS3_4a_acc_{sc}_{sysk}", "Table S3", acc, "dimensionless", 3,
                    f"json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.{sc}.{sysk}.forecast.T_E.L6.acc",
                    f"Track 4A {slbl} {sname}: T_E L6 ACC")
            if sysk == "M6":
                strat = t4a["reconstruction_M6_stratified"][sc]["h_W"]
                hw_strong = strat["strong_mW_ge0.5"]["rmse"]
                hw_neutral = strat["neutral_absmW_lt0.5"]["rmse"]
                src_s = f"json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.{sc}.h_W.strong_mW_ge0.5.rmse"
                src_n = f"json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.{sc}.h_W.neutral_absmW_lt0.5.rmse"
            else:
                _mu_hw = z4a[f"t4a/{sc}/{sysk}/mean"][:, 3].astype(np.float64)
                hw_strong = float(np.sqrt(np.mean((_mu_hw[mask_strong] - A.A[mask_strong, 3]) ** 2)))
                hw_neutral = float(np.sqrt(np.mean((_mu_hw[mask_neutral] - A.A[mask_neutral, 3]) ** 2)))
                src_s = f"calc:step6_exp4_osse_results.npz::t4a/{sc}/{sysk}/mean strong(m_W>=0.5) h_W RMSE"
                src_n = f"calc:step6_exp4_osse_results.npz::t4a/{sc}/{sysk}/mean neutral(|m_W|<0.5) h_W RMSE"
            REG.reg(f"tabS3_4a_hwstrong_{sc}_{sysk}", "Table S3", hw_strong, "m", 3, src_s,
                    f"Track 4A {slbl} {sname}: 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m）", convert=10.0)
            REG.reg(f"tabS3_4a_hwneutral_{sc}_{sysk}", "Table S3", hw_neutral, "m", 3, src_n,
                    f"Track 4A {slbl} {sname}: 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m）", convert=10.0)
            rows.append([f"4A — {slbl}", sname, REG.fmt(f"tabS3_4a_hW_{sc}_{sysk}"),
                         REG.fmt(f"tabS3_4a_hWsev_{sc}_{sysk}"),
                         REG.fmt(f"tabS3_4a_acc_{sc}_{sysk}"),
                         f"{REG.fmt(f'tabS3_4a_hwstrong_{sc}_{sysk}')} / {REG.fmt(f'tabS3_4a_hwneutral_{sc}_{sysk}')}"])

    # Track 4B：9 情景，补齐全部 M6/M5/M4 退化差 95% 整簇自助 CI
    sc4b = [("MC_full_core67", "Full array"), ("MC_rand_30", "Random 30%"),
            ("MC_rand_50", "Random 50%"), ("MC_rand_70", "Random 70%"),
            ("MC_west_drop", "West-Drop"), ("MC_rand_match_west", "Random (match West)"),
            ("MC_east_drop", "East-Drop"), ("MC_hist_2020_2024", "History 2020–24"),
            ("MC_no_tao", "No TAO")]
    _truth = z4a["t4b/truth"].astype(np.float64)
    _nw, _na = int(z4a["t4b/n_warm"]), int(z4a["t4b/n_assim"])
    _tr_hw = _truth[:, _nw:_na, 3]
    _rng_4b = np.random.default_rng(20261203)
    _idx_4b = _rng_4b.integers(0, _tr_hw.shape[0], size=(2000, _tr_hw.shape[0]))
    for sc, slbl in sc4b:
        for sysk, sname in (("M6", "SD-NRO (IMM-CGNS)"), ("M5", "SD-NRO (Single-Gauss)"),
                            ("M4", "SD-NRO (EnKF)")):
            if sysk not in au6["track4b"]["systems_by_scenario"][sc]:
                continue
            e = au6["track4b"]["results"]["scenarios"][sc][sysk]["reconstruction"]["h_W"]
            REG.reg(f"tabS3_4b_hW_{sc}_{sysk}", "Table S3", e["rmse"], "m", 3,
                    f"json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.{sc}.{sysk}.reconstruction.h_W.rmse",
                    f"Track 4B {slbl} {sname}: h_W RMSE（内部 ×10 → m）", convert=10.0)
            if sc == "MC_full_core67":
                d_s = "—"
            else:
                d = (t4b["reconstruction"].get(sc, {}).get(sysk, {})
                     .get("h_W", {}).get("all", {}).get("degradation_vs_full_core67_dRMSE"))
                if d is not None:
                    d_mean, d_lo, d_hi = d["mean"], d["ci95"][0], d["ci95"][1]
                    src_m = f"json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.{sc}.{sysk}.h_W.all.degradation_vs_full_core67_dRMSE.mean"
                    src_l = f"json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.{sc}.{sysk}.h_W.all.degradation_vs_full_core67_dRMSE.ci95.0"
                    src_h = f"json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.{sc}.{sysk}.h_W.all.degradation_vs_full_core67_dRMSE.ci95.1"
                else:
                    _mf = z4a[f"t4b/MC_full_core67/{sysk}/mean"][:, _nw:_na, 3].astype(np.float64)
                    _ms = z4a[f"t4b/{sc}/{sysk}/mean"][:, _nw:_na, 3].astype(np.float64)
                    _mse_f = np.mean((_mf - _tr_hw) ** 2, axis=1)
                    _mse_s = np.mean((_ms - _tr_hw) ** 2, axis=1)
                    d_mean = float(np.sqrt(_mse_s.mean()) - np.sqrt(_mse_f.mean()))
                    _bdist = np.sqrt(_mse_s[_idx_4b].mean(axis=1)) - np.sqrt(_mse_f[_idx_4b].mean(axis=1))
                    d_lo, d_hi = float(np.quantile(_bdist, 0.025)), float(np.quantile(_bdist, 0.975))
                    src_m = f"calc:step6_exp4_osse_results.npz::t4b/{sc}/{sysk}/mean whole-cluster bootstrap dRMSE vs full"
                    src_l = f"calc:step6_exp4_osse_results.npz::t4b/{sc}/{sysk}/mean whole-cluster bootstrap(B=2000) q025"
                    src_h = f"calc:step6_exp4_osse_results.npz::t4b/{sc}/{sysk}/mean whole-cluster bootstrap(B=2000) q975"
                REG.reg(f"tabS3_4b_dhW_{sc}_{sysk}", "Table S3", d_mean, "m", 3, src_m,
                        f"Track 4B {slbl} {sname}: h_W 退化差（内部 ×10 → m）", convert=10.0)
                REG.reg(f"tabS3_4b_dhWlo_{sc}_{sysk}", "Table S3", d_lo, "m", 3, src_l,
                        f"Track 4B {slbl} {sname}: 退化差 CI 下界（内部 ×10 → m）", convert=10.0)
                REG.reg(f"tabS3_4b_dhWhi_{sc}_{sysk}", "Table S3", d_hi, "m", 3, src_h,
                        f"Track 4B {slbl} {sname}: 退化差 CI 上界（内部 ×10 → m）", convert=10.0)
                d_s = f"{REG.fmt(f'tabS3_4b_dhW_{sc}_{sysk}')} [{REG.fmt(f'tabS3_4b_dhWlo_{sc}_{sysk}')}, {REG.fmt(f'tabS3_4b_dhWhi_{sc}_{sysk}')}]"
            rows.append([f"4B — {slbl}", sname, REG.fmt(f"tabS3_4b_hW_{sc}_{sysk}"),
                         "—", "—", d_s])
    header = ["Experiment — scenario", "System", "h$_W$ RMSE (m)", "h$_W$ RMSE 2020–24 (m)",
              "T$_E$|L6 ACC", "h$_W$ strong / neutral (m) or $\\Delta$ vs full [95% CI]"]
    tex_header = ["Experiment — scenario", "System", "h$_W$ RMSE (m)", "h$_W$ RMSE 2020–24 (m)",
                  "T$_E$|L6 ACC", "h$_W$ strong / neutral (m) or $\\Delta$ vs full [95% CI]"]
    caption = ("Stratified degradation ledger for the degraded-array experiments. "
               "Historical replay (top block): 2011–2026 and severe 2020–2024 windows; "
               "the last column gives each system's own strong-precondition (m$_W$ >= 0.5) / neutral "
               "(|m$_W$| < 0.5) h$_W$ RMSE split. Monte-Carlo OSSE (bottom block): "
               "Column 3 reports the mean of per-ensemble RMSEs across 50 OSSEs; "
               "Column 6 reports pooled-MSE RMSE differences relative to the full array "
               "with whole-cluster bootstrap 95% CIs (B = 2000; >0 = degradation; slight "
               "differences vs Column 3 subtraction reflect Jensen's inequality). "
               "All h values are converted from internal units (1 unit = 10 m).")
    write_table(SITABDIR / "TableS3_Exp4_Stratified_Degradation_Ledger", header, rows,
                caption, "tab:tableS3", colspec="llllrl", tex_header=tex_header)


# ===========================================================================
# Table S4 — Top-15 静态骨干与全量 Pareto
# ===========================================================================
def tableS4(A):
    au6 = A.au6
    au7a = A.au7a
    rows = []
    top15 = au6["exp5"]["backbone_5A"]["top15"]
    for t in top15:
        REG.reg(f"tabS4_dtr_rank{t['rank']}", "Table S4", t["standalone_dtr_R_OI"],
                "internal h unit$^2$", 3,
                f"json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.{top15.index(t)}.standalone_dtr_R_OI",
                f"Top-{t['rank']} 静态骨干站 {t['site_id']} 的 standalone tr(R_OI) 缩减")
        rows.append([f"Backbone rank {t['rank']}", t["site_id"], f"{t['lat']:g}",
                     f"{t['lon_norm']:g}", t["region"],
                     "yes" if t["eq_band"] else "no",
                     REG.fmt(f"tabS4_dtr_rank{t['rank']}")])
    pareto = au7a["taskC"]["exp5_pareto_absolute_deltas"]
    for sk, nm in (("P0", "Random"), ("P1", "Uniform Grid"), ("P2", "OI-Trace"),
                   ("P3", "LSV-Targeted"), ("P4", "CNOP-ENSO"),
                   ("P5a", "CNOP-Decoupling"), ("P5b", "CNOP-Adaptive")):
        key = {"P0": "P0_Random", "P1": "P1_Uniform_Grid", "P2": "P2_Trace_OI",
               "P3": "P3_LSV_Targeted", "P4": "P4_CNOP_ENSO",
               "P5a": "P5a_CNOP_Dec_pure", "P5b": "P5b_CNOP_Adaptive_Switch"}[sk]
        for k in ("1", "3", "5", "8", "10", "15"):
            dte = pareto[key][k]["forecast|T_E|L6"]["dRMSE_vs_deg"]
            dhw = pareto[key][k]["recon|h_W"]["dRMSE_vs_deg"]
            REG.reg(f"tabS4_TE_{sk}_k{k}", "Table S4", dte, "K", 4,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.{key}.{k}.forecast|T_E|L6.dRMSE_vs_deg",
                    f"Exp 5 {nm} k={k}: T_E|L6 ΔRMSE vs 退化基座（K）")
            REG.reg(f"tabS4_hW_{sk}_k{k}", "Table S4", dhw, "m", 3,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.{key}.{k}.recon|h_W.dRMSE_vs_deg",
                    f"Exp 5 {nm} k={k}: h_W ΔRMSE vs 退化基座（内部 ×10 → m）", convert=10.0)
            rows.append([f"Pareto {nm}", f"k={k}", "—", "—", "—", "—",
                         f"T$_E$ {REG.fmt(f'tabS4_TE_{sk}_k{k}')} K; "
                         f"h$_W$ {REG.fmt(f'tabS4_hW_{sk}_k{k}')} m"])
    # Real 1995–2010 与 Counterfactual 摘要
    r95 = au6["exp5"]["real_1995_2010"]["metrics"]
    cf = au6["exp5"]["counterfactual"]["metrics"]
    for nm, key in (("full", "full"), ("degraded", "deg")):
        te = r95[key]["T_E|L6"]["rmse"]
        hw = r95[key]["recon"]["h_W"]["rmse"]
        REG.reg(f"tabS4_real_TE_{key}", "Table S4", te, "K", 4,
                f"json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.{key}.T_E|L6.rmse",
                f"Real 1995–2010 {nm}: T_E|L6 绝对 RMSE")
        REG.reg(f"tabS4_real_hW_{key}", "Table S4", hw, "m", 3,
                f"json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.{key}.recon.h_W.rmse",
                f"Real 1995–2010 {nm}: h_W 绝对 RMSE（内部 ×10 → m）", convert=10.0)
        rows.append([f"Real 1995–2010 {nm}", "—", "—", "—", "—", "—",
                     f"T$_E$ {REG.fmt(f'tabS4_real_TE_{key}')} K; "
                     f"h$_W$ {REG.fmt(f'tabS4_real_hW_{key}')} m"])
    for nm, key in (("degraded base", "deg"), ("GODAS-proxy full", "full_proxy")):
        hw = cf[key]["recon"]["h_W"]["rmse"]
        REG.reg(f"tabS4_cf_hW_{key}", "Table S4", cf[key]["recon"]["h_W"]["rmse"], "m", 3,
                f"json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.{key}.recon.h_W.rmse",
                f"Counterfactual 2020–2024 {nm}: h_W 绝对 RMSE（内部 ×10 → m）", convert=10.0)
        rows.append([f"Counterfactual 2020–24 {nm}", "—", "—", "—", "—", "—",
                     f"h$_W$ {REG.fmt(f'tabS4_cf_hW_{key}')} m"])
    header = ["Entry", "Station / budget", "Lat", "Lon (°E)", "Region", "Equatorial",
              "Standalone tr($R_{OI}$) / Pareto absolute deltas"]
    caption = ("Top-15 frequency-weighted static backbone (upper block: coordinates, "
               "region, equatorial-band flag and standalone OI variance reduction in internal h unit$^2$, where 1 h unit$^2$ = 100 m$^2$) and "
               "the full 7-strategy x 6-budget Pareto ledger of absolute deltas vs the "
               "degraded baseline (lower block; negative = improvement). The real-data "
               "1995–2010 remove-and-restore ablation and the 2020–2024 semi-synthetic "
               "counterfactual (GODAS proxy) are summarized in absolute RMSE only — "
               "unbounded recovery-ratio percentages are deliberately omitted. Bootstrap "
               "caliber for real-data forecast comparisons: 5 clusters / 36-month blocks; "
               "the LSV/CNOP selection overlap is high, so the real-data deltas are read "
               "as consistency checks rather than independent confirmations.")
    write_table(SITABDIR / "TableS4_Exp5_Top15_Backbone_and_Full_Pareto", header, rows,
                caption, "tab:tableS4", colspec="llrrllr")


TABLE_FUNCS = {
    "table1": table1, "table2": table2, "table3": table3,
    "tableS1": tableS1, "tableS2": tableS2, "tableS3": tableS3, "tableS4": tableS4,
}

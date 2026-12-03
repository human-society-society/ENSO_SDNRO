# Manuscript numbers (Step 7B frozen ledger)

> 每个数值均登记冻结来源键路径；小数位即论文引用小数位。 h 类变量已按 1 unit = 10 m 换算为 m；T 类变量 1 unit = 1 K；tau_x 单位为 1e-2 N/m^2（表中记为内部单位）。

## Abstract (headline numbers)

- `13.23` nats — nested 5D-NLL gain of the full state-dependent model over the static backbone (nats)  [source: `calc:step3_exp1_audit.json audit_notes 增益归因注记`]
- `0.902` dimensionless — CNOP-I subsurface energy share under the preconditioned La Nina background, Decoupling objective  [source: `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B2_dec_I_I.subsurface_hE_hW_mW`]
- `4.276` dimensionless — nonlinear amplification at tau = 12 months, preconditioned La Nina / Decoupling  [source: `json:results/audit/step5_exp3_audit.json#profiles.B2_dec_I_tau12.growth_ratio`]
- `-0.0719` dimensionless — authoritative synergy S_IP (sqrt-CVaR caliber), Neutral / CVaR  [source: `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_cvar.S_IP_RMS_obj`]
- `11.68` dimensionless — west-drop hazard ratio vs equal-count random dropping  [source: `json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.hazard_ratio_west_over_equal_count_random`]
- `0.00270` K — full-to-degraded forecast RMSE gap at T_E|L6 (K)  [source: `json:results/audit/step7a_reviewer2_audit.json#taskC.den_significance_M6_OSSE.T_E|L6.den_rmse_scale`]

## 2. Model calibration and Exp 1 (observational constraints)

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.609` | dimensionless | `json:results/audit/step3_exp1_audit.json#self_audit_gates.G4.M3_TE_ratio` | 1D ZC Analog 10,000-yr Exp 1 T_E 振幅比权威上限 (0.609) |
| `-183.7` | nats | `json:results/audit/step3_exp1_audit.json#m1.aic_2d` | 2D Linear RO AIC |
| `-141.7` | nats | `json:results/audit/step3_exp1_audit.json#m1.bic_2d` | 2D Linear RO BIC |
| `502.65` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.nll_5d` | SD-NRO (IMM-CGNS, Mode A) 5D-NLL |
| `1083.3` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.aic_5d` | SD-NRO (IMM-CGNS, Mode A) AIC |
| `1247.1` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.bic_5d` | SD-NRO (IMM-CGNS, Mode A) BIC |
| `0.530` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-A.multi_year_lanina_rate_TE` | SD-NRO (IMM-CGNS, Mode A) multi_year_lanina_rate_TE |
| `0.295` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-A.triple_dip_rate_TE` | SD-NRO (IMM-CGNS, Mode A) triple_dip_rate_TE |
| `0.508` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-A.TE_skew` | SD-NRO (IMM-CGNS, Mode A) TE_skew |
| `0.053` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-A.TE_kl_1d` | SD-NRO (IMM-CGNS, Mode A) TE_kl_1d |
| `0.080` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-A.joint_sw2` | SD-NRO (IMM-CGNS, Mode A) joint_sw2 |
| `0.021` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-A.delta_cond_Idec` | SD-NRO (IMM-CGNS, Mode A) delta_cond_Idec |
| `865.02` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6B.nll_5d` | SD-NRO (Mode B) 5D-NLL |
| `1808.0` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6B.aic_5d` | SD-NRO (Mode B) AIC |
| `1971.9` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6B.bic_5d` | SD-NRO (Mode B) BIC |
| `0.557` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-B.multi_year_lanina_rate_TE` | SD-NRO (Mode B) multi_year_lanina_rate_TE |
| `0.318` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-B.triple_dip_rate_TE` | SD-NRO (Mode B) triple_dip_rate_TE |
| `0.200` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-B.TE_skew` | SD-NRO (Mode B) TE_skew |
| `0.133` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-B.TE_kl_1d` | SD-NRO (Mode B) TE_kl_1d |
| `0.097` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-B.joint_sw2` | SD-NRO (Mode B) joint_sw2 |
| `0.005` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-B.delta_cond_Idec` | SD-NRO (Mode B) delta_cond_Idec |
| `515.88` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M2.nll_5d` | Static 5D RO 5D-NLL |
| `1101.8` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M2.aic_5d` | Static 5D RO AIC |
| `1248.8` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M2.bic_5d` | Static 5D RO BIC |
| `0.492` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M2.multi_year_lanina_rate_TE` | Static 5D RO multi_year_lanina_rate_TE |
| `0.242` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M2.triple_dip_rate_TE` | Static 5D RO triple_dip_rate_TE |
| `0.378` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M2.TE_skew` | Static 5D RO TE_skew |
| `0.089` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M2.TE_kl_1d` | Static 5D RO TE_kl_1d |
| `0.105` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M2.joint_sw2` | Static 5D RO joint_sw2 |
| `-0.205` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M2.delta_cond_Idec` | Static 5D RO delta_cond_Idec |
| `0.238` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M1.multi_year_lanina_rate_TE` | 2D Linear RO multi_year_lanina_rate_TE |
| `0.016` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M1.triple_dip_rate_TE` | 2D Linear RO triple_dip_rate_TE |
| `-0.017` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M1.TE_skew` | 2D Linear RO TE_skew |
| `0.365` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M1.TE_kl_1d` | 2D Linear RO TE_kl_1d |
| `0.175` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M3.multi_year_lanina_rate_TE` | 1D ZC Analog multi_year_lanina_rate_TE |
| `0.043` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M3.triple_dip_rate_TE` | 1D ZC Analog triple_dip_rate_TE |
| `1.418` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M3.TE_skew` | 1D ZC Analog TE_skew |
| `0.232` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M3.TE_kl_1d` | 1D ZC Analog TE_kl_1d |
| `0.229` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M3.joint_sw2` | 1D ZC Analog joint_sw2 |
| `0.017` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M3.delta_cond_Idec` | 1D ZC Analog delta_cond_Idec |
| `0.400` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.OBS.multi_year_lanina_rate_TE` | Observed multi_year_lanina_rate_TE |
| `0.200` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.OBS.triple_dip_rate_TE` | Observed triple_dip_rate_TE |
| `0.855` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.OBS.TE_skew` | Observed TE_skew |
| `0.187` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.OBS.delta_cond_Idec` | Observed delta_cond_Idec |
| `-11.98` | nats | `json:results/audit/step3_exp1_audit.json#loeo_cv.total_dNLL_OOS` | LOEO 4 折样本外 dNLL（M6 相对 M2，3/4 折更优） |
| `0.609` | dimensionless | `json:results/audit/step3_exp1_audit.json#self_audit_gates.G4.M3_TE_ratio` | 1D ZC Analog 10,000-yr Exp 1 T_E 振幅比权威上限 (0.609) |

## 3. Causal assimilation and Exp 2 (hindcast benchmark)

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.844` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L3.acc` | SD-NRO (IMM-CGNS) T$_E$ ACC @ L=3 |
| `0.512` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L3.rmse` | SD-NRO (IMM-CGNS) T$_E$ RMSE @ L=3 |
| `0.300` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L3.crps_gauss` | SD-NRO (IMM-CGNS) T$_E$ CRPS_Gauss @ L=3 |
| `0.814` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L3.coverage_gauss` | SD-NRO (IMM-CGNS) T$_E$ Gaussian 95% coverage @ L=3 |
| `0.549` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L6.acc` | SD-NRO (IMM-CGNS) T$_E$ ACC @ L=6 |
| `0.826` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L6.rmse` | SD-NRO (IMM-CGNS) T$_E$ RMSE @ L=6 |
| `0.479` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L6.crps_gauss` | SD-NRO (IMM-CGNS) T$_E$ CRPS_Gauss @ L=6 |
| `0.793` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L6.coverage_gauss` | SD-NRO (IMM-CGNS) T$_E$ Gaussian 95% coverage @ L=6 |
| `0.229` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L9.acc` | SD-NRO (IMM-CGNS) T$_E$ ACC @ L=9 |
| `1.031` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L9.rmse` | SD-NRO (IMM-CGNS) T$_E$ RMSE @ L=9 |
| `0.585` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L9.crps_gauss` | SD-NRO (IMM-CGNS) T$_E$ CRPS_Gauss @ L=9 |
| `0.797` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L9.coverage_gauss` | SD-NRO (IMM-CGNS) T$_E$ Gaussian 95% coverage @ L=9 |
| `0.082` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L12.acc` | SD-NRO (IMM-CGNS) T$_E$ ACC @ L=12 |
| `1.089` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L12.rmse` | SD-NRO (IMM-CGNS) T$_E$ RMSE @ L=12 |
| `0.601` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L12.crps_gauss` | SD-NRO (IMM-CGNS) T$_E$ CRPS_Gauss @ L=12 |
| `0.818` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L12.coverage_gauss` | SD-NRO (IMM-CGNS) T$_E$ Gaussian 95% coverage @ L=12 |
| `0.844` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L3.acc` | Static 5D RO T$_E$ ACC @ L=3 |
| `0.514` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L3.rmse` | Static 5D RO T$_E$ RMSE @ L=3 |
| `0.301` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L3.crps_gauss` | Static 5D RO T$_E$ CRPS_Gauss @ L=3 |
| `0.819` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L3.coverage_gauss` | Static 5D RO T$_E$ Gaussian 95% coverage @ L=3 |
| `0.547` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L6.acc` | Static 5D RO T$_E$ ACC @ L=6 |
| `0.834` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L6.rmse` | Static 5D RO T$_E$ RMSE @ L=6 |
| `0.483` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L6.crps_gauss` | Static 5D RO T$_E$ CRPS_Gauss @ L=6 |
| `0.807` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L6.coverage_gauss` | Static 5D RO T$_E$ Gaussian 95% coverage @ L=6 |
| `0.239` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L9.acc` | Static 5D RO T$_E$ ACC @ L=9 |
| `1.045` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L9.rmse` | Static 5D RO T$_E$ RMSE @ L=9 |
| `0.592` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L9.crps_gauss` | Static 5D RO T$_E$ CRPS_Gauss @ L=9 |
| `0.805` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L9.coverage_gauss` | Static 5D RO T$_E$ Gaussian 95% coverage @ L=9 |
| `0.095` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L12.acc` | Static 5D RO T$_E$ ACC @ L=12 |
| `1.118` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L12.rmse` | Static 5D RO T$_E$ RMSE @ L=12 |
| `0.619` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L12.crps_gauss` | Static 5D RO T$_E$ CRPS_Gauss @ L=12 |
| `0.829` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M2.T_E.L12.coverage_gauss` | Static 5D RO T$_E$ Gaussian 95% coverage @ L=12 |
| `0.852` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L3.acc` | 2D Linear RO T$_E$ ACC @ L=3 |
| `0.501` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L3.rmse` | 2D Linear RO T$_E$ RMSE @ L=3 |
| `0.288` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L3.crps_gauss` | 2D Linear RO T$_E$ CRPS_Gauss @ L=3 |
| `0.879` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L3.coverage_gauss` | 2D Linear RO T$_E$ Gaussian 95% coverage @ L=3 |
| `0.602` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L6.acc` | 2D Linear RO T$_E$ ACC @ L=6 |
| `0.775` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L6.rmse` | 2D Linear RO T$_E$ RMSE @ L=6 |
| `0.446` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L6.crps_gauss` | 2D Linear RO T$_E$ CRPS_Gauss @ L=6 |
| `0.837` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L6.coverage_gauss` | 2D Linear RO T$_E$ Gaussian 95% coverage @ L=6 |
| `0.415` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L9.acc` | 2D Linear RO T$_E$ ACC @ L=9 |
| `0.892` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L9.rmse` | 2D Linear RO T$_E$ RMSE @ L=9 |
| `0.505` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L9.crps_gauss` | 2D Linear RO T$_E$ CRPS_Gauss @ L=9 |
| `0.866` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L9.coverage_gauss` | 2D Linear RO T$_E$ Gaussian 95% coverage @ L=9 |
| `0.380` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L12.acc` | 2D Linear RO T$_E$ ACC @ L=12 |
| `0.895` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L12.rmse` | 2D Linear RO T$_E$ RMSE @ L=12 |
| `0.499` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L12.crps_gauss` | 2D Linear RO T$_E$ CRPS_Gauss @ L=12 |
| `0.895` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M1.T_E.L12.coverage_gauss` | 2D Linear RO T$_E$ Gaussian 95% coverage @ L=12 |
| `0.830` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L3.acc` | 5D LIM T$_E$ ACC @ L=3 |
| `0.532` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L3.rmse` | 5D LIM T$_E$ RMSE @ L=3 |
| `0.306` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L3.crps_gauss` | 5D LIM T$_E$ CRPS_Gauss @ L=3 |
| `0.914` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L3.coverage_gauss` | 5D LIM T$_E$ Gaussian 95% coverage @ L=3 |
| `0.546` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L6.acc` | 5D LIM T$_E$ ACC @ L=6 |
| `0.813` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L6.rmse` | 5D LIM T$_E$ RMSE @ L=6 |
| `0.471` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L6.crps_gauss` | 5D LIM T$_E$ CRPS_Gauss @ L=6 |
| `0.889` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L6.coverage_gauss` | 5D LIM T$_E$ Gaussian 95% coverage @ L=6 |
| `0.334` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L9.acc` | 5D LIM T$_E$ ACC @ L=9 |
| `0.932` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L9.rmse` | 5D LIM T$_E$ RMSE @ L=9 |
| `0.532` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L9.crps_gauss` | 5D LIM T$_E$ CRPS_Gauss @ L=9 |
| `0.885` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L9.coverage_gauss` | 5D LIM T$_E$ Gaussian 95% coverage @ L=9 |
| `0.251` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L12.acc` | 5D LIM T$_E$ ACC @ L=12 |
| `0.961` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L12.rmse` | 5D LIM T$_E$ RMSE @ L=12 |
| `0.542` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L12.crps_gauss` | 5D LIM T$_E$ CRPS_Gauss @ L=12 |
| `0.898` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E2_tau1.T_E.L12.coverage_gauss` | 5D LIM T$_E$ Gaussian 95% coverage @ L=12 |
| `0.728` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L3.acc` | Damped AR(1) T$_E$ ACC @ L=3 |
| `0.657` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L3.rmse` | Damped AR(1) T$_E$ RMSE @ L=3 |
| `0.379` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L3.crps_gauss` | Damped AR(1) T$_E$ CRPS_Gauss @ L=3 |
| `0.868` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L3.coverage_gauss` | Damped AR(1) T$_E$ Gaussian 95% coverage @ L=3 |
| `0.313` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L6.acc` | Damped AR(1) T$_E$ ACC @ L=6 |
| `0.972` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L6.rmse` | Damped AR(1) T$_E$ RMSE @ L=6 |
| `0.557` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L6.crps_gauss` | Damped AR(1) T$_E$ CRPS_Gauss @ L=6 |
| `0.837` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L6.coverage_gauss` | Damped AR(1) T$_E$ Gaussian 95% coverage @ L=6 |
| `0.002` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L9.acc` | Damped AR(1) T$_E$ ACC @ L=9 |
| `1.098` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L9.rmse` | Damped AR(1) T$_E$ RMSE @ L=9 |
| `0.618` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L9.crps_gauss` | Damped AR(1) T$_E$ CRPS_Gauss @ L=9 |
| `0.816` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L9.coverage_gauss` | Damped AR(1) T$_E$ Gaussian 95% coverage @ L=9 |
| `-0.104` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L12.acc` | Damped AR(1) T$_E$ ACC @ L=12 |
| `1.098` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L12.rmse` | Damped AR(1) T$_E$ RMSE @ L=12 |
| `0.610` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L12.crps_gauss` | Damped AR(1) T$_E$ CRPS_Gauss @ L=12 |
| `0.831` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.E1.T_E.L12.coverage_gauss` | Damped AR(1) T$_E$ Gaussian 95% coverage @ L=12 |
| `0.214` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.spring_starts_JFMAM.M6_minus_M2|I_dec|L6.dACC.mean` | 春季起报 I_dec|L6：SD-NRO − Static 5D RO ΔACC |
| `0.002` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.spring_starts_JFMAM.M6_minus_M2|I_dec|L6.dACC.p_two_sided` | 春季 I_dec|L6 增益双侧 p 值 |

## 4-6. CNOP and observation-targeting summary

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.779` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B1_enso_I_I.subsurface_hE_hW_mW` | B1 enso: CNOP-I 次表层能量占比 |
| `1.224` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B1_enso_I.gamma_NL` | B1 enso: 非线性放大 γ_NL(τ=9) |
| `0.0160` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_enso.S_IP_RMS_obj` | B1 enso: Step 5.6 权威协同度 sqrt(CVaR) 口径 |
| `0.548` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B1_dec_I_I.subsurface_hE_hW_mW` | B1 dec: CNOP-I 次表层能量占比 |
| `1.016` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B1_dec_I.gamma_NL` | B1 dec: 非线性放大 γ_NL(τ=9) |
| `0.0053` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_dec.S_IP_RMS_obj` | B1 dec: Step 5.6 权威协同度 sqrt(CVaR) 口径 |
| `0.784` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B1_cvar_I_I.subsurface_hE_hW_mW` | B1 cvar: CNOP-I 次表层能量占比 |
| `-0.0719` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_cvar.S_IP_RMS_obj` | B1 cvar: Step 5.6 权威协同度 sqrt(CVaR) 口径 |
| `0.807` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B2_enso_I_I.subsurface_hE_hW_mW` | B2 enso: CNOP-I 次表层能量占比 |
| `1.169` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B2_enso_I.gamma_NL` | B2 enso: 非线性放大 γ_NL(τ=9) |
| `-0.0674` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B2_enso.S_IP_RMS_obj` | B2 enso: Step 5.6 权威协同度 sqrt(CVaR) 口径 |
| `0.902` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B2_dec_I_I.subsurface_hE_hW_mW` | B2 dec: CNOP-I 次表层能量占比 |
| `1.530` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B2_dec_I.gamma_NL` | B2 dec: 非线性放大 γ_NL(τ=9) |
| `0.1308` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B2_dec.S_IP_RMS_obj` | B2 dec: Step 5.6 权威协同度 sqrt(CVaR) 口径 |
| `0.824` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B2_cvar_I_I.subsurface_hE_hW_mW` | B2 cvar: CNOP-I 次表层能量占比 |
| `-0.1670` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B2_cvar.S_IP_RMS_obj` | B2 cvar: Step 5.6 权威协同度 sqrt(CVaR) 口径 |
| `0.811` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B3_enso_I_I.subsurface_hE_hW_mW` | B3 enso: CNOP-I 次表层能量占比 |
| `1.132` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B3_enso_I.gamma_NL` | B3 enso: 非线性放大 γ_NL(τ=9) |
| `0.0382` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B3_enso.S_IP_RMS_obj` | B3 enso: Step 5.6 权威协同度 sqrt(CVaR) 口径 |
| `0.944` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B3_dec_I_I.subsurface_hE_hW_mW` | B3 dec: CNOP-I 次表层能量占比 |
| `1.513` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B3_dec_I.gamma_NL` | B3 dec: 非线性放大 γ_NL(τ=9) |
| `0.0441` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B3_dec.S_IP_RMS_obj` | B3 dec: Step 5.6 权威协同度 sqrt(CVaR) 口径 |
| `0.804` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B3_cvar_I_I.subsurface_hE_hW_mW` | B3 cvar: CNOP-I 次表层能量占比 |
| `-0.0627` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B3_cvar.S_IP_RMS_obj` | B3 cvar: Step 5.6 权威协同度 sqrt(CVaR) 口径 |
| `11.68` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.hazard_ratio_west_over_equal_count_random` | TAO Degradation: 西太缺测相对等站数随机缺测的 h_W 危害比 |
| `9.58` | dimensionless | `calc:step6_exp4_osse_results.npz 50-group whole-cluster bootstrap(B=2000,seed=20261212) hazard_ratio q025` | TAO Degradation: 危害比自身 95% 整簇自助 CI 下界 |
| `14.48` | dimensionless | `calc:step6_exp4_osse_results.npz 50-group whole-cluster bootstrap(B=2000,seed=20261212) hazard_ratio q975` | TAO Degradation: 危害比自身 95% 整簇自助 CI 上界 |
| `-0.0003` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Random k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.260` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.1.recon|h_W.dRMSE_vs_deg` | Exp 5 Random k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0002` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Random k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.602` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.3.recon|h_W.dRMSE_vs_deg` | Exp 5 Random k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `0.0002` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Uniform Grid k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.905` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.1.recon|h_W.dRMSE_vs_deg` | Exp 5 Uniform Grid k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0003` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Uniform Grid k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.222` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.3.recon|h_W.dRMSE_vs_deg` | Exp 5 Uniform Grid k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `0.0000` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 OI-Trace k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.094` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.1.recon|h_W.dRMSE_vs_deg` | Exp 5 OI-Trace k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0020` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 OI-Trace k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.346` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.3.recon|h_W.dRMSE_vs_deg` | Exp 5 OI-Trace k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0009` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.747` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.1.recon|h_W.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0024` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.086` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.3.recon|h_W.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0022` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.381` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.1.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0032` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.054` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.3.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `0.0000` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#exp5.osse.bootstrap.P4_CNOP_ENSO.P0_Random.3.T_E|L6|sq_err.p_value` | Exp 5 CNOP-ENSO k=3 预报改善 vs Random 的整簇自助 p 值（p_floor=0.0005） |
| `-0.0006` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.980` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.1.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0017` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.302` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.3.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `0.1080` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#exp5.osse.bootstrap.P5a_CNOP_Dec_pure.P0_Random.3.T_E|L6|sq_err.p_value` | Exp 5 CNOP-Decoupling k=3 预报改善 vs Random 的整簇自助 p 值（p_floor=0.0005） |
| `-0.0020` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.467` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.1.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0031` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.128` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.3.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `0.0000` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#exp5.osse.bootstrap.P5b_CNOP_Adaptive_Switch.P0_Random.3.T_E|L6|sq_err.p_value` | Exp 5 CNOP-Adaptive k=3 预报改善 vs Random 的整簇自助 p 值（p_floor=0.0005） |

## Abstract

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `13.23` | nats | `calc:step3_exp1_audit.json audit_notes 增益归因注记` | 嵌套 5D-NLL 全模型联合增益（审计注记逐字解析：M2 515.88 → 全模型 502.65，差 13.23 nats） |
| `0.902` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B2_dec_I_I.subsurface_hE_hW_mW` | 预条件拉尼娜背景 × 解耦目标的 CNOP-I 次表层能量占比 |
| `4.276` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B2_dec_I_tau12.growth_ratio` | τ=12 月非线性放大 γ_NL（预条件拉尼娜 / 解耦） |
| `-0.0719` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_cvar.S_IP_RMS_obj` | 权威协同度（sqrt-CVaR 口径，Neutral/CVaR） |
| `11.68` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.hazard_ratio_west_over_equal_count_random` | 西太缺测相对等站数随机缺测的危害比 |
| `0.00270` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.den_significance_M6_OSSE.T_E|L6.den_rmse_scale` | T_E|L6 满编−退化 RMSE 差（K） |

## Fig 1c

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.187` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.OBS.delta_cond_Idec` | 条件解耦指数 ΔI_dec：Observed |
| `-0.205` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M2.delta_cond_Idec` | 条件解耦指数 ΔI_dec：Static 5D RO |
| `0.021` | dimensionless | `json:results/audit/step3_exp1_audit.json#exp1.M6-A.delta_cond_Idec` | 条件解耦指数 ΔI_dec：SD-NRO (IMM-CGNS) |
| `0.7792` | dimensionless | `json:results/audit/step3_exp1_audit.json#soi_attribution.share_wind` | 2023/24 SOI 归因：Internal Wind Stress 份额 |
| `-0.0201` | dimensionless | `json:results/audit/step3_exp1_audit.json#soi_attribution.share_bg_warming` | 2023/24 SOI 归因：Warm-Pool Warming 份额 |
| `0.2409` | dimensionless | `json:results/audit/step3_exp1_audit.json#soi_attribution.share_residual` | 2023/24 SOI 归因：Residual 份额 |

## Fig 1d

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `515.88` | nats | `calc:step3_exp1_audit.json audit_notes 增益归因注记（逐字解析）` | 嵌套增益基线：Static 5D RO 5D-NLL = 515.88（审计注记逐字解析） |
| `9.23` | nats | `calc:step3_exp1_audit.json audit_notes 增益归因注记` | 基线 515.88 − 通道 NLL = 9.23 nats |
| `3.48` | nats | `calc:step3_exp1_audit.json audit_notes 增益归因注记` | 基线 515.88 − 通道 NLL = 3.48 nats |
| `0.00` | nats | `calc:step3_exp1_audit.json audit_notes 增益归因注记` | 基线 515.88 − 通道 NLL = 0.00 nats |
| `13.23` | nats | `calc:step3_exp1_audit.json audit_notes 增益归因注记` | 基线 515.88 − 通道 NLL = 13.23 nats |
| `7.51` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.profile_range` | m$_W^{\mathrm{crit}}$ 轮廓似然极差（阈值弱辨识证据） |

## Fig 2a

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `5.03` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M6.reconstruction.severe_degraded_2020_2024.h_W.bias` | 2020–2024 退化段 h$_W$ 结构偏差（内部单位 ×10 → m） |
| `0.683` | dimensionless | `json:results/audit/step4_exp2_audit.json#evaluation.full_1995_2026.reconstruction.severe_degraded_2020_2024.M6.h_W.coverage95` | 退化段 h$_W$ 95% 覆盖率 |

## Fig 2b

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.844` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L3.acc` | L=3 SD-NRO T$_E$ ACC |
| `0.748` | dimensionless | `calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L=3 q025` | L=3 SD-NRO T$_E$ ACC 自身 95% 块自助 CI 下界 |
| `0.895` | dimensionless | `calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L=3 q975` | L=3 SD-NRO T$_E$ ACC 自身 95% 块自助 CI 上界 |
| `0.549` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L6.acc` | L=6 SD-NRO T$_E$ ACC |
| `0.347` | dimensionless | `calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L=6 q025` | L=6 SD-NRO T$_E$ ACC 自身 95% 块自助 CI 下界 |
| `0.665` | dimensionless | `calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L=6 q975` | L=6 SD-NRO T$_E$ ACC 自身 95% 块自助 CI 上界 |
| `0.229` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L9.acc` | L=9 SD-NRO T$_E$ ACC |
| `0.016` | dimensionless | `calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L=9 q025` | L=9 SD-NRO T$_E$ ACC 自身 95% 块自助 CI 下界 |
| `0.390` | dimensionless | `calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L=9 q975` | L=9 SD-NRO T$_E$ ACC 自身 95% 块自助 CI 上界 |
| `0.082` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L12.acc` | L=12 SD-NRO T$_E$ ACC |
| `-0.152` | dimensionless | `calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L=12 q025` | L=12 SD-NRO T$_E$ ACC 自身 95% 块自助 CI 下界 |
| `0.285` | dimensionless | `calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L=12 q975` | L=12 SD-NRO T$_E$ ACC 自身 95% 块自助 CI 上界 |

## Fig 2c

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.214` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.spring_starts_JFMAM.M6_minus_M2|I_dec|L6.dACC.mean` | 春季起报（JFMAM）I$_{dec}$ L=6 的 SD-NRO − Static 5D RO ΔACC |
| `0.002` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.spring_starts_JFMAM.M6_minus_M2|I_dec|L6.dACC.p_two_sided` | 春季 I$_{dec}$ L=6 增益块自助双侧 p 值 |

## Fig 3a

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.1977` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_I.oos_mean` | Neutral (B1) × ENSO: OOS 权威 $J_I$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.0044` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_P.oos_mean` | Neutral (B1) × ENSO: OOS 权威 $J_P$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.2694` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_IP.oos_mean` | Neutral (B1) × ENSO: OOS 权威 $J_{IP}$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.0133` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_I.oos_mean` | Neutral (B1) × Decoupling: OOS 权威 $J_I$（dimensionless，K_eval=1000，CI 为块自助 95%） |
| `0.0063` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_P.oos_mean` | Neutral (B1) × Decoupling: OOS 权威 $J_P$（dimensionless，K_eval=1000，CI 为块自助 95%） |
| `0.0383` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_IP.oos_mean` | Neutral (B1) × Decoupling: OOS 权威 $J_{IP}$（dimensionless，K_eval=1000，CI 为块自助 95%） |
| `0.3155` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_I.oos_mean` | Neutral (B1) × CVaR$_{0.95}$: OOS 权威 $J_I$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.0276` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_P.oos_mean` | Neutral (B1) × CVaR$_{0.95}$: OOS 权威 $J_P$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.4563` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_IP.oos_mean` | Neutral (B1) × CVaR$_{0.95}$: OOS 权威 $J_{IP}$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.1342` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_I.oos_mean` | Precond. La Niña (B2) × ENSO: OOS 权威 $J_I$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.0090` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_P.oos_mean` | Precond. La Niña (B2) × ENSO: OOS 权威 $J_P$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.1851` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_IP.oos_mean` | Precond. La Niña (B2) × ENSO: OOS 权威 $J_{IP}$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.0123` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_I.oos_mean` | Precond. La Niña (B2) × Decoupling: OOS 权威 $J_I$（dimensionless，K_eval=1000，CI 为块自助 95%） |
| `0.0129` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_P.oos_mean` | Precond. La Niña (B2) × Decoupling: OOS 权威 $J_P$（dimensionless，K_eval=1000，CI 为块自助 95%） |
| `0.0644` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_IP.oos_mean` | Precond. La Niña (B2) × Decoupling: OOS 权威 $J_{IP}$（dimensionless，K_eval=1000，CI 为块自助 95%） |
| `0.2631` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_I.oos_mean` | Precond. La Niña (B2) × CVaR$_{0.95}$: OOS 权威 $J_I$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.0464` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_P.oos_mean` | Precond. La Niña (B2) × CVaR$_{0.95}$: OOS 权威 $J_P$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.3681` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_IP.oos_mean` | Precond. La Niña (B2) × CVaR$_{0.95}$: OOS 权威 $J_{IP}$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.2225` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_I.oos_mean` | Warm Transition (B3) × ENSO: OOS 权威 $J_I$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.0148` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_P.oos_mean` | Warm Transition (B3) × ENSO: OOS 权威 $J_P$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.3797` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_IP.oos_mean` | Warm Transition (B3) × ENSO: OOS 权威 $J_{IP}$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.0267` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_I.oos_mean` | Warm Transition (B3) × Decoupling: OOS 权威 $J_I$（dimensionless，K_eval=1000，CI 为块自助 95%） |
| `0.0454` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_P.oos_mean` | Warm Transition (B3) × Decoupling: OOS 权威 $J_P$（dimensionless，K_eval=1000，CI 为块自助 95%） |
| `0.1545` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_IP.oos_mean` | Warm Transition (B3) × Decoupling: OOS 权威 $J_{IP}$（dimensionless，K_eval=1000，CI 为块自助 95%） |
| `0.2992` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_I.oos_mean` | Warm Transition (B3) × CVaR$_{0.95}$: OOS 权威 $J_I$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.0605` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_P.oos_mean` | Warm Transition (B3) × CVaR$_{0.95}$: OOS 权威 $J_P$（K^2，K_eval=1000，CI 为块自助 95%） |
| `0.5526` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_IP.oos_mean` | Warm Transition (B3) × CVaR$_{0.95}$: OOS 权威 $J_{IP}$（K^2，K_eval=1000，CI 为块自助 95%） |

## Fig 3b

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.779` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B1_enso_I_I.subsurface_hE_hW_mW` | B1 enso: CNOP-I 次表层（h_E,h_W,m_W）能量占比 |
| `0.548` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B1_dec_I_I.subsurface_hE_hW_mW` | B1 dec: CNOP-I 次表层（h_E,h_W,m_W）能量占比 |
| `0.807` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B2_enso_I_I.subsurface_hE_hW_mW` | B2 enso: CNOP-I 次表层（h_E,h_W,m_W）能量占比 |
| `0.902` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B2_dec_I_I.subsurface_hE_hW_mW` | B2 dec: CNOP-I 次表层（h_E,h_W,m_W）能量占比 |
| `0.811` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B3_enso_I_I.subsurface_hE_hW_mW` | B3 enso: CNOP-I 次表层（h_E,h_W,m_W）能量占比 |
| `0.944` | dimensionless | `json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B3_dec_I_I.subsurface_hE_hW_mW` | B3 dec: CNOP-I 次表层（h_E,h_W,m_W）能量占比 |

## Fig 3c

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `1.014` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B1_enso_I_tau3.growth_ratio` | Neutral (B1) ENSO: 非线性放大 γ_NL(τ=3 月) |
| `1.108` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B1_enso_I_tau6.growth_ratio` | Neutral (B1) ENSO: 非线性放大 γ_NL(τ=6 月) |
| `1.222` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B1_enso_I_tau12.growth_ratio` | Neutral (B1) ENSO: 非线性放大 γ_NL(τ=12 月) |
| `1.037` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B1_dec_I_tau3.growth_ratio` | Neutral (B1) Decoupling: 非线性放大 γ_NL(τ=3 月) |
| `1.130` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B1_dec_I_tau6.growth_ratio` | Neutral (B1) Decoupling: 非线性放大 γ_NL(τ=6 月) |
| `2.060` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B1_dec_I_tau12.growth_ratio` | Neutral (B1) Decoupling: 非线性放大 γ_NL(τ=12 月) |
| `1.001` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B2_enso_I_tau3.growth_ratio` | Precond. La Niña (B2) ENSO: 非线性放大 γ_NL(τ=3 月) |
| `0.998` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B2_enso_I_tau6.growth_ratio` | Precond. La Niña (B2) ENSO: 非线性放大 γ_NL(τ=6 月) |
| `1.120` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B2_enso_I_tau12.growth_ratio` | Precond. La Niña (B2) ENSO: 非线性放大 γ_NL(τ=12 月) |
| `1.051` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B2_dec_I_tau3.growth_ratio` | Precond. La Niña (B2) Decoupling: 非线性放大 γ_NL(τ=3 月) |
| `1.007` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B2_dec_I_tau6.growth_ratio` | Precond. La Niña (B2) Decoupling: 非线性放大 γ_NL(τ=6 月) |
| `4.276` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B2_dec_I_tau12.growth_ratio` | Precond. La Niña (B2) Decoupling: 非线性放大 γ_NL(τ=12 月) |
| `1.021` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B3_enso_I_tau3.growth_ratio` | Warm Transition (B3) ENSO: 非线性放大 γ_NL(τ=3 月) |
| `0.931` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B3_enso_I_tau6.growth_ratio` | Warm Transition (B3) ENSO: 非线性放大 γ_NL(τ=6 月) |
| `0.959` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B3_enso_I_tau12.growth_ratio` | Warm Transition (B3) ENSO: 非线性放大 γ_NL(τ=12 月) |
| `1.090` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B3_dec_I_tau3.growth_ratio` | Warm Transition (B3) Decoupling: 非线性放大 γ_NL(τ=3 月) |
| `1.026` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B3_dec_I_tau6.growth_ratio` | Warm Transition (B3) Decoupling: 非线性放大 γ_NL(τ=6 月) |
| `0.846` | dimensionless | `json:results/audit/step5_exp3_audit.json#profiles.B3_dec_I_tau12.growth_ratio` | Warm Transition (B3) Decoupling: 非线性放大 γ_NL(τ=12 月) |
| `0.997` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B1_enso_I.abs_cos` | Neutral (B1) ENSO: |cos(CNOP-I, LSV)| at τ=9 |
| `0.989` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B1_dec_I.abs_cos` | Neutral (B1) Decoupling: |cos(CNOP-I, LSV)| at τ=9 |
| `0.984` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B2_enso_I.abs_cos` | Precond. La Niña (B2) ENSO: |cos(CNOP-I, LSV)| at τ=9 |
| `0.092` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B2_dec_I.abs_cos` | Precond. La Niña (B2) Decoupling: |cos(CNOP-I, LSV)| at τ=9 |
| `1.000` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B3_enso_I.abs_cos` | Warm Transition (B3) ENSO: |cos(CNOP-I, LSV)| at τ=9 |
| `0.967` | dimensionless | `json:results/audit/step5_exp3_audit.json#lsv_comparison.B3_dec_I.abs_cos` | Warm Transition (B3) Decoupling: |cos(CNOP-I, LSV)| at τ=9 |

## Fig 3d

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `1.048` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_D.gamma_NL` | Mar 1997 ENSO D: 非线性 LSV 基线 γ_NL |
| `0.744` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_D.ratio_vs_linear_tangent` | Mar 1997 ENSO D: 线性切线比 |
| `1.012` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_Pa.gamma_NL` | Mar 1997 ENSO $P_a$: 非线性 LSV 基线 γ_NL |
| `0.734` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_Pa.ratio_vs_linear_tangent` | Mar 1997 ENSO $P_a$: 线性切线比 |
| `1.404` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_D.gamma_NL` | Mar 1997 Decoup D: 非线性 LSV 基线 γ_NL |
| `0.652` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_D.ratio_vs_linear_tangent` | Mar 1997 Decoup D: 线性切线比 |
| `1.249` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_Pa.gamma_NL` | Mar 1997 Decoup $P_a$: 非线性 LSV 基线 γ_NL |
| `0.638` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_Pa.ratio_vs_linear_tangent` | Mar 1997 Decoup $P_a$: 线性切线比 |
| `1.155` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_D.gamma_NL` | Mar 2022 ENSO D: 非线性 LSV 基线 γ_NL |
| `1.288` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_D.ratio_vs_linear_tangent` | Mar 2022 ENSO D: 线性切线比 |
| `1.035` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_Pa.gamma_NL` | Mar 2022 ENSO $P_a$: 非线性 LSV 基线 γ_NL |
| `1.152` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_Pa.ratio_vs_linear_tangent` | Mar 2022 ENSO $P_a$: 线性切线比 |
| `2.140` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_D.gamma_NL` | Mar 2022 Decoup D: 非线性 LSV 基线 γ_NL |
| `5.313` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_D.ratio_vs_linear_tangent` | Mar 2022 Decoup D: 线性切线比 |
| `1.886` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_Pa.gamma_NL` | Mar 2022 Decoup $P_a$: 非线性 LSV 基线 γ_NL |
| `8.479` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_Pa.ratio_vs_linear_tangent` | Mar 2022 Decoup $P_a$: 线性切线比 |
| `1.128` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_D.gamma_NL` | Mar 2023 ENSO D: 非线性 LSV 基线 γ_NL |
| `0.883` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_D.ratio_vs_linear_tangent` | Mar 2023 ENSO D: 线性切线比 |
| `1.036` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_Pa.gamma_NL` | Mar 2023 ENSO $P_a$: 非线性 LSV 基线 γ_NL |
| `0.870` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_Pa.ratio_vs_linear_tangent` | Mar 2023 ENSO $P_a$: 线性切线比 |
| `1.662` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_D.gamma_NL` | Mar 2023 Decoup D: 非线性 LSV 基线 γ_NL |
| `0.884` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_D.ratio_vs_linear_tangent` | Mar 2023 Decoup D: 线性切线比 |
| `1.517` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_Pa.gamma_NL` | Mar 2023 Decoup $P_a$: 非线性 LSV 基线 γ_NL |
| `1.016` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_Pa.ratio_vs_linear_tangent` | Mar 2023 Decoup $P_a$: 线性切线比 |

## Fig 4a

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.0160` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_enso.S_IP_RMS_obj` | Step 5.6 权威 sqrt(CVaR) 口径协同度 |
| `0.0053` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_dec.S_IP_RMS_obj` | Step 5.6 权威 sqrt(CVaR) 口径协同度 |
| `-0.0719` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_cvar.S_IP_RMS_obj` | Step 5.6 权威 sqrt(CVaR) 口径协同度 |
| `-0.0674` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B2_enso.S_IP_RMS_obj` | Step 5.6 权威 sqrt(CVaR) 口径协同度 |
| `0.1308` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B2_dec.S_IP_RMS_obj` | Step 5.6 权威 sqrt(CVaR) 口径协同度 |
| `-0.1670` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B2_cvar.S_IP_RMS_obj` | Step 5.6 权威 sqrt(CVaR) 口径协同度 |
| `0.0382` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B3_enso.S_IP_RMS_obj` | Step 5.6 权威 sqrt(CVaR) 口径协同度 |
| `0.0441` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B3_dec.S_IP_RMS_obj` | Step 5.6 权威 sqrt(CVaR) 口径协同度 |
| `-0.0627` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B3_cvar.S_IP_RMS_obj` | Step 5.6 权威 sqrt(CVaR) 口径协同度 |
| `0.0597` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_cvar.cvar.R_cross_cvar_tailmask` | CVaR 组尾部权威交叉残差 R_cross（尾部掩码口径） |
| `0.0633` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B2_cvar.cvar.R_cross_cvar_tailmask` | CVaR 组尾部权威交叉残差 R_cross（尾部掩码口径） |
| `0.0509` | dimensionless | `json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B3_cvar.cvar.R_cross_cvar_tailmask` | CVaR 组尾部权威交叉残差 R_cross（尾部掩码口径） |

## Fig 4b

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.300` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B1_enso.P_share_additive.G2_mu_dec_mW_crit` | 纯 P 的 G2（μ_dec + m_W_crit）加性份额 |
| `0.720` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B1_enso.IP_share_additive.G2_mu_dec_mW_crit` | IP 增量的 G2（μ_dec + m_W_crit）加性份额 |
| `0.748` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B1_dec.P_share_additive.G2_mu_dec_mW_crit` | 纯 P 的 G2（μ_dec + m_W_crit）加性份额 |
| `0.839` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B1_dec.IP_share_additive.G2_mu_dec_mW_crit` | IP 增量的 G2（μ_dec + m_W_crit）加性份额 |
| `0.000` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B1_cvar.P_share_additive.G2_mu_dec_mW_crit` | 纯 P 的 G2（μ_dec + m_W_crit）加性份额 |
| `0.543` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B1_cvar.IP_share_additive.G2_mu_dec_mW_crit` | IP 增量的 G2（μ_dec + m_W_crit）加性份额 |
| `0.004` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B2_enso.P_share_additive.G2_mu_dec_mW_crit` | 纯 P 的 G2（μ_dec + m_W_crit）加性份额 |
| `0.530` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B2_enso.IP_share_additive.G2_mu_dec_mW_crit` | IP 增量的 G2（μ_dec + m_W_crit）加性份额 |
| `0.918` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B2_dec.P_share_additive.G2_mu_dec_mW_crit` | 纯 P 的 G2（μ_dec + m_W_crit）加性份额 |
| `0.979` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B2_dec.IP_share_additive.G2_mu_dec_mW_crit` | IP 增量的 G2（μ_dec + m_W_crit）加性份额 |
| `0.000` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B2_cvar.P_share_additive.G2_mu_dec_mW_crit` | 纯 P 的 G2（μ_dec + m_W_crit）加性份额 |
| `0.485` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B2_cvar.IP_share_additive.G2_mu_dec_mW_crit` | IP 增量的 G2（μ_dec + m_W_crit）加性份额 |
| `0.834` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B3_enso.P_share_additive.G2_mu_dec_mW_crit` | 纯 P 的 G2（μ_dec + m_W_crit）加性份额 |
| `0.863` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B3_enso.IP_share_additive.G2_mu_dec_mW_crit` | IP 增量的 G2（μ_dec + m_W_crit）加性份额 |
| `0.973` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B3_dec.P_share_additive.G2_mu_dec_mW_crit` | 纯 P 的 G2（μ_dec + m_W_crit）加性份额 |
| `0.959` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B3_dec.IP_share_additive.G2_mu_dec_mW_crit` | IP 增量的 G2（μ_dec + m_W_crit）加性份额 |
| `0.029` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B3_cvar.P_share_additive.G2_mu_dec_mW_crit` | 纯 P 的 G2（μ_dec + m_W_crit）加性份额 |
| `0.822` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.B3_cvar.IP_share_additive.G2_mu_dec_mW_crit` | IP 增量的 G2（μ_dec + m_W_crit）加性份额 |

## Fig 4d

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.00092` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.25.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.25 |
| `0.00016` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.25.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.25 |
| `0.00000` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.25.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.25 |
| `0.00007` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.25.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.25 |
| `0.00017` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.25.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.25 |
| `0.00037` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.55.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.55 |
| `0.00006` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.55.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.55 |
| `0.00000` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.55.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.55 |
| `0.00002` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.55.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.55 |
| `0.00004` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_enso@mWcrit=0.55.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.55 |
| `0.00259` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.25.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.25 |
| `0.00051` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.25.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.25 |
| `0.00000` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.25.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.25 |
| `0.00027` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.25.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.25 |
| `0.00074` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.25.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.25 |
| `0.00132` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.55.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.55 |
| `0.00023` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.55.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.55 |
| `0.00000` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.55.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.55 |
| `0.00010` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.55.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.55 |
| `0.00026` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B1_dec@mWcrit=0.55.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.55 |
| `0.00032` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.25.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.25 |
| `0.00008` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.25.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.25 |
| `0.00000` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.25.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.25 |
| `0.00008` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.25.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.25 |
| `0.00030` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.25.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.25 |
| `0.00031` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.55.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.55 |
| `0.00008` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.55.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.55 |
| `0.00000` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.55.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.55 |
| `0.00007` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.55.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.55 |
| `0.00025` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_enso@mWcrit=0.55.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.55 |
| `0.00363` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.25.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.25 |
| `0.00091` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.25.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.25 |
| `0.00000` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.25.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.25 |
| `0.00088` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.25.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.25 |
| `0.00336` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.25.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.25 |
| `0.00355` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.55.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.55 |
| `0.00087` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.55.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.55 |
| `0.00000` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.55.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.55 |
| `0.00078` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.55.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.55 |
| `0.00283` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B2_dec@mWcrit=0.55.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.55 |
| `0.00527` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.25.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.25 |
| `0.00126` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.25.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.25 |
| `0.00000` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.25.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.25 |
| `0.00104` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.25.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.25 |
| `0.00353` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.25.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.25 |
| `0.00440` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.55.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.55 |
| `0.00099` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.55.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.55 |
| `0.00000` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.55.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.55 |
| `0.00067` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.55.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.55 |
| `0.00205` | K^2 | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_enso@mWcrit=0.55.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.55 |
| `0.01789` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.25.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.25 |
| `0.00408` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.25.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.25 |
| `0.00000` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.25.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.25 |
| `0.00297` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.25.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.25 |
| `0.00946` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.25.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.25 |
| `0.01306` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.55.J_by_delta.-0.50` | m_W_crit 参考扫描 J(δ=-0.50) @ ref=0.55 |
| `0.00274` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.55.J_by_delta.-0.25` | m_W_crit 参考扫描 J(δ=-0.25) @ ref=0.55 |
| `0.00000` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.55.J_by_delta.+0.00` | m_W_crit 参考扫描 J(δ=+0.00) @ ref=0.55 |
| `0.00165` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.55.J_by_delta.+0.25` | m_W_crit 参考扫描 J(δ=+0.25) @ ref=0.55 |
| `0.00481` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.B3_dec@mWcrit=0.55.J_by_delta.+0.50` | m_W_crit 参考扫描 J(δ=+0.50) @ ref=0.55 |
| `0` | count | `calc:taskB.mWcrit_reference_sensitivity 12 组 prefers_positive_raise_gate_off 计数` | 偏好正向抬门（关闭门控）的组合数 = 0/12 |

## Fig 5a

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `85` | count | `json:results/audit/step6_exp4_exp5_audit.json#sites.n` | 85 站（67 核心实心 + 18 非核心空心） |
| `67` | count | `json:results/audit/step6_exp4_exp5_audit.json#sites.n_core` | 核心站数 |

## Fig 5b

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `4.113` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M6.reconstruction.degraded_2011_2026.h_W.rmse` | Real History: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `2.723` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M6.reconstruction.degraded_2011_2026.h_E.rmse` | Real History: h$_E$ 重构 RMSE（内部 ×10 → m） |
| `0.589` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M6.forecast.T_E.L6.acc` | Real History: T$_E$ L=6 ACC |
| `0.682` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M6.forecast.T34.L6.acc` | Real History: T$_34$ L=6 ACC |
| `9.901` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M6.reconstruction.degraded_2011_2026.h_W.rmse` | No TAO: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `6.722` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M6.reconstruction.degraded_2011_2026.h_E.rmse` | No TAO: h$_E$ 重构 RMSE（内部 ×10 → m） |
| `0.516` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M6.forecast.T_E.L6.acc` | No TAO: T$_E$ L=6 ACC |
| `0.601` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M6.forecast.T34.L6.acc` | No TAO: T$_34$ L=6 ACC |
| `5.994` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M6.reconstruction.degraded_2011_2026.h_W.rmse` | West Blackout: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `2.703` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M6.reconstruction.degraded_2011_2026.h_E.rmse` | West Blackout: h$_E$ 重构 RMSE（内部 ×10 → m） |
| `0.574` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M6.forecast.T_E.L6.acc` | West Blackout: T$_E$ L=6 ACC |
| `0.648` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M6.forecast.T34.L6.acc` | West Blackout: T$_34$ L=6 ACC |
| `4.074` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M6.reconstruction.degraded_2011_2026.h_W.rmse` | East Blackout: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `6.490` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M6.reconstruction.degraded_2011_2026.h_E.rmse` | East Blackout: h$_E$ 重构 RMSE（内部 ×10 → m） |
| `0.567` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M6.forecast.T_E.L6.acc` | East Blackout: T$_E$ L=6 ACC |
| `0.682` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M6.forecast.T34.L6.acc` | East Blackout: T$_34$ L=6 ACC |
| `3.903` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S4_equatorial_only.M6.reconstruction.degraded_2011_2026.h_W.rmse` | Equatorial Only: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `3.557` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S4_equatorial_only.M6.reconstruction.degraded_2011_2026.h_E.rmse` | Equatorial Only: h$_E$ 重构 RMSE（内部 ×10 → m） |
| `0.593` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S4_equatorial_only.M6.forecast.T_E.L6.acc` | Equatorial Only: T$_E$ L=6 ACC |
| `0.681` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S4_equatorial_only.M6.forecast.T34.L6.acc` | Equatorial Only: T$_34$ L=6 ACC |
| `6.923` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S5_off_eq_only.M6.reconstruction.degraded_2011_2026.h_W.rmse` | Off-Equatorial Only: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `6.756` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S5_off_eq_only.M6.reconstruction.degraded_2011_2026.h_E.rmse` | Off-Equatorial Only: h$_E$ 重构 RMSE（内部 ×10 → m） |
| `0.510` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S5_off_eq_only.M6.forecast.T_E.L6.acc` | Off-Equatorial Only: T$_E$ L=6 ACC |
| `0.617` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S5_off_eq_only.M6.forecast.T34.L6.acc` | Off-Equatorial Only: T$_34$ L=6 ACC |

## Fig 5c

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `1.574` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_full_core67.M6.reconstruction.h_W.rmse` | MC_full_core67: h$_W$ 重构 RMSE（内部 ×10 → m，50 组 MC 合并，同一滤波架构） |
| `1.806` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_match_west.M6.reconstruction.h_W.rmse` | MC_rand_match_west: h$_W$ 重构 RMSE（内部 ×10 → m，50 组 MC 合并，同一滤波架构） |
| `4.284` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_west_drop.M6.reconstruction.h_W.rmse` | MC_west_drop: h$_W$ 重构 RMSE（内部 ×10 → m，50 组 MC 合并，同一滤波架构） |
| `1.707` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_east_drop.M6.reconstruction.h_W.rmse` | MC_east_drop: h$_W$ 重构 RMSE（内部 ×10 → m，50 组 MC 合并，同一滤波架构） |
| `11.68` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.hazard_ratio_west_over_equal_count_random` | West-Drop 相对等站数随机缺测的 h$_W$ 危害比 |
| `9.58` | dimensionless | `calc:step6_exp4_osse_results.npz 50-group whole-cluster bootstrap(B=2000,seed=20261212) hazard_ratio q025` | 危害比自身 95% 整簇自助 CI 下界 |
| `14.48` | dimensionless | `calc:step6_exp4_osse_results.npz 50-group whole-cluster bootstrap(B=2000,seed=20261212) hazard_ratio q975` | 危害比自身 95% 整簇自助 CI 上界 |
| `13.84` | m^2 | `json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.bootstrap_west_minus_rand_match_sq_err.ci95.0` | West-Drop 减等站数随机缺测 ΔMSE 95% CI 下界（内部单位² ×100 → m²） |
| `17.39` | m^2 | `json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.bootstrap_west_minus_rand_match_sq_err.ci95.1` | West-Drop 减等站数随机缺测 ΔMSE 95% CI 上界（内部单位² ×100 → m²） |

## Fig 5d

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `1.574` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_full_core67.M6.reconstruction.h_W.rmse` | SD-NRO (IMM-CGNS) @ MC_full_core67: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `2.087` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_50.M6.reconstruction.h_W.rmse` | SD-NRO (IMM-CGNS) @ MC_rand_50: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `3.258` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_hist_2020_2024.M6.reconstruction.h_W.rmse` | SD-NRO (IMM-CGNS) @ MC_hist_2020_2024: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `4.284` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_west_drop.M6.reconstruction.h_W.rmse` | SD-NRO (IMM-CGNS) @ MC_west_drop: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `4.992` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_no_tao.M6.reconstruction.h_W.rmse` | SD-NRO (IMM-CGNS) @ MC_no_tao: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `1.574` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_full_core67.M5.reconstruction.h_W.rmse` | SD-NRO (Single-Gauss) @ MC_full_core67: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `2.087` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_50.M5.reconstruction.h_W.rmse` | SD-NRO (Single-Gauss) @ MC_rand_50: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `3.258` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_hist_2020_2024.M5.reconstruction.h_W.rmse` | SD-NRO (Single-Gauss) @ MC_hist_2020_2024: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `4.284` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_west_drop.M5.reconstruction.h_W.rmse` | SD-NRO (Single-Gauss) @ MC_west_drop: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `4.993` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_no_tao.M5.reconstruction.h_W.rmse` | SD-NRO (Single-Gauss) @ MC_no_tao: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `1.665` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_full_core67.M4.reconstruction.h_W.rmse` | SD-NRO (EnKF) @ MC_full_core67: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `2.222` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_50.M4.reconstruction.h_W.rmse` | SD-NRO (EnKF) @ MC_rand_50: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `3.474` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_hist_2020_2024.M4.reconstruction.h_W.rmse` | SD-NRO (EnKF) @ MC_hist_2020_2024: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `4.619` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_west_drop.M4.reconstruction.h_W.rmse` | SD-NRO (EnKF) @ MC_west_drop: h$_W$ 重构 RMSE（内部 ×10 → m） |
| `5.338` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_no_tao.M4.reconstruction.h_W.rmse` | SD-NRO (EnKF) @ MC_no_tao: h$_W$ 重构 RMSE（内部 ×10 → m） |

## Fig 6a

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.711` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P2_Trace_OI.5.share_West` | 策略 P2 k=5 经度带/赤道带选站占比 |
| `0.017` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P2_Trace_OI.5.share_Central` | 策略 P2 k=5 经度带/赤道带选站占比 |
| `0.272` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P2_Trace_OI.5.share_East` | 策略 P2 k=5 经度带/赤道带选站占比 |
| `0.900` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P2_Trace_OI.5.share_equatorial_absLat_le2.5` | 策略 P2 k=5 经度带/赤道带选站占比 |
| `0.341` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P4_CNOP_ENSO.5.share_West` | 策略 P4 k=5 经度带/赤道带选站占比 |
| `0.001` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P4_CNOP_ENSO.5.share_Central` | 策略 P4 k=5 经度带/赤道带选站占比 |
| `0.659` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P4_CNOP_ENSO.5.share_East` | 策略 P4 k=5 经度带/赤道带选站占比 |
| `0.875` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P4_CNOP_ENSO.5.share_equatorial_absLat_le2.5` | 策略 P4 k=5 经度带/赤道带选站占比 |
| `0.670` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P5a_CNOP_Dec_pure.5.share_West` | 策略 P5a k=5 经度带/赤道带选站占比 |
| `0.005` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P5a_CNOP_Dec_pure.5.share_Central` | 策略 P5a k=5 经度带/赤道带选站占比 |
| `0.325` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P5a_CNOP_Dec_pure.5.share_East` | 策略 P5a k=5 经度带/赤道带选站占比 |
| `0.847` | dimensionless | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.P5a_CNOP_Dec_pure.5.share_equatorial_absLat_le2.5` | 策略 P5a k=5 经度带/赤道带选站占比 |

## Fig 6b

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `-0.6022` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.3.recon|h_W.dRMSE_vs_deg` | Random k=3: ΔRMSE(h$_W$) vs 退化基座（内部 ×10 → m，负=改善） |
| `-0.0002` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.3.forecast|T_E|L6.dRMSE_vs_deg` | Random k=3: ΔRMSE(T$_E$|L6) vs 退化基座（K，负=改善） |
| `-1.2217` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.3.recon|h_W.dRMSE_vs_deg` | Uniform Grid k=3: ΔRMSE(h$_W$) vs 退化基座（内部 ×10 → m，负=改善） |
| `-0.0003` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.3.forecast|T_E|L6.dRMSE_vs_deg` | Uniform Grid k=3: ΔRMSE(T$_E$|L6) vs 退化基座（K，负=改善） |
| `-1.3464` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.3.recon|h_W.dRMSE_vs_deg` | OI-Trace k=3: ΔRMSE(h$_W$) vs 退化基座（内部 ×10 → m，负=改善） |
| `-0.0020` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.3.forecast|T_E|L6.dRMSE_vs_deg` | OI-Trace k=3: ΔRMSE(T$_E$|L6) vs 退化基座（K，负=改善） |
| `-1.0857` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.3.recon|h_W.dRMSE_vs_deg` | LSV-Targeted k=3: ΔRMSE(h$_W$) vs 退化基座（内部 ×10 → m，负=改善） |
| `-0.0024` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.3.forecast|T_E|L6.dRMSE_vs_deg` | LSV-Targeted k=3: ΔRMSE(T$_E$|L6) vs 退化基座（K，负=改善） |
| `-1.0535` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.3.recon|h_W.dRMSE_vs_deg` | CNOP-ENSO k=3: ΔRMSE(h$_W$) vs 退化基座（内部 ×10 → m，负=改善） |
| `-0.0032` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.3.forecast|T_E|L6.dRMSE_vs_deg` | CNOP-ENSO k=3: ΔRMSE(T$_E$|L6) vs 退化基座（K，负=改善） |
| `-1.3024` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.3.recon|h_W.dRMSE_vs_deg` | CNOP-Decoupling k=3: ΔRMSE(h$_W$) vs 退化基座（内部 ×10 → m，负=改善） |
| `-0.0017` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.3.forecast|T_E|L6.dRMSE_vs_deg` | CNOP-Decoupling k=3: ΔRMSE(T$_E$|L6) vs 退化基座（K，负=改善） |
| `-1.1281` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.3.recon|h_W.dRMSE_vs_deg` | CNOP-Adaptive k=3: ΔRMSE(h$_W$) vs 退化基座（内部 ×10 → m，负=改善） |
| `-0.0031` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.3.forecast|T_E|L6.dRMSE_vs_deg` | CNOP-Adaptive k=3: ΔRMSE(T$_E$|L6) vs 退化基座（K，负=改善） |
| `0.00270` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.den_significance_M6_OSSE.T_E|L6.den_rmse_scale` | full–deg gap（T$_E$|L6：退化 − 满编 RMSE 差） |

## Fig 6c

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `-1.684` | m | `calc:track4b MC_full_core67 − MC_hist_2020_2024 的 h_W RMSE（内部 ×10 → m）` | 满编−退化 h$_W$ RMSE 差 = 1.574 − 3.258 = -1.684 m |

## Fig 6d

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.8288` | K | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P0_Random.10.T_E|L6.rmse` | Random k=10: T$_E$|L6 绝对 RMSE（K） |
| `1.902` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P0_Random.10.recon.h_W.rmse` | Random k=10: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `0.8328` | K | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P1_Uniform_Grid.10.T_E|L6.rmse` | Uniform Grid k=10: T$_E$|L6 绝对 RMSE（K） |
| `1.797` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P1_Uniform_Grid.10.recon.h_W.rmse` | Uniform Grid k=10: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `0.8221` | K | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P2_Trace_OI.10.T_E|L6.rmse` | OI-Trace k=10: T$_E$|L6 绝对 RMSE（K） |
| `1.460` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P2_Trace_OI.10.recon.h_W.rmse` | OI-Trace k=10: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `0.8185` | K | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P3_LSV_Targeted.10.T_E|L6.rmse` | LSV-Targeted k=10: T$_E$|L6 绝对 RMSE（K） |
| `1.454` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P3_LSV_Targeted.10.recon.h_W.rmse` | LSV-Targeted k=10: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `0.8205` | K | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P4_CNOP_ENSO.10.T_E|L6.rmse` | CNOP-ENSO k=10: T$_E$|L6 绝对 RMSE（K） |
| `1.723` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P4_CNOP_ENSO.10.recon.h_W.rmse` | CNOP-ENSO k=10: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `0.8214` | K | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P5a_CNOP_Dec_pure.10.T_E|L6.rmse` | CNOP-Decoupling k=10: T$_E$|L6 绝对 RMSE（K） |
| `1.617` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P5a_CNOP_Dec_pure.10.recon.h_W.rmse` | CNOP-Decoupling k=10: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `0.8208` | K | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P5b_CNOP_Adaptive_Switch.10.T_E|L6.rmse` | CNOP-Adaptive k=10: T$_E$|L6 绝对 RMSE（K） |
| `1.668` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.P5b_CNOP_Adaptive_Switch.10.recon.h_W.rmse` | CNOP-Adaptive k=10: h$_W$ 绝对 RMSE（内部 ×10 → m） |

## SI. CNOP ablations and radius scan

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.9959` | dimensionless | `json:results/audit/step5_exp3_audit.json#ablation_5d.B1_enso_I_5D.ratio_5D_over_6D` | B1_enso: J_5D / J_6D（5D 消融一致性） |
| `0.9982` | dimensionless | `json:results/audit/step5_exp3_audit.json#ablation_5d.B1_dec_I_5D.ratio_5D_over_6D` | B1_dec: J_5D / J_6D（5D 消融一致性） |
| `0.9958` | dimensionless | `json:results/audit/step5_exp3_audit.json#ablation_5d.B1_cvar_I_5D.ratio_5D_over_6D` | B1_cvar: J_5D / J_6D（5D 消融一致性） |
| `0.9994` | dimensionless | `json:results/audit/step5_exp3_audit.json#ablation_5d.B2_enso_I_5D.ratio_5D_over_6D` | B2_enso: J_5D / J_6D（5D 消融一致性） |
| `0.9881` | dimensionless | `json:results/audit/step5_exp3_audit.json#ablation_5d.B2_dec_I_5D.ratio_5D_over_6D` | B2_dec: J_5D / J_6D（5D 消融一致性） |
| `0.9993` | dimensionless | `json:results/audit/step5_exp3_audit.json#ablation_5d.B2_cvar_I_5D.ratio_5D_over_6D` | B2_cvar: J_5D / J_6D（5D 消融一致性） |
| `0.9921` | dimensionless | `json:results/audit/step5_exp3_audit.json#ablation_5d.B3_enso_I_5D.ratio_5D_over_6D` | B3_enso: J_5D / J_6D（5D 消融一致性） |
| `0.9548` | dimensionless | `json:results/audit/step5_exp3_audit.json#ablation_5d.B3_dec_I_5D.ratio_5D_over_6D` | B3_dec: J_5D / J_6D（5D 消融一致性） |
| `0.9939` | dimensionless | `json:results/audit/step5_exp3_audit.json#ablation_5d.B3_cvar_I_5D.ratio_5D_over_6D` | B3_cvar: J_5D / J_6D（5D 消融一致性） |
| `0.0486` | K^2 | `json:results/audit/step5_exp3_audit.json#radius_scan.radius_I_0.3` | B_I 半径扫描 r=0.3 |
| `0.1398` | K^2 | `json:results/audit/step5_exp3_audit.json#radius_scan.radius_I_0.5` | B_I 半径扫描 r=0.5 |
| `0.3781` | K^2 | `json:results/audit/step5_exp3_audit.json#radius_scan.radius_I_0.8` | B_I 半径扫描 r=0.8 |
| `0.00279` | K^2 | `json:results/audit/step5_exp3_audit.json#radius_scan.radius_P_1.0` | B_P 半径扫描 r=1.0 |
| `0.00680` | K^2 | `json:results/audit/step5_exp3_audit.json#radius_scan.radius_P_1.5` | B_P 半径扫描 r=1.5 |
| `0.01317` | K^2 | `json:results/audit/step5_exp3_audit.json#radius_scan.radius_P_2.0` | B_P 半径扫描 r=2.0 |

## SI. Counterfactual 2020-2024 (GODAS proxy)

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `3.598` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P0_Random.3.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Random k=3: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.103` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P0_Random.3.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Random k=3: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `3.054` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P1_Uniform_Grid.3.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Uniform Grid k=3: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.804` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P1_Uniform_Grid.3.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Uniform Grid k=3: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.668` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P2_Trace_OI.3.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）OI-Trace k=3: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.472` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P2_Trace_OI.3.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）OI-Trace k=3: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `3.183` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P3_LSV_Targeted.3.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）LSV-Targeted k=3: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.727` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P3_LSV_Targeted.3.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）LSV-Targeted k=3: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `3.184` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P4_CNOP_ENSO.3.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-ENSO k=3: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.887` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P4_CNOP_ENSO.3.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-ENSO k=3: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.915` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5a_CNOP_Dec_pure.3.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Decoupling k=3: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.624` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5a_CNOP_Dec_pure.3.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Decoupling k=3: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `3.096` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5b_CNOP_Adaptive_Switch.3.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Adaptive k=3: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.811` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5b_CNOP_Adaptive_Switch.3.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Adaptive k=3: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `3.256` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P0_Random.5.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Random k=5: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.866` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P0_Random.5.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Random k=5: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.806` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P1_Uniform_Grid.5.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Uniform Grid k=5: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.613` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P1_Uniform_Grid.5.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Uniform Grid k=5: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.531` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P2_Trace_OI.5.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）OI-Trace k=5: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.265` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P2_Trace_OI.5.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）OI-Trace k=5: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `3.175` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P3_LSV_Targeted.5.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）LSV-Targeted k=5: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.829` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P3_LSV_Targeted.5.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）LSV-Targeted k=5: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `3.016` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P4_CNOP_ENSO.5.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-ENSO k=5: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.647` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P4_CNOP_ENSO.5.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-ENSO k=5: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.731` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5a_CNOP_Dec_pure.5.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Decoupling k=5: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.481` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5a_CNOP_Dec_pure.5.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Decoupling k=5: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `3.003` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5b_CNOP_Adaptive_Switch.5.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Adaptive k=5: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.752` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5b_CNOP_Adaptive_Switch.5.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Adaptive k=5: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.773` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P0_Random.8.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Random k=8: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.432` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P0_Random.8.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Random k=8: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.474` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P1_Uniform_Grid.8.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Uniform Grid k=8: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.305` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P1_Uniform_Grid.8.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）Uniform Grid k=8: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.271` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P2_Trace_OI.8.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）OI-Trace k=8: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.081` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P2_Trace_OI.8.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）OI-Trace k=8: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.689` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P3_LSV_Targeted.8.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）LSV-Targeted k=8: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.440` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P3_LSV_Targeted.8.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）LSV-Targeted k=8: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.785` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P4_CNOP_ENSO.8.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-ENSO k=8: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.403` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P4_CNOP_ENSO.8.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-ENSO k=8: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.448` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5a_CNOP_Dec_pure.8.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Decoupling k=8: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.219` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5a_CNOP_Dec_pure.8.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Decoupling k=8: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `2.696` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5b_CNOP_Adaptive_Switch.8.recon.h_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Adaptive k=8: h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.405` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.P5b_CNOP_Adaptive_Switch.8.recon.m_W.rmse` | 2020–24 半合成反事实（GODAS proxy）CNOP-Adaptive k=8: m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `4.582` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.deg.recon.h_W.rmse` | 退化基座 h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `1.617` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.full_proxy.recon.h_W.rmse` | GODAS proxy 满编参照 h$_W$ 绝对 RMSE（内部 ×10 → m） |
| `3.115` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.deg.recon.m_W.rmse` | 退化基座 m$_W$ 绝对 RMSE（内部 ×10 → m） |
| `0.417` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.full_proxy.recon.m_W.rmse` | GODAS proxy 满编参照 m$_W$ 绝对 RMSE（内部 ×10 → m） |

## SI. Static backbone Top-15

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `2.485` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.0.standalone_dtr_R_OI` | Top-1 静态骨干站的 standalone tr(R_OI) 缩减 |

## SI. Validation and hindcast diagnostics

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.0318` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.A.metrics.M4.mean_nrmse_vs_bpf` | Scene A: 相对 10k BPF 的平均 NRMSE |
| `0.0508` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.B.metrics.M4.mean_nrmse_vs_bpf` | Scene B: 相对 10k BPF 的平均 NRMSE |
| `0.0408` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.C.metrics.M4.mean_nrmse_vs_bpf` | Scene C: 相对 10k BPF 的平均 NRMSE |
| `0.0458` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.D.metrics.M4.mean_nrmse_vs_bpf` | Scene D: 相对 10k BPF 的平均 NRMSE |
| `0.0266` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.A.metrics.M5.mean_nrmse_vs_bpf` | Scene A: 相对 10k BPF 的平均 NRMSE |
| `0.0091` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.B.metrics.M5.mean_nrmse_vs_bpf` | Scene B: 相对 10k BPF 的平均 NRMSE |
| `0.0023` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.C.metrics.M5.mean_nrmse_vs_bpf` | Scene C: 相对 10k BPF 的平均 NRMSE |
| `0.0138` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.D.metrics.M5.mean_nrmse_vs_bpf` | Scene D: 相对 10k BPF 的平均 NRMSE |
| `0.0140` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.A.metrics.M6.mean_nrmse_vs_bpf` | Scene A: 相对 10k BPF 的平均 NRMSE |
| `0.0064` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.B.metrics.M6.mean_nrmse_vs_bpf` | Scene B: 相对 10k BPF 的平均 NRMSE |
| `0.0023` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.C.metrics.M6.mean_nrmse_vs_bpf` | Scene C: 相对 10k BPF 的平均 NRMSE |
| `0.0072` | dimensionless | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.D.metrics.M6.mean_nrmse_vs_bpf` | Scene D: 相对 10k BPF 的平均 NRMSE |
| `8159` | particles | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.A.bpf_median_ess` | Scene A: BPF 中位 ESS |
| `7891` | particles | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.B.bpf_median_ess` | Scene B: BPF 中位 ESS |
| `5695` | particles | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.C.bpf_median_ess` | Scene C: BPF 中位 ESS |
| `5806` | particles | `json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.D.bpf_median_ess` | Scene D: BPF 中位 ESS |
| `0.0135` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.first_half_1995_2004.M6_minus_M1|T_E|L6.dRMSE.mean` | 前后半段过拟合诊断：vs 2D Linear RO T$_E$|L6 dRMSE |
| `0.0633` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.second_half_2005_2026.M6_minus_M1|T_E|L6.dRMSE.mean` | 前后半段过拟合诊断：vs 2D Linear RO T$_E$|L6 dRMSE |
| `-0.0068` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.first_half_1995_2004.M6_minus_M2|T_E|L6.dRMSE.mean` | 前后半段过拟合诊断：vs Static 5D RO T$_E$|L6 dRMSE |
| `-0.0102` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.second_half_2005_2026.M6_minus_M2|T_E|L6.dRMSE.mean` | 前后半段过拟合诊断：vs Static 5D RO T$_E$|L6 dRMSE |
| `-0.2411` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.first_half_1995_2004.M6_minus_E1|T_E|L6.dRMSE.mean` | 前后半段过拟合诊断：vs Damped AR(1) T$_E$|L6 dRMSE |
| `-0.1098` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.second_half_2005_2026.M6_minus_E1|T_E|L6.dRMSE.mean` | 前后半段过拟合诊断：vs Damped AR(1) T$_E$|L6 dRMSE |
| `-0.0093` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.first_half_1995_2004.M6_minus_E2_tau1|T_E|L6.dRMSE.mean` | 前后半段过拟合诊断：vs 5D LIM T$_E$|L6 dRMSE |
| `0.0145` | K | `json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.second_half_2005_2026.M6_minus_E2_tau1|T_E|L6.dRMSE.mean` | 前后半段过拟合诊断：vs 5D LIM T$_E$|L6 dRMSE |

## Table S1

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.1990` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[0]` | Mode A 骨架参数 d_E0（第 0 分量） |
| `0.2331` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[0]` | Mode B 骨架参数 d_E0（第 0 分量） |
| `-0.0269` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[1]` | Mode A 骨架参数 d_Ec（第 1 分量） |
| `0.0060` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[1]` | Mode B 骨架参数 d_Ec（第 1 分量） |
| `0.1167` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[2]` | Mode A 骨架参数 d_Es（第 2 分量） |
| `0.0048` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[2]` | Mode B 骨架参数 d_Es（第 2 分量） |
| `0.1931` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[3]` | Mode A 骨架参数 gamma_E0（第 3 分量） |
| `0.2152` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[3]` | Mode B 骨架参数 gamma_E0（第 3 分量） |
| `-0.1406` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[4]` | Mode A 骨架参数 gamma_Ec（第 4 分量） |
| `-0.1370` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[4]` | Mode B 骨架参数 gamma_Ec（第 4 分量） |
| `0.0156` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[5]` | Mode A 骨架参数 gamma_Es（第 5 分量） |
| `0.0007` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[5]` | Mode B 骨架参数 gamma_Es（第 5 分量） |
| `0.0000` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[6]` | Mode A 骨架参数 beta_E（第 6 分量） |
| `0.0136` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[6]` | Mode B 骨架参数 beta_E（第 6 分量） |
| `0.0500` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[7]` | Mode A 骨架参数 d_C0（第 7 分量） |
| `0.0966` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[7]` | Mode B 骨架参数 d_C0（第 7 分量） |
| `0.0272` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[8]` | Mode A 骨架参数 d_Cc（第 8 分量） |
| `0.0306` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[8]` | Mode B 骨架参数 d_Cc（第 8 分量） |
| `0.0322` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[9]` | Mode A 骨架参数 d_Cs（第 9 分量） |
| `-0.0160` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[9]` | Mode B 骨架参数 d_Cs（第 9 分量） |
| `0.1007` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[10]` | Mode A 骨架参数 gamma_C（第 10 分量） |
| `0.0899` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[10]` | Mode B 骨架参数 gamma_C（第 10 分量） |
| `-0.0094` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[11]` | Mode A 骨架参数 gamma_CE（第 11 分量） |
| `-0.0046` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[11]` | Mode B 骨架参数 gamma_CE（第 11 分量） |
| `0.1312` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[12]` | Mode A 骨架参数 beta_C（第 12 分量） |
| `0.1201` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[12]` | Mode B 骨架参数 beta_C（第 12 分量） |
| `0.0778` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[13]` | Mode A 骨架参数 alpha_CE（第 13 分量） |
| `0.1059` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[13]` | Mode B 骨架参数 alpha_CE（第 13 分量） |
| `0.1623` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[14]` | Mode A 骨架参数 r_E（第 14 分量） |
| `0.1662` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[14]` | Mode B 骨架参数 r_E（第 14 分量） |
| `0.1197` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[15]` | Mode A 骨架参数 r_W（第 15 分量） |
| `0.1240` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[15]` | Mode B 骨架参数 r_W（第 15 分量） |
| `0.2476` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[16]` | Mode A 骨架参数 delta_E（第 16 分量） |
| `0.2368` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[16]` | Mode B 骨架参数 delta_E（第 16 分量） |
| `0.2976` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[17]` | Mode A 骨架参数 alpha_W0（第 17 分量） |
| `0.2868` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[17]` | Mode B 骨架参数 alpha_W0（第 17 分量） |
| `0.0376` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[18]` | Mode A 骨架参数 kappa（第 18 分量） |
| `0.0313` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[18]` | Mode B 骨架参数 kappa（第 18 分量） |
| `0.5970` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[19]` | Mode A 骨架参数 d_tau（第 19 分量） |
| `0.8264` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[19]` | Mode B 骨架参数 d_tau（第 19 分量） |
| `0.2497` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[20]` | Mode A 骨架参数 mu_10（第 20 分量） |
| `0.3137` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[20]` | Mode B 骨架参数 mu_10（第 20 分量） |
| `-0.1411` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[21]` | Mode A 骨架参数 mu_1c（第 21 分量） |
| `-0.0891` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[21]` | Mode B 骨架参数 mu_1c（第 21 分量） |
| `-0.1235` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[22]` | Mode A 骨架参数 mu_1s（第 22 分量） |
| `-0.1535` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[22]` | Mode B 骨架参数 mu_1s（第 22 分量） |
| `0.2159` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[23]` | Mode A 骨架参数 mu_20（第 23 分量） |
| `0.4617` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[23]` | Mode B 骨架参数 mu_20（第 23 分量） |
| `0.0582` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[24]` | Mode A 骨架参数 mu_2c（第 24 分量） |
| `0.1454` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[24]` | Mode B 骨架参数 mu_2c（第 24 分量） |
| `-0.1223` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[25]` | Mode A 骨架参数 mu_2s（第 25 分量） |
| `-0.0493` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[25]` | Mode B 骨架参数 mu_2s（第 25 分量） |
| `0.2533` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[26]` | Mode A 骨架参数 sigma_E（第 26 分量） |
| `0.3180` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[26]` | Mode B 骨架参数 sigma_E（第 26 分量） |
| `0.1351` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[27]` | Mode A 骨架参数 sigma_C（第 27 分量） |
| `0.2429` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[27]` | Mode B 骨架参数 sigma_C（第 27 分量） |
| `0.4682` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[28]` | Mode A 骨架参数 sigma_hE（第 28 分量） |
| `0.4752` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[28]` | Mode B 骨架参数 sigma_hE（第 28 分量） |
| `0.2941` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[29]` | Mode A 骨架参数 sigma_hW（第 29 分量） |
| `0.2940` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[29]` | Mode B 骨架参数 sigma_hW（第 29 分量） |
| `0.8682` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[30]` | Mode A 骨架参数 sigma_tau0（第 30 分量） |
| `0.8897` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[30]` | Mode B 骨架参数 sigma_tau0（第 30 分量） |
| `0.0000` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[31]` | Mode A 骨架参数 sigma_tau1（第 31 分量） |
| `0.0000` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[31]` | Mode B 骨架参数 sigma_tau1（第 31 分量） |
| `0.0000` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[32]` | Mode A 骨架参数 sigma_tau2（第 32 分量） |
| `0.0000` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[32]` | Mode B 骨架参数 sigma_tau2（第 32 分量） |
| `0.0518` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[33]` | Mode A 参数 c_E（第 33 分量） |
| `0.0185` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[33]` | Mode B 参数 c_E（第 33 分量） |
| `0.0105` | internal units | `json:results/audit/step3_exp1_audit.json#stage2.M6A.se_nl.c_E` | Mode A Laplace SE：c_E |
| `0.0216` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[34]` | Mode A 参数 phi_min（第 34 分量） |
| `0.0149` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[34]` | Mode B 参数 phi_min（第 34 分量） |
| `0.0060` | internal units | `json:results/audit/step3_exp1_audit.json#stage2.M6A.se_nl.phi_min` | Mode A Laplace SE：phi_min |
| `0.0000` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[35]` | Mode A 参数 delta_phi（第 35 分量） |
| `0.0000` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[35]` | Mode B 参数 delta_phi（第 35 分量） |
| `0.0086` | internal units | `json:results/audit/step3_exp1_audit.json#stage2.M6A.se_nl.delta_phi` | Mode A Laplace SE：delta_phi |
| `0.2698` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[36]` | Mode A 参数 mu_dec（第 36 分量） |
| `0.3039` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[36]` | Mode B 参数 mu_dec（第 36 分量） |
| `0.1810` | internal units | `json:results/audit/step3_exp1_audit.json#stage2.M6A.se_nl.mu_dec` | Mode A Laplace SE：mu_dec |
| `-0.3000` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[37]` | Mode A 参数 mW_crit（第 37 分量） |
| `-0.0697` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[37]` | Mode B 参数 mW_crit（第 37 分量） |
| `0.7943` | internal units | `json:results/audit/step3_exp1_audit.json#stage2.M6A.se_nl.mW_crit` | Mode A Laplace SE：mW_crit |
| `0.0500` | internal units | `npz:results/models/step3_fitted_params.npz#M6A[38]` | Mode A 参数 eta_alpha（第 38 分量） |
| `0.0500` | internal units | `npz:results/models/step3_fitted_params.npz#M6B[38]` | Mode B 参数 eta_alpha（第 38 分量） |
| `0.1911` | internal units | `json:results/audit/step3_exp1_audit.json#stage2.M6A.se_nl.eta_alpha` | Mode A Laplace SE：eta_alpha |
| `502.828` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.profile.0.nll_profile` | m_W_crit = -0.20 处的轮廓 5D-NLL |
| `503.167` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.profile.1.nll_profile` | m_W_crit = +0.00 处的轮廓 5D-NLL |
| `503.558` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.profile.2.nll_profile` | m_W_crit = +0.25 处的轮廓 5D-NLL |
| `503.973` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.profile.3.nll_profile` | m_W_crit = +0.55 处的轮廓 5D-NLL |
| `510.334` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.profile.4.nll_profile` | m_W_crit = +0.90 处的轮廓 5D-NLL |
| `7.51` | nats | `json:results/audit/step3_exp1_audit.json#stage2.M6A.profile_range` | m_W_crit 轮廓似然极差 |

## Table S2

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `0.1977` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_I.oos_mean` | B1 enso $J_I$ OOS 权威值（K^2） |
| `0.1863` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_I.is` | B1 enso $J_I$ IS 值（K^2，白化偏移 0） |
| `0.1940` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_I.oos_ci95.0` | B1 enso $J_I$ OOS CI 下界（K^2） |
| `0.2014` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_I.oos_ci95.1` | B1 enso $J_I$ OOS CI 上界（K^2） |
| `0.0044` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_P.oos_mean` | B1 enso $J_P$ OOS 权威值（K^2） |
| `0.0044` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_P.is` | B1 enso $J_P$ IS 值（K^2，白化偏移 0） |
| `0.0042` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_P.oos_ci95.0` | B1 enso $J_P$ OOS CI 下界（K^2） |
| `0.0046` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_P.oos_ci95.1` | B1 enso $J_P$ OOS CI 上界（K^2） |
| `0.2694` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_IP.oos_mean` | B1 enso $J_{IP}$ OOS 权威值（K^2） |
| `0.2553` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_IP.is` | B1 enso $J_{IP}$ IS 值（K^2，白化偏移 0） |
| `0.2645` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_IP.oos_ci95.0` | B1 enso $J_{IP}$ OOS CI 下界（K^2） |
| `0.2742` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_enso_IP.oos_ci95.1` | B1 enso $J_{IP}$ OOS CI 上界（K^2） |
| `0.0133` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_I.oos_mean` | B1 dec $J_I$ OOS 权威值（dimensionless） |
| `0.0150` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_I.is` | B1 dec $J_I$ IS 值（dimensionless，白化偏移 0） |
| `0.0129` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_I.oos_ci95.0` | B1 dec $J_I$ OOS CI 下界（dimensionless） |
| `0.0136` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_I.oos_ci95.1` | B1 dec $J_I$ OOS CI 上界（dimensionless） |
| `0.0063` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_P.oos_mean` | B1 dec $J_P$ OOS 权威值（dimensionless） |
| `0.0039` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_P.is` | B1 dec $J_P$ IS 值（dimensionless，白化偏移 0） |
| `0.0056` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_P.oos_ci95.0` | B1 dec $J_P$ OOS CI 下界（dimensionless） |
| `0.0071` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_P.oos_ci95.1` | B1 dec $J_P$ OOS CI 上界（dimensionless） |
| `0.0383` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_IP.oos_mean` | B1 dec $J_{IP}$ OOS 权威值（dimensionless） |
| `0.0345` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_IP.is` | B1 dec $J_{IP}$ IS 值（dimensionless，白化偏移 0） |
| `0.0371` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_IP.oos_ci95.0` | B1 dec $J_{IP}$ OOS CI 下界（dimensionless） |
| `0.0396` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B1_dec_IP.oos_ci95.1` | B1 dec $J_{IP}$ OOS CI 上界（dimensionless） |
| `0.3155` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_I.oos_mean` | B1 cvar $J_I$ OOS 权威值（K^2） |
| `0.3124` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_I.is` | B1 cvar $J_I$ IS 值（K^2，白化偏移 0） |
| `0.3115` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_I.oos_ci95.0` | B1 cvar $J_I$ OOS CI 下界（K^2） |
| `0.3195` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_I.oos_ci95.1` | B1 cvar $J_I$ OOS CI 上界（K^2） |
| `0.0276` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_P.oos_mean` | B1 cvar $J_P$ OOS 权威值（K^2） |
| `0.0349` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_P.is` | B1 cvar $J_P$ IS 值（K^2，白化偏移 0） |
| `0.0234` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_P.oos_ci95.0` | B1 cvar $J_P$ OOS CI 下界（K^2） |
| `0.0318` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_P.oos_ci95.1` | B1 cvar $J_P$ OOS CI 上界（K^2） |
| `0.4563` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_IP.oos_mean` | B1 cvar $J_{IP}$ OOS 权威值（K^2） |
| `0.4701` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_IP.is` | B1 cvar $J_{IP}$ IS 值（K^2，白化偏移 0） |
| `0.4475` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_IP.oos_ci95.0` | B1 cvar $J_{IP}$ OOS CI 下界（K^2） |
| `0.4651` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B1_cvar_IP.oos_ci95.1` | B1 cvar $J_{IP}$ OOS CI 上界（K^2） |
| `0.1342` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_I.oos_mean` | B2 enso $J_I$ OOS 权威值（K^2） |
| `0.1398` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_I.is` | B2 enso $J_I$ IS 值（K^2，白化偏移 0） |
| `0.1301` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_I.oos_ci95.0` | B2 enso $J_I$ OOS CI 下界（K^2） |
| `0.1383` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_I.oos_ci95.1` | B2 enso $J_I$ OOS CI 上界（K^2） |
| `0.0090` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_P.oos_mean` | B2 enso $J_P$ OOS 权威值（K^2） |
| `0.0068` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_P.is` | B2 enso $J_P$ IS 值（K^2，白化偏移 0） |
| `0.0082` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_P.oos_ci95.0` | B2 enso $J_P$ OOS CI 下界（K^2） |
| `0.0099` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_P.oos_ci95.1` | B2 enso $J_P$ OOS CI 上界（K^2） |
| `0.1851` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_IP.oos_mean` | B2 enso $J_{IP}$ OOS 权威值（K^2） |
| `0.1888` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_IP.is` | B2 enso $J_{IP}$ IS 值（K^2，白化偏移 0） |
| `0.1806` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_IP.oos_ci95.0` | B2 enso $J_{IP}$ OOS CI 下界（K^2） |
| `0.1897` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_enso_IP.oos_ci95.1` | B2 enso $J_{IP}$ OOS CI 上界（K^2） |
| `0.0123` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_I.oos_mean` | B2 dec $J_I$ OOS 权威值（dimensionless） |
| `0.0129` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_I.is` | B2 dec $J_I$ IS 值（dimensionless，白化偏移 0） |
| `0.0112` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_I.oos_ci95.0` | B2 dec $J_I$ OOS CI 下界（dimensionless） |
| `0.0133` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_I.oos_ci95.1` | B2 dec $J_I$ OOS CI 上界（dimensionless） |
| `0.0129` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_P.oos_mean` | B2 dec $J_P$ OOS 权威值（dimensionless） |
| `0.0088` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_P.is` | B2 dec $J_P$ IS 值（dimensionless，白化偏移 0） |
| `0.0109` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_P.oos_ci95.0` | B2 dec $J_P$ OOS CI 下界（dimensionless） |
| `0.0150` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_P.oos_ci95.1` | B2 dec $J_P$ OOS CI 上界（dimensionless） |
| `0.0644` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_IP.oos_mean` | B2 dec $J_{IP}$ OOS 权威值（dimensionless） |
| `0.0546` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_IP.is` | B2 dec $J_{IP}$ IS 值（dimensionless，白化偏移 0） |
| `0.0565` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_IP.oos_ci95.0` | B2 dec $J_{IP}$ OOS CI 下界（dimensionless） |
| `0.0723` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B2_dec_IP.oos_ci95.1` | B2 dec $J_{IP}$ OOS CI 上界（dimensionless） |
| `0.2631` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_I.oos_mean` | B2 cvar $J_I$ OOS 权威值（K^2） |
| `0.2560` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_I.is` | B2 cvar $J_I$ IS 值（K^2，白化偏移 0） |
| `0.2573` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_I.oos_ci95.0` | B2 cvar $J_I$ OOS CI 下界（K^2） |
| `0.2688` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_I.oos_ci95.1` | B2 cvar $J_I$ OOS CI 上界（K^2） |
| `0.0464` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_P.oos_mean` | B2 cvar $J_P$ OOS 权威值（K^2） |
| `0.0416` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_P.is` | B2 cvar $J_P$ IS 值（K^2，白化偏移 0） |
| `0.0406` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_P.oos_ci95.0` | B2 cvar $J_P$ OOS CI 下界（K^2） |
| `0.0522` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_P.oos_ci95.1` | B2 cvar $J_P$ OOS CI 上界（K^2） |
| `0.3681` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_IP.oos_mean` | B2 cvar $J_{IP}$ OOS 权威值（K^2） |
| `0.3557` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_IP.is` | B2 cvar $J_{IP}$ IS 值（K^2，白化偏移 0） |
| `0.3572` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_IP.oos_ci95.0` | B2 cvar $J_{IP}$ OOS CI 下界（K^2） |
| `0.3791` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B2_cvar_IP.oos_ci95.1` | B2 cvar $J_{IP}$ OOS CI 上界（K^2） |
| `0.2225` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_I.oos_mean` | B3 enso $J_I$ OOS 权威值（K^2） |
| `0.2318` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_I.is` | B3 enso $J_I$ IS 值（K^2，白化偏移 0） |
| `0.2184` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_I.oos_ci95.0` | B3 enso $J_I$ OOS CI 下界（K^2） |
| `0.2267` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_I.oos_ci95.1` | B3 enso $J_I$ OOS CI 上界（K^2） |
| `0.0148` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_P.oos_mean` | B3 enso $J_P$ OOS 权威值（K^2） |
| `0.0144` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_P.is` | B3 enso $J_P$ IS 值（K^2，白化偏移 0） |
| `0.0143` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_P.oos_ci95.0` | B3 enso $J_P$ OOS CI 下界（K^2） |
| `0.0153` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_P.oos_ci95.1` | B3 enso $J_P$ OOS CI 上界（K^2） |
| `0.3797` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_IP.oos_mean` | B3 enso $J_{IP}$ OOS 权威值（K^2） |
| `0.3911` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_IP.is` | B3 enso $J_{IP}$ IS 值（K^2，白化偏移 0） |
| `0.3725` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_IP.oos_ci95.0` | B3 enso $J_{IP}$ OOS CI 下界（K^2） |
| `0.3868` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_enso_IP.oos_ci95.1` | B3 enso $J_{IP}$ OOS CI 上界（K^2） |
| `0.0267` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_I.oos_mean` | B3 dec $J_I$ OOS 权威值（dimensionless） |
| `0.0281` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_I.is` | B3 dec $J_I$ IS 值（dimensionless，白化偏移 0） |
| `0.0255` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_I.oos_ci95.0` | B3 dec $J_I$ OOS CI 下界（dimensionless） |
| `0.0279` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_I.oos_ci95.1` | B3 dec $J_I$ OOS CI 上界（dimensionless） |
| `0.0454` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_P.oos_mean` | B3 dec $J_P$ OOS 权威值（dimensionless） |
| `0.0497` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_P.is` | B3 dec $J_P$ IS 值（dimensionless，白化偏移 0） |
| `0.0422` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_P.oos_ci95.0` | B3 dec $J_P$ OOS CI 下界（dimensionless） |
| `0.0486` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_P.oos_ci95.1` | B3 dec $J_P$ OOS CI 上界（dimensionless） |
| `0.1545` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_IP.oos_mean` | B3 dec $J_{IP}$ OOS 权威值（dimensionless） |
| `0.1719` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_IP.is` | B3 dec $J_{IP}$ IS 值（dimensionless，白化偏移 0） |
| `0.1447` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_IP.oos_ci95.0` | B3 dec $J_{IP}$ OOS CI 下界（dimensionless） |
| `0.1644` | dimensionless | `json:results/audit/step5_exp3_audit.json#oos.B3_dec_IP.oos_ci95.1` | B3 dec $J_{IP}$ OOS CI 上界（dimensionless） |
| `0.2992` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_I.oos_mean` | B3 cvar $J_I$ OOS 权威值（K^2） |
| `0.2985` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_I.is` | B3 cvar $J_I$ IS 值（K^2，白化偏移 0） |
| `0.2972` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_I.oos_ci95.0` | B3 cvar $J_I$ OOS CI 下界（K^2） |
| `0.3012` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_I.oos_ci95.1` | B3 cvar $J_I$ OOS CI 上界（K^2） |
| `0.0605` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_P.oos_mean` | B3 cvar $J_P$ OOS 权威值（K^2） |
| `0.0875` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_P.is` | B3 cvar $J_P$ IS 值（K^2，白化偏移 0） |
| `0.0463` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_P.oos_ci95.0` | B3 cvar $J_P$ OOS CI 下界（K^2） |
| `0.0748` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_P.oos_ci95.1` | B3 cvar $J_P$ OOS CI 上界（K^2） |
| `0.5526` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_IP.oos_mean` | B3 cvar $J_{IP}$ OOS 权威值（K^2） |
| `0.5584` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_IP.is` | B3 cvar $J_{IP}$ IS 值（K^2，白化偏移 0） |
| `0.5428` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_IP.oos_ci95.0` | B3 cvar $J_{IP}$ OOS CI 下界（K^2） |
| `0.5624` | K^2 | `json:results/audit/step5_exp3_audit.json#oos.B3_cvar_IP.oos_ci95.1` | B3 cvar $J_{IP}$ OOS CI 上界（K^2） |
| `0.2011` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_D.J_CNOP_I` | 锚点 H1 enso D: CNOP-I（K^2） |
| `0.19186` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_D.J_LSV_nonlinear` | 锚点 H1 enso D: 非线性 LSV 基线（K^2） |
| `0.27007` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_D.J_star_linear_tangent` | 锚点 H1 enso D: 线性切线 |
| `1.048` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_D.gamma_NL` | 锚点 H1 enso D: γ_NL |
| `0.0393` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_Pa.J_CNOP_I` | 锚点 H1 enso Pa: CNOP-I（K^2） |
| `0.03888` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_Pa.J_LSV_nonlinear` | 锚点 H1 enso Pa: 非线性 LSV 基线（K^2） |
| `0.05357` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_Pa.J_star_linear_tangent` | 锚点 H1 enso Pa: 线性切线 |
| `1.012` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_enso_I_Pa.gamma_NL` | 锚点 H1 enso Pa: γ_NL |
| `0.0330` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_D.J_CNOP_I` | 锚点 H1 dec D: CNOP-I（dimensionless） |
| `0.02347` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_D.J_LSV_nonlinear` | 锚点 H1 dec D: 非线性 LSV 基线（dimensionless） |
| `0.05053` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_D.J_star_linear_tangent` | 锚点 H1 dec D: 线性切线 |
| `1.404` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_D.gamma_NL` | 锚点 H1 dec D: γ_NL |
| `0.0074` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_Pa.J_CNOP_I` | 锚点 H1 dec Pa: CNOP-I（dimensionless） |
| `0.00590` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_Pa.J_LSV_nonlinear` | 锚点 H1 dec Pa: 非线性 LSV 基线（dimensionless） |
| `0.01154` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_Pa.J_star_linear_tangent` | 锚点 H1 dec Pa: 线性切线 |
| `1.249` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H1_dec_I_Pa.gamma_NL` | 锚点 H1 dec Pa: γ_NL |
| `0.1198` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_D.J_CNOP_I` | 锚点 H2 enso D: CNOP-I（K^2） |
| `0.10366` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_D.J_LSV_nonlinear` | 锚点 H2 enso D: 非线性 LSV 基线（K^2） |
| `0.09299` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_D.J_star_linear_tangent` | 锚点 H2 enso D: 线性切线 |
| `1.155` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_D.gamma_NL` | 锚点 H2 enso D: γ_NL |
| `0.0493` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_Pa.J_CNOP_I` | 锚点 H2 enso Pa: CNOP-I（K^2） |
| `0.04759` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_Pa.J_LSV_nonlinear` | 锚点 H2 enso Pa: 非线性 LSV 基线（K^2） |
| `0.04278` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_Pa.J_star_linear_tangent` | 锚点 H2 enso Pa: 线性切线 |
| `1.035` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_enso_I_Pa.gamma_NL` | 锚点 H2 enso Pa: γ_NL |
| `0.0152` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_D.J_CNOP_I` | 锚点 H2 dec D: CNOP-I（dimensionless） |
| `0.00712` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_D.J_LSV_nonlinear` | 锚点 H2 dec D: 非线性 LSV 基线（dimensionless） |
| `0.00287` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_D.J_star_linear_tangent` | 锚点 H2 dec D: 线性切线 |
| `2.140` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_D.gamma_NL` | 锚点 H2 dec D: γ_NL |
| `0.0080` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_Pa.J_CNOP_I` | 锚点 H2 dec Pa: CNOP-I（dimensionless） |
| `0.00422` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_Pa.J_LSV_nonlinear` | 锚点 H2 dec Pa: 非线性 LSV 基线（dimensionless） |
| `0.00094` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_Pa.J_star_linear_tangent` | 锚点 H2 dec Pa: 线性切线 |
| `1.886` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H2_dec_I_Pa.gamma_NL` | 锚点 H2 dec Pa: γ_NL |
| `0.1983` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_D.J_CNOP_I` | 锚点 H3 enso D: CNOP-I（K^2） |
| `0.17579` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_D.J_LSV_nonlinear` | 锚点 H3 enso D: 非线性 LSV 基线（K^2） |
| `0.22463` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_D.J_star_linear_tangent` | 锚点 H3 enso D: 线性切线 |
| `1.128` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_D.gamma_NL` | 锚点 H3 enso D: γ_NL |
| `0.0493` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_Pa.J_CNOP_I` | 锚点 H3 enso Pa: CNOP-I（K^2） |
| `0.04754` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_Pa.J_LSV_nonlinear` | 锚点 H3 enso Pa: 非线性 LSV 基线（K^2） |
| `0.05663` | K^2 | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_Pa.J_star_linear_tangent` | 锚点 H3 enso Pa: 线性切线 |
| `1.036` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_enso_I_Pa.gamma_NL` | 锚点 H3 enso Pa: γ_NL |
| `0.0624` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_D.J_CNOP_I` | 锚点 H3 dec D: CNOP-I（dimensionless） |
| `0.03755` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_D.J_LSV_nonlinear` | 锚点 H3 dec D: 非线性 LSV 基线（dimensionless） |
| `0.07060` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_D.J_star_linear_tangent` | 锚点 H3 dec D: 线性切线 |
| `1.662` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_D.gamma_NL` | 锚点 H3 dec D: γ_NL |
| `0.0270` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_Pa.J_CNOP_I` | 锚点 H3 dec Pa: CNOP-I（dimensionless） |
| `0.01779` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_Pa.J_LSV_nonlinear` | 锚点 H3 dec Pa: 非线性 LSV 基线（dimensionless） |
| `0.02657` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_Pa.J_star_linear_tangent` | 锚点 H3 dec Pa: 线性切线 |
| `1.517` | dimensionless | `json:results/audit/step5_exp3_audit.json#anchor_bridge.H3_dec_I_Pa.gamma_NL` | 锚点 H3 dec Pa: γ_NL |

## Table S3

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `4.113` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M6.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A Real History SD-NRO (IMM-CGNS): h_W RMSE 2011–2026（内部 ×10 → m） |
| `5.913` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M6.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A Real History SD-NRO (IMM-CGNS): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.589` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M6.forecast.T_E.L6.acc` | Track 4A Real History SD-NRO (IMM-CGNS): T_E L6 ACC |
| `4.736` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S0_real_hist.h_W.strong_mW_ge0.5.rmse` | Track 4A Real History SD-NRO (IMM-CGNS): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `3.477` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S0_real_hist.h_W.neutral_absmW_lt0.5.rmse` | Track 4A Real History SD-NRO (IMM-CGNS): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `4.109` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M5.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A Real History SD-NRO (Single-Gauss): h_W RMSE 2011–2026（内部 ×10 → m） |
| `5.906` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M5.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A Real History SD-NRO (Single-Gauss): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.586` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M5.forecast.T_E.L6.acc` | Track 4A Real History SD-NRO (Single-Gauss): T_E L6 ACC |
| `4.733` | m | `calc:step6_exp4_osse_results.npz::t4a/S0_real_hist/M5/mean strong(m_W>=0.5) h_W RMSE` | Track 4A Real History SD-NRO (Single-Gauss): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `3.474` | m | `calc:step6_exp4_osse_results.npz::t4a/S0_real_hist/M5/mean neutral(|m_W|<0.5) h_W RMSE` | Track 4A Real History SD-NRO (Single-Gauss): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `4.236` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M4.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A Real History SD-NRO (EnKF): h_W RMSE 2011–2026（内部 ×10 → m） |
| `6.074` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M4.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A Real History SD-NRO (EnKF): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.593` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M4.forecast.T_E.L6.acc` | Track 4A Real History SD-NRO (EnKF): T_E L6 ACC |
| `4.911` | m | `calc:step6_exp4_osse_results.npz::t4a/S0_real_hist/M4/mean strong(m_W>=0.5) h_W RMSE` | Track 4A Real History SD-NRO (EnKF): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `3.528` | m | `calc:step6_exp4_osse_results.npz::t4a/S0_real_hist/M4/mean neutral(|m_W|<0.5) h_W RMSE` | Track 4A Real History SD-NRO (EnKF): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `9.901` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M6.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A No TAO SD-NRO (IMM-CGNS): h_W RMSE 2011–2026（内部 ×10 → m） |
| `12.952` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M6.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A No TAO SD-NRO (IMM-CGNS): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.516` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M6.forecast.T_E.L6.acc` | Track 4A No TAO SD-NRO (IMM-CGNS): T_E L6 ACC |
| `11.456` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S1_no_tao.h_W.strong_mW_ge0.5.rmse` | Track 4A No TAO SD-NRO (IMM-CGNS): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `8.033` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S1_no_tao.h_W.neutral_absmW_lt0.5.rmse` | Track 4A No TAO SD-NRO (IMM-CGNS): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `9.885` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M5.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A No TAO SD-NRO (Single-Gauss): h_W RMSE 2011–2026（内部 ×10 → m） |
| `12.921` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M5.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A No TAO SD-NRO (Single-Gauss): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.511` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M5.forecast.T_E.L6.acc` | Track 4A No TAO SD-NRO (Single-Gauss): T_E L6 ACC |
| `11.432` | m | `calc:step6_exp4_osse_results.npz::t4a/S1_no_tao/M5/mean strong(m_W>=0.5) h_W RMSE` | Track 4A No TAO SD-NRO (Single-Gauss): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `8.009` | m | `calc:step6_exp4_osse_results.npz::t4a/S1_no_tao/M5/mean neutral(|m_W|<0.5) h_W RMSE` | Track 4A No TAO SD-NRO (Single-Gauss): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `9.853` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M4.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A No TAO SD-NRO (EnKF): h_W RMSE 2011–2026（内部 ×10 → m） |
| `13.408` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M4.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A No TAO SD-NRO (EnKF): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.511` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S1_no_tao.M4.forecast.T_E.L6.acc` | Track 4A No TAO SD-NRO (EnKF): T_E L6 ACC |
| `11.501` | m | `calc:step6_exp4_osse_results.npz::t4a/S1_no_tao/M4/mean strong(m_W>=0.5) h_W RMSE` | Track 4A No TAO SD-NRO (EnKF): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `7.862` | m | `calc:step6_exp4_osse_results.npz::t4a/S1_no_tao/M4/mean neutral(|m_W|<0.5) h_W RMSE` | Track 4A No TAO SD-NRO (EnKF): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `5.994` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M6.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A West Blackout SD-NRO (IMM-CGNS): h_W RMSE 2011–2026（内部 ×10 → m） |
| `8.218` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M6.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A West Blackout SD-NRO (IMM-CGNS): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.574` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M6.forecast.T_E.L6.acc` | Track 4A West Blackout SD-NRO (IMM-CGNS): T_E L6 ACC |
| `6.830` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S2_west_blackout.h_W.strong_mW_ge0.5.rmse` | Track 4A West Blackout SD-NRO (IMM-CGNS): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `4.718` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S2_west_blackout.h_W.neutral_absmW_lt0.5.rmse` | Track 4A West Blackout SD-NRO (IMM-CGNS): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `5.989` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M5.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A West Blackout SD-NRO (Single-Gauss): h_W RMSE 2011–2026（内部 ×10 → m） |
| `8.205` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M5.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A West Blackout SD-NRO (Single-Gauss): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.571` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M5.forecast.T_E.L6.acc` | Track 4A West Blackout SD-NRO (Single-Gauss): T_E L6 ACC |
| `6.821` | m | `calc:step6_exp4_osse_results.npz::t4a/S2_west_blackout/M5/mean strong(m_W>=0.5) h_W RMSE` | Track 4A West Blackout SD-NRO (Single-Gauss): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `4.709` | m | `calc:step6_exp4_osse_results.npz::t4a/S2_west_blackout/M5/mean neutral(|m_W|<0.5) h_W RMSE` | Track 4A West Blackout SD-NRO (Single-Gauss): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `6.236` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M4.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A West Blackout SD-NRO (EnKF): h_W RMSE 2011–2026（内部 ×10 → m） |
| `8.383` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M4.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A West Blackout SD-NRO (EnKF): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.580` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S2_west_blackout.M4.forecast.T_E.L6.acc` | Track 4A West Blackout SD-NRO (EnKF): T_E L6 ACC |
| `6.965` | m | `calc:step6_exp4_osse_results.npz::t4a/S2_west_blackout/M4/mean strong(m_W>=0.5) h_W RMSE` | Track 4A West Blackout SD-NRO (EnKF): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `5.029` | m | `calc:step6_exp4_osse_results.npz::t4a/S2_west_blackout/M4/mean neutral(|m_W|<0.5) h_W RMSE` | Track 4A West Blackout SD-NRO (EnKF): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `4.074` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M6.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A East Blackout SD-NRO (IMM-CGNS): h_W RMSE 2011–2026（内部 ×10 → m） |
| `5.358` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M6.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A East Blackout SD-NRO (IMM-CGNS): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.567` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M6.forecast.T_E.L6.acc` | Track 4A East Blackout SD-NRO (IMM-CGNS): T_E L6 ACC |
| `4.406` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S3_east_blackout.h_W.strong_mW_ge0.5.rmse` | Track 4A East Blackout SD-NRO (IMM-CGNS): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `3.877` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S3_east_blackout.h_W.neutral_absmW_lt0.5.rmse` | Track 4A East Blackout SD-NRO (IMM-CGNS): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `4.071` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M5.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A East Blackout SD-NRO (Single-Gauss): h_W RMSE 2011–2026（内部 ×10 → m） |
| `5.350` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M5.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A East Blackout SD-NRO (Single-Gauss): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.563` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M5.forecast.T_E.L6.acc` | Track 4A East Blackout SD-NRO (Single-Gauss): T_E L6 ACC |
| `4.402` | m | `calc:step6_exp4_osse_results.npz::t4a/S3_east_blackout/M5/mean strong(m_W>=0.5) h_W RMSE` | Track 4A East Blackout SD-NRO (Single-Gauss): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `3.873` | m | `calc:step6_exp4_osse_results.npz::t4a/S3_east_blackout/M5/mean neutral(|m_W|<0.5) h_W RMSE` | Track 4A East Blackout SD-NRO (Single-Gauss): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `4.328` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M4.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A East Blackout SD-NRO (EnKF): h_W RMSE 2011–2026（内部 ×10 → m） |
| `5.943` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M4.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A East Blackout SD-NRO (EnKF): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.588` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S3_east_blackout.M4.forecast.T_E.L6.acc` | Track 4A East Blackout SD-NRO (EnKF): T_E L6 ACC |
| `4.713` | m | `calc:step6_exp4_osse_results.npz::t4a/S3_east_blackout/M4/mean strong(m_W>=0.5) h_W RMSE` | Track 4A East Blackout SD-NRO (EnKF): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `4.071` | m | `calc:step6_exp4_osse_results.npz::t4a/S3_east_blackout/M4/mean neutral(|m_W|<0.5) h_W RMSE` | Track 4A East Blackout SD-NRO (EnKF): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `3.903` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S4_equatorial_only.M6.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A Equatorial Only SD-NRO (IMM-CGNS): h_W RMSE 2011–2026（内部 ×10 → m） |
| `5.617` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S4_equatorial_only.M6.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A Equatorial Only SD-NRO (IMM-CGNS): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.593` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S4_equatorial_only.M6.forecast.T_E.L6.acc` | Track 4A Equatorial Only SD-NRO (IMM-CGNS): T_E L6 ACC |
| `4.427` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S4_equatorial_only.h_W.strong_mW_ge0.5.rmse` | Track 4A Equatorial Only SD-NRO (IMM-CGNS): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `3.144` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S4_equatorial_only.h_W.neutral_absmW_lt0.5.rmse` | Track 4A Equatorial Only SD-NRO (IMM-CGNS): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `6.923` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S5_off_eq_only.M6.reconstruction.degraded_2011_2026.h_W.rmse` | Track 4A Off-Equatorial Only SD-NRO (IMM-CGNS): h_W RMSE 2011–2026（内部 ×10 → m） |
| `8.774` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S5_off_eq_only.M6.reconstruction.severe_degraded_2020_2024.h_W.rmse` | Track 4A Off-Equatorial Only SD-NRO (IMM-CGNS): h_W RMSE 2020–2024（内部 ×10 → m） |
| `0.510` | dimensionless | `json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S5_off_eq_only.M6.forecast.T_E.L6.acc` | Track 4A Off-Equatorial Only SD-NRO (IMM-CGNS): T_E L6 ACC |
| `6.832` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S5_off_eq_only.h_W.strong_mW_ge0.5.rmse` | Track 4A Off-Equatorial Only SD-NRO (IMM-CGNS): 强预条件（m_W>=0.5）h_W RMSE（内部 ×10 → m） |
| `7.040` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4a.reconstruction_M6_stratified.S5_off_eq_only.h_W.neutral_absmW_lt0.5.rmse` | Track 4A Off-Equatorial Only SD-NRO (IMM-CGNS): 中性（|m_W|<0.5）h_W RMSE（内部 ×10 → m） |
| `1.574` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_full_core67.M6.reconstruction.h_W.rmse` | Track 4B Full array SD-NRO (IMM-CGNS): h_W RMSE（内部 ×10 → m） |
| `1.574` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_full_core67.M5.reconstruction.h_W.rmse` | Track 4B Full array SD-NRO (Single-Gauss): h_W RMSE（内部 ×10 → m） |
| `1.665` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_full_core67.M4.reconstruction.h_W.rmse` | Track 4B Full array SD-NRO (EnKF): h_W RMSE（内部 ×10 → m） |
| `1.795` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_30.M6.reconstruction.h_W.rmse` | Track 4B Random 30% SD-NRO (IMM-CGNS): h_W RMSE（内部 ×10 → m） |
| `0.224` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_30.M6.h_W.all.degradation_vs_full_core67_dRMSE.mean` | Track 4B Random 30% SD-NRO (IMM-CGNS): h_W 退化差（内部 ×10 → m） |
| `0.179` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_30.M6.h_W.all.degradation_vs_full_core67_dRMSE.ci95.0` | Track 4B Random 30% SD-NRO (IMM-CGNS): 退化差 CI 下界（内部 ×10 → m） |
| `0.271` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_30.M6.h_W.all.degradation_vs_full_core67_dRMSE.ci95.1` | Track 4B Random 30% SD-NRO (IMM-CGNS): 退化差 CI 上界（内部 ×10 → m） |
| `2.087` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_50.M6.reconstruction.h_W.rmse` | Track 4B Random 50% SD-NRO (IMM-CGNS): h_W RMSE（内部 ×10 → m） |
| `0.521` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_rand_50/M6/mean whole-cluster bootstrap dRMSE vs full` | Track 4B Random 50% SD-NRO (IMM-CGNS): h_W 退化差（内部 ×10 → m） |
| `0.453` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_rand_50/M6/mean whole-cluster bootstrap(B=2000) q025` | Track 4B Random 50% SD-NRO (IMM-CGNS): 退化差 CI 下界（内部 ×10 → m） |
| `0.591` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_rand_50/M6/mean whole-cluster bootstrap(B=2000) q975` | Track 4B Random 50% SD-NRO (IMM-CGNS): 退化差 CI 上界（内部 ×10 → m） |
| `2.087` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_50.M5.reconstruction.h_W.rmse` | Track 4B Random 50% SD-NRO (Single-Gauss): h_W RMSE（内部 ×10 → m） |
| `0.521` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_rand_50/M5/mean whole-cluster bootstrap dRMSE vs full` | Track 4B Random 50% SD-NRO (Single-Gauss): h_W 退化差（内部 ×10 → m） |
| `0.453` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_rand_50/M5/mean whole-cluster bootstrap(B=2000) q025` | Track 4B Random 50% SD-NRO (Single-Gauss): 退化差 CI 下界（内部 ×10 → m） |
| `0.591` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_rand_50/M5/mean whole-cluster bootstrap(B=2000) q975` | Track 4B Random 50% SD-NRO (Single-Gauss): 退化差 CI 上界（内部 ×10 → m） |
| `2.222` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_50.M4.reconstruction.h_W.rmse` | Track 4B Random 50% SD-NRO (EnKF): h_W RMSE（内部 ×10 → m） |
| `0.563` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_50.M4.h_W.all.degradation_vs_full_core67_dRMSE.mean` | Track 4B Random 50% SD-NRO (EnKF): h_W 退化差（内部 ×10 → m） |
| `0.486` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_50.M4.h_W.all.degradation_vs_full_core67_dRMSE.ci95.0` | Track 4B Random 50% SD-NRO (EnKF): 退化差 CI 下界（内部 ×10 → m） |
| `0.643` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_50.M4.h_W.all.degradation_vs_full_core67_dRMSE.ci95.1` | Track 4B Random 50% SD-NRO (EnKF): 退化差 CI 上界（内部 ×10 → m） |
| `2.505` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_70.M6.reconstruction.h_W.rmse` | Track 4B Random 70% SD-NRO (IMM-CGNS): h_W RMSE（内部 ×10 → m） |
| `0.957` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_70.M6.h_W.all.degradation_vs_full_core67_dRMSE.mean` | Track 4B Random 70% SD-NRO (IMM-CGNS): h_W 退化差（内部 ×10 → m） |
| `0.851` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_70.M6.h_W.all.degradation_vs_full_core67_dRMSE.ci95.0` | Track 4B Random 70% SD-NRO (IMM-CGNS): 退化差 CI 下界（内部 ×10 → m） |
| `1.072` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_70.M6.h_W.all.degradation_vs_full_core67_dRMSE.ci95.1` | Track 4B Random 70% SD-NRO (IMM-CGNS): 退化差 CI 上界（内部 ×10 → m） |
| `4.284` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_west_drop.M6.reconstruction.h_W.rmse` | Track 4B West-Drop SD-NRO (IMM-CGNS): h_W RMSE（内部 ×10 → m） |
| `2.766` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_west_drop/M6/mean whole-cluster bootstrap dRMSE vs full` | Track 4B West-Drop SD-NRO (IMM-CGNS): h_W 退化差（内部 ×10 → m） |
| `2.566` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_west_drop/M6/mean whole-cluster bootstrap(B=2000) q025` | Track 4B West-Drop SD-NRO (IMM-CGNS): 退化差 CI 下界（内部 ×10 → m） |
| `2.966` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_west_drop/M6/mean whole-cluster bootstrap(B=2000) q975` | Track 4B West-Drop SD-NRO (IMM-CGNS): 退化差 CI 上界（内部 ×10 → m） |
| `4.284` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_west_drop.M5.reconstruction.h_W.rmse` | Track 4B West-Drop SD-NRO (Single-Gauss): h_W RMSE（内部 ×10 → m） |
| `2.766` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_west_drop/M5/mean whole-cluster bootstrap dRMSE vs full` | Track 4B West-Drop SD-NRO (Single-Gauss): h_W 退化差（内部 ×10 → m） |
| `2.567` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_west_drop/M5/mean whole-cluster bootstrap(B=2000) q025` | Track 4B West-Drop SD-NRO (Single-Gauss): 退化差 CI 下界（内部 ×10 → m） |
| `2.966` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_west_drop/M5/mean whole-cluster bootstrap(B=2000) q975` | Track 4B West-Drop SD-NRO (Single-Gauss): 退化差 CI 上界（内部 ×10 → m） |
| `4.619` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_west_drop.M4.reconstruction.h_W.rmse` | Track 4B West-Drop SD-NRO (EnKF): h_W RMSE（内部 ×10 → m） |
| `3.010` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_west_drop.M4.h_W.all.degradation_vs_full_core67_dRMSE.mean` | Track 4B West-Drop SD-NRO (EnKF): h_W 退化差（内部 ×10 → m） |
| `2.803` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_west_drop.M4.h_W.all.degradation_vs_full_core67_dRMSE.ci95.0` | Track 4B West-Drop SD-NRO (EnKF): 退化差 CI 下界（内部 ×10 → m） |
| `3.250` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_west_drop.M4.h_W.all.degradation_vs_full_core67_dRMSE.ci95.1` | Track 4B West-Drop SD-NRO (EnKF): 退化差 CI 上界（内部 ×10 → m） |
| `1.806` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_rand_match_west.M6.reconstruction.h_W.rmse` | Track 4B Random (match West) SD-NRO (IMM-CGNS): h_W RMSE（内部 ×10 → m） |
| `0.239` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_match_west.M6.h_W.all.degradation_vs_full_core67_dRMSE.mean` | Track 4B Random (match West) SD-NRO (IMM-CGNS): h_W 退化差（内部 ×10 → m） |
| `0.192` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_match_west.M6.h_W.all.degradation_vs_full_core67_dRMSE.ci95.0` | Track 4B Random (match West) SD-NRO (IMM-CGNS): 退化差 CI 下界（内部 ×10 → m） |
| `0.290` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_rand_match_west.M6.h_W.all.degradation_vs_full_core67_dRMSE.ci95.1` | Track 4B Random (match West) SD-NRO (IMM-CGNS): 退化差 CI 上界（内部 ×10 → m） |
| `1.707` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_east_drop.M6.reconstruction.h_W.rmse` | Track 4B East-Drop SD-NRO (IMM-CGNS): h_W RMSE（内部 ×10 → m） |
| `0.135` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_east_drop.M6.h_W.all.degradation_vs_full_core67_dRMSE.mean` | Track 4B East-Drop SD-NRO (IMM-CGNS): h_W 退化差（内部 ×10 → m） |
| `0.111` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_east_drop.M6.h_W.all.degradation_vs_full_core67_dRMSE.ci95.0` | Track 4B East-Drop SD-NRO (IMM-CGNS): 退化差 CI 下界（内部 ×10 → m） |
| `0.158` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_east_drop.M6.h_W.all.degradation_vs_full_core67_dRMSE.ci95.1` | Track 4B East-Drop SD-NRO (IMM-CGNS): 退化差 CI 上界（内部 ×10 → m） |
| `3.258` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_hist_2020_2024.M6.reconstruction.h_W.rmse` | Track 4B History 2020–24 SD-NRO (IMM-CGNS): h_W RMSE（内部 ×10 → m） |
| `1.715` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_hist_2020_2024/M6/mean whole-cluster bootstrap dRMSE vs full` | Track 4B History 2020–24 SD-NRO (IMM-CGNS): h_W 退化差（内部 ×10 → m） |
| `1.587` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_hist_2020_2024/M6/mean whole-cluster bootstrap(B=2000) q025` | Track 4B History 2020–24 SD-NRO (IMM-CGNS): 退化差 CI 下界（内部 ×10 → m） |
| `1.835` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_hist_2020_2024/M6/mean whole-cluster bootstrap(B=2000) q975` | Track 4B History 2020–24 SD-NRO (IMM-CGNS): 退化差 CI 上界（内部 ×10 → m） |
| `3.258` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_hist_2020_2024.M5.reconstruction.h_W.rmse` | Track 4B History 2020–24 SD-NRO (Single-Gauss): h_W RMSE（内部 ×10 → m） |
| `1.715` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_hist_2020_2024/M5/mean whole-cluster bootstrap dRMSE vs full` | Track 4B History 2020–24 SD-NRO (Single-Gauss): h_W 退化差（内部 ×10 → m） |
| `1.587` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_hist_2020_2024/M5/mean whole-cluster bootstrap(B=2000) q025` | Track 4B History 2020–24 SD-NRO (Single-Gauss): 退化差 CI 下界（内部 ×10 → m） |
| `1.835` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_hist_2020_2024/M5/mean whole-cluster bootstrap(B=2000) q975` | Track 4B History 2020–24 SD-NRO (Single-Gauss): 退化差 CI 上界（内部 ×10 → m） |
| `3.474` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_hist_2020_2024.M4.reconstruction.h_W.rmse` | Track 4B History 2020–24 SD-NRO (EnKF): h_W RMSE（内部 ×10 → m） |
| `1.849` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_hist_2020_2024.M4.h_W.all.degradation_vs_full_core67_dRMSE.mean` | Track 4B History 2020–24 SD-NRO (EnKF): h_W 退化差（内部 ×10 → m） |
| `1.711` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_hist_2020_2024.M4.h_W.all.degradation_vs_full_core67_dRMSE.ci95.0` | Track 4B History 2020–24 SD-NRO (EnKF): 退化差 CI 下界（内部 ×10 → m） |
| `1.988` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_hist_2020_2024.M4.h_W.all.degradation_vs_full_core67_dRMSE.ci95.1` | Track 4B History 2020–24 SD-NRO (EnKF): 退化差 CI 上界（内部 ×10 → m） |
| `4.992` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_no_tao.M6.reconstruction.h_W.rmse` | Track 4B No TAO SD-NRO (IMM-CGNS): h_W RMSE（内部 ×10 → m） |
| `3.468` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_no_tao/M6/mean whole-cluster bootstrap dRMSE vs full` | Track 4B No TAO SD-NRO (IMM-CGNS): h_W 退化差（内部 ×10 → m） |
| `3.271` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_no_tao/M6/mean whole-cluster bootstrap(B=2000) q025` | Track 4B No TAO SD-NRO (IMM-CGNS): 退化差 CI 下界（内部 ×10 → m） |
| `3.683` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_no_tao/M6/mean whole-cluster bootstrap(B=2000) q975` | Track 4B No TAO SD-NRO (IMM-CGNS): 退化差 CI 上界（内部 ×10 → m） |
| `4.993` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_no_tao.M5.reconstruction.h_W.rmse` | Track 4B No TAO SD-NRO (Single-Gauss): h_W RMSE（内部 ×10 → m） |
| `3.468` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_no_tao/M5/mean whole-cluster bootstrap dRMSE vs full` | Track 4B No TAO SD-NRO (Single-Gauss): h_W 退化差（内部 ×10 → m） |
| `3.272` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_no_tao/M5/mean whole-cluster bootstrap(B=2000) q025` | Track 4B No TAO SD-NRO (Single-Gauss): 退化差 CI 下界（内部 ×10 → m） |
| `3.683` | m | `calc:step6_exp4_osse_results.npz::t4b/MC_no_tao/M5/mean whole-cluster bootstrap(B=2000) q975` | Track 4B No TAO SD-NRO (Single-Gauss): 退化差 CI 上界（内部 ×10 → m） |
| `5.338` | m | `json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.MC_no_tao.M4.reconstruction.h_W.rmse` | Track 4B No TAO SD-NRO (EnKF): h_W RMSE（内部 ×10 → m） |
| `3.743` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_no_tao.M4.h_W.all.degradation_vs_full_core67_dRMSE.mean` | Track 4B No TAO SD-NRO (EnKF): h_W 退化差（内部 ×10 → m） |
| `3.487` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_no_tao.M4.h_W.all.degradation_vs_full_core67_dRMSE.ci95.0` | Track 4B No TAO SD-NRO (EnKF): 退化差 CI 下界（内部 ×10 → m） |
| `4.002` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.track4b.reconstruction.MC_no_tao.M4.h_W.all.degradation_vs_full_core67_dRMSE.ci95.1` | Track 4B No TAO SD-NRO (EnKF): 退化差 CI 上界（内部 ×10 → m） |

## Table S4

| Value | Unit | Source key path | Note |
|---|---|---|---|
| `2.485` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.0.standalone_dtr_R_OI` | Top-1 静态骨干站 0n137e 的 standalone tr(R_OI) 缩减 |
| `2.337` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.1.standalone_dtr_R_OI` | Top-2 静态骨干站 2s140w 的 standalone tr(R_OI) 缩减 |
| `2.450` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.2.standalone_dtr_R_OI` | Top-3 静态骨干站 2n137e 的 standalone tr(R_OI) 缩减 |
| `2.610` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.3.standalone_dtr_R_OI` | Top-4 静态骨干站 5s95w 的 standalone tr(R_OI) 缩减 |
| `2.417` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.4.standalone_dtr_R_OI` | Top-5 静态骨干站 0n140w 的 standalone tr(R_OI) 缩减 |
| `3.264` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.5.standalone_dtr_R_OI` | Top-6 静态骨干站 0n110w 的 standalone tr(R_OI) 缩减 |
| `2.700` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.6.standalone_dtr_R_OI` | Top-7 静态骨干站 0n147e 的 standalone tr(R_OI) 缩减 |
| `2.220` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.7.standalone_dtr_R_OI` | Top-8 静态骨干站 5n137e 的 standalone tr(R_OI) 缩减 |
| `2.691` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.8.standalone_dtr_R_OI` | Top-9 静态骨干站 2s156e 的 standalone tr(R_OI) 缩减 |
| `1.836` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.9.standalone_dtr_R_OI` | Top-10 静态骨干站 2s155w 的 standalone tr(R_OI) 缩减 |
| `2.333` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.10.standalone_dtr_R_OI` | Top-11 静态骨干站 5s156e 的 standalone tr(R_OI) 缩减 |
| `2.208` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.11.standalone_dtr_R_OI` | Top-12 静态骨干站 8n95w 的 standalone tr(R_OI) 缩减 |
| `2.202` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.12.standalone_dtr_R_OI` | Top-13 静态骨干站 8s95w 的 standalone tr(R_OI) 缩减 |
| `2.652` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.13.standalone_dtr_R_OI` | Top-14 静态骨干站 2n147e 的 standalone tr(R_OI) 缩减 |
| `2.782` | internal h unit$^2$ | `json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.14.standalone_dtr_R_OI` | Top-15 静态骨干站 0n156e 的 standalone tr(R_OI) 缩减 |
| `-0.0003` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Random k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.260` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.1.recon|h_W.dRMSE_vs_deg` | Exp 5 Random k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0002` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Random k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.602` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.3.recon|h_W.dRMSE_vs_deg` | Exp 5 Random k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0004` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.5.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Random k=5: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.830` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.5.recon|h_W.dRMSE_vs_deg` | Exp 5 Random k=5: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0011` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.8.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Random k=8: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.043` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.8.recon|h_W.dRMSE_vs_deg` | Exp 5 Random k=8: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0017` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.10.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Random k=10: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.186` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.10.recon|h_W.dRMSE_vs_deg` | Exp 5 Random k=10: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0021` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.15.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Random k=15: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.389` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P0_Random.15.recon|h_W.dRMSE_vs_deg` | Exp 5 Random k=15: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `0.0002` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Uniform Grid k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.905` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.1.recon|h_W.dRMSE_vs_deg` | Exp 5 Uniform Grid k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0003` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Uniform Grid k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.222` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.3.recon|h_W.dRMSE_vs_deg` | Exp 5 Uniform Grid k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0002` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.5.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Uniform Grid k=5: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.291` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.5.recon|h_W.dRMSE_vs_deg` | Exp 5 Uniform Grid k=5: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0017` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.8.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Uniform Grid k=8: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.375` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.8.recon|h_W.dRMSE_vs_deg` | Exp 5 Uniform Grid k=8: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0026` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.10.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Uniform Grid k=10: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.424` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.10.recon|h_W.dRMSE_vs_deg` | Exp 5 Uniform Grid k=10: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0027` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.15.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 Uniform Grid k=15: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.514` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P1_Uniform_Grid.15.recon|h_W.dRMSE_vs_deg` | Exp 5 Uniform Grid k=15: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `0.0000` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 OI-Trace k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.094` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.1.recon|h_W.dRMSE_vs_deg` | Exp 5 OI-Trace k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0020` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 OI-Trace k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.346` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.3.recon|h_W.dRMSE_vs_deg` | Exp 5 OI-Trace k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0031` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.5.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 OI-Trace k=5: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.444` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.5.recon|h_W.dRMSE_vs_deg` | Exp 5 OI-Trace k=5: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0027` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.8.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 OI-Trace k=8: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.541` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.8.recon|h_W.dRMSE_vs_deg` | Exp 5 OI-Trace k=8: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0024` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.10.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 OI-Trace k=10: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.574` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.10.recon|h_W.dRMSE_vs_deg` | Exp 5 OI-Trace k=10: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0024` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.15.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 OI-Trace k=15: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.626` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P2_Trace_OI.15.recon|h_W.dRMSE_vs_deg` | Exp 5 OI-Trace k=15: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0009` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.747` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.1.recon|h_W.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0024` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.086` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.3.recon|h_W.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0029` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.5.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=5: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.283` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.5.recon|h_W.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=5: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0023` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.8.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=8: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.440` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.8.recon|h_W.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=8: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0025` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.10.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=10: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.498` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.10.recon|h_W.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=10: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0026` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.15.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=15: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.600` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P3_LSV_Targeted.15.recon|h_W.dRMSE_vs_deg` | Exp 5 LSV-Targeted k=15: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0022` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.381` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.1.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0032` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.054` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.3.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0027` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.5.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=5: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.176` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.5.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=5: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0025` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.8.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=8: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.328` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.8.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=8: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0027` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.10.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=10: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.436` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.10.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=10: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0025` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.15.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=15: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.575` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P4_CNOP_ENSO.15.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-ENSO k=15: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0006` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.980` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.1.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0017` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.302` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.3.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0033` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.5.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=5: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.415` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.5.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=5: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0028` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.8.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=8: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.506` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.8.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=8: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0028` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.10.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=10: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.534` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.10.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=10: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0028` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.15.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=15: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.614` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5a_CNOP_Dec_pure.15.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Decoupling k=15: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0020` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.1.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=1: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-0.467` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.1.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=1: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0031` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.3.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=3: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.128` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.3.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=3: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0028` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.5.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=5: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.231` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.5.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=5: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0024` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.8.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=8: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.369` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.8.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=8: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0025` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.10.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=10: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.449` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.10.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=10: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `-0.0025` | K | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.15.forecast|T_E|L6.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=15: T_E|L6 ΔRMSE vs 退化基座（K） |
| `-1.584` | m | `json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.P5b_CNOP_Adaptive_Switch.15.recon|h_W.dRMSE_vs_deg` | Exp 5 CNOP-Adaptive k=15: h_W ΔRMSE vs 退化基座（内部 ×10 → m） |
| `0.8189` | K | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.full.T_E|L6.rmse` | Real 1995–2010 full: T_E|L6 绝对 RMSE |
| `1.236` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.full.recon.h_W.rmse` | Real 1995–2010 full: h_W 绝对 RMSE（内部 ×10 → m） |
| `0.8399` | K | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.deg.T_E|L6.rmse` | Real 1995–2010 degraded: T_E|L6 绝对 RMSE |
| `2.922` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.deg.recon.h_W.rmse` | Real 1995–2010 degraded: h_W 绝对 RMSE（内部 ×10 → m） |
| `4.582` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.deg.recon.h_W.rmse` | Counterfactual 2020–2024 degraded base: h_W 绝对 RMSE（内部 ×10 → m） |
| `1.617` | m | `json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.full_proxy.recon.h_W.rmse` | Counterfactual 2020–2024 GODAS-proxy full: h_W 绝对 RMSE（内部 ×10 → m） |

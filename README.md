# SD-NRO v2.1: Multi-Year La Niña Preconditioning, Southern Oscillation Decoupling, Derivative-Free CNOP, and Degraded TAO Reconstruction

Official reproducible code, frozen model parameters, and verification outputs accompanying the manuscript:

> **Modeling Multi-Year La Niña Preconditioning and Southern Oscillation Decoupling: State-Dependent Nonlinear Recharge Oscillator, Derivative-Free CNOP Analysis, and Optimal Observation Reconstruction under Degraded TAO Arrays**  
> Sirong Lai, Mingzhe Lyu, and Xicheng Huang

## Overview

This repository provides the core six-dimensional State-Dependent Nonlinear Recharge Oscillator (`SD-NRO v2.1`), orthogonal baselines, frozen causal assimilation and hindcast outputs (1980–2026), derivative-free Common-Random-Number CMA-ES Conditional Nonlinear Optimal Perturbation (`CNOP`) results, 50-ensemble causal Observing System Simulation Experiment (`OSSE`) outputs, and the full figure/table/audit reproduction pipeline.

Key quantitative findings reproduced by this archive:
- **Climatology & Likelihood**: SD-NRO v2.1 improves 5D transfer negative log-likelihood over the nested Static 5D RO (`502.65` vs. `515.88 nats`; 4-fold LOEO `ΔNLL = -11.98 nats`), reproduces multi-year (`0.530`) and triple-dip (`0.295`) La Niña rates, and recovers positive Southern Oscillation decoupling asymmetry (`ΔI_dec = +0.021` vs. `-0.205`).
- **Causal Hindcasts (373 starts, 1995–2026)**: Zero-future-leakage 3-month `T_E` ACC = `0.844 [0.748, 0.895]`, 6-month ACC = `0.549 [0.347, 0.665]`, and boreal spring-start decoupling gain `ΔACC = +0.214 (p = 0.002)`.
- **Derivative-Free CNOP Regime Shift**: Subsurface initial errors supply `90.2%` (preconditioned La Niña, B2) to `94.4%` (warm transition, B3) of decoupling-triggering perturbation energy (up from `54.8%` under neutrality), with nonlinear amplification `γ_NL = 1.51–1.53`.
- **TAO Degradation & TPOS 2030 Targeting**: Fifty-ensemble causal OSSEs yield a west-drop error-inflation hazard ratio of `11.68 [95% cluster-bootstrap CI 9.58, 14.48; p < 0.0005]` relative to equal-count random loss (`h_W` RMSE `4.284 m` vs. `1.574 m` full array and `1.806 m` equal-count random). Under tight TPOS 2030 budgets (`k = 3`), adaptive CNOP targeting outperforms random placement (`p < 0.0005`).

## Repository Structure

```text
.
├── src/                        # Core 6D SD-NRO v2.1 model, baselines, calibration, and hindcast evaluation
├── scripts/                    # Experiment runners and full figure/table/audit reproduction pipeline
├── data_processed/             # Processed causal monthly state table and nominal TAO/TRITON site metadata
├── results/
│   ├── models/                 # Frozen posterior parameters (Mode A & Mode B)
│   ├── exp2/                   # Frozen causal assimilation states and 373-start hindcast summaries
│   ├── exp3/                   # Frozen derivative-free CNOP results (27 core + anchor/ablation problems)
│   ├── exp4_exp5/              # Frozen degraded-TAO OSSE and TPOS 2030 targeting results
│   ├── audit/                  # Machine-readable audit JSONs and SHA-256 verification manifests
│   ├── figures/                # All 6 main figures and 4 SI figures (vector PDF + 300 DPI PNG)
│   ├── tables/                 # All 7 publication tables (LaTeX + CSV)
│   └── report/                 # Full numerical ledger (MANUSCRIPT_NUMBERS.md)
├── requirements.txt
└── LICENSE
```

## Quickstart: Reproducing All Figures, Tables, and Consistency Checks

1. Install dependencies (Python 3.10+ recommended):
   ```bash
   pip install -r requirements.txt
   ```
2. Run the full figure, table, and numerical consistency verification pipeline:
   ```bash
   python scripts/run_step7b_figures_and_tables.py --full
   ```

## Observational Data Sources

All upstream observational and reanalysis datasets are publicly archived by NOAA:
- **ERSSTv5** & **OISST v2.1**: NOAA National Centers for Environmental Information (NCEI)
- **SOI & Niño Indices**: NOAA Climate Prediction Center (CPC)
- **Warm Water Volume (WWV) & TAO/TRITON (`pmelTaoDyIso`)**: NOAA Pacific Marine Environmental Laboratory (PMEL)
- **NCEP/NCAR Reanalysis 1 (`uflx`) & NCEP GODAS**: NOAA Physical Sciences Laboratory (PSL)

## License

This repository is released under the MIT License (see `LICENSE`).

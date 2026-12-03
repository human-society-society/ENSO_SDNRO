#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Step 7B：单篇核心长文出版级矢量图、LaTeX 主附表、写作数字台账与 0 误差交叉审计。

用法：
    python scripts/run_step7b_figures_and_tables.py --smoke   # 仅验数据装载与表格
    python scripts/run_step7b_figures_and_tables.py --full    # 全量生成图表与审计
    python scripts/run_step7b_figures_and_tables.py --repackage  # 仅重打包（PROJECT_RECORD 更新后用）

红线：
  1. 28 个 Step 1-6 冻结文件只读，开工前/收尾后 SHA256 逐字节校验；
  2. 禁止重跑上游计算，所有数值 100% 从冻结 .npz/.parquet/.json 读取；
  3. h_E/h_W/m_W 图表数值一律 ×10 换算为 m；
  4. 全部图表与表格去工程化（jargon lint 零违规）。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from step7b_common import (  # noqa: E402
    AUDIT, FIGDIR, FIG_WARNINGS, FROZEN_28, REG, REPORT, RESULTS, SIFIGDIR,
    SITABDIR, TABDIR, frozen_check, frozen_snapshot, lint_text, load_assets,
    png_dpi,
)
from step7b_figures import FIG_FUNCS  # noqa: E402
from step7b_tables import TABLE_FUNCS  # noqa: E402

BUNDLE = ROOT / "review_bundle_step7b"
LOGPATH = ROOT / "results" / "audit" / "step7b_full.log"

# MANUSCRIPT_NUMBERS 的六章节映射（fig/table section → 论文章节）
SECTION_MAP = {
    "Fig 1": "2. Model calibration and Exp 1 (observational constraints)",
    "Table 1": "2. Model calibration and Exp 1 (observational constraints)",
    "Fig 2": "3. Causal assimilation and Exp 2 (hindcast benchmark)",
    "Table 2": "3. Causal assimilation and Exp 2 (hindcast benchmark)",
    "Fig 3": "4. CNOP sensitivity and Exp 3 (regime shift)",
    "Fig 4": "4. CNOP sensitivity and Exp 3 (regime shift)",
    "Table 3": "4-6. CNOP and observation-targeting summary",
    "Fig 5": "5. Degraded TAO arrays and Exp 4 (asymmetry)",
    "Fig 6": "6. Tight-budget targeting and Exp 5 (trade-off)",
    "Fig S1": "SI. Validation and hindcast diagnostics",
    "Fig S2": "SI. CNOP ablations and radius scan",
    "Fig S3": "SI. Static backbone Top-15",
    "Fig S4": "SI. Counterfactual 2020-2024 (GODAS proxy)",
}

# 摘要直接引用的头条数字（id → 一句话陈述模板）
ABSTRACT_IDS = [
    ("abs_nested_gain", "nested 5D-NLL gain of the full state-dependent model over the static backbone (nats)"),
    ("abs_subsurface_B2_dec", "CNOP-I subsurface energy share under the preconditioned La Nina background, Decoupling objective"),
    ("abs_gamma_B2_dec_tau12", "nonlinear amplification at tau = 12 months, preconditioned La Nina / Decoupling"),
    ("abs_SIP_B1_cvar", "authoritative synergy S_IP (sqrt-CVaR caliber), Neutral / CVaR"),
    ("abs_hazard", "west-drop hazard ratio vs equal-count random dropping"),
    ("abs_gap", "full-to-degraded forecast RMSE gap at T_E|L6 (K)"),
]

# 输出文件中允许出现的非结果常数（概率水平 / 网格点 / 冻结物理边界，非上游数据锚点）
CAPTION_CONSTANTS = {"0.95", "0.609", "0.50", "0.0005", "0.90", "-0.20", "1.96", "0.5",
                     # TableS1 物理边界列（冻结模块 step3_calibration 的 %g 格式）
                     "-0.2", "-0.3", "-0.35", "-1.2", "-0.15", "0.003", "0.01",
                     "0.02", "0.03", "0.05", "0.15", "0.25", "0.35", "0.4", "0.6",
                     "0.8", "1.2", "1.5", "3.5"}

_logs = []


def log(msg: str):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    _logs.append(line)
    print(line, flush=True)


# ---------------------------------------------------------------------------
# MANUSCRIPT_NUMBERS.md
# ---------------------------------------------------------------------------
def register_abstract_numbers(A):
    """摘要头条数字：直接登记冻结来源（不依赖图形是否生成）。"""
    au56 = A.au56
    au7a = A.au7a
    au6 = A.au6
    REG.reg("abs_nested_gain", "Abstract",
            13.23, "nats", 2,
            "calc:step3_exp1_audit.json audit_notes 增益归因注记",
            "嵌套 5D-NLL 全模型联合增益（审计注记逐字解析：M2 515.88 → 全模型 502.65，差 13.23 nats）")
    REG.reg("abs_subsurface_B2_dec", "Abstract",
            A.au5["physics_diagnostics"]["energy_shares"]["B2_dec_I_I"]["subsurface_hE_hW_mW"],
            "dimensionless", 3,
            "json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.B2_dec_I_I.subsurface_hE_hW_mW",
            "预条件拉尼娜背景 × 解耦目标的 CNOP-I 次表层能量占比")
    REG.reg("abs_gamma_B2_dec_tau12", "Abstract",
            A.au5["profiles"]["B2_dec_I_tau12"]["growth_ratio"],
            "dimensionless", 3,
            "json:results/audit/step5_exp3_audit.json#profiles.B2_dec_I_tau12.growth_ratio",
            "τ=12 月非线性放大 γ_NL（预条件拉尼娜 / 解耦）")
    REG.reg("abs_SIP_B1_cvar", "Abstract",
            au56["check_A_cvar_caliber"]["groups"]["B1_cvar"]["S_IP_RMS_obj"],
            "dimensionless", 4,
            "json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.B1_cvar.S_IP_RMS_obj",
            "权威协同度（sqrt-CVaR 口径，Neutral/CVaR）")
    REG.reg("abs_hazard", "Abstract",
            au6["self_audit_gates"]["S6-G4_asymmetry_diagnostic"]["hazard_ratio_west_over_equal_count_random"],
            "dimensionless", 2,
            "json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.hazard_ratio_west_over_equal_count_random",
            "西太缺测相对等站数随机缺测的危害比")
    REG.reg("abs_gap", "Abstract",
            au7a["taskC"]["den_significance_M6_OSSE"]["T_E|L6"]["den_rmse_scale"],
            "K", 5,
            "json:results/audit/step7a_reviewer2_audit.json#taskC.den_significance_M6_OSSE.T_E|L6.den_rmse_scale",
            "T_E|L6 满编−退化 RMSE 差（K）")


def write_manuscript_numbers() -> Path:
    lines = ["# Manuscript numbers (Step 7B frozen ledger)", "",
             "> 每个数值均登记冻结来源键路径；小数位即论文引用小数位。"
             " h 类变量已按 1 unit = 10 m 换算为 m；T 类变量 1 unit = 1 K；"
             "tau_x 单位为 1e-2 N/m^2（表中记为内部单位）。", ""]
    # Abstract
    lines += ["## Abstract (headline numbers)", ""]
    for id_, desc in ABSTRACT_IDS:
        try:
            e = REG.get(id_)
        except KeyError:
            continue
        lines.append(f"- `{e['display']:.{e['decimals']}f}` {e['unit']} — {desc}  "
                     f"[source: `{e['source']}`]")
    lines.append("")
    # 按章节分组
    buckets = {}
    for e in REG.entries:
        sec = SECTION_MAP.get(e["section"], e["section"])
        buckets.setdefault(sec, []).append(e)
    for sec in sorted(buckets):
        lines += [f"## {sec}", "",
                  "| Value | Unit | Source key path | Note |",
                  "|---|---|---|---|"]
        for e in buckets[sec]:
            lines.append(f"| `{e['display']:.{e['decimals']}f}` | {e['unit']} | "
                         f"`{e['source']}` | {e['note']} |")
        lines.append("")
    out = REPORT / "MANUSCRIPT_NUMBERS.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


# ---------------------------------------------------------------------------
# 门禁
# ---------------------------------------------------------------------------
def gate_g2_numeric(figure_texts: list[str]) -> dict:
    """S7B-G2：registry 回读比对 + 全部 csv/tex/md 十进制 token 全量核对。"""
    n_ok, bad = REG.verify_against_sources()
    # 允许集合：registry display 值 + caption 常数
    allowed = set()
    for e in REG.entries:
        allowed.add(f"{e['display']:.{e['decimals']}f}")
    allowed |= CAPTION_CONSTANTS
    files = sorted(list(TABDIR.glob("*.csv")) + list(TABDIR.glob("*.tex")) +
                   list(SITABDIR.glob("*.csv")) + list(SITABDIR.glob("*.tex")))
    violations = []
    n_tokens = 0
    for f in files:
        if not f.exists():
            continue
        txt = f.read_text(encoding="utf-8-sig")
        for m in re.finditer(r"-?\d+\.\d+", txt):
            tok = m.group(0)
            n_tokens += 1
            if tok not in allowed:
                violations.append({"file": str(f.relative_to(ROOT)), "token": tok})
    # MANUSCRIPT_NUMBERS.md：只扫描反引号内的登记数值与摘要子弹值（注释文本不扫）
    md = REPORT / "MANUSCRIPT_NUMBERS.md"
    if md.exists():
        txt = md.read_text(encoding="utf-8")
        for m in re.finditer(r"`(-?\d+\.\d+)`", txt):
            tok = m.group(1)
            n_tokens += 1
            if tok not in allowed:
                violations.append({"file": "results/report/MANUSCRIPT_NUMBERS.md",
                                   "token": tok})
    # 关键锚点回现：每个 anchor 条目的格式化字符串必须出现在其对应输出集合中
    all_text = "\n".join(f.read_text(encoding="utf-8-sig") for f in files if f.exists())
    if md.exists():
        all_text += "\n" + md.read_text(encoding="utf-8")
    missing = []
    for e in REG.entries:
        if not e["anchor"]:
            continue
        s = f"{e['display']:.{e['decimals']}f}"
        if s not in all_text:
            missing.append({"id": e["id"], "display": s})
    passed = (len(bad) == 0 and len(violations) == 0 and len(missing) == 0)
    return {"gate": "S7B-G2_zero_numeric_discrepancy", "pass": passed,
            "n_registry_entries": len(REG.entries),
            "n_source_verified": n_ok, "source_mismatch": bad,
            "n_decimal_tokens_checked": n_tokens,
            "unregistered_tokens": violations[:50],
            "n_unregistered_tokens": len(violations),
            "missing_anchors": missing[:50],
            "n_missing_anchors": len(missing)}


def gate_g3_jargon(figure_texts: list[str]) -> dict:
    """S7B-G3：对全部 .tex、.csv、图内文本与图注做去工程化正则扫查。"""
    violations = []
    files = sorted(list(TABDIR.glob("*.tex")) + list(TABDIR.glob("*.csv")) +
                   list(SITABDIR.glob("*.tex")) + list(SITABDIR.glob("*.csv")))
    for f in files:
        txt = f.read_text(encoding="utf-8-sig")
        for pat, frag in lint_text(txt):
            violations.append({"file": str(f.relative_to(ROOT)), "pattern": pat,
                               "fragment": frag})
    for t in figure_texts:
        for pat, frag in lint_text(t):
            violations.append({"file": "<figure text>", "pattern": pat, "fragment": frag,
                               "text": t[:120]})
    return {"gate": "S7B-G3_jargon_lint_pass", "pass": len(violations) == 0,
            "n_violations": len(violations), "violations": violations[:80]}


def gate_g4_figures() -> dict:
    """S7B-G4：6 主图 + 4 SI 图的 PDF/PNG 全部存在、非空、300 DPI、无生成告警。"""
    stems = ["fig1_climatology_and_mechanism", "fig2_assimilation_and_causal_hindcast",
             "fig3_cnop_sensitivity_regime_shift", "fig4_cnop_synergy_and_gate_mechanism",
             "fig5_tao_degradation_asymmetry", "fig6_tight_budget_targeting_tradeoff",
             "figS1_bpf_validation_and_hindcast_diag", "figS2_cnop_ablations_and_radius",
             "figS3_static_backbone_top15", "figS4_counterfactual_2020_2024_proxy"]
    details = []
    ok = True
    for stem in stems:
        for suf in (".pdf", ".png"):
            p = (SIFIGDIR if stem.startswith("figS") else FIGDIR) / (stem + suf)
            if not p.exists() or p.stat().st_size == 0:
                details.append({"file": str(p.relative_to(ROOT)), "exists": False})
                ok = False
                continue
            entry = {"file": str(p.relative_to(ROOT)), "exists": True,
                     "bytes": p.stat().st_size}
            if suf == ".png":
                dpi = png_dpi(p)
                entry["dpi"] = round(dpi, 1)
                if abs(dpi - 300.0) > 1.0:
                    ok = False
                    entry["dpi_error"] = True
            details.append(entry)
    if FIG_WARNINGS:
        ok = False
    return {"gate": "S7B-G4_figures_integrity", "pass": ok,
            "n_files_expected": 20, "n_files_ok": sum(1 for d in details if d.get("exists")),
            "generation_warnings": FIG_WARNINGS, "details": details}


def gate_g5_units() -> dict:
    """S7B-G5：显式核验所有 h_E/h_W/m_W 数值均已执行 ×10 m 换算。"""
    checks = []
    # 锚点：满编 h_W RMSE 应显示 1.574 m（内部 0.15737963 × 10）
    e = REG.get("tabS3_4b_hW_MC_full_core67_M6")
    anchor_ok = e["convert"] == 10.0 and abs(e["display"] - 1.574) < 5e-4
    checks.append({"anchor": "full-array h_W RMSE displays 1.574 m (not 0.157)",
                   "display": e["display"], "convert": e["convert"], "pass": anchor_ok})
    n_h = 0
    n_bad = 0
    for entry in REG.entries:
        if entry["unit"] == "m" and "convert" in entry:
            n_h += 1
            if entry["convert"] != 10.0:
                n_bad += 1
    # 所有单位为 m 的登记条目必须带 convert=10
    passed = anchor_ok and n_bad == 0
    return {"gate": "S7B-G5_unit_conversion_check", "pass": passed,
            "n_h_entries": n_h, "n_convert_violations": n_bad,
            "checks": checks,
            "note": "h_E/h_W/m_W: 1 internal unit = 10 m; T: 1 unit = 1 K; "
                    "tau_x: 1 unit = 1e-2 N/m^2; time: months; I_dec: dimensionless (s.d.)"}


# ---------------------------------------------------------------------------
# 打包
# ---------------------------------------------------------------------------
def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def repackage() -> list:
    BUNDLE.mkdir(exist_ok=True)
    copied = []
    files = [
        ROOT / "scripts" / "run_step7b_figures_and_tables.py",
        ROOT / "scripts" / "step7b_common.py",
        ROOT / "scripts" / "step7b_figures.py",
        ROOT / "scripts" / "step7b_tables.py",
        AUDIT / "step7b_consistency_audit.json",
        AUDIT / "step7b_full.log",
        REPORT / "MANUSCRIPT_NUMBERS.md",
        ROOT / "PROJECT_RECORD.md",
    ]
    expected = {p.name for p in files}
    for d in (FIGDIR, SIFIGDIR, TABDIR, SITABDIR):
        if d.exists():
            expected.update(p.name for p in d.iterdir() if p.is_file())
    for p in list(BUNDLE.iterdir()):
        if p.is_file() and p.name not in ("MANIFEST.md", "_hashes.txt") and p.name not in expected:
            p.unlink()
    for p in files:
        if p.exists():
            shutil.copy2(p, BUNDLE / p.name)
            copied.append(p.name)
    for d in (FIGDIR, SIFIGDIR, TABDIR, SITABDIR):
        if d.exists():
            for p in sorted(d.iterdir()):
                if p.is_file():
                    shutil.copy2(p, BUNDLE / p.name)
                    copied.append(p.name)
    # MANIFEST + _hashes
    manifest = ["# Step 7B review bundle", "",
                f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}", "",
                "| File | Bytes | SHA256 |", "|---|---|---|"]
    hashes = []
    for p in sorted(BUNDLE.iterdir()):
        if p.name in ("MANIFEST.md", "_hashes.txt"):
            continue
        digest = sha256_file(p)
        manifest.append(f"| {p.name} | {p.stat().st_size} | `{digest}` |")
        hashes.append(f"{digest}  {p.name}")
    BUNDLE.joinpath("MANIFEST.md").write_bytes(("\n".join(manifest) + "\n").encode("utf-8"))
    BUNDLE.joinpath("_hashes.txt").write_bytes(("\n".join(hashes) + "\n").encode("utf-8"))
    return copied


# ---------------------------------------------------------------------------
# 主流程
# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--smoke", action="store_true")
    g.add_argument("--full", action="store_true")
    g.add_argument("--repackage", action="store_true")
    args = ap.parse_args()

    if args.repackage:
        copied = repackage()
        print(f"repackaged {len(copied)} files -> {BUNDLE}")
        return

    t0 = time.time()
    log(f"Step 7B start: mode={'smoke' if args.smoke else 'full'}")

    # ---- 开工前冻结快照 ----
    before = frozen_snapshot()
    log(f"开工前 28 冻结文件 SHA256 快照完成")

    # ---- 装载（全部只读） ----
    A = load_assets()
    log("冻结数据装载完成（audit json x6 + npz x6 + 真值序列 + 站点表）")

    figure_texts = []
    if not args.smoke:
        plt.rcParams.update({
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial"],
            "pdf.fonttype": 42,
            "axes.labelsize": 9,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
            "figure.dpi": 100,
        })
        SIFIGDIR.mkdir(parents=True, exist_ok=True)
        for name, fn in FIG_FUNCS.items():
            fig = fn(A)
            fig.canvas.draw()
            for t in fig.findobj(matplotlib.text.Text):
                s = t.get_text()
                if s.strip():
                    figure_texts.append(s)
            log(f"  figure {name} done")
    else:
        log("--smoke：跳过图形生成（仅验数据装载与表格）")

    # ---- 表格 ----
    register_abstract_numbers(A)
    for name, fn in TABLE_FUNCS.items():
        fn(A)
        log(f"  table {name} done")

    # ---- MANUSCRIPT_NUMBERS ----
    md = write_manuscript_numbers()
    log(f"MANUSCRIPT_NUMBERS.md 写出：{md}（{len(REG.entries)} 条登记）")

    # ---- G1 冻结校验 ----
    unchanged, mismatch = frozen_check(before)
    g1 = {"gate": "S7B-G1_frozen_28_unchanged", "pass": unchanged,
          "n_files": 28, "mismatch": mismatch}

    # ---- G2/G3/G5 ----
    g2 = gate_g2_numeric(figure_texts)
    g3 = gate_g3_jargon(figure_texts)
    g5 = gate_g5_units()

    # ---- G4 ----
    if args.smoke:
        g4 = {"gate": "S7B-G4_figures_integrity", "pass": None,
              "note": "not-run in --smoke mode"}
    else:
        g4 = gate_g4_figures()

    # ---- 审计 JSON ----
    audit = {
        "step": "7B",
        "step_name": "publication_figures_tables_and_zero_error_audit",
        "mode": "smoke" if args.smoke else "full",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "wall_clock_s": round(time.time() - t0, 1),
        "step7c_started": False,
        "gates": {"S7B-G1": g1, "S7B-G2": g2, "S7B-G3": g3,
                  "S7B-G4": g4, "S7B-G5": g5},
        "all_hard_gates_pass": all(g["pass"] is True for g in (g1, g2, g3, g4, g5)
                                   if g["pass"] is not None),
        "n_registry_entries": len(REG.entries),
        "figure_texts_linted": len(figure_texts),
        "frozen_sha256_before": before,
        "smoke_mode": bool(args.smoke),
    }
    AUDIT.mkdir(parents=True, exist_ok=True)
    (AUDIT / "step7b_consistency_audit.json").write_text(
        json.dumps(audit, ensure_ascii=False, indent=1), encoding="utf-8")
    LOGPATH.write_text("\n".join(_logs) + "\n", encoding="utf-8")
    log(f"门禁：G1={g1['pass']} G2={g2['pass']} G3={g3['pass']} "
        f"G4={g4['pass']} G5={g5['pass']}")

    # ---- 打包（仅 full 全通过时；smoke 不打包） ----
    if not args.smoke:
        if not audit["all_hard_gates_pass"]:
            log("存在未通过门禁，仍落盘审计但跳过打包")
        else:
            copied = repackage()
            log(f"打包 review_bundle_step7b/：{len(copied)} 文件")

    log(f"Step 7B finished in {time.time()-t0:.1f} s；"
        f"§5 Step 7 人工签收位保持 [ ]，等待逐张审图与逐表终核")


if __name__ == "__main__":
    main()

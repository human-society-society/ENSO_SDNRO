# -*- coding: utf-8 -*-
"""Step 7B 公共层：冻结数据装载、单位换算、数字台账（registry）、jargon lint、审计门禁辅助。

红线：
  * 28 个 Step 1-6 冻结文件只读（开工前/收尾后 SHA256 逐字节校验）；
  * 所有数值 100% 从冻结 .npz/.parquet/.json 读取，禁止重跑上游计算；
  * 面向期刊的数值一律换算国际单位（h: 1 unit = 10 m；T: 1 unit = 1 K；
    tau_x: 1 unit = 1e-2 N/m^2；时间: months；I_dec: dimensionless (s.d.)）。
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import warnings
from pathlib import Path

import types as _types
if "numba" not in sys.modules:
    _nb = _types.ModuleType("numba")
    def _njit(*args, **kwargs):
        if len(args) == 1 and callable(args[0]) and not kwargs:
            return args[0]
        return lambda fn: fn
    _nb.njit = _njit
    _nb.jit = _njit
    _nb.prange = range
    sys.modules["numba"] = _nb
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
AUDIT = RESULTS / "audit"
FIGDIR = RESULTS / "figures"
SIFIGDIR = FIGDIR / "si"
TABDIR = RESULTS / "tables"
SITABDIR = TABDIR / "si"
REPORT = RESULTS / "report"
EXP2 = RESULTS / "exp2"
EXP3 = RESULTS / "exp3"
EXP45 = RESULTS / "exp4_exp5"
MODELS = RESULTS / "models"
DATA_PROC = ROOT / "data_processed"

# 28 个冻结文件 = 22 个 Step 1-5 + 6 个 Step 6 核心件（与 Step 7A 冻结清单逐字一致）
FROZEN_22 = [
    "src/preprocessing.py", "src/tao_oi.py", "src/sd_nro.py", "src/baselines.py",
    "src/step3_metrics.py", "src/step3_calibration.py", "src/gm_cgns.py",
    "src/enkf.py", "src/step4_zc_assim.py", "src/step4_hindcast_eval.py",
    "results/models/step3_fitted_params.npz",
    "results/exp2/causal_expanding_params.npz",
    "results/exp2/oi_params_1980_1994.npz",
    "results/exp2/step4_assimilation_states.npz",
    "src/cnop_solver.py", "scripts/run_step5_exp3.py",
    "results/exp3/step5_cnop_results.npz",
    "results/audit/step5_exp3_audit.json",
    "results/audit/step5_6_supplement.json",
    "data_processed/oi_operator_params.npz",
    "data_processed/tao_nominal_sites.parquet",
    "data_processed/tao_monthly_obs_and_mask.parquet",
]
FROZEN_6 = [
    "src/step6_osse.py", "src/step6_tpos_opt.py", "scripts/run_exp4_exp5.py",
    "results/exp4_exp5/step6_exp4_osse_results.npz",
    "results/exp4_exp5/step6_exp5_tpos_results.npz",
    "results/audit/step6_exp4_exp5_audit.json",
]
FROZEN_28 = FROZEN_22 + FROZEN_6

# ---------------------------------------------------------------------------
# 去工程化标签（STEP7A_REVIEWER2_AUDIT.md §4.2 精修后的期刊标准短标签）
# ---------------------------------------------------------------------------
LBL = {
    "M6": "SD-NRO (IMM-CGNS)",
    "M6B": "SD-NRO (Mode B)",
    "M5": "SD-NRO (Single-Gauss)",
    "M4": "SD-NRO (EnKF)",
    "M2": "Static 5D RO",
    "M1": "2D Linear RO",
    "M3": "1D ZC Analog",
    "E2_tau1": "5D LIM",
    "E2_tau3": "5D LIM ($\\tau_0$=3)",
    "E1": "Damped AR(1)",
    "B1": "Neutral (B1)",
    "B2": "Precond. La Niña (B2)",
    "B3": "Warm Transition (B3)",
    "H1": "Mar 1997",
    "H2": "Mar 2022",
    "H3": "Mar 2023",
    "P0": "Random",
    "P1": "Uniform Grid",
    "P2": "OI-Trace",
    "P3": "LSV-Targeted",
    "P4": "CNOP-ENSO",
    "P5a": "CNOP-Decoupling",
    "P5b": "CNOP-Adaptive",
    "S0": "Real History",
    "S1": "No TAO",
    "S2": "West Blackout",
    "S3": "East Blackout",
    "S4": "Equatorial Only",
    "S5": "Off-Equatorial Only",
    "Mode A": "Mode A",
    "Mode B": "Mode B",
    "enso": "ENSO",
    "dec": "Decoupling",
    "cvar": "CVaR$_{0.95}$",
    "Observed": "Observed",
    "GODAS": "GODAS",
}

# Okabe-Ito 色盲友好色板（跨图语义 100% 一致）
COLORS = {
    "SD-NRO (IMM-CGNS)": "#0072B2",
    "Static 5D RO": "#D55E00",
    "2D Linear RO": "#009E73",
    "5D LIM": "#CC79A7",
    "Damped AR(1)": "#7F7F7F",
    "Observed": "#000000",
    "GODAS": "#000000",
    "1D ZC Analog": "#E69F00",
    "SD-NRO (Single-Gauss)": "#56B4E9",
    "SD-NRO (EnKF)": "#E69F00",
    "SD-NRO (Mode B)": "#56B4E9",
    "CNOP-ENSO": "#D55E00",
    "CNOP-Decoupling": "#0072B2",
    "CNOP-Adaptive": "#009E73",
    "OI-Trace": "#CC79A7",
    "LSV-Targeted": "#E69F00",
    "Uniform Grid": "#56B4E9",
    "Random": "#7F7F7F",
}

# jargon lint：内部工程代号禁用正则（对全部 .tex/.csv、图内文本与图注生效）
JARGON_PATTERNS = [
    (r"\bM\d-[AB]\b", "model family code with suffix (e.g. M6-A)"),
    (r"\bM\d[AB]\b", "model family code with suffix (e.g. M6A)"),
    (r"\bM\d\b", "bare model family code (M1..M6)"),
    (r"\bTrack\s*[45][AB]\b", "track code"),
    (r"\bS\d-G\b", "gate code"),
    (r"\bP\d[a-z]?\b", "strategy code (P0..P5b)"),
    (r"\bP\d_[A-Za-z]+\b", "strategy code with suffix"),
    (r"\bE\d_tau\d+\b", "baseline code with tau suffix"),
    (r"\bE\d\b", "bare external-baseline code"),
    (r"\bS\d\b", "bare scenario code (S0..S5)"),
    (r"\bSD-NRO\s*v\d+", "internal version suffix"),
    (r"\bStep\s*[1-9]\b", "internal step reference"),
    (r"\bMC_[a-z0-9_]+", "MC scenario key"),
    (r"\bB\d_(?:enso|dec|cvar)\b", "background-objective key"),
    (r"\bH\d_(?:enso|dec)_I_(?:D|Pa)\b", "anchor key"),
    (r"\b(?:G\d|S\d-[A-Z]\d)\b", "gate id"),
    (r"\bCVaR_\{?0\.95", "raw latex cvar key"),
]
JARGON_ALLOWED = {
    # 允许出现在合法标签括号内的背景短码（Neutral (B1) 等）
    "(B1)", "(B2)", "(B3)",
}


def lint_text(text: str) -> list[tuple[str, str]]:
    """返回 [(pattern, matched片段)]；合法标签中的 (B1)/(B2)/(B3) 先行剔除。"""
    t = text
    for allow in JARGON_ALLOWED:
        t = t.replace(allow, "")
    hits = []
    for pat, why in JARGON_PATTERNS:
        for m in re.finditer(pat, t):
            hits.append((pat, m.group(0)))
    return hits


# ---------------------------------------------------------------------------
# SHA256 / 冻结校验
# ---------------------------------------------------------------------------
def sha256_file(rel: str) -> str:
    h = hashlib.sha256()
    with open(ROOT / rel, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _present_frozen() -> list[str]:
    return [rel for rel in FROZEN_28 if (ROOT / rel).exists()]


def frozen_snapshot() -> dict:
    return {rel: sha256_file(rel) for rel in _present_frozen()}


def frozen_check(before: dict) -> tuple[bool, list]:
    after = frozen_snapshot()
    mismatch = [rel for rel in before if before.get(rel) != after.get(rel)]
    return len(mismatch) == 0, mismatch


# ---------------------------------------------------------------------------
# 数字台账（registry）：每个对外数值登记 来源键路径 + 小数位 + 单位换算
# ---------------------------------------------------------------------------
class Registry:
    """数字台账。所有图表/表格/MANUSCRIPT_NUMBERS 引用的数值必须经此登记。

    source 形如：
      json:results/audit/step5_exp3_audit.json#core_matrix.B1_enso.J_I
      npz:results/exp3/step5_cnop_results.npz#B1_enso_I__best_vec
      parquet:data_processed/tao_nominal_sites.parquet#...
      calc:<说明>   （仅允许对冻结数值做加法/单位换算等初等运算，须在 note 给出公式）
    """

    def __init__(self):
        self.entries = []
        self._cache = {}

    def reg(self, id_, section, value, unit, decimals, source, note="",
            convert=1.0, anchor=True):
        v = float(value)
        self.entries.append({
            "id": id_, "section": section, "value": v, "unit": unit,
            "decimals": int(decimals), "source": source, "note": note,
            "convert": float(convert), "anchor": bool(anchor),
            "display": round(v * float(convert), int(decimals)),
        })
        return v

    def fmt(self, id_) -> str:
        e = self.get(id_)
        return f"{e['display']:.{e['decimals']}f}"

    def get(self, id_) -> dict:
        for e in self.entries:
            if e["id"] == id_:
                return e
        raise KeyError(f"registry id not found: {id_}")

    # -- 来源回读（G2 用） ------------------------------------------------
    def _read_source(self, source: str):
        if source in self._cache:
            return self._cache[source]
        kind, _, rest = source.partition(":")
        if kind == "json":
            path, _, keypath = rest.partition("#")
            obj = json.loads((ROOT / path).read_text(encoding="utf-8"))
            obj = _resolve_keypath(obj, keypath)
            val = obj
        elif kind == "npz":
            path, _, key = rest.partition("#")
            z = np.load(ROOT / path, allow_pickle=True)
            m = re.match(r"^([A-Za-z0-9_]+)\[(\d+)\]$", key)
            if m:
                val = np.asarray(z[m.group(1)])[int(m.group(2))]
            else:
                val = z[key]
                if hasattr(val, "item") and val.ndim == 0:
                    val = val.item()
        elif kind == "parquet":
            val = float("nan")  # parquet 锚点走 calc 通道
        elif kind == "calc":
            val = None
        else:
            raise ValueError(f"bad source: {source}")
        self._cache[source] = val
        return val

    def verify_against_sources(self) -> tuple[int, list]:
        """G2：逐条回读冻结来源，按登记小数位比对 display 值，最大误差必须为 0。"""
        n_ok, bad = 0, []
        for e in self.entries:
            if e["source"].startswith("calc:") or e["source"].startswith("parquet:"):
                continue
            src = self._read_source(e["source"])
            if isinstance(src, np.ndarray):
                src = float(np.asarray(src).ravel()[0]) if src.size == 1 else float("nan")
            if src is None:
                continue
            want = round(float(src) * e["convert"], e["decimals"])
            got = round(e["value"] * e["convert"], e["decimals"])
            if want == got:
                n_ok += 1
            else:
                bad.append({"id": e["id"], "source": e["source"],
                            "want": want, "got": got})
        return n_ok, bad


def _resolve_keypath(obj, keypath: str):
    """按 '.' 分割并解析键路径；支持 JSON 键内含 '.' 的情形（渐进拼接尝试）。"""
    parts = keypath.split(".")
    i = 0
    while i < len(parts):
        if isinstance(obj, list):
            obj = obj[int(parts[i])]
            i += 1
            continue
        # 尝试 1..3 段拼接（键名本身含 '.'，如 strong_mW_ge0.5）
        matched = False
        for span in (3, 2, 1):
            if i + span > len(parts):
                continue
            cand = ".".join(parts[i:i + span])
            if isinstance(obj, dict) and cand in obj:
                obj = obj[cand]
                i += span
                matched = True
                break
        if not matched:
            raise KeyError(f"keypath '{keypath}' failed at part '{parts[i]}'")
    return obj


REG = Registry()


def load_json(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# 冻结数据装载（全部只读）
# ---------------------------------------------------------------------------
class Assets:
    pass


def load_assets() -> Assets:
    sys.path.insert(0, str(ROOT / "src"))
    import step3_metrics as M3  # 冻结模块，只读装载真值序列

    A = Assets()
    A.au3 = load_json("results/audit/step3_exp1_audit.json")
    A.au4 = load_json("results/audit/step4_exp2_audit.json")
    A.au5 = load_json("results/audit/step5_exp3_audit.json")
    A.au56 = load_json("results/audit/step5_6_supplement.json")
    A.au6 = load_json("results/audit/step6_exp4_exp5_audit.json")
    A.au7a = load_json("results/audit/step7a_reviewer2_audit.json")
    A.P = np.load(MODELS / "step3_fitted_params.npz", allow_pickle=False)
    A.z5 = np.load(EXP3 / "step5_cnop_results.npz", allow_pickle=True)
    A.z4 = np.load(EXP2 / "step4_assimilation_states.npz", allow_pickle=False)
    A.hind = np.load(EXP2 / "step4_hindcast_summaries.npz", allow_pickle=False)
    A.z4a = np.load(EXP45 / "step6_exp4_osse_results.npz", allow_pickle=True)
    A.z4b = np.load(EXP45 / "step6_exp5_tpos_results.npz", allow_pickle=True)

    import sd_nro as _S
    _m = pd.read_parquet(DATA_PROC / "monthly_state_causal.parquet")
    _m["time"] = pd.to_datetime(_m["time"])
    _m = _m.sort_values("time").reset_index(drop=True)
    _hw_full = _m[(_m["time"] >= "1980-01-01") & (_m["time"] <= "2026-02-28")]["h_W_anom_causal_scaled"].to_numpy(np.float64)
    _mW_full = _S.compute_mW_causal(_hw_full, tau_m=6.0)
    _w = _m[(_m["time"] >= "1985-01-01") & (_m["time"] <= "2026-02-28")].reset_index(drop=True)
    _cols = ["T_E_anom_causal_scaled", "T_C_anom_causal_scaled", "h_E_anom_causal_scaled",
             "h_W_anom_causal_scaled", "tau_x_anom_causal_scaled"]
    A.dates = pd.DatetimeIndex(_w["time"])
    A.A = _w[_cols].to_numpy(np.float64)                 # [T_E,T_C,h_E,h_W,tau_x] 内部单位
    A.mW = np.asarray(_mW_full[60:], dtype=np.float64)   # 因果记忆态真值（60月预热，零泄漏）
    A.sites = pd.read_parquet(DATA_PROC / "tao_nominal_sites.parquet")

    # 2020-2024 在线率（来自冻结审计 sites.region_report.online_rate_2020_2024.per_site）
    A.online_rate = A.au6["sites"]["region_report"]["online_rate_2020_2024"]["per_site"]
    return A


# ---------------------------------------------------------------------------
# 表格写出（csv + booktabs tex）
# ---------------------------------------------------------------------------
def _tex_escape(s: str) -> str:
    return (str(s).replace("\\", r"\textbackslash{}").replace("&", r"\&")
            .replace("%", r"\%").replace("_", r"\_").replace("#", r"\#"))


def _tex_sanitize(s: str) -> str:
    """Make a table cell or caption 100% pdflatex-safe while preserving inline $...$ math."""
    text = str(s)
    parts = text.split("$")
    out = []
    for idx, seg in enumerate(parts):
        if idx % 2 == 1:
            # inside math mode: fix common bare multi-char subscripts like J_IP -> J_{IP}
            seg = seg.replace("J_IP", "J_{IP}")
            out.append("$" + seg + "$")
        else:
            seg = seg.replace("%", r"\%")
            seg = seg.replace("&", r"\&")
            seg = seg.replace("#", r"\#")
            seg = seg.replace("_", r"\_")
            seg = seg.replace(">=", r"$\ge$")
            seg = seg.replace("<=", r"$\le$")
            seg = seg.replace("<", r"$<$")
            seg = seg.replace(">", r"$>$")
            seg = seg.replace("—", "---")
            seg = seg.replace("–", "--")
            seg = seg.replace("°", r"$^\circ$")
            seg = seg.replace("ñ", r"\~{n}")
            seg = seg.replace("Ñ", r"\~{N}")
            seg = seg.replace("−", "$-$")
            out.append(seg)
    return "".join(out)


def write_table(stem: Path, header: list, rows: list, caption: str, label: str,
                colspec: str | None = None, tex_header: list | None = None):
    """写出 stem.csv 与 stem.tex（booktabs 规范，含表注，pdflatex 零报错）。"""
    import csv as _csv
    stem.parent.mkdir(parents=True, exist_ok=True)
    with open(stem.with_suffix(".csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = _csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    th = tex_header if tex_header is not None else header
    ncol = len(th)
    cs = colspec or ("l" * ncol)
    assert len(cs) == ncol, f"colspec len {len(cs)} != ncol {ncol} in {stem.name}"
    for ri, r in enumerate(rows):
        assert len(r) == ncol, f"row {ri} len {len(r)} != ncol {ncol} in {stem.name}"
    tex = []
    tex.append(r"\begin{table}[htbp]")
    tex.append(r"\centering")
    tex.append(r"\begin{tabular}{" + cs + "}")
    tex.append(r"\toprule")
    tex.append(" & ".join(_tex_sanitize(x) for x in th) + r" \\")
    tex.append(r"\midrule")
    for r in rows:
        tex.append(" & ".join(_tex_sanitize(x) for x in r) + r" \\")
    tex.append(r"\bottomrule")
    tex.append(r"\end{tabular}")
    tex.append(r"\caption{" + _tex_sanitize(caption) + "}")
    tex.append(r"\label{" + label + "}")
    tex.append(r"\end{table}")
    stem.with_suffix(".tex").write_text("\n".join(tex) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# 图片保存（PDF 矢量 + 300 DPI PNG）与图完整性
# ---------------------------------------------------------------------------
FIG_WARNINGS = []


def prune_outside_ticks(fig):
    """删除超出坐标范围的自动刻度（AutoLocator 会生成边界外一档刻度，导致标签悬空/压面板）。"""
    for ax in fig.get_axes():
        try:
            for getlim, getticks, settick in (
                (ax.get_xlim, ax.get_xticks, ax.set_xticks),
                (ax.get_ylim, ax.get_yticks, ax.set_yticks),
            ):
                lo, hi = getlim()
                lo, hi = min(lo, hi), max(lo, hi)
                ticks = list(getticks())
                keep = [v for v in ticks if lo - 1e-9 <= float(v) <= hi + 1e-9]
                if len(keep) != len(ticks):
                    settick(keep)
        except Exception:
            continue


def save_fig(fig, stem: Path, dpi: int = 300):
    import matplotlib
    prune_outside_ticks(fig)
    stem.parent.mkdir(parents=True, exist_ok=True)
    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        fig.savefig(stem.with_suffix(".pdf"), format="pdf", dpi=dpi,
                    bbox_inches=None)  # constrained_layout 管边距，禁 bbox 裁切
        fig.savefig(stem.with_suffix(".png"), format="png", dpi=dpi,
                    bbox_inches=None)
        matplotlib.pyplot.close(fig)
    for w in wlist:
        msg = str(w.message)
        if re.search(r"NaN|nan|no data|empty|clip|tight_layout|Glyph",
                     msg) and "constrained_layout" not in msg:
            FIG_WARNINGS.append(f"{stem.name}: {msg}")


def png_dpi(path: Path) -> float:
    from PIL import Image
    with Image.open(path) as im:
        return float(im.info.get("dpi", (0, 0))[0])

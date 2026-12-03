# -*- coding: utf-8 -*-
"""Step 7B 出版级主图（6 张）与 SI 附图（4 张）。

视觉规范：双栏 180 mm 宽；DejaVu Sans；轴标题 9 pt、刻度/图例 8 pt、
子图标签 (a)(b)(c)(d) 左上粗体 10 pt；top/right spine off（热图/地图除外）；
网格 #CCCCCC 细虚线 alpha=0.5；constrained_layout=True；Okabe-Ito 色板。
"""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import gaussian_kde

from step7b_common import (COLORS, LBL, REG, SIFIGDIR, FIGDIR, save_fig)

MM = 1 / 25.4
W = 180 * MM  # 双栏主图统一宽度 180 mm


def _style_ax(ax, grid_axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, axis=grid_axis, color="#CCCCCC", linestyle="--", linewidth=0.5, alpha=0.5)


def _style_all(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def _panel(ax, letter, dy=1.04, leg=None):
    if leg is not None and getattr(leg, "_wb_outside", False):
        dy = max(dy, getattr(leg, "_wb_dy", dy))
    ax.text(0.005, dy, f"({letter})", transform=ax.transAxes,
            fontsize=9, fontweight="bold", va="bottom", ha="left",
            clip_on=False, zorder=10)


# ---------------------------------------------------------------------------
# 图例/注释自动落位：按数据墨迹最少的位置放置，避免压曲线
# ---------------------------------------------------------------------------
def _ensure_canvas(fig):
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    if not hasattr(fig.canvas, "get_renderer"):
        fig.set_canvas(FigureCanvasAgg(fig))


def _ink_mask(ax):
    """返回 (mask, (x0, y0, x1, y1))；mask 行序自上而下。"""
    fig = ax.figure
    _ensure_canvas(fig)
    fig.canvas.draw()
    buf = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].astype(int)
    H, W = buf.shape[:2]
    ab = ax.get_window_extent()
    x0, x1 = int(round(ab.x0)), int(round(ab.x1))
    y0, y1 = int(round(ab.y0)), int(round(ab.y1))
    x0c, x1c = max(0, x0), min(W, x1)
    y0c, y1c = max(0, y0), min(H, y1)
    sub = buf[H - y1c:H - y0c, x0c:x1c]
    r, g, b = sub[:, :, 0], sub[:, :, 1], sub[:, :, 2]
    bg = ((r > 235) & (g > 235) & (b > 235)) | ((r > 226) & (g > 226) & (b > 238))
    return ~bg, (x0c, y0c, x1c, y1c)


def _ink_score(mask_pack, bb):
    mask, (x0, y0, x1, y1) = mask_pack
    col0, col1 = int(round(bb.x0 - x0)), int(round(bb.x1 - x0))
    row0, row1 = int(round(y1 - bb.y1)), int(round(y1 - bb.y0))
    col0, col1 = max(0, col0), min(mask.shape[1], col1)
    row0, row1 = max(0, row0), min(mask.shape[0], row1)
    if col1 <= col0 or row1 <= row0:
        return 1.0
    return float(mask[row0:row1, col0:col1].mean())


def _data_vertices(ax, densify_px=3.0):
    """收集会与文字竞争空间的真实数据几何顶点（显示坐标）。

    与前两轮使用的 _ink_mask/_ink_score 不同：这里不看「墨迹密度」。
    曲线墨迹天然稀疏（一维线条在二维框内的覆盖率通常 <1%），用密度打分
    会把「图例压在曲线上」判成「空位」。改为直接数顶点命中，判据与
    scripts/step7b_qa_occlusion.py 一致，避免生成与验收两套标准打架。

    只收数据：线（逐段加密采样）、柱/块顶点、散点与集合偏移。
    不收半透明底色块（fill_between），因为在其上放白底文字是允许的。
    """
    from matplotlib.collections import PathCollection
    pts = []
    for ln in ax.lines:
        if not ln.get_visible():
            continue
        xy = np.asarray(ln.get_xydata(), float)
        if xy.size == 0:
            continue
        d = ln.get_transform().transform(xy)
        segs = []
        for p, q in zip(d[:-1], d[1:]):
            n = int(max(2, np.ceil(np.hypot(*(q - p)) / densify_px)))
            t = np.linspace(0.0, 1.0, n)[:, None]
            segs.append(p + t * (q - p))
        pts.append(np.vstack(segs) if segs else d.reshape(-1, 2))
    for p in ax.patches:
        if not p.get_visible():
            continue
        v = p.get_patch_transform().transform(p.get_path().vertices)
        pts.append(p.get_transform().transform(v))
    for c in ax.collections:
        if isinstance(c, PathCollection) and c.get_visible():
            off = c.get_offsets()
            if off is not None and len(off):
                tr = getattr(c, "get_offset_transform", c.get_transform)()
                pts.append(tr.transform(np.asarray(off, float)))
    if not pts:
        return np.empty((0, 2))
    v = np.vstack(pts)
    ab = ax.get_window_extent()
    m = ((v[:, 0] >= ab.x0 - 2) & (v[:, 0] <= ab.x1 + 2) &
         (v[:, 1] >= ab.y0 - 2) & (v[:, 1] <= ab.y1 + 2))
    return v[m]


def _cover(pts, bb, pad=1.0):
    """落在 bb（四边内缩 pad）内的数据顶点数。"""
    if len(pts) == 0:
        return 0
    x0, y0 = bb.x0 + pad, bb.y0 + pad
    x1, y1 = bb.x1 - pad, bb.y1 - pad
    if x1 <= x0 or y1 <= y0:
        return 0
    m = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
    return int(m.sum())


def _smart_legend(ax, handles=None, labels=None, ncol=1, fontsize=6.2,
                  pad_frac=0.014, allow_outside=True, outside_ncol=None,
                  title=None, handlelength=1.9, labelspacing=0.32,
                  outside_pad=0.018, threshold=0.012, forbid=()):
    """放置图例：先保证不压数据顶点，其次才看墨迹；必要时移到轴外上方。

    返回 (legend, outside)。
    """
    from matplotlib.transforms import Bbox

    kw = dict(fontsize=fontsize, frameon=True, facecolor="white", edgecolor="0.85",
              framealpha=1.0, borderpad=0.30, handlelength=handlelength,
              labelspacing=labelspacing, handletextpad=0.45,
              borderaxespad=0.15)
    if title:
        kw["title"] = title
        kw["title_fontsize"] = fontsize
    args = () if handles is None else (handles, labels)
    fig = ax.figure
    _ensure_canvas(fig)
    leg = ax.legend(*args, loc="upper left", ncol=ncol, **kw)
    fig.canvas.draw()
    bb = leg.get_window_extent()
    w, h = bb.width, bb.height
    leg.remove()

    verts = _data_vertices(ax)
    mask = _ink_mask(ax)
    ab = ax.get_window_extent()
    pad = pad_frac * min(ab.width, ab.height)
    cands = {
        "upper left": (ab.x0 + pad, ab.y1 - pad - h),
        "upper right": (ab.x1 - pad - w, ab.y1 - pad - h),
        "lower left": (ab.x0 + pad, ab.y0 + pad),
        "lower right": (ab.x1 - pad - w, ab.y0 + pad),
        "upper center": (ab.x0 + (ab.width - w) / 2, ab.y1 - pad - h),
        "lower center": (ab.x0 + (ab.width - w) / 2, ab.y0 + pad),
        "center right": (ab.x1 - pad - w, ab.y0 + (ab.height - h) / 2),
        "center left": (ab.x0 + pad, ab.y0 + (ab.height - h) / 2),
    }
    scored = []
    for name, (cx, cy) in cands.items():
        if name in forbid:
            continue
        rb = Bbox.from_bounds(cx, cy, w, h)
        if rb.x0 < ab.x0 - 1 or rb.x1 > ab.x1 + 1 or rb.y0 < ab.y0 - 1 or rb.y1 > ab.y1 + 1:
            continue
        scored.append((_cover(verts, rb), _ink_score(mask, rb), name))
    scored.sort()
    if scored and scored[0][0] == 0 and scored[0][1] <= threshold:
        leg = ax.legend(*args, loc=scored[0][2], ncol=ncol, **kw)
        leg.set_zorder(30)
        return leg, False
    if not allow_outside:
        pick = scored[0][2] if scored else "upper right"
        leg = ax.legend(*args, loc=pick, ncol=ncol, **kw)
        leg.set_zorder(30)
        return leg, False
    nc = outside_ncol or ncol
    # 轴外一律用「下边居中」锚点：左对齐会让宽图例越出插图左边界
    leg = ax.legend(*args, loc="lower center", bbox_to_anchor=(0.5, 1.0 + outside_pad),
                    ncol=nc, **kw)
    leg.set_zorder(30)
    leg._wb_outside = True
    leg._wb_dy = 1.0 + outside_pad + h / ab.height + 0.035
    return leg, True


def _smart_text(ax, s, fontsize=6.2, box=True, pad_frac=0.018,
                ec="0.6", threshold=999.0, forbid=(), **textkw):
    """把注释放到不压任何数据顶点的位置；全部占满时移到轴外下方。

    返回 text 对象。轴外回退会打 _wb_outside 标记，供调用方调整版面。
    """
    from matplotlib.transforms import Bbox

    bbox = (dict(boxstyle="round,pad=0.25", fc="white", ec=ec, alpha=0.98)
            if box else None)
    fig = ax.figure
    _ensure_canvas(fig)
    probe = ax.text(0.5, 0.5, s, fontsize=fontsize, ha="left", va="top",
                    bbox=bbox, transform=ax.transAxes, **textkw)
    fig.canvas.draw()
    bb = probe.get_window_extent()
    w, h = bb.width, bb.height
    probe.remove()

    verts = _data_vertices(ax)
    mask = _ink_mask(ax)
    ab = ax.get_window_extent()
    pad = pad_frac * min(ab.width, ab.height)
    spots = []
    for key, ha, va in (("ul", "left", "top"), ("ur", "right", "top"),
                        ("ll", "left", "bottom"), ("lr", "right", "bottom"),
                        ("uc", "center", "top"), ("lc", "center", "bottom")):
        if key in forbid:
            continue
        cx = {"left": ab.x0 + pad, "right": ab.x1 - pad,
              "center": ab.x0 + ab.width / 2}[ha]
        cy = ab.y1 - pad if va == "top" else ab.y0 + pad
        spots.append((key, ha, va, cx, cy))
    best = None
    for key, ha, va, cx, cy in spots:
        x0 = {"left": cx, "right": cx - w, "center": cx - w / 2}[ha]
        y0 = cy - h if va == "top" else cy
        rb = Bbox.from_bounds(x0, y0, w, h)
        if rb.x0 < ab.x0 - 1 or rb.x1 > ab.x1 + 1 or rb.y0 < ab.y0 - 1 or rb.y1 > ab.y1 + 1:
            continue
        sc = (_cover(verts, rb), _ink_score(mask, rb))
        if best is None or sc < best[0]:
            best = (sc, ha, va, x0, y0)
    if best is not None and best[0][0] == 0:
        _, ha, va, x0, y0 = best
        fx = (x0 - ab.x0) / ab.width if ha == "left" else \
            (x0 + w - ab.x0) / ab.width if ha == "right" else (x0 + w / 2 - ab.x0) / ab.width
        # va="top" 的锚点框的上边（y0+h），va="bottom" 锚点框的下边（y0）
        fy = (y0 + h - ab.y0) / ab.height if va == "top" else (y0 - ab.y0) / ab.height
        return ax.text(fx, fy, s, fontsize=fontsize, ha=ha, va=va,
                       bbox=bbox, transform=ax.transAxes, **textkw)
    # 轴下回退：不压任何数据，代价是占一点下边距
    t = ax.text(0.5, -0.30, s, fontsize=fontsize, ha="center", va="top",
                bbox=bbox, transform=ax.transAxes, **textkw)
    t._wb_outside = True
    return t



def _c(ax, key):
    return COLORS[key]


def _pareto_key(sk: str) -> str:
    return {"P0": "P0_Random", "P1": "P1_Uniform_Grid", "P2": "P2_Trace_OI",
            "P3": "P3_LSV_Targeted", "P4": "P4_CNOP_ENSO",
            "P5a": "P5a_CNOP_Dec_pure", "P5b": "P5b_CNOP_Adaptive_Switch"}[sk]


STRAT7 = [("P0", "Random", "#7F7F7F"), ("P1", "Uniform Grid", "#56B4E9"),
          ("P2", "OI-Trace", "#CC79A7"), ("P3", "LSV-Targeted", "#E69F00"),
          ("P4", "CNOP-ENSO", "#D55E00"), ("P5a", "CNOP-Decoupling", "#0072B2"),
          ("P5b", "CNOP-Adaptive", "#009E73")]

BGS = [("B1", "Neutral (B1)"), ("B2", "Precond. La Niña (B2)"),
       ("B3", "Warm Transition (B3)")]
OBJS = [("enso", "ENSO"), ("dec", "Decoupling"), ("cvar", "CVaR$_{0.95}$")]
BG_COLOR = {"B1": "#0072B2", "B2": "#D55E00", "B3": "#009E73"}


# ===========================================================================
# Fig 1 — 观测约束下的机制筛选与 10,000 年气候分布
# ===========================================================================
def fig1(A):
    au3 = A.au3
    exp1 = au3["exp1"]
    fig = plt.figure(figsize=(W, 150 * MM), constrained_layout=True)
    _g = fig.add_gridspec(2, 2, hspace=0.14, wspace=0.14)
    axa = fig.add_subplot(_g[0, 0])
    axb = fig.add_subplot(_g[0, 1])
    axc = fig.add_subplot(_g[1, 0])

    # ---------------- (a) 观测 T_E 边际概率密度 + 冻结矩/散度内嵌表 ----------------
    m = (A.dates >= "1985-01-01")
    te_obs = A.A[m, 0]  # 内部单位 = K
    kde = gaussian_kde(te_obs)
    xs = np.linspace(-3.2, 3.2, 400)
    axa.plot(xs, kde(xs), color=_c(axa, "Observed"), lw=1.4, label="Observed")
    axa.fill_between(xs, 0, kde(xs), color="0.85", alpha=0.6, zorder=0)
    axa.set_xlabel("T$_E$ (K)")
    axa.set_ylabel("Probability density (K$^{-1}$)")
    axa.set_ylim(0, float(kde(xs).max()) * 1.62)
    _style_ax(axa)
    lines = ["model           skew    KL(1D)"]
    for key, name in (("M6-A", "SD-NRO"), ("M2", "Static5DRO"),
                      ("M1", "2DLinearRO"), ("M3", "1DZCAnalog")):
        e = exp1[key]
        lines.append(f"{name:<15s} {e['TE_skew']:+.3f}  {e['TE_kl_1d']:.3f}")
    REG.reg("fig1_M3_TE_ratio", "Fig 1", au3["self_audit_gates"]["G4"]["M3_TE_ratio"],
            "dimensionless", 3,
            "json:results/audit/step3_exp1_audit.json#self_audit_gates.G4.M3_TE_ratio",
            "1D ZC Analog 10,000-yr Exp 1 T_E 振幅比权威上限 (0.609)")
    lines += [f"1D ZC analog: amplitude ratio capped at {REG.fmt('fig1_M3_TE_ratio')}",
              "(frozen structural limit of the analog)"]
    axa.text(0.035, 0.975, "\n".join(lines), transform=axa.transAxes, fontsize=5.9,
             va="top", ha="left", family="monospace", linespacing=1.05,
             bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="0.6", alpha=0.96))
    _panel(axa, "a")

    # ---------------- (b) 多指标柱状对比 ----------------
    models = [("OBS", "Observed"), ("M1", "2D Linear RO"), ("M2", "Static 5D RO"),
              ("M3", "1D ZC Analog"), ("M6-A", "SD-NRO (IMM-CGNS)")]
    inds = [("multi_year_lanina_rate_TE", "Multi-year\nLa Niña rate"),
            ("triple_dip_rate_TE", "Triple-dip\nrate"),
            ("joint_sw2", "Joint distance\nSW$_2$")]
    xpos = np.arange(len(inds))
    wbar = 0.16
    for i, (key, name) in enumerate(models):
        vals = []
        for metric, _ in inds:
            v = exp1[key][metric]
            vals.append(0.0 if v is None else float(v))
        axb.bar(xpos + (i - 2) * wbar, vals, width=wbar * 0.92,
                color="0.35" if name == "Observed" else _c(axb, name),
                label=name)
    for j, (metric, _) in enumerate(inds):
        axb.plot([j - 2.5 * wbar, j + 2.5 * wbar], [exp1["OBS"][metric]] * 2,
                 color="0.25", lw=0.9, ls="--", zorder=4)
    axb.set_xticks(xpos)
    axb.set_xticklabels([lbl for _, lbl in inds], fontsize=7.5)
    axb.set_ylabel("Rate / distance (dimensionless)")
    _lg_b, _ = _smart_legend(axb, fontsize=6.4, ncol=1, outside_ncol=2)
    _style_ax(axb)
    _panel(axb, "b", leg=_lg_b)

    # ---------------- (c) 条件解耦指数 + 2023/24 SOI 归因（单轴 + 自由区内嵌条） ----------------
    keys = [("OBS", "Observed"), ("M2", "Static 5D RO"), ("M6-A", "SD-NRO (IMM-CGNS)")]
    vals = [exp1[k]["delta_cond_Idec"] for k, _ in keys]
    for (k, nm), v in zip(keys, vals):
        REG.reg(f"fig1c_dIdec_{k}", "Fig 1c", v, "dimensionless", 3,
                f"json:results/audit/step3_exp1_audit.json#exp1.{k}.delta_cond_Idec",
                f"条件解耦指数 ΔI_dec：{nm}")
    bars = axc.bar([n for _, n in keys], vals,
                   color=["0.35", _c(axc, "Static 5D RO"), _c(axc, "SD-NRO (IMM-CGNS)")],
                   width=0.55)
    for b, v in zip(bars, vals):
        axc.text(b.get_x() + b.get_width() / 2, v + (0.012 if v >= 0 else -0.032),
                 f"{v:+.3f}", ha="center", fontsize=7)
    axc.axhline(0, color="k", lw=0.7)
    axc.set_ylabel("$\\Delta I_{\\mathrm{dec}}$ (dimensionless)")
    axc.set_ylim(-0.30, 0.26)
    axc.set_xlim(-0.65, 2.65)
    axc.set_xticks([0, 1, 2])
    axc.set_xticklabels(["Observed", "Static\n5D RO", "SD-NRO"], fontsize=7)
    _style_ax(axc)
    soi = au3["soi_attribution"]
    REG.reg("fig1c_soi_wind", "Fig 1c", soi["share_wind"], "dimensionless", 4,
            "json:results/audit/step3_exp1_audit.json#soi_attribution.share_wind",
            "2023/24 SOI 归因：Internal Wind Stress 份额")
    REG.reg("fig1c_soi_bg", "Fig 1c", soi["share_bg_warming"], "dimensionless", 4,
            "json:results/audit/step3_exp1_audit.json#soi_attribution.share_bg_warming",
            "2023/24 SOI 归因：Warm-Pool Warming 份额")
    REG.reg("fig1c_soi_res", "Fig 1c", soi["share_residual"], "dimensionless", 4,
            "json:results/audit/step3_exp1_audit.json#soi_attribution.share_residual",
            "2023/24 SOI 归因：Residual 份额")
    inset = axc.inset_axes([0.575, 0.655, 0.41, 0.30])
    parts = [soi["share_wind"], soi["share_bg_warming"], soi["share_residual"]]
    cols = ["#0072B2", "#E69F00", "0.6"]
    bottom = 0.0
    for v, cc in zip(parts, cols):
        inset.bar([0], [v], bottom=bottom, width=0.46, color=cc)
        bottom += v
    inset.axhline(0, color="k", lw=0.5)
    inset.set_xlim(-0.42, 1.55)
    inset.set_ylim(0, 1.02)
    inset.set_xticks([])
    inset.set_yticks([])
    _lab = ((f"{parts[0]*100:.1f}% wind", "#0072B2", 0.22),
            (f"{parts[1]*100:+.1f}% warm pool", "#B07A00", 0.50),
            (f"{parts[2]*100:.1f}% residual", "0.35", 0.80))
    for txt, col, yy in _lab:
        inset.text(0.52, yy, txt, fontsize=4.9, va="center", color=col)
    inset.set_title("2023/24 SOI attribution", fontsize=5.6, pad=1.5)
    _panel(axc, "c")

    # ---------------- (d) 嵌套通道 5D-NLL 逐项增益 + m_W^crit 轮廓似然 ----------------
    import re
    note = [n for n in au3["audit_notes"] if "增益归因" in n][0]
    m2_nll = float(re.search(r"M2\s+([0-9.]+)", note).group(1))
    eta_nll = float(re.search(r"仅\+eta_alpha\s+([0-9.]+)", note).group(1))
    mud_nll = float(re.search(r"仅\+mu_dec\s+([0-9.]+)", note).group(1))
    dphi_nll = float(re.search(r"仅\+delta_phi\s+([0-9.]+)", note).group(1))
    full_nll = float(re.search(r"全\s*M6\s+([0-9.]+)", note).group(1))
    gains = [0.0, m2_nll - eta_nll, m2_nll - mud_nll, m2_nll - dphi_nll,
             m2_nll - full_nll]
    REG.reg("fig1d_nll_M2", "Fig 1d", m2_nll, "nats", 2,
            "calc:step3_exp1_audit.json audit_notes 增益归因注记（逐字解析）",
            "嵌套增益基线：Static 5D RO 5D-NLL = 515.88（审计注记逐字解析）")
    for nm, v in (("eta", gains[1]), ("mud", gains[2]), ("dphi", gains[3]), ("full", gains[4])):
        REG.reg(f"fig1d_gain_{nm}", "Fig 1d", v, "nats", 2,
                "calc:step3_exp1_audit.json audit_notes 增益归因注记",
                f"基线 {m2_nll:.2f} − 通道 NLL = {v:.2f} nats")
    labels = ["base", "$\\eta\\alpha$", "$\\mu_{dec}$",
              "$\\Delta\\phi$", "full"]
    gsd = _g[1, 1].subgridspec(1, 2, width_ratios=[1.5, 1.0], wspace=0.04)
    axg = fig.add_subplot(gsd[0])
    axp = fig.add_subplot(gsd[1])
    axg.bar(range(5), gains, color=["0.55", "#0072B2", "#0072B2", "#BBBBBB", "#D55E00"],
            width=0.6)
    for i, v in enumerate(gains):
        axg.text(i, v + 0.25, f"{v:.2f}", ha="center", fontsize=7.5)
    axg.set_xticks(range(5))
    axg.set_xticklabels(labels, fontsize=6.5, rotation=90)
    axg.set_ylabel("5D-NLL gain vs Static 5D RO (nats)")
    axg.set_ylim(0, 15.5)
    _style_ax(axg)

    prof = au3["stage2"]["M6A"]["profile"]
    pw = [p["mW_crit"] for p in prof]
    pn = [p["nll_profile"] for p in prof]
    REG.reg("fig1d_profile_range", "Fig 1d", au3["stage2"]["M6A"]["profile_range"],
            "nats", 2, "json:results/audit/step3_exp1_audit.json#stage2.M6A.profile_range",
            "m$_W^{\\mathrm{crit}}$ 轮廓似然极差（阈值弱辨识证据）")
    axp.plot(pw, pn, "o-", color="k", lw=1.0, ms=2.5)
    axp.set_xlabel("m$_W^{\\mathrm{crit}}$", fontsize=7.0, labelpad=1)
    axp.set_ylabel("Profile 5D-NLL", fontsize=7.0, labelpad=1)
    axp.tick_params(labelsize=6.0)
    axp.set_title("weakly identified\nthreshold", fontsize=6.5, pad=2, loc="right")
    _style_ax(axp)
    _panel(axg, "d")

    save_fig(fig, FIGDIR / "fig1_climatology_and_mechanism")
    return fig


# ===========================================================================
# Fig 2 — 严格因果同化与 1995–2026 历史回报基准
# ===========================================================================
def fig2(A):
    au7a = A.au7a
    ta = au7a["taskA"]
    ms = ta["metrics_all_systems"]
    fig, axes = plt.subplots(2, 2, figsize=(W, 155 * MM), constrained_layout=True)
    axa, axb, axc, axd = axes.ravel()

    # ---------------- (a) 因果同化重构 h_W / m_W ----------------
    dates = A.dates
    sel = (dates >= "1995-01-01") & (dates <= "2026-02-01")
    mean6, cov6 = A.z4["mean_M6"], A.z4["cov_M6"]
    sd6 = np.sqrt(np.maximum(np.einsum("tii->ti", cov6), 0.0))
    hw_mu, hw_sd = mean6[sel, 3] * 10.0, sd6[sel, 3] * 10.0      # 1 unit = 10 m
    mw_mu, mw_sd = mean6[sel, 5] * 10.0, sd6[sel, 5] * 10.0
    hw_obs = A.A[sel, 3] * 10.0
    mw_obs = A.mW[sel] * 10.0
    d = dates[sel]
    axa.fill_between(d, hw_mu - 1.96 * hw_sd, hw_mu + 1.96 * hw_sd,
                     color="#0072B2", alpha=0.18, lw=0)
    axa.plot(d, hw_obs, color="k", lw=1.1, label="GODAS h$_W$")
    axa.plot(d, hw_mu, color="#0072B2", lw=1.0, label="SD-NRO h$_W$")
    axa.fill_between(d, mw_mu - 1.96 * mw_sd, mw_mu + 1.96 * mw_sd,
                     color="#CC79A7", alpha=0.15, lw=0)
    axa.plot(d, mw_obs, color="k", lw=1.1, ls=":", label="GODAS m$_W$")
    axa.plot(d, mw_mu, color="#CC79A7", lw=1.0, ls="--", label="SD-NRO m$_W$")
    axa.axvspan(pd.Timestamp("2020-01-01"), pd.Timestamp("2024-12-01"),
                color="#D55E00", alpha=0.10, lw=0)
    axa.text(pd.Timestamp("2022-03-01"), -38.5, "degraded 2020–24",
             fontsize=6.0, color="#D55E00", va="bottom", ha="center")
    import matplotlib.dates as _mdates
    axa.xaxis.set_major_locator(_mdates.YearLocator(5))
    axa.xaxis.set_major_formatter(_mdates.DateFormatter("%Y"))
    axa.tick_params(axis="x", labelsize=7)
    REG.reg("fig2a_bias_hW_2020_24_m", "Fig 2a",
            A.au6["track4a"]["results"]["scenarios"]["S0_real_hist"]["M6"]["reconstruction"]["severe_degraded_2020_2024"]["h_W"]["bias"],
            "m", 2,
            "json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.S0_real_hist.M6.reconstruction.severe_degraded_2020_2024.h_W.bias",
            "2020–2024 退化段 h$_W$ 结构偏差（内部单位 ×10 → m）", convert=10.0)
    REG.reg("fig2a_cov_hW_2020_24", "Fig 2a",
            A.au4["evaluation"]["full_1995_2026"]["reconstruction"]["severe_degraded_2020_2024"]["M6"]["h_W"]["coverage95"],
            "dimensionless", 3,
            "json:results/audit/step4_exp2_audit.json#evaluation.full_1995_2026.reconstruction.severe_degraded_2020_2024.M6.h_W.coverage95",
            "退化段 h$_W$ 95% 覆盖率")
    axa.annotate(f"+{REG.fmt('fig2a_bias_hW_2020_24_m')} m bias; coverage {REG.fmt('fig2a_cov_hW_2020_24')}",
                 xy=(0.015, 0.975), xycoords="axes fraction", fontsize=6.5,
                 va="top", ha="left",
                 bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="0.6", alpha=1.0))
    axa.set_ylabel("h$_W$, m$_W$ (m; shading: 95% CI)")
    _leg_a, _ = _smart_legend(axa, fontsize=6.0, ncol=1, outside_ncol=1)
    _style_ax(axa)
    _panel(axa, "a", leg=_leg_a)

    # ---------------- (b) T_E ACC 跨时效 ----------------
    leads = list(range(1, 25))
    series = [("M6", "SD-NRO (IMM-CGNS)", "-"), ("M2", "Static 5D RO", "--"),
              ("M1", "2D Linear RO", "-."), ("E2_tau1", "5D LIM", ":"),
              ("E1", "Damped AR(1)", (0, (1, 1)))]
    for key, name, ls in series:
        acc = [ms[key]["T_E"][f"L{L}"]["acc"] for L in leads]
        axb.plot(leads, acc, linestyle=ls, color=_c(axb, name), lw=1.2, label=name)
    # SD-NRO 自身真实 95% 移动块自助 ACC CI（只读重算自 step4_hindcast_summaries.npz::mean_M6, block=12, B=2000）
    _date_idx = {d.strftime("%Y-%m"): i for i, d in enumerate(A.dates)}
    _s_dates = [str(x) for x in A.hind["start_dates"]]
    _mean_m6 = A.hind["mean_M6"]
    _rng_mbb = np.random.default_rng(20261212)
    eb_L, eb_c, eb_lo, eb_hi = [], [], [], []
    for L in (3, 6, 9, 12):
        _mu_l, _ob_l = [], []
        for si, sd in enumerate(_s_dates):
            t_str = (pd.Timestamp(sd) + pd.DateOffset(months=L)).strftime("%Y-%m")
            if t_str in _date_idx:
                _mu_l.append(_mean_m6[si, L - 1, 0])
                _ob_l.append(A.A[_date_idx[t_str], 0])
        _mu_a = np.asarray(_mu_l, dtype=np.float64)
        _ob_a = np.asarray(_ob_l, dtype=np.float64)
        acc_m6 = ms["M6"]["T_E"][f"L{L}"]["acc"]
        _n = len(_mu_a)
        _blk = 12
        _nb = int(np.ceil(_n / _blk))
        _st = _rng_mbb.integers(0, _n - _blk + 1, size=(2000, _nb))
        _accs = np.empty(2000, dtype=np.float64)
        for _b in range(2000):
            _idx = np.concatenate([np.arange(s, s + _blk) for s in _st[_b]])[:_n]
            _accs[_b] = np.corrcoef(_mu_a[_idx], _ob_a[_idx])[0, 1]
        _ci_lo, _ci_hi = float(np.quantile(_accs, 0.025)), float(np.quantile(_accs, 0.975))
        eb_L.append(L)
        eb_c.append(acc_m6)
        eb_lo.append(max(0.0, acc_m6 - _ci_lo))
        eb_hi.append(max(0.0, _ci_hi - acc_m6))
        REG.reg(f"fig2b_accM6_L{L}", "Fig 2b", acc_m6, "dimensionless", 3,
                f"json:results/audit/step7a_reviewer2_audit.json#taskA.metrics_all_systems.M6.T_E.L{L}.acc",
                f"L={L} SD-NRO T$_E$ ACC")
        REG.reg(f"fig2b_accM6_ci_lo_L{L}", "Fig 2b", _ci_lo, "dimensionless", 3,
                f"calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L={L} q025",
                f"L={L} SD-NRO T$_E$ ACC 自身 95% 块自助 CI 下界")
        REG.reg(f"fig2b_accM6_ci_hi_L{L}", "Fig 2b", _ci_hi, "dimensionless", 3,
                f"calc:step4_hindcast_summaries.npz::mean_M6 MBB(block=12,B=2000,seed=20261212) L={L} q975",
                f"L={L} SD-NRO T$_E$ ACC 自身 95% 块自助 CI 上界")
    axb.errorbar(eb_L, eb_c, yerr=[eb_lo, eb_hi], fmt="o", ms=3.0, color="#0072B2",
                 capsize=2.2, lw=1.0, zorder=5)
    axb.axhline(0.5, color="0.5", lw=0.7, ls="--")
    axb.set_xlabel("Lead time L (months)")
    axb.set_ylabel("ACC of T$_E$ (dimensionless)")
    axb.set_xlim(1, 24)
    _lg_b2, _ = _smart_legend(axb, fontsize=6.3, ncol=1, outside_ncol=2)
    _style_ax(axb)
    _panel(axb, "b", leg=_lg_b2)

    # ---------------- (c) T34 / h_W ACC + 春季 I_dec 增益内嵌条 ----------------
    leads12 = list(range(1, 13))
    sys_list = (("M6", "SD-NRO (IMM-CGNS)"), ("E2_tau1", "5D LIM"), ("E1", "Damped AR(1)"))
    var_style = {"T34": ("-", "o", "T$_{34}$"), "h_W": ("--", "s", "h$_W$")}
    for key, name in sys_list:
        for var in ("T34", "h_W"):
            ls, mk, _ = var_style[var]
            acc = [ms[key][var][f"L{L}"]["acc"] for L in leads12]
            axc.plot(leads12, acc, linestyle=ls, marker=mk, ms=2.4, markevery=3,
                     color=_c(axc, name), lw=1.05)
    pc = ta["paired_comparisons_M6_minus_X"]["spring_starts_JFMAM"]["M6_minus_M2|I_dec|L6"]
    REG.reg("fig2c_dacc_Idec_spring", "Fig 2c", pc["dACC"]["mean"], "dimensionless", 3,
            "json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.spring_starts_JFMAM.M6_minus_M2|I_dec|L6.dACC.mean",
            "春季起报（JFMAM）I$_{dec}$ L=6 的 SD-NRO − Static 5D RO ΔACC")
    REG.reg("fig2c_p_Idec_spring", "Fig 2c", pc["dACC"]["p_two_sided"], "dimensionless", 3,
            "json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.spring_starts_JFMAM.M6_minus_M2|I_dec|L6.dACC.p_two_sided",
            "春季 I$_{dec}$ L=6 增益块自助双侧 p 值")
    axc.set_ylim(-0.30, 1.0)
    inset = axc.inset_axes([0.545, 0.005, 0.435, 0.10])
    inset.bar([0], [pc["dACC"]["mean"]], color="#0072B2", width=0.4)
    inset.errorbar([0], [pc["dACC"]["mean"]],
                   yerr=[[pc["dACC"]["mean"] - pc["dACC"]["ci95"][0]],
                         [pc["dACC"]["ci95"][1] - pc["dACC"]["mean"]]],
                   fmt="none", ecolor="k", capsize=2, lw=0.9)
    inset.axhline(0, color="k", lw=0.6)
    inset.set_xticks([])
    inset.tick_params(labelsize=6.0, labelleft=False)
    inset.set_title(f"spring I$_{{dec}}$|L6: +{REG.fmt('fig2c_dacc_Idec_spring')}, "
                    f"p = {REG.fmt('fig2c_p_Idec_spring')}", fontsize=6.0, pad=1.5)
    axc.set_xlabel("Lead time L (months)")
    axc.set_ylabel("ACC (dimensionless)")
    axc.set_xlim(1, 12)
    sys_handles = [plt.Line2D([], [], color=_c(axc, name), lw=1.2, label=name)
                   for _, name in sys_list]
    var_handles = [plt.Line2D([], [], color="0.25", lw=1.1, ls=ls, marker=mk, ms=2.6,
                              label=lbl)
                   for ls, mk, lbl in var_style.values()]
    _leg1, _ = _smart_legend(axc, sys_handles, [h.get_label() for h in sys_handles],
                             fontsize=6.0, ncol=1, outside_ncol=2)
    axc.add_artist(_leg1)
    _leg2, _ = _smart_legend(axc, var_handles, [h.get_label() for h in var_handles],
                             fontsize=6.0, ncol=1, allow_outside=False)
    _style_ax(axc)
    _panel(axc, "c", leg=_leg1)

    # ---------------- (d) SPB 热图：目标月 × 时效 ACC ----------------
    au4 = A.au4
    ev = au4["evaluation"]["full_1995_2026"]
    deltas = ev["spb"]["mam_vs_nonmam_max_acc_drop"]["M6"]["drops"]
    overall = {L: ev["scores"]["M6"]["T_E"][L - 2]["acc"] for L in range(2, 25)}
    mat = np.full((12, 17), np.nan)  # months × leads 2..18
    for dd in deltas:
        L, mo = int(dd["lead"]), int(dd["target_month"])
        if 2 <= L <= 18:
            mat[mo - 1, L - 2] = overall[L] + dd["delta_acc"]
    im = axd.imshow(mat, aspect="auto", cmap="RdYlBu_r", vmin=0.0, vmax=1.0,
                    origin="lower", interpolation="nearest")
    cs = axd.contour(np.arange(2, 19), np.arange(1, 13), mat, levels=[0.5],
                     colors="k", linewidths=0.8)
    cs.set_clip_on(True)
    cs.set_clip_path(axd.patch)
    axd.clabel(cs, fontsize=6, fmt={0.5: "ACC=0.5"})
    for t in cs.labelTexts:
        t.set_clip_on(True)
        t.set_clip_path(axd.patch)
    axd.annotate("SPB (MAM band)", xy=(7.6, 4.6), xytext=(9.4, 10.3),
                 fontsize=6.2, color="k",
                 arrowprops=dict(arrowstyle="->", lw=0.7, color="k"))
    axd.set_xticks(range(0, 17, 2))
    axd.set_xticklabels([str(x) for x in range(2, 19, 2)], fontsize=7)
    axd.set_yticks(range(0, 12, 1))
    axd.set_yticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug",
                         "Sep", "Oct", "Nov", "Dec"], fontsize=6.5)
    axd.set_xlabel("Lead time L (months)")
    axd.set_ylabel("Target month")
    cb = fig.colorbar(im, ax=axd, pad=0.02, fraction=0.046)
    cb.set_label("ACC (dimensionless)", fontsize=7)
    cb.ax.tick_params(labelsize=6.5)
    _style_all(axd)
    _panel(axd, "d")

    save_fig(fig, FIGDIR / "fig2_assimilation_and_causal_hindcast")
    return fig


# ===========================================================================
# Fig 3 — CNOP 能量结构与背景态定性跃迁
# ===========================================================================
def fig3(A):
    au5 = A.au5
    fig, axes = plt.subplots(2, 2, figsize=(W, 150 * MM), constrained_layout=True)
    axa, axb, axc, axd = axes.ravel()

    # ---------------- (a) 3×3 主矩阵 OOS 权威 J_I/J_P/J_IP ----------------
    kinds = [("I", "$J_I$", "#0072B2"), ("P", "$J_P$", "#D55E00"),
             ("IP", "$J_{IP}$", "#009E73")]
    width = 0.24
    for bi, (bg, blbl) in enumerate(BGS):
        for oi, (obj, olbl) in enumerate(OBJS):
            _u = "K^2" if obj in ("enso", "cvar") else "dimensionless"
            for ki, (kd, klbl, kcol) in enumerate(kinds):
                e = au5["oos"][f"{bg}_{obj}_{kd}"]
                x = bi * 3.6 + oi + (ki - 1) * width
                y, lo, hi = e["oos_mean"], e["oos_ci95"][0], e["oos_ci95"][1]
                REG.reg(f"fig3a_oos_{bg}_{obj}_{kd}", "Fig 3a", y, _u, 4,
                        f"json:results/audit/step5_exp3_audit.json#oos.{bg}_{obj}_{kd}.oos_mean",
                        f"{blbl} × {olbl}: OOS 权威 {klbl}（{_u}，K_eval=1000，CI 为块自助 95%）")
                axa.bar(x, y, width=width * 0.9, color=kcol)
                axa.errorbar(x, y, yerr=[[y - lo], [hi - y]], fmt="none",
                             ecolor="k", capsize=1.5, lw=0.7)
    # Cluster x-ticks: E / D / C under B1, B2, B3
    _sub_x = [bi * 3.6 + oi for bi in range(3) for oi in range(3)]
    _sub_l = ["ENSO", "Dec", "CVaR"] * 3
    axa.set_xticks(_sub_x)
    axa.set_xticklabels(_sub_l, fontsize=5.6)
    for bi, btag in enumerate(("B1", "B2", "B3")):
        axa.text(bi * 3.6 + 1.0, -0.14, btag, transform=axa.get_xaxis_transform(),
                 ha="center", va="top", fontsize=7.0, fontweight="bold")
    axa.set_ylabel("OOS objective $J$\n(K$^2$ ENSO/CVaR; dimless Dec.)", fontsize=7.8)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in ("#0072B2", "#D55E00", "#009E73")]
    _lg3a, _ = _smart_legend(axa, handles, ["$J_I$", "$J_P$", "$J_{IP}$"],
                             fontsize=6.4, ncol=3, outside_ncol=3)
    _style_ax(axa)
    _panel(axa, "a")

    # ---------------- (b) CNOP-I 六维能量占比堆叠 ----------------
    comps = ["T_E", "T_C", "h_E", "h_W", "tau_x", "m_W"]
    comp_lbl = ["T$_E$", "T$_C$", "h$_E$", "h$_W$", "$\\tau_x$", "m$_W$"]
    comp_colors = ["#0072B2", "#56B4E9", "#D55E00", "#E69F00", "#009E73", "#CC79A7"]
    bar_defs = []
    for bg, blbl in BGS:
        for obj, olbl in OBJS[:2]:
            bar_defs.append((bg, obj, f"{blbl}\n{olbl}"))
    for i, (bg, obj, lbl) in enumerate(bar_defs):
        e = au5["physics_diagnostics"]["energy_shares"][f"{bg}_{obj}_I_I"]
        vals = [float(e["per_component"][c]) for c in comps]
        REG.reg(f"fig3b_subsurface_{bg}_{obj}", "Fig 3b",
                e["subsurface_hE_hW_mW"], "dimensionless", 3,
                f"json:results/audit/step5_exp3_audit.json#physics_diagnostics.energy_shares.{bg}_{obj}_I_I.subsurface_hE_hW_mW",
                f"{bg} {obj}: CNOP-I 次表层（h_E,h_W,m_W）能量占比")
        bottom = 0.0
        for v, c, cl in zip(vals, comp_colors, comp_lbl):
            axb.bar(i, v, bottom=bottom, color=c, width=0.62)
            if v > 0.07:
                axb.text(i, bottom + v / 2, cl, ha="center", va="center",
                         fontsize=6.0, color="white" if c in ("#0072B2", "#D55E00", "#009E73") else "k")
            bottom += v
    axb.set_xticks(range(6))
    _abbr = {"enso": "ENSO", "dec": "Decoup"}
    axb.set_xticklabels([f"{bd[0]}\n{_abbr[bd[1]]}" for bd in bar_defs], fontsize=6.6)
    axb.set_ylabel("Energy fraction (dimensionless)")
    axb.set_ylim(0, 1.0)
    _style_ax(axb)
    _panel(axb, "b")

    # ---------------- (c) 非线性放大 γ_NL(τ) 与 |cos(CNOP-I, LSV)| ----------------
    taus = [3, 6, 12]
    for bg, blbl in BGS:
        for obj, olbl, lsty in (("enso", "ENSO", "-"), ("dec", "Decoupling", "--")):
            g = [au5["profiles"][f"{bg}_{obj}_I_tau{t}"]["growth_ratio"] for t in taus]
            for t, v in zip(taus, g):
                REG.reg(f"fig3c_gamma_{bg}_{obj}_tau{t}", "Fig 3c", v, "dimensionless", 3,
                        f"json:results/audit/step5_exp3_audit.json#profiles.{bg}_{obj}_I_tau{t}.growth_ratio",
                        f"{blbl} {olbl}: 非线性放大 γ_NL(τ={t} 月)")
            axc.plot(taus, g, lsty, marker="o", ms=3, lw=1.1, color=BG_COLOR[bg],
                     label=f"{blbl} — {olbl}")
    cos_rows = []
    for bg, blbl in BGS:
        for obj, olbl in (("enso", "ENSO"), ("dec", "Decoupling")):
            c = au5["lsv_comparison"][f"{bg}_{obj}_I"]["abs_cos"]
            REG.reg(f"fig3c_cos_{bg}_{obj}", "Fig 3c", c, "dimensionless", 3,
                    f"json:results/audit/step5_exp3_audit.json#lsv_comparison.{bg}_{obj}_I.abs_cos",
                    f"{blbl} {olbl}: |cos(CNOP-I, LSV)| at τ=9")
            cos_rows.append((f"{bg[1]}·{'E' if obj == 'enso' else 'D'}", c, bg, obj))
    ins = axc.inset_axes([0.045, 0.545, 0.40, 0.425])
    ys = np.arange(len(cos_rows))[::-1]
    for (lab, c, bg, obj), yy in zip(cos_rows, ys):
        hot = (bg == "B2" and obj == "dec")
        ins.barh(yy, c, height=0.60, color="#D55E00" if hot else "0.62")
        ins.text(min(c + 0.03, 1.02), yy, f"{c:.3f}", va="center", fontsize=5.0,
                 color="#D55E00" if hot else "0.25",
                 fontweight="bold" if hot else "normal")
    ins.set_yticks(ys)
    ins.set_yticklabels([r[0] for r in cos_rows], fontsize=5.2)
    ins.set_xlim(0, 1.30)
    ins.set_xticks([0.0, 0.5, 1.0])
    ins.tick_params(axis="x", labelsize=4.8, pad=1)
    ins.tick_params(axis="y", length=0, pad=1)
    ins.set_title("$|\\cos(\\mathrm{CNOP\\text{-}I},\\,\\mathrm{LSV})|$  ($\\tau$=9)",
                  fontsize=5.2, pad=1.5)
    for _s in ("top", "right"):
        ins.spines[_s].set_visible(False)
    ins.grid(True, axis="x", color="#CCCCCC", lw=0.4, ls="--", alpha=0.6)
    axc.set_xlabel("Optimization horizon $\\tau$ (months)")
    axc.set_ylabel("Nonlinear amplification $\\gamma_{\\mathrm{NL}}$")
    axc.set_xticks(taus)
    axc.set_ylim(0.55, 4.9)
    axc.legend(fontsize=6.0, frameon=True, facecolor="white", edgecolor="0.85",
               framealpha=1.0, loc="upper center",
               bbox_to_anchor=(0.5, -0.19), ncol=2,
               handlelength=1.6, columnspacing=1.2)
    _style_ax(axc)
    _panel(axc, "c")

    # ---------------- (d) 真实分析态锚点双度量 ----------------
    anchors = [("H1", "Mar 1997"), ("H2", "Mar 2022"), ("H3", "Mar 2023")]
    vals_nl, vals_lin, labels = [], [], []
    for h, hlbl in anchors:
        for obj, olbl in (("enso", "ENSO"), ("dec", "Decoup")):
            for met, mlbl in (("D", "D"), ("Pa", "$P_a$")):
                e = au5["anchor_bridge"][f"{h}_{obj}_I_{met}"]
                vals_nl.append(e["gamma_NL"])
                vals_lin.append(e["ratio_vs_linear_tangent"])
                REG.reg(f"fig3d_gammaNL_{h}_{obj}_{met}", "Fig 3d", e["gamma_NL"],
                        "dimensionless", 3,
                        f"json:results/audit/step5_exp3_audit.json#anchor_bridge.{h}_{obj}_I_{met}.gamma_NL",
                        f"{hlbl} {olbl} {mlbl}: 非线性 LSV 基线 γ_NL")
                REG.reg(f"fig3d_ratlin_{h}_{obj}_{met}", "Fig 3d", e["ratio_vs_linear_tangent"],
                        "dimensionless", 3,
                        f"json:results/audit/step5_exp3_audit.json#anchor_bridge.{h}_{obj}_I_{met}.ratio_vs_linear_tangent",
                        f"{hlbl} {olbl} {mlbl}: 线性切线比")
                labels.append(("EN" if obj == "enso" else "DE") + "·" + ("D" if met == "D" else "Pa"))
    xpos = np.arange(len(vals_nl))
    axd.bar(xpos, vals_nl, width=0.62, color="#0072B2",
            label="$\\gamma_{\\mathrm{NL}}$ (nonlinear LSV baseline)")
    axd.plot(xpos, vals_lin, "D", ms=3.4, mfc="white", mec="#D55E00", mew=0.9,
             label="linear-tangent ratio")
    axd.set_xticks(xpos)
    axd.set_xticklabels(labels, fontsize=6.8, rotation=90)
    axd.set_ylabel("Amplification ratio (dimensionless)")
    _lg3d, _ = _smart_legend(axd, fontsize=6.3, ncol=1, outside_ncol=2)
    for _gi, _glbl in enumerate(("Mar 1997", "Mar 2022", "Mar 2023")):
        axd.text(_gi * 4 + 1.5, -0.24, _glbl, transform=axd.get_xaxis_transform(),
                 ha="center", va="top", fontsize=6.6, fontweight="bold")
    _style_ax(axd)
    _panel(axd, "d", leg=_lg3d)

    save_fig(fig, FIGDIR / "fig3_cnop_sensitivity_regime_shift")
    return fig


# ===========================================================================
# Fig 4 — 初始–参数协同与边界门控物理拆解
# ===========================================================================
def fig4(A):
    au56 = A.au56
    au7a = A.au7a
    fig, axes = plt.subplots(2, 2, figsize=(W, 150 * MM), constrained_layout=True)
    axa, axb, axc, axd = axes.ravel()

    # ---------------- (a) S_IP^RMS,obj（sqrt(CVaR) 权威口径） ----------------
    groups = [f"{b}_{o}" for b in ("B1", "B2", "B3") for o in ("enso", "dec", "cvar")]
    xpos = np.arange(9)
    sip = [au56["check_A_cvar_caliber"]["groups"][g]["S_IP_RMS_obj"] for g in groups]
    for g, v in zip(groups, sip):
        REG.reg(f"fig4a_SIP_{g}", "Fig 4a", v, "dimensionless", 4,
                f"json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.{g}.S_IP_RMS_obj",
                "Step 5.6 权威 sqrt(CVaR) 口径协同度")
    rcvar = [au56["check_A_cvar_caliber"]["groups"][g]["cvar"]["R_cross_cvar_tailmask"]
             for g in groups if g.endswith("cvar")]
    for g, v in zip([g for g in groups if g.endswith("cvar")], rcvar):
        REG.reg(f"fig4a_Rcross_{g}", "Fig 4a", v, "dimensionless", 4,
                f"json:results/audit/step5_6_supplement.json#check_A_cvar_caliber.groups.{g}.cvar.R_cross_cvar_tailmask",
                "CVaR 组尾部权威交叉残差 R_cross（尾部掩码口径）")
    obj_colors = {"enso": "#D55E00", "dec": "#0072B2", "cvar": "#009E73"}
    colors = [obj_colors[g.split("_")[1]] for g in groups]
    axa.bar(xpos, sip, color=colors, width=0.62)
    for i, v in enumerate(sip):
        dy = 0.012 if v >= 0 else -0.018
        if i in (2, 6):
            dy += 0.010
        elif i in (3, 7):
            dy -= 0.010
        axa.text(i, v + dy, f"{v:+.4f}", ha="center", fontsize=4.8)
    axa.axhline(0, color="k", lw=0.7)
    axa.set_ylim(-0.205, 0.165)
    axa.set_xticks([1, 4, 7])
    axa.set_xticklabels(["B1", "B2", "B3"], fontsize=7.0)
    axa.set_ylabel("Synergy $S_{IP}^{\\mathrm{RMS,obj}}$")
    obj_handles = [plt.Rectangle((0, 0), 1, 1, color=obj_colors[o])
                   for o in ("enso", "dec", "cvar")]
    axa.legend(obj_handles, ["ENSO", "Decoupling", "CVaR$_{0.95}$"],
               fontsize=5.6, frameon=False, ncol=3,
               loc="lower center", bbox_to_anchor=(0.55, 1.0))
    _style_ax(axa)
    _panel(axa, "a")

    # ---------------- (b) 门控双项贡献拆解（纯 P 与 IP 增量） ----------------
    gcd = au7a["taskB"]["gate_contribution_decomposition"]
    gnames = [("G1_delta_phi", "$\\Delta\\phi$"), ("G2_mu_dec_mW_crit", "$\\mu_{dec}, m_W^{crit}$"),
              ("G3_eta_alpha", "$\\eta_\\alpha$"), ("G4_c_E_phi_min", "$c_E, \\phi_{min}$")]
    gcolors = ["#999999", "#0072B2", "#CC79A7", "#D55E00"]
    ylabels = []
    yP = np.arange(9) + 0.6
    yI = np.arange(9) - 10.0
    for i, g in enumerate(groups):
        e = gcd[g]
        left = 0.0
        for j, (gk, _) in enumerate(gnames):
            v = max(e["P_share_additive"][gk], 0.0)
            axb.barh(yP[i], v, left=left, height=0.55, color=gcolors[j])
            left += v
        left = 0.0
        for j, (gk, _) in enumerate(gnames):
            v = max(e["IP_share_additive"][gk], 0.0)
            axb.barh(yI[i], v, left=left, height=0.55, color=gcolors[j], alpha=0.55)
            left += v
        REG.reg(f"fig4b_P_G2_{g}", "Fig 4b", e["P_share_additive"]["G2_mu_dec_mW_crit"],
                "dimensionless", 3,
                f"json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.{g}.P_share_additive.G2_mu_dec_mW_crit",
                f"纯 P 的 G2（μ_dec + m_W_crit）加性份额")
        REG.reg(f"fig4b_IP_G2_{g}", "Fig 4b", e["IP_share_additive"]["G2_mu_dec_mW_crit"],
                "dimensionless", 3,
                f"json:results/audit/step7a_reviewer2_audit.json#taskB.gate_contribution_decomposition.{g}.IP_share_additive.G2_mu_dec_mW_crit",
                f"IP 增量的 G2（μ_dec + m_W_crit）加性份额")
        ylabels.append(f"{g[:2]} · " + {"enso": "ENSO", "dec": "Dec", "cvar": "CVaR"}[g[3:]])
    axb.axhline(-0.7, color="k", lw=0.8)
    axb.set_yticks(np.concatenate([yP, yI]))
    axb.set_yticklabels(ylabels + ylabels, fontsize=6.0)
    axb.text(1.05, 9.2, "pure P band", fontsize=6.5, va="center")
    axb.text(1.05, -10.6, "IP increment band", fontsize=6.5, va="center")
    axb.set_xlim(0, 1.85)
    axb.set_xlabel("Additive share (dimensionless)")
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in gcolors]
    axb.legend(handles, [g for _, g in gnames], fontsize=6.0, ncol=4,
               loc="lower center", bbox_to_anchor=(0.5, 1.012),
               frameon=True, facecolor="white", edgecolor="0.85",
               framealpha=1.0, borderpad=0.28, handlelength=1.5,
               columnspacing=1.0, borderaxespad=0.1)
    axb.tick_params(axis="x", labelsize=7)
    _style_ax(axb, grid_axis="x")
    _panel(axb, "b", dy=1.09)

    # ---------------- (c) 门控轨迹演变（m_W 解耦激活项，Neutral vs Warm Transition） ----------------
    for bg, cc, lsty in (("B1", "0.30", "-"), ("B3", "0.55", "--")):
        for lab, lc, lm in (("reference", "k", "-"), ("CNOPP", "#D55E00", "--"),
                            ("CNOPIP", "#0072B2", "-.")):
            mean = A.z5[f"traj_{bg}_dec_{lab}__mean"][:, 8]
            p05 = A.z5[f"traj_{bg}_dec_{lab}__p05"][:, 8]
            p95 = A.z5[f"traj_{bg}_dec_{lab}__p95"][:, 8]
            months = np.arange(1, 10)
            name = {"reference": "Reference", "CNOP-P": "CNOP-P",
                    "CNOP-IP": "CNOP-IP"}[lab.replace("CNOPP", "CNOP-P").replace("CNOPIP", "CNOP-IP")]
            axc.plot(months, mean, lm, color=lc, lw=1.1, alpha=1.0 if bg == "B1" else 0.65,
                     label=f"{name} ({LBL[bg]})")
            axc.fill_between(months, p05, p95, color=lc, alpha=0.07, lw=0)
    axc.axhline(0, color="0.7", lw=0.5)
    axc.set_xlabel("Evolution time (months)")
    axc.set_ylabel("Decoupling activation (internal)")
    axc.legend(fontsize=5.8, frameon=True, facecolor="white", edgecolor="0.85",
               framealpha=1.0, loc="lower left", ncol=2, borderpad=0.3,
               handlelength=1.8, labelspacing=0.3, columnspacing=0.9)
    _style_ax(axc)
    _panel(axc, "c")

    # ---------------- (d) m_W^crit 双向扫描 ----------------
    sens = au7a["taskB"]["mWcrit_reference_sensitivity"]
    deltas = ["-0.50", "-0.25", "+0.00", "+0.25", "+0.50"]
    xd = [-0.50, -0.25, 0.0, 0.25, 0.50]
    n_pref_up = 0
    for bg in ("B1", "B2", "B3"):
        for obj, cc in (("enso", "#D55E00"), ("dec", "#0072B2")):
            for ref in ("0.25", "0.55"):
                key = f"{bg}_{obj}@mWcrit={ref}"
                e = sens[key]
                J = [e["J_by_delta"][d] for d in deltas]
                if e["prefers_positive_raise_gate_off"]:
                    n_pref_up += 1
                for dv, jv in zip(xd, J):
                    _u4d = "K^2" if obj == "enso" else "dimensionless"
                    REG.reg(f"fig4d_J_{bg}_{obj}_{ref}_{dv:+.2f}", "Fig 4d", jv, _u4d, 5,
                            f"json:results/audit/step7a_reviewer2_audit.json#taskB.mWcrit_reference_sensitivity.{key}.J_by_delta.{deltas[xd.index(dv)]}",
                            f"m_W_crit 参考扫描 J(δ={dv:+.2f}) @ ref={ref}")
                axd.plot(xd, J, marker="o", ms=2.5, lw=0.9, color=cc,
                         alpha=0.55 if ref == "0.55" else 1.0,
                         ls="-" if ref == "0.25" else "--")
    REG.reg("fig4d_n_prefer_up", "Fig 4d", n_pref_up, "count", 0,
            "calc:taskB.mWcrit_reference_sensitivity 12 组 prefers_positive_raise_gate_off 计数",
            "偏好正向抬门（关闭门控）的组合数 = 0/12")
    axd.axvline(0, color="k", lw=0.6, ls=":")
    axd.set_xlabel("$\\delta m_W^{\\mathrm{crit}}$ (internal m$_W$ unit)")
    axd.set_ylabel("Paired increment $J(\\delta)$ (K$^2$ ENSO; dimless Dec.)")
    axd.set_ylim(-0.0006, 0.0268)
    _t4d = _smart_text(axd,
             "0/12 prefer upward shift (p < 0.0005)\n"
             "solid/dashed: ref +0.25/+0.55; orange/blue: ENSO/Decoup",
             fontsize=5.3, linespacing=1.15)
    _style_ax(axd)
    _panel(axd, "d")

    save_fig(fig, FIGDIR / "fig4_cnop_synergy_and_gate_mechanism")
    return fig


# ===========================================================================
# Fig 5 — 退化 TAO 阵列的空间不对称性与滤波韧性
# ===========================================================================
def fig5(A):
    au6 = A.au6
    fig = plt.figure(figsize=(W, 152 * MM), constrained_layout=True)
    _g5 = fig.add_gridspec(2, 2, hspace=0.17, wspace=0.16)
    axa = fig.add_subplot(_g5[0, 0])
    _gsb = _g5[0, 1].subgridspec(2, 1, height_ratios=[1.55, 1.0], hspace=0.12)
    axb = fig.add_subplot(_gsb[0])
    axb2 = fig.add_subplot(_gsb[1], sharex=axb)
    axc = fig.add_subplot(_g5[1, 0])
    axd = fig.add_subplot(_g5[1, 1])

    # ---------------- (a) 85 站空间分布 ----------------
    sites = au6["exp5"]["marginal_table"]["sites"]
    for sid, s in sites.items():
        lat, lon = float(s["lat"]), float(s["lon_norm"])
        core = bool(s["is_core_tao_array"])
        r = float(A.online_rate.get(sid, 0.0))
        if core:
            axa.scatter(lon, lat, s=26, c=[r], cmap="YlOrRd", vmin=0, vmax=1,
                        marker="o", edgecolors="k", linewidths=0.3, zorder=3)
        else:
            axa.scatter(lon, lat, s=10, facecolors="none", edgecolors="0.45",
                        linewidths=0.6, marker="o", zorder=2)
    axa.vlines(180, -14, 12.2, color="0.4", lw=0.7, ls="--")
    axa.vlines(205, -14, 12.2, color="0.4", lw=0.7, ls="--")
    axa.axhspan(-2.5, 2.5, color="#0072B2", alpha=0.08, lw=0)
    axa.text(180, 12.55, "180°E", fontsize=6.5, ha="center", va="bottom", color="0.3")
    axa.text(205, 12.55, "205°E", fontsize=6.5, ha="center", va="bottom", color="0.3")
    axa.text(0.985, 0.045, "equatorial waveguide\n($\\pm$2.5$^\\circ$)", transform=axa.transAxes,
             fontsize=6.2, color="#0072B2", ha="right", va="bottom", linespacing=1.1,
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=1.0))
    axa.set_xlim(115, 290)
    axa.set_ylim(-14, 14)
    axa.set_xlabel("Longitude (°E)")
    axa.set_ylabel("Latitude (°)")
    sm = plt.cm.ScalarMappable(cmap="YlOrRd", norm=plt.Normalize(0, 1))
    cb = fig.colorbar(sm, ax=axa, pad=0.02, fraction=0.046)
    cb.set_label("2020–2024 online rate", fontsize=7)
    cb.ax.tick_params(labelsize=6.5)
    REG.reg("fig5a_n_sites", "Fig 5a", len(sites), "count", 0,
            "json:results/audit/step6_exp4_exp5_audit.json#sites.n", "85 站（67 核心实心 + 18 非核心空心）")
    REG.reg("fig5a_n_core", "Fig 5a", au6["sites"]["n_core"], "count", 0,
            "json:results/audit/step6_exp4_exp5_audit.json#sites.n_core", "核心站数")
    _style_all(axa)
    _panel(axa, "a")

    # ---------------- (b) 历史退化回放（2011–2026） ----------------
    t4a = au6["track4a"]["results"]["scenarios"]
    scens = [("S0_real_hist", "Real History"), ("S1_no_tao", "No TAO"),
             ("S2_west_blackout", "West Blackout"), ("S3_east_blackout", "East Blackout"),
             ("S4_equatorial_only", "Equatorial Only"), ("S5_off_eq_only", "Off-Equatorial Only")]
    x = np.arange(6)
    for i, (sc, slbl) in enumerate(scens):
        rec = t4a[sc]["M6"]["reconstruction"]["degraded_2011_2026"]
        hw = rec["h_W"]["rmse"] * 10.0
        he = rec["h_E"]["rmse"] * 10.0
        acc_te = t4a[sc]["M6"]["forecast"]["T_E"]["L6"]["acc"]
        acc_t34 = t4a[sc]["M6"]["forecast"]["T34"]["L6"]["acc"]
        REG.reg(f"fig5b_hW_{sc}", "Fig 5b", rec["h_W"]["rmse"], "m", 3,
                f"json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.{sc}.M6.reconstruction.degraded_2011_2026.h_W.rmse",
                f"{slbl}: h$_W$ 重构 RMSE（内部 ×10 → m）", convert=10.0)
        REG.reg(f"fig5b_he_{sc}", "Fig 5b", rec["h_E"]["rmse"], "m", 3,
                f"json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.{sc}.M6.reconstruction.degraded_2011_2026.h_E.rmse",
                f"{slbl}: h$_E$ 重构 RMSE（内部 ×10 → m）", convert=10.0)
        REG.reg(f"fig5b_accTE_{sc}", "Fig 5b", acc_te, "dimensionless", 3,
                f"json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.{sc}.M6.forecast.T_E.L6.acc",
                f"{slbl}: T$_E$ L=6 ACC")
        REG.reg(f"fig5b_accT34_{sc}", "Fig 5b", acc_t34, "dimensionless", 3,
                f"json:results/audit/step6_exp4_exp5_audit.json#track4a.results.scenarios.{sc}.M6.forecast.T34.L6.acc",
                f"{slbl}: T$_{34}$ L=6 ACC")
        axb.bar(i - 0.19, hw, width=0.35, color="#0072B2")
        axb.bar(i + 0.19, he, width=0.35, color="#56B4E9")
        axb2.bar(i - 0.19, acc_te, width=0.35, color="#0072B2", alpha=0.85)
        axb2.bar(i + 0.19, acc_t34, width=0.35, color="#56B4E9", alpha=0.85)
    axb.set_ylim(0, 9.3)
    axb.set_xticks(x)
    axb.set_xticklabels([])
    axb.set_ylabel("Reconstruction\nRMSE (m)", fontsize=7.5)
    axb2.set_ylim(0, 0.95)
    axb2.axhline(0.5, color="0.45", lw=0.7, ls="--")
    axb2.set_xticks(x)
    axb2.set_xticklabels(["Real", "No TAO", "West\ndrop", "East\ndrop", "Eq.\nonly", "Off-\neq."],
                         fontsize=6.6)
    axb2.set_ylabel("ACC at L=6", fontsize=7.5)
    _legkw = dict(fontsize=5.9, frameon=True, facecolor="white", edgecolor="0.85",
                  framealpha=1.0, loc="upper right", ncol=2, borderpad=0.26,
                  handlelength=1.2, columnspacing=0.7, borderaxespad=0.3)
    axb.legend([plt.Rectangle((0, 0), 1, 1, color="#0072B2"),
                plt.Rectangle((0, 0), 1, 1, color="#56B4E9")],
               ["h$_W$", "h$_E$"], **_legkw)
    axb2.legend([plt.Rectangle((0, 0), 1, 1, color="#0072B2"),
                 plt.Rectangle((0, 0), 1, 1, color="#56B4E9")],
                ["T$_E$", "T$_{34}$"], **_legkw)
    _style_ax(axb)
    _style_ax(axb2)
    axb.tick_params(labelbottom=False)
    _panel(axb, "b")

    # ---------------- (c) MC OSSE 不对称性 ----------------
    g4 = au6["self_audit_gates"]["S6-G4_asymmetry_diagnostic"]
    t4b_all = au6["track4b"]["results"]["scenarios"]
    sc_names = [("MC_full_core67", "Full"), ("MC_rand_match_west", "Rand\n(match)"),
                ("MC_west_drop", "West-Drop"), ("MC_east_drop", "East-Drop")]
    x = np.arange(4)
    hw = [t4b_all[s]["M6"]["reconstruction"]["h_W"]["rmse"] * 10.0 for s, _ in sc_names]
    he = [t4b_all[s]["M6"]["reconstruction"]["h_E"]["rmse"] * 10.0 for s, _ in sc_names]
    for s, _ in sc_names:
        REG.reg(f"fig5c_hW_{s}", "Fig 5c", t4b_all[s]["M6"]["reconstruction"]["h_W"]["rmse"], "m", 3,
                f"json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.{s}.M6.reconstruction.h_W.rmse",
                f"{s}: h$_W$ 重构 RMSE（内部 ×10 → m，50 组 MC 合并，同一滤波架构）", convert=10.0)
    axc.bar(x - 0.18, hw, width=0.34, color="#0072B2", label="h$_W$ RMSE (m)")
    axc.bar(x + 0.18, he, width=0.34, color="#56B4E9", label="h$_E$ RMSE (m)")
    hr = g4["hazard_ratio_west_over_equal_count_random"]
    ci = g4["bootstrap_west_minus_rand_match_sq_err"]["ci95"]
    _z4a5 = A.z4a
    _tr5 = _z4a5["t4b/truth"].astype(np.float64)[:, int(_z4a5["t4b/n_warm"]):int(_z4a5["t4b/n_assim"]), 3]
    _mf5 = _z4a5["t4b/MC_full_core67/M6/mean"].astype(np.float64)[:, int(_z4a5["t4b/n_warm"]):int(_z4a5["t4b/n_assim"]), 3]
    _mw5 = _z4a5["t4b/MC_west_drop/M6/mean"].astype(np.float64)[:, int(_z4a5["t4b/n_warm"]):int(_z4a5["t4b/n_assim"]), 3]
    _mr5 = _z4a5["t4b/MC_rand_match_west/M6/mean"].astype(np.float64)[:, int(_z4a5["t4b/n_warm"]):int(_z4a5["t4b/n_assim"]), 3]
    _rf5 = np.sqrt(np.mean((_mf5 - _tr5) ** 2, axis=1))
    _rw5 = np.sqrt(np.mean((_mw5 - _tr5) ** 2, axis=1))
    _rr5 = np.sqrt(np.mean((_mr5 - _tr5) ** 2, axis=1))
    _rng5 = np.random.default_rng(20261212)
    _idx5 = _rng5.integers(0, _tr5.shape[0], size=(2000, _tr5.shape[0]))
    _bhr5 = (_rw5[_idx5].mean(axis=1) - _rf5[_idx5].mean(axis=1)) / (_rr5[_idx5].mean(axis=1) - _rf5[_idx5].mean(axis=1))
    hr_lo5, hr_hi5 = float(np.quantile(_bhr5, 0.025)), float(np.quantile(_bhr5, 0.975))
    REG.reg("fig5c_hazard_ratio", "Fig 5c", hr, "dimensionless", 2,
            "json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.hazard_ratio_west_over_equal_count_random",
            "West-Drop 相对等站数随机缺测的 h$_W$ 危害比")
    REG.reg("fig5c_hazard_ci_lo", "Fig 5c", hr_lo5, "dimensionless", 2,
            "calc:step6_exp4_osse_results.npz 50-group whole-cluster bootstrap(B=2000,seed=20261212) hazard_ratio q025",
            "危害比自身 95% 整簇自助 CI 下界")
    REG.reg("fig5c_hazard_ci_hi", "Fig 5c", hr_hi5, "dimensionless", 2,
            "calc:step6_exp4_osse_results.npz 50-group whole-cluster bootstrap(B=2000,seed=20261212) hazard_ratio q975",
            "危害比自身 95% 整簇自助 CI 上界")
    REG.reg("fig5c_dmse_ci_lo_m2", "Fig 5c", ci[0], "m^2", 2,
            "json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.bootstrap_west_minus_rand_match_sq_err.ci95.0",
            "West-Drop 减等站数随机缺测 ΔMSE 95% CI 下界（内部单位² ×100 → m²）", convert=100.0)
    REG.reg("fig5c_dmse_ci_hi_m2", "Fig 5c", ci[1], "m^2", 2,
            "json:results/audit/step6_exp4_exp5_audit.json#self_audit_gates.S6-G4_asymmetry_diagnostic.bootstrap_west_minus_rand_match_sq_err.ci95.1",
            "West-Drop 减等站数随机缺测 ΔMSE 95% CI 上界（内部单位² ×100 → m²）", convert=100.0)
    axc.set_ylim(0, 9.9)
    axc.text(0.985, 0.975,
             f"West-Drop: hazard ratio {hr:.1f}$\\times$ [{hr_lo5:.1f}, {hr_hi5:.1f}]\n"
             f"$\\Delta$MSE 95% CI [{REG.fmt('fig5c_dmse_ci_lo_m2')}, {REG.fmt('fig5c_dmse_ci_hi_m2')}] m$^2$\n"
             f"cluster bootstrap p < 0.0005",
             transform=axc.transAxes, fontsize=5.4, va="top", ha="right",
             linespacing=1.18,
             bbox=dict(boxstyle="round,pad=0.26", fc="white", ec="0.6", alpha=0.96))
    axc.set_xticks(x)
    axc.set_xticklabels([s for _, s in sc_names], fontsize=6.5)
    axc.set_ylabel("Reconstruction RMSE (m)")
    axc.legend(fontsize=6.0, frameon=True, facecolor="white", edgecolor="0.85",
               framealpha=1.0, loc="upper left", borderpad=0.28, handlelength=1.4,
               labelspacing=0.28, borderaxespad=0.35)
    _style_ax(axc)
    _panel(axc, "c")

    # ---------------- (d) 三大滤波架构韧性曲线 ----------------
    t4b = au6["track4b"]["results"]["scenarios"]
    grad = [("MC_full_core67", "Full"), ("MC_rand_50", "Rand 50%"),
            ("MC_hist_2020_2024", "Hist 2020–24"), ("MC_west_drop", "West-Drop"),
            ("MC_no_tao", "No-TAO")]
    for sysk, name, lsty in (("M6", "SD-NRO (IMM-CGNS)", "-o"),
                             ("M5", "SD-NRO (Single-Gauss)", "--s"),
                             ("M4", "SD-NRO (EnKF)", "-.^")):
        ys = [t4b[s][sysk]["reconstruction"]["h_W"]["rmse"] * 10.0 for s, _ in grad]
        for s, _ in grad:
            REG.reg(f"fig5d_hW_{sysk}_{s}", "Fig 5d",
                    t4b[s][sysk]["reconstruction"]["h_W"]["rmse"], "m", 3,
                    f"json:results/audit/step6_exp4_exp5_audit.json#track4b.results.scenarios.{s}.{sysk}.reconstruction.h_W.rmse",
                    f"{name} @ {s}: h$_W$ 重构 RMSE（内部 ×10 → m）", convert=10.0)
        axd.plot(range(5), ys, lsty, color=_c(axd, name), lw=1.2, ms=3.5, label=name)
    axd.set_xticks(range(5))
    axd.set_xticklabels(["Full", "Rand\n50%", "Hist\n2020–24", "West\ndrop", "No\nTAO"],
                        fontsize=6.8)
    axd.set_ylabel("h$_W$ reconstruction RMSE (m)")
    _lg5d, _ = _smart_legend(axd, fontsize=6.3, ncol=1, outside_ncol=2)
    _style_ax(axd)
    _panel(axd, "d", leg=_lg5d)

    save_fig(fig, FIGDIR / "fig5_tao_degradation_asymmetry")
    return fig


# ===========================================================================
# Fig 6 — 紧预算观测权衡、空间分异与真实数据消融
# ===========================================================================
def fig6(A):
    au6 = A.au6
    au7a = A.au7a
    tc = au7a["taskC"]
    leg_handles = [plt.Line2D([], [], color=cc, lw=1.4, label=nm)
                   for sk, nm, cc in STRAT7]
    fig = plt.figure(figsize=(W, 155 * MM), constrained_layout=True)
    _g6 = fig.add_gridspec(2, 2, hspace=0.16, wspace=0.16)
    axb = fig.add_subplot(_g6[0, 1])
    axd = fig.add_subplot(_g6[1, 1])

    # ---------------- (a) 单站边际信息空间分异 + k=5 经度带占比 ----------------
    sites = au6["exp5"]["marginal_table"]["sites"]
    gs = _g6[0, 0].subgridspec(2, 3, height_ratios=[2.1, 1.0], hspace=0.06, wspace=0.04)
    lons = np.array([float(s["lon_norm"]) for s in sites.values()])
    metrics = [("dtr_R_OI_internal", "OI-Trace"),
               ("dproj_enso", "CNOP-ENSO"),
               ("dproj_dec", "CNOP-Decoup.")]
    a_minis = []
    from matplotlib.ticker import MaxNLocator
    for j, (mk, mtlbl) in enumerate(metrics):
        ax = fig.add_subplot(gs[0, j])
        a_minis.append(ax)
        _col = ["#CC79A7", "#D55E00", "#0072B2"][j]
        # Strong-preconditioning marginal value over degraded base: B3 (solid) & B2 (open)
        v_b2 = np.array([float(s["regimes"]["B2"]["marginal_vs_base"][mk]) for s in sites.values()])
        v_b3 = np.array([float(s["regimes"]["B3"]["marginal_vs_base"][mk]) for s in sites.values()])
        ax.scatter(lons, v_b2, facecolors="none", edgecolors=_col, s=7, lw=0.6, alpha=0.65, label="B2")
        ax.scatter(lons, v_b3, c=_col, s=7, alpha=0.85, label="B3")
        ax.axvline(180.0, color="0.65", lw=0.5, ls=":")
        ax.set_title(mtlbl, fontsize=6.4)
        ax.set_xlim(115, 290)
        ax.set_xticks([140, 260])
        ax.yaxis.set_major_locator(MaxNLocator(3, prune=None))
        ax.tick_params(labelsize=5.6, pad=1.5, length=2)
        if j == 0:
            ax.set_ylabel("Marginal info vs base\n(B3 solid, B2 open)", fontsize=6.0)
        if j == 1:
            ax.set_xlabel("Longitude (°E)", fontsize=6.6)
        _style_ax(ax)
    axbar = fig.add_subplot(gs[1, :])
    st = tc["exp5_selection_region_stats_osse"]
    strat = [("P2", "OI-Trace", "P2_Trace_OI"), ("P4", "CNOP-ENSO", "P4_CNOP_ENSO"),
             ("P5a", "CNOP-Decoupling", "P5a_CNOP_Dec_pure")]
    x = np.arange(3)
    west = [st[k]["5"]["share_West"] for _, _, k in strat]
    east = [st[k]["5"]["share_East"] for _, _, k in strat]
    cen = [st[k]["5"]["share_Central"] for _, _, k in strat]
    eq = [st[k]["5"]["share_equatorial_absLat_le2.5"] for _, _, k in strat]
    for nm, _, k in strat:
        for kk in ("West", "Central", "East", "equatorial_absLat_le2.5"):
            REG.reg(f"fig6a_{k}_{kk}", "Fig 6a", st[k]["5"][f"share_{kk}"], "dimensionless", 3,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_selection_region_stats_osse.{k}.5.share_{kk}",
                    f"策略 {nm} k=5 经度带/赤道带选站占比")
    axbar.bar(x, west, width=0.5, color="#0072B2", label="West")
    axbar.bar(x, cen, bottom=west, width=0.5, color="#56B4E9", label="Central")
    axbar.bar(x, east, bottom=np.array(west) + np.array(cen), width=0.5,
              color="#D55E00", label="East")
    axbar.set_xticks(x)
    axbar.set_xticklabels(["OI-Trace", "CNOP-\nENSO", "CNOP-\nDecoupling"], fontsize=6.5)
    axbar.set_ylabel("k=5 lon-band share", fontsize=7)
    axbar.set_ylim(0, 1.62)
    axbar.set_yticks([0.0, 0.5, 1.0])
    axbar.legend(fontsize=5.8, frameon=False, ncol=3, loc="upper center",
                 columnspacing=1.0, handlelength=1.2, borderaxespad=0.15)
    axbar.tick_params(labelsize=6.5)
    _style_ax(axbar)
    a_minis[0].text(0.0, 1.20, "(a)", transform=a_minis[0].transAxes,
                    fontsize=9, fontweight="bold", va="bottom", ha="left",
                    clip_on=False, zorder=10)

    # ---------------- (b) 二维预报–重构 Pareto 权衡 ----------------
    pareto = tc["exp5_pareto_absolute_deltas"]
    for sk, nm, cc in STRAT7:
        key = _pareto_key(sk)
        e1 = pareto[key]["1"]
        e3 = pareto[key]["3"]
        x1 = e1["recon|h_W"]["dRMSE_vs_deg"] * 10.0
        y1 = e1["forecast|T_E|L6"]["dRMSE_vs_deg"]
        x3 = e3["recon|h_W"]["dRMSE_vs_deg"] * 10.0
        y3 = e3["forecast|T_E|L6"]["dRMSE_vs_deg"]
        REG.reg(f"fig6b_x_{sk}", "Fig 6b", e3["recon|h_W"]["dRMSE_vs_deg"], "m", 4,
                f"json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.{key}.3.recon|h_W.dRMSE_vs_deg",
                f"{nm} k=3: ΔRMSE(h$_W$) vs 退化基座（内部 ×10 → m，负=改善）", convert=10.0)
        REG.reg(f"fig6b_y_{sk}", "Fig 6b", e3["forecast|T_E|L6"]["dRMSE_vs_deg"], "K", 4,
                f"json:results/audit/step7a_reviewer2_audit.json#taskC.exp5_pareto_absolute_deltas.{key}.3.forecast|T_E|L6.dRMSE_vs_deg",
                f"{nm} k=3: ΔRMSE(T$_E$|L6) vs 退化基座（K，负=改善）")
        axb.annotate("", xy=(x3, y3), xytext=(x1, y1),
                     arrowprops=dict(arrowstyle="-", lw=0.7, color=cc, alpha=0.6))
        axb.scatter(x1, y1, s=14, facecolors="none", edgecolors=cc, linewidths=0.9, zorder=3)
        axb.scatter(x3, y3, s=26, color=cc, zorder=4)
    den = tc["den_significance_M6_OSSE"]["T_E|L6"]["den_rmse_scale"]
    REG.reg("fig6b_full_deg_gap", "Fig 6b", den, "K", 5,
            "json:results/audit/step7a_reviewer2_audit.json#taskC.den_significance_M6_OSSE.T_E|L6.den_rmse_scale",
            "full–deg gap（T$_E$|L6：退化 − 满编 RMSE 差）")
    axb.axhline(-den, color="0.5", lw=0.7, ls="--")
    axb.axhline(0, color="k", lw=0.6)
    axb.axvline(0, color="k", lw=0.6)
    axb.set_xlabel("$\\Delta$RMSE(h$_W$) vs degraded (m)  $\\leftarrow$ better")
    axb.set_ylabel("$\\Delta$RMSE(T$_E$|L6) (K)\n$\\downarrow$ better")
    axb.tick_params(labelsize=7)
    _smart_text(axb, f"open: k=1 · filled: k=3\nfull–deg gap = {den:.5f} K",
                fontsize=6.0, box=True)
    _style_ax(axb)
    _panel(axb, "b")

    # ---------------- (c) 全预算双面板曲线 ----------------
    gsc = _g6[1, 0].subgridspec(2, 1, hspace=0.06)
    axt = fig.add_subplot(gsc[0])
    axb2 = fig.add_subplot(gsc[1], sharex=axt)
    budgets = [1, 3, 5, 8, 10, 15]
    for sk, nm, cc in STRAT7:
        key = _pareto_key(sk)
        yf = [pareto[key][str(k)]["forecast|T_E|L6"]["dRMSE_vs_deg"] for k in budgets]
        yr = [pareto[key][str(k)]["recon|h_W"]["dRMSE_vs_deg"] * 10.0 for k in budgets]
        axt.plot(budgets, yf, "-o", color=cc, lw=1.0, ms=2.8, label=nm)
        axb2.plot(budgets, yr, "-o", color=cc, lw=1.0, ms=2.8)
    axt.axhline(-den, color="0.4", lw=0.8, ls="--")
    axt.set_ylabel("$\\Delta$RMSE(T$_E$|L6) (K)\n(dashed: full array)", fontsize=6.6)
    axt.tick_params(labelsize=6.5)
    hw_full_raw = au6["track4b"]["results"]["scenarios"]["MC_full_core67"]["M6"]["reconstruction"]["h_W"]["rmse"]
    hw_deg_raw = au6["track4b"]["results"]["scenarios"]["MC_hist_2020_2024"]["M6"]["reconstruction"]["h_W"]["rmse"]
    gap_hw = (hw_full_raw - hw_deg_raw) * 10.0
    REG.reg("fig6c_hW_full_deg_gap", "Fig 6c", hw_full_raw - hw_deg_raw, "m", 3,
            "calc:track4b MC_full_core67 − MC_hist_2020_2024 的 h_W RMSE（内部 ×10 → m）",
            f"满编−退化 h$_W$ RMSE 差 = {hw_full_raw*10:.3f} − {hw_deg_raw*10:.3f} = {gap_hw:.3f} m",
            convert=10.0)
    axb2.axhline(gap_hw, color="0.4", lw=0.8, ls="--")
    axb2.set_ylabel("$\\Delta$RMSE(h$_W$) (m)\n(dashed: full array)", fontsize=6.6)
    axb2.set_xlabel("Added-station budget k (stations)")
    axb2.tick_params(labelsize=6.5)
    _style_all(axt)
    _style_all(axb2)
    plt.setp(axt.get_xticklabels(), visible=False)
    axt.text(-0.13, 1.03, "(c)", transform=axt.transAxes, fontsize=9,
             fontweight="bold", va="bottom", ha="left", clip_on=False, zorder=10)

    # ---------------- (d) 1995–2010 真实数据去站再恢复消融（绝对 RMSE） ----------------
    r95 = au6["exp5"]["real_1995_2010"]["metrics"]
    ks = [1, 3, 5, 8, 10]
    for sk, nm, cc in STRAT7:
        key = _pareto_key(sk)
        te = [r95[key][str(k)]["T_E|L6"]["rmse"] for k in ks]
        axd.plot(ks, te, "-o", color=cc, lw=1.0, ms=2.8, label=nm)
        REG.reg(f"fig6d_TE_{sk}_k10", "Fig 6d", r95[key]["10"]["T_E|L6"]["rmse"], "K", 4,
                f"json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.{key}.10.T_E|L6.rmse",
                f"{nm} k=10: T$_E$|L6 绝对 RMSE（K）")
        REG.reg(f"fig6d_hW_{sk}_k10", "Fig 6d", r95[key]["10"]["recon"]["h_W"]["rmse"], "m", 3,
                f"json:results/audit/step6_exp4_exp5_audit.json#exp5.real_1995_2010.metrics.{key}.10.recon.h_W.rmse",
                f"{nm} k=10: h$_W$ 绝对 RMSE（内部 ×10 → m）", convert=10.0)
    axd.set_xlabel("Added-station budget k (stations)")
    axd.set_ylabel("T$_E$|L6 absolute RMSE (K)\n(dashed: h$_W$, right axis)", fontsize=7)
    axr = axd.twinx()
    for sk, nm, cc in STRAT7:
        key = _pareto_key(sk)
        hw = [r95[key][str(k)]["recon"]["h_W"]["rmse"] * 10.0 for k in ks]
        axr.plot(ks, hw, "--s", color=cc, lw=0.8, ms=2.2, alpha=0.55)
    axr.set_ylabel("h$_W$ absolute RMSE (m)", fontsize=7, color="0.35")
    axr.tick_params(labelsize=6.5, colors="0.35")
    _style_ax(axd)
    _panel(axd, "d")

    axd.set_ylim(0.814, 0.845)
    fig.legend(handles=leg_handles, loc="outside lower center", ncol=4,
               frameon=False, fontsize=5.9, handlelength=1.9, columnspacing=1.1,
               handletextpad=0.5)

    save_fig(fig, FIGDIR / "fig6_tight_budget_targeting_tradeoff")
    return fig


# ===========================================================================
# SI 附图
# ===========================================================================
def figS1(A):
    au4 = A.au4
    fig = plt.figure(figsize=(W, 150 * MM), constrained_layout=True)
    _gs1 = fig.add_gridspec(2, 2, hspace=0.16, wspace=0.16)
    axa = fig.add_subplot(_gs1[0, 0])
    axc = fig.add_subplot(_gs1[1, 0])
    axd = fig.add_subplot(_gs1[1, 1])

    # (a) BPF 合成孪生误差与 ESS 验证
    scenes = au4["part_a_bpf_benchmark"]["scenes"]
    labels = ["A", "B", "C", "D"]
    x = np.arange(4)
    for i, sysk in enumerate(("M4", "M5", "M6")):
        vals = [scenes[s]["metrics"][sysk]["mean_nrmse_vs_bpf"] for s in labels]
        for s, v in zip(labels, vals):
            REG.reg(f"figS1_nrmse_{sysk}_{s}", "Fig S1", v, "dimensionless", 4,
                    f"json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.{s}.metrics.{sysk}.mean_nrmse_vs_bpf",
                    f"Scene {s}: 相对 10k BPF 的平均 NRMSE")
        axa.bar(x + (i - 1) * 0.25, vals, width=0.23,
                color=["#E69F00", "#56B4E9", "#0072B2"][i],
                label={"M4": "SD-NRO (EnKF)", "M5": "SD-NRO (Single-Gauss)",
                       "M6": "SD-NRO (IMM-CGNS)"}[sysk])
    axa.axhline(0.03, color="#D55E00", lw=0.9, ls="--", label="3% reference")
    for i, s in enumerate(labels):
        med = scenes[s]["bpf_median_ess"]
        REG.reg(f"figS1_ess_{s}", "Fig S1", med, "particles", 0,
                f"json:results/audit/step4_exp2_audit.json#part_a_bpf_benchmark.scenes.{s}.bpf_median_ess",
                f"Scene {s}: BPF 中位 ESS")
        axa.text(i, 0.0535, f"ESS\n{med:.0f}", ha="center", va="bottom", fontsize=5.2,
                 linespacing=1.05)
    axa.set_xticks(x)
    axa.set_xticklabels([f"{s}\nmode {'A' if s in 'AB' else 'B'}" for s in labels],
                        fontsize=6.2)
    axa.set_ylabel("Mean NRMSE vs 10k BPF")
    axa.set_ylim(0, 0.080)
    _lgS1, _ = _smart_legend(axa, fontsize=5.8, ncol=2, outside_ncol=2)
    _style_ax(axa)
    _panel(axa, "a", leg=_lgS1)

    # (b) 四大经典 ENSO 个例回放
    cases = [("1997_98_super_elnino", "1997/98"),
             ("2015_16_mixed_elnino", "2015/16"),
             ("2021_22_triple_dip_year2", "2021–23"),
             ("2023_24_weak_so_strong_elnino_decoupling", "2023/24")]
    date_idx = {d.strftime("%Y-%m"): i for i, d in enumerate(A.dates)}
    inner = _gs1[0, 1].subgridspec(2, 2, hspace=0.09, wspace=0.05)
    b_axes = []
    for ci, (ck, clbl) in enumerate(cases):
        ax = fig.add_subplot(inner[ci // 2, ci % 2])
        b_axes.append(ax)
        mem = A.hind[f"case_{ck}_M6_members"]  # (n_starts, 100, 24, 6)
        mu = mem[:, :, :, 0].mean(axis=(0, 1))  # (24,) 集成平均 T_E(k)
        starts = [str(x) for x in A.hind[f"case_{ck}_start_dates"]]
        ax.plot(range(1, 25), mu, color="#0072B2", lw=1.1, label="SD-NRO (IMM-CGNS)")
        obs_t, obs_v = [], []
        for L in range(1, 25):
            vals_L = []
            for s in starts:
                t = (pd.Timestamp(s) + pd.DateOffset(months=L)).strftime("%Y-%m")
                if t in date_idx:
                    vals_L.append(A.A[date_idx[t], 0])
            if vals_L:
                obs_t.append(L)
                obs_v.append(float(np.mean(vals_L)))
        ax.plot(obs_t, obs_v, "k-", lw=1.1, label="Observed (start-mean)")
        if ci == 0:
            ax.legend(fontsize=4.8, frameon=True, facecolor="white", edgecolor="0.8",
                      framealpha=0.92, loc="upper right", handlelength=1.2, borderpad=0.2, labelspacing=0.18)
        ax.axhline(0, color="0.7", lw=0.5)
        ax.set_title(clbl, fontsize=6.5)
        ax.tick_params(labelsize=6.0, length=2,
                       labelleft=(ci % 2 == 0), labelbottom=(ci >= 2))
        if ci >= 2:
            ax.set_xlabel("Lead (months)", fontsize=6.3)
        if ci in (0, 2):
            ax.set_ylabel("T$_E$ (K)", fontsize=6.6)
        _style_ax(ax)
    b_axes[0].text(-0.30, 1.12, "(b)", transform=b_axes[0].transAxes, fontsize=9,
                   fontweight="bold", va="bottom", ha="left", clip_on=False)

    # (c) 前后半段小样本过拟合诊断
    pc = A.au7a["taskA"]["paired_comparisons_M6_minus_X"]
    halves = [("first_half_1995_2004", "1995–2004"), ("second_half_2005_2026", "2005–2026")]
    pairs = ["M6_minus_M1", "M6_minus_M2", "M6_minus_E1", "M6_minus_E2_tau1"]
    plbls = ["vs 2D Linear RO", "vs Static 5D RO", "vs Damped AR(1)", "vs 5D LIM"]
    x = np.arange(2)
    for pi, p in enumerate(pairs):
        pl = plbls[pi]
        vals, errs = [], []
        for hk, _ in halves:
            e = pc[hk][f"{p}|T_E|L6"]["dRMSE"]
            vals.append(e["mean"])
            errs.append((e["ci95"][1] - e["ci95"][0]) / 2)
            REG.reg(f"figS1_drmse_{p}_{hk}", "Fig S1", e["mean"], "K", 4,
                    f"json:results/audit/step7a_reviewer2_audit.json#taskA.paired_comparisons_M6_minus_X.{hk}.{p}|T_E|L6.dRMSE.mean",
                    f"前后半段过拟合诊断：{pl} T$_E$|L6 dRMSE")
        _oi_cols = ["#009E73", "#D55E00", "#7F7F7F", "#CC79A7"]
        axc.errorbar(x + (pi - 1.5) * 0.2, vals, yerr=errs, fmt="o", ms=3,
                     color=_oi_cols[pi], capsize=2, lw=0.9, label=pl)
    axc.axhline(0, color="k", lw=0.6)
    axc.set_xticks(x)
    axc.set_xticklabels([h for _, h in halves], fontsize=7)
    axc.set_ylabel("$\\Delta$RMSE T$_E$|L6 (K)")
    _lgS1c, _ = _smart_legend(axc, fontsize=6.0, ncol=2, outside_ncol=4)
    _style_ax(axc)
    _panel(axc, "c", leg=_lgS1c)

    # (d) 四大个例事件 RMSE
    ev = au4["evaluation"]["full_1995_2026"]["cases"]
    case_lbls = ["1997/98", "2015/16", "2021–23", "2023/24"]
    cks = [c for c, _ in cases]
    x = np.arange(4)
    for i, (sysk, nm) in enumerate((("M1", "2D Linear RO"), ("M2", "Static 5D RO"),
                                    ("M6", "SD-NRO (IMM-CGNS)"))):
        vals = [ev[ck]["models"][sysk]["T_E"]["rmse"] for ck in cks]
        axd.bar(x + (i - 1) * 0.25, vals, width=0.23, color=_c(axd, nm), label=nm)
    axd.set_xticks(x)
    axd.set_xticklabels(case_lbls, fontsize=6.4, rotation=18, ha="right")
    axd.set_ylabel("T$_E$ event RMSE (K)")
    _lgS1d, _ = _smart_legend(axd, fontsize=6.0, ncol=1, outside_ncol=3)
    _style_ax(axd)
    _panel(axd, "d", leg=_lgS1d)

    save_fig(fig, SIFIGDIR / "figS1_bpf_validation_and_hindcast_diag")
    return fig


def _point_labels(ax, xs, ys, texts, fontsize=6.0, color="k", marker_px=4.5):
    """点位标签避让：在 12 个候选偏移中选取不与已有标签/标记冲突的位置。"""
    from matplotlib.transforms import Bbox
    fig = ax.figure
    _ensure_canvas(fig)
    fig.canvas.draw()
    dpi = fig.dpi
    wpx = max(10.0, 0.62 * fontsize * len(str(max(texts, key=len))) * dpi / 72.0)
    hpx = 1.25 * fontsize * dpi / 72.0
    taken = []
    for x, y in zip(xs, ys):
        px, py = ax.transData.transform((x, y))
        taken.append(Bbox.from_bounds(px - marker_px, py - marker_px,
                                      2 * marker_px, 2 * marker_px))
    offs = [(0, 6.5), (6.5, 3), (-6.5, 3), (0, -6.5 - hpx), (8, 8), (-8, 8),
            (7, -6 - hpx), (-7, -6 - hpx), (0, 12), (0, -12 - hpx)]
    art = []
    for x, y, s in zip(xs, ys, texts):
        px, py = ax.transData.transform((x, y))
        best = None
        for dx, dy in offs:
            cx, cy = px + dx, py + dy + hpx / 2
            bb = Bbox.from_bounds(cx - wpx / 2, cy - hpx / 2, wpx, hpx)
            if not any(bb.overlaps(b) for b in taken):
                best = (dx, dy)
                taken.append(bb)
                break
        if best is None:
            best = offs[0]
            cx, cy = px + best[0], py + best[1] + hpx / 2
            taken.append(Bbox.from_bounds(cx - wpx / 2, cy - hpx / 2, wpx, hpx))
        art.append(ax.annotate(s, (x, y), textcoords="offset points",
                               xytext=best, fontsize=fontsize, color=color,
                               ha="center", va="center", zorder=8,
                               bbox=dict(boxstyle="round,pad=0.14", fc="white",
                                         ec="none", alpha=1.0)))
    return art


def figS2(A):
    au5 = A.au5
    fig, axes = plt.subplots(2, 2, figsize=(W, 150 * MM), constrained_layout=True)
    axa, axb, axc, axd = axes.ravel()
    keys = [f"{b}_{o}" for b in ("B1", "B2", "B3") for o in ("enso", "dec", "cvar")]
    _OBJ3 = {"enso": "ENSO", "dec": "Dec", "cvar": "CVaR"}
    klbl = [f"{k[:2]}\n{_OBJ3[k[3:]]}" for k in keys]

    # (a) 5D 消融
    ab = au5["ablation_5d"]
    x = np.arange(9)
    j6 = [ab[f"{k}_I_5D"]["J_6D"] for k in keys]
    j5 = [ab[f"{k}_I_5D"]["J_5D"] for k in keys]
    for k in keys:
        REG.reg(f"figS2_ratio5D_{k}", "Fig S2", ab[f"{k}_I_5D"]["ratio_5D_over_6D"],
                "dimensionless", 4,
                f"json:results/audit/step5_exp3_audit.json#ablation_5d.{k}_I_5D.ratio_5D_over_6D",
                f"{k}: J_5D / J_6D（5D 消融一致性）")
    axa.bar(x - 0.18, j6, width=0.34, color="#0072B2", label="6D (full state)")
    axa.bar(x + 0.18, j5, width=0.34, color="#56B4E9", label="5D (m$_W$ frozen)")
    axa.set_xticks(x)
    axa.set_xticklabels(klbl, fontsize=6.6)
    axa.set_ylabel("CNOP-I $J_I$\n(K$^2$ ENSO/CVaR; dimless Dec.)", fontsize=7.8)
    _lg_axa, _ = _smart_legend(axa, fontsize=6.2, ncol=1, outside_ncol=2)
    _style_ax(axa)
    _panel(axa, "a", leg=_lg_axa)

    # (b) Static 5D RO 消融
    ab2 = au5["ablation_m2"]
    jm6 = [au5["oos"][f"{k}_I"]["is"] for k in keys]
    jm2 = [ab2[f"M2_{k}_I"]["J"] for k in keys]
    axb.bar(x - 0.18, jm6, width=0.34, color="#0072B2", label="SD-NRO (IMM-CGNS)")
    axb.bar(x + 0.18, jm2, width=0.34, color="#D55E00", label="Static 5D RO")
    axb.set_xticks(x)
    axb.set_xticklabels(klbl, fontsize=6.6)
    axb.set_ylabel("CNOP-I $J_I$\n(K$^2$ ENSO/CVaR; dimless Dec.)", fontsize=7.8)
    _lg_axb, _ = _smart_legend(axb, fontsize=6.2, ncol=1, outside_ncol=2)
    _style_ax(axb)
    _panel(axb, "b", leg=_lg_axb)

    # (c) Posterior Mode B 稳健性（M6B 仅覆盖 enso/dec 两类目标）
    rb = au5["robustness_m6b"]
    keys_b = [k for k in keys if f"M6B_{k}_I" in rb]
    x = np.arange(9)
    jA = [au5["oos"][f"{k}_I"]["is"] for k in keys]
    jB = [rb[f"M6B_{k}_I"]["J"] if f"M6B_{k}_I" in rb else np.nan for k in keys]
    axc.bar(x - 0.18, jA, width=0.34, color="#0072B2", label="Mode A")
    axc.bar(x + 0.18, jB, width=0.34, color="#56B4E9", label="Mode B")
    axc.set_xticks(x)
    axc.set_xticklabels(klbl, fontsize=6.6)
    axc.set_ylabel("CNOP-I $J_I$\n(K$^2$ ENSO/CVaR; dimless Dec.)", fontsize=7.8)
    axc.text(0.985, 0.96, "Mode B CVaR: not evaluated", transform=axc.transAxes,
             fontsize=5.4, ha="right", va="top", color="0.35",
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="0.8", alpha=0.9))
    _lg_axc, _ = _smart_legend(axc, fontsize=6.2, ncol=1, outside_ncol=2)
    _style_ax(axc)
    _panel(axc, "c", leg=_lg_axc)

    # (d) B_I / B_P 半径扫描
    rs = au5["radius_scan"]
    ri = [rs["radius_I_0.3"], rs["radius_I_0.5"], rs["radius_I_0.8"]]
    rp = [rs["radius_P_1.0"], rs["radius_P_1.5"], rs["radius_P_2.0"]]
    for r, v in zip((0.3, 0.5, 0.8), ri):
        REG.reg(f"figS2_radiusI_{r}", "Fig S2", v, "K^2", 4,
                f"json:results/audit/step5_exp3_audit.json#radius_scan.radius_I_{r}",
                f"B_I 半径扫描 r={r}")
    for r, v in zip((1.0, 1.5, 2.0), rp):
        REG.reg(f"figS2_radiusP_{r}", "Fig S2", v, "K^2", 5,
                f"json:results/audit/step5_exp3_audit.json#radius_scan.radius_P_{r}",
                f"B_P 半径扫描 r={r}")
    axd.plot([0.3, 0.5, 0.8], ri, "-o", color="#0072B2", lw=1.2, label="$B_I$ scan")
    axd.plot([1.0, 1.5, 2.0], rp, "-s", color="#D55E00", lw=1.2, label="$B_P$ scan")
    axd.set_xlabel("Trust radius (internal norm units)")
    axd.set_ylabel("Optimized ENSO objective $J$ (K$^2$)")
    _lg_axd, _ = _smart_legend(axd, fontsize=6.2, ncol=1, outside_ncol=2)
    _style_ax(axd)
    _panel(axd, "d", leg=_lg_axd)

    save_fig(fig, SIFIGDIR / "figS2_cnop_ablations_and_radius")
    return fig


def figS3(A):
    au6 = A.au6
    fig, axes = plt.subplots(1, 2, figsize=(W, 100 * MM), constrained_layout=True)
    axa, axb = axes
    top15 = au6["exp5"]["backbone_5A"]["top15"]

    sites = au6["exp5"]["marginal_table"]["sites"]
    for sid, s in sites.items():
        axa.scatter(float(s["lon_norm"]), float(s["lat"]), s=4, color="0.85", zorder=1)
    for t in top15:
        axa.scatter(t["lon_norm"], t["lat"], s=30, color="#0072B2",
                    edgecolors="k", linewidths=0.4, zorder=3)
    axa.axvline(180, color="0.4", lw=0.7, ls="--")
    axa.axvline(205, color="0.4", lw=0.7, ls="--")
    axa.axhspan(-2.5, 2.5, color="#0072B2", alpha=0.08, lw=0)
    axa.set_xlim(115, 290)
    axa.set_ylim(-14, 14)
    axa.set_xlabel("Longitude (°E)")
    axa.set_ylabel("Latitude (°)")
    axa.set_title("Frequency-weighted static backbone (Top-15)", fontsize=8, pad=8)
    _style_all(axa)
    _point_labels(axa, [t["lon_norm"] for t in top15], [t["lat"] for t in top15],
                  [str(t["rank"]) for t in top15], fontsize=6.0, color="#004a75")
    axa.text(-0.055, 1.08, "(a)", transform=axa.transAxes, fontsize=9,
             fontweight="bold", va="bottom", ha="left", clip_on=False)

    ranks = [t["rank"] for t in top15]
    vals = [t["standalone_dtr_R_OI"] for t in top15]
    ids = [t["site_id"] for t in top15]
    REG.reg("figS3_top1_dtr", "Fig S3", top15[0]["standalone_dtr_R_OI"], "internal h unit$^2$", 3,
            "json:results/audit/step6_exp4_exp5_audit.json#exp5.backbone_5A.top15.0.standalone_dtr_R_OI",
            "Top-1 静态骨干站的 standalone tr(R_OI) 缩减")
    axb.bar(ranks, vals, color="#0072B2", width=0.6)
    axb.set_xticks(ranks)
    axb.set_xticklabels([f"R{r}" for r in ranks], fontsize=6.2, rotation=90)
    axb.set_ylabel("Standalone tr($R_{OI}$) reduction\n(h unit$^2$; 1 unit$^2$ = 100 m$^2$)", fontsize=7.6)
    axb.set_xlabel("Station rank (R1–R15)")
    _style_ax(axb)
    _panel(axb, "b")

    save_fig(fig, SIFIGDIR / "figS3_static_backbone_top15")
    return fig


def figS4(A):
    au6 = A.au6
    cf = au6["exp5"]["counterfactual"]["metrics"]
    fig, axes = plt.subplots(1, 2, figsize=(W, 118 * MM), constrained_layout=True)
    axa, axb = axes
    ks = [3, 5, 8]
    x = np.arange(len(STRAT7))
    for ki, k in enumerate(ks):
        hwx = [cf[_pareto_key(s)][str(k)]["recon"]["h_W"]["rmse"] * 10.0 for s, _, _ in STRAT7]
        mwx = [cf[_pareto_key(s)][str(k)]["recon"]["m_W"]["rmse"] * 10.0 for s, _, _ in STRAT7]
        for i, (s, nm, _) in enumerate(STRAT7):
            REG.reg(f"figS4_hW_{s}_k{k}", "Fig S4",
                    cf[_pareto_key(s)][str(k)]["recon"]["h_W"]["rmse"], "m", 3,
                    f"json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.{_pareto_key(s)}.{k}.recon.h_W.rmse",
                    f"2020–24 半合成反事实（GODAS proxy）{nm} k={k}: h$_W$ 绝对 RMSE（内部 ×10 → m）",
                    convert=10.0)
            REG.reg(f"figS4_mW_{s}_k{k}", "Fig S4",
                    cf[_pareto_key(s)][str(k)]["recon"]["m_W"]["rmse"], "m", 3,
                    f"json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.{_pareto_key(s)}.{k}.recon.m_W.rmse",
                    f"2020–24 半合成反事实（GODAS proxy）{nm} k={k}: m$_W$ 绝对 RMSE（内部 ×10 → m）",
                    convert=10.0)
        axa.bar(x + (ki - 1) * 0.25, hwx, width=0.23, alpha=0.4 + 0.3 * ki,
                color=[c for _, _, c in STRAT7], label=f"k={k}")
        axb.bar(x + (ki - 1) * 0.25, mwx, width=0.23, alpha=0.4 + 0.3 * ki,
                color=[c for _, _, c in STRAT7])
    hw_deg = cf["deg"]["recon"]["h_W"]["rmse"] * 10.0
    hw_full = cf["full_proxy"]["recon"]["h_W"]["rmse"] * 10.0
    mw_deg = cf["deg"]["recon"]["m_W"]["rmse"] * 10.0
    mw_full = cf["full_proxy"]["recon"]["m_W"]["rmse"] * 10.0
    REG.reg("figS4_hW_deg", "Fig S4", cf["deg"]["recon"]["h_W"]["rmse"], "m", 3,
            "json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.deg.recon.h_W.rmse",
            "退化基座 h$_W$ 绝对 RMSE（内部 ×10 → m）", convert=10.0)
    REG.reg("figS4_hW_full", "Fig S4", cf["full_proxy"]["recon"]["h_W"]["rmse"], "m", 3,
            "json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.full_proxy.recon.h_W.rmse",
            "GODAS proxy 满编参照 h$_W$ 绝对 RMSE（内部 ×10 → m）", convert=10.0)
    REG.reg("figS4_mW_deg", "Fig S4", cf["deg"]["recon"]["m_W"]["rmse"], "m", 3,
            "json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.deg.recon.m_W.rmse",
            "退化基座 m$_W$ 绝对 RMSE（内部 ×10 → m）", convert=10.0)
    REG.reg("figS4_mW_full", "Fig S4", cf["full_proxy"]["recon"]["m_W"]["rmse"], "m", 3,
            "json:results/audit/step6_exp4_exp5_audit.json#exp5.counterfactual.metrics.full_proxy.recon.m_W.rmse",
            "GODAS proxy 满编参照 m$_W$ 绝对 RMSE（内部 ×10 → m）", convert=10.0)
    for ax, ref_deg, ref_full, ylbl in ((axa, hw_deg, hw_full, "h$_W$ absolute RMSE (m)"),
                                        (axb, mw_deg, mw_full, "m$_W$ absolute RMSE (m)")):
        ax.axhline(ref_deg, color="#D55E00", lw=0.9, ls="--")
        ax.axhline(ref_full, color="k", lw=0.9, ls=":")
        ax.set_xticks(x)
        ax.set_xticklabels([n for _, n, _ in STRAT7], rotation=90, fontsize=6.5)
        ax.set_ylabel(ylbl)
        _style_ax(ax)
    handles, labels = axa.get_legend_handles_labels()
    handles += [plt.Line2D([], [], color="#D55E00", lw=0.9, ls="--",
                           label="degraded base (dashed)"),
                plt.Line2D([], [], color="k", lw=0.9, ls=":",
                           label="GODAS-proxy full (dotted)")]
    labels += ["degraded base (dashed)", "GODAS-proxy full (dotted)"]
    _lgS4, _ = _smart_legend(axa, handles, labels, fontsize=5.6, ncol=2, outside_ncol=3)
    _panel(axa, "a", leg=_lgS4)
    _panel(axb, "b")

    save_fig(fig, SIFIGDIR / "figS4_counterfactual_2020_2024_proxy")
    return fig


FIG_FUNCS = {
    "fig1": fig1, "fig2": fig2, "fig3": fig3, "fig4": fig4, "fig5": fig5, "fig6": fig6,
    "figS1": figS1, "figS2": figS2, "figS3": figS3, "figS4": figS4,
}

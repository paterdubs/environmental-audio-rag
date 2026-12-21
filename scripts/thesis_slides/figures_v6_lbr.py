"""Hình LBR cho bộ slide hội đồng v6, vẽ từ dự đoán ngoài mẫu đã lưu trên tập phát triển.

Nguồn: xác suất ngoài mẫu của hệ cơ sở (`sed_oof_B0_h5_*`, như `fit_lbr_oof.load`), hộp cSEBB
(`candidate_boxes`, điểm từ 0,5), sự kiện hệ cơ sở (`fit_lbr_oof.baseline_events`: ngưỡng chọn
trên các fold còn lại) và sự kiện LBR chính đã xuất (`sed_lbr_oofevents_*`). Không đọc tập kiểm
tra, không huấn luyện, không chấm lại mô hình.

- `y11_lbr_steps.png`: bốn bước của LBR trên một đoạn thật (S-0156, lớp `bells`, giây 18–42).
- `y12_lbr_refine.png`: S-0443 (`workshop`): hộp hệ cơ sở có đủ nhưng lệch biên, LBR dời biên.
- `y13_lbr_rescore.png`: S-0156: hệ cơ sở bỏ một hộp đúng có điểm dưới ngưỡng và giữ hộp lệch
  biên; LBR giữ đúng năm hộp.

Hai bản ghi do nhóm chọn để minh họa (bản ghi LBR làm tốt), không đại diện cho mọi bản ghi; số
tổng hợp nằm ở slide bước ngoặt và slide kết quả. Mỗi hình kiểm số hộp khớp bằng
`event_counts_per_recording` (cùng tiêu chí với F1 theo sự kiện) trước khi vẽ.

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures_v6
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Rectangle
from matplotlib.ticker import FuncFormatter

from scripts.thesis_slides.figures import BLUE, GRAY, GREEN, NAVY, RED, TEXT
from scripts.thesis_slides.figures_v5 import BG, LINE

ROOT = Path(__file__).resolve().parents[2]
OOF_RUN = ROOT / "ml/runs/sed_oof_B0_h5_20261008T130849Z"
LBR_EVENTS = ROOT / ("ml/runs/sed_lbr_oofevents_sed_lbr_B0_20261109T172809Z_f1_20261110T062901Z"
                     "/events.json")
SANS = {"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"]}
COLLAR_S = 0.2
CURVE = "#B9C6D6"
DROP = "#D5DCE5"


@dataclass(frozen=True)
class Example:
    recording: str
    class_id: str
    duration: float
    times: np.ndarray
    curve: np.ndarray
    reference: list[tuple[float, float]]
    candidates: list[tuple[float, float, float]]
    baseline: list[tuple[float, float]]
    lbr: list[tuple[float, float]]
    threshold: float


def _match(ref: list[tuple[float, float]], est: list[tuple[float, float]]) -> list[bool]:
    """Cờ khớp cho từng hộp `est` theo tiêu chí F1 theo sự kiện (collar 0,2 s ở biên đầu,
    max(0,2 s; 20% độ dài) ở biên cuối), ghép một-một theo thứ tự thời gian."""
    used, flags = set(), []
    for onset, offset in est:
        hit = False
        for i, (r0, r1) in enumerate(ref):
            if i in used:
                continue
            if abs(onset - r0) <= COLLAR_S and abs(offset - r1) <= max(COLLAR_S, 0.2 * (r1 - r0)):
                used.add(i)
                hit = True
                break
        flags.append(hit)
    return flags


def load_examples(recordings: tuple[str, ...]) -> dict[str, Example]:
    from ml.evaluation.sed_metrics import event_counts_per_recording
    from ml.postprocessing.boundary_refine import LbrConfig, candidate_boxes
    from ml.postprocessing.lbr_crossfit import select_threshold
    from scripts import select_sebb_cv as sebb_cv
    from scripts.fit_lbr_oof import baseline_events, load, objectives, sebb_params

    ctx = load(OOF_RUN)
    params = sebb_params(OOF_RUN)
    objective = objectives(ctx)["f1"]
    b0 = baseline_events(ctx, params, {"f1": objective})["f1"]
    lbr = json.loads(LBR_EVENTS.read_text(encoding="utf-8"))
    boxes = candidate_boxes(ctx["probabilities"], class_ids=ctx["class_ids"],
                            frame_rate=ctx["frame_rate"], params=params, min_score=0.0)
    out = {}
    for rec in recordings:
        refs = ctx["reference"][rec]
        class_id = refs[0]["event_label"]
        k = ctx["folds"][rec]
        fit = [r for r in ctx["recordings"] if ctx["folds"][r] != k]
        idx = [i for i, b in enumerate(boxes) if ctx["folds"][b.recording_id] != k]
        threshold = select_threshold([boxes[i] for i in idx],
                                     np.array([boxes[i].score for i in idx]),
                                     tuple(sebb_cv.LAMBDAS), objective, fit)
        probs = ctx["probabilities"][rec]
        col = list(ctx["class_ids"]).index(class_id)
        rate = ctx["frame_rate"]
        cands = candidate_boxes({rec: probs}, class_ids=ctx["class_ids"], frame_rate=rate,
                                params=params, min_score=LbrConfig().min_box_score)
        ex = Example(
            recording=rec, class_id=class_id, duration=ctx["durations"][rec],
            times=np.arange(probs.shape[0]) / rate, curve=probs[:, col],
            reference=sorted((e["onset"], e["offset"]) for e in refs
                             if e["event_label"] == class_id),
            candidates=sorted((b.onset_s, b.offset_s, b.score) for b in cands
                              if b.class_id == class_id),
            baseline=sorted((e["onset"], e["offset"]) for e in b0[rec]
                            if e["event_label"] == class_id),
            lbr=sorted((e["onset_s"], e["offset_s"]) for e in lbr[rec]
                       if e["class_id"] == class_id),
            threshold=float(threshold))
        # Hình chỉ vẽ một lớp: kiểm bản ghi chỉ có lớp đó, và số hộp khớp trùng bộ đếm chuẩn.
        assert {e["event_label"] for e in refs} == {class_id}, rec
        counts = event_counts_per_recording(
            {rec: refs}, {rec: [{"event_label": class_id, "onset": a, "offset": b}
                                for a, b in ex.baseline]}, event_label_list=[class_id])
        assert counts[rec][2] == sum(_match(ex.reference, ex.baseline)), rec
        counts = event_counts_per_recording(
            {rec: refs}, {rec: [{"event_label": class_id, "onset": a, "offset": b}
                                for a, b in ex.lbr]}, event_label_list=[class_id])
        assert counts[rec][2] == sum(_match(ex.reference, ex.lbr)), rec
        out[rec] = ex
    return out


def _vn(value: float, decimals: int = 2) -> str:
    text = f"{abs(value):.{decimals}f}".replace(".", ",")
    return ("−" if value < 0 else "") + text


def _save(fig, path: Path) -> None:
    fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor=BG)
    plt.close(fig)


def _lane(ax, y: float, spans, *, colors, h: float = 0.62, edges=None, styles=None) -> None:
    for i, (onset, offset) in enumerate(spans):
        ax.add_patch(Rectangle((onset, y - h / 2), offset - onset, h, facecolor=colors[i],
                               edgecolor=(edges or [None] * len(spans))[i] or "none",
                               linewidth=2, linestyle=(styles or ["-"] * len(spans))[i]))


def _lane_axes(ax, labels: list[str], duration: float, xlim=None) -> None:
    ax.set_xlim(*(xlim or (0, duration)))
    ax.set_ylim(len(labels) - 0.5, -0.5)
    ax.set_yticks(range(len(labels)), labels, fontsize=19, color=NAVY, fontweight="bold")
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", labelsize=16)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(LINE)
    for row in range(len(labels)):
        ax.axhspan(row - 0.4, row + 0.4, color="#F1F4F8", zorder=0, linewidth=0)


# ---------------------------------------------------------------- bốn bước


def _overlaps(a: tuple[float, float], b: tuple[float, float]) -> bool:
    return min(a[1], b[1]) > max(a[0], b[0])


def steps_figure(ex: Example, path: Path, window: tuple[float, float] = (19.5, 42.5)) -> None:
    """Bốn ô cùng một đoạn thật: hộp ứng viên → đặc trưng quanh biên → dời biên → giữ / bỏ."""
    lo, hi = window
    inside = [c for c in ex.candidates if c[0] >= lo and c[1] <= hi]
    refined = [s for s in ex.lbr if s[0] >= lo and s[1] <= hi]
    kept = [c for c in inside if any(_overlaps(c[:2], r) for r in refined)]
    dropped = [c for c in inside if c not in kept]
    mask = (ex.times >= lo) & (ex.times <= hi)
    titles = ["1. Hộp ứng viên\n(cSEBB, điểm ≥ 0,5)", "2. Đọc xác suất\nquanh mỗi biên",
              "3. Bộ tinh chỉnh\ndời biên", "4. Bộ chấm lại\ngiữ hay bỏ"]
    with plt.rc_context(SANS):
        fig, axes = plt.subplots(1, 4, figsize=(12.3, 3.9), facecolor=BG,
                                 gridspec_kw={"wspace": 0.28})
        for i, ax in enumerate(axes):
            ax.set_facecolor(BG)
            ax.fill_between(ex.times[mask], 0, ex.curve[mask], color=CURVE, linewidth=0)
            for r0, r1 in ex.reference:
                if r0 >= lo and r1 <= hi:
                    ax.add_patch(Rectangle((r0, 1.12), r1 - r0, 0.1, color=NAVY))
            ax.set_xlim(lo, hi)
            ax.set_ylim(-0.85, 1.62)
            ax.axis("off")
            ax.set_title(titles[i], fontsize=18, color=GREEN if i >= 2 else NAVY,
                         fontweight="bold", pad=6, linespacing=1.15)
        axes[0].text(lo, 1.28, "nhãn gốc", fontsize=14, color=NAVY, va="bottom")
        for a, b, score in inside:
            axes[0].add_patch(Rectangle((a, -0.42), b - a, 0.28, color=GRAY))
            axes[0].text((a + b) / 2, -0.5, _vn(score, 2), ha="center", va="top", fontsize=14,
                         color=TEXT)
        # 2: cửa sổ ±4 s quanh biên đầu của một hộp; chấm mỗi 0,4 s cho dễ nhìn (mô hình đọc
        # mỗi 0,08 s)
        a0 = kept[-1][0]
        grid = np.arange(a0 - 4, a0 + 4.001, 0.4)
        axes[1].axvspan(a0 - 4, a0 + 4, ymin=0.3, color="#FFF4D6", zorder=0)
        axes[1].plot(grid, np.interp(grid, ex.times, ex.curve), "o", color=NAVY, ms=4.5)
        axes[1].axvline(a0, ymin=0.3, color=GRAY, lw=2, ls="--")
        axes[1].text((lo + hi) / 2, -0.25, "cửa sổ ±4 s quanh biên\n→ 147 đặc trưng",
                     ha="center", va="top", fontsize=14, color=TEXT, linespacing=1.3)
        # 3: hộp cũ (xám nhạt) và hộp sau khi dời (xanh lá)
        for a, b, _ in kept:
            axes[2].add_patch(Rectangle((a, -0.2), b - a, 0.22, color=DROP))
        for c, d in refined:
            axes[2].add_patch(Rectangle((c, -0.5), d - c, 0.22, color=GREEN))
        axes[2].text(lo, -0.62, "xám: trước · xanh: sau", fontsize=13, color=GRAY, va="top")
        # 4: hộp giữ (xanh lá) và hộp bỏ (viền đỏ đứt)
        for a, b, _ in dropped:
            axes[3].add_patch(Rectangle((a, -0.42), b - a, 0.28, facecolor="none",
                                        edgecolor=RED, lw=2, ls="--"))
            axes[3].text((a + b) / 2, -0.5, "bỏ", ha="center", va="top", fontsize=15,
                         color=RED, fontweight="bold")
        for c, d in refined:
            axes[3].add_patch(Rectangle((c, -0.42), d - c, 0.28, color=GREEN))
            axes[3].text((c + d) / 2, -0.5, "giữ", ha="center", va="top", fontsize=15,
                         color=GREEN, fontweight="bold")
        for left, right in zip(axes[:-1], axes[1:], strict=True):
            a, b = left.get_position(), right.get_position()
            y = a.y0 + 0.55 * a.height
            fig.add_artist(FancyArrowPatch((a.x1 + 0.004, y), (b.x0 - 0.004, y),
                                           transform=fig.transFigure, arrowstyle="-|>",
                                           color=GRAY, lw=2.5, mutation_scale=22))
        _save(fig, path)


# ---------------------------------------------------------------- ví dụ sửa biên


def _marks(ax, row: float, spans, flags) -> None:
    for (a, b), ok in zip(spans, flags, strict=True):
        ax.text((a + b) / 2, row, "khớp" if ok else "lệch", ha="center", va="center",
                fontsize=14, color="white", fontweight="bold")


def refine_figure(ex: Example, path: Path, zooms: tuple[int, int] = (0, 3)) -> None:
    """Trên: cả bản ghi, ba làn (nhãn, hệ cơ sở, LBR). Dưới: phóng to hai biên đầu."""
    b_flags = _match(ex.reference, ex.baseline)
    l_flags = _match(ex.reference, ex.lbr)
    with plt.rc_context(SANS):
        fig = plt.figure(figsize=(12.3, 5.4), facecolor=BG)
        grid = fig.add_gridspec(2, 2, height_ratios=[1.05, 1], hspace=0.55, wspace=0.18)
        top = fig.add_subplot(grid[0, :])
        labels = ["Nhãn gốc", "Hệ cơ sở", "LBR chính"]
        _lane_axes(top, labels, ex.duration)
        _lane(top, 0, ex.reference, colors=[NAVY] * len(ex.reference))
        _lane(top, 1, ex.baseline, colors=[BLUE if ok else RED for ok in b_flags])
        _lane(top, 2, ex.lbr, colors=[GREEN] * len(ex.lbr))
        _marks(top, 1, ex.baseline, b_flags)
        _marks(top, 2, ex.lbr, l_flags)
        for row, flags in ((1, b_flags), (2, l_flags)):
            top.text(ex.duration + 2, row, f"{sum(flags)}/{len(ex.reference)} khớp",
                     va="center", fontsize=19, fontweight="bold",
                     color=GREEN if row == 2 else RED)
        top.set_xlabel("giây", fontsize=15, color=GRAY)
        for z, i in enumerate(zooms):
            ax = fig.add_subplot(grid[1, z])
            ref, base, new = ex.reference[i][0], ex.baseline[i][0], ex.lbr[i][0]
            lo, hi = ref - 1.6, ref + 1.6
            m = (ex.times >= lo) & (ex.times <= hi)
            ax.fill_between(ex.times[m], 0, ex.curve[m], color=CURVE, linewidth=0)
            ax.axvspan(ref - COLLAR_S, ref + COLLAR_S, color="#FFF4D6", zorder=0)
            ax.axvline(ref, color=NAVY, lw=3)
            ax.axvline(base, color=RED, lw=3, ls="--")
            ax.axvline(new, color=GREEN, lw=3)
            ax.set_xlim(lo, hi)
            ax.set_ylim(0, 1.25)
            ax.set_yticks([])
            ax.tick_params(axis="x", labelsize=14)
            ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _p: _vn(v, 1)))
            for side in ("top", "right", "left"):
                ax.spines[side].set_visible(False)
            ax.set_title(f"Biên đầu sự kiện {i + 1}: lệch {_vn(base - ref)} s → "
                         f"{_vn(new - ref)} s", fontsize=17, color=NAVY, fontweight="bold",
                         loc="left")
        handles = [Rectangle((0, 0), 1, 1, color=c) for c in ("#FFF4D6", NAVY, RED, GREEN)]
        fig.legend(handles, ["dung sai ±0,2 s", "biên theo nhãn", "biên hệ cơ sở",
                             "biên sau LBR"], loc="lower center", ncol=4, frameon=False,
                   fontsize=15, bbox_to_anchor=(0.5, -0.07))
        _save(fig, path)


# ---------------------------------------------------------------- ví dụ chấm lại


def rescore_figure(ex: Example, path: Path) -> None:
    """Đường xác suất, hộp ứng viên kèm điểm, hệ cơ sở (giữ nếu điểm ≥ ngưỡng), LBR chính."""
    b_flags = _match(ex.reference, ex.baseline)
    l_flags = _match(ex.reference, ex.lbr)
    kept = {(round(a, 2), round(b, 2)) for a, b in ex.baseline}
    dropped = [(a, b, s) for a, b, s in ex.candidates
               if (round(a, 2), round(b, 2)) not in kept]
    best = max((c for c in dropped if c[1] - c[0] > 2), key=lambda c: c[2])
    with plt.rc_context(SANS):
        fig, (curve, lanes) = plt.subplots(2, 1, figsize=(12.3, 5.0), facecolor=BG, sharex=True,
                                           gridspec_kw={"height_ratios": [0.8, 2.2],
                                                        "hspace": 0.08})
        curve.fill_between(ex.times, 0, ex.curve, color=CURVE, linewidth=0)
        curve.set_ylim(0, 1.05)
        curve.axis("off")
        curve.text(-0.012 * ex.duration, 0.45, "Xác suất", ha="right", va="center",
                   fontsize=19, color=GRAY, fontweight="bold")
        labels = ["Nhãn gốc", "Hộp ứng viên", "Hệ cơ sở", "LBR chính"]
        _lane_axes(lanes, labels, ex.duration)
        _lane(lanes, 0, ex.reference, colors=[NAVY] * len(ex.reference))
        _lane(lanes, 1, [(a, b) for a, b, _ in ex.candidates],
              colors=[GRAY] * len(ex.candidates))
        for a, b, score in ex.candidates:
            if b - a > 2:
                lanes.text((a + b) / 2, 1, _vn(score, 3), ha="center", va="center",
                           fontsize=13, color="white", fontweight="bold")
        _lane(lanes, 2, ex.baseline, colors=[BLUE if ok else RED for ok in b_flags])
        _lane(lanes, 2, [best[:2]], colors=["none"], edges=[RED], styles=["--"])
        lanes.text((best[0] + best[1]) / 2, 2, f"{_vn(best[2], 3)} < {_vn(ex.threshold, 1)}\nbỏ",
                   ha="center", va="center", fontsize=12.5, color=RED, fontweight="bold",
                   linespacing=1.1)
        _marks(lanes, 2, ex.baseline, b_flags)
        _lane(lanes, 3, ex.lbr, colors=[GREEN] * len(ex.lbr))
        _marks(lanes, 3, ex.lbr, l_flags)
        for row, flags in ((2, b_flags), (3, l_flags)):
            lanes.text(ex.duration + 1, row, f"{sum(flags)}/{len(ex.reference)} khớp",
                       va="center", fontsize=19, fontweight="bold",
                       color=GREEN if row == 3 else RED)
        lanes.set_xlabel("giây", fontsize=15, color=GRAY)
        _save(fig, path)


def lbr_figures(out: Path) -> dict[str, Example]:
    examples = load_examples(("S-0156", "S-0443"))
    steps_figure(examples["S-0156"], out / "y11_lbr_steps.png")
    refine_figure(examples["S-0443"], out / "y12_lbr_refine.png")
    rescore_figure(examples["S-0156"], out / "y13_lbr_rescore.png")
    return examples


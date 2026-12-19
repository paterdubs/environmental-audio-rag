"""Hình ví dụ LBR trên một hộp thật: đặc trưng quanh hai biên và biên trước/sau khi tinh chỉnh.

Chỉ đọc dự đoán ngoài mẫu của hệ cơ sở trên tập phát triển (`predictions/dev.npz` của run OOF) và
sự kiện LBR chính đã xuất cho chính các bản ghi đó; không đọc tập kiểm tra. Hộp đầu vào là hộp
cSEBB có điểm từ `min_box_score` trở lên, đúng như bước LBR nhận; cửa sổ ±`window_s` và bước
`step_s` lấy từ `LbrConfig`, nên hình vẽ đúng các điểm mà bộ tinh chỉnh đọc.

Ví dụ do nhóm chọn để minh họa (bản ghi S-0446, lớp `workshop`), không đại diện cho mọi hộp; số
tổng hợp nằm ở Chương 6.

    .venv/Scripts/python.exe -m scripts.build_lbr_example

Ra: report/gon3_figures/n10_lbr_example.{png,json}.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from ml.postprocessing.boundary_refine import Box, LbrConfig, candidate_boxes
from scripts import gon_chart_style as cs

ROOT = Path(__file__).resolve().parents[1]
OOF_RUN = ROOT / "ml/runs/sed_oof_B0_h5_20261008T130849Z"
LBR_EVENTS = ROOT / ("ml/runs/sed_lbr_oofevents_sed_lbr_B0_20261109T172809Z_f1_20261110T062901Z"
                     "/events.json")
OUT = ROOT / "report/gon3_figures/n10_lbr_example"
RECORDING, CLASS_ID = "S-0446", "workshop"
COLLAR_S = 0.2
C_BOX, C_LBR, C_REF = "#888888", "#CC3311", "#1f2328"
GRID_HATCH = "#BBBBBB"


def _overlap(a0: float, a1: float, b0: float, b1: float) -> float:
    return min(a1, b1) - max(a0, b0)


def pick(ctx: dict, params, events: dict, config: LbrConfig) -> tuple[Box, dict, dict]:
    """The one input box of the example, its annotated event and its LBR output event."""
    probs = {RECORDING: ctx["probabilities"][RECORDING]}
    boxes = [b for b in candidate_boxes(probs, class_ids=ctx["class_ids"],
                                        frame_rate=ctx["frame_rate"], params=params,
                                        min_score=config.min_box_score)
             if b.class_id == CLASS_ID]
    refs = [e for e in ctx["reference"][RECORDING] if e["event_label"] == CLASS_ID]
    outs = [e for e in events[RECORDING] if e["class_id"] == CLASS_ID]
    for box in boxes:
        ref = [e for e in refs if _overlap(box.onset_s, box.offset_s, e["onset"], e["offset"]) > 0]
        out = [e for e in outs
               if _overlap(box.onset_s, box.offset_s, e["onset_s"], e["offset_s"]) > 0]
        if len(ref) == 1 and len(out) == 1 and box.onset_s < 10:
            return box, ref[0], out[0]
    raise ValueError(f"không tìm thấy hộp ví dụ {CLASS_ID} trong {RECORDING}")


def panel(ax, curve_own, curve_other, t_b: float, t_ref: float, t_lbr: float, rate: float,
          config: LbrConfig, title: str) -> None:
    offsets = config.offsets_s
    x = t_b + offsets
    idx = np.clip(np.round(x * rate).astype(int), 0, len(curve_own) - 1)
    inside = (x >= 0) & (x * rate <= len(curve_own) - 1)
    own = np.where(inside, curve_own[idx], np.nan)
    other = np.where(inside, curve_other[idx], np.nan)
    if not inside.all():  # đặc trưng ghi −1 ở phần cửa sổ ra ngoài bản ghi
        outside = x[~inside]
        ax.axvspan(outside.min(), outside.max(), facecolor="none", hatch="///",
                   edgecolor=GRID_HATCH, lw=0)
        ax.text(outside.mean(), 0.62, "ngoài\nbản ghi\n(ghi −1)", ha="center", va="center",
                fontsize=8, color=cs.MUTED, style="italic",
                bbox={"fc": "white", "ec": "none", "pad": 0.5})
    ax.axvspan(t_ref - COLLAR_S, t_ref + COLLAR_S, color="#E8E8E8", lw=0,
               label="Dung sai ±0,2 s quanh biên theo nhãn")
    ax.plot(x, own, "-", color=cs.ACCENT, lw=1.2,
            label=f"Xác suất lớp {CLASS_ID} ({len(offsets)} điểm, bước 0,08 s)")
    ax.plot(x[::config.other_stride], other[::config.other_stride], "o--",
            color=cs.NEUTRAL, lw=0.8, ms=2.6,
            label=f"Max xác suất 20 lớp khác ({len(offsets[::config.other_stride])} điểm)")
    ax.axvline(t_b, color=C_BOX, lw=1.2, ls=(0, (4, 2)), label="Biên của hộp cSEBB")
    ax.axvline(t_ref, color=C_REF, lw=1.2, label="Biên theo nhãn")
    ax.axvline(t_lbr, color=C_LBR, lw=1.4, label="Biên sau LBR")
    ax.annotate("", xy=(t_lbr, 1.06), xytext=(t_b, 1.06),
                arrowprops={"arrowstyle": "->", "color": C_LBR, "lw": 1.0})
    ax.text(min(t_b, t_lbr) - 0.2, 1.06, f"Δ̂ = {cs.vn(t_lbr - t_b, 2, sign=True)} s",
            ha="right", va="center", fontsize=9, color=C_LBR)
    ax.set_xlim(x[0], x[-1])
    ax.set_ylim(-0.02, 1.25)
    ax.set_yticks([0, 0.5, 1.0])
    cs.comma_axis(ax, "y", 1)
    ax.xaxis.set_major_formatter(cs.FuncFormatter(lambda v, _p: cs.vn(v, 0)))
    ax.set_xlabel("Thời gian trong bản ghi (s)")
    ax.set_title(title, loc="left")
    cs.style(ax, "y")


def draw(box: Box, ref: dict, out: dict, probs: np.ndarray, k: int, rate: float,
         config: LbrConfig, path: Path) -> None:
    cs.apply()
    own = probs[:, k]
    other = np.delete(probs, k, axis=1).max(axis=1)
    fig, (a, b) = cs.figure(7.4, ncols=2, sharey=True)
    panel(a, own, other, box.onset_s, ref["onset"], out["onset_s"], rate, config,
          "(a) Quanh biên đầu")
    panel(b, own, other, box.offset_s, ref["offset"], out["offset_s"], rate, config,
          "(b) Quanh biên cuối")
    a.set_ylabel("Xác suất")
    handles, labels = a.get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncols=2, frameon=False)
    cs.save(fig, path)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT)
    args = parser.parse_args()
    from scripts.fit_lbr_oof import load, sebb_params

    ctx = load(OOF_RUN)
    params = sebb_params(OOF_RUN)
    config = LbrConfig()
    events = json.loads(LBR_EVENTS.read_text(encoding="utf-8"))
    box, ref, out = pick(ctx, params, events, config)
    k = list(ctx["class_ids"]).index(CLASS_ID)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    draw(box, ref, out, ctx["probabilities"][RECORDING], k, ctx["frame_rate"], config,
         args.output.with_suffix(".png"))
    facts = {
        "recording": RECORDING, "class_id": CLASS_ID, "source_run": OOF_RUN.name,
        "lbr_events": LBR_EVENTS.parent.name,
        "box": {"onset_s": box.onset_s, "offset_s": box.offset_s, "score": box.score},
        "reference": {"onset_s": ref["onset"], "offset_s": ref["offset"]},
        "lbr": {"onset_s": out["onset_s"], "offset_s": out["offset_s"], "score": out["score"]},
        "error_before_s": {"onset": box.onset_s - ref["onset"],
                           "offset": box.offset_s - ref["offset"]},
        "error_after_s": {"onset": out["onset_s"] - ref["onset"],
                          "offset": out["offset_s"] - ref["offset"]},
    }
    args.output.with_suffix(".json").write_text(json.dumps(facts, ensure_ascii=False, indent=2),
                                                encoding="utf-8")
    print(json.dumps(facts, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

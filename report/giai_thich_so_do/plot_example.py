"""Hình minh họa S-0574 cho tài liệu giải thích: đường xác suất P và các hộp qua từng bước.

Đọc out/trace.json (do trace_pipeline.py sinh), ghi out/s0574_steps.png theo kiểu in của báo cáo.

    .venv/Scripts/python.exe report/giai_thich_so_do/plot_example.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from scripts import gon_chart_style as gs  # noqa: E402

OUT = Path(__file__).resolve().parent / "out"
COLORS = {"birds": "#4477AA", "cicadas_and_crickets": "#228833"}
NAMES = {"birds": "tiếng chim", "cicadas_and_crickets": "côn trùng (ve sầu, dế)"}


def lane(ax, y: float, events: list[dict], *, strong: list[bool] | None = None) -> None:
    for i, e in enumerate(events):
        color = COLORS[e["class_id"]]
        sub = 0.22 if e["class_id"] == "birds" else -0.22
        bold = strong is None or strong[i]
        ax.add_patch(Rectangle((e["onset_s"], y + sub - 0.17), e["offset_s"] - e["onset_s"], 0.34,
                               facecolor=color if bold else "white", edgecolor=color,
                               linewidth=0.8, alpha=0.9 if bold else 1.0))


def main() -> None:
    data = json.loads((OUT / "trace.json").read_text(encoding="utf-8"))
    rec = data["records"][0]
    fr = data["meta"]["frame_rate"]
    gs.apply()
    fig, (top, bottom) = gs.figure(10.5, nrows=2, sharex=True,
                                   gridspec_kw={"height_ratios": [1.0, 1.25]})
    for class_id, values in rec["detail"]["P_curves"].items():
        t = np.arange(len(values)) / fr
        top.plot(t, values, color=COLORS[class_id], linewidth=0.9, label=NAMES[class_id])
    top.set_ylim(0, 1.32)
    top.set_yticks(np.arange(0, 1.01, 0.2))
    top.set_ylabel("xác suất P")
    gs.comma_axis(top, "y", 1)
    gs.style(top)
    top.legend(loc="upper center", ncols=2, frameon=False, borderaxespad=0.1)
    top.set_title("a) Đầu ra của 5 mô hình sau khi ghép cửa sổ (ma trận P, hai cột)", loc="left")
    threshold = data["meta"]["sebb"]["threshold_base"]
    rows = [
        ("Nhãn gốc", rec["gt"], None),
        ("cSEBB, điểm ≥ 0,5\n(tô đặc: ≥ 0,9, hệ cơ sở giữ)", rec["lbr_in"],
         [b["score"] >= threshold for b in rec["lbr_in"]]),
        ("Sau LBR\n(dòng thời gian)", rec["timeline"]["events"], None),
    ]
    for y, (_, events, strong) in zip((2, 1, 0), rows, strict=True):
        lane(bottom, y, events, strong=strong)
    bottom.set_yticks([2, 1, 0], [r[0] for r in rows])
    bottom.set_ylim(-0.6, 2.6)
    bottom.set_xlim(0, rec["duration_s"])
    bottom.set_xlabel("thời gian (giây)")
    gs.style(bottom, "x")
    bottom.set_title("b) Hộp sự kiện qua từng bước (trên: tiếng chim, dưới: côn trùng)",
                     loc="left")
    gs.save(fig, OUT / "s0574_steps.png")
    print("Đã ghi", OUT / "s0574_steps.png")


if __name__ == "__main__":
    main()

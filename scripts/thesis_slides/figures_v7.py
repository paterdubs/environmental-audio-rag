"""Hình riêng của bộ slide hội đồng v7, vẽ từ tệp kết quả đã lưu.

- `z20_lbr_configs.png`: hệ cơ sở, LBR chính và hai điểm của LBR ứng dụng trên tập kiểm tra (139
  bản ghi có nhãn), năm chỉ số đặt cạnh nhau: F1 micro (dung sai 0,2 s), F1 macro, F1 micro (dung
  sai 1 s), F1 theo đoạn 1 s, độ phủ sự kiện. Đọc `calibration_20261123.json`, cùng nguồn với Bảng
  6.6 và 6.7 của báo cáo v3; không chấm lại. Người dùng (21/12) cần kết quả F1 của LBR chính và
  LBR ứng dụng trên cùng một trang.

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures_v7
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt

from scripts.thesis_slides.figures import BLUE, GREEN, TEXT
from scripts.thesis_slides.figures_v5 import BG, LINE
from scripts.thesis_slides.figures_v6_results import LIGHT, SANS, _vn

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "docs" / "measurements" / "calibration_20261123.json"
OUT = ROOT / "report" / "slide_figures"
PALE_BLUE = "#8FB8DE"
# (khóa trong tệp kết quả, tên hiển thị như báo cáo v3, màu)
SYSTEMS = (
    ("B0", "Hệ cơ sở", LIGHT),
    ("LBR V2, điểm f1", "LBR chính", GREEN),
    ("LBR V3, điểm f1", "LBR ứng dụng\n(điểm F1)", PALE_BLUE),
    ("LBR V3, recall_first", "LBR ứng dụng\n(ưu tiên phát hiện)", BLUE),
)
METRICS = (
    ("micro", "F1 micro\ndung sai 0,2 s"),
    ("macro", "F1 macro\ndung sai 0,2 s"),
    ("collar_1s", "F1 micro\ndung sai 1 s"),
    ("segment_1s", "F1 theo đoạn\n1 s"),
    ("intersection_recall", "Độ phủ\nsự kiện"),
)


def config_rows() -> dict[str, dict[str, float]]:
    rows = json.loads(SOURCE.read_text(encoding="utf-8"))["rows"]
    return {key: rows[key] for key, _, _ in SYSTEMS}


def lbr_configs_figure(path: Path) -> None:
    """Năm biểu đồ thanh ngang nhỏ, mỗi biểu đồ một chỉ số, bốn hệ cùng thứ tự từ trên xuống."""
    rows = config_rows()
    with plt.rc_context(SANS):
        fig, axes = plt.subplots(1, len(METRICS), figsize=(14.5, 4.1), facecolor=BG,
                                 gridspec_kw={"wspace": 0.12})
        for index, (ax, (metric, title)) in enumerate(zip(axes, METRICS, strict=True)):
            ax.set_facecolor(BG)
            values = [rows[key][metric] for key, _, _ in SYSTEMS]
            colors = [color for _, _, color in SYSTEMS]
            ax.barh(range(len(values)), values, color=colors, height=0.66)
            for row, value in enumerate(values):
                ax.text(value + 0.02, row, _vn(value, 4), va="center", fontsize=15,
                        fontweight="bold", color=TEXT)
            ax.set_xlim(0, 1.32)
            ax.set_ylim(len(values) - 0.5, -0.5)
            ax.set_xticks([])
            ax.set_title(title, fontsize=16, fontweight="bold", color=TEXT, pad=8)
            for side in ("top", "right", "bottom"):
                ax.spines[side].set_visible(False)
            ax.spines["left"].set_color(LINE)
            ax.tick_params(axis="y", length=0)
            if index == 0:
                ax.set_yticks(range(len(values)), [label for _, label, _ in SYSTEMS],
                              fontsize=15)
            else:
                ax.set_yticks([])
        fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor=BG)
        plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    lbr_configs_figure(OUT / "z20_lbr_configs.png")
    print(f"Đã ghi {OUT / 'z20_lbr_configs.png'}")


if __name__ == "__main__":
    main()

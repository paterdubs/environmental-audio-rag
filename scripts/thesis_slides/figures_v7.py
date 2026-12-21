"""Hình riêng của bộ slide hội đồng v7, vẽ từ tệp kết quả đã lưu.

- `z20_lbr_configs.png`: hệ cơ sở, LBR chính và hai điểm của LBR ứng dụng trên tập kiểm tra (139
  bản ghi có nhãn), năm chỉ số đặt cạnh nhau: F1 micro (dung sai 0,2 s), F1 macro, F1 micro (dung
  sai 1 s), F1 theo đoạn 1 s, độ phủ sự kiện. Đọc `calibration_20261123.json`, cùng nguồn với Bảng
  6.6 và 6.7 của báo cáo v3; không chấm lại. Người dùng (21/12) cần kết quả F1 của LBR chính và
  LBR ứng dụng trên cùng một trang.
- `z21_conclusion.png`: hai chỉ số cho slide kết luận, F1 theo sự kiện (micro) và độ phủ sự kiện,
  với hệ cơ sở, LBR chính và LBR ứng dụng ở điểm ưu tiên phát hiện (cấu hình của ứng dụng). Cùng
  nguồn với z20; người dùng (21/12) cần thêm cột LBR ứng dụng ở slide kết luận.

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures_v7
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt

from scripts.thesis_slides.figures import BLUE, GREEN, NAVY, TEXT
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


# Slide kết luận chỉ giữ ba hệ: điểm F1 của LBR ứng dụng đã có ở slide 4.3.
CONCLUSION_SYSTEMS = (SYSTEMS[0], SYSTEMS[1], SYSTEMS[3])
CONCLUSION_METRICS = (("micro", "F1 theo sự kiện"), ("intersection_recall", "Độ phủ sự kiện"))
CONCLUSION_LABELS = ("hệ cơ sở", "LBR\nchính", "LBR\nứng dụng")


def conclusion_figure(path: Path) -> None:
    """Hai ô cột đứng: LBR chính tăng F1, LBR ứng dụng tăng độ phủ sự kiện."""
    rows = config_rows()
    with plt.rc_context(SANS):
        fig, axes = plt.subplots(1, len(CONCLUSION_METRICS), figsize=(7.6, 4.3), facecolor=BG,
                                 gridspec_kw={"wspace": 0.25})
        for ax, (metric, title) in zip(axes, CONCLUSION_METRICS, strict=True):
            ax.set_facecolor(BG)
            values = [rows[key][metric] for key, _, _ in CONCLUSION_SYSTEMS]
            ax.bar(range(len(values)), values, 0.66,
                   color=[color for _, _, color in CONCLUSION_SYSTEMS])
            for x, value in enumerate(values):
                ax.text(x, value + 0.02, _vn(value, 4), ha="center", va="bottom", fontsize=15,
                        fontweight="bold", color=TEXT)
            ax.set_xticks(range(len(values)), CONCLUSION_LABELS, fontsize=14)
            ax.set_ylim(0, 0.95)
            ax.set_yticks([])
            for side in ("top", "right", "left"):
                ax.spines[side].set_visible(False)
            ax.spines["bottom"].set_color(LINE)
            ax.tick_params(axis="x", length=0)
            ax.set_title(title, fontsize=17, fontweight="bold", loc="left", color=NAVY, pad=10)
        fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor=BG)
        plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    lbr_configs_figure(OUT / "z20_lbr_configs.png")
    conclusion_figure(OUT / "z21_conclusion.png")
    print(f"Đã ghi z20, z21 vào {OUT}")


if __name__ == "__main__":
    main()

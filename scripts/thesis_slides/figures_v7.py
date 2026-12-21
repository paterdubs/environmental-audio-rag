"""Hình riêng của bộ slide hội đồng v7, vẽ từ tệp kết quả đã lưu.

- `z20_lbr_configs.png`: hệ cơ sở, LBR chính và hai điểm của LBR ứng dụng trên tập kiểm tra (139
  bản ghi có nhãn), năm chỉ số đặt cạnh nhau: F1 micro (dung sai 0,2 s), F1 macro, F1 micro (dung
  sai 1 s), F1 theo đoạn 1 s, độ phủ sự kiện. Đọc `calibration_20261123.json`, cùng nguồn với Bảng
  6.6 và 6.7 của báo cáo v3; không chấm lại. Người dùng (21/12) cần kết quả F1 của LBR chính và
  LBR ứng dụng trên cùng một trang.
- `z21_conclusion.png`: hai chỉ số cho slide kết luận, F1 theo sự kiện (micro) và độ phủ sự kiện,
  với hệ cơ sở, LBR chính và LBR ứng dụng ở điểm ưu tiên phát hiện (cấu hình của ứng dụng). Cùng
  nguồn với z20; người dùng (21/12) cần thêm cột LBR ứng dụng ở slide kết luận.
- `z22_three_functions.png`: ba chức năng chính cho slide 2.1 trên bản ghi S-0009, mỗi chức năng
  một cột "vào → ra": sóng âm → dòng thời gian (nhãn gốc), dòng thời gian → câu mô tả, câu hỏi →
  đoạn thời gian. Câu mô tả và câu trả lời là minh họa viết từ chính các mốc của nhãn gốc, cùng
  câu với hình bài toán y17.

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures_v7
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt

from scripts.thesis_slides import figures_v6_story as story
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


FUNCTIONS_SIZE = (13.0, 4.4)
# Ba cột (tỷ lệ chiều ngang của hình) và hai vùng "vào" (trên), "ra" (dưới) theo chiều dọc.
COLUMNS = ((0.0, 0.29), (0.355, 0.645), (0.71, 0.99))
FUNCTION_TITLES = ("1. Phát hiện sự kiện", "2. Sinh mô tả", "3. Truy vấn")
TOP_BAND, BOTTOM_BAND = (0.56, 0.84), (0.06, 0.40)


def _arrow(fig, x0: float, y0: float, x1: float, y1: float) -> None:
    ax = fig.add_axes([0, 0, 1, 1], facecolor="none")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops={"arrowstyle": "-|>", "color": NAVY, "lw": 2.5, "mutation_scale": 24})


def _timeline(fig, column: tuple[float, float], band: tuple[float, float], events,
              duration: float) -> None:
    x0, x1 = column
    ax = fig.add_axes([x0, band[0], x1 - x0, band[1] - band[0]], facecolor=BG)
    story._lanes(ax, events, duration, size=12, labels=False)


def functions_figure(path: Path) -> None:
    """Ba cột vào → ra; dòng thời gian ra ở cột 1 chính là đầu vào của cột 2."""
    audio, duration, events = story._events()
    width, height = FUNCTIONS_SIZE
    with plt.rc_context(SANS):
        fig = plt.figure(figsize=FUNCTIONS_SIZE, facecolor=BG)
        for (x0, _), title in zip(COLUMNS, FUNCTION_TITLES, strict=True):
            fig.text(x0, 0.93, title, fontsize=19, fontweight="bold", color=NAVY)
        for (x0, x1) in COLUMNS:
            mid = (x0 + x1) / 2
            _arrow(fig, mid, TOP_BAND[0] - 0.03, mid, BOTTOM_BAND[1] + 0.03)
        for left, right in zip(COLUMNS[:-1], COLUMNS[1:], strict=True):
            _arrow(fig, left[1] + 0.01, 0.48, right[0] - 0.01, 0.48)
        # Cột 1: sóng âm → dòng thời gian
        x0, x1 = COLUMNS[0]
        wave = fig.add_axes([x0, TOP_BAND[0], x1 - x0, TOP_BAND[1] - TOP_BAND[0]], facecolor=BG)
        story._waveform(wave, audio, duration, events)
        _timeline(fig, COLUMNS[0], BOTTOM_BAND, events, duration)
        # Cột 2: dòng thời gian → câu mô tả
        _timeline(fig, COLUMNS[1], TOP_BAND, events, duration)
        canvas = story._canvas(fig)
        x0, x1 = COLUMNS[1]
        story._bubble(canvas, x0 * width, BOTTOM_BAND[0] * height, (x1 - x0) * width,
                      (BOTTOM_BAND[1] - BOTTOM_BAND[0]) * height, story.CAPTION,
                      fill=story.PAGE, edge=LINE, size=14, chars=36)
        # Cột 3: câu hỏi → đoạn thời gian
        x0, x1 = COLUMNS[2]
        box_h = 0.62
        story._bubble(canvas, x0 * width, (TOP_BAND[0] + TOP_BAND[1]) / 2 * height - box_h / 2,
                      (x1 - x0) * width, box_h, story.QUESTION, fill="#DCEBF7", edge=BLUE,
                      size=15)
        story._bubble(canvas, x0 * width,
                      (BOTTOM_BAND[0] + BOTTOM_BAND[1]) / 2 * height - box_h / 2,
                      (x1 - x0) * width, box_h, story.ANSWER, fill="white", edge=GREEN,
                      ink=GREEN, size=15, weight="bold")
        fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor=BG)
        plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    lbr_configs_figure(OUT / "z20_lbr_configs.png")
    conclusion_figure(OUT / "z21_conclusion.png")
    functions_figure(OUT / "z22_three_functions.png")
    print(f"Đã ghi z20, z21, z22 vào {OUT}")


if __name__ == "__main__":
    main()

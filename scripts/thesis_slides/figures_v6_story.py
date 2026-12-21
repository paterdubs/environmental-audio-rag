"""Hình mở đầu của bộ slide hội đồng v6: bìa, lộ trình năm phần, bài toán trên một bản ghi thật.

- `y15_cover_bg.png`: nền bìa. Giữ logo, dải vàng và mảng xanh của template IUH; ảnh khuôn viên
  trong khung lục giác thay bằng hình minh họa đề tài trên bản ghi S-0009 (sóng âm tô màu theo
  sự kiện, dòng thời gian theo nhãn gốc, một câu mô tả và một cặp hỏi đáp).
- `y16_agenda.png`: lộ trình năm phần, mỗi phần một hình nhỏ (sóng âm, ba bước, hộp được dời
  biên, biểu đồ cột, dấu kết thúc).
- `y17_problem.png`: đầu vào (bản ghi dài) và ba đầu ra (dòng thời gian, mô tả, hỏi đáp) trên
  S-0009. Dòng thời gian là nhãn gốc; câu mô tả và câu trả lời viết tay từ chính các mốc đó, ghi
  rõ là minh họa trên slide.

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures_v6
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
from PIL import Image, ImageDraw

from scripts.thesis_slides import figures as base
from scripts.thesis_slides.figures import BLUE, GRAY, GREEN, NAVY, RED, TEXT
from scripts.thesis_slides.figures_v5 import BG, LINE

SANS = {"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"]}
PAGE = "#EEF2F7"
# Bốn lớp có trong nhãn gốc của S-0009, theo thứ tự làn từ trên xuống.
LANES = ["birds", "thunder_fireworks_gunshot", "jet_aircrafts", "vehicle_pass_by"]
CAPTION = ("Tiếng chim suốt bản ghi. Sấm, pháo hoặc súng ở ba đoạn; máy bay phản lực "
           "lúc 24–35 s; xe chạy qua lúc 38–62 s.")
QUESTION = "Xe chạy qua lúc nào?"
ANSWER = "Giây 38 – 62   ► nghe lại"
# Khung lục giác chứa ảnh khuôn viên trên nền bìa của template (pixel của ảnh 2160 × 1215).
HEX = [(1452, 0), (2160, 0), (2160, 918), (1540, 918), (1232, 378)]


def _events() -> tuple[np.ndarray, float, list[tuple[str, float, float]]]:
    audio = base._audio()
    return audio, len(audio) / base.SR, base._ground_truth()


def _waveform(ax, audio: np.ndarray, duration: float, events, *, step: int = 800) -> None:
    """Sóng âm xám; đoạn có sự kiện (trừ tiếng chim phủ cả bản ghi) tô màu lớp."""
    trimmed = audio[: len(audio) // step * step].reshape(-1, step)
    t = np.arange(trimmed.shape[0]) * step / base.SR
    low, high = trimmed.min(axis=1), trimmed.max(axis=1)
    ax.fill_between(t, low, high, color="#9AA6B5", linewidth=0)
    for cls, onset, offset in events:
        if cls == "birds":
            continue
        mask = (t >= onset) & (t <= offset)
        ax.fill_between(t[mask], low[mask], high[mask], color=base.CLASS_STYLE[cls][1],
                        linewidth=0)
    ax.set_xlim(0, duration)
    ax.axis("off")


def _lanes(ax, events, duration: float, *, size: float, labels: bool = True) -> None:
    for row, cls in enumerate(LANES):
        name, color = base.CLASS_STYLE[cls]
        ax.axhspan(row - 0.4, row + 0.4, color="#E6EBF1", linewidth=0, zorder=0)
        for c, onset, offset in events:
            if c == cls:
                ax.broken_barh([(onset, offset - onset)], (row - 0.34, 0.68), color=color,
                               zorder=2)
        if labels:
            ax.text(-1.5, row, name, ha="right", va="center", fontsize=size, color=TEXT)
    ax.set_xlim(0, duration)
    ax.set_ylim(len(LANES) - 0.5, -0.5)
    ax.axis("off")


def _canvas(fig):
    """Trục phủ cả hình, đơn vị inch, để khung bo góc tròn đều và chữ đặt đúng chỗ."""
    w, h = fig.get_size_inches()
    ax = fig.add_axes([0, 0, 1, 1], facecolor="none")
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return ax


def _bubble(ax, x, y, w, h, text, *, fill, edge, ink=TEXT, size=15, align="left",
            weight="normal", chars: int | None = None) -> None:
    """Khung bo góc (inch) với chữ tự ngắt dòng theo `chars` ký tự."""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.14",
                                facecolor=fill, edgecolor=edge, linewidth=1.8, zorder=3))
    if chars:
        text = textwrap.fill(text, chars)
    pad = 0.18
    ax.text(x + pad if align == "left" else x + w - pad, y + h / 2, text,
            ha=align, va="center", fontsize=size, color=ink, zorder=4, linespacing=1.35,
            fontweight=weight)


# ---------------------------------------------------------------- bìa


def cover_visual(path: Path, size_px: tuple[int, int], dpi: int) -> None:
    """Hình minh họa đặt trong khung lục giác của bìa (nền trùng màu nền slide nội dung)."""
    audio, duration, events = _events()
    w, h = size_px[0] / dpi, size_px[1] / dpi
    with plt.rc_context(SANS):
        fig = plt.figure(figsize=(w, h), dpi=dpi, facecolor=PAGE)
        wave = fig.add_axes([0.04, 0.70, 0.92, 0.17], facecolor=PAGE)
        _waveform(wave, audio, duration, events, step=1600)
        lanes = fig.add_axes([0.04, 0.47, 0.92, 0.2], facecolor=PAGE)
        _lanes(lanes, events, duration, size=11, labels=False)
        canvas = _canvas(fig)
        canvas.text(0.04 * w, 0.93 * h, "Bản ghi S-0009 · 125 giây", fontsize=14, color=NAVY,
                    fontweight="bold", va="center")
        _bubble(canvas, 0.04 * w, 0.26 * h, 0.92 * w, 0.16 * h, "Tiếng chim suốt bản ghi; xe "
                "chạy qua, máy bay, sấm hoặc pháo xen giữa.", fill="white", edge=LINE, size=13,
                chars=34)
        _bubble(canvas, 0.36 * w, 0.135 * h, 0.60 * w, 0.085 * h, QUESTION, fill="#DCEBF7",
                edge=BLUE, size=13, align="right")
        _bubble(canvas, 0.04 * w, 0.025 * h, 0.55 * w, 0.085 * h, "Giây 38 – 62   ►",
                fill="white", edge=GREEN, ink=GREEN, size=13, weight="bold")
        fig.savefig(path, dpi=dpi, facecolor=PAGE)
        plt.close(fig)


def cover_background(template_jpg: Path, path: Path, scale: int = 2) -> None:
    """Nền bìa: ảnh template phóng ×`scale`, khung lục giác thay bằng hình minh họa đề tài."""
    template = Image.open(template_jpg).convert("RGB")
    w, h = template.size
    canvas = template.resize((w * scale, h * scale), Image.LANCZOS)
    hexagon = [(x * scale, y * scale) for x, y in HEX]
    mask = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(mask).polygon(hexagon, fill=255)
    fill = Image.new("RGB", canvas.size, PAGE)
    canvas.paste(fill, (0, 0), mask)
    # Hình đặt hẳn bên phải cạnh xiên của khung (cạnh xiên chạm x = 1540 ở đáy).
    box = (1545 * scale, 60 * scale, 2125 * scale, 890 * scale)
    tmp = path.with_name(path.stem + "_visual.png")
    cover_visual(tmp, (box[2] - box[0], box[3] - box[1]), dpi=162 * scale)
    visual = Image.open(tmp).convert("RGB")
    canvas.paste(visual, box[:2], mask.crop(box))
    tmp.unlink()
    canvas.save(path, optimize=True)


# ---------------------------------------------------------------- lộ trình năm phần


def _icon_wave(ax, cx, cy) -> None:
    t = np.linspace(-1, 1, 200)
    y = 0.35 * np.sin(18 * t) * np.exp(-3 * t ** 2)
    ax.fill_between(cx + 0.55 * t, cy - np.abs(y), cy + np.abs(y), color=NAVY, linewidth=0)


def _icon_steps(ax, cx, cy) -> None:
    for i, color in enumerate((NAVY, GREEN, NAVY)):
        x = cx - 0.6 + i * 0.45
        ax.add_patch(Rectangle((x, cy - 0.14), 0.3, 0.28, facecolor=color, edgecolor="none"))
        if i < 2:
            ax.annotate("", xy=(x + 0.44, cy), xytext=(x + 0.31, cy),
                        arrowprops={"arrowstyle": "-|>", "color": GRAY, "lw": 1.5})


def _icon_shift(ax, cx, cy) -> None:
    ax.add_patch(Rectangle((cx - 0.55, cy + 0.06), 0.9, 0.18, facecolor="#C9D2DD",
                           edgecolor="none"))
    ax.add_patch(Rectangle((cx - 0.35, cy - 0.26), 0.9, 0.18, facecolor=GREEN, edgecolor="none"))
    ax.annotate("", xy=(cx - 0.35, cy - 0.01), xytext=(cx - 0.55, cy - 0.01),
                arrowprops={"arrowstyle": "-|>", "color": RED, "lw": 2})


def _icon_bars(ax, cx, cy) -> None:
    for i, (hgt, color) in enumerate(((0.25, "#9AA6B5"), (0.4, "#9AA6B5"), (0.62, BLUE))):
        ax.add_patch(Rectangle((cx - 0.45 + i * 0.32, cy - 0.3), 0.24, hgt, facecolor=color,
                               edgecolor="none"))


def _icon_check(ax, cx, cy) -> None:
    ax.plot([cx - 0.3, cx - 0.08, cx + 0.35], [cy, cy - 0.22, cy + 0.28], color=GREEN, lw=5,
            solid_capstyle="round")


AGENDA = [
    ("Giới thiệu\nbài toán", "Một bản ghi,\nba đầu ra", _icon_wave),
    ("Luồng\nbài toán", "Phát hiện → mô tả\n→ hỏi đáp", _icon_steps),
    ("Điểm mới:\nLBR", "Sửa biên,\nchấm lại hộp", _icon_shift),
    ("Kết quả\nvà độ đo", "Trên tập\nkiểm tra", _icon_bars),
    ("Kết luận", "Đóng góp,\nhạn chế", _icon_check),
]


def agenda_figure(path: Path) -> None:
    """Năm trạm trên một đường: số phần, hình nhỏ, tên phần, một dòng phụ. Phần 3 tô xanh lá."""
    with plt.rc_context(SANS):
        fig, ax = plt.subplots(figsize=(12.3, 4.2), facecolor=BG)
        ax.set_xlim(0, 12.3)
        ax.set_ylim(0, 4.2)  # tên phần hai dòng, dòng phụ hai dòng
        ax.axis("off")
        xs = np.linspace(1.25, 11.05, len(AGENDA))
        ax.plot([xs[0], xs[-1]], [2.55, 2.55], color=LINE, lw=4, zorder=0)
        for i, (x, (name, sub, icon)) in enumerate(zip(xs, AGENDA, strict=True)):
            key = i == 2
            color = GREEN if key else NAVY
            ax.add_patch(FancyBboxPatch((x - 0.95, 3.0), 1.9, 1.1,
                                        boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor="#E7F4EC" if key else PAGE,
                                        edgecolor=GREEN if key else LINE, linewidth=2))
            icon(ax, x, 3.55)
            ax.add_patch(Circle((x, 2.55), 0.3, facecolor=color, edgecolor="white", lw=3,
                                zorder=2))
            ax.text(x, 2.55, str(i + 1), ha="center", va="center", fontsize=22, color="white",
                    fontweight="bold", zorder=3)
            ax.text(x, 1.95, name, ha="center", va="top", fontsize=20, color=color,
                    fontweight="bold", linespacing=1.15)
            ax.text(x, 0.95, sub, ha="center", va="top", fontsize=16, color=GRAY,
                    linespacing=1.25)
        fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor=BG)
        plt.close(fig)


# ---------------------------------------------------------------- bài toán trên S-0009


def problem_figure(path: Path) -> None:
    """Trái: đầu vào là bản ghi dài. Phải: ba đầu ra trên cùng bản ghi, từ trên xuống."""
    audio, duration, events = _events()
    with plt.rc_context(SANS):
        fig = plt.figure(figsize=(12.3, 4.6), facecolor=BG)
        head = {"fontsize": 18, "fontweight": "bold", "color": NAVY}
        # Đầu vào
        fig.text(0.0, 0.93, "Đầu vào", **head)
        wave = fig.add_axes([0.0, 0.42, 0.25, 0.42], facecolor=BG)
        _waveform(wave, audio, duration, [])
        fig.text(0.0, 0.33, "Bản ghi S-0009, 125 giây\nnhiều âm chồng lên nhau", fontsize=15,
                 color=GRAY, va="top", linespacing=1.35)
        arrow = fig.add_axes([0.26, 0.4, 0.06, 0.3])
        arrow.axis("off")
        arrow.annotate("", xy=(1, 0.5), xytext=(0, 0.5),
                       arrowprops={"arrowstyle": "-|>", "color": NAVY, "lw": 3,
                                   "mutation_scale": 30})
        # Đầu ra 1: dòng thời gian
        x0 = 0.47
        fig.text(0.335, 0.93, "1. Dòng thời gian", **head)
        lanes = fig.add_axes([x0, 0.60, 0.53, 0.3], facecolor=BG)
        _lanes(lanes, events, duration, size=14)
        axis = fig.add_axes([x0, 0.585, 0.53, 0.01])
        axis.set_xlim(0, duration)
        axis.set_yticks([])
        axis.set_xticks([0, 30, 60, 90, 120], ["0", "30", "60", "90", "120 s"], fontsize=13)
        for side in ("left", "right", "top"):
            axis.spines[side].set_visible(False)
        axis.spines["bottom"].set_color(LINE)
        canvas = _canvas(fig)
        left = x0 * 12.3
        # Đầu ra 2: mô tả
        fig.text(0.335, 0.44, "2. Mô tả", **head)
        _bubble(canvas, left, 1.32, 6.5, 0.86, CAPTION, fill=PAGE, edge=LINE, size=15, chars=60)
        # Đầu ra 3: hỏi đáp
        fig.text(0.335, 0.13, "3. Hỏi đáp", **head)
        _bubble(canvas, left, 0.32, 2.75, 0.6, QUESTION, fill="#DCEBF7", edge=BLUE, size=15)
        _bubble(canvas, left + 2.95, 0.32, 3.55, 0.6, ANSWER, fill="white", edge=GREEN,
                ink=GREEN, size=15, weight="bold")
        fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor=BG)
        plt.close(fig)


def template_cover_jpg(path: Path) -> Path:
    """Ảnh nền bìa ("Image 0") của template IUH, ghi ra `path` để dựng nền bìa mới."""
    from pptx import Presentation

    from scripts.midterm_slides.deck import TEMPLATE

    shapes = Presentation(str(TEMPLATE)).slides[0].shapes
    image = next(shape for shape in shapes if shape.name == "Image 0").image
    path.write_bytes(image.blob)
    return path


def story_figures(out: Path) -> None:
    template = template_cover_jpg(out / "_template_cover.jpg")
    cover_background(template, out / "y15_cover_bg.png")
    template.unlink()
    agenda_figure(out / "y16_agenda.png")
    problem_figure(out / "y17_problem.png")

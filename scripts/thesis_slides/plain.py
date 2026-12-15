"""Khối trình bày đơn giản cho bộ slide hội đồng v5.

Người dùng thấy bộ v3/v4 "giống AI" vì nhiều thẻ màu, chip và dải kết luận. Bộ v5 chỉ có: nền
trắng, tiêu đề là một câu khẳng định, một hình lớn, vài từ khóa hoặc vài số lớn đặt trên nền trắng
(không khung, không viền, không dải màu). Chữ không nhỏ hơn 14 pt (`check_style`).
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import ui

NAVY, BLUE, GREEN, RED, WHITE = ui.NAVY, ui.BLUE, ui.GREEN, ui.RED, ui.WHITE
INK = "17212B"
MUTED = "667085"
LEFT, WIDTH = ui.LEFT, ui.WIDTH
TOP = 1.45          # dưới tiêu đề
TITLE_PT = 26
WORD_PT = 20
LABEL_PT = 15
VALUE_PT = 36


def page(deck: Deck, section: int, heading: str):
    """Slide nội dung nền trắng; tiêu đề đánh số theo mục ("5.2 Tìm chỗ cần cải thiện"), 26 pt.

    Bỏ ô số phần ("05") của khung chung: số mục đã nằm trong tiêu đề, tên phần ở chân trang.
    """
    slide = deck.content(section, heading)
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = kit.rgb("FFFFFF")
    for shape in list(slide.shapes):
        if shape.name == "Title":
            shape.left = Inches(LEFT)
            shape.width = Inches(WIDTH)
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(TITLE_PT)
        elif shape.has_text_frame and shape.text_frame.text == f"0{section}":
            shape._element.getparent().remove(shape._element)
    return slide


def numbered_list(slide, x: float, y: float, w: float, items: Sequence[str], *,
                  size: int = 22, gap: float = 0.2) -> float:
    """Danh sách đánh số 1, 2, 3… (số đậm màu chính, chữ thường). Trả về y sau mục cuối."""
    for index, item in enumerate(items, start=1):
        kit.text(slide, x, y, 0.6, size / 72 * 1.3, f"{index}", size=size, bold=True,
                 color=NAVY)
        y = words(slide, x + 0.7, y, w - 0.7, [item], size=size, gap=gap)
    return y


def figure(slide, path: Path, x: float, y: float, w: float, h: float,
           caption: str | None = None):
    """Hình vừa khung, không viền; chú thích xám ngay dưới hình nếu có."""
    cap_h = 0.4 if caption else 0.0
    shape = kit.picture(slide, path, x, y, w, h - cap_h, align="top")
    if caption:
        bottom = (shape.top + shape.height) / 914400
        kit.text(slide, shape.left / 914400, bottom + 0.06, max(shape.width / 914400, 4.0), 0.34,
                 caption, size=14, italic=True, color=MUTED)
    return shape


def words(slide, x: float, y: float, w: float, items: Sequence[str], *, size: int = WORD_PT,
          gap: float = 0.32, color: str = INK) -> float:
    """Từ khóa, mỗi dòng một khung; `**đậm**` cho chữ đầu. Trả về y sau dòng cuối."""
    for item in items:
        lines = max(1, round(len(item.replace("**", "")) * size * 0.0072 / w + 0.45))
        height = lines * size / 72 * 1.3
        kit.text(slide, x, y, w, height, item, size=size, color=color)
        y += height + gap
    return y


def number(slide, x: float, y: float, w: float, value: str, label: str, *,
           color: str = NAVY, value_size: int = VALUE_PT) -> float:
    """Một số lớn và nhãn xám bên dưới, không khung. Trả về y sau nhãn."""
    value_h = value_size / 72 * 1.25
    kit.text(slide, x, y, w, value_h, value, size=value_size, bold=True, color=color,
             anchor=MSO_ANCHOR.BOTTOM)
    kit.text(slide, x, y + value_h + 0.02, w, 0.6, label, size=LABEL_PT, color=MUTED)
    return y + value_h + 0.62


def numbers(slide, x: float, y: float, w: float, items: Sequence[tuple[str, str]], *,
            gap: float = 0.38, colors: Sequence[str] | None = None,
            value_size: int = VALUE_PT) -> float:
    """Các số lớn xếp dọc trong một cột."""
    for index, (value, label) in enumerate(items):
        color = colors[index] if colors else NAVY
        y = number(slide, x, y, w, value, label, color=color, value_size=value_size) + gap
    return y


def numbers_row(slide, x: float, y: float, w: float, items: Sequence[tuple[str, str]], *,
                colors: Sequence[str] | None = None) -> None:
    """Các số lớn xếp ngang, chia đều bề rộng."""
    step = w / len(items)
    for index, (value, label) in enumerate(items):
        color = colors[index] if colors else NAVY
        number(slide, x + index * step, y, step - 0.3, value, label, color=color)


__all__ = ["BLUE", "GREEN", "INK", "LEFT", "MUTED", "NAVY", "RED", "TOP", "WIDTH", "figure",
           "number", "numbered_list", "numbers", "numbers_row", "page", "words"]

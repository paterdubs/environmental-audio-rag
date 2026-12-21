"""Sơ đồ kiến trúc triển khai (slide 4.1 của bộ v8), vẽ bằng hình PowerPoint để sửa được.

Nội dung theo Hình 5.2 của báo cáo: Docker Compose chạy giao diện kèm API, dịch vụ suy luận
và kho sự kiện; llama.cpp chạy riêng.
"""

from __future__ import annotations

from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from scripts.thesis_slides import pptx_ops as ops
from scripts.thesis_slides.v8_content import (
    ARCH_ARROWS,
    COMPOSE_FRAME,
    COMPOSE_LABEL,
    PREDICATE_AREA,
    PREDICATES,
)

FONT = "Times New Roman"
TEXT_PT = 14
MUTED = "667085"
BLUE = "2E58A6"
INK = "17212B"


def draw_architecture(slide, boxes: dict) -> None:
    _compose_frame(slide)
    for spec in boxes.values():
        _box(slide, spec)
    for start, end in ARCH_ARROWS:
        ops.add_arrow(slide, *_link(boxes[start], boxes[end]))


def _compose_frame(slide) -> None:
    x, y, w, h = COMPOSE_FRAME
    frame = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                                   Inches(w), Inches(h))
    frame.adjustments[0] = 0.05
    frame.fill.background()
    frame.line.color.rgb = RGBColor.from_string("98A2B3")
    frame.line.width = Pt(1.25)
    frame.line.dash_style = MSO_LINE.DASH
    frame.shadow.inherit = False
    frame.name = "Compose Frame"
    label = slide.shapes.add_textbox(Inches(x + w - 2.05), Inches(y + h - 0.45), Inches(1.95),
                                     Inches(0.35))
    paragraph = label.text_frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.RIGHT
    run = paragraph.add_run()
    run.text = COMPOSE_LABEL
    _font(run, TEXT_PT, MUTED, bold=False, italic=True)


def _box(slide, spec) -> None:
    x, y, w, h, title, body, fill, line, ink = spec
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w),
                                 Inches(h))
    box.adjustments[0] = 0.12
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor.from_string(fill)
    box.line.color.rgb = RGBColor.from_string(line)
    box.line.width = Pt(1)
    box.shadow.inherit = False
    frame = box.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    for side in ("margin_left", "margin_right"):
        setattr(frame, side, Inches(0.06))
    first = frame.paragraphs[0]
    first.alignment = PP_ALIGN.CENTER
    _font(first.add_run(), TEXT_PT, ink, bold=True, text=title)
    for line in body.split("\n"):
        paragraph = frame.add_paragraph()
        paragraph.alignment = PP_ALIGN.CENTER
        _font(paragraph.add_run(), TEXT_PT, ink, bold=False, text=line)


def _font(run, size: int, rgb: str, bold: bool, italic: bool = False, text: str | None = None):
    if text is not None:
        run.text = text
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor.from_string(rgb)


def draw_predicates(slide) -> None:
    """Bốn ô 2 × 2: tên điều kiện, hai thanh a và b, một ví dụ (Hình 4.10 vẽ lại)."""
    x0, y0, width, height = PREDICATE_AREA
    gap = 0.30
    cell_w, cell_h = (width - gap) / 2, height / 2
    for index, (name, meaning, example, span_a, span_b) in enumerate(PREDICATES):
        x = x0 + (index % 2) * (cell_w + gap)
        y = y0 + (index // 2) * cell_h
        title = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(cell_w), Inches(0.40))
        paragraph = title.text_frame.paragraphs[0]
        _font(paragraph.add_run(), 16, BLUE, bold=True, text=name)
        _font(paragraph.add_run(), 16, INK, bold=False, text=meaning)
        _bar(slide, x, y + 0.50, cell_w, span_a, "a", "1F3A60", "FFFFFF")
        _bar(slide, x, y + 0.92, cell_w, span_b, "b", "C3C9D2", "17212B")
        note = slide.shapes.add_textbox(Inches(x), Inches(y + 1.30), Inches(cell_w), Inches(0.62))
        note.text_frame.word_wrap = True
        _font(note.text_frame.paragraphs[0].add_run(), TEXT_PT, MUTED, bold=False, italic=True,
              text=example)


def _bar(slide, x: float, y: float, width: float, span, label: str, fill: str, ink: str) -> None:
    start, end = span
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x + width * start), Inches(y),
                                 Inches(width * (end - start)), Inches(0.32))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor.from_string(fill)
    bar.line.fill.background()
    bar.shadow.inherit = False
    frame = bar.text_frame
    frame.margin_top = frame.margin_bottom = Inches(0)
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    paragraph = frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.LEFT
    _font(paragraph.add_run(), TEXT_PT, ink, bold=True, text=label)


def _link(a, b) -> tuple[tuple[float, float], tuple[float, float]]:
    """Điểm đầu, điểm cuối của mũi tên giữa hai hộp nằm cùng hàng hoặc cùng cột."""
    ax, ay, aw, ah = a[:4]
    bx, by, bw, bh = b[:4]
    if abs((ay + ah / 2) - (by + bh / 2)) < 0.3:
        mid = ay + ah / 2
        return ((ax + aw, mid), (bx, mid)) if bx > ax else ((ax, mid), (bx + bw, mid))
    mid = ax + aw / 2
    return ((mid, ay + ah), (mid, by)) if by > ay else ((mid, ay), (mid, by + bh))


__all__ = ["draw_architecture", "draw_predicates"]

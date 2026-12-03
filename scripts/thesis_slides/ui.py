"""Thành phần trình bày cho hai bộ slide cuối kỳ, xây trên `scripts.midterm_slides.kit`.

Khung đơn giản (nền sáng, ô số phần, tiêu đề, số trang) nhưng mỗi slide lấp đầy bằng hình,
ô số liệu và một câu kết luận, thay cho thẻ chữ lớn để trống như bộ giữa kỳ.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from scripts.midterm_slides import deck as base
from scripts.midterm_slides import kit
from scripts.midterm_slides.kit import (
    BLUE,
    GRAY,
    GREEN,
    LINE,
    NAVY,
    READ_FILL,
    RED,
    SOFT,
    TEXT,
    WARN_FILL,
    WARN_TEXT,
    WHITE,
    YELLOW,
)

ROOT = kit.ROOT
GON = ROOT / "report" / "gon_figures"
SLIDE_FIG = ROOT / "report" / "slide_figures"
SHOTS = ROOT / "docs" / "demo_screenshots"
GREEN_FILL = "E6F4EC"
RED_FILL = "FDECEA"
LEFT, RIGHT, TOP, BOTTOM = 0.5, 12.83, 1.3, 6.92
WIDTH = RIGHT - LEFT

__all__ = ["BLUE", "GRAY", "GREEN", "LINE", "NAVY", "RED", "SOFT", "TEXT", "WHITE", "YELLOW"]


@dataclass(frozen=True)
class People:
    footer: str
    label: str
    subtitle: str
    date_line: str


def open_deck(footer: str, sections: dict[int, str], total: int) -> base.Deck:
    deck = base.open_template(footer)
    deck.sections = dict(sections)
    deck.total = total
    return deck


def cover(deck: base.Deck, info: People, notes: str) -> None:
    """Bìa template, chữ mới: nhãn loại báo cáo, tên đề tài, nhóm, GVHD, thời điểm."""
    slide = deck.pres.slides[0]
    deck.count += 1
    for shape in list(slide.shapes):
        if shape.name not in {"Image 0", "Title card"}:
            shape._element.getparent().remove(shape._element)
    width = 0.16 + 0.125 * len(info.label)
    kit.box(slide, 0.86, 1.86, width, 0.42, fill=NAVY, line=None, rounded=True)
    kit.text(slide, 0.86, 1.86, width, 0.42, info.label, size=14, bold=True, color=WHITE,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    kit.text(slide, 0.86, 2.4, 6.55, 1.5,
             "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi "
             "trường dựa trên RAG", size=24, bold=True, color=NAVY)
    kit.text(slide, 0.86, 3.88, 6.55, 0.7, info.subtitle, size=14, italic=True, color=GRAY)
    kit.box(slide, 0.86, 4.72, 6.55, 0.02, fill=LINE, line=None)
    kit.text(slide, 0.86, 4.88, 6.55, 1.7, [
        [kit.Run("Phạm Hoàng Phát – 22703861", bold=True, color=NAVY)],
        [kit.Run("Thân Trọng Tính – 22665711", bold=True, color=NAVY)],
        [kit.Run("GVHD: ", color=GRAY), kit.Run("TS. Huỳnh Công Bằng", bold=True, color=NAVY)],
        [kit.Run(info.date_line, color=GRAY)],
    ], size=15, space=3)
    kit.notes(slide, notes)


# ---------------------------------------------------------------- khối nội dung
def takeaway(slide, text, *, y=6.28, h=0.6, x=LEFT, w=WIDTH, color=NAVY, fill=READ_FILL,
             size=15):
    """Câu kết luận của slide: dải nền nhạt có vạch màu bên trái."""
    kit.box(slide, x, y, w, h, fill=fill, line=None)
    kit.box(slide, x, y, 0.08, h, fill=color, line=None)
    kit.text(slide, x + 0.22, y, w - 0.32, h, text, size=size, bold=True, color=color,
             anchor=MSO_ANCHOR.MIDDLE)


def figure(slide, path: Path, x, y, w, h, source: str | None = None, *, align="center"):
    """Ảnh vừa khung; dòng nguồn nhỏ ở đáy khung (nằm trong h)."""
    pic_h = h - (0.26 if source else 0)
    shape = kit.picture(slide, path, x, y, w, pic_h, align=align)
    if source:
        kit.text(slide, x, y + pic_h + 0.02, w, 0.24, source, size=9.5, color=GRAY,
                 italic=True)
    return shape


def tile(slide, x, y, w, h, value, label, *, color=NAVY, fill=SOFT, value_size=26, size=12.5):
    """Ô số liệu: số lớn, nhãn ngắn bên dưới."""
    kit.box(slide, x, y, w, h, fill=fill, line=None, rounded=True)
    value_h = value_size / 72 * 1.35
    kit.text(slide, x + 0.16, y + 0.08, w - 0.3, value_h, value, size=value_size, bold=True,
             color=color)
    kit.text(slide, x + 0.16, y + 0.1 + value_h, w - 0.3, h - value_h - 0.14, label, size=size)


def tiles(slide, items, x, y, w, h, *, cols=None, gap=0.14, value_size=26, size=12.5):
    """Lưới ô số liệu; items = (giá trị, nhãn, màu)."""
    cols = cols or len(items)
    rows = (len(items) + cols - 1) // cols
    cell_w = (w - gap * (cols - 1)) / cols
    cell_h = (h - gap * (rows - 1)) / rows
    for index, (value, label, color) in enumerate(items):
        row, col = divmod(index, cols)
        tile(slide, x + col * (cell_w + gap), y + row * (cell_h + gap), cell_w, cell_h, value,
             label, color=color, value_size=value_size, size=size)


def panel(slide, x, y, w, h, heading, body, *, color=NAVY, fill=WHITE, size=13.5, bullets=True,
          line=LINE):
    """Thẻ có tiêu đề màu, viền mảnh; dùng khi cần chữ."""
    kit.card(slide, x, y, w, h, heading, body, accent=color, fill=fill, size=size,
             bullets=bullets, line=line, head_size=14.5)


def pill(slide, x, y, w, h, label, *, fill=NAVY, color=WHITE, size=12, bold=True):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w),
                                   Inches(h))
    shape.adjustments[0] = 0.5
    shape.fill.solid()
    shape.fill.fore_color.rgb = kit.rgb(fill)
    shape.line.fill.background()
    shape.shadow.inherit = False
    frame = shape.text_frame
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(frame, side, Inches(0.04))
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.word_wrap = True
    paragraph = frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.CENTER
    run = paragraph.add_run()
    run.text = label
    run.font.name, run.font.size, run.font.bold = kit.FONT, Pt(size), bold
    run.font.color.rgb = kit.rgb(color)
    return shape


def line(slide, x1, y1, x2, y2, *, color=GRAY, width=1.5, dash=False):
    connector = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                           Inches(x2), Inches(y2))
    connector.line.color.rgb = kit.rgb(color)
    connector.line.width = Pt(width)
    if dash:
        connector.line.dash_style = 4
    return connector


def flow(slide, steps, x, y, w, h, *, gap=0.42, size=12.5, head_size=13.5):
    """Chuỗi khối nối bằng mũi tên; steps = (tiêu đề, nội dung, màu)."""
    box_w = (w - gap * (len(steps) - 1)) / len(steps)
    for index, (head, body, color) in enumerate(steps):
        left = x + index * (box_w + gap)
        kit.box(slide, left, y, box_w, h, fill=WHITE, line=color, rounded=True)
        kit.box(slide, left, y, box_w, 0.08, fill=color, line=None)
        kit.text(slide, left + 0.12, y + 0.16, box_w - 0.24, 0.5, head, size=head_size,
                 bold=True, color=color)
        kit.text(slide, left + 0.12, y + 0.16 + head_size / 72 * 1.5 * _lines(head, box_w,
                 head_size), box_w - 0.24, h - 0.7, body, size=size)
        if index < len(steps) - 1:
            kit.arrow(slide, left + box_w + 0.07, y + h / 2 - 0.14, gap - 0.14, 0.28,
                      color=GRAY)


def _lines(text: str, width: float, size: float) -> int:
    """Ước lượng số dòng của tiêu đề khối (Arial đậm ≈ 0,55 em mỗi ký tự)."""
    per_line = max(1, int(width / (size / 72 * 0.55)))
    return max(1, -(-len(text) // per_line))


def numbered(slide, items, x, y, w, *, size=13.5, step=0.62, color=NAVY):
    """Danh sách có số trong vòng tròn; items = chuỗi (có thể chứa **đậm**)."""
    for index, item in enumerate(items):
        top = y + index * step
        kit.badge(slide, x, top + 0.02, str(index + 1), size=0.34, fill=color, color=WHITE,
                  font=12, oval=True)
        kit.text(slide, x + 0.48, top, w - 0.48, step, item, size=size)


def status(slide, x, y, w, label):
    """Nhãn mức đạt: Đạt / Một phần / Đạt (âm tính) / Đạt, có giới hạn."""
    fill = {"Đạt": GREEN, "Một phần": YELLOW, "Đạt (âm tính)": BLUE}.get(label, GRAY)
    color = NAVY if fill == YELLOW else WHITE
    pill(slide, x, y, w, 0.3, label, fill=fill, color=color, size=11)


def simple_table(slide, header, rows, x, y, w, *, widths=None, size=12, row_h=0.34,
                 bold_rows=(), shade_rows=(), head_fill=NAVY):
    """Bảng từ danh sách chuỗi (số đã chép từ báo cáo); ô có **…** in đậm."""
    data = kit.TableData(header, rows, [i in shade_rows for i in range(len(rows))], "")
    shape = kit.table(slide, data, x, y, w, widths=widths, size=size, row_h=row_h,
                      head_fill=head_fill)
    for r_index in bold_rows:
        for cell in shape.table.rows[r_index + 1].cells:
            for run in cell.text_frame.paragraphs[0].runs:
                run.font.bold = True
    return shape


def dark_statement(deck: base.Deck, kicker: str, lines: list[str], foot: str, notes: str):
    """Slide nền tối cho luận điểm: một câu lớn, vài dòng phụ."""
    slide = deck.dark()
    kit.text(slide, 0.9, 1.0, 11.5, 0.5, kicker, size=16, bold=True, color=YELLOW)
    kit.text(slide, 0.9, 1.6, 11.5, 2.4, lines[0], size=32, bold=True, color=WHITE)
    kit.text(slide, 0.9, 4.0, 11.5, 2.3, lines[1:], size=18, color="D6E2F0", bullets=True,
             space=8)
    kit.text(slide, 0.9, 6.55, 11.5, 0.4, foot, size=12, color="A9BCD3", italic=True)
    kit.notes(slide, notes)
    return slide


def warn(slide, x, y, w, h, heading, body, *, size=13):
    panel(slide, x, y, w, h, heading, body, color=WARN_TEXT, fill=WARN_FILL, line=WARN_FILL,
          size=size)


def note_box(slide, x, y, w, h, heading, body, *, size=13):
    panel(slide, x, y, w, h, heading, body, color=BLUE, fill=READ_FILL, line=READ_FILL,
          size=size)


def gap_bar(slide, x, y, w, label, before, after, scale, *, color=BLUE, size=12.5,
            before_text="", after_text=""):
    """Một hàng 'trước → sau' dạng thanh ngang: thanh xám là trước, thanh màu là sau."""
    kit.text(slide, x, y, 2.6, 0.5, label, size=size, anchor=MSO_ANCHOR.MIDDLE)
    bar_x, bar_w = x + 2.7, w - 2.7 - 1.9
    kit.box(slide, bar_x, y + 0.05, bar_w * before / scale, 0.17, fill="C3CBD6", line=None)
    kit.box(slide, bar_x, y + 0.27, bar_w * after / scale, 0.17, fill=color, line=None)
    kit.text(slide, bar_x + bar_w + 0.1, y, 1.8, 0.5, [
        [kit.Run(before_text, color=GRAY), kit.Run(" → ", color=GRAY),
         kit.Run(after_text, bold=True, color=color)]], size=size, anchor=MSO_ANCHOR.MIDDLE)


__all__ += ["GREEN_FILL", "RED_FILL", "READ_FILL", "WARN_FILL", "WARN_TEXT"]

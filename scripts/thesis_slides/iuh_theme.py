"""Giao diện bộ hội đồng v6 theo template PowerPoint IUH bản v2 (16:9), người dùng đưa ngày 21/12.

Người dùng muốn đổi mạnh hình thức theo bộ nhận diện mới của trường, giữ nội dung. Mỗi slide đặt
một ảnh nền của template (`iuh_backgrounds`) làm lớp dưới cùng, tên "Background" để `check_style`
không tính nó là hình minh họa:

- Slide nội dung: header xanh có logo, tiêu đề chữ trắng nằm trong header cạnh logo; câu ý chính
  xám ngay dưới header, nhãn mức đóng góp canh phải cùng dòng; chân trang (phần, số trang) chữ
  trắng trong tab xanh viền vàng ở góc dưới trái. Dải chữ dọc "Innovation - Unity - Humanity" nằm
  ở mép phải, nên nội dung dừng ở `CONTENT_RIGHT` (`plain.area`).
- Bìa: dải chevron và ảnh tòa nhà mờ của template, chữ trên một lớp trắng trong suốt.
- Nội dung (mục lục): nền xanh có hoa văn, năm chặng nối nhau, chặng LBR tô vàng.
- Cảm ơn: slide kết của template (ảnh trong khung lục giác), chữ bên trái.

Bỏ khung trắng, họa tiết góc và vạch tiến độ của kiểu v5: header và tab của template thay chỗ.
"""

from __future__ import annotations

from collections.abc import Sequence

from lxml import etree
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import plain
from scripts.thesis_slides.iuh_backgrounds import background_path

SLIDE_W, SLIDE_H = 13.333, 7.5
CONTENT_RIGHT = 12.3          # dải chữ dọc của template bắt đầu ở x ≈ 12,48 in
TITLE_X, TITLE_RIGHT = 3.05, 12.2   # logo trong header dừng ở x ≈ 2,69 in; header cao 1,22 in
TITLE_PT = 28
LEAD_Y, LEAD_PT = 1.34, 17
TAB_X, TAB_Y, TAB_W, TAB_H = 0.6, 6.88, 6.55, 0.5   # tab dưới trái: y ≥ 6,80, x ≤ 7,5 in
FOOTER_PT = 13
YELLOW = "F5B21B"
NAVY = "21409A"               # màu header của template
ON_BLUE_MUTED = "C9D6F2"
TAGS_W = 4.2


def background(slide, kind: str) -> None:
    """Ảnh nền template phủ cả slide, đặt dưới mọi hình khác."""
    picture = slide.shapes.add_picture(str(background_path(kind)), 0, 0, Inches(SLIDE_W),
                                       Inches(SLIDE_H))
    picture.name = "Background"
    tree = slide.shapes._spTree
    tree.remove(picture._element)
    tree.insert(2, picture._element)  # sau nvGrpSpPr và grpSpPr


def _restyle(slide, badge: str) -> None:
    """Bỏ ô số phần; tiêu đề vào header (chữ trắng); chân trang vào tab xanh (chữ trắng)."""
    for shape in list(slide.shapes):
        if not shape.has_text_frame:
            continue
        text = shape.text_frame.text
        if shape.name == "Title":
            shape.left, shape.top = Inches(TITLE_X), Inches(0.08)
            shape.width, shape.height = Inches(TITLE_RIGHT - TITLE_X), Inches(1.06)
            _paint(shape, TITLE_PT, kit.WHITE)
        elif text == badge:
            shape._element.getparent().remove(shape._element)
        elif text.startswith(("Phần ", "Phụ lục ")):
            shape.left, shape.top = Inches(TAB_X), Inches(TAB_Y)
            shape.width, shape.height = Inches(TAB_W), Inches(TAB_H)
            shape.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
            for paragraph in shape.text_frame.paragraphs:
                paragraph.alignment = PP_ALIGN.LEFT
            _paint(shape, FOOTER_PT, kit.WHITE)


def _paint(shape, size: float, color: str) -> None:
    for paragraph in shape.text_frame.paragraphs:
        for run in paragraph.runs:
            run.font.size = Pt(size)
            run.font.color.rgb = kit.rgb(color)


def _tags(slide, tags: Sequence[str]) -> None:
    """Nhãn mức đóng góp canh phải trên dòng câu ý chính (ô vuông và chữ cùng màu mức)."""
    if not tags:
        return
    runs = []
    for key in tags:
        label, color = plain.LEVELS[key]
        runs.append(kit.Run(f"   ■ {label}", bold=True, color=color))
    kit.text(slide, CONTENT_RIGHT - TAGS_W, LEAD_Y, TAGS_W, 0.42, [runs], size=14,
             align=PP_ALIGN.RIGHT, name="Tags")


def _lead(slide, lead: str | None, tags: Sequence[str]) -> None:
    if lead:
        width = CONTENT_RIGHT - plain.LEFT - (TAGS_W if tags else 0.0)
        kit.text(slide, plain.LEFT, LEAD_Y, width, 0.42, lead, size=LEAD_PT, color=plain.MUTED)
    _tags(slide, tags)


def page(deck: Deck, section: int, heading: str, lead: str | None = None, *,
         tags: Sequence[str] = ()):
    """Slide nội dung trên nền template; nội dung đặt trong `plain.CONTENT_TOP`–`CONTENT_BOTTOM`."""
    slide = deck.content(section, heading)
    background(slide, "content")
    _restyle(slide, f"0{section}")
    _lead(slide, lead, tags)
    return slide


def appendix_page(deck: Deck, heading: str, lead: str | None = None, *,
                  tags: Sequence[str] = ()):
    """Slide phụ lục cùng kiểu; tab ghi "Phụ lục N · không trình bày, dùng khi được hỏi"."""
    slide = deck.appendix_slide(heading)
    background(slide, "content")
    _restyle(slide, "PL")
    _lead(slide, lead, tags)
    return slide


# ---------------------------------------------------------------- bìa, mục lục, cảm ơn


def _alpha_box(slide, x: float, y: float, w: float, h: float, fill: str, alpha: int,
               *, rounded: bool = True, name: str | None = None):
    """Khối màu có độ trong suốt (`alpha`: phần trăm đục)."""
    shape = kit.box(slide, x, y, w, h, fill=fill, line=None, rounded=rounded, name=name)
    if rounded:
        shape.adjustments[0] = 0.04
    color = shape._element.spPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
    etree.SubElement(color, qn("a:alpha"), val=str(alpha * 1000))
    return shape


def _clear(slide) -> None:
    for shape in list(slide.shapes):
        shape._element.getparent().remove(shape._element)


def cover(deck: Deck, *, title: str, subtitle: str, kind: str, students: Sequence[tuple[str, str]],
          advisors: Sequence[str], place: str) -> None:
    """Bìa: nền chevron và tòa nhà mờ của template; khối chữ trên lớp trắng trong suốt."""
    slide = deck.pres.slides[0]
    deck.count += 1
    _clear(slide)
    background(slide, "cover")
    _alpha_box(slide, 0.6, 1.55, 12.13, 5.45, "FFFFFF", 82, name="Cover panel")
    x, w = 1.0, 11.3
    kit.text(slide, x, 1.85, w, 0.36, kind, size=15, bold=True, color=plain.BLUE)
    kit.box(slide, x, 2.3, 1.3, 0.07, fill=YELLOW, line=None)
    kit.text(slide, x, 2.5, w, 1.45, title, size=32, bold=True, color=NAVY)
    kit.text(slide, x, 3.98, w, 0.4, subtitle, size=16, italic=True, color=plain.MUTED)
    columns = [
        (x, "Sinh viên thực hiện",
         [[kit.Run(name, bold=True, color=NAVY), kit.Run(f"  {code}", color=plain.MUTED)]
          for name, code in students]),
        (x + 5.6, "Giảng viên hướng dẫn",
         [[kit.Run(name, bold=True, color=NAVY)] for name in advisors]),
    ]
    for left, label, lines in columns:
        kit.text(slide, left, 4.75, 5.2, 0.34, label, size=15, color=plain.MUTED)
        kit.text(slide, left, 5.12, 5.2, 0.85, lines, size=18, space=3)
    kit.text(slide, x, 6.35, w, 0.36, place, size=15, color=plain.MUTED)


def agenda(deck: Deck, title: str, items: Sequence[str], *, focus: int) -> None:
    """Mục lục trên nền xanh: năm chặng nối bằng một đường, chặng `focus` (1-based) tô vàng."""
    slide = deck.content(1, title)
    background(slide, "blue")
    _restyle(slide, "01")
    heading = next(shape for shape in slide.shapes if shape.name == "Title")
    heading.left, heading.top = Inches(0.9), Inches(1.55)
    heading.width, heading.height = Inches(8.0), Inches(0.9)
    _paint(heading, 36, kit.WHITE)
    kit.box(slide, 0.9, 2.45, 1.3, 0.07, fill=YELLOW, line=None)
    count = len(items)
    left, right, y, size = 1.55, 11.1, 3.75, 1.05
    step = (right - left) / (count - 1)
    kit.box(slide, left, y - 0.02, right - left, 0.04, fill=ON_BLUE_MUTED, line=None)
    for index, label in enumerate(items, start=1):
        cx = left + (index - 1) * step
        chosen = index == focus
        circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - size / 2),
                                        Inches(y - size / 2), Inches(size), Inches(size))
        circle.fill.solid()
        circle.fill.fore_color.rgb = kit.rgb(YELLOW if chosen else NAVY)
        circle.line.color.rgb = kit.rgb(YELLOW if chosen else kit.WHITE)
        circle.line.width = Pt(2.5)
        circle.shadow.inherit = False
        kit.text(slide, cx - size / 2, y - size / 2, size, size, str(index), size=30, bold=True,
                 color=NAVY if chosen else kit.WHITE, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE)
        kit.text(slide, cx - 1.1, y + 0.75, 2.2, 0.9, label, size=21, bold=chosen,
                 color=YELLOW if chosen else kit.WHITE, align=PP_ALIGN.CENTER)


def closing(deck: Deck, thanks: str, headline: str, invite: str, people: Sequence[str]) -> None:
    """Slide kết của template: ảnh trong khung lục giác bên phải, chữ bên trái."""
    slide = deck.dark()
    background(slide, "end")
    x, w = 0.75, 6.1
    kit.text(slide, x, 1.75, w, 1.3, thanks, size=32, bold=True, color=NAVY)
    kit.box(slide, x, 3.12, 1.3, 0.07, fill=YELLOW, line=None)
    kit.text(slide, x, 3.35, w, 1.3, headline, size=19, color=kit.TEXT)
    kit.text(slide, x, 4.75, w, 0.8, invite, size=17, italic=True, color=plain.MUTED)
    kit.text(slide, x, 5.75, 5.4, 0.7, list(people), size=14, color=plain.MUTED)


__all__ = ["CONTENT_RIGHT", "agenda", "appendix_page", "background", "closing", "cover", "page"]

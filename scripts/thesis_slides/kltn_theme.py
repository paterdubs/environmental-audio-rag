"""Giao diện bộ hội đồng v7 theo mẫu slide KLTN của thầy (`report/KLTN_Slide.pptx`, gửi 21/12).

Mẫu có năm slide: bìa, NỘI DUNG (SmartArt năm mục: Tổng quan, Cơ sở lý thuyết, Mô hình đề xuất,
Thực nghiệm, Kết luận), công trình công bố, thông tin liên hệ, cảm ơn. Nền trắng, logo IUH ở góc
trái trên, chữ Times New Roman; tiêu đề slide nội dung in hoa, đậm, màu xanh 2E58A6, đặt cạnh logo;
dòng khoa trên bìa màu đỏ. Mẫu không có slide nội dung minh họa, nên slide nội dung (`page`) dựng
theo đúng các nét đó: logo, tiêu đề in hoa xanh, một đường kẻ mảnh, câu ý chính xám, chân trang ghi
phần và số trang.

Cách dùng mẫu: mở thẳng tệp của thầy, giữ bìa, NỘI DUNG (SmartArt giữ nguyên vì năm mục đã đúng),
liên hệ và cảm ơn; bỏ slide công trình công bố (nhóm chưa có công bố, người dùng đồng ý bỏ 21/12).
Slide nội dung thêm vào sau, rồi `finish_main` dời liên hệ và cảm ơn xuống cuối bộ chính; phụ lục
thêm sau cùng. Chữ của các khối dùng chung (`plain`, `kit`) đổi sang Times New Roman trong lúc dựng
(`times_font`). Thông tin liên hệ (email) do người dùng cung cấp 21/12 để in lên slide.
"""

from __future__ import annotations

import io
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.packuri import PackURI
from pptx.util import Inches, Pt

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import plain

TEMPLATE = kit.ROOT / "report" / "KLTN_Slide.pptx"
FONT = "Times New Roman"
TITLE_BLUE = "2E58A6"      # tiêu đề "CÔNG TRÌNH CÔNG BỐ" của mẫu
NAME_BLUE = "153898"       # tiêu đề "THÔNG TIN LIÊN HỆ" của mẫu
DATE_BLUE = "0070C0"
BLACK = "000000"
LOGO_BOX = (0.42, 0.23, 2.51, 0.72)
TITLE_X, TITLE_Y, TITLE_W, TITLE_H = 3.1, 0.2, 9.8, 0.78
TITLE_PT, TITLE_MIN_PT = 30, 22
RULE_Y = 1.07
LEAD_Y, LEAD_PT = 1.17, 18
TAGS_W = 4.2
FOOTER_Y, FOOTER_PT = 7.02, 12
# Thứ tự slide trong mẫu (đếm từ 0).
COVER, AGENDA, PUBLICATIONS, CONTACT, THANKS = range(5)

TITLE = ("Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa "
         "trên RAG")
CLASS = "KHDL18A"
STUDENTS = (("Phạm Hoàng Phát", "22703861", "22703861.phat@student.iuh.edu.vn"),
            ("Thân Trọng Tính", "22665711", "22665711.tinh@student.iuh.edu.vn"))
ADVISORS = (("TS. Huỳnh Công Bằng", "bang_01036047@iuh.edu.vn"),
            ("TS. Nguyễn Minh Hạnh", "hanh_01036046@iuh.edu.vn"))
DATE = "TP. Hồ Chí Minh, 23/12/2026"   # giữ ngày của mẫu (người dùng 21/12)


@contextmanager
def times_font() -> Iterator[None]:
    """Tạm đổi phông của `kit.text` (dùng chung cho mọi khối chữ) sang Times New Roman."""
    saved = kit.FONT
    kit.FONT = FONT
    try:
        yield
    finally:
        kit.FONT = saved


@dataclass
class KltnDeck(Deck):
    """Deck trên mẫu của thầy: slide nội dung và phụ lục dùng layout trắng "Blank" của mẫu."""

    logo: bytes = b""
    tail: list = field(default_factory=list)   # sldId của slide liên hệ và cảm ơn

    def content(self, section: int, heading: str, *, key: str | None = None):
        slide = self.pres.slides.add_slide(self.layout("Blank"))
        self.count += 1
        if key:
            self.pages[key] = self.count
        _chrome(slide, self.logo, heading,
                f"Phần {section} · {self.sections[section]}    {self.count} / {self.total}")
        return slide

    def appendix_slide(self, heading: str):
        slide = self.pres.slides.add_slide(self.layout("Blank"))
        self.appendix += 1
        _chrome(slide, self.logo, heading,
                f"Phụ lục {self.appendix} · không trình bày, dùng khi được hỏi")
        return slide

    def finish_main(self) -> None:
        """Dời slide liên hệ và cảm ơn của mẫu xuống sau slide nội dung cuối cùng."""
        ids = self.pres.slides._sldIdLst
        for slide_id in self.tail:
            ids.remove(slide_id)
            ids.append(slide_id)


def open_deck(sections: dict[int, str], total: int) -> KltnDeck:
    """Mở mẫu của thầy, bỏ slide công trình công bố, giữ bốn slide còn lại."""
    pres = Presentation(str(TEMPLATE))
    ids = pres.slides._sldIdLst
    slide_ids = list(ids)
    if len(slide_ids) != 5:
        raise ValueError(f"Mẫu {TEMPLATE.name} có {len(slide_ids)} slide, cần đúng 5")
    logo = next(shape.image.blob for shape in pres.slides[COVER].shapes
                if shape.shape_type == MSO_SHAPE_TYPE.PICTURE)
    dropped = slide_ids[PUBLICATIONS]
    pres.part.drop_rel(dropped.rId)
    ids.remove(dropped)
    # python-pptx đặt tên slide mới theo số slide hiện có ("slide5.xml" khi còn bốn), nên phải
    # đánh lại tên các slide còn lại cho liền nhau, không thì tên trùng khi lưu.
    for number, slide in enumerate(pres.slides, start=1):
        slide.part.partname = PackURI(f"/ppt/slides/slide{number}.xml")
    return KltnDeck(pres, sections=dict(sections), total=total, logo=logo,
                    tail=[slide_ids[CONTACT], slide_ids[THANKS]])


# ---------------------------------------------------------------- khung slide nội dung


def _chrome(slide, logo: bytes, heading: str, footer: str) -> None:
    x, y, w, h = LOGO_BOX
    picture = slide.shapes.add_picture(io.BytesIO(logo), Inches(x), Inches(y), Inches(w),
                                       Inches(h))
    picture.name = "Logo"
    text = heading.upper()
    kit.text(slide, TITLE_X, TITLE_Y, TITLE_W, TITLE_H, text, size=title_size(text), bold=True,
             color=TITLE_BLUE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="Title")
    kit.box(slide, LOGO_BOX[0], RULE_Y, 13.333 - 2 * LOGO_BOX[0], 0.025, fill=TITLE_BLUE,
            line=None, name="Rule")
    kit.text(slide, 6.3, FOOTER_Y, 6.6, 0.34, footer, size=FOOTER_PT, color=plain.MUTED,
             align=PP_ALIGN.RIGHT, name="Footer")


def title_size(text: str) -> int:
    """Cỡ tiêu đề lớn nhất (từ 30 pt) để chữ in hoa đậm nằm trên một dòng trong khung tiêu đề."""
    size = TITLE_PT
    while size > TITLE_MIN_PT and len(text) * size / 72 * 0.64 > TITLE_W - 0.2:
        size -= 1
    return size


def _lead(slide, lead: str | None, tags: Sequence[str]) -> None:
    if lead:
        width = plain.RIGHT - plain.LEFT - (TAGS_W if tags else 0.0)
        kit.text(slide, plain.LEFT, LEAD_Y, width, 0.45, lead, size=LEAD_PT, italic=True,
                 color=plain.MUTED)
    if tags:
        runs = []
        for key in tags:
            label, color = plain.LEVELS[key]
            runs.append(kit.Run(f"   ■ {label}", bold=True, color=color))
        kit.text(slide, plain.RIGHT - TAGS_W, LEAD_Y + 0.04, TAGS_W, 0.42, [runs], size=14,
                 align=PP_ALIGN.RIGHT, name="Tags")


def page(deck: KltnDeck, section: int, heading: str, lead: str | None = None, *,
         tags: Sequence[str] = ()):
    """Slide nội dung; thân slide đặt trong `plain.CONTENT_TOP`–`CONTENT_BOTTOM`."""
    slide = deck.content(section, heading)
    _lead(slide, lead, tags)
    return slide


def appendix_page(deck: KltnDeck, heading: str, lead: str | None = None, *,
                  tags: Sequence[str] = ()):
    """Slide phụ lục cùng kiểu; chân trang "Phụ lục N · không trình bày, dùng khi được hỏi"."""
    slide = deck.appendix_slide(heading)
    _lead(slide, lead, tags)
    return slide


# ---------------------------------------------------------------- bìa, nội dung, liên hệ, cảm ơn


def _set_text(shape, text: str, size: float | None = None) -> None:
    """Thay chữ của khung mẫu mà giữ định dạng run đầu (phông, đậm, màu của mẫu)."""
    paragraphs = shape.text_frame.paragraphs
    first = paragraphs[0]
    for extra in paragraphs[1:]:
        extra._p.getparent().remove(extra._p)
    runs = first.runs
    runs[0].text = text
    for extra in runs[1:]:
        extra._r.getparent().remove(extra._r)
    if size:
        runs[0].font.size = Pt(size)


def _remove(shape) -> None:
    shape._element.getparent().remove(shape._element)


def _person_lines(label: str, people: Sequence[tuple[str, str]]) -> list[list[kit.Run]]:
    lines = []
    for index, (name, detail) in enumerate(people):
        head = kit.Run(f"{label} " if index == 0 else "", color=BLACK)
        lines.append([head, kit.Run(name.upper(), bold=True, color=BLACK)])
        lines.append([kit.Run(detail, color=plain.MUTED)])
    return lines


def cover(deck: KltnDeck) -> None:
    """Bìa của mẫu: giữ logo, dòng khoa, dòng chuyên ngành và dòng ngày; điền tên đề tài, nhóm."""
    slide = deck.pres.slides[COVER]
    deck.count += 1
    for shape in list(slide.shapes):
        if not shape.has_text_frame:
            continue
        text = shape.text_frame.text
        if shape.name == "Title 1":
            _set_text(shape, TITLE.upper(), 36)
        elif text.startswith("SVTH"):
            _remove(shape)
        elif "Chí Minh, " in text:
            _set_text(shape, DATE)
    students = [(f"{name} – MSSV {code}", email) for name, code, email in STUDENTS]
    kit.text(slide, 0.75, 4.32, 6.3, 1.7, _person_lines("SVTH:", students), size=20, space=2,
             name="Students")
    kit.text(slide, 7.35, 4.32, 5.6, 1.7, _person_lines("GVHD:", ADVISORS), size=20, space=2,
             name="Advisors")
    kit.text(slide, 0.75, 6.2, 11.85, 0.4,
             f"Lớp {CLASS} · Bộ môn Khoa học Dữ liệu, Khoa Công nghệ Thông tin, Trường Đại học "
             "Công nghiệp Thành phố Hồ Chí Minh", size=16, color=BLACK, align=PP_ALIGN.CENTER,
             name="Affiliation")


def agenda(deck: KltnDeck) -> None:
    """NỘI DUNG của mẫu giữ nguyên: SmartArt đã đúng năm mục của bộ v7."""
    deck.count += 1


def contact(deck: KltnDeck) -> None:
    """THÔNG TIN LIÊN HỆ: giữ tiêu đề của mẫu, bốn người xếp lưới 2 × 2 theo cách ghi của mẫu."""
    slide = deck.pres.slides[list(deck.pres.slides._sldIdLst).index(deck.tail[0])]
    deck.count += 1
    for shape in list(slide.shapes):
        if shape.has_text_frame and shape.text_frame.text.strip() != "THÔNG TIN LIÊN HỆ":
            _remove(shape)
    cells = [
        *[(name, [f"• MSSV: {code}, Lớp {CLASS}", f"• {email}"])
          for name, code, email in STUDENTS],
        *[(name, ["• Bộ môn Khoa học Dữ liệu", f"• {email}"]) for name, email in ADVISORS],
    ]
    for index, (name, lines) in enumerate(cells):
        x = 0.75 + (index % 2) * 6.2
        y = 2.2 + (index // 2) * 2.05
        paras = [[kit.Run(name, bold=True, color=NAME_BLUE)], *[[kit.Run(line)] for line in lines]]
        kit.text(slide, x, y, 5.9, 1.8, paras, size=22, color=BLACK, space=4,
                 name=f"Person {index + 1}")
    kit.text(slide, 0.75, 6.4, 11.85, 0.45,
             "Khoa Công nghệ Thông tin · Trường Đại học Công nghiệp Thành phố Hồ Chí Minh",
             size=18, color=plain.MUTED, align=PP_ALIGN.CENTER, name="Affiliation")


def thanks(deck: KltnDeck) -> None:
    """CẢM ƠN của mẫu giữ nguyên."""
    deck.count += 1


__all__ = ["ADVISORS", "FONT", "KltnDeck", "STUDENTS", "TEMPLATE", "agenda", "appendix_page",
           "contact", "cover", "open_deck", "page", "thanks", "times_font", "title_size"]

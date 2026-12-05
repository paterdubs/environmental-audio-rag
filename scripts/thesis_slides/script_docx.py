"""Đổi kịch bản đọc (.md) thành bản Word dễ đọc khi trình bày, rồi để Word xuất PDF.

Pandoc chuyển Markdown sang DOCX; sau đó định dạng lại: chữ 14 pt, mỗi slide sang trang mới, dòng
"Chỉ vào" màu xám nghiêng, "(có thể bỏ)" màu cam, khung "Nếu thầy hỏi" nền xanh nhạt và khung
"Để hiểu" nền vàng nhạt (hai phần không đọc), bảng chữ 11 pt có viền, số trang ở chân trang.

    .venv/Scripts/python.exe -m scripts.thesis_slides.script_docx
    powershell -File scripts/update_docx_fields.ps1 -Path report/slide/kich_ban_doc_tien_do_v4.docx
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from scripts.thesis_slides.progress_v4 import SCRIPT, STUDY_STYLE

FONT = "Times New Roman"
GRAY = RGBColor(0x6B, 0x72, 0x80)
BLUE = RGBColor(0x1F, 0x3A, 0x5F)
ORANGE = RGBColor(0xB4, 0x5A, 0x00)
STUDY_INK = RGBColor(0x3D, 0x2E, 0x0A)
NOTE_FILL = "EAF1F8"
STUDY_FILL = "FFF4D6"
BODY_STYLES = ("Normal", "Body Text", "First Paragraph", "Compact")


def pandoc(source: Path, target: Path) -> None:
    exe = shutil.which("pandoc")
    if exe is None:
        raise SystemExit("Không tìm thấy pandoc trên PATH")
    subprocess.run([exe, str(source), "-f", "markdown", "-t", "docx", "-o", str(target)],
                   check=True)


def set_font(style, size: float, bold: bool | None = None, color: RGBColor | None = None) -> None:
    style.font.name = FONT
    style.font.size = Pt(size)
    rpr = style.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.append(fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(attr), FONT)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        fonts.attrib.pop(qn(attr), None)
    if bold is not None:
        style.font.bold = bold
    if color is not None:
        style.font.color.rgb = color


def page_and_styles(doc) -> None:
    for section in doc.sections:
        section.page_height, section.page_width = Cm(29.7), Cm(21.0)
        section.left_margin = section.right_margin = Cm(2.2)
        section.top_margin = section.bottom_margin = Cm(2.0)
    names = {style.name for style in doc.styles}
    for name in BODY_STYLES:
        if name in names:
            style = doc.styles[name]
            set_font(style, 14)
            style.paragraph_format.line_spacing = 1.35
            style.paragraph_format.space_after = Pt(8)
            style.paragraph_format.space_before = Pt(0)
    for name, size in (("Title", 20), ("Heading 1", 20), ("Heading 2", 18), ("Heading 3", 15)):
        if name in names:
            set_font(doc.styles[name], size, True, BLUE)
    doc.styles["Heading 2"].paragraph_format.space_after = Pt(12)
    doc.styles["Heading 2"].paragraph_format.space_before = Pt(0)


def shade(paragraph, fill: str) -> None:
    ppr = paragraph._p.get_or_add_pPr()
    node = OxmlElement("w:shd")
    node.set(qn("w:val"), "clear")
    node.set(qn("w:color"), "auto")
    node.set(qn("w:fill"), fill)
    ppr.append(node)


def _style_runs(paragraph, size: float, color: RGBColor, italic: bool = False) -> None:
    for run in paragraph.runs:
        run.font.size = Pt(size)
        run.font.color.rgb = color
        run.italic = italic or run.italic


def is_list_item(paragraph) -> bool:
    ppr = paragraph._p.pPr
    return ppr is not None and ppr.numPr is not None


def style_study(paragraph) -> None:
    """Khung "Để hiểu": nền vàng nhạt, chữ 13 pt, để phân biệt với lời đọc và khung hỏi đáp."""
    shade(paragraph, STUDY_FILL)
    paragraph.paragraph_format.space_after = Pt(4)
    paragraph.paragraph_format.line_spacing = 1.25
    _style_runs(paragraph, 13, STUDY_INK)


def style_paragraph(paragraph) -> None:
    text = paragraph.text.strip()
    if paragraph.style.name == "Heading 2":
        if text.startswith(("Slide", "Phụ", "Học trước", "Bảng thuật ngữ")):
            paragraph.paragraph_format.page_break_before = True
        return
    if paragraph.style.name == STUDY_STYLE:
        style_study(paragraph)
        return
    if paragraph.style.name == "Block Text":
        shade(paragraph, NOTE_FILL)
        paragraph.paragraph_format.left_indent = Cm(0.3)
        paragraph.paragraph_format.space_after = Pt(4)
        _style_runs(paragraph, 12.5, BLUE)
    elif text.startswith("Chỉ vào"):
        paragraph.paragraph_format.space_after = Pt(4)
        _style_runs(paragraph, 12, GRAY, italic=True)
        paragraph.runs[0].text = "▸ " + paragraph.runs[0].text
    elif text.startswith("(Sang slide"):
        paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        _style_runs(paragraph, 12, GRAY)
    elif text.startswith("(có thể bỏ)") and paragraph.runs:
        paragraph.runs[0].font.color.rgb = ORANGE


def grid(table) -> None:
    """Viền mảnh cho mọi ô (kiểu bảng của Pandoc chỉ kẻ dưới hàng tiêu đề)."""
    tblpr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        node = OxmlElement(f"w:{edge}")
        for key, value in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", "9CA3AF")):
            node.set(qn(f"w:{key}"), value)
        borders.append(node)
    tblpr.append(borders)


def style_tables(doc) -> None:
    for table in doc.tables:
        grid(table)
        for row_index, row in enumerate(table.rows):
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.line_spacing = 1.1
                    paragraph.paragraph_format.space_after = Pt(2)
                    for run in paragraph.runs:
                        run.font.size = Pt(11)
                        run.font.bold = True if row_index == 0 else run.font.bold


def footer_page_number(doc) -> None:
    footer = doc.sections[0].footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run()
    for tag, text in (("begin", None), (None, " PAGE "), ("end", None)):
        if tag:
            node = OxmlElement("w:fldChar")
            node.set(qn("w:fldCharType"), tag)
        else:
            node = OxmlElement("w:instrText")
            node.set(qn("xml:space"), "preserve")
            node.text = text
        run._r.append(node)
    run.font.size = Pt(11)


def restyle(path: Path) -> None:
    doc = Document(str(path))
    page_and_styles(doc)
    body = doc.element.body
    in_study = False
    for paragraph in list(doc.paragraphs):
        # Đường kẻ ngang của Markdown: bỏ, vì mỗi slide đã sang trang mới.
        if not paragraph.text.strip() and paragraph._p.find(".//" + qn("w:pict")) is not None:
            body.remove(paragraph._p)
            continue
        # Pandoc không gán kiểu riêng cho mục danh sách nằm trong khối, nên mục danh sách ngay
        # sau một đoạn "Để hiểu" vẫn thuộc khung đó.
        if paragraph.style.name == STUDY_STYLE or (in_study and is_list_item(paragraph)):
            in_study = True
            style_study(paragraph)
            continue
        in_study = False
        style_paragraph(paragraph)
    style_tables(doc)
    footer_page_number(doc)
    doc.save(str(path))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", type=Path, default=SCRIPT)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = args.output or args.source.with_suffix(".docx")
    pandoc(args.source, output)
    restyle(output)
    print(f"Đã ghi {output}")


if __name__ == "__main__":
    main()

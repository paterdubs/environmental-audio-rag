"""Dựng tài liệu hỏi đáp hội đồng (slide v82 + báo cáo v3) thành DOCX.

Nguồn chữ là các tệp parts/*.md, ghép theo thứ tự tên tệp. Pandoc đổi Markdown sang DOCX; sau đó
chỉnh khổ giấy, phông, tô nền khung "Trả lời" (xanh) và "Lưu ý" (vàng), bảng và số trang. Mục lục
cập nhật bằng Word:

    .venv/Scripts/python.exe report/hoi_dap_hoi_dong/build_docx.py
    powershell -File scripts/update_docx_fields.ps1 -Path report/hoi_dap_hoi_dong_v82.docx
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from scripts.thesis_slides.script_docx import (  # noqa: E402
    FONT,
    NOTE_FILL,
    STUDY_FILL,
    footer_page_number,
    grid,
    set_font,
    shade,
)

PARTS = HERE / "parts"
OUT = HERE / "out"
OUTPUT = ROOT / "report" / "hoi_dap_hoi_dong_v82.docx"
BLUE = RGBColor(0x1F, 0x3A, 0x5F)
INK = RGBColor(0x1F, 0x23, 0x28)
GREY = RGBColor(0x55, 0x5B, 0x66)
ANSWER, CAUTION = "Trả lời", "Lưu ý"
BOX_FILL = {ANSWER: NOTE_FILL, CAUTION: STUDY_FILL}
SEPARATOR = re.compile(r"^\|(\s*:?-+:?\s*\|)+\s*$")


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def column_width(header: str, body: list[str]) -> int:
    """Tiêu đề được xuống dòng nên chỉ tính từ dài nhất; ô thân tính cả chuỗi."""
    longest_word = max((len(word) for word in header.split()), default=0)
    return max(8, min(40, max([longest_word, *(len(cell) for cell in body)])))


def balance_tables(text: str) -> str:
    """Số gạch ở dòng phân cách tỉ lệ với ô dài nhất của cột, để Pandoc chia bề rộng cột hợp lý."""
    lines = text.split("\n")
    for index, line in enumerate(lines):
        if not SEPARATOR.match(line) or index == 0:
            continue
        block = [lines[index - 1]]
        for row in lines[index + 1:]:
            if not row.startswith("|"):
                break
            block.append(row)
        header, rows = cells(block[0]), [cells(row) for row in block[1:]]
        widths = [column_width(header[col], [row[col] for row in rows if col < len(row)])
                  for col in range(len(cells(line)))]
        lines[index] = "|" + "|".join("-" * width for width in widths) + "|"
    return "\n".join(lines)


def source() -> str:
    parts = sorted(PARTS.glob("*.md"))
    if not parts:
        raise SystemExit(f"Không có tệp nguồn trong {PARTS}")
    return balance_tables("\n\n".join(p.read_text(encoding="utf-8").strip() for p in parts) + "\n")


def pandoc(markdown: str, target: Path) -> None:
    exe = shutil.which("pandoc")
    if exe is None:
        raise SystemExit("Không tìm thấy pandoc trên PATH")
    OUT.mkdir(exist_ok=True)
    filled = OUT / "filled.md"
    filled.write_text(markdown, encoding="utf-8")
    subprocess.run([exe, str(filled), "-f", "markdown", "-t", "docx", "--toc",
                    "--toc-depth=2", "-o", str(target)], check=True, cwd=ROOT)


def styles(doc) -> None:
    for section in doc.sections:
        section.page_height, section.page_width = Cm(29.7), Cm(21.0)
        section.left_margin = section.right_margin = Cm(2.0)
        section.top_margin = section.bottom_margin = Cm(2.0)
    names = {style.name for style in doc.styles}
    for name in ("Normal", "Body Text", "First Paragraph", "Compact", ANSWER, CAUTION):
        if name in names:
            style = doc.styles[name]
            set_font(style, 12, color=INK)
            style.paragraph_format.line_spacing = 1.2
            style.paragraph_format.space_after = Pt(6)
            style.paragraph_format.space_before = Pt(0)
    for name, size in (("Title", 20), ("Subtitle", 13), ("Heading 1", 17), ("Heading 2", 14.5),
                       ("Heading 3", 12.5), ("TOC Heading", 15)):
        if name in names:
            set_font(doc.styles[name], size, True, BLUE)
            doc.styles[name].paragraph_format.keep_with_next = True
    if "Heading 3" in names:
        doc.styles["Heading 3"].paragraph_format.space_before = Pt(14)
    if "Verbatim Char" in names:
        doc.styles["Verbatim Char"].font.name = "Consolas"
        doc.styles["Verbatim Char"].font.size = Pt(10.5)


def boxes(doc) -> None:
    """Tô nền hai loại khung; mỗi phần sang trang mới; dòng nghiêng đi liền câu trả lời."""
    previous = ""
    for paragraph in doc.paragraphs:
        name = paragraph.style.name
        if name in BOX_FILL:
            shade(paragraph, BOX_FILL[name])
            paragraph.paragraph_format.left_indent = Cm(0.2)
            paragraph.paragraph_format.right_indent = Cm(0.2)
            paragraph.paragraph_format.space_after = Pt(3)
        if name == "Heading 1":
            paragraph.paragraph_format.page_break_before = True
        if previous == "Heading 3" and name != "Heading 3":
            paragraph.paragraph_format.keep_with_next = True
            for run in paragraph.runs:
                run.font.size = Pt(10.5)
                run.font.color.rgb = GREY
        previous = name


def header_fill(cell) -> None:
    pr = cell._tc.get_or_add_tcPr()
    fill = OxmlElement("w:shd")
    for key, value in (("val", "clear"), ("color", "auto"), ("fill", "EEF2F7")):
        fill.set(qn(f"w:{key}"), value)
    pr.append(fill)


def tables_style(doc) -> None:
    for table in doc.tables:
        grid(table)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        for index, row in enumerate(table.rows):
            for cell in row.cells:
                if index == 0:
                    header_fill(cell)
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.line_spacing = 1.05
                    paragraph.paragraph_format.space_after = Pt(1)
                    for run in paragraph.runs:
                        run.font.size = Pt(10.5)
                        run.font.name = run.font.name or FONT
                        if index == 0:
                            run.font.bold = True


def main() -> None:
    pandoc(source(), OUTPUT)
    doc = Document(str(OUTPUT))
    styles(doc)
    boxes(doc)
    tables_style(doc)
    footer_page_number(doc)
    doc.save(str(OUTPUT))
    print(f"Đã ghi {OUTPUT}")


if __name__ == "__main__":
    main()

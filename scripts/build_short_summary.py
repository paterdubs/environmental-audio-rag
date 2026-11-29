"""Bản tóm tắt kết quả hai trang (giữa kỳ → hiện tại) gửi giảng viên hướng dẫn, trình bày bằng bảng.

Nội dung viết tay ở dưới; mọi con số lấy từ `report/REPORT.docx` (giữa kỳ) và
`report/Khoa_luan_environmental_audio_rag_ban_gon.docx` (hiện tại), đã đối chiếu bằng
`tests/test_short_summary.py`. Không đo mới, không chạm tập kiểm tra. Hướng thay đổi trong
bảng so sánh chỉ là chữ (tăng, giảm, giữ, mới), không có con số tự tính.

    .venv/Scripts/python.exe -m scripts.build_short_summary
    powershell -File scripts/update_docx_fields.ps1 -Path report/tom_tat_ket_qua.docx
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "report" / "tom_tat_ket_qua.docx"
FONT = "Times New Roman"
BLACK = RGBColor(0, 0, 0)  # toàn bộ chữ màu đen; nhấn bằng chữ đậm
BODY_PT = TABLE_PT = 13
FOOTER_PT = 11
CENTERED = {"Giữa kỳ", "Thay đổi", "Mức đạt"}  # cột căn giữa cho dễ so sánh

TITLE = "TÓM TẮT KẾT QUẢ"
SUBTITLE = ("Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường "
            "dựa trên RAG")
PROBLEM = (
    "Từ bản ghi âm môi trường, hệ thống (1) phát hiện sự kiện âm thanh kèm thời điểm bắt đầu và "
    "kết thúc (SED, Sound Event Detection), (2) viết mô tả chỉ dựa trên các sự kiện đã phát "
    "hiện, (3) trả lời câu hỏi về lịch sử bản ghi bằng sinh tăng cường truy hồi (RAG, "
    "Retrieval-Augmented Generation), kèm bản ghi và khoảng thời gian làm bằng chứng. Dữ liệu: "
    "DataSEC (5.048 đoạn) và DataSED (717 bản ghi, 21 lớp).")
LEGEND = ("Số trong ngoặc vuông là khoảng tin cậy 95%. Đo trên tập kiểm tra 139 bản ghi có nhãn. "
          "**F1 theo sự kiện**: độ khớp sự kiện (cao hơn là tốt). **nDCG@10**: chất lượng xếp "
          "hạng kết quả truy hồi (cao hơn là tốt). **Hệ mốc**: hệ khóa ở giữa kỳ.")

# Mỗi bảng: (tiêu đề, hàng đầu, độ rộng cột cm, các hàng). `**` in đậm. Cột cuối của bảng so sánh
# bắt đầu bằng ↑, ↓, = hoặc "mới" (in đậm).
TABLES = [
    ("1. Phát hiện từ giữa kỳ và việc phải cải thiện",
     ("Phát hiện", "Số đo lúc giữa kỳ", "Việc làm tiếp"), (5.0, 7.0, 6.0), [
         ("Thêm DataSEC không giúp SED", "Hiệu **−0,003** [−0,025; +0,020]",
          "Dồn sức vào cải thiện SED"),
         ("Lỗi chính là biên và bỏ sót",
          "886 sự kiện chuẩn: **112** khớp, **417** lệch biên, **357** bị bỏ sót",
          "Sửa biên (LBR), tăng độ phủ"),
         ("Chọn theo tập phát triển không ổn",
          "Ngưỡng riêng từng lớp giảm **39–48%** khi sang tập kiểm tra",
          "Chọn trên dự đoán ngoài mẫu"),
         ("F1 theo sự kiện thấp", "Micro **0,164**; macro **0,121**", "Hệ cơ sở, LBR"),
         ("Mô tả và truy hồi bị chặn bởi bỏ sót",
          "nDCG@10 kết hợp **0,415**, thấp hơn chỉ ngữ nghĩa **0,526**",
          "Độ phủ sự kiện, truy hồi bổ sung"),
     ]),
    ("2. Điểm mới sau giữa kỳ",
     ("Điểm mới", "Làm gì", "Kết quả"), (3.9, 7.1, 7.0), [
         ("Hệ cơ sở", "Tổ hợp 5 mô hình, suy luận cửa sổ chồng nhau",
          "Micro 0,164 → **0,181** (chưa khác biệt đo được)"),
         ("Chọn ngoài mẫu", "Kiểm chứng chéo 5 phần trên 564 bản ghi",
          "Micro ngoài mẫu **0,234**"),
         ("LBR chính", "Bộ học nhỏ dời biên và chấm lại từng sự kiện",
          "Micro 0,181 → **0,297**; macro 0,137 → **0,236**"),
         ("LBR ứng dụng", "Cùng LBR, ngưỡng ưu tiên không bỏ sót",
          "Độ phủ **0,820**, độ chính xác 0,781"),
         ("Độ phủ sự kiện", "Thước mới: tỷ lệ sự kiện thật được phát hiện",
          "Giải thích vì sao LBR chính không làm truy hồi tốt hơn"),
         ("Truy hồi bổ sung", "Lọc trước, bù kết quả theo ngữ nghĩa cho đủ danh sách",
          "Hơn chỉ ngữ nghĩa **+0,041 đến +0,097**"),
         ("Mô tả so với nhãn gốc", "Đo lỗi do SED, không chỉ so với dự đoán",
          "Vẫn bỏ sót **34–42%** số lớp có thật"),
         ("Ứng dụng chạy trên CPU", "Tải lên, phân tích, hỏi đáp có bằng chứng",
          "**3,89 s** mỗi bản ghi"),
     ]),
    ("3. Các kết quả thay đổi GK đến hiện tại",
     ("Chỉ số", "Giữa kỳ", "Hiện tại", "Thay đổi"), (6.4, 3.2, 5.8, 2.6), [
         ("F1 theo sự kiện, micro", "0,164", "**0,297** (LBR chính)", "↑ tăng"),
         ("F1 theo sự kiện, macro", "0,121", "**0,236** (LBR chính)", "↑ tăng"),
         ("Sự kiện dự đoán / 740 chuẩn", "295", "**668** (LBR ứng dụng)", "↑ tăng"),
         ("Độ phủ sự kiện", "chưa dùng", "0,535 cơ sở; 0,511 LBR chính; **0,820** ứng dụng",
          "mới"),
         ("PSDS-2, hệ cơ sở → LBR chính", "không so được", "0,745 → 0,612", "↓ giảm"),
         ("nDCG@10, truy hồi kết hợp", "0,415", "**0,670** (LBR ứng dụng)", "↑ tăng"),
         ("Câu trả lời được, trên 97", "65", "**95** (LBR ứng dụng)", "↑ tăng"),
         ("Kết hợp − chỉ ngữ nghĩa", "−0,111", "+0,040 (LBR ứng dụng)", "↑ tăng"),
         ("Truy hồi bổ sung − chỉ ngữ nghĩa", "chưa có", "**+0,041 đến +0,097**", "mới"),
         ("Phân loại DataSEC, macro-F1", "0,8466", "0,8466", "= giữ"),
         ("Thêm DataSEC cho SED (C − B)", "−0,003", "−0,003", "= giữ"),
         ("Thời gian xử lý mỗi bản ghi (CPU)", "chưa đo", "**3,89 s**", "mới"),
     ]),
    ("4. Chốt kết quả theo bảy mục tiêu",
     ("Mục tiêu", "Mức đạt", "Số then chốt"), (5.6, 3.6, 8.8), [
         ("1. Dữ liệu, tập chia cố định", "**Đạt**", "**11** đoạn trùng bị loại; khóa bằng mã băm"),
         ("2. Phân loại 22 lớp", "**Đạt**", "macro-F1 **0,8466**"),
         ("3. SED và tinh chỉnh biên", "**Một phần**",
          "Micro **0,297**, khoảng 51% mức đồng thuận giữa hai lần gán nhãn (0,579)"),
         ("4. Đo chuyển giao DataSEC", "**Đạt (âm tính)**", "Không có khác biệt đo được"),
         ("5. Mô tả bám sát sự kiện", "**Đạt**",
          "**Không ảo giác** so với dự đoán; lỗi còn lại do SED"),
         ("6. Truy hồi", "**Một phần**",
          "Kết hợp thấp hơn chỉ ngữ nghĩa ở 3 kho; **bổ sung cao hơn ở cả 4**"),
         ("7. Ứng dụng web", "**Đạt, có giới hạn**", "Chạy CPU; chưa thử với người dùng thật"),
     ]),
]

LIMITS_TITLE = "Giới hạn cần nói thẳng"
LIMITS = [
    "**LBR đánh đổi**: F1 theo đoạn 0,726 → 0,597; PSDS-2 0,745 → 0,612.",
    "**Hệ cơ sở hơn hệ mốc chưa có ý nghĩa**: +0,016 [−0,013; +0,050].",
    "Chỉ **139** bản ghi kiểm tra, khoảng tin cậy rộng; **chưa thử** trên bản ghi Việt Nam.",
]


def all_text() -> str:
    """Toàn bộ chữ của bản tóm tắt (không dấu **), để test đối chiếu số."""
    parts = [TITLE, SUBTITLE, PROBLEM, LEGEND, LIMITS_TITLE, *LIMITS]
    for title, head, _, rows in TABLES:
        parts.append(title)
        parts.extend(head)
        parts.extend(cell for row in rows for cell in row)
    return "\n".join(parts).replace("**", "")


def _font(run, size: float, bold: bool = False, color: RGBColor | None = None) -> None:
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    if color is not None:
        run.font.color.rgb = color
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)


def _spacing(paragraph, before: float = 0, after: float = 0) -> None:
    fmt = paragraph.paragraph_format
    fmt.space_before, fmt.space_after, fmt.line_spacing = Pt(before), Pt(after), 1.0


def _runs(paragraph, text: str, size: float) -> None:
    """Chữ nằm giữa cặp ** được in đậm; ô hướng thay đổi (↑ ↓ = mới) in đậm cả ô."""
    arrow = text[:1] in ("↑", "↓", "=") or text == "mới"
    for i, part in enumerate(text.split("**")):
        if part:
            _font(paragraph.add_run(part), size, bold=i % 2 == 1 or arrow)


def _set(parent, tag: str, **attrs: str):
    el = OxmlElement(tag)
    for key, value in attrs.items():
        el.set(qn(f"w:{key}"), value)
    parent.append(el)
    return el


def _rule(paragraph, edges: tuple[str, ...], size: int = 8, space: int = 2) -> None:
    """Đường kẻ đen quanh đoạn (size tính theo 1/8 pt)."""
    borders = _set(paragraph._p.get_or_add_pPr(), "w:pBdr")
    for edge in edges:
        _set(borders, f"w:{edge}", val="single", sz=str(size), space=str(space), color="000000")


def _heading(doc, text: str, new_page: bool = False) -> None:
    p = doc.add_paragraph()
    _spacing(p, before=10, after=4)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.page_break_before = new_page
    _font(p.add_run(text), BODY_PT + 1, bold=True, color=BLACK)


def _table_frame(table) -> None:
    """Kiểu bảng khoa học: kẻ đậm trên và dưới, kẻ mảnh giữa các hàng, không kẻ dọc."""
    props = table._tbl.tblPr
    borders = _set(props, "w:tblBorders")
    for edge, size in (("top", "12"), ("bottom", "12"), ("insideH", "2")):
        _set(borders, f"w:{edge}", val="single", sz=size, color="000000")
    for edge in ("left", "right", "insideV"):
        _set(borders, f"w:{edge}", val="nil")
    margins = _set(props, "w:tblCellMar")
    for edge, twips in (("top", "50"), ("left", "100"), ("bottom", "50"), ("right", "100")):
        _set(margins, f"w:{edge}", w=twips, type="dxa")


def _head_rule(cell) -> None:
    _set(cell._tc.get_or_add_tcPr(), "w:tcBorders").append(
        _edge("bottom", "8"))


def _edge(name: str, size: str):
    el = OxmlElement(f"w:{name}")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), size)
    el.set(qn("w:color"), "000000")
    return el


def _table(doc, head: tuple[str, ...], widths: tuple[float, ...], rows: list) -> None:
    table = doc.add_table(rows=1 + len(rows), cols=len(head))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _table_frame(table)
    for r, row in enumerate([head, *rows]):
        props = table.rows[r]._tr.get_or_add_trPr()
        _set(props, "w:cantSplit")
        if r == 0:
            _set(props, "w:tblHeader")
        for c, text in enumerate(row):
            cell = table.cell(r, c)
            cell.width = Cm(widths[c])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if r == 0:  # tiêu đề nền trắng, chữ đậm, kẻ dưới đậm hơn
                _head_rule(cell)
            p = cell.paragraphs[0]
            _spacing(p)
            if head[c] in CENTERED:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if r == 0:
                _font(p.add_run(text), TABLE_PT, bold=True)
            else:
                _runs(p, text, TABLE_PT)


def _field(paragraph, code: str) -> None:
    run = paragraph.add_run()
    _font(run, FOOTER_PT)
    for kind, text in (("begin", None), (None, code), ("separate", None), (None, "1"),
                       ("end", None)):
        if kind:
            _set(run._r, "w:fldChar", fldCharType=kind)
        else:
            el = OxmlElement("w:instrText" if text == code else "w:t")
            el.text = text
            el.set(qn("xml:space"), "preserve")
            run._r.append(el)


def _footer(section) -> None:
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _font(p.add_run("Trang "), FOOTER_PT)
    _field(p, " PAGE ")
    _font(p.add_run(" / "), FOOTER_PT)
    _field(p, " NUMPAGES ")


def build(output: Path) -> Path:
    doc = Document()
    doc.core_properties.title = "Tóm tắt kết quả khóa luận"
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21.0), Cm(29.7)
    section.left_margin = section.right_margin = Cm(1.5)
    section.top_margin, section.bottom_margin = Cm(1.2), Cm(1.4)
    section.footer_distance = Cm(0.6)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = FONT, Pt(BODY_PT)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _spacing(p, after=2)
    _font(p.add_run(TITLE), 18, bold=True, color=BLACK)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _spacing(p, after=6)
    _rule(p, ("bottom",), size=12, space=5)
    _font(p.add_run(SUBTITLE), BODY_PT)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    _spacing(p, before=4, after=6)
    _font(p.add_run("Bài toán. "), BODY_PT, bold=True)
    _font(p.add_run(PROBLEM), BODY_PT)
    p = doc.add_paragraph()  # chú giải trong khung để tách khỏi bài toán
    _spacing(p, after=2)
    p.paragraph_format.left_indent = p.paragraph_format.right_indent = Cm(0.15)
    _rule(p, ("top", "left", "bottom", "right"), size=4, space=4)
    _font(p.add_run("Chú giải. "), BODY_PT, bold=True)
    _runs(p, LEGEND, BODY_PT)

    for i, (title, head, widths, rows) in enumerate(TABLES):
        _heading(doc, title, new_page=i == 2)  # bảng so sánh nằm trọn trang 2
        _table(doc, head, widths, rows)
    _heading(doc, LIMITS_TITLE)
    for text in LIMITS:
        p = doc.add_paragraph()
        _spacing(p, after=3)
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        _runs(p, "• " + text, BODY_PT)
    _footer(section)

    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    return output


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    print(f"Đã ghi {build(parser.parse_args().output)}")


if __name__ == "__main__":
    main()

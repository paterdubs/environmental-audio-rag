"""Bản tóm tắt kết quả một trang (giữa kỳ → hiện tại) gửi giảng viên hướng dẫn.

Nội dung viết tay ở dưới; mọi con số lấy từ `report/REPORT.docx` (giữa kỳ) và
`report/Khoa_luan_environmental_audio_rag_ban_gon.docx` (hiện tại), đã đối chiếu bằng
`tests/test_one_page_summary.py`. Không đo mới, không chạm tập kiểm tra.

    .venv/Scripts/python.exe -m scripts.build_one_page_summary
    powershell -File scripts/update_docx_fields.ps1 -Path report/tom_tat_ket_qua_1_trang.docx
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "report" / "tom_tat_ket_qua_1_trang.docx"
FONT = "Times New Roman"
ACCENT = RGBColor(0x00, 0x44, 0x88)
BODY_PT, TABLE_PT = 11, 10

TITLE = "Tóm tắt kết quả khóa luận: từ giữa kỳ đến hiện tại"
SUBTITLE = ("Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa "
            "trên RAG. Số trong ngoặc vuông là khoảng tin cậy 95%; tập kiểm tra gồm 139 bản ghi "
            "có nhãn.")

# Mỗi mục: (tiêu đề, danh sách đoạn). Đoạn là (chữ đậm đầu câu, phần còn lại).
SECTIONS = [
    ("0. Bài toán", [
        ("", "Từ bản ghi âm môi trường, hệ thống (1) phát hiện sự kiện âm thanh kèm thời điểm bắt "
             "đầu và kết thúc (SED, Sound Event Detection), (2) viết mô tả chỉ dựa trên các sự "
             "kiện đã phát hiện, (3) trả lời câu hỏi về lịch sử bản ghi bằng sinh tăng cường truy "
             "hồi (RAG, Retrieval-Augmented Generation), kèm bản ghi và khoảng thời gian làm bằng "
             "chứng. Dữ liệu: DataSEC (5.048 đoạn) và DataSED (717 bản ghi, 21 lớp)."),
    ]),
    ("1. Phát hiện từ giữa kỳ, cần cải thiện", [
        ("Thêm DataSEC không giúp: ", "hiệu −0,003 [−0,025; +0,020]."),
        ("SED yếu: ", "F1 theo sự kiện (micro) chỉ 0,164 [0,110; 0,224]. Chẩn đoán SED v1 trên tập "
                      "phát triển, 886 sự kiện chuẩn: 112 khớp, 417 đúng lớp nhưng lệch biên, 357 "
                      "bị bỏ sót."),
        ("Mô tả và truy hồi bị chặn bởi bỏ sót: ", "hệ khóa chỉ dự đoán 295/740 sự kiện; nDCG@10 "
                      "(chỉ số xếp hạng) của truy hồi kết hợp 0,415, thấp hơn chỉ ngữ nghĩa "
                      "0,526."),
    ]),
    ("2. Điểm mới", [
        ("Sửa độ phân giải thời gian (SED v2): ", "số sự kiện khớp 112 → 148 trên tập phát triển."),
        ("Chọn hệ thống trên dự đoán ngoài mẫu ", "của 564 bản ghi, vì thứ hạng trên tập phát "
                      "triển không dự báo được thứ hạng trên tập kiểm tra. Hệ mốc là hệ khóa "
                      "giữa kỳ; hệ cơ sở là tổ hợp 5 mô hình, suy luận cửa sổ chồng nhau, làm "
                      "nền cho LBR."),
        ("LBR (tinh chỉnh biên học được): ", "bộ học nhỏ dời biên và chấm lại từng sự kiện sau "
                      "bước phát hiện; hai cấu hình, LBR chính (F1 cao nhất) và LBR ứng dụng (ưu "
                      "tiên không bỏ sót)."),
        ("Độ phủ sự kiện ", "(tỷ lệ sự kiện thật được phát hiện) làm thước mới, dẫn tới luận "
                      "điểm: độ đúng của mô tả và câu trả lời phụ thuộc vào độ phủ."),
        ("Truy hồi bổ sung: ", "lấy kết quả thỏa bộ lọc trước, bù kết quả theo ngữ nghĩa cho đủ "
                      "danh sách. Mô tả có ràng buộc kèm phủ lớp để hết bỏ sót."),
    ]),
]

TABLE_HEAD = ("Chỉ số (tập kiểm tra)", "Giữa kỳ", "Hiện tại")
TABLE_ROWS = [
    ("F1 theo sự kiện micro", "0,164 (hệ mốc)",
     "0,181 (hệ cơ sở) → **0,297 (LBR chính)**, hiệu +0,116 [+0,074; +0,159]"),
    ("F1 theo sự kiện macro", "0,121", "0,137 → **0,236**"),
    ("Sự kiện dự đoán / 740 chuẩn", "295", "345 → 373 (LBR chính) → **668 (LBR ứng dụng)**, "
                                           "độ phủ 0,820"),
    ("nDCG@10, truy hồi kết hợp", "0,415; trả lời 65/97 câu",
     "0,383 (hệ cơ sở); 0,404 (LBR chính); **0,670 (LBR ứng dụng), trả lời 95/97**"),
    ("Truy hồi bổ sung so với chỉ ngữ nghĩa", "chưa có", "**+0,041 đến +0,097**, cả 4 kho"),
    ("Mô tả có ràng buộc", "không ảo giác nguồn âm so với dự đoán",
     "suy diễn bối cảnh 0,259–0,403 → 0; so với nhãn gốc vẫn bỏ sót 34–42% lớp (lỗi do SED)"),
    ("Thêm DataSEC (hiệu C − B)", "−0,003 [−0,025; +0,020]",
     "giữ nguyên; kiểm lại với SED v1: −0,007 [−0,016; +0,002]"),
    ("Ứng dụng web (CPU)", "bản minh họa", "3,89 s mỗi bản ghi; truy vấn 0,22 s"),
]

CLOSING = [
    ("Đạt: ", "F1 theo sự kiện tăng 1,6 lần (0,181 → 0,297); truy hồi và mô tả chỉ tốt lên khi độ "
              "phủ tăng. Bảy mục tiêu: 4 đạt, 1 đạt có giới hạn, 2 đạt một phần."),
    ("Giới hạn: ", "LBR đánh đổi PSDS-2 (điểm phát hiện đa âm trên cả dải ngưỡng; 0,745 → "
                   "0,612) và F1 theo đoạn (0,726 → 0,597); hệ cơ sở hơn hệ mốc chưa có ý nghĩa "
                   "(+0,016 [−0,013; +0,050]); 139 bản ghi nên khoảng "
                   "tin cậy rộng; LBR mới bằng khoảng 51% mức đồng thuận giữa hai lần gán nhãn "
                   "(0,579); chưa thử trên bản ghi thu tại Việt Nam."),
]


def _font(run, size: float, bold: bool = False, color: RGBColor | None = None) -> None:
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    if color is not None:
        run.font.color.rgb = color
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)


def _spacing(paragraph, before: float = 0, after: float = 0, line: float = 1.0) -> None:
    fmt = paragraph.paragraph_format
    fmt.space_before, fmt.space_after, fmt.line_spacing = Pt(before), Pt(after), line


def _runs(paragraph, text: str, size: float) -> None:
    """Chữ nằm giữa cặp ** được in đậm."""
    for i, part in enumerate(text.split("**")):
        if part:
            _font(paragraph.add_run(part), size, bold=i % 2 == 1)


def _heading(doc, text: str) -> None:
    p = doc.add_paragraph()
    _spacing(p, before=7, after=2)
    p.paragraph_format.keep_with_next = True
    _font(p.add_run(text), BODY_PT + 1, bold=True, color=ACCENT)


def _item(doc, lead: str, rest: str, bullet: bool) -> None:
    p = doc.add_paragraph()
    _spacing(p, after=3)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bullet:
        p.paragraph_format.left_indent = Cm(0.45)
        p.paragraph_format.first_line_indent = Cm(-0.35)
        _font(p.add_run("• "), BODY_PT)
    if lead:
        _font(p.add_run(lead), BODY_PT, bold=True)
    _font(p.add_run(rest), BODY_PT)


def _borders(cell, color: str = "808080") -> None:
    props = cell._tc.get_or_add_tcPr()
    box = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:color"), color)
        box.append(el)
    props.append(box)


def _table(doc) -> None:
    widths = (Cm(4.9), Cm(4.0), Cm(8.9))
    table = doc.add_table(rows=1 + len(TABLE_ROWS), cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for r, row in enumerate([TABLE_HEAD, *TABLE_ROWS]):
        for c, text in enumerate(row):
            cell = table.cell(r, c)
            cell.width = widths[c]
            _borders(cell)
            p = cell.paragraphs[0]
            _spacing(p)
            if r == 0:  # tiêu đề nền trắng, chữ đậm
                _font(p.add_run(text), TABLE_PT, bold=True)
            else:
                _runs(p, text, TABLE_PT)


def build(output: Path) -> Path:
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21.0), Cm(29.7)
    section.left_margin = section.right_margin = Cm(1.6)
    section.top_margin = section.bottom_margin = Cm(1.3)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = FONT, Pt(BODY_PT)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _spacing(p, after=3)
    _font(p.add_run(TITLE), 14, bold=True, color=ACCENT)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _spacing(p, after=2)
    _font(p.add_run(SUBTITLE), 9)

    for title, items in SECTIONS:
        _heading(doc, title)
        for lead, rest in items:
            _item(doc, lead, rest, bullet=bool(lead))
    _heading(doc, "3. Các con số đã thay đổi")
    _table(doc)
    _heading(doc, "4. Chốt kết quả")
    for lead, rest in CLOSING:
        _item(doc, lead, rest, bullet=True)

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

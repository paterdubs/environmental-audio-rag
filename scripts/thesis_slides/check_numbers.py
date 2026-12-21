"""Đối chiếu số trên slide (chữ, bảng, ghi chú) với bản gọn và bản tóm tắt kết quả.

Kiểm số thập phân (0,2965), số có dấu chấm nghìn (2.702), phần trăm (39–48%) và phân số có mẫu
lớn hơn 12 (65/97, để không lẫn với ngày tháng). Một số được coi là có nguồn khi chuỗi của nó
xuất hiện trong văn bản DOCX (đoạn và bảng). Số không tìm thấy được in ra; mã thoát 1 nếu có.

    .venv/Scripts/python.exe -m scripts.thesis_slides.check_numbers report/slide_tien_do_gvhd.pptx

`--source` thay nguồn mặc định (bản gọn và bản tóm tắt) bằng DOCX khác, ví dụ bộ v6 đối chiếu với
bản nộp v3: `--source report/KHOA_LUAN_v3.docx`.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections.abc import Iterable
from pathlib import Path

from docx import Document
from pptx import Presentation
from pptx.oxml.ns import qn

from scripts.midterm_slides import kit
from scripts.thesis_slides import derived

SOURCES = [
    kit.ROOT / "report" / "Khoa_luan_environmental_audio_rag_ban_gon.docx",
    kit.ROOT / "report" / "tom_tat_ket_qua.docx",
]
# Sau số có thể là dấu phẩy hay dấu chấm câu, nên chỉ chặn khi ngay sau là chữ số.
DECIMAL = re.compile(r"(?<![\d,.])\d+,\d+(?!\d|,\d)")
THOUSANDS = re.compile(r"(?<![\d,.])\d{1,3}(?:\.\d{3})+(?!\d|\.\d)")
PERCENT = re.compile(r"(?<![\d,])(\d+(?:,\d+)?)(?:–(\d+(?:,\d+)?))?%")
FRACTION = re.compile(r"(?<![\d,.])(\d+)\s*/\s*(\d+)(?!\d|,\d)")
PAGE_FOOTER = re.compile(r"^(Phần \d|Phụ lục).*\d+ / \d+\s*$|^Phụ lục \d+ ·")
# Số không nằm trong văn bản DOCX, kèm nguồn kiểm được.
EXTERNAL = {
    "134": "số trang PDF bản gọn",
}


def docx_text(path: Path) -> str:
    document = Document(str(path))
    parts = [p.text for p in document.paragraphs]
    for table in document.tables:
        for row in table.rows:
            parts.extend(cell.text for cell in row.cells)
    return "\n".join(parts)


def corpus(paths: Iterable[Path] | None = None) -> str:
    """Văn bản của các DOCX nguồn; mặc định `SOURCES` (bỏ qua tệp chưa có)."""
    if paths is None:
        return "\n".join(docx_text(path) for path in SOURCES if path.exists())
    paths = list(paths)
    for path in paths:
        if not path.exists():
            raise FileNotFoundError(f"Không có DOCX nguồn {path}")
    return "\n".join(docx_text(path) for path in paths)


def slide_texts(path: Path) -> Iterable[tuple[int, str]]:
    for index, slide in enumerate(Presentation(str(path)).slides, start=1):
        for shape in slide.shapes:
            if shape.has_text_frame and not PAGE_FOOTER.match(shape.text_frame.text):
                yield index, shape.text_frame.text
            if shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        yield index, cell.text
            if shape.has_chart:
                yield index, chart_text(shape.chart)
        if slide.has_notes_slide:
            yield index, slide.notes_slide.notes_text_frame.text


def chart_text(chart) -> str:
    """Chữ hiện trên biểu đồ: tiêu đề, nhãn số tự ghi, tên nhóm và tên dãy (mỗi mục một dòng).

    Giá trị số thô của dãy (c:val) không hiện ra nên không đọc; nhãn số hiện ra là chữ a:t.
    """
    space = chart._chartSpace
    parts = [node.text or "" for node in space.iter(qn("a:t"))]
    for tag in ("c:cat", "c:tx"):
        for holder in space.iter(qn(tag)):
            parts.extend(node.text or "" for node in holder.iter(qn("c:v")))
    return "\n".join(parts)


def _present(token: str, text: str) -> bool:
    return re.search(r"(?<![\d,.])" + re.escape(token) + r"(?![\d])", text) is not None


def _fraction_present(a: str, b: str, text: str) -> bool:
    """Phân số a/b: viết liền ("65/97", "691 trên 692") hoặc a và b cùng một đoạn văn."""
    pattern = rf"(?<![\d,.]){a}\s*(?:/|trên)\s*{b}(?![\d])"
    if re.search(pattern, text):
        return True
    return any(_present(a, para) and _present(b, para) for para in text.split("\n"))


def tokens(text: str) -> Iterable[tuple[str, str]]:
    """Cặp (số cần kiểm, cách hiển thị) trong một đoạn chữ."""
    for match in DECIMAL.finditer(text):
        yield match.group(), match.group()
    for match in THOUSANDS.finditer(text):
        yield match.group(), match.group()
    for match in PERCENT.finditer(text):
        for part in match.groups():
            if part:
                yield part + "%", match.group()
    for match in FRACTION.finditer(text):
        if int(match.group(2)) > 12:
            yield f"{match.group(1)}/{match.group(2)}", match.group()


def missing(pptx: Path, reference: str) -> list[tuple[int, str, str]]:
    found = []
    derived_percents = derived.percent_tokens(reference)
    for index, text in slide_texts(pptx):
        for token, shown in tokens(text):
            if token in EXTERNAL or token in derived_percents:
                continue
            if "/" in token:
                ok = _fraction_present(*token.split("/"), reference)
            elif token.endswith("%"):
                number = token[:-1]
                ok = _present(token, reference) or _present(number + "%", reference) or \
                    re.search(rf"(?<![\d,]){re.escape(number)}(?:–\d+)?%|–{re.escape(number)}%",
                              reference) is not None
            else:
                ok = _present(token, reference)
            if not ok:
                found.append((index, token, shown))
    return sorted(set(found))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("pptx", type=Path, nargs="+")
    parser.add_argument("--source", type=Path, action="append",
                        help="DOCX nguồn thay cho mặc định; lặp lại để dùng nhiều tệp")
    args = parser.parse_args()
    reference = corpus(args.source)
    failures = 0
    for path in args.pptx:
        rows = missing(path, reference)
        failures += len(rows)
        print(f"{path.name}: {len(rows)} số không tìm thấy trong DOCX nguồn")
        for index, token, shown in rows:
            print(f"  slide {index}: {token}  ({shown})")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

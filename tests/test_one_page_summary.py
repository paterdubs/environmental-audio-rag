"""Bản tóm tắt một trang: mọi con số phải đọc được từ báo cáo giữa kỳ hoặc báo cáo hiện tại."""

from __future__ import annotations

import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import pytest

pytest.importorskip("docx")

from docx import Document  # noqa: E402

from scripts import build_one_page_summary as summary  # noqa: E402

REPORT = Path(__file__).resolve().parents[1] / "report"
SOURCES = (REPORT / "REPORT.docx", REPORT / "Khoa_luan_environmental_audio_rag_ban_gon.docx")
TOKEN = re.compile(r"\d+(?:[.,]\d+)*")


def _docx_text(path: Path) -> str:
    doc = Document(path)
    parts = [p.text for p in doc.paragraphs]
    for table in doc.tables:
        parts.extend(cell.text for row in table.rows for cell in row.cells)
    return "\n".join(parts)


def _summary_text() -> str:
    lines = [summary.TITLE, summary.SUBTITLE]
    for _, items in summary.SECTIONS:
        lines.extend(lead + rest for lead, rest in items)
    lines.extend(cell for row in summary.TABLE_ROWS for cell in row)
    lines.extend(lead + rest for lead, rest in summary.CLOSING)
    return "\n".join(lines).replace("**", "")


def _rounds_to(source: str, shown: str) -> bool:
    """`source` (nhiều chữ số thập phân hơn) làm tròn nửa lên thành đúng `shown`."""
    places = len(shown.split(",")[1])
    exact = Decimal(source.replace(",", "."))
    return str(exact.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)) == shown.replace(
        ",", ".")


def test_every_number_in_the_summary_comes_from_a_report():
    if not all(p.exists() for p in SOURCES):
        pytest.skip("thiếu báo cáo nguồn")
    source = "\n".join(_docx_text(p) for p in SOURCES)
    source_numbers = set(TOKEN.findall(source))
    decimals = [n for n in source_numbers if "," in n]
    missing = []
    for token in sorted(set(TOKEN.findall(_summary_text()))):
        if len(token) == 1 or token in source_numbers:  # số thứ tự mục, chữ số đơn
            continue
        if "," in token and any(_rounds_to(n, token) for n in decimals if len(n) > len(token)):
            continue
        missing.append(token)
    assert not missing, f"số không truy được về báo cáo nguồn: {missing}"


def test_summary_builds_a_single_page_document(tmp_path):
    out = summary.build(tmp_path / "tom_tat.docx")
    text = _docx_text(out)
    assert "lần đầu" not in text.lower()
    assert len(text.split()) < 760  # đo thực: 698 từ chiếm khoảng 85% một trang A4, cỡ 11

"""Kiểm thử bộ công cụ slide dùng chung (`midterm_slides.kit`): đọc bảng và đánh dấu đậm."""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("pptx")

from pptx import Presentation  # noqa: E402

from scripts.midterm_slides import kit  # noqa: E402

SOURCE = """# Chương

@@CAP:tbl:plan|Kế hoạch@@

| Thời gian | Việc |
|---|---|
| 04/10 | Viết **báo cáo** |
| 05/10 | Làm slide |

@@NOTE:Nguồn: docs/PLAN.md.@@
"""


def test_source_table_reads_rows_after_caption(tmp_path: Path, monkeypatch):
    path = tmp_path / "ch.md"
    path.write_text(SOURCE, encoding="utf-8")
    monkeypatch.setattr(kit, "ROOT", tmp_path)

    data = kit.source_table("ch.md", "plan")

    assert data.header == ["Thời gian", "Việc"]
    assert data.rows == [["04/10", "Viết **báo cáo**"], ["05/10", "Làm slide"]]
    assert data.source == "docs/PLAN.md."


def test_table_bolds_whole_cells_and_strips_inline_markers():
    pres = Presentation()
    slide = pres.slides.add_slide(pres.slide_layouts[6])
    data = kit.TableData(["A", "B"], [["**0.5**", "Viết **chỉ trên dev**"]], [True], "")

    shape = kit.table(slide, data, 0.5, 0.5, 6.0)

    first, second = shape.table.cell(1, 0), shape.table.cell(1, 1)
    assert first.text == "0.5" and first.text_frame.paragraphs[0].runs[0].font.bold
    assert second.text == "Viết chỉ trên dev"
    assert not second.text_frame.paragraphs[0].runs[0].font.bold


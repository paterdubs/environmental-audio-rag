"""Kiểm thử bộ dựng báo cáo DOCX (scripts/report_docx): danh mục, trích dẫn, đánh số, bảng."""

from __future__ import annotations

from pathlib import Path

import pytest

from scripts.report_docx import bib
from scripts.report_docx.markdown import (
    Registry,
    check_references,
    number_document,
    replace_citations,
)
from scripts.report_docx.ooxml import (
    KEEP_TABLE_ROWS,
    TEXT_WIDTH,
    _column_widths,
    keep_with_next,
    replace_inline_refs,
    top_level_elements,
    transform_table,
)

BIB = """
@article{zeta2020,
  author   = {Zeta, Anna and Beta, Bob},
  title    = {Late Paper},
  journal  = {Journal},
  year     = {2020},
  volume   = {3},
  number   = {2},
  pages    = {10--20},
  language = {en}
}

@misc{alpha2021,
  author   = {Alpha, Carl},
  title    = {Preprint},
  year     = {2021},
  eprint   = {2101.00001},
  version  = {2},
  language = {en}
}

@article{viet2019,
  author   = {Nguyễn, Văn An},
  title    = {Bài tiếng Việt},
  journal  = {Tạp chí},
  year     = {2019},
  language = {vi}
}
"""


def test_bibliography_groups_vietnamese_first_then_sorts_by_family_name():
    entries = bib.parse_bib(BIB)
    groups = bib.ordered(entries)
    assert [language for language, _ in groups] == ["vi", "en"]
    assert [entry.key for entry in groups[1][1]] == ["alpha2021", "zeta2020"]
    assert bib.numbering(entries) == {"viet2019": 1, "alpha2021": 2, "zeta2020": 3}


def test_format_entry_follows_template_order_for_articles_and_preprints():
    entries = {entry.key: entry for entry in bib.parse_bib(BIB)}
    article = "".join(text for text, _ in bib.format_entry(entries["zeta2020"]))
    assert article == "Anna Zeta, Bob Beta (2020), “Late Paper”, Journal, Vol. 3 (2), pp. 10–20."
    preprint = "".join(text for text, _ in bib.format_entry(entries["alpha2021"]))
    assert "arXiv:2101.00001v2" in preprint


def test_duplicate_bib_keys_are_rejected():
    with pytest.raises(ValueError, match="trùng"):
        bib.parse_bib(BIB + BIB)


def test_citations_become_sorted_numbers_and_unknown_keys_fail():
    numbers = {"a": 3, "b": 1}
    assert replace_citations("x [@a; @b] y [@b]", numbers) == "x [1, 3] y [1]"
    with pytest.raises(KeyError):
        replace_citations("[@missing]", numbers)


def test_captions_and_equations_are_numbered_per_chapter_and_appendix_is_static(tmp_path: Path):
    lines = [
        "# One",
        "@@CAP:tbl:a|A@@",
        "⟪eqno:e1⟫",
        "# Two",
        "@@CAP:tbl:b|B@@",
        "@@CAP:fig:c|C@@",
        "⟪eqno:e2⟫",
        "@@APPENDIX@@",
        "@@CAP:tbl:d|D@@",
    ]
    _, registry = number_document(lines, tmp_path)
    assert registry.numbers[("tbl", "a")] == "1.1"
    assert registry.numbers[("tbl", "b")] == "2.1"
    assert registry.numbers[("fig", "c")] == "2.1"
    assert registry.numbers[("eq", "e2")] == "2.1"
    assert registry.numbers[("tbl", "d")] == "PL.1"
    assert registry.text("eq", "e1") == "(1.1)"


def test_reference_to_undeclared_key_fails():
    with pytest.raises(KeyError, match="tbl:nope"):
        check_references(["xem ⟪tbl:nope⟫"], Registry())


def test_inline_reference_becomes_ref_field_without_double_escaping():
    registry = Registry()
    registry.add("tbl", "rq", "1.2", "RQ")
    xml = '<w:r><w:t xml:space="preserve">p &lt; 0,05 (⟪tbl:rq⟫)</w:t></w:r>'
    out = replace_inline_refs(xml, registry)
    assert "REF _RefTbl_rq \\h" in out
    assert "Bảng 1.2" in out
    assert "&amp;lt;" not in out and "&lt;" in out


def test_column_widths_fill_text_width_and_respect_longest_word():
    rows = [["Mã", "Mục tiêu"], ["O1", "một câu khá dài mô tả mục tiêu của đề tài"]]
    widths = _column_widths(rows)
    assert sum(widths) == TEXT_WIDTH
    assert widths[0] >= 2 * 105 + 330


def test_table_header_repeats_and_short_tables_stay_together():
    table = (
        "<w:tbl><w:tr><w:tc><w:p><w:r><w:t>H</w:t></w:r></w:p></w:tc></w:tr>"
        "<w:tr><w:tc><w:p><w:r><w:t>1</w:t></w:r></w:p></w:tc></w:tr></w:tbl>"
    )
    out = transform_table(table)
    assert out.count("<w:tblHeader/>") == 1
    assert out.count("<w:cantSplit/>") == 2
    assert out.count("<w:keepNext/>") == 2


def test_top_level_split_keeps_nested_paragraphs_inside_tables():
    body = (
        "<w:p><w:r><w:t>a</w:t></w:r></w:p>"
        "<w:tbl><w:tr><w:tc><w:p><w:r><w:t>b</w:t></w:r></w:p></w:tc></w:tr></w:tbl>"
    )
    elements = top_level_elements(body)
    assert len(elements) == 2 and elements[1].startswith("<w:tbl>")


_TABLE = """# Bảng thử

| Hệ | Nhóm | Điểm cao | Lỗi thấp |
|---|---|---:|---:|
| a | x | 0.10 | 0.30 |
| b | x | 0.25 | 0.20 |
| c | y | 0.40 | 0.10 |
| d | y | 0.40 | 0.50 |

**Nguồn:** `t.json`.
"""


def _include(tmp_path: Path, options: str) -> list[str]:
    from scripts.report_docx.markdown import USED_MARK, expand_include  # noqa: F401

    path = tmp_path / "t.md"
    path.write_text(_TABLE, encoding="utf-8")
    return expand_include(path, options)


def test_include_bolds_best_per_column_with_ties_and_groups(tmp_path: Path):
    plain = _include(tmp_path, "|best=3+,4-")
    assert "| c | y | **0.40** | **0.10** |" in plain
    assert "| d | y | **0.40** | 0.50 |" in plain  # hòa nhau đều được in đậm
    grouped = "\n".join(_include(tmp_path, "|group=2|best=3+"))
    assert "| a | x | 0.10 | 0.30 |" in grouped and "| b | x | **0.25** | 0.20 |" in grouped


def test_include_filters_rows_and_columns_and_marks_used_rows(tmp_path: Path):
    from scripts.report_docx.markdown import USED_MARK

    lines = _include(tmp_path, "|keep=2:^y$|cols=1,3|used=1:^c$")
    table = [line for line in lines if line.startswith("|")]
    assert table[0] == "| Hệ | Điểm cao |"
    assert table[2] == f"| {USED_MARK}c | 0.40 |" and table[3] == "| d | 0.40 |"
    assert any("nền xám" in line for line in lines)


def test_include_rejects_filter_that_matches_nothing(tmp_path: Path):
    with pytest.raises(ValueError, match="không khớp"):
        _include(tmp_path, "|keep=1:^zzz$")


def test_front_info_cover_label_defaults_to_midterm_and_can_be_overridden():
    from scripts.report_docx.package import FrontInfo

    base = {
        name: "x"
        for name in (
            "title_vi",
            "title_en",
            "student_1",
            "student_2",
            "student_1_en",
            "student_2_en",
            "supervisor",
            "supervisor_en",
            "city_date",
            "city_date_en",
            "header",
            "footer",
        )
    }
    assert FrontInfo(**base).cover_label == "BÁO CÁO GIỮA KỲ KHÓA LUẬN TỐT NGHIỆP"
    labels = {"cover_label": "KHÓA LUẬN TỐT NGHIỆP", "cover_label_en": "GRADUATION THESIS"}
    final = FrontInfo(**base, **labels)
    assert (final.cover_label, final.cover_label_en) == tuple(labels.values())


def test_cover_elements_use_front_info_labels_in_source():
    import inspect

    from scripts.report_docx import package

    source = inspect.getsource(package.cover_elements)
    assert "info.cover_label" in source and "GIỮA KỲ" not in source


def _table_with_rows(count: int) -> str:
    row = "<w:tr><w:tc><w:p><w:r><w:t>{0}</w:t></w:r></w:p></w:tc></w:tr>"
    return "<w:tbl>" + "".join(row.format(i) for i in range(count)) + "</w:tbl>"


def test_long_table_keeps_only_last_row_with_source_note():
    long_table = transform_table(_table_with_rows(KEEP_TABLE_ROWS + 3))
    assert long_table.count("<w:keepNext/>") == 0
    kept = keep_with_next(long_table)
    assert kept.count("<w:keepNext/>") == 1
    assert '<w:pStyle w:val="TableText"/><w:keepNext/>' in kept
    assert all(ord(ch) >= 32 for ch in kept)
    assert kept.rfind("<w:keepNext/>") > kept.rfind("<w:tr>")


def test_seventeen_row_table_stays_on_one_page():
    out = transform_table(_table_with_rows(17))
    assert out.count("<w:keepNext/>") == 17
    assert keep_with_next(out).count("<w:keepNext/>") == 17


def test_splittable_table_keeps_only_header_with_first_row():
    out = transform_table(_table_with_rows(17), splittable=True)
    assert out.count("<w:keepNext/>") == 1
    first_row_end = out.find("</w:tr>")
    assert out.find("<w:keepNext/>") < first_row_end
    assert out.count("<w:cantSplit/>") == 17


def test_splittable_marker_applies_to_next_table_only():
    from scripts.report_docx.ooxml import transform_body

    marker = "<w:p><w:r><w:t>@@SPLITTABLE@@</w:t></w:r></w:p>"
    body = marker + _table_with_rows(5) + _table_with_rows(5)
    out = transform_body(body, Registry(), {})
    first, second = out.split("</w:tbl>")[:2]
    assert "@@SPLITTABLE@@" not in out
    assert first.count("<w:keepNext/>") == 1
    assert second.count("<w:keepNext/>") == 5


def test_caption_before_source_note_gets_keep_next_once():
    caption = '<w:p><w:pPr><w:pStyle w:val="Caption"/></w:pPr><w:r><w:t>H</w:t></w:r></w:p>'
    kept = keep_with_next(caption)
    assert kept == caption.replace("</w:pPr>", "<w:keepNext/></w:pPr>")
    assert keep_with_next(kept) == kept

"""Hai bộ slide cuối kỳ: đủ slide, có ghi chú, chữ sạch, và mọi số truy được về DOCX nguồn.

Bản mặc định là v3 (kiểu trung gian, `check_style`); v1 (bảo vệ, nhiều chữ) và v2 (tiến độ, tối
giản) vẫn dựng lại được bằng `style=` và giữ test cũ của chúng.
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("pptx")
pytest.importorskip("docx")

from pptx import Presentation  # noqa: E402

from scripts import build_defense_slides, build_progress_slides  # noqa: E402
from scripts.midterm_slides import kit  # noqa: E402
from scripts.thesis_slides import (  # noqa: E402
    big,
    check_numbers,
    check_style,
    defense,
    defense_v3,
    figures,
    mid,
    progress,
    progress_v3,
    ui,
)

PROGRESS_FIGURES = sorted({
    ui.SLIDE_FIG / "x06_s0009_systems_slide.png",
    ui.GON / "o01_system_overview.png",
    ui.SHOTS / "01-overview.png",
})
DEFENSE_FIGURES = sorted({
    *[ui.GON / name for name in ("c01_main_differences.png", "c02_oof_candidates.png",
                                 "c07_caption_vs_gt.png", "c09_retrieval_failures.png",
                                 "o01_system_overview.png", "t01_tech_stack.png")],
    ui.SLIDE_FIG / "x02_s0009_systems.png",
    ui.SLIDE_FIG / "x03_coverage_chain.png",
    ui.SLIDE_FIG / "x05_temporal_predicates.png",
    ui.SHOTS / "01-overview.png",
    ui.ROOT / "report" / "final_figures" / "s06_erd.png",
})
V3_FIGURES = sorted({
    *[ui.GON / f"{name}.png" for name in (
        "c03_calibration", "c04_resolution_ceiling", "c05_v2_ablation", "c06_psds_grid",
        "c08_checker_sensitivity", "c10_backfill_paired", "c11_onset_bias", "c12_rq1_seeds",
        "c13_rq2_errors", "c14_rq3_queries", "o02_operation_chain", "r03_training_curves",
        "r04_sed_journey", "r05_fn_breakdown", "r07_per_class", "r08_dev_vs_test",
        "r12_run_timeline")],
    *[ui.SLIDE_FIG / f"{name}.png" for name in (
        "x07_lbr_mechanism", "x08_duplicate_pair", "x09_backfill_slots")],
    *[ui.SHOTS / f"{name}.png" for name in ("02-timeline", "03-filter-chip", "04-rag-evidence")],
    *PROGRESS_FIGURES,
    *DEFENSE_FIGURES,
})
SOURCES_READY = all(path.exists() for path in check_numbers.SOURCES)


def _texts(slide) -> str:
    texts = [s.text_frame.text for s in slide.shapes if s.has_text_frame]
    for shape in slide.shapes:
        if shape.has_table:
            texts += [c.text for r in shape.table.rows for c in r.cells]
    return " ".join(texts)


def test_tokens_catch_numbers_followed_by_punctuation():
    found = [token for token, _ in check_numbers.tokens(
        "Micro 0,2965, macro 0,2356. Trả lời 65/97; 2.702 sự kiện; 39–48%; ngày 14/10.")]

    assert found == ["0,2965", "0,2356", "2.702", "39%", "48%", "65/97"]


def test_unsourced_number_is_reported(tmp_path: Path):
    reference = "F1 theo sự kiện micro 0,2965 trên 139 bản ghi; 349 cặp bị loại trong 705 cặp."
    assert check_numbers._present("0,2965", reference)
    assert not check_numbers._present("0,2966", reference)
    assert check_numbers._fraction_present("349", "705", reference)
    assert not check_numbers._fraction_present("350", "705", reference)


@pytest.mark.skipif(not SOURCES_READY, reason="cần DOCX bản gọn và bản tóm tắt")
def test_figure_numbers_come_from_report():
    reference = check_numbers.corpus()
    for _, values, digits in [*figures.CHAIN_PANELS, *progress.CHAIN_PANELS,
                              *progress_v3.CHAIN_PANELS]:
        for value in values:
            shown = f"{value:.{digits}f}".replace(".", ",") if digits else str(value)
            assert check_numbers._present(shown, reference), shown


def test_chart_labels_are_read_by_number_check(tmp_path: Path):
    deck = ui.open_deck(progress.FOOTER, progress.SECTIONS, 1)
    slide = big.page(deck, 1, "Thử")
    big.bars(slide, 1, 2, 4, 3, ["a", "b"], [big.Series("s", [0.5, 0.25], ["0,5000", "0,2500"],
                                                        [big.BAR_GRAY, ui.BLUE])])
    path = tmp_path / "chart.pptx"
    deck.pres.save(str(path))

    found = [token for _, text in check_numbers.slide_texts(path)
             for token, _ in check_numbers.tokens(text)]
    assert {"0,5000", "0,2500"} <= set(found)
    assert check_numbers.missing(path, "chỉ có 0,5000") == [(2, "0,2500", "0,2500")]


@pytest.mark.skipif(not all(p.exists() for p in PROGRESS_FIGURES), reason="cần hình sinh sẵn")
def test_progress_deck_counts_notes_and_clean_text(tmp_path: Path):
    path = tmp_path / "deck.pptx"
    build_progress_slides.build(path, style="v2")

    _assert_clean_deck(path, progress.TOTAL)
    _assert_sparse_large_text(path)


def _assert_sparse_large_text(path: Path) -> None:
    """Bộ tối giản: chữ trên slide (trừ bìa mẫu và chân trang) từ 16 pt, kể cả trong biểu đồ;
    mỗi khung chữ không quá 10 tiếng, vì lời giải thích nằm trong ghi chú người nói."""
    minimum = big.MIN_PT * 100  # sz trong XML tính theo 1/100 pt
    for index, slide in enumerate(list(Presentation(str(path)).slides)[1:], start=2):
        for shape in slide.shapes:
            if shape.has_chart:
                sizes = [int(v) for v in shape.chart._chartSpace.xpath(".//@sz")]
                assert sizes and min(sizes) >= minimum, (index, min(sizes))
            if not shape.has_text_frame or check_numbers.PAGE_FOOTER.match(
                    shape.text_frame.text):
                continue
            assert len(shape.text_frame.text.split()) <= 10, (index, shape.text_frame.text)
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    if run.text.strip():
                        assert run.font.size.pt >= big.MIN_PT, (index, run.text)


@pytest.mark.skipif(not all(p.exists() for p in DEFENSE_FIGURES), reason="cần hình sinh sẵn")
def test_defense_deck_has_main_and_appendix_slides(tmp_path: Path):
    path = tmp_path / "defense.pptx"
    build_defense_slides.build(path, style="v1")

    assert 30 <= defense.TOTAL <= 35
    _assert_clean_deck(path, defense.TOTAL + len(defense.APPENDIX))
    # Thử ngược bộ kiểm phong cách: bản v1 nhiều chữ, chữ nhỏ phải bị bắt.
    found = check_style.problems(path, check_style.known_text_slides())
    assert any("tiếng >" in line for line in found)
    assert any("chữ nhỏ" in line for line in found)


@pytest.mark.skipif(not all(p.exists() for p in V3_FIGURES), reason="cần hình sinh sẵn")
def test_progress_v3_deck_keeps_middle_style(tmp_path: Path):
    path = tmp_path / "progress_v3.pptx"
    build_progress_slides.build(path)

    _assert_clean_deck(path, progress_v3.TOTAL)
    assert check_style.problems(path, progress_v3.TEXT_SLIDES) == []


@pytest.mark.skipif(not all(p.exists() for p in V3_FIGURES), reason="cần hình sinh sẵn")
def test_defense_v3_deck_keeps_middle_style(tmp_path: Path):
    path = tmp_path / "defense_v3.pptx"
    build_defense_slides.build(path)

    assert 30 <= defense_v3.TOTAL <= 35
    _assert_clean_deck(path, defense_v3.TOTAL + len(defense_v3.APPENDIX))
    assert check_style.problems(path, defense_v3.TEXT_SLIDES) == []


def test_style_words_skip_symbols():
    assert check_style.words("A · B → 0,5 và 12%") == 5


def test_style_check_reports_small_wordy_and_bare_slides(tmp_path: Path):
    deck = ui.open_deck(progress_v3.FOOTER, progress_v3.SECTIONS, 1)
    slide = mid.page(deck, 1, "Thử")
    kit.text(slide, 1, 2, 6, 1, "chữ nhỏ", size=12)
    kit.text(slide, 1, 3.5, 8, 1, " ".join(["từ"] * 20), size=16)
    path = tmp_path / "style.pptx"
    deck.pres.save(str(path))

    found = check_style.problems(path)
    assert any("chữ nhỏ: 'chữ nhỏ'" in line for line in found)
    assert any("khung 20 tiếng" in line for line in found)
    assert any("không có hình" in line for line in found)
    declared = check_style.problems(path, {"Thử"})
    assert not any("không có hình" in line for line in declared)


def _assert_clean_deck(path: Path, expected: int) -> None:
    pres = Presentation(str(path))
    assert len(pres.slides) == expected
    for index, slide in enumerate(pres.slides, start=1):
        joined = _texts(slide)
        assert "**" not in joined and "`" not in joined and "⟪" not in joined, index
        assert "Tương tác Người" not in joined
        assert slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip(), index
    if SOURCES_READY:
        assert check_numbers.missing(path, check_numbers.corpus()) == []

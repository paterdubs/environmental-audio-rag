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
    check_sync,
    defense,
    defense7_appendix,
    defense7_model,
    defense7_overview,
    defense7_results,
    defense_v3,
    defense_v4,
    defense_v5,
    defense_v6,
    defense_v7,
    figures,
    glossary,
    kltn_theme,
    mid,
    progress,
    progress_v3,
    progress_v4,
    script_docx,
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


@pytest.mark.skipif(not (SOURCES_READY and all(p.exists() for p in V3_FIGURES)),
                    reason="cần DOCX nguồn và hình sinh sẵn")
def test_defense_v4_short_deck_matches_its_script(tmp_path: Path):
    path = tmp_path / "slide_bao_ve_hoi_dong_v4.pptx"
    build_defense_slides.build(path, "v4")

    assert defense_v4.TOTAL == 16
    _assert_clean_deck(path, defense_v4.TOTAL + len(defense_v4.APPENDIX))
    assert check_style.problems(path, defense_v4.TEXT_SLIDES) == []
    assert check_sync.problems(path, defense_v4.SCRIPT, main=defense_v4.TOTAL,
                               glossary_rules=False) == []
    slides = list(Presentation(str(path)).slides)
    first = slides[0].notes_slide.notes_text_frame.text
    assert "25 phút" not in first and "**" not in first
    # Phụ lục giữ ghi chú của v3, không lấy từ kịch bản v4.
    assert slides[defense_v4.TOTAL].notes_slide.notes_text_frame.text.strip()


V5_FIGURES = sorted({
    *[ui.SLIDE_FIG / f"{name}.png" for name in (
        "y01_sed_pipeline", "y02_transfer", "y03_rag_grammar", "y07_lbr_mechanism",
        "y08_duplicate_pair", "y09_contribution_map", "x01_s0009_problem", "x03_coverage_chain",
        "x04_metric_concept")],
    *[ui.GON / f"{name}.png" for name in (
        "o01_system_overview", "r01_data_profile", "r04_sed_journey", "r05_fn_breakdown")],
    *[ui.SLIDE_FIG / f"{name}.png" for name in (
        "z10_backfill_paired", "z12_rq1_seeds", "z13_rq2_errors")],
    ui.SHOTS / "01-overview.png",
    ui.SHOTS / "02-timeline.png",
})


def _title(slide) -> str:
    return next((sh.text_frame.text for sh in slide.shapes if sh.name == "Title"), "")


def _kicker(slides, title: str) -> str:
    """Dòng tên phần (chữ PHẦN …) của slide có tiêu đề `title`."""
    slide = next(s for s in slides if _title(s) == title)
    return next(sh.text_frame.text for sh in slide.shapes
                if sh.has_text_frame and sh.text_frame.text.startswith("PHẦN "))


@pytest.mark.skipif(not (SOURCES_READY and all(p.exists() for p in V5_FIGURES)),
                    reason="cần DOCX nguồn và hình sinh sẵn")
def test_defense_v5_simple_deck_matches_its_script(tmp_path: Path):
    path = tmp_path / "slide_bao_ve_hoi_dong_v5.pptx"
    build_defense_slides.build(path, "v5")

    assert defense_v5.TOTAL == 26
    _assert_clean_deck(path, defense_v5.TOTAL)
    assert check_style.problems(path, defense_v5.TEXT_SLIDES, check_style.limits_for(path)) == []
    assert check_sync.problems(path, defense_v5.SCRIPT, main=defense_v5.TOTAL,
                               glossary_rules=False) == []
    slides = list(Presentation(str(path)).slides)
    first = slides[0].notes_slide.notes_text_frame.text
    assert "25 phút" not in first and "**" not in first
    # Kiểu đơn giản: không slide nội dung nào quá 80 tiếng trên mặt slide (gồm dòng tên phần và
    # câu ý chính dưới tiêu đề, thêm 15/12 khi người dùng thấy bộ v5 quá trống); riêng slide so
    # sánh với văn liệu theo `WORD_OVERRIDES` vì mỗi dòng có tên tác giả và năm.
    titles = {n: _title(s) for n, s in enumerate(slides, start=1)}
    limits = dict(defense_v5.WORD_OVERRIDES)
    counts = dict(check_style.word_counts(path))
    assert all(counts[n] <= limits.get(titles[n], 80) for n in range(2, defense_v5.TOTAL))
    # Nhãn mức đóng góp: LBR là phần nhóm đề xuất, các slide lý thuyết là phần dùng lại.
    assert "NHÓM ĐỀ XUẤT" in _kicker(slides, "5.3 Phương pháp cải thiện: LBR")
    assert "DÙNG LẠI" in _kicker(slides, "3.2 Học chuyển giao")


V6_FIGURES = sorted({
    *V5_FIGURES,
    *[ui.SLIDE_FIG / f"{name}.png" for name in (
        "y10_flow", "y12_lbr_refine", "y13_lbr_rescore", "y17_problem", "y18_lbr_idea",
        "z14a_oof_models", "z14b_oof_lbr", "z15_fn_breakdown", "z16_per_class",
        "z17_questions", "z18_conclusion", "z19_lbr_gain")],
    *[ui.SLIDE_FIG / f"iuh2_{kind}.jpg" for kind in ("cover", "content", "blue", "end")],
    ui.ROOT / "report" / "gon3_figures" / "n10_lbr_example.png",
})


def _tags(slides, title: str) -> str:
    """Nhãn mức đóng góp (khung "Tags" trên dòng ý chính) của slide có tiêu đề `title`."""
    slide = next(s for s in slides if _title(s) == title)
    return next(sh.text_frame.text for sh in slide.shapes if sh.name == "Tags")


@pytest.mark.skipif(not (defense_v6.REFERENCE.exists() and all(p.exists() for p in V6_FIGURES)),
                    reason="cần báo cáo v3 và hình sinh sẵn")
def test_defense_v6_council_deck_matches_its_script(tmp_path: Path):
    path = tmp_path / "slide_bao_ve_hoi_dong_v6.pptx"
    build_defense_slides.build(path, "v6")
    reference = check_numbers.corpus([defense_v6.REFERENCE])

    # Bản rút gọn 21/12: 13 slide chính, phần chi tiết chuyển xuống phụ lục để hỏi đáp.
    assert defense_v6.TOTAL == 13
    assert len(defense_v6.APPENDIX) == 15
    pres = Presentation(str(path))
    slides = list(pres.slides)
    assert len(slides) == defense_v6.TOTAL + len(defense_v6.APPENDIX)
    for index, slide in enumerate(slides, start=1):
        joined = _texts(slide)
        assert "**" not in joined and "`" not in joined, index
        assert slide.notes_slide.notes_text_frame.text.strip(), index
        # Theme IUH v2: mỗi slide có ảnh nền của mẫu, đặt dưới mọi hình khác.
        assert any(sh.name == "Background" for sh in slide.shapes), index
    # Số trên slide và trong kịch bản lấy từ bản nộp mới nhất (báo cáo v3); phần trăm tăng
    # tương đối chỉ được chấp nhận khi cả hai số gốc có trong báo cáo (`derived`).
    assert check_numbers.missing(path, reference) == []
    assert check_style.problems(path, defense_v6.TEXT_SLIDES, check_style.limits_for(path)) == []
    assert check_sync.problems(path, defense_v6.SCRIPT, reference, main=defense_v6.TOTAL,
                               glossary_rules=False) == []
    # Khoảng 10 phút trình bày: lời đọc 13 slide chính không quá 1.900 tiếng.
    spoken = sum(len(s.notes_slide.notes_text_frame.text.split())
                 for s in slides[:defense_v6.TOTAL])
    assert spoken <= 1900
    titles = {n: _title(s) for n, s in enumerate(slides, start=1)}
    limits = dict(defense_v6.WORD_OVERRIDES)
    counts = dict(check_style.word_counts(path))
    assert all(counts[n] <= limits.get(titles[n], 80) for n in range(2, defense_v6.TOTAL))
    # Tiêu đề ngắn, đánh số theo năm phần; LBR mang nhãn nhóm đề xuất.
    assert "NHÓM TÌM RA" in _tags(slides, "3.2 Tìm nguyên nhân")
    assert "NHÓM ĐỀ XUẤT" in _tags(slides, "3.3 Ý tưởng LBR")
    assert all(len(titles[n].split()) <= 7 for n in range(3, defense_v6.TOTAL))
    # Phần trăm cải thiện nằm ngay trên slide kết quả.
    test_slide = next(s for s in slides if _title(s) == "4.1 Kết quả trên tập kiểm tra")
    assert "+64%" in _texts(test_slide) and "+72%" in _texts(test_slide)
    # Slide chữ duy nhất là mục lục; mọi slide nội dung khác có hình.
    main_titles = {titles[n] for n in range(1, defense_v6.TOTAL + 1)}
    assert defense_v6.TEXT_SLIDES & main_titles == {"Nội dung"}
    footer = _texts(slides[defense_v6.TOTAL])
    assert "Phụ lục 1 ·" in footer and "dùng khi được hỏi" in footer


def test_derived_percent_only_when_both_sources_present():
    from scripts.thesis_slides import derived

    assert derived.relative_gain("0,1806", "0,2965") == 64
    assert derived.relative_gain("0,1366", "0,2356") == 72
    assert derived.relative_gain("0,2342", "0,3332") == 42
    assert derived.percent_tokens("F1 0,1806 → 0,2965") == {"64%"}
    assert derived.percent_tokens("F1 0,1806") == set()


def test_plain_area_restores_layout_bounds():
    from scripts.thesis_slides import plain

    before = (plain.RIGHT, plain.WIDTH)
    with plain.area(10.0):
        assert plain.RIGHT == 10.0
        assert plain.WIDTH == 10.0 - plain.LEFT
    assert (plain.RIGHT, plain.WIDTH) == before


@pytest.mark.skipif(not (SOURCES_READY and all(p.exists() for p in V3_FIGURES)),
                    reason="cần DOCX nguồn và hình sinh sẵn")
def test_sync_main_limit_reports_number_missing_from_short_script(tmp_path: Path):
    path = tmp_path / "slide_bao_ve_hoi_dong_v4.pptx"
    build_defense_slides.build(path, "v4")
    script = tmp_path / "script.md"
    text = defense_v4.SCRIPT.read_text(encoding="utf-8")
    script.write_text(text.replace("+0,0990", "gần như vậy"), encoding="utf-8")

    found = check_sync.problems(path, script, reference=check_numbers.corpus(),
                                main=defense_v4.TOTAL, glossary_rules=False)

    assert found == ["slide 10: số 0,0990 không có trong lời đọc"]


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


@pytest.mark.skipif(not (SOURCES_READY and all(p.exists() for p in V3_FIGURES)),
                    reason="cần DOCX nguồn và hình sinh sẵn")
def test_progress_v4_deck_matches_reading_script(tmp_path: Path):
    path = tmp_path / "slide_tien_do_gvhd_v4.pptx"
    build_progress_slides.build(path, "v4")

    _assert_clean_deck(path, progress_v4.TOTAL)
    assert check_style.problems(path, progress_v4.TEXT_SLIDES, check_style.limits_for(path)) == []
    assert check_sync.problems(path) == []
    notes = Presentation(str(path)).slides[9].notes_slide.notes_text_frame.text
    assert "Nếu thầy hỏi" in notes and "**" not in notes
    assert "Để hiểu" not in notes and ":::" not in notes


@pytest.mark.skipif(not (SOURCES_READY and all(p.exists() for p in V3_FIGURES)),
                    reason="cần DOCX nguồn và hình sinh sẵn")
def test_sync_reports_number_missing_from_script(tmp_path: Path):
    path = tmp_path / "slide_tien_do_gvhd_v4.pptx"
    build_progress_slides.build(path, "v4")
    script = tmp_path / "script.md"
    text = progress_v4.SCRIPT.read_text(encoding="utf-8")
    # Bỏ số 1,5 (chỉ xuất hiện một lần trong mục slide 8) khỏi lời đọc.
    script.write_text(text.replace("khoảng **1,5 giây**", "khoảng hơn một giây"), encoding="utf-8")

    found = check_sync.problems(path, script, reference=check_numbers.corpus())

    assert found == ["slide 8: số 1,5 không có trong lời đọc"]


def test_sync_reads_numbers_without_dates_or_names():
    text = ("SED v1 · nDCG@10 · PSDS-1 · 14/10 · 08–14/10 · 27/11–03/12 · Hình 4.3 · "
            "QCVN 26:2025 · 592 / 3.294 · 32/97 · +0,1159 · −1,5 s · 7 cách · 29–57%")
    assert check_sync.numbers(text) == {"592", "3.294", "32", "97", "0,1159", "1,5", "29", "57"}


def test_sync_reports_term_without_english():
    shown = {4: "Độ phủ sự kiện của hệ cơ sở", 5: "độ phủ sự kiện (event coverage)"}
    assert check_sync.unpaired_terms(shown) == [
        "slide 4: có “độ phủ sự kiện” nhưng thiếu “event coverage”"]


def test_glossary_terms_are_unique_and_slide_table_fits():
    names = [term.vi for term in glossary.TERMS]
    assert len(names) == len(set(names))
    assert len(glossary.SLIDE_TERMS) <= 14
    assert all(term.vi in glossary.markdown_table() for term in glossary.TERMS)


def test_script_sections_cover_every_v4_slide():
    sections = progress_v4.script_sections()
    assert sorted(sections) == list(range(1, progress_v4.TOTAL + 1))
    assert all("Nếu thầy hỏi" in body for number, body in sections.items() if number > 1)


STUDY_SAMPLE = "\n".join([
    "## Slide 1 · A",
    "",
    '::: {custom-style="Study Note"}',
    "**Để hiểu slide này**",
    "",
    "- Mức trần 0,4641",
    ":::",
    "",
    "Lời đọc 0,2965.",
    "",
    "---",
    "",
])


def test_study_notes_stay_out_of_spoken_text(tmp_path: Path):
    script = tmp_path / "script.md"
    script.write_text(STUDY_SAMPLE, encoding="utf-8")

    assert progress_v4.script_sections(script) == {1: "Lời đọc 0,2965."}
    assert "0,4641" in progress_v4.study_notes(script)[1]


def test_every_v4_slide_has_a_study_note():
    notes = progress_v4.study_notes()
    assert sorted(notes) == list(range(1, progress_v4.TOTAL + 1))
    assert all("Để hiểu" in body for body in notes.values())


@pytest.mark.skipif(script_docx.shutil.which("pandoc") is None, reason="cần pandoc")
def test_script_docx_shades_study_note_with_its_list(tmp_path: Path):
    source = tmp_path / "script.md"
    source.write_text(STUDY_SAMPLE, encoding="utf-8")
    output = tmp_path / "script.docx"
    script_docx.pandoc(source, output)
    script_docx.restyle(output)

    def fill(paragraph) -> str | None:
        ppr = paragraph._p.pPr
        node = None if ppr is None else ppr.find(script_docx.qn("w:shd"))
        return None if node is None else node.get(script_docx.qn("w:fill"))

    paragraphs = {p.text.strip(): p for p in script_docx.Document(str(output)).paragraphs}
    assert fill(paragraphs["Để hiểu slide này"]) == script_docx.STUDY_FILL
    assert fill(paragraphs["Mức trần 0,4641"]) == script_docx.STUDY_FILL
    assert fill(paragraphs["Lời đọc 0,2965."]) is None


def test_v6_example_match_uses_event_collars_one_to_one():
    from scripts.thesis_slides import figures_v6_lbr

    reference = [(10.0, 20.0), (30.0, 32.0)]
    # Biên đầu lệch 0,15 s: khớp; lệch 0,3 s: không. Biên cuối: max(0,2 s; 20% độ dài sự kiện).
    assert figures_v6_lbr._match(reference, [(10.15, 21.9)]) == [True]
    assert figures_v6_lbr._match(reference, [(10.3, 20.0)]) == [False]
    # Một sự kiện chỉ khớp với một hộp: hộp thứ hai trùng chỗ thì tính là lệch.
    assert figures_v6_lbr._match(reference, [(10.0, 20.0), (10.05, 20.0)]) == [True, False]
    # Sự kiện 2 s: dung sai biên cuối 0,4 s, nên lệch 0,3 s khớp, lệch 0,5 s thì không.
    assert figures_v6_lbr._match(reference, [(30.1, 32.3)]) == [True]
    assert figures_v6_lbr._match(reference, [(30.1, 32.5), (55.0, 56.0)]) == [False, False]


def test_v6_per_class_f1_treats_class_without_predictions_as_zero():
    from scripts.thesis_slides import figures_v6_results

    evaluation = {"event_based_f1_per_class": {
        "cats": {"f_measure": float("nan"), "recall": 0.0},
        "birds": {"f_measure": 0.25, "recall": 0.3},
    }}
    assert figures_v6_results._f1(evaluation, "cats") == 0.0
    assert figures_v6_results._f1(evaluation, "birds") == 0.25
    evaluation["event_based_f1_per_class"]["cats"]["recall"] = 0.1
    with pytest.raises(AssertionError):
        figures_v6_results._f1(evaluation, "cats")


V7_FIGURES = sorted({
    *V6_FIGURES,
    defense7_model.OVERVIEW,
    *[ui.SLIDE_FIG / f"{name}.png" for name in ("y02_transfer", "x04_metric_concept",
                                                "y11_lbr_steps", "z20_lbr_configs",
                                                "z21_conclusion", "z22_three_functions")],
})


@pytest.mark.skipif(not (kltn_theme.TEMPLATE.exists() and defense_v7.REFERENCE.exists()
                         and all(p.exists() for p in V7_FIGURES)),
                    reason="cần mẫu slide KLTN, báo cáo v3 và hình sinh sẵn")
def test_defense_v7_follows_the_advisor_template(tmp_path: Path):
    path = tmp_path / "slide_bao_ve_hoi_dong_v7.pptx"
    build_defense_slides.build(path, "v7")
    reference = check_numbers.corpus([defense_v7.REFERENCE])
    pres = Presentation(str(path))
    slides = list(pres.slides)

    # Mẫu của thầy: bìa, NỘI DUNG (SmartArt), năm phần, liên hệ, cảm ơn; bỏ công trình công bố.
    # Bản rút gọn: 17 slide chính; phụ lục 16 slide gồm bảng số liệu của báo cáo.
    assert defense_v7.TOTAL == 17 and len(defense_v7.APPENDIX) == 16
    assert len(slides) == defense_v7.TOTAL + len(defense_v7.APPENDIX)
    texts = [_texts(slide) for slide in slides]
    assert "KHOA CÔNG NGHỆ THÔNG TIN" in texts[0] and "23/12/2026" in texts[0]
    assert "TS. HUỲNH CÔNG BẰNG" in texts[0] and "TS. NGUYỄN MINH HẠNH" in texts[0]
    assert "NỘI DUNG" in texts[1]
    assert any(sh._element.tag.endswith("graphicFrame") for sh in slides[1].shapes)  # SmartArt
    assert "THÔNG TIN LIÊN HỆ" in texts[defense_v7.TOTAL - 2]
    assert "CẢM ƠN" in texts[defense_v7.TOTAL - 1]
    assert not any("CÔNG TRÌNH CÔNG BỐ" in text for text in texts)
    # Năm phần đúng thứ tự của mẫu: tiêu đề slide nội dung đánh số 1.x … 5.x, in hoa.
    titles = [_title(slide) for slide in slides[2:defense_v7.TOTAL - 2]]
    assert [int(t.split(".")[0]) for t in titles] == sorted(int(t.split(".")[0]) for t in titles)
    assert {int(t.split(".")[0]) for t in titles} == {1, 2, 3, 4, 5}
    assert all(t == t.upper() for t in titles)
    for slide in slides[2:]:
        assert any(sh.name == "Logo" for sh in slide.shapes) or "LIÊN HỆ" in _texts(slide) \
            or "CẢM ƠN" in _texts(slide)
    # Không có ghi chú người nói (người dùng 21/12).
    assert not any(s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip()
                   for s in slides)
    # Kiến trúc tổng quan là Hình 1.2 của báo cáo.
    arch = next(s for s in slides if _title(s) == defense7_model.ARCH_TITLE.upper())
    assert any(sh.name == "Overview" for sh in arch.shapes)
    # Chữ Times New Roman như mẫu, ở slide nội dung.
    fonts = {run.font.name for sh in slides[2].shapes if sh.has_text_frame
             for para in sh.text_frame.paragraphs for run in para.runs}
    assert fonts == {"Times New Roman"}
    # Số đối chiếu với báo cáo v3; phong cách đạt.
    assert check_numbers.missing(path, reference) == []
    assert check_style.problems(path, defense_v7.TEXT_SLIDES, check_style.limits_for(path)) == []
    test_slide = next(s for s in slides if _title(s) == defense7_results.TEST_TITLE.upper())
    assert "+64%" in _texts(test_slide) and "+72%" in _texts(test_slide)
    assert "NHÓM ĐỀ XUẤT" in _tags(slides, defense7_model.STEPS_TITLE.upper())
    # Cơ sở lý thuyết: ba chức năng, học chuyển giao, độ đo; không còn giải mã có ràng buộc.
    theory = [t for t in titles if t.startswith("2.")]
    assert theory == [defense7_overview.FUNCTIONS_TITLE.upper(),
                      defense7_overview.TRANSFER_TITLE.upper(),
                      defense7_overview.METRICS_TITLE.upper()]
    assert not any("RÀNG BUỘC" in text for text in texts[:defense_v7.TOTAL])
    # LBR chính và LBR ứng dụng trên cùng một trang.
    configs = next(s for s in slides if _title(s) == defense7_results.CONFIGS_TITLE.upper())
    assert "0,2965" in _texts(configs) and "0,8203" in _texts(configs)
    # Phụ lục mở đầu bằng hai vòng chọn bộ mã hóa (Bảng 4.3, 4.4), mỗi slide là một bảng.
    first = slides[defense_v7.TOTAL]
    assert _title(first) == defense7_appendix.ROUND1_TITLE.upper()
    assert "Phụ lục 1 ·" in _texts(first) and "dùng khi được hỏi" in _texts(first)
    for slide in slides[defense_v7.TOTAL:defense_v7.TOTAL + 2]:
        table = next(sh for sh in slide.shapes if sh.has_table)
        assert "Frame-MobileNet" in " ".join(c.text for r in table.table.rows for c in r.cells)
    tables = sum(any(sh.has_table for sh in s.shapes) for s in slides[defense_v7.TOTAL:])
    assert tables == 10


def test_kltn_title_size_shrinks_long_titles():
    assert kltn_theme.title_size("1.1 BÀI TOÁN") == kltn_theme.TITLE_PT
    long = "5.2 KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN RẤT DÀI HƠN MỘT DÒNG TIÊU ĐỀ"
    assert kltn_theme.TITLE_MIN_PT <= kltn_theme.title_size(long) < kltn_theme.TITLE_PT

"""Hình tổng quan bản mở rộng (Hình 1.1 bản v3): đủ bước của ba chức năng, số liệu từ mã."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET

import pytest

SVG_NS = "{http://www.w3.org/2000/svg}"
STEPS = (
    [f"N{i}" for i in range(1, 8)]
    + [f"1.{i}" for i in range(1, 11)]
    + [f"2.{i}" for i in range(1, 6)]
    + [f"3.{i}" for i in range(1, 9)]
)


@pytest.fixture(scope="module")
def drawn():
    pytest.importorskip("PIL")
    from scripts import build_system_overview_v2 as so
    from scripts.svg_figure import has_metrics

    if not has_metrics():
        pytest.skip("cần tệp phông Times New Roman hoặc Liberation Serif để đo chữ như bản in")
    facts, chain = so.collect_overview(), so.collect_chain()
    canvas = so.draw(facts, chain)
    return so, facts, chain, canvas, canvas.to_svg(so.TITLE, so.DESCRIPTION)


def _texts(svg: str) -> list[str]:
    root = ET.fromstring(svg)
    return ["".join(t.itertext()) for t in root.iter(f"{SVG_NS}text")]


def test_every_step_of_chapter_4_has_one_numbered_box(drawn):
    *_, svg = drawn
    texts = _texts(svg)
    for step in STEPS:
        assert texts.count(step) == 1, step


def test_rag_stages_label_retrieval_evidence_and_template_answer(drawn):
    *_, svg = drawn
    texts = _texts(svg)
    assert texts.count("R") == 3 and texts.count("A") == 1 and texts.count("G") == 1


def test_numbers_come_from_code_and_manifests(drawn):
    _, facts, chain, _, svg = drawn
    texts = _texts(svg)
    assert f"{chain.sample_rate // 1000} kHz" in texts
    assert f"{chain.n_mels} dải" in texts
    assert f"{facts.embedding_dim} chiều" in texts
    assert f"{facts.folds} mô hình" in texts and facts.llm in texts


def test_figure_fits_the_page_and_every_text_names_a_frame(drawn):
    so, _, _, canvas, svg = drawn
    assert canvas.width == pytest.approx(15.5 * so.CM)
    assert canvas.height <= so.MAX_HEIGHT_CM * so.CM
    root = ET.fromstring(svg)
    for text in root.iter(f"{SVG_NS}text"):
        assert float(text.get("font-size")) >= 7.0
        assert text.get("data-box") in canvas.boxes or text.get("data-free") == "1"
    assert len(re.findall(r'data-node="(?:t|d)-lbr"', svg)) == 2

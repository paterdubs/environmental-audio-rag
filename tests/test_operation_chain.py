"""Hình chuỗi phép tính (Chương 4 bản tinh gọn): số liệu từ mã, chữ công thức, bố cục."""

from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest

from scripts import operation_chain_facts as of
from scripts.svg_math import SCRIPT, math, math_width, segments

SVG_NS = "{http://www.w3.org/2000/svg}"


@pytest.fixture(scope="module")
def facts() -> of.ChainFacts:
    pytest.importorskip("torch")
    return of.collect()


def test_facts_follow_the_served_frontend_and_manifests(facts):
    from ml.models.frame_mn_finetune import frame_mn_frontend
    from ml.retrieval.embedding import DIMENSION

    mel = frame_mn_frontend()
    assert facts.sample_rate == mel.sr and facts.n_mels == mel.n_mels
    assert facts.samples == round(facts.window_s * mel.sr)
    assert facts.frames == round(facts.samples / mel.hopsize)
    assert facts.upsample * facts.seq_len == facts.frames  # khung 40 ms lặp lại thành 10 ms
    assert facts.frame_ms == 10 and facts.step_ms == 40
    assert facts.classes == 21 and facts.text_dim == DIMENSION
    assert 0 < facts.triangle_floor < 1 and facts.top_k >= 1


def test_served_lbr_run_is_read_from_demo_script(tmp_path):
    script = tmp_path / "demo_up.ps1"
    script.write_text('$DefaultLbrRun = "ml/runs/sed_lbr_x"\n', encoding="utf-8")
    assert of.served_lbr_run(script).name == "sed_lbr_x"
    script.write_text("# không có biến\n", encoding="utf-8")
    with pytest.raises(ValueError):
        of.served_lbr_run(script)


def test_math_markup_splits_italics_and_scripts():
    assert list(segments("$H$_{$k$} ∈ ℝ^{250×960}")) == [
        ("H", True, None), ("k", True, "sub"), (" ∈ ℝ", False, None), ("250×960", False, "super")]
    with pytest.raises(ValueError):
        list(segments("$x ∈ ℝ"))
    assert math_width("$x$_{1}") > math_width("$x$")


def test_math_rejects_text_below_print_minimum():
    from scripts.svg_figure import Canvas

    with pytest.raises(ValueError):
        math(Canvas(10, 10), 0, 5, "$x$", box="b", size=SCRIPT - 0.5)


@pytest.fixture(scope="module")
def drawn(facts):
    pytest.importorskip("PIL")
    from scripts import build_operation_chain as oc
    from scripts.svg_figure import has_metrics

    if not has_metrics():
        pytest.skip("cần tệp phông Times New Roman hoặc Liberation Serif để đo chữ như bản in")
    canvas = oc.draw(facts)
    return oc, canvas, canvas.to_svg(oc.TITLE, oc.DESCRIPTION)


def test_svg_is_wellformed_and_every_text_names_an_existing_frame(drawn):
    _, canvas, svg = drawn
    root = ET.fromstring(svg)
    texts = list(root.iter(f"{SVG_NS}text"))
    assert texts
    for text in texts:
        assert float(text.get("font-size")) >= 7.0
        assert text.get("data-box") in canvas.boxes, "".join(text.itertext())
    for span in root.iter(f"{SVG_NS}tspan"):
        assert float(span.get("font-size", "8.5")) >= 7.0


def test_numbers_on_the_figure_come_from_facts(drawn, facts):
    from scripts.system_overview_facts import fmt

    oc, canvas, svg = drawn
    text = "".join("".join(t.itertext()) for t in ET.fromstring(svg).iter(f"{SVG_NS}text"))
    for expected in (str(facts.samples), f"{facts.n_mels}×{facts.frames}",
                     f"{facts.seq_len}×{facts.embed_dim}", f"τ = {fmt(facts.sebb_tau_s)} s",
                     f"± {fmt(facts.lbr_window_s)} s", f"top-{facts.top_k}",
                     f"ℝ{facts.text_dim}", f"1…{facts.folds}"):
        assert expected in text, expected
    assert canvas.width == pytest.approx(15.5 * oc.CM)


def test_rows_refuse_arrows_too_short_to_read():
    from scripts import build_operation_chain as oc
    from scripts.svg_figure import Canvas

    wide = [oc.op(["một phép tính rất dài để chiếm chỗ"]) for _ in range(3)]
    with pytest.raises(ValueError):
        oc.place(Canvas(200, 100), wide, 0, 200, 50, "r")

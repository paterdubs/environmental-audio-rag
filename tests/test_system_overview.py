"""Hình tổng quan hệ thống (Hình 1.1 bản tinh gọn): số liệu từ mã, bố cục, bản HTML tương tác."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from scripts import system_overview_facts as sf

ROOT = Path(__file__).resolve().parents[1]
SVG_NS = "{http://www.w3.org/2000/svg}"


@pytest.fixture(scope="module")
def facts() -> sf.OverviewFacts:
    return sf.collect()


def test_facts_come_from_code_and_manifests(facts):
    from ml.retrieval.temporal import PREDICATES
    from services.common.audio import ALLOWED_SUFFIXES

    assert facts.formats.split("/") == [s[1:].upper() for s in ALLOWED_SUFFIXES]
    assert facts.predicates == tuple(PREDICATES)
    assert facts.polyphonic_classes == 21 and facts.coarse_classes == 22
    assert set(facts.upload_tables) <= set(facts.tables)
    assert "schema_migrations" not in facts.upload_tables
    assert ("api", "POST", "/api/v1/audio/upload") in facts.routes
    assert ("inference", "POST", "/v1/embed") in facts.routes


def test_section_numbers_follow_report_headings(facts):
    assert facts.sections["ui"].startswith("5.")
    assert facts.sections["data"].startswith("3.")
    assert facts.sections["results"] == "6"


def test_section_lookup_rejects_missing_heading(tmp_path, monkeypatch):
    (tmp_path / "05_trien_khai.md").write_text("# X\n\n## Khác\n", encoding="utf-8")
    monkeypatch.setattr(sf, "SECTION_KEYS", {"ui": ("05_trien_khai", "Giao diện người dùng")})
    with pytest.raises(KeyError):
        sf.section_numbers(tmp_path)


def test_upload_tables_read_from_insert_statements(tmp_path):
    store = tmp_path / "store.py"
    store.write_text('x = "INSERT INTO recordings (a)"\ny = "INSERT INTO schema_migrations (n)"\n'
                     'z = "INSERT INTO events (b)"\nw = "INSERT INTO recordings (c)"\n',
                     encoding="utf-8")
    assert sf.upload_tables(store) == ("recordings", "events")


def test_first_line_indent_only_narrows_first_line():
    from scripts.svg_figure import wrap

    text = "một hai ba bốn năm sáu bảy tám chín mười"
    plain = wrap(text, 7, 60)
    indented = wrap(text, 7, 60, indent=30)
    assert len(indented) >= len(plain)
    assert len(indented[0]) < len(plain[0])


def test_canvas_rejects_text_below_print_minimum():
    from scripts.svg_figure import Canvas

    with pytest.raises(ValueError):
        Canvas(10, 10).text(0, 5, "nhỏ", size=6.5)


@pytest.fixture(scope="module")
def drawn(facts):
    pytest.importorskip("PIL")
    from scripts import build_system_overview as so
    from scripts.svg_figure import has_metrics

    if not has_metrics():
        pytest.skip("cần tệp phông Times New Roman hoặc Liberation Serif để ngắt dòng như bản in")
    canvas = so.draw(facts)
    return so, canvas, canvas.to_svg(so.TITLE, so.DESCRIPTION)


def test_svg_is_wellformed_and_every_text_names_an_existing_frame(drawn):
    _, canvas, svg = drawn
    root = ET.fromstring(svg)
    ids = [el.get("id") for el in root.iter() if el.get("id")]
    assert len(ids) == len(set(ids))
    texts = list(root.iter(f"{SVG_NS}text"))
    assert texts
    for text in texts:
        assert float(text.get("font-size")) >= 7.0
        box = text.get("data-box")
        assert box in canvas.boxes or text.get("data-free") == "1", text.text


def test_figure_fits_the_page_and_uses_every_vetted_logo(drawn):
    so, canvas, svg = drawn
    assert canvas.width == pytest.approx(15.5 * so.CM)
    assert canvas.height <= so.MAX_HEIGHT_CM * so.CM
    manifest = json.loads((ROOT / "report/assets/tech_icons/manifest.json").read_text("utf-8"))
    titles = set(re.findall(r"<title>([^<]+)</title></path>", svg))
    assert titles == {info["title"] for info in manifest["icons"].values()}
    for name in ("Python", "PostgreSQL", "Playwright"):  # chỉ ghi chữ, không logo
        assert name in svg


def test_figure_keeps_only_keywords(drawn, facts):
    """Hình in chỉ ghi từ khóa: không câu dài, không huy hiệu bước; số lấy từ facts."""
    _, _, svg = drawn
    root = ET.fromstring(svg)
    words = [len("".join(t.itertext()).split()) for t in root.iter(f"{SVG_NS}text")]
    assert max(words) <= 7  # tiêu đề vùng dài nhất: "Huấn luyện và đánh giá (ngoại tuyến)"
    assert 'class="badge"' not in svg
    assert f"{facts.folds} mô hình" in svg and facts.llm in svg


def _svg_nodes(svg: str) -> set[str]:
    return set(re.findall(r'data-node="([\w-]+)"', svg))


def test_every_step_lights_nodes_and_edges_that_exist(drawn, facts):
    from scripts.system_overview_html import build_html, steps

    _, _, svg = drawn
    nodes = _svg_nodes(svg)
    all_steps = steps(facts)
    for step in all_steps:
        assert set(step.nodes) <= nodes, (step.label, set(step.nodes) - nodes)
    edges = re.findall(r'class="edge" data-flow="(\w+)" data-step="([\w ]+)"', svg)
    assert edges
    labels = {(s.flow, s.label) for s in all_steps} | {("locked", "R4")}
    for flow, step_labels in edges:
        for label in step_labels.split():
            assert (flow, label) in labels, (flow, label)
    assert [s.label for s in all_steps if s.flow == "upload"] == list("1234567")
    assert [s.label for s in all_steps if s.flow == "query"] == list("ABCDEFG")
    html = build_html(svg, facts)
    assert "<script" in html and "http://" not in html.replace(
        "http://www.w3.org/2000/svg", "")  # chạy không cần mạng
    data = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',
                                html, re.S).group(1))
    assert len(data["steps"]) == len(all_steps)


def test_every_node_on_the_figure_has_a_tooltip(drawn, facts):
    from scripts.system_overview_html import node_info

    _, _, svg = drawn
    assert set(node_info(facts)) == _svg_nodes(svg)


def test_steps_reject_endpoints_missing_from_code(facts, monkeypatch):
    from scripts import system_overview_html as sh

    fake = sf.OverviewFacts(**{**facts.__dict__, "routes": frozenset()})
    with pytest.raises(KeyError):
        sh.steps(fake)

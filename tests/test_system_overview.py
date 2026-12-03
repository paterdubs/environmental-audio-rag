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
    assert sf.table_number("01_gioi_thieu", "contrib") == facts.contrib_table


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


def test_numbers_stay_with_their_units():
    from scripts.system_overview_layout import NBSP as nb
    from scripts.system_overview_layout import keep_units, wrapped

    assert keep_units("đơn kênh 16 kHz, ≤ 50 MB") == f"đơn kênh 16{nb}kHz, ≤{nb}50{nb}MB"
    assert keep_units("438/137/142, khóa") == "438/137/142, khóa"
    assert keep_units("(Mục 6.6)") == f"(Mục{nb}6.6)"
    assert all(not row.endswith("16") for row in wrapped("Giải mã tệp, đơn kênh 16 kHz", 40))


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
    canvas = so.draw(facts, so.thumbnails(width_px=120))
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


def test_every_step_badge_on_the_figure_has_an_explanation(drawn, facts):
    from scripts.system_overview_html import build_html, steps

    _, _, svg = drawn
    labels = {(s.flow, s.label) for s in steps(facts)}
    badges = set(re.findall(r'data-flow="(upload|query)" data-step="(\w+)" class="badge"', svg))
    assert badges == {pair for pair in labels if pair[0] in ("upload", "query")}
    assert [s.label for s in steps(facts) if s.flow == "upload"] == list("1234567")
    assert [s.label for s in steps(facts) if s.flow == "query"] == list("ABCDEFG")
    html = build_html(svg, facts)
    assert "<script" in html and "http://" not in html.replace(
        "http://www.w3.org/2000/svg", "")  # chạy không cần mạng
    data = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',
                                html, re.S).group(1))
    assert len(data["steps"]) == len(steps(facts))


def test_steps_reject_endpoints_missing_from_code(facts, monkeypatch):
    from scripts import system_overview_html as sh

    fake = sf.OverviewFacts(**{**facts.__dict__, "routes": frozenset()})
    with pytest.raises(KeyError):
        sh.steps(fake)

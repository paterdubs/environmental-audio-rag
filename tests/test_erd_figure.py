"""Hình ERD của kho sự kiện: bảng, cột, khóa và liên kết đọc đúng từ migration; bố cục sạch."""

from __future__ import annotations

import re

import pytest

from scripts import build_erd_figure as erd


@pytest.fixture(scope="module")
def tables() -> list[erd.Table]:
    return erd.parse(erd.MIGRATION.read_text(encoding="utf-8"))


def test_every_table_and_column_of_the_migration_is_drawn(tables):
    sql = erd.MIGRATION.read_text(encoding="utf-8")
    assert {t.name for t in tables} == set(re.findall(r"CREATE TABLE (\w+)", sql))
    by_name = {t.name: t for t in tables}
    assert [c.name for c in by_name["recordings"].columns][-2:] == ["ingested_at", "audio_path"]
    assert len(by_name["runs"].columns) == 12
    kinds = {c.name: c.kind for c in by_name["events"].columns}
    assert kinds["onset_s"] == "double precision" and kinds["event_id"] == "bigserial"
    assert {c.name: c.kind for c in by_name["retrieval_documents"].columns}["embedding"] \
        == "vector(1024)"


def test_keys_and_foreign_keys_follow_sql(tables):
    by_name = {t.name: t for t in tables}
    evidence = by_name["caption_evidence"]
    assert [c.name for c in evidence.keys] == ["caption_id", "event_id"]
    assert {c.name: c.references for c in evidence.columns if c.references} == {
        "caption_id": "captions", "event_id": "events"}
    subclass = {c.name: c for c in by_name["event_subclass_predictions"].columns}
    assert subclass["model_version"].primary and subclass["event_id"].references == "events"
    assert all(c.not_null for t in tables for c in t.columns if c.references)


def test_parser_handles_nullable_foreign_key():
    sql = ("CREATE TABLE a (\n    id TEXT PRIMARY KEY\n);\n"
           "CREATE TABLE b (\n    id BIGINT PRIMARY KEY,\n"
           "    a_id TEXT REFERENCES a(id) ON DELETE SET NULL\n);")
    child = {t.name: t for t in erd.parse(sql)}["b"]
    fk = child.columns[1]
    assert fk.references == "a" and not fk.not_null and fk.kind == "text"


def _inside(point, rect, margin=0.5):
    x, y = point
    return rect.x + margin < x < rect.right - margin and rect.y + margin < y < rect.bottom - margin


def test_links_run_between_tables_without_cutting_through_any(tables):
    canvas, rects, links = erd.draw(tables)
    assert sorted((link.child, link.parent) for link in links) == sorted(
        (t.name, c.references) for t in tables for c in t.columns if c.references)
    for link in links:
        for (x0, y0), (x1, y1) in zip(link.points, link.points[1:], strict=False):
            assert x0 == x1 or y0 == y1  # chỉ đoạn ngang hoặc dọc
            for step in range(1, 40):
                t = step / 40
                point = (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t)
                assert not any(_inside(point, r) for r in rects.values()), link
        assert link.points[0][0] in (rects[link.child].x, rects[link.child].right) \
            or link.points[0][1] in (rects[link.child].y, rects[link.child].bottom)
    assert canvas.width <= erd.PAGE_W + 1e-6


def test_tables_do_not_overlap(tables):
    rects = list(erd.place(tables).values())
    for i, a in enumerate(rects):
        for b in rects[i + 1:]:
            assert a.right <= b.x or b.right <= a.x or a.bottom <= b.y or b.bottom <= a.y


def test_layout_must_cover_every_table():
    with pytest.raises(KeyError):
        erd.place([erd.Table("unknown", ())])

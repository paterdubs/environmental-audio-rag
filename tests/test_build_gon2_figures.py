"""Hình mới của bản gọn v2: dữ liệu đọc đúng artifact, sơ đồ minh họa đúng với mã hệ thống."""

from __future__ import annotations

import pytest

pytest.importorskip("matplotlib")

from scripts import build_gon2_figures as g2  # noqa: E402


def _artifacts(*keys: str) -> dict:
    missing = [g2.SOURCES[k] for k in keys if not g2.SOURCES[k].exists()]
    if missing:
        pytest.skip(f"thiếu artifact: {missing}")
    return {k: g2.load(g2.SOURCES[k]) for k in keys}


ROWS = [
    ["e1", "S-0009", "p", "polyphonic", "Birds", "birds", "0.0", "124.91"],
    ["e2", "S-0009", "p", "polyphonic", "Jet", "jet_aircrafts", "23.55", "35.24"],
    ["e3", "S-0009", "p", "polyphonic", "T", "thunder_fireworks_gunshot", "0.85", "10.72"],
    ["e4", "S-0010", "p", "polyphonic", "Horn", "horn", "1.0", "2.0"],
]


def test_ground_truth_keeps_one_recording_sorted_by_onset():
    events = g2.ground_truth(ROWS, "S-0009")
    assert [e[0] for e in events] == ["birds", "thunder_fireworks_gunshot", "jet_aircrafts"]
    assert g2.lane_order(events) == ["birds", "thunder_fireworks_gunshot", "jet_aircrafts"]
    with pytest.raises(ValueError, match="không có nhãn"):
        g2.ground_truth(ROWS, "S-9999")


def test_duplicate_titles_follow_split_and_exclusion_files():
    split_rows = [["S-0233", "datased:x/S-0233.wav", "validation"]]
    excluded = [[g2.SIRENS_0046, "rev-022", "exclude_cross_dataset_leak", "human:x"]]
    first, second = g2.duplicate_titles(split_rows, excluded)
    assert "tập phát triển" in first
    assert "đã loại" in second
    with pytest.raises(ValueError, match="không bị loại"):
        g2.duplicate_titles(split_rows, [])
    with pytest.raises(ValueError, match="0 dòng"):
        g2.split_of([], "S-0233")


def test_metric_verdicts_come_from_the_locked_metric_code():
    pytest.importorskip("sed_eval")
    pytest.importorskip("psds_eval")
    verdicts = {v["name"]: (v["event_match"], v["covered"]) for v in g2.metric_verdicts()}
    assert verdicts == {"A": (True, True), "B": (False, True), "C": (False, True),
                        "D": (False, False)}


def test_metric_case_b_is_drawn_with_the_offset_its_note_states():
    _, note, spans = next(c for c in g2.METRIC_CASES if c[0] == "B")
    assert round(spans[0][0] - g2.METRIC_REFERENCE[0], 2) == 0.7
    assert "0,7 s" in note


def test_each_predicate_example_satisfies_its_own_predicate():
    holds = {row["name"]: row["holds"] for row in g2.predicate_table()}
    assert holds == {"before": ["before"], "after": ["after"], "overlaps": ["overlaps"],
                     "within": ["overlaps", "within"]}
    broken = (("before", "", "", "", (5.0, 9.0), (0.5, 3.5)),)
    with pytest.raises(ValueError, match="không thỏa"):
        g2.predicate_table(broken)


def test_backfill_row_is_computed_by_the_system_function():
    rows = dict(g2.slot_rows())
    assert rows["Bổ sung"] == ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
    assert rows["Bổ sung"][:4] == rows["Kết hợp"]
    assert all(item not in g2.SLOT_MATCHING for item in rows["Bổ sung"][4:])


def test_phase_runs_assigns_every_day_once_and_checks_the_total():
    registry = {"n_runs": 5, "per_day": {"20260922": {"sed_polyphonic": 2},
                                         "20261008": {"sed_rewindow": 3}}}
    runs = g2.phase_runs(registry)
    assert runs[0] == {"label": "22–25/09", "training": 2, "other": 0}
    assert runs[3] == {"label": "08–14/10", "training": 0, "other": 3}
    with pytest.raises(ValueError, match="thuộc 0 giai đoạn"):
        g2.phase_runs({"n_runs": 1, "per_day": {"20261020": {"sed_oof": 1}}})
    with pytest.raises(ValueError, match="sổ ghi"):
        g2.phase_runs({"n_runs": 9, "per_day": {"20260922": {"sed_oof": 1}}})


def test_phase_runs_on_the_real_registry():
    data = _artifacts("registry")
    totals = [r["training"] + r["other"] for r in g2.phase_runs(data["registry"])]
    assert totals == [28, 13, 43, 79, 55]


def test_generations_read_locked_test_scores():
    data = _artifacts("s13_test", "final")
    rows = g2.generations(data["s13_test"], data["final"])
    assert [r["name"] for r in rows] == ["SED v1", "SED v2", "Hệ mốc", "Hệ cơ sở", "LBR chính"]
    assert [round(r["micro"], 4) for r in rows] == [0.0945, 0.1500, 0.1643, 0.1806, 0.2965]
    assert all(r["lower"] <= r["micro"] <= r["upper"] for r in rows)


def test_coverage_chain_reads_final_numbers():
    data = _artifacts("final")
    panels = g2.coverage_chain(data["final"])
    values = [[round(v, 4) for v in p["values"]] for p in panels]
    assert values == [[0.1806, 0.2965, 0.2287], [0.5351, 0.5108, 0.8203],
                      [0.3834, 0.4036, 0.67], [58, 62, 95]]

"""Bảy hình mới của bản khóa luận gọn v2 (report/gon2_src), theo kiểu in của bản gọn.

Bốn hình vẽ từ dữ liệu thật đã lưu: bản ghi S-0009 (âm thanh và nhãn gốc), cặp tệp trùng giữa hai
bộ dữ liệu, lịch sử dự án (điểm tập kiểm tra đã khóa và sổ các lần chạy) và chuỗi độ phủ (bảng số
cuối). Ba hình là sơ đồ dựng tay để giải thích cách làm (n02, n04, n05); kết luận trên các sơ đồ
đó vẫn tính bằng chính mã của hệ thống: chỉ số SED của `ml.evaluation`, điều kiện thời gian của
`ml.retrieval.temporal` và hàm bổ sung của `ml.retrieval.fusion`.

Không suy luận mô hình, không tính lại chỉ số trên tập kiểm tra, không đọc dự đoán của tập kiểm
tra.

    .venv/Scripts/python.exe -m scripts.build_gon2_figures
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

import numpy as np

from ml.provenance import git_state
from ml.retrieval.fusion import backfill
from ml.retrieval.temporal import PREDICATES
from scripts import gon_chart_style as cs

ROOT = Path(__file__).resolve().parents[1]
M = ROOT / "docs" / "measurements"
DEFAULT_OUTPUT = ROOT / "report" / "gon2_figures"
DATASED_DIR = ("DataSED - DataSED - Dataset for Sound Event Detection of environmental noise"
               "/SED_wav")
SOURCES = {
    "annotations": ROOT / "data" / "annotations" / "datased_polyphonic_events.csv",
    "s0009": ROOT / "data" / "raw" / "datased" / "extracted" / DATASED_DIR / "S-0009.wav",
    "s0233": ROOT / "data" / "raw" / "datased" / "extracted" / DATASED_DIR / "S-0233.wav",
    "sirens0046": ROOT / "data" / "raw" / "datasec" / "extracted" / "DATASEC"
                  / "Sirens and alarms" / "Sirens" / "Sirens-0046.wav",
    "split": ROOT / "data" / "splits" / "datased_polyphonic.csv",
    "exclusions": ROOT / "data" / "manifests" / "exclusions.csv",
    "s13_test": M / "s13_test_20261018.json",
    "final": M / "final_numbers_20261110.json",
    "calibration": M / "calibration_20261123.json",
    "registry": M / "run_registry_20261123.json",
}
LIGHT = "#BBBBBB"
LANE = "#F1F3F5"

# Tên ngắn tiếng Việt của lớp trên hình, rút gọn từ ml/configs/caption_lexicon_vi.yaml.
CLASS_VI = {
    "birds": "tiếng chim",
    "thunder_fireworks_gunshot": "sấm, pháo hoa, súng",
    "jet_aircrafts": "máy bay phản lực",
    "vehicle_pass_by": "xe chạy qua",
}

# ---------- dữ liệu thuần (có test) ----------


def ground_truth(rows: Sequence[Sequence[str]], recording: str) -> list[tuple[str, float, float]]:
    """(lớp, bắt đầu, kết thúc) của một bản ghi từ các dòng CSV nhãn đa âm (bỏ dòng tiêu đề)."""
    events = [(row[5], float(row[6]), float(row[7])) for row in rows
              if len(row) > 7 and row[1] == recording]
    if not events:
        raise ValueError(f"không có nhãn cho bản ghi {recording}")
    return sorted(events, key=lambda e: (e[1], e[0]))


SPLIT_VI = {"train": "tập huấn luyện", "validation": "tập phát triển", "test": "tập kiểm tra"}
SIRENS_0046 = "datasec:DATASEC/Sirens and alarms/Sirens/Sirens-0046.wav"


def split_of(rows: Sequence[Sequence[str]], recording: str) -> str:
    """Tập chia của một bản ghi DataSED (cột recording_id, leakage_group, split)."""
    found = [row[2] for row in rows if row and row[0] == recording]
    if len(found) != 1:
        raise ValueError(f"bản ghi {recording} có {len(found)} dòng trong tệp chia tập")
    return found[0]


def exclusion_reason(rows: Sequence[Sequence[str]], file_id: str) -> str | None:
    """Mã lý do loại một tệp (cột file_id, group_id, reason_code, decided_by), nếu bị loại."""
    found = [row[2] for row in rows if row and row[0] == file_id]
    return found[0] if found else None


def duplicate_titles(split_rows: Sequence[Sequence[str]],
                     exclusion_rows: Sequence[Sequence[str]]) -> tuple[str, str]:
    split = split_of(split_rows, "S-0233")
    reason = exclusion_reason(exclusion_rows, SIRENS_0046)
    if reason != "exclude_cross_dataset_leak":
        raise ValueError(f"Sirens-0046 không bị loại vì trùng xuyên bộ dữ liệu: {reason}")
    return (f"S-0233 trong DataSED (thuộc {SPLIT_VI[split]})",
            "Sirens-0046 trong DataSEC (đã loại khỏi dữ liệu tiền huấn luyện)")


def lane_order(events: Sequence[tuple[str, float, float]]) -> list[str]:
    """Lớp theo thời điểm xuất hiện đầu tiên."""
    first: dict[str, float] = {}
    for cls, onset, _ in events:
        first[cls] = min(onset, first.get(cls, onset))
    return sorted(first, key=lambda c: (first[c], c))


# Ví dụ dựng tay: một sự kiện tham chiếu 2–8 s và bốn kiểu dự đoán cùng lớp.
METRIC_REFERENCE = (2.0, 8.0)
METRIC_CASES = (
    ("A", "lệch đầu 0,15 s, lệch cuối 0,4 s", ((2.15, 8.4),)),
    ("B", "đầu lệch 0,7 s", ((2.7, 8.1),)),
    ("C", "bị cắt thành hai hộp", ((2.1, 3.0), (5.0, 8.0))),
    ("D", "không dự đoán", ()),
)


def metric_verdicts(reference: tuple[float, float] = METRIC_REFERENCE,
                    cases: Sequence[tuple] = METRIC_CASES, duration: float = 10.0) -> list[dict]:
    """Với mỗi dự đoán: có khớp F1 theo sự kiện không, sự kiện có được phủ không.

    Tính bằng đúng hàm đánh giá của hệ thống (sed_eval qua `event_counts_per_recording`, tiêu chí
    giao nhau qua `intersection_counts`), không viết lại quy tắc.
    """
    from ml.evaluation.application_metrics import intersection_counts
    from ml.evaluation.sed_metrics import event_counts_per_recording

    cls = "birds"

    def rows(spans: Sequence[tuple[float, float]]) -> list[dict]:
        return [{"onset": a, "offset": b, "class_id": cls, "event_label": cls} for a, b in spans]

    out = []
    for name, note, spans in cases:
        ref, est = {name: rows([reference])}, {name: rows(spans)}
        _, _, n_tp = event_counts_per_recording(ref, est, event_label_list=[cls])[name]
        tp, _, _ = intersection_counts(ref, est, [cls], {name: duration})[cls]
        out.append({"name": name, "note": note, "spans": [list(s) for s in spans],
                    "event_match": n_tp == 1, "covered": tp == 1})
    return out


# Ví dụ dựng tay cho bốn điều kiện thời gian (sự kiện a, sự kiện b), kèm câu hỏi mẫu.
PREDICATE_EXAMPLES = (
    ("before", "a kết thúc trước khi b bắt đầu", "kết thúc(a) ≤ bắt đầu(b)",
     "tiếng kính vỡ trước tiếng còi", (0.6, 3.6), (5.0, 9.2)),
    ("after", "a bắt đầu sau khi b kết thúc", "bắt đầu(a) ≥ kết thúc(b)",
     "tiếng còi sau tiếng kính vỡ", (6.0, 9.4), (0.6, 4.2)),
    ("overlaps", "a và b chồng nhau", "bắt đầu(a) < kết thúc(b) và bắt đầu(b) < kết thúc(a)",
     "tiếng nói chồng với tiếng máy", (0.8, 6.0), (4.0, 9.2)),
    ("within", "a nằm trọn trong b", "bắt đầu(a) ≥ bắt đầu(b) và kết thúc(a) ≤ kết thúc(b)",
     "tiếng chim trong lúc có tiếng công trường", (3.4, 6.4), (1.0, 9.2)),
)


def predicate_table(examples: Sequence[tuple] = PREDICATE_EXAMPLES) -> list[dict]:
    """Điều kiện nào đúng với từng ví dụ, theo đúng hàm Python của bộ truy hồi (dung sai 0)."""
    out = []
    for name, *_rest, span_a, span_b in examples:
        a = {"onset_s": span_a[0], "offset_s": span_a[1]}
        b = {"onset_s": span_b[0], "offset_s": span_b[1]}
        holds = sorted(p for p, pred in PREDICATES.items() if pred.holds(a, b, 0.0))
        if name not in holds:
            raise ValueError(f"ví dụ của '{name}' không thỏa chính điều kiện đó: {holds}")
        out.append({"name": name, "holds": holds})
    return out


# Ví dụ dựng tay: A–D thỏa bộ lọc của câu hỏi; E–K không thỏa.
SLOT_MATCHING = frozenset("ABCD")
SLOT_HYBRID = ("A", "B", "C", "D")
SLOT_VECTOR = ("B", "E", "A", "F", "G", "H", "C", "I", "J", "K")


def slot_rows(k: int = 10) -> list[tuple[str, list[str]]]:
    """Ba hàng ô kết quả; hàng bổ sung tính bằng hàm `backfill` của hệ thống."""
    return [("Kết hợp", list(SLOT_HYBRID)), ("Chỉ ngữ nghĩa", list(SLOT_VECTOR)),
            ("Bổ sung", backfill(SLOT_HYBRID, SLOT_VECTOR, k))]


def _value(cell: Any) -> float:
    return float(cell["value"]) if isinstance(cell, dict) else float(cell)


# Năm giai đoạn theo ngày tạo run (YYYYMMDD, cả hai đầu), mỗi giai đoạn chốt một thế hệ SED.
PHASES = (
    ("20260922", "20260925", "22–25/09", "SED v1", "SED v1"),
    ("20260926", "20260926", "26/09", "SED v2", "SED v2"),
    ("20260927", "20261002", "27/09–02/10", "chọn hệ mốc", "Hệ mốc"),
    ("20261008", "20261014", "08–14/10", "tối ưu SED", "Hệ cơ sở"),
    ("20261107", "20261110", "07–10/11", "LBR", "LBR chính"),
)
TRAINING_TASKS = frozenset({"sed_polyphonic", "classifier_datasec", "sed_lbr"})


def phase_runs(registry: Mapping[str, Any], phases: Sequence[tuple] = PHASES) -> list[dict]:
    """Số lần chạy mỗi giai đoạn, tách lần huấn luyện với phần còn lại; ngày lạc thì báo lỗi."""
    out = [{"label": p[2], "training": 0, "other": 0} for p in phases]
    for day, tasks in registry["per_day"].items():
        hits = [i for i, p in enumerate(phases) if p[0] <= day <= p[1]]
        if len(hits) != 1:
            raise ValueError(f"ngày {day} thuộc {len(hits)} giai đoạn")
        for task, n in tasks.items():
            out[hits[0]]["training" if task in TRAINING_TASKS else "other"] += int(n)
    total = sum(r["training"] + r["other"] for r in out)
    if total != registry["n_runs"]:
        raise ValueError(f"cộng được {total} lần chạy, sổ ghi {registry['n_runs']}")
    return out


def generations(s13_test: Mapping[str, Any], final: Mapping[str, Any]) -> list[dict]:
    """Năm thế hệ SED, điểm trên tập kiểm tra (139 bản ghi có nhãn): micro, KTC 95%, macro."""
    tests = {r["label"]: r for r in s13_test["results"]}
    rows = [{"name": name, "micro": tests[label]["micro"], "lower": tests[label]["micro_ci_lower"],
             "upper": tests[label]["micro_ci_upper"], "macro": tests[label]["macro"]}
            for label, name in (("a", "SED v1"), ("c", "SED v2"), ("f2", "Hệ mốc"))]
    sed = final["sed"]["rows"]
    for key, name in (("B0", "Hệ cơ sở"), ("lbrv2_f1", "LBR chính")):
        row = sed[key]
        rows.append({"name": name, "micro": _value(row["micro"]),
                     "lower": _value(row["micro_ci"]["lower"]),
                     "upper": _value(row["micro_ci"]["upper"]), "macro": _value(row["macro"])})
    return rows


CHAIN_SYSTEMS = (("Hệ cơ sở", "base", "B0", "B0"),
                 ("LBR chính", "lbr_main", "lbrv2_f1", "lbrv2"),
                 ("LBR ứng dụng", "lbr_app", "lbrv3_recall_first", "lbrv3"))


def coverage_chain(final: Mapping[str, Any]) -> list[dict]:
    """Bốn chỉ số của ba hệ trên tập kiểm tra, đọc thẳng từ bảng số cuối."""
    sed, rq3 = final["sed"]["rows"], final["rq3"]
    panels = [
        ("F1 theo sự kiện\n(micro)", 4, lambda s, r: _value(sed[s]["micro"])),
        ("Độ phủ\nsự kiện", 4, lambda s, r: _value(sed[s]["intersection_recall"])),
        ("nDCG@10\n(chế độ kết hợp)", 3,
         lambda s, r: _value(rq3[r]["ndcg10_gold"]["hybrid/en"]["estimate"])),
        ("Câu truy vấn trả lời\nđược (trên 97 câu)", 0,
         lambda s, r: _value(rq3[r]["answers_hybrid_en"]["answered"])),
    ]
    return [{"title": title, "decimals": decimals,
             "values": [read(sed_key, rq3_key) for _, _, sed_key, rq3_key in CHAIN_SYSTEMS]}
            for title, decimals, read in panels]


# ---------- hình ----------


def _audio(path: Path) -> tuple[np.ndarray, int]:
    import soundfile as sf

    audio, rate = sf.read(str(path), dtype="float32")
    return (audio.mean(axis=1) if audio.ndim > 1 else audio), rate


def _envelope(audio: np.ndarray, rate: int, step_s: float) -> tuple[np.ndarray, ...]:
    step = max(1, int(rate * step_s))
    blocks = audio[: len(audio) // step * step].reshape(-1, step)
    return np.arange(blocks.shape[0]) * step_s, blocks.min(axis=1), blocks.max(axis=1)


def _bare(ax, keep_bottom: bool = False) -> None:
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_visible(keep_bottom)
    ax.set_yticks([])


def fig_problem(wav: Path, events: Sequence[tuple[str, float, float]], path: Path) -> dict:
    import librosa

    audio, rate = _audio(wav)
    duration = len(audio) / rate
    classes = lane_order(events)
    fig, axes = cs.figure(8.6, nrows=3, sharex=True,
                          gridspec_kw={"height_ratios": [0.8, 1.2, 1.7]})
    times, low, high = _envelope(audio, rate, 0.025)
    axes[0].fill_between(times, low, high, color=cs.ACCENT, linewidth=0)
    _bare(axes[0])
    axes[0].set_title("Sóng âm", loc="left", color=cs.MUTED)
    mel = librosa.feature.melspectrogram(y=audio, sr=rate, n_fft=2048, hop_length=int(rate * 0.02),
                                         n_mels=64, fmax=8000)
    axes[1].imshow(librosa.power_to_db(mel, ref=np.max, top_db=70), origin="lower",
                   aspect="auto", cmap="magma", extent=[0, duration, 0, 64],
                   interpolation="nearest")
    _bare(axes[1])
    for upper in axes[:2]:
        upper.tick_params(axis="x", length=0)
    axes[1].set_title("Phổ log-mel: năng lượng theo thời gian (ngang) và dải tần đến 8 kHz (dọc)",
                      loc="left", color=cs.MUTED)
    ax = axes[2]
    for row, cls in enumerate(classes):
        ax.axhspan(row - 0.42, row + 0.42, color=LANE, linewidth=0, zorder=0)
        for event_cls, onset, offset in events:
            if event_cls == cls:
                ax.broken_barh([(onset, offset - onset)], (row - 0.3, 0.6), color=cs.ACCENT,
                               zorder=2)
    ax.set_yticks(range(len(classes)), [CLASS_VI.get(c, c) for c in classes])
    ax.set_ylim(len(classes) - 0.5, -0.5)
    ax.tick_params(axis="y", length=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.set_title("Sự kiện theo nhãn gốc: đầu ra hệ thống cần tạo", loc="left", color=cs.MUTED)
    ax.set_xlim(0, duration)
    ax.set_xlabel("Thời gian (giây)")
    cs.save(fig, path)
    return {"duration_s": round(duration, 2), "classes": classes, "n_events": len(events)}


COL_F1, COL_COVER = 18.4, 21.6  # cột kết luận của hình n02, theo đơn vị trục thời gian


def fig_metric_concept(verdicts: Sequence[dict], path: Path) -> None:
    ref_on, ref_off = METRIC_REFERENCE
    offset_tol = max(0.2, 0.2 * (ref_off - ref_on))
    fig, ax = cs.figure(6.4)
    labels = ["Nhãn gốc"] + [f"Dự đoán {v['name']}" for v in verdicts]
    ax.axvspan(ref_on - 0.2, ref_on + 0.2, color="#E8EEF5", zorder=0, linewidth=0)
    ax.axvspan(ref_off - offset_tol, ref_off + offset_tol, color="#F3F3F3", zorder=0,
               linewidth=0)
    ax.text(ref_on, -0.72, "dung sai đầu\n±0,2 s", ha="center", va="bottom", fontsize=8,
            color=cs.MUTED)
    ax.text(ref_off, -0.72, f"dung sai cuối ±{cs.vn(offset_tol, 1)} s\n(20% độ dài, ít nhất 0,2 s)",
            ha="center", va="bottom", fontsize=8, color=cs.MUTED)
    ax.broken_barh([(ref_on, ref_off - ref_on)], (-0.28, 0.56), color=cs.INK)
    for row, verdict in enumerate(verdicts, start=1):
        for onset, offset in verdict["spans"]:
            ax.broken_barh([(onset, offset - onset)], (row - 0.28, 0.56), color=cs.ACCENT)
        if not verdict["spans"]:
            ax.text(5.0, row, "(không có hộp nào)", ha="center", va="center", fontsize=8.5,
                    color=cs.MUTED)
        ax.text(10.5, row, verdict["note"], va="center", fontsize=8.5, color=cs.MUTED)
        ax.text(COL_F1, row, "khớp" if verdict["event_match"] else "không khớp", va="center",
                ha="center", fontsize=9.5, color=cs.INK)
        ax.text(COL_COVER, row, "được phủ" if verdict["covered"] else "bị bỏ sót", va="center",
                ha="center", fontsize=9.5, color=cs.INK)
    for column, title in ((COL_F1, "F1 theo\nsự kiện"), (COL_COVER, "Độ phủ\nsự kiện")):
        ax.text(column, -0.72, title, ha="center", va="bottom", fontsize=9, color=cs.INK)
    ax.set_yticks(range(len(labels)), labels)
    ax.set_ylim(len(labels) - 0.5, -1.35)
    ax.set_xlim(0, COL_COVER + 1.4)
    ax.set_xticks([0, 2, 4, 6, 8, 10])
    ax.set_xlabel("Thời gian (giây)")
    ax.xaxis.set_label_coords(5 / (COL_COVER + 1.4), -0.13)
    ax.spines["bottom"].set_bounds(0, 10)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)
    cs.save(fig, path)


def fig_duplicate_pair(datased: Path, datasec: Path, titles: tuple[str, str],
                       path: Path) -> dict:
    first, rate = _audio(datased)
    second, rate_second = _audio(datasec)
    if rate != rate_second or len(first) != len(second):
        raise ValueError("hai tệp khác tần số lấy mẫu hoặc độ dài")
    difference = first - second
    max_abs_diff = float(np.abs(difference).max())
    same_bytes = _sha256(datased) == _sha256(datasec)
    duration = len(first) / rate
    limit = float(np.abs(first).max()) * 1.08
    rows = ((titles[0], first), (titles[1], second), ("Hiệu hai sóng âm", difference))
    fig, axes = cs.figure(7.2, nrows=3, sharex=True)
    for ax, (title, signal) in zip(axes, rows, strict=True):
        times, low, high = _envelope(signal, rate, 0.02)
        if ax is axes[2]:
            ax.plot(times, high, color=cs.INK, linewidth=1.0)
            ax.plot(times, low, color=cs.INK, linewidth=1.0)
        else:
            ax.fill_between(times, low, high, color=cs.ACCENT, linewidth=0)
            ax.tick_params(axis="x", length=0)
        ax.set_ylim(-limit, limit)
        _bare(ax, keep_bottom=ax is axes[2])
        ax.set_title(title, loc="left", color=cs.MUTED)
    note = ("bằng 0 tại mọi mẫu; hai tệp trùng nhau từng byte" if same_bytes and max_abs_diff == 0
            else f"lệch lớn nhất {max_abs_diff:.6f}")
    axes[2].text(duration / 2, limit * 0.45, note, ha="center", va="bottom", fontsize=9,
                 color=cs.INK)
    axes[2].set_xlim(0, duration)
    axes[2].set_xlabel("Thời gian (giây)")
    cs.save(fig, path)
    return {"duration_s": round(duration, 3), "max_abs_diff": max_abs_diff,
            "same_sha256": same_bytes}


def fig_predicates(examples: Sequence[tuple], path: Path) -> None:
    fig, axes = cs.figure(8.4, nrows=2, ncols=2)
    for ax, (name, meaning, formula, question, span_a, span_b) in zip(
            axes.flat, examples, strict=True):
        for (onset, offset), y, color, letter in ((span_a, 1.15, cs.ACCENT, "a"),
                                                  (span_b, 0.25, LIGHT, "b")):
            ax.broken_barh([(onset, offset - onset)], (y - 0.32, 0.64), color=color)
            ax.text(onset + 0.2, y, letter, va="center", ha="left", fontsize=10,
                    color="white" if color == cs.ACCENT else cs.INK, fontweight="bold")
        ax.set_title(f"{name}: {meaning}", loc="left", fontsize=10, color=cs.INK)
        ax.text(0, -0.42, formula, fontsize=8.5, color=cs.INK, va="top")
        ax.text(0, -1.02, f"Ví dụ: {question}", fontsize=8.5, color=cs.MUTED, va="top",
                style="italic")
        ax.set_xlim(0, 10)
        ax.set_ylim(-1.6, 1.6)
        ax.axis("off")
    cs.save(fig, path)


def fig_backfill_slots(rows: Sequence[tuple[str, list[str]]], path: Path, k: int = 10) -> None:
    import matplotlib.patches as mpatches

    fig, ax = cs.figure(6.4)
    names = {"Kết hợp": "Kết hợp\n(lọc rồi xếp theo nghĩa)",
             "Chỉ ngữ nghĩa": "Chỉ ngữ nghĩa\n(không lọc)",
             "Bổ sung": "Bổ sung"}
    for slot in range(k):
        ax.text(slot + 0.5, -0.62, str(slot + 1), ha="center", va="center", fontsize=8.5,
                color=cs.MUTED)
    for row, (name, items) in enumerate(rows):
        ax.text(-0.25, row, names[name], ha="right", va="center", fontsize=9.5, color=cs.INK)
        for slot in range(k):
            item = items[slot] if slot < len(items) else None
            if item is None:
                face, edge, ink = "white", LIGHT, cs.INK
            elif item in SLOT_MATCHING:
                face, edge, ink = cs.ACCENT, cs.ACCENT, "white"
            else:
                face, edge, ink = "#D9D9D9", "#D9D9D9", cs.INK
            ax.add_patch(mpatches.Rectangle((slot + 0.08, row - 0.32), 0.84, 0.64,
                                            facecolor=face, edgecolor=edge, linewidth=0.8))
            if item is not None:
                ax.text(slot + 0.5, row, item, ha="center", va="center", fontsize=9.5,
                        color=ink)
    last = len(rows) - 1
    n_first = len(rows[0][1])
    for start, end, text in ((0, n_first, "tầng 1: thỏa bộ lọc, dùng làm bằng chứng"),
                             (n_first, k, "tầng 2: gần khớp, chỉ để gợi ý")):
        y = last + 0.52
        ax.plot([start + 0.1, start + 0.1, end - 0.1, end - 0.1], [y - 0.06, y, y, y - 0.06],
                color=cs.MUTED, linewidth=0.7)
        ax.text((start + end) / 2, y + 0.12, text, ha="center", va="top", fontsize=8.5,
                color=cs.MUTED)
    handles = [mpatches.Patch(facecolor=cs.ACCENT, label="thỏa bộ lọc"),
               mpatches.Patch(facecolor="#D9D9D9", label="không thỏa bộ lọc"),
               mpatches.Patch(facecolor="white", edgecolor=LIGHT, label="ô trống")]
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3,
              frameon=False, handlelength=1.2)
    ax.text(0, -0.62, "hạng", ha="right", va="center", fontsize=8.5, color=cs.MUTED)
    ax.set_xlim(-3.3, k)
    ax.set_ylim(last + 1.05, -0.95)
    ax.axis("off")
    cs.save(fig, path)


def fig_history(gens: Sequence[dict], runs: Sequence[dict], human: float, path: Path) -> None:
    fig, (top, low) = cs.figure(10.4, nrows=2, sharex=True,
                                gridspec_kw={"height_ratios": [1.7, 1]})
    x = np.arange(len(gens))
    micro = np.array([g["micro"] for g in gens])
    err = np.array([[g["micro"] - g["lower"] for g in gens],
                    [g["upper"] - g["micro"] for g in gens]])
    top.errorbar(x, micro, yerr=err, fmt="o", color=cs.INK, markersize=5, capsize=3,
                 elinewidth=0.8, label="micro, kèm KTC 95%")
    top.plot(x - 0.16, [g["macro"] for g in gens], "s", mfc="white", mec=cs.MUTED,
             markersize=5, linestyle="none", label="macro")
    top.axhline(human, color=cs.MUTED, linestyle="--", linewidth=0.8)
    top.text(x[0] - 0.4, human + 0.012, f"đồng thuận giữa hai lần gán nhãn (8 cặp bản ghi): "
             f"{cs.vn(human, 2)}", fontsize=8.5, color=cs.MUTED, va="bottom")
    for xi, g in zip(x, gens, strict=True):
        top.text(xi + 0.12, g["micro"], f"{g['name']}\n{cs.vn(g['micro'], 3)}", fontsize=8.5,
                 va="center", ha="left", color=cs.INK)
    top.set_ylim(0, 0.68)
    top.set_ylabel("F1 theo sự kiện\n(tập kiểm tra)")
    cs.comma_axis(top, "y", 1)
    top.legend(frameon=False, loc="lower right")
    top.tick_params(axis="x", length=0)
    cs.style(top)
    training = np.array([r["training"] for r in runs])
    other = np.array([r["other"] for r in runs])
    low.bar(x, training, width=0.5, color=cs.ACCENT, label="huấn luyện mô hình")
    low.bar(x, other, width=0.5, bottom=training, color=LIGHT, edgecolor="white", linewidth=0.8,
            label="suy luận lại, tổ hợp, dựng kho")
    for xi, total in zip(x, training + other, strict=True):
        low.text(xi, total + 2, str(int(total)), ha="center", va="bottom", fontsize=8.5,
                 color=cs.INK)
    low.set_ylim(0, max(training + other) * 1.4)
    low.set_ylabel("Số lần chạy")
    low.legend(frameon=False, loc="upper left", ncol=1)
    cs.style(low)
    low.set_xticks(x, [f"{p[2]}\n{p[3]}" for p in PHASES])
    low.tick_params(axis="x", length=0)
    top.set_xlim(-0.5, len(gens) - 0.1)
    cs.save(fig, path)


def fig_coverage_chain(panels: Sequence[dict], path: Path) -> None:
    fig, axes = cs.figure(5.8, ncols=len(panels))
    names = [s[0] for s in CHAIN_SYSTEMS]
    for index, (ax, panel) in enumerate(zip(axes, panels, strict=True)):
        values = panel["values"]
        top = max(values) * 1.5
        for row, (value, (_, entity, _, _)) in enumerate(zip(values, CHAIN_SYSTEMS, strict=True)):
            ax.barh(row, value, height=0.55, color=cs.ENTITY[entity][0])
            text = cs.vn(value, panel["decimals"]) if panel["decimals"] else str(int(value))
            ax.text(value + top * 0.03, row, text, va="center", fontsize=9, color=cs.INK)
        ax.set_xlim(0, top)
        ax.set_ylim(len(values) - 0.5, -0.5)
        ax.set_xticks([])
        ax.set_yticks(range(len(values)), names if index == 0 else [])
        ax.tick_params(axis="y", length=0)
        for side in ("top", "right", "bottom"):
            ax.spines[side].set_visible(False)
        ax.spines["left"].set_color(cs.GRID)
        ax.set_title(panel["title"], loc="left", fontsize=9)
    cs.save(fig, path)


# ---------- dựng ----------


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _csv_rows(path: Path) -> list[list[str]]:
    """Các dòng dữ liệu của một tệp CSV (bỏ dòng tiêu đề)."""
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.reader(handle))[1:]


def build(output: Path) -> dict[str, Any]:
    missing = [str(p) for p in SOURCES.values() if not p.exists()]
    if missing:
        raise SystemExit(f"thiếu tệp nguồn: {missing}")
    cs.apply()
    output.mkdir(parents=True, exist_ok=True)
    rows, split_rows, exclusion_rows = (_csv_rows(SOURCES[k])
                                        for k in ("annotations", "split", "exclusions"))
    data = {k: load(v) for k, v in SOURCES.items() if v.suffix == ".json"}
    s0009 = ground_truth(rows, "S-0009")
    verdicts = metric_verdicts()
    gens = generations(data["s13_test"], data["final"])
    runs = phase_runs(data["registry"])
    chain = coverage_chain(data["final"])
    human = float(data["calibration"]["human"]["micro_f1"])
    facts: dict[str, Any] = {
        "n01_s0009_problem.png": fig_problem(SOURCES["s0009"], s0009,
                                             output / "n01_s0009_problem.png") | {"events": s0009},
        "n02_metric_concept.png": {"verdicts": verdicts},
        "n03_duplicate_pair.png": fig_duplicate_pair(
            SOURCES["s0233"], SOURCES["sirens0046"],
            duplicate_titles(split_rows, exclusion_rows), output / "n03_duplicate_pair.png"),
        "n04_temporal_predicates.png": {"holds": predicate_table()},
        "n05_backfill_slots.png": {"rows": slot_rows()},
        "n06_project_history.png": {"generations": gens, "runs": runs, "human_micro_f1": human},
        "n07_coverage_chain.png": {"systems": [s[0] for s in CHAIN_SYSTEMS], "panels": chain},
    }
    fig_metric_concept(verdicts, output / "n02_metric_concept.png")
    fig_predicates(PREDICATE_EXAMPLES, output / "n04_temporal_predicates.png")
    fig_backfill_slots(slot_rows(), output / "n05_backfill_slots.png")
    fig_history(gens, runs, human, output / "n06_project_history.png")
    fig_coverage_chain(chain, output / "n07_coverage_chain.png")
    manifest = {
        "figures": facts,
        "illustrations": ["n02_metric_concept.png", "n04_temporal_predicates.png",
                          "n05_backfill_slots.png"],
        "sources": {p.relative_to(ROOT).as_posix(): _sha256(p) for p in SOURCES.values()},
        "style": "scripts/gon_chart_style.py",
        "git": git_state(ROOT),
    }
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False),
                                          encoding="utf-8")
    return manifest


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    manifest = build(args.output)
    print(f"Đã ghi {len(manifest['figures'])} hình vào {args.output}")


if __name__ == "__main__":
    main()

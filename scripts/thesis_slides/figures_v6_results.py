"""Hình kết quả cho phần 4 và 5 của bộ slide hội đồng v6, vẽ từ tệp kết quả đã lưu.

- `z16_per_class.png`: F1 theo sự kiện của từng lớp trên tập kiểm tra (139 bản ghi có nhãn),
  hệ cơ sở → LBR chính. Đọc `evaluation_phase_o_annotated.json` (hệ cơ sở) và
  `evaluation_phase_lbr_annotated.json` (LBR chính) của run tổ hợp hệ cơ sở; không chấm lại.
- `z17_questions.png`: ba câu hỏi nghiên cứu, mỗi câu một biểu đồ nhỏ: F1 nhánh B và C của SED v2
  (trung bình, khoảng nhỏ nhất – lớn nhất của ba lần huấn luyện), tỷ lệ suy diễn bối cảnh của mô
  tả tự do và có ràng buộc theo bốn hệ SED, nDCG@10 của ba chế độ truy hồi theo bốn kho. Cùng
  nguồn với `build_gon_charts.SOURCES` (rq1_v2, rq2, backfill).
- `z18_conclusion.png`: hai chỉ số trên tập kiểm tra của hệ cơ sở và LBR chính: F1 theo sự kiện
  tăng, độ phủ sự kiện không tăng. Số như `figures.CHAIN_PANELS` (Bảng 6.6, 6.11).

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures_v6
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from scripts.thesis_slides.figures import BLUE, CHAIN_PANELS, GRAY, GREEN, NAVY, RED, TEXT
from scripts.thesis_slides.figures_v5 import BG, LINE

ROOT = Path(__file__).resolve().parents[2]
M = ROOT / "docs/measurements"
B0_RUN = ROOT / "ml/runs/sed_ensemble_B0_final_test_20261014T085016Z"
SANS = {"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"]}
LIGHT = "#9AA6B5"

CLASS_VI = {
    "bells": "chuông", "birds": "chim", "cat_fights_and_moans": "mèo",
    "chicken_coop": "gà", "cicadas_and_crickets": "ve sầu, dế",
    "crows_seagulls_magpies": "quạ, hải âu", "dog_barkings_and_howlings": "chó sủa",
    "glass_breaking": "kính vỡ", "horn": "còi xe", "jet_aircrafts": "máy bay phản lực",
    "lawn_mower_brush_cutter_olive_shaker": "máy cắt cỏ", "music": "nhạc",
    "propeller_aircrafts": "máy bay cánh quạt", "sirens_and_alarms": "còi báo động",
    "thunder_fireworks_gunshot": "sấm, pháo, súng", "train": "tàu hỏa",
    "vacuum_cleaner_fan_hairdryer": "máy hút bụi, quạt", "vehicle_idling": "xe nổ máy",
    "vehicle_pass_by": "xe chạy qua", "voices": "giọng người", "workshop": "xưởng",
}
STORES = (("f2", "Hệ mốc"), ("B0", "Hệ cơ sở"), ("lbrv2", "LBR chính"),
          ("lbrv3", "LBR ứng dụng"))


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _vn(value: float, decimals: int) -> str:
    text = f"{abs(value):.{decimals}f}".replace(".", ",")
    return ("−" if value < 0 else "") + text


def _save(fig, path: Path) -> None:
    fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor=BG)
    plt.close(fig)


def _clean(ax) -> None:
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(LINE)
    ax.tick_params(axis="y", length=0)


# ---------------------------------------------------------------- F1 theo lớp


def _f1(evaluation: dict, class_id: str) -> float:
    """F1 của một lớp; lớp không có dự đoán nào (độ chính xác không xác định, độ phủ 0) tính 0."""
    cell = evaluation["event_based_f1_per_class"][class_id]
    if np.isnan(cell["f_measure"]):
        assert cell["recall"] == 0.0, class_id
        return 0.0
    return cell["f_measure"]


def per_class_rows() -> list[tuple[str, float, float]]:
    before = _load(B0_RUN / "evaluation_phase_o_annotated.json")
    after = _load(B0_RUN / "evaluation_phase_lbr_annotated.json")
    assert before["split"] == after["split"] == "test" and before["n_recordings"] == 139
    rows = [(c, _f1(before, c), _f1(after, c)) for c in after["event_based_f1_per_class"]]
    assert {c for c, _, _ in rows} == set(CLASS_VI)
    return sorted(rows, key=lambda r: (r[2], r[1]))


def per_class_figure(path: Path) -> None:
    """Hai cột lớp, mỗi lớp một thanh nối: chấm xám (hệ cơ sở) → chấm xanh lá (LBR chính)."""
    rows = per_class_rows()
    up = sum(b > a + 1e-9 for _, a, b in rows)
    down = sum(b < a - 1e-9 for _, a, b in rows)
    half = (len(rows) + 1) // 2
    columns = [rows[half:][::-1], rows[:half][::-1]]
    with plt.rc_context(SANS):
        fig, axes = plt.subplots(1, 2, figsize=(12.3, 4.6), facecolor=BG,
                                 gridspec_kw={"wspace": 0.55})
        for ax, col in zip(axes, columns, strict=True):
            ax.set_facecolor(BG)
            for y, (_cls, a, b) in enumerate(col):
                color = GREEN if b > a + 1e-9 else (RED if b < a - 1e-9 else GRAY)
                ax.plot([a, b], [y, y], color=color, lw=3.5, zorder=1, solid_capstyle="round")
                ax.scatter([a], [y], s=70, color=LIGHT, zorder=2)
                ax.scatter([b], [y], s=90, color=color, zorder=3)
            ax.set_yticks(range(len(col)), [CLASS_VI[c] for c, _, _ in col], fontsize=16)
            ax.set_ylim(len(col) - 0.5, -0.7)
            ax.set_xlim(-0.02, 0.75)
            ax.set_xticks([0, 0.25, 0.5, 0.75], ["0", "0,25", "0,5", "0,75"], fontsize=14)
            ax.grid(axis="x", color="#E6EBF1", lw=1)
            ax.set_axisbelow(True)
            _clean(ax)
        axes[0].set_xlabel("F1 theo sự kiện", fontsize=15, color=GRAY)
        axes[1].set_xlabel("F1 theo sự kiện", fontsize=15, color=GRAY)
        handles = [plt.Line2D([], [], marker="o", ls="", ms=9, color=c) for c in
                   (LIGHT, GREEN, RED, GRAY)]
        fig.subplots_adjust(top=0.78)
        fig.legend(handles, ["hệ cơ sở", "LBR chính: tăng", "LBR chính: giảm", "không đổi"],
                   loc="lower center", bbox_to_anchor=(0.5, 0.81), ncol=4, frameon=False,
                   fontsize=15)
        fig.text(0.5, 0.92, f"{up} lớp tăng · {down} lớp giảm · "
                 f"{len(rows) - up - down} lớp không đổi", ha="center", fontsize=19,
                 fontweight="bold", color=NAVY)
        _save(fig, path)


# ---------------------------------------------------------------- ba câu hỏi


def questions_data() -> dict:
    rq1 = _load(M / "rq1_v2_multiseed_20260929.json")["branches"]
    rq2 = _load(M / "rq2_llm_systems_20261110_test_annotated.json")["e2e"]
    rq3 = _load(M / "retrieval_backfill_test_20261124.json")["results"]
    return {
        "rq1": {b: rq1[b]["event_f1"] for b in ("B", "C")},
        "rq2": {s: (rq2["unconstrained"][s]["summary"]["context_term_rate"],
                    rq2["constrained"][s]["summary"]["context_term_rate"]) for s, _ in STORES},
        "rq3": {s: tuple(rq3[f"{s}/gold/en"]["summary"]["mean"][m]["ndcg@10"]
                         for m in ("vector_only", "hybrid", "backfill")) for s, _ in STORES},
    }


def _panel_title(ax, number: str, text: str) -> None:
    ax.set_title(f"Câu hỏi {number}\n{text}", fontsize=17, color=NAVY, fontweight="bold",
                 loc="left", pad=10, linespacing=1.3)


def questions_figure(path: Path) -> None:
    data = questions_data()
    with plt.rc_context(SANS):
        fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(12.3, 4.4), facecolor=BG,
                                         gridspec_kw={"width_ratios": [0.9, 1.15, 1.15],
                                                      "wspace": 0.32})
        for ax in (a1, a2, a3):
            ax.set_facecolor(BG)
            _clean(ax)
        # 1: SED v2, F1 micro tập kiểm tra, ba lần huấn luyện mỗi nhánh
        for x, (branch, color) in enumerate((("B", GRAY),
                                             ("C", BLUE))):
            s = data["rq1"][branch]
            a1.plot([x, x], [s["min"], s["max"]], color=color, lw=4, solid_capstyle="round")
            a1.scatter([x], [s["mean"]], s=160, color=color, zorder=3)
            a1.text(x, s["max"] + 0.002, _vn(s["mean"], 3), ha="center", va="bottom",
                    fontsize=15, color=TEXT, fontweight="bold")
        a1.set_xticks([0, 1], ["AudioSet", "+ DataSEC"], fontsize=13)
        a1.set_xlim(-0.7, 1.7)
        a1.set_ylim(0.1, 0.16)
        a1.set_yticks([0.1, 0.13, 0.16], ["0,10", "0,13", "0,16"], fontsize=13)
        a1.set_ylabel("F1 theo sự kiện", fontsize=14, color=GRAY)
        _panel_title(a1, "1", "học thêm DataSEC:\nchưa khác biệt")
        # 2: tỷ lệ suy diễn bối cảnh
        xs = np.arange(len(STORES))
        free = [data["rq2"][s][0] for s, _ in STORES]
        tied = [data["rq2"][s][1] for s, _ in STORES]
        a2.bar(xs - 0.2, free, 0.38, color=RED, label="mô tả tự do")
        a2.bar(xs + 0.2, [max(v, 0.004) for v in tied], 0.38, color=GREEN,
               label="có ràng buộc")
        for x, v in zip(xs, tied, strict=True):
            a2.text(x + 0.2, 0.012, _vn(v, 0), ha="center", va="bottom", fontsize=14,
                    color=GREEN, fontweight="bold")
        a2.set_xticks(xs, [name.replace(" ", "\n", 1) for _, name in STORES], fontsize=13)
        a2.set_ylim(0, 0.56)
        a2.set_yticks([0, 0.2, 0.4], ["0", "0,2", "0,4"], fontsize=13)
        a2.set_ylabel("tỷ lệ suy diễn bối cảnh", fontsize=14, color=GRAY)
        a2.legend(frameon=False, fontsize=13, loc="upper left", ncol=2, handlelength=1,
                  columnspacing=0.8, bbox_to_anchor=(-0.02, 1.03))
        _panel_title(a2, "2", "ràng buộc đưa suy diễn\nbối cảnh về 0")
        # 3: nDCG@10 theo chế độ
        colors = (LIGHT, NAVY, GREEN)
        names = ("chỉ ngữ nghĩa", "kết hợp", "bổ sung")
        for i, (color, name) in enumerate(zip(colors, names, strict=True)):
            a3.bar(xs + (i - 1) * 0.27, [data["rq3"][s][i] for s, _ in STORES], 0.26,
                   color=color, label=name)
        a3.set_xticks(xs, [name.replace(" ", "\n", 1) for _, name in STORES], fontsize=13)
        a3.set_ylim(0, 1.0)
        a3.set_yticks([0, 0.4, 0.8], ["0", "0,4", "0,8"], fontsize=13)
        a3.set_ylabel("nDCG@10", fontsize=14, color=GRAY)
        a3.legend(frameon=False, fontsize=12.5, loc="upper left", ncol=3, handlelength=0.8,
                  columnspacing=0.6, handletextpad=0.4, bbox_to_anchor=(-0.04, 1.03))
        _panel_title(a3, "3", "bổ sung cao nhất\nở cả bốn kho")
        _save(fig, path)


# ---------------------------------------------------------------- kết luận


def conclusion_figure(path: Path) -> None:
    """Hai cặp cột: F1 theo sự kiện tăng rõ, độ phủ sự kiện gần như đứng yên."""
    panels = {name: values[:2] for name, values, _ in CHAIN_PANELS[:2]}
    titles = {"F1 theo sự kiện, micro": "F1 theo sự kiện: tăng",
              "Độ phủ sự kiện": "Độ phủ sự kiện: không tăng"}
    with plt.rc_context(SANS):
        fig, axes = plt.subplots(1, 2, figsize=(6.4, 4.3), facecolor=BG,
                                 gridspec_kw={"wspace": 0.35})
        for ax, (name, (before, after)) in zip(axes, panels.items(), strict=True):
            ax.set_facecolor(BG)
            ax.bar([0, 1], [before, after], 0.62, color=[LIGHT, GREEN if after > before
                                                          else BLUE])
            for x, v in ((0, before), (1, after)):
                ax.text(x, v + 0.015, _vn(v, 4), ha="center", va="bottom", fontsize=16,
                        fontweight="bold", color=TEXT)
            ax.set_xticks([0, 1], ["hệ cơ sở", "LBR\nchính"], fontsize=15)
            ax.set_ylim(0, 0.66)
            ax.set_yticks([])
            ax.spines["left"].set_visible(False)
            _clean(ax)
            ax.set_title(titles[name], fontsize=17, fontweight="bold", loc="left",
                         color=GREEN if after > before else NAVY, pad=10)
        _save(fig, path)


def result_figures(out: Path) -> None:
    per_class_figure(out / "z16_per_class.png")
    questions_figure(out / "z17_questions.png")
    conclusion_figure(out / "z18_conclusion.png")

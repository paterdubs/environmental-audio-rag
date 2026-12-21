"""Hai hình đơn giản cho bộ hội đồng v6 (sau góp ý 21/12: bớt khối lượng, nhấn mức cải thiện).

- `y18_lbr_idea.png`: sơ đồ dựng tay cho slide ý tưởng LBR, thay hình bốn bước trên dữ liệu thật
  (người dùng thấy khó hiểu). Trên cùng là vị trí của LBR: sau mô hình SED, mô hình giữ nguyên.
  Bên dưới hai việc LBR làm, mỗi việc một cặp trước/sau: sửa biên hộp lệch, và chấm lại hộp bị bỏ
  vì điểm dưới ngưỡng 0,9. Không có số đo nào trên hình ngoài ngưỡng 0,9 (mục 4.5 bản v3).
- `z19_lbr_gain.png`: F1 theo sự kiện micro và macro trên tập kiểm tra (139 bản ghi), hệ cơ sở và
  LBR chính, ghi mức tăng tương đối trên mỗi cặp cột. Số đọc từ hai tệp đánh giá đã lưu; mức tăng
  tính bằng `derived.relative_gain` trên số làm tròn bốn chữ số như báo cáo ghi.

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures_v6
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

from scripts.thesis_slides import derived
from scripts.thesis_slides.figures import GRAY, GREEN, NAVY, RED, TEXT
from scripts.thesis_slides.figures_v5 import BG, LINE

ROOT = Path(__file__).resolve().parents[2]
B0_RUN = ROOT / "ml/runs/sed_ensemble_B0_final_test_20261014T085016Z"
EVALUATIONS = {"Hệ cơ sở": B0_RUN / "evaluation_phase_o_annotated.json",
               "LBR chính": B0_RUN / "evaluation_phase_lbr_annotated.json"}
SANS = {"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"]}
TRUTH = "#C8D0DA"
LIGHT = "#9AA6B5"


def _save(fig, path: Path) -> None:
    fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor=BG)
    plt.close(fig)


def _vn(value: float, decimals: int = 4) -> str:
    return f"{value:.{decimals}f}".replace(".", ",")


# ---------------------------------------------------------------- sơ đồ ý tưởng LBR


def _pill(ax, x: float, y: float, w: float, h: float, text: str, *, color: str,
          fill: str = BG, ink: str | None = None, size: int = 18, weight: str = "bold") -> None:
    ax.add_patch(FancyBboxPatch((x, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.18",
                                facecolor=fill, edgecolor=color, linewidth=2.2))
    ax.text(x + w / 2, y, text, ha="center", va="center", fontsize=size, color=ink or color,
            fontweight=weight, linespacing=1.15)


def _arrow(ax, start, end, color: str = GRAY) -> None:
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=22, lw=2.2,
                                 color=color))


def _bar(ax, x0: float, x1: float, y: float, *, face: str, edge: str, style: str = "-",
         h: float = 0.5) -> None:
    ax.add_patch(Rectangle((x0, y - h / 2), x1 - x0, h, facecolor=face, edgecolor=edge,
                           linewidth=2.4, linestyle=style))


def _panel(ax, x: float, title: str, rows: list[tuple[str, tuple[float, float], str, str, str]],
           truth: tuple[float, float]) -> None:
    """Một việc của LBR: tiêu đề, làn nhãn thật, làn trước và làn sau (mỗi làn có lời ghi)."""
    ax.text(x, 4.05, title, fontsize=22, fontweight="bold", color=NAVY, va="center")
    lanes = [("Nhãn thật", truth, TRUTH, TRUTH, "-"), *[row[:5] for row in rows]]
    for index, (label, span, face, edge, style) in enumerate(lanes):
        y = 3.25 - index * 1.05
        ax.text(x, y, label, fontsize=17, color=TEXT, va="center")
        ax.plot([x + 1.65, x + 5.6], [y, y], color=LINE, lw=1.2, zorder=0)
        _bar(ax, x + 1.65 + span[0], x + 1.65 + span[1], y, face=face, edge=edge, style=style)
    for index, (*_, note) in enumerate(rows, start=1):
        y = 3.25 - index * 1.05 - 0.45
        color = RED if index == 1 else GREEN
        ax.text(x + 1.65, y, note, fontsize=16, color=color, va="center", fontweight="bold",
                zorder=3, bbox={"facecolor": BG, "edgecolor": "none", "pad": 1.5})
    for edge_x in truth:
        ax.plot([x + 1.65 + edge_x] * 2, [3.55, 0.75], color=GRAY, lw=1.2, ls=(0, (3, 3)),
                zorder=0)


def idea_figure(path: Path) -> None:
    with plt.rc_context(SANS):
        fig, ax = plt.subplots(figsize=(12.4, 5.6), facecolor=BG)
        ax.set_xlim(0, 12.6)
        ax.set_ylim(0.15, 5.55)
        ax.axis("off")
        # Vị trí của LBR trong luồng: sau mô hình, mô hình giữ nguyên.
        _pill(ax, 0.6, 5.05, 3.0, 0.8, "Mô hình SED\n(giữ nguyên)", color=GRAY, ink=TEXT,
              size=17, weight="normal")
        _pill(ax, 4.75, 5.05, 3.1, 0.8, "LBR", color=GREEN, fill="#E6F4EC", size=24)
        _pill(ax, 9.0, 5.05, 3.0, 0.8, "Dòng thời gian\nđúng hơn", color=NAVY, size=17,
              weight="normal")
        _arrow(ax, (3.65, 5.05), (4.7, 5.05))
        _arrow(ax, (7.9, 5.05), (8.95, 5.05))
        ax.plot([6.3, 6.3], [0.3, 4.35], color=LINE, lw=1.5)
        _panel(ax, 0.1, "1 · Sửa biên hộp", [
            ("Trước", (0.2, 3.85), "#FDECEA", RED, "-", "Mở sớm, đóng muộn → tính sai"),
            ("Sau LBR", (0.95, 3.1), "#E6F4EC", GREEN, "-", "Dời biên vào đúng chỗ → đúng"),
        ], truth=(1.0, 3.05))
        _panel(ax, 6.65, "2 · Chấm lại hộp", [
            ("Trước", (0.6, 3.4), BG, RED, (0, (4, 3)), "Dưới ngưỡng 0,9 → bị bỏ"),
            ("Sau LBR", (0.6, 3.4), "#E6F4EC", GREEN, "-", "Chấm lại → giữ hộp đúng"),
        ], truth=(0.6, 3.4))
        _save(fig, path)


# ---------------------------------------------------------------- mức tăng trên tập kiểm tra


def test_scores() -> dict[str, tuple[float, float]]:
    """(F1 micro, F1 macro) trên 139 bản ghi kiểm tra cho hệ cơ sở và LBR chính."""
    scores = {}
    for name, path in EVALUATIONS.items():
        data = json.loads(path.read_text(encoding="utf-8"))
        scores[name] = (data["event_based_f1"]["f_measure"],
                        data["event_based_f1_macro"]["f_measure"])
    return scores


def gain_figure(path: Path) -> None:
    scores = test_scores()
    before, after = scores["Hệ cơ sở"], scores["LBR chính"]
    with plt.rc_context(SANS):
        fig, ax = plt.subplots(figsize=(7.0, 4.7), facecolor=BG)
        ax.set_facecolor(BG)
        for group, (label, old, new) in enumerate((("F1 micro", before[0], after[0]),
                                                   ("F1 macro", before[1], after[1]))):
            gain = derived.relative_gain(_vn(old), _vn(new))
            x0 = group * 2.6
            ax.bar([x0, x0 + 1.0], [old, new], 0.82, color=[LIGHT, GREEN])
            for x, value in ((x0, old), (x0 + 1.0, new)):
                ax.text(x, value + 0.008, _vn(value), ha="center", va="bottom", fontsize=17,
                        fontweight="bold", color=TEXT)
            ax.text(x0 + 0.5, new + 0.075, f"+{gain}%", ha="center", va="bottom", fontsize=30,
                    fontweight="bold", color=GREEN)
            for x, name in ((x0, "hệ cơ sở"), (x0 + 1.0, "LBR chính")):
                ax.text(x, -0.012, name, ha="center", va="top", fontsize=16, color=TEXT,
                        clip_on=False)
            ax.text(x0 + 0.5, -0.062, label, ha="center", va="top", fontsize=19,
                    fontweight="bold", color=NAVY, clip_on=False)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlim(-0.6, 4.2)
        ax.set_ylim(0, 0.44)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(LINE)
        _save(fig, path)


def simple_figures(out: Path) -> None:
    idea_figure(out / "y18_lbr_idea.png")
    gain_figure(out / "z19_lbr_gain.png")


__all__ = ["gain_figure", "idea_figure", "simple_figures", "test_scores"]

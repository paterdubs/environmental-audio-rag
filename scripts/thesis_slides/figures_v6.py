"""Hình mới cho bộ slide hội đồng v6 (15 phút, mạch: bài toán → luồng → LBR → kết quả → kết luận).

Cùng kiểu với bộ v5 (nền trắng, Arial, ít chữ); chữ to hơn vì hình đặt nhỏ hơn trên slide.

- `y10_flow.png`: luồng ba bước của hệ thống (phát hiện, sinh mô tả, hỏi đáp), LBR là ô xanh lá
  nằm ngay sau bước phát hiện; dưới mỗi bước là câu hỏi nghiên cứu và độ đo của nó. Sơ đồ dựng tay
  theo Hình tổng quan và mục 4.8 của bản v3.
- `z14a_oof_models.png`, `z14b_oof_lbr.png`: hình c02 của bản gọn (hiệu F1 ngoài mẫu so với hệ cơ
  sở, 564 bản ghi) tách hai lần: chỉ bảy hướng đổi mô hình, rồi thêm ba cấu hình LBR. Cùng trục x
  để thấy LBR nằm hẳn bên phải. Cùng dữ liệu với `build_gon_charts.oof_deltas`.
- `z15_fn_breakdown.png`: hình r05 của bản gọn vẽ lại gọn hơn: các loại bỏ sót của hệ cơ sở (trái)
  và xác suất lớn nhất trong 1.477 sự kiện không có hộp cùng lớp (phải), cột ≥ 0,9 tô đỏ. Cùng
  tệp đo `lbr_diagnosis_20261109.json`.
- Bìa, lộ trình và bài toán (`y15`–`y17`): `figures_v6_story`.
- LBR qua ví dụ thật trên dự đoán ngoài mẫu (`y11`–`y13`): `figures_v6_lbr`.
- Kết quả trực quan (`z16` F1 theo lớp, `z17` ba câu hỏi, `z18` kết luận): `figures_v6_results`.
- Sơ đồ ý tưởng LBR (`y18`) và mức tăng phần trăm trên tập kiểm tra (`z19`): `figures_v6_simple`.

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures_v6
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

from scripts.thesis_slides import (
    figures_v6_lbr,
    figures_v6_results,
    figures_v6_simple,
    figures_v6_story,
)
from scripts.thesis_slides.figures import BLUE, GRAY, GREEN, NAVY, OUT, RED, TEXT
from scripts.thesis_slides.figures_v5 import BG, LINE

ROOT = Path(__file__).resolve().parents[2]
DIAGNOSIS = ROOT / "docs/measurements/lbr_diagnosis_20261109.json"
SANS = {"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"]}
X_LIMITS = (-0.06, 0.13)

# Tên ngắn cho slide; thứ tự và nhãn gốc theo `build_gon_charts.OOF_CANDIDATES`.
SHORT_NAMES = {
    "Frame-MobileNet + transformer": "Thêm transformer",
    "Frame-MobileNet + transformer, chưng cất": "Transformer, chưng cất",
    "Tổ hợp hệ cơ sở + transformer": "Tổ hợp + transformer",
    "BEATs huấn luyện tiếp": "BEATs huấn luyện tiếp",
    "Tổ hợp hệ cơ sở + BEATs": "Tổ hợp + BEATs",
    "Tổ hợp 3 lần huấn luyện hệ cơ sở": "Tổ hợp 3 lần huấn luyện",
    "Tăng cường âm lượng và dải tần": "Tăng cường dữ liệu",
    "LBR bản 1 (chỉ tinh chỉnh biên)": "LBR: chỉ sửa biên",
    "LBR ứng dụng": "LBR ứng dụng",
    "LBR chính": "LBR chính",
}
# Nhóm loại bỏ sót cho slide: gộp ba kiểu lệch biên, giữ thứ tự từ trên xuống.
FN_GROUPS = [
    ("Không có hộp cùng lớp", ("miss_nothing", "miss_other_class_overlap"), RED),
    ("Có hộp nhưng lệch biên", ("bnd_onset", "bnd_offset", "bnd_both"), BLUE),
    ("Bị gộp hoặc cắt vụn", ("merged", "fragmented"), GRAY),
]


def _save(fig, path: Path) -> None:
    fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor=BG)
    plt.close(fig)


def _vn(value: float, decimals: int = 4, sign: bool = True) -> str:
    text = f"{abs(value):.{decimals}f}".replace(".", ",")
    if value < 0:
        return "−" + text
    return ("+" + text) if sign else text


def _box(ax, x, y, w, h, text, *, color, fill=BG, ink=None, size=19, weight="normal") -> None:
    ax.add_patch(FancyBboxPatch((x, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.12",
                                facecolor=fill, edgecolor=color, linewidth=2.0))
    ax.text(x + w / 2, y, text, ha="center", va="center", fontsize=size, color=ink or color,
            fontweight=weight, linespacing=1.2)


def _link(ax, start, end) -> None:
    ax.annotate("", xy=end, xytext=start,
                arrowprops={"arrowstyle": "-|>", "color": GRAY, "lw": 2.0, "mutation_scale": 20,
                            "shrinkA": 0, "shrinkB": 0})


def _under(ax, x, y, head, sub, color) -> None:
    """Hai dòng dưới một ô: câu hỏi nghiên cứu (đậm, màu) và độ đo (xám)."""
    ax.text(x, y, head, ha="center", va="top", fontsize=21, fontweight="bold", color=color)
    ax.text(x, y - 0.42, sub, ha="center", va="top", fontsize=20, color=TEXT)


def flow_figure(path: Path) -> None:
    """Bản ghi → SED → LBR → dòng thời gian → (mô tả | hỏi đáp). Chữ 20–22 pt trên khổ 15 in,
    nên khi đặt rộng hết slide (khoảng 12 in) chữ còn khoảng 17 pt."""
    w, h, gap = 2.2, 1.12, 0.55
    with plt.rc_context(SANS):
        fig = plt.figure(figsize=(15.2, 3.35), facecolor=BG)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 15.2)
        ax.set_ylim(-1.72, 1.63)
        ax.axis("off")
        main = [
            ("Bản ghi\nâm thanh", TEXT, None),
            ("Phát hiện\n(SED)", NAVY, ("Câu hỏi 1", "F1 theo sự kiện", NAVY)),
            ("LBR\nsửa biên,\nchấm lại", GREEN, ("Điểm mới", "F1 theo sự kiện", GREEN)),
            ("Dòng thời\ngian sự kiện", BLUE, None),
        ]
        x = 0.05
        for index, (label, color, under) in enumerate(main):
            width = 1.75 if index == 0 else w
            is_lbr = color == GREEN
            _box(ax, x, 0, width, h, label, color=color, fill=GREEN if is_lbr else BG,
                 ink=BG if is_lbr else color, weight="bold" if is_lbr else "normal", size=22)
            if under:
                _under(ax, x + width / 2, -h / 2 - 0.12, *under)
            if index:
                _link(ax, (x - gap + 0.04, 0), (x - 0.04, 0))
            x += width + gap
        fork_x, store_right, fork_w = x + 0.15, x - gap, 2.45
        branches = [
            (1.0, "Sinh mô tả", ("Câu hỏi 2", "ảo giác · bỏ sót", NAVY)),
            (-1.0, "Hỏi đáp", ("Câu hỏi 3", "nDCG@10", NAVY)),
        ]
        for y, label, under in branches:
            _box(ax, fork_x, y, fork_w, 0.95, label, color=NAVY, size=22)
            _link(ax, (store_right + 0.04, 0.15 if y > 0 else -0.15), (fork_x - 0.04, y))
            under_x = fork_x + fork_w + 0.2
            ax.text(under_x, y + 0.2, under[0], ha="left", va="center", fontsize=21,
                    fontweight="bold", color=under[2])
            ax.text(under_x, y - 0.24, under[1], ha="left", va="center", fontsize=20,
                    color=TEXT)
        _save(fig, path)


def oof_rows() -> list[dict]:
    from scripts import build_gon_charts as gon

    keys = ("oof_o1", "oof_o2", "oof_p1", "oof_p4", "lbr_selection", "lbr_application")
    rows = gon.oof_deltas({key: gon.load(gon.SOURCES[key]) for key in keys})
    return [{**row, "label": SHORT_NAMES[row["label"]]} for row in rows]


def _forest(path: Path, rows: list[dict], *, height: float) -> None:
    """Chữ 20–22 pt trên khổ 10 in; trên slide hình rộng khoảng 7,7 in nên chữ còn khoảng 16 pt."""
    with plt.rc_context({**SANS, "font.size": 20}):
        fig, ax = plt.subplots(figsize=(10.0, height), facecolor=BG)
        for i, row in enumerate(rows):
            lbr = row["group"] == "lbr"
            color = GREEN if lbr else GRAY
            ax.plot([row["lower"], row["upper"]], [i, i], color=color, linewidth=4,
                    solid_capstyle="butt")
            ax.plot(row["estimate"], i, "o" if lbr else "s", color=color, markersize=15)
            ax.text(1.03, i, _vn(row["estimate"]), transform=ax.get_yaxis_transform(),
                    va="center", fontsize=20, color=GREEN if lbr else TEXT,
                    fontweight="bold" if lbr else "normal")
        ax.axvline(0, color=TEXT, linewidth=1.6)
        ax.text(0, -0.8, "hệ cơ sở", ha="center", va="bottom", fontsize=19, color=TEXT)
        ax.set_ylim(len(rows) - 0.5, -0.95)
        ax.set_xlim(*X_LIMITS)
        ax.set_yticks(range(len(rows)), [r["label"] for r in rows], fontsize=22)
        ax.set_xticks([-0.05, 0, 0.05, 0.1], ["−0,05", "0", "+0,05", "+0,10"], fontsize=19)
        ax.set_xlabel("Hiệu F1 so với hệ cơ sở", fontsize=20)
        ax.grid(axis="x", color=LINE, linewidth=0.9)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(LINE)
        _save(fig, path)


def oof_figures(out: Path) -> None:
    rows = oof_rows()
    models = [row for row in rows if row["group"] != "lbr"]
    _forest(out / "z14a_oof_models.png", models, height=5.0)
    _forest(out / "z14b_oof_lbr.png", rows, height=6.4)


def fn_breakdown_figure(path: Path, diagnosis: Path = DIAGNOSIS) -> None:
    """Chữ 20–26 pt trên khổ 11,5 in; trên slide hình rộng khoảng 8,5 in."""
    breakdown = json.loads(diagnosis.read_text(encoding="utf-8"))["breakdown"]
    kinds, hist = breakdown["fn_kinds"], breakdown["missed_pmax_histogram"]
    groups = [(label, sum(kinds[k] for k in keys), color) for label, keys, color in FN_GROUPS]
    edges, counts = hist["bins"], hist["counts"]
    with plt.rc_context({**SANS, "font.size": 20}):
        fig, (left, right) = plt.subplots(1, 2, figsize=(11.5, 4.3), facecolor=BG,
                                          gridspec_kw={"width_ratios": [1.1, 1], "wspace": 0.12})
        for i, (_label, value, color) in enumerate(groups):
            left.barh(i, value, color=color, height=0.62)
            left.text(value + 30, i, f"{value:,}".replace(",", "."), va="center", fontsize=23,
                      fontweight="bold", color=color)
        left.set_yticks(range(len(groups)), [g[0] for g in groups], fontsize=21)
        left.set_ylim(len(groups) - 0.5, -0.5)
        left.set_xlim(0, max(g[1] for g in groups) * 1.4)
        left.set_xticks([])
        left.set_title(f"{sum(kinds.values()):,} sự kiện bị bỏ sót".replace(",", "."),
                       fontsize=22, fontweight="bold", color=NAVY, loc="left", pad=16)
        labels = [f"{edges[i]:.1f}–{min(edges[i + 1], 1.0):.1f}".replace(".", ",")
                  for i in range(len(counts))]
        colors = [RED if edges[i] >= 0.9 else LINE for i in range(len(counts))]
        right.bar(range(len(counts)), counts, color=colors, width=0.74)
        top = counts.index(max(counts))
        right.text(top, counts[top] + 20, str(counts[top]), ha="center", va="bottom",
                   fontsize=26, fontweight="bold", color=RED)
        right.set_xticks(range(len(counts)), labels, fontsize=17, rotation=40, ha="right",
                         rotation_mode="anchor")
        right.set_yticks([])
        right.set_ylim(0, max(counts) * 1.2)
        right.set_xlabel("Xác suất lớn nhất của mô hình", fontsize=20)
        right.set_title(f"{sum(counts):,} không có hộp cùng lớp".replace(",", "."),
                        fontsize=22, fontweight="bold", color=NAVY, loc="left", pad=16)
        for ax in (left, right):
            for side in ("top", "right", "left"):
                ax.spines[side].set_visible(False)
            ax.spines["bottom"].set_color(LINE)
            ax.tick_params(axis="y", length=0)
        left.spines["bottom"].set_visible(False)
        _save(fig, path)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    flow_figure(OUT / "y10_flow.png")
    oof_figures(OUT)
    fn_breakdown_figure(OUT / "z15_fn_breakdown.png")
    figures_v6_story.story_figures(OUT)
    figures_v6_lbr.lbr_figures(OUT)
    figures_v6_results.result_figures(OUT)
    figures_v6_simple.simple_figures(OUT)
    print(f"Đã ghi hình v6 vào {OUT}")


if __name__ == "__main__":
    main()

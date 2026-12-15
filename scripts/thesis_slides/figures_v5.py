"""Hình cho bộ slide hội đồng v5 (nền trắng, nét đơn giản, ít chữ).

- `y01_sed_pipeline.png`: minh họa dựng tay bốn bước của SED: sóng âm → log-mel → xác suất theo
  khung so với ngưỡng → sự kiện có lúc bắt đầu và kết thúc.
- `y02_transfer.png`: ba nhánh khởi tạo A, B, C của Câu hỏi 1 (Chương 2 và 4 của bản gọn).
- `y03_rag_grammar.png`: hai kỹ thuật của phần ngôn ngữ: RAG lọc trước rồi xếp theo vector, và
  giải mã có ràng buộc bằng ngữ pháp sinh từ danh sách sự kiện.
- `y07_lbr_mechanism.png`, `y08_duplicate_pair.png`: hình x07, x08 của v3 vẽ lại trên nền trắng.
- `y09_contribution_map.png`: sơ đồ đóng góp (slide 8.1). Hàng là bốn mức (nhóm đề xuất, phát
  triển thêm, nhóm tìm ra, dùng lại), cột là năm khâu của hệ thống; nội dung theo bảng sáu đóng
  góp của Chương 1 và phần văn liệu Chương 2 bản gọn. Màu trùng nhãn mức trên slide
  (`plain.LEVELS`).
- `z10_backfill_paired.png`, `z12_rq1_seeds.png`, `z13_rq2_errors.png`: biểu đồ c10, c12, c13 của
  bản gọn vẽ lại bằng phông không chân (Arial) cho đồng bộ với slide; cùng hàm vẽ và cùng tệp đo
  của `scripts.build_gon_charts`, chỉ đổi phông.

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures_v5
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

from scripts.thesis_slides import schematics
from scripts.thesis_slides.figures import BLUE, GRAY, GREEN, NAVY, OUT, RED, TEXT

BG = "white"
LINE = "#C3CBD6"
PALE_BLUE = "#D6E4F2"


def _bare(ax) -> None:
    ax.set_facecolor(BG)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(LINE)
    ax.set_yticks([])
    ax.set_xticks([])


def _save(fig, path: Path) -> None:
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def sed_pipeline_figure(path: Path) -> None:
    """Bốn ô nối bằng mũi tên; mọi tín hiệu là dựng tay, không phải dữ liệu."""
    rng = np.random.default_rng(7)
    t = np.linspace(0, 20, 2000)
    event = (t > 6) & (t < 14)
    wave = rng.normal(0, 0.12, t.size) + event * rng.normal(0, 0.55, t.size)
    spec = rng.random((24, 200)) * 0.35
    spec[6:15, 60:140] += 0.65
    prob = 0.9 / (1 + np.exp(-(t - 6.6) * 2.0)) * (1 - 1 / (1 + np.exp(-(t - 13.6) * 2.0)))
    threshold = 0.5

    fig, axes = plt.subplots(1, 4, figsize=(15, 3.1), facecolor=BG,
                             gridspec_kw={"wspace": 0.42})
    titles = ["Sóng âm", "Phổ log-mel", "Xác suất theo khung", "Sự kiện"]
    for ax, title in zip(axes, titles, strict=True):
        _bare(ax)
        ax.set_title(title, fontsize=19, fontweight="bold", color=NAVY, pad=12)
    axes[0].plot(t, wave, color=NAVY, linewidth=0.6)
    axes[1].imshow(spec, aspect="auto", origin="lower", cmap="Blues")
    axes[1].spines["bottom"].set_visible(False)
    axes[2].plot(t, prob, color=BLUE, linewidth=2.4)
    axes[2].fill_between(t, threshold, prob, where=prob > threshold, color=PALE_BLUE)
    axes[2].axhline(threshold, color=RED, linestyle="--", linewidth=1.6)
    axes[2].text(0.2, threshold + 0.06, "ngưỡng", color=RED, fontsize=15, ha="left")
    axes[2].set_ylim(0, 1.05)
    onset, offset = t[prob > threshold][[0, -1]]
    axes[3].broken_barh([(onset, offset - onset)], (0.4, 0.2), color=GREEN)
    for x, label, align in ((onset, "bắt đầu", "right"), (offset, "kết thúc", "left")):
        axes[3].plot([x, x], [0.3, 0.4], color=GRAY, linewidth=1.4)
        axes[3].text(x, 0.24, label, ha=align, va="top", fontsize=15, color=TEXT)
    axes[3].set_xlim(0, 20)
    axes[3].set_ylim(0, 1)
    for left in axes[:-1]:
        box = left.get_position()
        fig.text(box.x1 + 0.016, box.y0 + box.height / 2, "→", fontsize=30, color=GRAY,
                 ha="center", va="center")
    _save(fig, path)


def _node(ax, x, y, w, text, *, color=NAVY, h=0.62, size=17, fill=BG) -> None:
    ax.add_patch(FancyBboxPatch((x, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.1",
                                facecolor=fill, edgecolor=color, linewidth=1.8))
    ax.text(x + w / 2, y, text, ha="center", va="center", fontsize=size, color=color)


def _arrow(ax, x0, x1, y) -> None:
    ax.annotate("", xy=(x1, y), xytext=(x0, y),
                arrowprops={"arrowstyle": "-|>", "color": GRAY, "lw": 1.8,
                            "mutation_scale": 18})


def _chain(ax, y, nodes, *, x=1.6, w=2.6, gap=0.7) -> None:
    for index, (label, color) in enumerate(nodes):
        left = x + index * (w + gap)
        _node(ax, left, y, w, label, color=color)
        if index:
            _arrow(ax, left - gap + 0.06, left - 0.06, y)


def transfer_figure(path: Path) -> None:
    """Ba nhánh: A học từ đầu, B từ AudioSet, C thêm DataSEC ở giữa; Câu hỏi 1 so C với B."""
    fig, ax = plt.subplots(figsize=(11.5, 3.6), facecolor=BG)
    ax.set_facecolor(BG)
    rows = [
        ("A", [("Ngẫu nhiên", GRAY), ("DataSED", NAVY)]),
        ("B", [("AudioSet", BLUE), ("DataSED", NAVY)]),
        ("C", [("AudioSet", BLUE), ("DataSEC", GREEN), ("DataSED", NAVY)]),
    ]
    for index, (name, nodes) in enumerate(rows):
        y = 2.4 - index * 1.05
        ax.text(0.9, y, f"Nhánh {name}", ha="right", va="center", fontsize=18,
                fontweight="bold", color=TEXT)
        _chain(ax, y, nodes)
    ax.annotate("", xy=(11.95, 0.3), xytext=(11.95, 1.4),
                arrowprops={"arrowstyle": "<->", "color": RED, "lw": 1.8})
    ax.text(12.15, 0.85, "Câu hỏi 1:\nC so với B", va="center", fontsize=17, color=RED)
    ax.set_xlim(-0.6, 14.2)
    ax.set_ylim(-0.2, 2.9)
    ax.axis("off")
    _save(fig, path)


def rag_grammar_figure(path: Path) -> None:
    """Hàng trên: RAG lọc trước rồi xếp theo vector. Hàng dưới: giải mã có ràng buộc."""
    fig, ax = plt.subplots(figsize=(13.5, 3.4), facecolor=BG)
    ax.set_facecolor(BG)
    rows = [
        (2.1, "RAG", [("Câu hỏi", TEXT), ("Lọc SQL\nlớp · thời gian", NAVY),
                      ("Xếp hạng\nvector BGE-M3", BLUE), ("Trả lời\n+ bằng chứng", GREEN)]),
        (0.55, "Mô tả", [("Danh sách\nsự kiện", TEXT), ("Ngữ pháp GBNF\ncho bản ghi này", NAVY),
                         ("LLM chỉ sinh\ntừ hợp lệ", BLUE), ("Mô tả\nbám sát", GREEN)]),
    ]
    for y, name, nodes in rows:
        ax.text(1.2, y, name, ha="right", va="center", fontsize=19, fontweight="bold",
                color=TEXT)
        for index, (label, color) in enumerate(nodes):
            left = 1.6 + index * 3.15
            _node(ax, left, y, 2.55, label, color=color, h=1.0, size=16)
            if index:
                _arrow(ax, left - 0.55, left - 0.06, y)
    ax.set_xlim(-0.2, 14.3)
    ax.set_ylim(-0.1, 2.75)
    ax.axis("off")
    _save(fig, path)


AMBER = "#B45309"
REUSE_FILL, REUSE_TEXT = "#EEF1F5", "#475467"
STAGES = ["Dữ liệu", "SED", "Mô tả", "Truy hồi", "Đánh giá"]
# (nhãn hàng, màu, tâm theo trục y, chiều cao ô); thứ tự từ trên xuống.
LEVEL_ROWS = {
    "propose": ("Nhóm đề xuất", GREEN, 3.42, 0.74),
    "extend": ("Phát triển thêm", AMBER, 2.52, 0.82),
    "found": ("Nhóm tìm ra", RED, 1.6, 0.82),
    "reuse": ("Dùng lại", GRAY, 0.6, 1.0),
}
# (mức, cột đầu, số cột, chữ). Chỉ ghi điều báo cáo đã viết; không có số liệu trên hình.
CONTRIBUTIONS = [
    ("propose", 1, 1, "LBR: sửa biên,\nchấm lại hộp"),
    ("extend", 0, 1, "Kiểm trùng\ngiữa hai bộ"),
    ("extend", 2, 1, "Ngữ pháp riêng\ncho từng bản ghi"),
    ("extend", 3, 1, "Quan hệ trước/sau\nchế độ bổ sung"),
    ("extend", 4, 1, "Chỉ số bám sát\ncó thời gian"),
    ("found", 0, 1, "Hai bộ chung\nbản ghi gốc"),
    ("found", 1, 1, "Hộp đúng bị loại\nở bước ghép"),
    ("found", 2, 2, "Độ phủ sự kiện quyết định\nmô tả và truy hồi"),
    ("found", 4, 1, "Mốc kết quả SED\ncho DataSED"),
    ("reuse", 0, 1, "DataSEC · DataSED\nAudioSet"),
    ("reuse", 1, 1, "PANNs · BEATs\nFrame-MobileNet\ncSEBB"),
    ("reuse", 2, 1, "Qwen3.5-9B\nllama.cpp"),
    ("reuse", 3, 1, "BGE-M3\nPostgreSQL\npgvector"),
    ("reuse", 4, 1, "sed_eval\npsds_eval"),
]


def contribution_map_figure(path: Path) -> None:
    """Ma trận mức đóng góp × khâu hệ thống; ô đặc xanh lá là phần nhóm đề xuất."""
    label_w, col_w, step = 2.3, 2.02, 2.14
    with plt.rc_context({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"]}):
        fig = plt.figure(figsize=(13.0, 4.75), facecolor=BG)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 13.0)
        ax.set_ylim(0, 4.75)
        ax.axis("off")
        right = label_w + 4 * step + col_w
        for index, stage in enumerate(STAGES):
            ax.text(label_w + index * step + col_w / 2, 4.36, stage, ha="center", va="baseline",
                    fontsize=18, fontweight="bold", color=NAVY)
        ax.annotate("", xy=(right, 4.13), xytext=(label_w, 4.13),
                    arrowprops={"arrowstyle": "-|>", "color": LINE, "lw": 1.6,
                                "mutation_scale": 16})
        for label, color, y, _ in LEVEL_ROWS.values():
            ax.text(0.05, y, f"■ {label}", ha="left", va="center", fontsize=16,
                    fontweight="bold", color=color)
        for level, first, span, text in CONTRIBUTIONS:
            _, color, y, h = LEVEL_ROWS[level]
            x = label_w + first * step
            w = col_w + (span - 1) * step
            face, edge, ink, weight, size = {
                "propose": (GREEN, GREEN, BG, "bold", 16),
                "reuse": (REUSE_FILL, REUSE_FILL, REUSE_TEXT, "normal", 14.5),
            }.get(level, (BG, color, color, "normal", 14.5))
            ax.add_patch(FancyBboxPatch((x + 0.04, y - h / 2), w - 0.08, h,
                                        boxstyle="round,pad=0,rounding_size=0.1",
                                        facecolor=face, edgecolor=edge, linewidth=1.8))
            ax.text(x + w / 2, y, text, ha="center", va="center", fontsize=size,
                    fontweight=weight, color=ink, linespacing=1.25)
        _save(fig, path)


def report_charts_sans(out: Path = OUT) -> None:
    """Biểu đồ kết quả của bản gọn, vẽ lại bằng Arial (bản in dùng Times New Roman)."""
    from scripts import build_gon_charts as gon
    from scripts import gon_chart_style as cs
    from scripts import gon_charts_redraw as redraw

    keep = dict(plt.rcParams)
    cs.apply()
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
                         "mathtext.fontset": "dejavusans",
                         # Arial rộng hơn Times: cắt khung theo chữ để tiêu đề trục không bị cụt.
                         "savefig.bbox": "tight", "savefig.pad_inches": 0.05})
    try:
        data = {k: gon.load(gon.SOURCES[k]) for k in ("backfill", "rq1_v1", "rq1_v2", "rq2")}
        gon.fig_backfill(gon.backfill_rows(data["backfill"]), out / "z10_backfill_paired.png")
        redraw.fig_rq1_seeds(redraw.rq1_branches(data["rq1_v1"]),
                             redraw.rq1_branches(data["rq1_v2"]), out / "z12_rq1_seeds.png")
        redraw.fig_rq2_errors(redraw.rq2_rates(data["rq2"]), out / "z13_rq2_errors.png")
    finally:
        plt.rcParams.update(keep)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    sed_pipeline_figure(OUT / "y01_sed_pipeline.png")
    transfer_figure(OUT / "y02_transfer.png")
    rag_grammar_figure(OUT / "y03_rag_grammar.png")
    schematics.lbr_mechanism_figure(OUT / "y07_lbr_mechanism.png", bg=BG)
    schematics.duplicate_pair_figure(OUT / "y08_duplicate_pair.png", bg=BG)
    contribution_map_figure(OUT / "y09_contribution_map.png")
    report_charts_sans(OUT)
    print(f"Đã ghi hình v5 vào {OUT}")


if __name__ == "__main__":
    main()

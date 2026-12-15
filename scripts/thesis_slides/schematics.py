"""Hình minh họa thêm cho bộ slide v3, nền trùng nền slide (`big.BG`).

- `x07_lbr_mechanism.png`: sơ đồ dựng tay (không phải dữ liệu) cho hai bước của LBR: dời biên
  một hộp mở sớm, rồi chấm lại để giữ hoặc bỏ từng hộp.
- `x08_duplicate_pair.png`: dữ liệu thật, cặp trùng Sirens-0046 (DataSEC) và S-0233 (DataSED)
  đọc từ tệp WAV gốc; hàng dưới là hiệu hai sóng âm.
- `x09_backfill_slots.png`: sơ đồ dựng tay 10 ô kết quả của bốn chế độ truy hồi.

    .venv/Scripts/python.exe -m scripts.thesis_slides.schematics
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402

from scripts.thesis_slides.figures import (  # noqa: E402
    BLUE,
    GRAY,
    GREEN,
    NAVY,
    OUT,
    RED,
    ROOT,
    SLIDE_BG,
    TEXT,
)

PALE = "#C3CBD6"
DATASEC_WAV = ROOT / "data" / "raw" / "datasec" / "extracted" / "DATASEC" / "Sirens and alarms" \
    / "Sirens" / "Sirens-0046.wav"
DATASED_WAV = ROOT / "data" / "raw" / "datased" / "extracted" \
    / "DataSED - DataSED - Dataset for Sound Event Detection of environmental noise" \
    / "SED_wav" / "S-0233.wav"


def _axes_style(ax, bg: str = SLIDE_BG) -> None:
    ax.set_facecolor(bg)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(PALE)
    ax.set_yticks([])


def lbr_mechanism_figure(path: Path, bg: str = SLIDE_BG) -> None:
    """Trên: xác suất một lớp kéo dài, hộp hệ cơ sở mở sớm và hộp sau khi dời biên.
    Dưới: bốn hộp ứng viên, điểm của bộ chấm lại so với ngưỡng. `bg`: nền (bộ v5 dùng trắng)."""
    t = np.linspace(0, 30, 600)
    prob = 0.92 / (1 + np.exp(-(t - 8.6) * 2.2)) * (1 - 1 / (1 + np.exp(-(t - 22.2) * 2.4)))
    fig, (top, low) = plt.subplots(2, 1, figsize=(8.6, 5.6), facecolor=bg,
                                   gridspec_kw={"height_ratios": [1.55, 1], "hspace": 0.55})
    _axes_style(top, bg)
    top.fill_between(t, 0, prob, color="#D6E4F2", linewidth=0)
    top.plot(t, prob, color=BLUE, linewidth=2.2)
    top.text(0.3, 0.3, "xác suất\ncủa mô hình", color=BLUE, fontsize=15)
    rows = [(-0.28, (10.0, 22.0), NAVY, "nhãn gốc"),
            (-0.52, (7.8, 21.6), PALE, "hộp hệ cơ sở: mở sớm"),
            (-0.76, (9.9, 22.1), GREEN, "sau bộ tinh chỉnh")]
    for y, (onset, offset), color, label in rows:
        top.broken_barh([(onset, offset - onset)], (y - 0.08, 0.16), color=color)
        top.text(23.4, y, label, va="center", fontsize=15, color=TEXT)
    top.annotate("", xy=(9.9, -0.52), xytext=(7.8, -0.52),
                 arrowprops={"arrowstyle": "->", "color": RED, "lw": 2.2})
    top.text(7.4, -0.52, "dời biên đầu", ha="right", va="center", fontsize=14, color=RED,
             fontweight="bold")
    top.set_xlim(0, 30)
    top.set_ylim(-0.92, 1.0)
    top.set_xticks([0, 10, 20, 30])
    top.tick_params(axis="x", labelsize=14, colors=GRAY)
    top.set_title("1. Bộ tinh chỉnh: dời biên từng hộp", loc="left", fontsize=17,
                  fontweight="bold", color=NAVY)

    _axes_style(low, bg)
    scores = [0.86, 0.31, 0.72, 0.18]
    threshold = 0.5
    for index, score in enumerate(scores):
        kept = score >= threshold
        low.bar(index, score, width=0.55, color=GREEN if kept else PALE)
        low.text(index, score + 0.06, "giữ" if kept else "bỏ", ha="center", fontsize=15,
                 fontweight="bold", color=GREEN if kept else GRAY)
    low.axhline(threshold, color=RED, linestyle="--", linewidth=1.8)
    low.text(3.45, threshold + 0.04, "ngưỡng", color=RED, fontsize=14, ha="right")
    low.set_xticks(range(len(scores)))
    low.set_xticklabels([f"hộp {i + 1}" for i in range(len(scores))], fontsize=14)
    low.tick_params(axis="x", length=0, colors=TEXT)
    low.set_ylim(0, 1.15)
    low.set_xlim(-0.6, 3.6)
    low.set_title("2. Bộ chấm lại: xác suất hộp đúng", loc="left", fontsize=17,
                  fontweight="bold", color=NAVY)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor=bg)
    plt.close(fig)


def _mono(path: Path) -> tuple[np.ndarray, int]:
    audio, rate = sf.read(str(path))
    return (audio.mean(axis=1) if audio.ndim > 1 else audio), rate


def _envelope(audio: np.ndarray, rate: int, step_s: float = 0.02):
    step = int(rate * step_s)
    trimmed = audio[: len(audio) // step * step].reshape(-1, step)
    return np.arange(trimmed.shape[0]) * step_s, trimmed.min(axis=1), trimmed.max(axis=1)


def duplicate_pair_figure(path: Path, bg: str = SLIDE_BG) -> None:
    """Hai tệp ở hai bộ dữ liệu, vẽ chồng theo thời gian; hàng cuối là hiệu từng mẫu."""
    datased, rate = _mono(DATASED_WAV)
    datasec, rate_sec = _mono(DATASEC_WAV)
    if rate != rate_sec:
        raise ValueError(f"Tần số lấy mẫu khác nhau: {rate} và {rate_sec}")
    length = min(len(datased), len(datasec))
    rows = [("S-0233 · DataSED", datased[:length], NAVY),
            ("Sirens-0046 · DataSEC", datasec[:length], RED),
            ("Hiệu hai sóng", datased[:length] - datasec[:length], GREEN)]
    limit = float(np.abs(datased[:length]).max()) * 1.05
    fig, axes = plt.subplots(3, 1, figsize=(9.0, 4.6), sharex=True, facecolor=bg,
                             gridspec_kw={"hspace": 0.45})
    for ax, (name, signal, color) in zip(axes, rows, strict=True):
        _axes_style(ax, bg)
        times, low, high = _envelope(signal, rate)
        ax.fill_between(times, low, high, color=color, linewidth=0)
        ax.axhline(0, color=color, linewidth=1.2)
        ax.set_ylim(-limit, limit)
        ax.set_title(name, loc="left", fontsize=16, fontweight="bold", color=color)
    axes[-1].set_xlabel("giây", fontsize=14, color=GRAY)
    axes[-1].tick_params(axis="x", labelsize=14, colors=GRAY)
    axes[-1].set_xlim(0, length / rate)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor=bg)
    plt.close(fig)


# Ô kết quả của bốn chế độ: (tên, số ô thỏa bộ lọc, số ô gần nghĩa). Chỉ là minh họa.
SLOT_MODES = [("Chỉ lọc", 4, 0, NAVY), ("Chỉ ngữ nghĩa", 2, 8, GRAY),
              ("Kết hợp", 4, 0, BLUE), ("Bổ sung", 4, 6, GREEN)]


def backfill_slots_figure(path: Path) -> None:
    """10 ô kết quả mỗi chế độ: xanh thỏa bộ lọc, xám gần nghĩa, trắng là trống."""
    fig, ax = plt.subplots(figsize=(8.4, 3.3), facecolor=SLIDE_BG)
    ax.set_facecolor(SLIDE_BG)
    for row, (name, matched, near, color) in enumerate(SLOT_MODES):
        ax.text(-0.3, row, name, ha="right", va="center", fontsize=17, fontweight="bold",
                color=color)
        for slot in range(10):
            if slot < matched:
                face, edge = GREEN, GREEN
            elif slot < matched + near:
                face, edge = PALE, PALE
            else:
                face, edge = "white", PALE
            ax.add_patch(plt.Rectangle((slot + 0.08, row - 0.34), 0.84, 0.68, facecolor=face,
                                       edgecolor=edge, linewidth=1.5))
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor=GREEN),
               plt.Rectangle((0, 0), 1, 1, facecolor=PALE),
               plt.Rectangle((0, 0), 1, 1, facecolor="white", edgecolor=PALE)]
    ax.legend(handles, ["thỏa bộ lọc", "gần nghĩa", "trống"], loc="upper center",
              bbox_to_anchor=(0.5, 1.2), ncol=3, frameon=False, fontsize=15)
    ax.set_xlim(-0.1, 10.1)
    ax.set_ylim(len(SLOT_MODES) - 0.5, -0.6)
    ax.axis("off")
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor=SLIDE_BG)
    plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    lbr_mechanism_figure(OUT / "x07_lbr_mechanism.png")
    duplicate_pair_figure(OUT / "x08_duplicate_pair.png")
    backfill_slots_figure(OUT / "x09_backfill_slots.png")
    print(f"Đã ghi hình vào {OUT}")


if __name__ == "__main__":
    main()

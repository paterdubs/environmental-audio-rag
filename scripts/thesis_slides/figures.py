"""Hình minh họa riêng cho slide, vẽ từ dữ liệu thật đã lưu (không suy luận, không đánh giá lại).

Bản ghi minh họa là S-0009 của tập phát triển (cùng bản ghi với Hình 4.6 của báo cáo):
- nhãn gốc đọc từ `data/annotations/datased_polyphonic_events.csv`;
- sự kiện của hệ mốc là ba sự kiện mà mô tả theo mẫu của hệ mốc nhắc lại (đoạn trước Hình 4.6);
- sự kiện của LBR chính và LBR ứng dụng là dự đoán ngoài mẫu đã xuất trong
  `ml/runs/sed_lbr_oofevents_*`.

    .venv/Scripts/python.exe -m scripts.thesis_slides.figures
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "report" / "slide_figures"
RECORDING = "S-0009"
SR = 16_000
WAV = (ROOT / "data" / "cache" / "datased_wav16k"
       / "DataSED - DataSED - Dataset for Sound Event Detection of environmental noise"
       / "SED_wav" / f"{RECORDING}.npy")
ANNOTATIONS = ROOT / "data" / "annotations" / "datased_polyphonic_events.csv"
LBR_MAIN = (ROOT / "ml" / "runs"
            / "sed_lbr_oofevents_sed_lbr_B0_20261109T172809Z_f1_20261110T062901Z")
LBR_APP = (ROOT / "ml" / "runs"
           / "sed_lbr_oofevents_sed_lbr_B0v3_20261110T042337Z_recall_first_20261110T063606Z")
# Ba sự kiện hệ mốc dự đoán trên S-0009, đúng như mô tả theo mẫu trích trước Hình 4.6.
BASELINE_EVENTS = [("jet_aircrafts", 0.3, 10.0), ("birds", 10.0, 29.2), ("birds", 90.0, 108.8)]

NAVY, BLUE, YELLOW, GREEN, RED, GRAY, TEXT = (
    "#062F5C", "#1677B8", "#F4B336", "#2E9B67", "#B42318", "#667085", "#17212B")
CLASS_STYLE = {
    "birds": ("tiếng chim", GREEN),
    "thunder_fireworks_gunshot": ("sấm / pháo / súng", RED),
    "jet_aircrafts": ("máy bay phản lực", BLUE),
    "vehicle_pass_by": ("xe chạy qua", YELLOW),
    "crows_seagulls_magpies": ("quạ / hải âu / ác là", "#7A5AA6"),
}

plt.rcParams.update({
    "font.family": "Arial", "font.size": 15, "axes.edgecolor": "#C8D0DA",
    "axes.labelcolor": TEXT, "xtick.color": TEXT, "ytick.color": TEXT,
    "axes.spines.top": False, "axes.spines.right": False,
})


def _audio() -> np.ndarray:
    return np.load(WAV).astype(np.float32) / 32768.0


def _ground_truth() -> list[tuple[str, float, float]]:
    with ANNOTATIONS.open(encoding="utf-8") as handle:
        rows = [row for row in csv.reader(handle) if len(row) > 7 and row[1] == RECORDING]
    return [(row[5], float(row[6]), float(row[7])) for row in rows]


def _lbr(run: Path, duration: float) -> list[tuple[str, float, float]]:
    events = json.loads((run / "events.json").read_text(encoding="utf-8"))[RECORDING]
    return [(e["class_id"], max(0.0, e["onset_s"]), min(duration, e["offset_s"])) for e in events]


def _waveform(ax, audio: np.ndarray, duration: float) -> None:
    step = 400
    trimmed = audio[: len(audio) // step * step].reshape(-1, step)
    t = np.arange(trimmed.shape[0]) * step / SR
    ax.fill_between(t, trimmed.min(axis=1), trimmed.max(axis=1), color=NAVY, linewidth=0)
    ax.set_xlim(0, duration)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="x", labelbottom=False)


def _mel(ax, audio: np.ndarray, duration: float) -> None:
    import librosa

    mel = librosa.feature.melspectrogram(y=audio, sr=SR, n_fft=1024, hop_length=320, n_mels=64)
    ax.imshow(librosa.power_to_db(mel, ref=np.max), origin="lower", aspect="auto", cmap="magma",
              extent=[0, duration, 0, 64])
    ax.set_yticks([])
    ax.tick_params(axis="x", labelbottom=False)
    ax.spines["left"].set_visible(False)


def _lanes(ax, events, classes: list[str], duration: float, *, show_labels=True) -> None:
    for row, class_id in enumerate(classes):
        label, color = CLASS_STYLE[class_id]
        ax.axhspan(row - 0.42, row + 0.42, color="#EEF2F6", linewidth=0, zorder=0)
        for cls, onset, offset in events:
            if cls == class_id:
                ax.broken_barh([(onset, offset - onset)], (row - 0.36, 0.72), color=color, zorder=2)
    ax.set_yticks(range(len(classes)))
    ax.set_yticklabels([CLASS_STYLE[c][0] for c in classes] if show_labels else [])
    ax.set_ylim(len(classes) - 0.5, -0.5)
    ax.set_xlim(0, duration)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)


def problem_figure(path: Path) -> None:
    """Sóng âm + phổ log-mel + nhãn gốc của S-0009: đầu vào và đầu ra 1 của bài toán."""
    audio = _audio()
    duration = len(audio) / SR
    gt = _ground_truth()
    classes = [c for c in CLASS_STYLE if any(e[0] == c for e in gt)]
    fig, axes = plt.subplots(3, 1, figsize=(13, 6.2), sharex=True,
                             gridspec_kw={"height_ratios": [1, 1.3, 2.2], "hspace": 0.38})
    _waveform(axes[0], audio, duration)
    axes[0].set_title("Sóng âm", loc="left", fontsize=15, color=GRAY)
    _mel(axes[1], audio, duration)
    axes[1].set_title("Phổ log-mel (đầu vào của mô hình)", loc="left", fontsize=15, color=GRAY)
    _lanes(axes[2], gt, classes, duration)
    axes[2].set_title("Danh sách sự kiện theo nhãn gốc (đầu ra cần có)", loc="left", fontsize=15,
                      color=GRAY)
    axes[2].set_xlabel("Thời gian (giây)")
    axes[2].tick_params(axis="x", labelbottom=True)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def systems_figure(path: Path) -> None:
    """Nhãn gốc so với ba hệ SED trên cùng bản ghi: minh họa độ phủ sự kiện."""
    audio = _audio()
    duration = len(audio) / SR
    gt = _ground_truth()
    blocks = [
        ("Nhãn gốc", gt),
        ("Hệ mốc", BASELINE_EVENTS),
        ("LBR chính", _lbr(LBR_MAIN, duration)),
        ("LBR ứng dụng", _lbr(LBR_APP, duration)),
    ]
    classes = list(CLASS_STYLE)
    fig, axes = plt.subplots(len(blocks), 1, figsize=(10, 7.6), sharex=True,
                             gridspec_kw={"hspace": 0.38})
    for ax, (name, events) in zip(axes, blocks, strict=True):
        _lanes(ax, events, classes, duration)
        ax.set_title(f"{name}: {len(events)} sự kiện", loc="left", fontsize=15,
                     color=NAVY, fontweight="bold")
        ax.tick_params(axis="y", labelsize=13)
    axes[-1].set_xlabel("Thời gian (giây)")
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


SLIDE_BG = "#E9EEF3"  # trùng nền slide của bộ tối giản (`big.BG`)


def systems_slide_figure(path: Path) -> None:
    """Bản cho slide của `systems_figure`: mỗi hệ một khối làn mảnh, tên hệ to, chú giải màu
    chung ở trên, nền trùng nền slide. Đặt rộng khoảng 12,3 inch nên cỡ chữ ≈ cỡ hiện ra."""
    audio = _audio()
    duration = len(audio) / SR
    blocks = [
        ("Nhãn gốc", _ground_truth()),
        ("Hệ mốc", BASELINE_EVENTS),
        ("LBR chính", _lbr(LBR_MAIN, duration)),
        ("LBR ứng dụng", _lbr(LBR_APP, duration)),
    ]
    classes = list(CLASS_STYLE)
    fig, axes = plt.subplots(len(blocks), 1, figsize=(12.3, 4.3), sharex=True,
                             gridspec_kw={"hspace": 0.28}, facecolor=SLIDE_BG)
    for ax, (name, events) in zip(axes, blocks, strict=True):
        ax.set_facecolor(SLIDE_BG)
        for row, class_id in enumerate(classes):
            color = CLASS_STYLE[class_id][1]
            for cls, onset, offset in events:
                if cls == class_id:
                    ax.broken_barh([(onset, offset - onset)], (row - 0.42, 0.84), color=color)
        ax.axhspan(-0.5, len(classes) - 0.5, color="white", alpha=0.55, linewidth=0, zorder=0)
        ax.set_ylim(len(classes) - 0.5, -0.5)
        ax.set_xlim(0, duration)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_ylabel(name, rotation=0, ha="right", va="center", fontsize=19,
                      fontweight="bold", color=NAVY, labelpad=12)
        ax.tick_params(axis="x", labelsize=16)
    axes[-1].set_xlabel("giây", fontsize=16, color=GRAY)
    handles = [plt.Rectangle((0, 0), 1, 1, color=CLASS_STYLE[c][1]) for c in classes]
    fig.legend(handles, [CLASS_STYLE[c][0] for c in classes], loc="lower center",
               bbox_to_anchor=(0.55, 0.9), ncol=len(classes), frameon=False, fontsize=17,
               handlelength=1.2, columnspacing=1.4)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor=SLIDE_BG)
    plt.close(fig)


def _comma(value: float, digits: int) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


# Số trên tập kiểm tra, chép từ Bảng 6.6 và Bảng 6.11 của báo cáo bản gọn (mục 6.3, 6.5).
CHAIN_SYSTEMS = ["Hệ cơ sở", "LBR chính", "LBR ứng dụng"]
CHAIN_PANELS = [
    ("F1 theo sự kiện, micro", [0.1806, 0.2965, 0.2287], 4),
    ("Độ phủ sự kiện", [0.5351, 0.5108, 0.8203], 4),
    ("nDCG@10, kết hợp", [0.383, 0.404, 0.670], 3),
    ("Câu trả lời được / 97", [58, 62, 95], 0),
]


def coverage_chain_figure(path: Path) -> None:
    """Bốn chỉ số của ba hệ: F1 xếp LBR chính cao nhất, ba chỉ số sau xếp theo độ phủ."""
    colors = [GRAY, BLUE, GREEN]
    fig, axes = plt.subplots(1, len(CHAIN_PANELS), figsize=(14, 4.2),
                             gridspec_kw={"wspace": 0.22})
    for index, (ax, (name, values, digits)) in enumerate(zip(axes, CHAIN_PANELS, strict=True)):
        rows = range(len(values))
        ax.barh(rows, values, color=colors, height=0.62)
        top = max(values) * 1.32
        for row, value in zip(rows, values, strict=True):
            ax.text(value + top * 0.02, row, _comma(value, digits) if digits else str(value),
                    va="center", fontsize=15, fontweight="bold", color=TEXT)
        ax.set_xlim(0, top)
        ax.set_ylim(len(values) - 0.5, -0.5)
        ax.set_xticks([])
        ax.spines["bottom"].set_visible(False)
        ax.spines["left"].set_visible(index == 0)
        ax.set_yticks(list(rows))
        ax.set_yticklabels(CHAIN_SYSTEMS if index == 0 else [], fontsize=15)
        ax.tick_params(axis="y", length=0)
        ax.set_title(name, fontsize=15, color=NAVY, fontweight="bold", loc="left")
        if index == 1:
            ax.axvspan(0, top, color="#E6F4EC", zorder=-1)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# Ví dụ dựng tay (không phải dữ liệu): một sự kiện tham chiếu 2–8 s và bốn kiểu dự đoán.
METRIC_CASES = [
    ("Dự đoán A", [(2.15, 8.4)], "Có", "Có"),
    ("Dự đoán B", [(2.9, 8.1)], "Không (bắt đầu lệch 0,7 s)", "Có"),
    ("Dự đoán C", [(2.1, 3.0), (5.0, 8.0)], "Không (bị cắt đôi)", "Có"),
    ("Dự đoán D", [], "Không", "Không (bỏ sót)"),
]


def metric_concept_figure(path: Path) -> None:
    """F1 theo sự kiện đòi biên khớp trong 0,2 s; độ phủ chỉ hỏi sự kiện có được phát hiện."""
    fig, ax = plt.subplots(figsize=(13, 4.6))
    labels = ["Nhãn gốc"] + [case[0] for case in METRIC_CASES]
    ax.axvspan(1.8, 2.2, color="#FFF4DB", zorder=0)
    ax.broken_barh([(2.0, 6.0)], (-0.32, 0.64), color=NAVY)
    for row, (_, spans, f1_ok, cover_ok) in enumerate(METRIC_CASES, start=1):
        ax.axhspan(row - 0.4, row + 0.4, color="#EEF2F6", linewidth=0, zorder=0)
        for onset, offset in spans:
            ax.broken_barh([(onset, offset - onset)], (row - 0.3, 0.6), color=BLUE, zorder=2)
        ax.text(10.3, row, f1_ok, va="center", fontsize=14,
                color=GREEN if f1_ok == "Có" else RED, fontweight="bold")
        ax.text(16.4, row, cover_ok, va="center", fontsize=14,
                color=GREEN if cover_ok == "Có" else RED, fontweight="bold")
    ax.text(10.3, -0.85, "Khớp F1 theo sự kiện?", fontsize=14, color=GRAY)
    ax.text(16.4, -0.85, "Được tính là đã phủ?", fontsize=14, color=GRAY)
    ax.text(2.0, -0.62, "dung sai bắt đầu ±0,2 s", fontsize=12, color="#8A5A00", ha="center")
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels, fontsize=15)
    ax.set_ylim(len(labels) - 0.3, -1.2)
    ax.set_xlim(0, 20.5)
    ax.set_xticks([0, 2, 4, 6, 8, 10])
    ax.set_xlabel("Thời gian (giây)")
    ax.spines["bottom"].set_bounds(0, 10)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# Bốn điều kiện thời gian giữa sự kiện a và b (Bảng 4.2): nghĩa đúng như mã bộ truy hồi.
PREDICATES = [
    ("before", "a kết thúc trước khi b bắt đầu", (0.5, 3.5), (5.0, 9.0)),
    ("after", "a bắt đầu sau khi b kết thúc", (6.0, 9.5), (0.5, 4.0)),
    ("overlaps", "a và b chồng nhau", (1.0, 6.0), (4.0, 9.0)),
    ("within", "a nằm trọn trong b", (3.5, 6.0), (1.0, 9.0)),
]


def predicates_figure(path: Path) -> None:
    """Minh họa hai làn a, b cho mỗi điều kiện; khoảng thời gian là ví dụ, không phải dữ liệu."""
    fig, axes = plt.subplots(1, 4, figsize=(16, 3.1))
    for ax, (name, meaning, span_a, span_b) in zip(axes, PREDICATES, strict=True):
        ax.broken_barh([(span_a[0], span_a[1] - span_a[0])], (1.1, 0.7), color=BLUE)
        ax.broken_barh([(span_b[0], span_b[1] - span_b[0])], (0.1, 0.7), color=GREEN)
        ax.text(span_a[0] + 0.15, 1.45, "a", color="white", va="center", fontweight="bold")
        ax.text(span_b[0] + 0.15, 0.45, "b", color="white", va="center", fontweight="bold")
        ax.set_title(name, fontsize=18, fontweight="bold", color=NAVY, loc="left")
        ax.text(0, -0.45, meaning, fontsize=14, color=TEXT, va="top")
        ax.set_xlim(0, 10)
        ax.set_ylim(-1.2, 2.0)
        ax.axis("off")
    fig.subplots_adjust(wspace=0.12)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    problem_figure(OUT / "x01_s0009_problem.png")
    systems_figure(OUT / "x02_s0009_systems.png")
    coverage_chain_figure(OUT / "x03_coverage_chain.png")
    metric_concept_figure(OUT / "x04_metric_concept.png")
    predicates_figure(OUT / "x05_temporal_predicates.png")
    systems_slide_figure(OUT / "x06_s0009_systems_slide.png")
    print(f"Đã ghi hình vào {OUT}")


if __name__ == "__main__":
    main()

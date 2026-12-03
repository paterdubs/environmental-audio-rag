"""Hình chuỗi phép tính của hệ thống (Chương 4 bản khóa luận tinh gọn).

Ba khung: phát hiện sự kiện (tín hiệu → xác suất khung), hậu xử lý (xác suất → sự kiện), truy hồi
và trả lời (sự kiện → câu trả lời). Mỗi bước ghi phép tính và kích thước dữ liệu; hộp vàng nhạt
có tham số học được, hộp xám là phép tính cố định. Số liệu đọc bằng
`scripts.operation_chain_facts`.

    .venv/Scripts/python.exe -m scripts.build_operation_chain

Ra: report/gon_figures/o02_operation_chain.{svg,png,pdf,json}. PNG và PDF xuất bằng Chromium với
bộ kiểm bố cục của services/frontend/scripts/render_figure.mjs.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from itertools import pairwise
from pathlib import Path

from scripts.figure_glyphs import (
    CM,
    FIXED,
    LEARNED,
    MUTED,
    PAGE_W,
    ROOT,
    TINT,
    Box,
    Glyph,
    arrow,
    events,
    grid,
    page,
    render,
    table,
    wave,
    zone,
)
from scripts.operation_chain_facts import ChainFacts, collect
from scripts.svg_figure import Canvas
from scripts.svg_math import SCRIPT, math, math_width
from scripts.system_overview_facts import fmt

OUT_DIR = ROOT / "report" / "gon_figures"
STEM = "o02_operation_chain"
TITLE = "Chuỗi phép tính của hệ thống"
DESCRIPTION = ("Ba khung: phát hiện sự kiện, hậu xử lý, truy hồi và trả lời; mỗi bước ghi phép "
               "tính và kích thước dữ liệu.")
P = 6.0
OP_LINE = 10.2  # khoảng cách dòng trong hộp phép tính
MIN_ARROW = 6.0  # mũi tên ngắn hơn thì đầu mũi che mất thân


@dataclass
class Item:
    """Một phần tử trên hàng: hộp phép tính (`lines`) hoặc dữ liệu (`glyph` kèm nhãn)."""
    width: float
    lines: Sequence[str] = ()
    learned: bool = False
    glyph: Glyph | None = None
    gw: float = 0.0
    gh: float = 0.0
    label: str = ""
    sub: str = ""
    edges: dict[str, float] = field(default_factory=dict)

    @property
    def left(self) -> float:
        return self.edges["left"]

    @property
    def right(self) -> float:
        return self.edges["right"]

    @property
    def top(self) -> float:
        return self.edges["top"]

    @property
    def bottom(self) -> float:
        return self.edges["bottom"]


def data(glyph: Glyph, gw: float, gh: float, label: str, sub: str = "") -> Item:
    width = max(gw, math_width(label) + 2, math_width(sub, SCRIPT) + 2 if sub else 0)
    return Item(width, glyph=glyph, gw=gw, gh=gh, label=label, sub=sub)


def op(lines: Sequence[str], *, learned: bool = False) -> Item:
    return Item(max(math_width(t) for t in lines) + 8, lines=tuple(lines), learned=learned)


def draw_item(c: Canvas, it: Item, x: float, ymid: float, box_id: str) -> None:
    if it.lines:
        h = len(it.lines) * OP_LINE + 6
        fill, edge = LEARNED if it.learned else FIXED
        c.rect(x, ymid - h / 2, it.width, h, fill=fill, stroke=edge, sw=0.6, rx=1.2,
               box_id=box_id)
        for j, line in enumerate(it.lines):
            math(c, x + it.width / 2, ymid - h / 2 + 10.6 + j * OP_LINE, line, box=box_id)
        it.edges = {"left": x, "right": x + it.width, "top": ymid - h / 2, "bottom": ymid + h / 2}
        return
    gx = x + (it.width - it.gw) / 2
    c.rect(x, ymid - it.gh / 2 - 1, it.width, it.gh + 14.5 + (9 if it.sub else 0), box_id=box_id)
    it.glyph(c, gx, ymid - it.gh / 2, it.gw, it.gh)
    math(c, x + it.width / 2, ymid + it.gh / 2 + 9.5, it.label, box=box_id)
    if it.sub:
        math(c, x + it.width / 2, ymid + it.gh / 2 + 18.5, it.sub, box=box_id, size=SCRIPT,
             fill=MUTED)
    it.edges = {"left": gx, "right": gx + it.gw, "top": ymid - it.gh / 2,
                "bottom": ymid + it.gh / 2}


def place(c: Canvas, items: Sequence[Item], x0: float, x1: float, ymid: float, tag: str) -> None:
    """Rải đều các phần tử giữa x0 và x1, nối liền bằng mũi tên."""
    gap = (x1 - x0 - sum(it.width for it in items)) / (len(items) - 1)
    x = x0
    for k, it in enumerate(items):
        draw_item(c, it, x, ymid, f"{tag}{k}")
        x += it.width + gap
    for a, b in pairwise(items):
        if b.left - a.right < MIN_ARROW:
            raise ValueError(f"hàng {tag} quá chật: mũi tên chỉ dài {b.left - a.right:.1f} pt")
        arrow(c, ((a.right + 0.8, ymid), (b.left - 0.8, ymid)))


# ------------------------------------------------------------------ ba khung
def detection_row(f: ChainFacts) -> list[Item]:
    k = "$k$"
    return [
        data(wave, 34, 18, f"$x$ ∈ ℝ^{{{f.samples}}}",
             f"{fmt(f.window_s)} s, {fmt(f.sample_rate / 1000)} kHz"),
        op(["STFT, Mel " + str(f.n_mels), "log"]),
        data(grid(TINT["signal"], 8, 5), 30, 18, f"$X$ ∈ ℝ^{{{f.n_mels}×{f.frames}}}",
             f"khung {f.frame_ms} ms"),
        op(["Frame-", f"MobileNet $f$_{{{k}}}"], learned=True),
        data(grid(TINT["feature"], 9, 3), 32, 14, f"$H$_{{{k}}} ∈ ℝ^{{{f.seq_len}×{f.embed_dim}}}",
             f"bước {f.step_ms} ms"),
        op([f"$W$_{{{k}}}$H$_{{{k}}} + $b$_{{{k}}}", f"lặp ×{f.upsample}"], learned=True),
        data(grid(TINT["logit"], 9, 4), 32, 16, f"$Z$_{{{k}}} ∈ ℝ^{{{f.frames}×{f.classes}}}",
             f"$k$ = 1…{f.folds}"),
    ]


def event_row(f: ChainFacts) -> list[Item]:
    mean = {5: "⅕", 3: "⅓"}.get(f.folds, f"1/{f.folds} ")
    return [
        op([f"$p̄$ = {mean} Σ_{{$k$}} σ($Z$_{{$k$}})", "ghép cửa sổ, trọng số $w$($t$)"]),
        data(grid(TINT["logit"], 12, 4), 36, 16, f"$P$ ∈ [0, 1]^{{$T$×{f.classes}}}",
             f"cửa sổ {fmt(f.window_s)} s, bước {fmt(f.hop_s)} s"),
        op([f"cSEBB, τ = {fmt(f.sebb_tau_s)} s", "Δ_{$t$} = $m$_{sau} − $m$_{trước}"]),
        data(events, 32, 15, "($c$, $t$_{on}, $t$_{off}, $s̄$)", f"$s̄$ ≥ {fmt(f.min_box_score)}"),
        op([f"LBR: φ = $P$_{{$c$}}(biên ± {fmt(f.lbr_window_s)} s)",
            "δ̂ = $g$(φ),  $s$′ = $h$(φ)"], learned=True),
        data(events, 32, 14, "($c$, $t̂$_{on}, $t̂$_{off}, $s$′)", "dòng thời gian"),
    ]


def retrieval_block(c: Canvas, f: ChainFacts, p3: Box, x0: float, x1: float) -> Item:
    """Ba nhánh (tài liệu, câu hỏi, bộ lọc) hội tụ vào truy hồi lai; trả về hộp đầu tiên."""
    ya, yb, yc = p3.y + 22, p3.y + 56, p3.y + 90
    vector = grid(TINT["signal"], 8)
    docs = [op(["Mô tả theo mẫu"]), data(page, 16, 12, "$d$", "Việt, Anh"),
            op(["BGE-M3: $f$($d$)/‖$f$($d$)‖"], learned=True),
            data(vector, 30, 6, f"$e$_{{$r$}} ∈ ℝ^{{{f.text_dim}}}")]
    query = [data(page, 16, 12, "câu hỏi $q$"), op(["BGE-M3: $f$($q$)/‖$f$($q$)‖"], learned=True),
             data(vector, 30, 6, f"$u$ ∈ ℝ^{{{f.text_dim}}}")]
    parse = [op(["LLM, lược đồ JSON"], learned=True),
             data(grid(TINT["feature"], 3), 24, 6, "$F$ = ($c$_{1}, quan hệ, $c$_{2})",
                  "vd. trước: $a$.$t$_{off} ≤ $b$.$t$_{on} + ε")]
    right_x = x0 + 250
    place(c, docs, x0, right_x, ya, "ra")
    place(c, query, x0, right_x - 92, yb, "rb")
    place(c, parse, query[1].left, right_x, yc, "rc")
    q = query[0]
    arrow(c, ((q.left + q.gw / 2, q.bottom + 13.5), (q.left + q.gw / 2, yc),
              (parse[0].left - 0.8, yc)))
    k = f.top_k
    ret = op([f"$R$ = top-{k}_{{$r$ ⊨ $F$}} $e$_{{$r$}}·$u$", f"|$R$| < {k}: bù không lọc"])
    rx = right_x + 14
    draw_item(c, ret, rx, yb, "ret")
    for src, y in ((docs[-1], ya), (query[-1], yb), (parse[-1], yc)):
        pts = ((src.right + 0.8, y), (ret.left - 0.8, yb)) if y == yb else \
            ((src.right + 0.8, y), (rx - 8, y), (rx - 8, yb), (ret.left - 0.8, yb))
        arrow(c, pts)
    out = data(table, 26, 15, "$R$", "kèm đoạn bằng chứng")
    draw_item(c, out, x1 - out.width, yb, "out")
    arrow(c, ((ret.right + 0.8, yb), (out.left - 0.8, yb)))
    return docs[0]


def connect(c: Canvas, src: Item, y: float, panel_bottom: float, dst: Item, x1: float) -> None:
    """Từ cuối hàng trên vòng qua lề phải xuống đầu hàng dưới."""
    lane = panel_bottom + 5
    arrow(c, ((src.right + 0.8, y), (x1 + 2, y), (x1 + 2, lane), (dst.left + 20, lane),
              (dst.left + 20, dst.top - 0.8)))


def draw(f: ChainFacts) -> Canvas:
    c = Canvas(PAGE_W, 0)
    x0, x1 = P + 6, PAGE_W - P - 6
    p1 = Box(P, 4, PAGE_W - 2 * P, 68)
    zone(c, p1, "p1", "Phát hiện sự kiện", align="center")
    row1 = detection_row(f)
    place(c, row1, x0, x1, p1.y + 30, "r1")
    p2 = Box(P, p1.bottom + 10, PAGE_W - 2 * P, 74)
    zone(c, p2, "p2", "Hậu xử lý", align="center")
    row2 = event_row(f)
    place(c, row2, x0, x1, p2.y + 34, "r2")
    p3 = Box(P, p2.bottom + 10, PAGE_W - 2 * P, 117)
    zone(c, p3, "p3", "Truy hồi và trả lời", align="center")
    first = retrieval_block(c, f, p3, x0, x1)
    connect(c, row1[-1], p1.y + 30, p1.bottom, row2[0], x1)
    connect(c, row2[-1], p2.y + 34, p2.bottom, first, x1)
    c.height = p3.bottom + 4
    return c


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT_DIR)
    parser.add_argument("--dpi", type=int, default=400)
    parser.add_argument("--no-render", action="store_true", help="chỉ ghi SVG")
    args = parser.parse_args()
    facts = collect()
    canvas = draw(facts)
    args.output.mkdir(parents=True, exist_ok=True)
    svg_path = args.output / f"{STEM}.svg"
    svg_path.write_text(canvas.to_svg(TITLE, DESCRIPTION), encoding="utf-8")
    print(f"Đã ghi {svg_path} ({canvas.width / CM:.2f} × {canvas.height / CM:.2f} cm)")
    if args.no_render:
        return
    render(svg_path, args.output / f"{STEM}.png", args.output / f"{STEM}.pdf", args.dpi)
    from ml.provenance import git_state

    meta = {"git": git_state(ROOT), "dpi": args.dpi,
            "size_cm": [round(canvas.width / CM, 2), round(canvas.height / CM, 2)],
            "facts": asdict(facts)}
    (args.output / f"{STEM}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2),
                                              encoding="utf-8")


if __name__ == "__main__":
    main()

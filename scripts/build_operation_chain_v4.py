"""Hình chuỗi phép tính (Chương 4 báo cáo v3), khớp với hình tổng quan rút gọn o01v4d.

Khác bản cũ `build_operation_chain` (giữ nguyên cho báo cáo v2 và slide cũ):

- Ba khung theo đúng ba chức năng của hình tổng quan: 1. Phát hiện sự kiện (mô hình và hậu xử lý
  là một chức năng), 2. Sinh mô tả, 3. Hỏi đáp (RAG).
- Dòng thời gian rẽ hai nhánh: vào bước mô tả và (các sự kiện) vào tài liệu $d$, vì tài liệu
  gồm cả mô tả lẫn danh sách sự kiện (`ml.retrieval.document_builder.build_document`).
- Câu hỏi rẽ hai nhánh (LLM → bộ lọc F ở trên, BGE-M3 → vectơ u ở dưới), hợp ở bước truy hồi;
  vectơ tài liệu $e_r$ đi xuống từ khung sinh mô tả (đã lưu trong kho).
- Thêm hai bước sau truy hồi: bằng chứng (sự kiện làm F đúng) và câu trả lời theo mẫu, tối đa
  `ml.retrieval.answer.MAX_CITED` bản ghi.

    .venv/Scripts/python.exe -m scripts.build_operation_chain_v4

Ra: report/gon4_figures/o02v4_operation_chain.{svg,png,pdf,json}.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from scripts.build_operation_chain import Item, data, detection_row, draw_item, op, place
from scripts.figure_glyphs import (
    ARROW,
    CM,
    MUTED,
    PAGE_W,
    ROOT,
    TINT,
    Box,
    arrow,
    events,
    grid,
    page,
    render,
    zone,
)
from scripts.operation_chain_facts import ChainFacts, collect
from scripts.svg_figure import Canvas
from scripts.system_overview_facts import fmt

OUT_DIR = ROOT / "report" / "gon4_figures"
STEM = "o02v4_operation_chain"
TITLE = "Chuỗi phép tính của hệ thống"
DESCRIPTION = ("Ba khung theo ba chức năng: phát hiện sự kiện, sinh mô tả, hỏi đáp RAG; mỗi bước "
               "ghi phép tính và kích thước dữ liệu.")
P = 6.0
X0, X1 = P + 6, PAGE_W - P - 6
DOT_R = 1.7
ROW_GAP = 72.0  # hai hàng của khung phát hiện
QA_ROW = 34.0  # khoảng cách hàng LLM / câu hỏi / BGE-M3


def line(c: Canvas, pts) -> None:
    c.path("M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts), stroke=ARROW, sw=0.6)


def dot(c: Canvas, x: float, y: float) -> None:
    c.circle(x, y, DOT_R, fill=ARROW)


def note(c: Canvas, x: float, y: float, text: str) -> None:
    c.text(x, y, text, size=7.0, italic=True, fill=MUTED, data_free="1")


def label_bottom(it: Item) -> float:
    """Đáy của nhãn dưới hình dữ liệu (đường nối đi ra từ đây)."""
    return it.bottom + (19.0 if it.sub else 10.0) + 2.5


# ------------------------------------------------------------------ nội dung
def event_row(f: ChainFacts) -> list[Item]:
    return [
        op([f"$p̄$ = (1/{f.folds}) Σ_{{$k$}} σ($Z$_{{$k$}})", "ghép cửa sổ, trọng số $w$($t$)"]),
        data(grid(TINT["logit"], 12, 4), 36, 16, f"$P$ ∈ [0, 1]^{{$T$×{f.classes}}}",
             f"cửa sổ {fmt(f.window_s)} s, bước {fmt(f.hop_s)} s"),
        op([f"cSEBB, τ = {fmt(f.sebb_tau_s)} s", "Δ_{$t$} = $m$_{sau} − $m$_{trước}"],
           learned=True),
        data(events, 32, 15, "($c$, $t$_{on}, $t$_{off}, $s̄$)", f"$s̄$ ≥ {fmt(f.min_box_score)}"),
        op([f"LBR: φ = $P$_{{$c$}}(biên ± {fmt(f.lbr_window_s)} s)",
            "δ̂ = $g$(φ),  $s$′ = $h$(φ)"], learned=True),
        data(events, 32, 14, "($c$, $t̂$_{on}, $t̂$_{off}, $s$′)", "dòng thời gian"),
    ]


def caption_row(f: ChainFacts) -> list[Item]:
    return [
        op(["Mô tả theo mẫu", "kiểm G1–G3"]),
        data(page, 16, 12, "$d$ = mô tả + sự kiện", "Việt, Anh"),
        op(["BGE-M3: $f$($d$)/‖$f$($d$)‖"], learned=True),
        data(grid(TINT["signal"], 8), 30, 6, f"$e$_{{$r$}} ∈ ℝ^{{{f.text_dim}}}",
             "lưu vào kho sự kiện"),
    ]


# ------------------------------------------------------------------ ba khung
def detection(c: Canvas) -> tuple[Box, float, float]:
    box = Box(P, 4, PAGE_W - 2 * P, 30 + ROW_GAP + 32)
    zone(c, box, "p1", "1. Phát hiện sự kiện")
    return box, box.y + 30, box.y + 30 + ROW_GAP


def turn(c: Canvas, src: Item, y: float, lane: float, dst: Item) -> None:
    """Từ cuối hàng trên vòng qua lề phải xuống đầu hàng dưới."""
    x = dst.left + dst.width / 2
    arrow(c, ((src.right + 0.8, y), (X1 + 2, y), (X1 + 2, lane), (x, lane), (x, dst.top - 0.8)))


def captioning(c: Canvas, f: ChainFacts, top: float, timeline: Item, y_timeline: float
               ) -> tuple[Box, list[Item], float]:
    box = Box(P, top, PAGE_W - 2 * P, 62)
    zone(c, box, "p2", None)
    c.text(box.right - 5, box.y + 10, "2. Sinh mô tả", size=8, bold=True, anchor="end",
           box="p2")
    y = box.y + 30
    row = caption_row(f)
    place(c, row, X0, X1, y, "r3")
    # Dòng thời gian rẽ hai nhánh: vào bước mô tả, và (các sự kiện) vào tài liệu d.
    lane = top - 6
    cap, doc = row[0], row[1]
    xc = cap.left + cap.width / 2
    xd = (doc.left + doc.right) / 2
    line(c, ((timeline.right + 0.8, y_timeline), (X1 + 2, y_timeline), (X1 + 2, lane),
             (xd, lane)))
    arrow(c, ((xd, lane), (xc, lane), (xc, cap.top - 0.8)))
    arrow(c, ((xd, lane), (xd, doc.top - 0.8)))
    dot(c, xd, lane)
    note(c, xc + 3, cap.top - 3, "dòng thời gian")
    note(c, xd + 3, doc.top - 3, "các sự kiện")
    return box, row, y


def qa(c: Canvas, f: ChainFacts, top: float, e_r: Item) -> Box:
    ya = top + 24
    yb, yc = ya + QA_ROW, ya + 2 * QA_ROW
    yd = yc + 46
    box = Box(P, top, PAGE_W - 2 * P, yd - top + 30)
    zone(c, box, "p4", "3. Hỏi đáp (RAG)")
    k = f.top_k
    ret = op([f"$R$ = top-{k}_{{$r$ ⊨ $F$}} $e$_{{$r$}}·$u$", f"|$R$| < {k}: bù không lọc"])
    draw_item(c, ret, X1 - ret.width, yb, "ret")
    # Câu hỏi rẽ hai nhánh: LLM → bộ lọc F (trên), BGE-M3 → vectơ u (dưới).
    q = data(page, 16, 12, "câu hỏi $q$", "Việt hoặc Anh")
    draw_item(c, q, X0, yb, "q")
    xf = X0 + q.width + 6  # qua khỏi nhãn dưới câu hỏi
    parse = [op(["LLM, lược đồ JSON"], learned=True),
             data(grid(TINT["feature"], 3), 24, 6, "$F$ = ($c$_{1}, quan hệ, $c$_{2})",
                  "vd. trước: $a$.$t$_{off} ≤ $b$.$t$_{on} + ε")]
    query = [op(["BGE-M3: $f$($q$)/‖$f$($q$)‖"], learned=True),
             data(grid(TINT["signal"], 8), 30, 6, f"$u$ ∈ ℝ^{{{f.text_dim}}}")]
    xm = ret.left - 10
    place(c, parse, xf + 10, xm - 8, ya, "rp")
    place(c, query, xf + 10, xm - 8, yc, "rq")
    line(c, ((q.right + 0.8, yb), (xf, yb)))
    for row, y in ((parse, ya), (query, yc)):
        arrow(c, ((xf, yb), (xf, y), (row[0].left - 0.8, y)))
    dot(c, xf, yb)
    # Hai nhánh hợp lại ở bước truy hồi; e_r đi xuống từ kho.
    line(c, ((parse[-1].right + 0.8, ya), (xm, ya), (xm, yc), (query[-1].right + 0.8, yc)))
    arrow(c, ((xm, yb), (ret.left - 0.8, yb)))
    xe = (e_r.left + e_r.right) / 2
    arrow(c, ((xe, label_bottom(e_r)), (xe, ret.top - 0.8)))
    # Sau truy hồi: bằng chứng → câu trả lời theo mẫu → trả về người dùng (phải sang trái).
    from ml.retrieval.answer import MAX_CITED

    ev = op(["Bằng chứng: sự kiện", "làm $F$ đúng"])
    ans = op(["Câu trả lời theo mẫu", f"≤ {MAX_CITED} bản ghi"])
    out = data(page, 16, 12, "câu trả lời", "kèm bằng chứng")
    draw_item(c, ev, X1 - ev.width, yd, "ev")
    draw_item(c, out, X0, yd, "out")
    draw_item(c, ans, (out.right + ev.left) / 2 - ans.width / 2, yd, "ans")
    xr = (ret.left + ret.right) / 2
    if not ev.left < xr < ev.right:
        raise ValueError("bằng chứng phải nằm ngay dưới bước truy hồi")
    arrow(c, ((xr, ret.bottom + 0.8), (xr, ev.top - 0.8)))
    arrow(c, ((ev.left - 0.8, yd), (ans.right + 0.8, yd)))
    arrow(c, ((ans.left - 0.8, yd), (out.right + 0.8, yd)))
    return box


def draw(f: ChainFacts) -> Canvas:
    c = Canvas(PAGE_W, 0)
    p1, y1, y2 = detection(c)
    row1, row2 = detection_row(f), event_row(f)
    place(c, row1, X0, X1, y1, "r1")
    place(c, row2, X0, X1, y2, "r2")
    turn(c, row1[-1], y1, (label_bottom(row1[-1]) + row2[0].top) / 2, row2[0])
    p2, row3, _ = captioning(c, f, p1.bottom + 12, row2[-1], y2)
    p3 = qa(c, f, p2.bottom + 12, row3[-1])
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

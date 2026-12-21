"""Hình tổng quan hệ thống, bản cân bằng giữa hình cũ (16 hộp) và hình từng bước v2 (31 hộp).

Giữ kiểu của hai hình trước (`scripts.figure_glyphs`). Bước phụ được gộp vào một hộp mang khoảng
số (ví dụ 1.1–1.4: tải lên, đơn kênh, cửa sổ, log-mel), nên số hiệu vẫn khớp Chương 4. Hỏi đáp
giữ đủ đường đi của RAG: câu hỏi, mô hình ngôn ngữ đổi câu hỏi thành bộ lọc, truy hồi (R), bằng
chứng (A), câu trả lời theo mẫu (G) trả về người dùng. Số liệu đọc từ mã và manifest.

    .venv/Scripts/python.exe -m scripts.build_system_overview_v3

Ra: report/gon4_figures/o01v3_system_overview.{svg,png,pdf,json}.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from scripts.build_system_overview_v2 import (
    CARD_H,
    ROW_GAP,
    SIDE_W,
    ZONE_TOP,
    P,
    Spec,
    checked,
    down,
    evidence,
    flow,
    footer,
    legend,
    manifest,
    shift,
    sides,
    slots,
    step_card,
)
from scripts.figure_glyphs import (
    CM,
    LABEL,
    MUTED,
    PAGE_W,
    ROOT,
    TINT,
    Box,
    arrow,
    bars,
    centered,
    clips,
    events,
    funnel,
    grid,
    page,
    posterior,
    render,
    split_bar,
    stack,
    table,
    zone,
)
from scripts.operation_chain_facts import ChainFacts
from scripts.operation_chain_facts import collect as collect_chain
from scripts.svg_figure import Canvas
from scripts.system_overview_facts import OverviewFacts
from scripts.system_overview_facts import collect as collect_overview

OUT_DIR = ROOT / "report" / "gon4_figures"
STEM = "o01v3_system_overview"
MAX_HEIGHT_CM = 16.0
TITLE = "Tổng quan hệ thống"
DESCRIPTION = ("Trên: huấn luyện và đánh giá ngoại tuyến. Dưới: người dùng, ba chức năng "
               "(phát hiện, sinh mô tả, hỏi đáp RAG) và kho sự kiện; bước phụ gộp theo khoảng số.")
TOP = 10.0  # hình minh họa nằm dưới số bước, để số dạng khoảng (1.1–1.4) không đè hình
DY = 25.0  # độ cao mũi tên nối hộp


def g(glyph, w: float, h: float = 12.0):
    return centered(glyph, w, h, top=TOP)


def embed(c: Canvas, b: Box) -> None:
    c.logo("huggingface", b.cx - 13, b.y + TOP, 8)
    grid(TINT["signal"], 4)(c, b.cx - 3, b.y + TOP + 1.5, 16, 5)


def llm(c: Canvas, b: Box) -> None:
    c.logo("qwen", b.cx - 13, b.y + TOP - 0.5, 9)
    arrow(c, ((b.cx - 2.5, b.y + TOP + 4), (b.cx + 1.5, b.y + TOP + 4)))
    grid(TINT["feature"], 3)(c, b.cx + 3, b.y + TOP + 1.5, 10, 5)


def training(c: Canvas, facts: OverviewFacts) -> tuple[Box, list[Box]]:
    box = Box(P, 4, PAGE_W - 2 * P, ZONE_TOP + CARD_H + 6)
    zone(c, box, "z-train", "Huấn luyện và đánh giá (ngoại tuyến)")
    x = box.right - 6 - 9
    for slug in ("scikitlearn", "pytorch"):
        c.logo(slug, x, box.y + 3.2, 9)
        x -= 13
    model = g(lambda cc, x, y, w, h: stack(cc, x, y, w, h, facts.folds), 20, 13)
    specs: list[Spec] = [
        ("t-data", "N1", "DataSEC", "DataSED", g(clips, 24), False),
        ("t-dedup", "N2", "Tìm trùng", "chia tập", g(split_bar, 26), False),
        ("t-model", "N3", "Frame-MobileNet", f"học {facts.folds} phần", model, True),
        ("t-sebb", "N4–N5", "cSEBB", "chọn trên ngoài mẫu", g(posterior, 24),
         True),
        ("t-lbr", "N6", "Học LBR", "chéo lồng nhau", g(shift, 24), True),
        ("t-eval", "N7", "Đánh giá", "kiểm tra một lần", g(bars, 24), False),
    ]
    inner = Box(box.x + 2, box.y, box.w - 4, box.h)
    cards = slots(inner, len(specs), ZONE_TOP, gap=6)
    for b, spec in zip(cards, specs, strict=True):
        step_card(c, b, spec, strong=spec[0] == "t-lbr")
    flow(c, cards)
    return box, cards


def detection(c: Canvas, box: Box, facts: OverviewFacts) -> list[Box]:
    zone(c, box, "z-det", "1. Phát hiện sự kiện", align="center")
    c.logo("pytorch", box.right - 6 - 9, box.y + 3.2, 9)
    model = g(lambda cc, x, y, w, h: stack(cc, x, y, w, h, facts.folds), 20, 13)
    window = f"{facts.window_s:g}".replace(".", ",")
    specs: list[Spec] = [
        ("d-logmel", "1.1–1.4", "Log-mel", f"cửa sổ {window} s",
         g(grid(TINT["signal"], 6, 4), 22), False),
        ("d-model", "1.5–1.6", "Frame-MobileNet", f"{facts.folds} mô hình", model, True),
        ("d-sebb", "1.7–1.8", "cSEBB", "→ hộp sự kiện", g(posterior, 24), True),
        ("d-lbr", "1.9", "LBR", "dời biên, chấm lại", g(shift, 24), True),
        ("d-timeline", "1.10", "Dòng thời gian", "lớp · thời gian", g(events, 24), False),
    ]
    cards = slots(box, len(specs), ZONE_TOP)
    for b, spec in zip(cards, specs, strict=True):
        step_card(c, b, spec, strong=spec[0] == "d-lbr")
    flow(c, cards)
    return cards


def captioning(c: Canvas, box: Box, facts: OverviewFacts) -> list[Box]:
    zone(c, box, "z-cap", "2. Sinh mô tả", align="center")
    specs: list[Spec] = [
        ("c-template", "2.1–2.2", "Mô tả theo mẫu", "Việt · Anh", g(page, 13), False),
        ("c-check", "2.3", "Kiểm G1–G3", "trước khi lưu", g(checked, 22), False),
        ("c-doc", "2.4", "Tài liệu", "mô tả + sự kiện", g(table, 20), False),
        ("c-embed", "2.5", "BGE-M3", f"{facts.embedding_dim} chiều", embed, True),
    ]
    cards = slots(box, len(specs), ZONE_TOP)
    for b, spec in zip(cards, specs, strict=True):
        step_card(c, b, spec)
    flow(c, cards)
    return cards


def answering(c: Canvas, box: Box, facts: OverviewFacts) -> tuple[list[Box], Box]:
    zone(c, box, "z-qa", "3. Hỏi đáp (RAG)", align="center")
    row1: list[Spec] = [
        ("q-question", "3.1", "Câu hỏi", "Việt hoặc Anh", g(page, 13), False),
        ("q-llm", "3.2–3.3", facts.llm, "LLM: câu hỏi → bộ lọc", llm, True),
        ("q-embed", "3.4", "BGE-M3", "nhúng câu hỏi", embed, True),
        ("q-sql", "3.5–3.6", "Truy hồi", "SQL lọc + cosin", g(funnel, 24), False),
    ]
    row2: list[Spec] = [  # phải sang trái
        ("q-evidence", "3.7", "Bằng chứng", "sự kiện khớp bộ lọc", g(evidence, 24), False),
        ("q-answer", "3.8", "Câu trả lời", "theo mẫu, ≤ 3 bản ghi", g(page, 13), False),
    ]
    rag = {"q-embed": "R", "q-sql": "R", "q-evidence": "A", "q-answer": "G"}
    top_row = slots(box, len(row1), ZONE_TOP)
    bottom = list(reversed(slots(box, len(row1), ZONE_TOP + CARD_H + ROW_GAP)))[:len(row2)]
    for b, spec in zip(top_row, row1, strict=True):
        step_card(c, b, spec, rag=rag.get(spec[0], ""))
    for b, spec in zip(bottom, row2, strict=True):
        step_card(c, b, spec, rag=rag.get(spec[0], ""))
    flow(c, top_row)
    down(c, top_row[-1], bottom[0])
    flow(c, bottom)
    return top_row, bottom[-1]


def draw(facts: OverviewFacts, chain: ChainFacts) -> Canvas:
    del chain  # số mẫu, số dải mel chỉ có ở hình v2; giữ chữ ký để dùng chung manifest()
    if facts.recipe != "t2b":
        raise ValueError(f"hình ghi Frame-MobileNet (công thức t2b), manifest ghi {facts.recipe}")
    c = Canvas(PAGE_W, 0)
    train, tcards = training(c, facts)
    one_row = ZONE_TOP + CARD_H + 6
    two_rows = ZONE_TOP + 2 * CARD_H + ROW_GAP + 6
    top = train.bottom + 22
    x0 = P + SIDE_W + 8
    width = PAGE_W - P - SIDE_W - 8 - x0
    det = Box(x0, top, width, one_row)
    cap = Box(x0, det.bottom + ROW_GAP, width, one_row)
    qa = Box(x0, cap.bottom + ROW_GAP, width, two_rows)
    user = Box(P, top, SIDE_W, qa.bottom - top)
    store = Box(PAGE_W - P - SIDE_W, top, SIDE_W, qa.bottom - top)

    for k in (2, 3, 4):  # trọng số Frame-MobileNet, tham số cSEBB, bộ học LBR
        b = tcards[k]
        arrow(c, ((b.cx, b.bottom + 0.6), (b.cx, det.y - 0.6)), dash="2.4 1.6")
    c.text((tcards[1].cx + tcards[2].cx) / 2 - 8, train.bottom + 13, "trọng số, tham số đã khóa",
           size=LABEL, italic=True, anchor="middle", fill=MUTED, data_free="1")

    sides(c, user, store)
    dcards = detection(c, det, facts)
    ccards = captioning(c, cap, facts)
    qcards, answer = answering(c, qa, facts)

    arrow(c, ((user.right + 0.8, dcards[0].y + DY), (dcards[0].x - 0.8, dcards[0].y + DY)))
    last, first = dcards[-1], ccards[0]
    mid = det.bottom + ROW_GAP / 2
    arrow(c, ((last.cx, last.bottom + 0.8), (last.cx, mid), (first.cx, mid),
              (first.cx, first.y - 0.8)))
    arrow(c, ((ccards[-1].right + 0.8, ccards[-1].y + DY), (store.x - 0.8, ccards[-1].y + DY)))
    arrow(c, ((user.right + 0.8, qcards[0].y + DY), (qcards[0].x - 0.8, qcards[0].y + DY)))
    sql = qcards[-1]
    arrow(c, ((sql.right + 0.8, sql.y + DY), (store.x - 0.8, sql.y + DY)), both=True)
    y = answer.y + DY
    arrow(c, ((answer.x - 0.8, y), (user.right + 0.8, y)))
    c.text((user.right + answer.x) / 2 + 6, y - 3, "câu trả lời + bằng chứng", size=LABEL,
           italic=True, anchor="middle", fill=MUTED, data_free="1")

    c.height = footer(c, legend(c, qa.bottom + 6) + 1)
    if c.height > MAX_HEIGHT_CM * CM:
        raise ValueError(f"hình cao {c.height / CM:.2f} cm, vượt {MAX_HEIGHT_CM} cm")
    return c


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT_DIR)
    parser.add_argument("--dpi", type=int, default=400)
    parser.add_argument("--no-render", action="store_true", help="chỉ ghi SVG")
    args = parser.parse_args()
    facts, chain = collect_overview(), collect_chain()
    canvas = draw(facts, chain)
    args.output.mkdir(parents=True, exist_ok=True)
    svg_path = args.output / f"{STEM}.svg"
    svg_path.write_text(canvas.to_svg(TITLE, DESCRIPTION), encoding="utf-8")
    print(f"Đã ghi {svg_path} ({canvas.width / CM:.2f} × {canvas.height / CM:.2f} cm)")
    if not args.no_render:
        render(svg_path, args.output / f"{STEM}.png", args.output / f"{STEM}.pdf", args.dpi)
        (args.output / f"{STEM}.json").write_text(
            json.dumps(manifest(facts, chain, canvas, args.dpi), ensure_ascii=False, indent=2),
            encoding="utf-8")


if __name__ == "__main__":
    main()

"""Hình tổng quan hệ thống, bản mở rộng (Hình 1.1 của bản khóa luận v3): đủ từng bước.

Giữ kiểu của hình cũ (`scripts.build_system_overview`, `scripts.figure_glyphs`): khung nhóm nét
đứt, hộp có hình minh họa nhỏ, vàng nhạt là bước có tham số học được hoặc đã chọn rồi khóa, xám
nhạt là phép tính cố định. Khác hình cũ: mỗi chức năng có khung riêng và mỗi bước một hộp, đánh
số đúng như Chương 4 (N1–N7 ngoại tuyến; 1.1–1.10 phát hiện; 2.1–2.5 sinh mô tả; 3.1–3.8 hỏi
đáp). LBR, phần nhóm đề xuất, có viền đậm. Các bước của hỏi đáp mang nhãn khâu R, A, G của RAG.
Số liệu đọc từ mã và manifest (`scripts.system_overview_facts`, `scripts.operation_chain_facts`).

    .venv/Scripts/python.exe -m scripts.build_system_overview_v2

Ra: report/gon3_figures/o01v2_system_overview.{svg,png,pdf,json}.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Callable, Sequence
from itertools import pairwise
from pathlib import Path

from scripts.figure_glyphs import (
    ARROW,
    CM,
    FIXED,
    GRID,
    INK,
    LABEL,
    LEARNED,
    MUTED,
    PAGE_W,
    ROOT,
    TINT,
    Box,
    arrow,
    bars,
    browser,
    card,
    centered,
    clips,
    cylinder,
    events,
    funnel,
    grid,
    hline,
    n,
    page,
    posterior,
    render,
    split_bar,
    stack,
    table,
    wave,
    zone,
)
from scripts.operation_chain_facts import ChainFacts
from scripts.operation_chain_facts import collect as collect_chain
from scripts.svg_figure import Canvas
from scripts.system_overview_facts import OverviewFacts
from scripts.system_overview_facts import collect as collect_overview

OUT_DIR = ROOT / "report" / "gon3_figures"
STEM = "o01v2_system_overview"
MAX_HEIGHT_CM = 20.6
TITLE = "Tổng quan hệ thống, từng bước"
DESCRIPTION = ("Trên: bảy bước huấn luyện và đánh giá ngoại tuyến. Dưới: người dùng, ba chức năng "
               "(phát hiện, sinh mô tả, hỏi đáp RAG) với từng bước đánh số, và kho sự kiện.")
P = 6.0
CARD_H = 44.0
SIDE_W = 46.0
GAP = 5.0
ROW_GAP = 12.0
ZONE_TOP = 16.0  # chỗ cho tên khung
TOOLS = (("docker", "Docker"), ("pytest", "pytest"), ("ruff", "ruff"), ("vitest", "Vitest"))
TEXT_ONLY_TOOLS = "Playwright, Python"

Draw = Callable[[Canvas, Box], object]
Spec = tuple[str, str, str, str, Draw | None, bool]  # nút, số bước, tên, chú thích, hình, học


# ------------------------------------------------------------------ hình minh họa riêng
def windows(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Sóng âm và hai cửa sổ chồng nửa lên nhau."""
    wave(c, x, y + 4, w, h - 4, bars=18, sw=0.45)
    half = w * 0.62
    c.rect(x, y + 1, half, h - 1, stroke=INK, sw=0.6)
    c.rect(x + w - half, y, half, h - 1, stroke=MUTED, sw=0.6, dash="1.4 1")


def mean(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Ba vector xác suất gộp thành một."""
    bw = w * 0.38
    for k in range(3):
        grid(TINT["logit"], 4)(c, x, y + k * (h / 3), bw, h / 3 - 1.2)
    arrow(c, ((x + bw + 1.5, y + h / 2), (x + w - bw - 1.5, y + h / 2)))
    grid(TINT["logit"], 4)(c, x + w - bw, y + h / 3, bw, h / 3 - 1.2)


def triangles(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Hai trọng số tam giác chồng nhau trên trục thời gian."""
    hline(c, x, x + w, y + h, stroke=ARROW, sw=0.5)
    span = w * 0.66
    for k, stroke in enumerate((INK, MUTED)):
        x0 = x + k * (w - span)
        c.path(f"M{n(x0)},{n(y + h - 0.3 * h)} L{n(x0 + span / 2)},{n(y + 1)} "
               f"L{n(x0 + span)},{n(y + h - 0.3 * h)}", stroke=stroke, sw=0.6,
               dash=None if k == 0 else "1.4 1")


def shift(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Hộp sự kiện cũ (đứt nét) và hộp sau khi dời biên."""
    hline(c, x, x + w, y + h, stroke=ARROW, sw=0.5)
    c.rect(x + 0.08 * w, y + 1, 0.62 * w, h * 0.45, stroke=MUTED, sw=0.5, dash="1.2 0.9")
    c.rect(x + 0.3 * w, y + h * 0.55, 0.6 * w, h * 0.4, fill="#D9D9D9", stroke=GRID, sw=0.4)
    arrow(c, ((x + 0.1 * w, y + h * 0.75), (x + 0.27 * w, y + h * 0.75)))


def checked(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Văn bản có dấu kiểm."""
    page(c, x, y, w * 0.62, h)
    cx = x + w * 0.8
    c.path(f"M{n(cx - 3.5)},{n(y + h * 0.55)} L{n(cx - 1)},{n(y + h * 0.82)} "
           f"L{n(cx + 4)},{n(y + h * 0.2)}", stroke=INK, sw=0.9)


def ranked(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Danh sách kết quả: dòng đậm thỏa bộ lọc, dòng nhạt là kết quả lấp thêm."""
    rows = 5
    rh = h / rows
    for k in range(rows):
        fill = "#BFBFBF" if k < 2 else "#F2F2F2"
        c.rect(x, y + k * rh, w, rh - 0.9, fill=fill, stroke=GRID, sw=0.35)


def evidence(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Dòng thời gian, hai sự kiện bằng chứng được tô đậm."""
    hline(c, x, x + w, y + h, stroke=ARROW, sw=0.5)
    for a, b, row, fill in ((0.05, 0.3, 0, "#7F7F7F"), (0.4, 0.6, 1, "#D9D9D9"),
                            (0.68, 0.95, 2, "#7F7F7F")):
        c.rect(x + a * w, y + row * h / 3.2, (b - a) * w, h / 3.2 - 1.2, fill=fill, stroke=GRID,
               sw=0.4)


def embed(c: Canvas, b: Box) -> None:
    c.logo("huggingface", b.cx - 13, b.y + 7.5, 8)
    grid(TINT["signal"], 4)(c, b.cx - 3, b.y + 9, 16, 5)


def llm(c: Canvas, b: Box) -> None:
    c.logo("qwen", b.cx - 13, b.y + 7, 9)
    arrow(c, ((b.cx - 2.5, b.y + 11.5), (b.cx + 1.5, b.y + 11.5)))
    grid(TINT["feature"], 3)(c, b.cx + 3, b.y + 9, 10, 5)


# ------------------------------------------------------------------ bố cục
def slots(zone_box: Box, count: int, top: float, gap: float = GAP) -> list[Box]:
    width = (zone_box.w - 8 - gap * (count - 1)) / count
    return [Box(zone_box.x + 4 + k * (width + gap), zone_box.y + top, width, CARD_H)
            for k in range(count)]


def step_card(c: Canvas, box: Box, spec: Spec, *, rag: str = "", strong: bool = False) -> None:
    node, number, title, sub, draw, learned = spec
    with c.group(data_node=node):
        card(c, box, node, title, sub, draw, learned=learned)
        c.text(box.x + 2.5, box.y + 8.2, number, size=LABEL, bold=True, fill=INK, box=node)
        if rag:
            c.text(box.right - 2.5, box.y + 8.2, rag, size=LABEL, bold=True, fill=INK,
                   anchor="end", box=node)
        if strong:  # LBR: phần nhóm đề xuất
            c.rect(box.x - 1.1, box.y - 1.1, box.w + 2.2, box.h + 2.2, stroke=INK, sw=1.3,
                   rx=1.8)


def flow(c: Canvas, boxes: Sequence[Box], dy: float = 25.0) -> None:
    """Mũi tên giữa các hộp kề nhau, theo thứ tự trong danh sách (trái sang phải hoặc ngược)."""
    for a, b in pairwise(boxes):
        y = a.y + dy
        if b.x > a.x:
            arrow(c, ((a.right + 0.8, y), (b.x - 0.8, y)))
        else:
            arrow(c, ((a.x - 0.8, y), (b.right + 0.8, y)))


def down(c: Canvas, a: Box, b: Box) -> None:
    arrow(c, ((a.cx, a.bottom + 0.8), (a.cx, b.y - 0.8)))


def training(c: Canvas, facts: OverviewFacts) -> tuple[Box, list[Box]]:
    box = Box(P, 4, PAGE_W - 2 * P, ZONE_TOP + CARD_H + 6)
    zone(c, box, "z-train", "Huấn luyện và đánh giá (ngoại tuyến)")
    x = box.right - 6 - 9
    for slug in ("scikitlearn", "pytorch"):
        c.logo(slug, x, box.y + 3.2, 9)
        x -= 13
    model = centered(lambda cc, x, y, w, h: stack(cc, x, y, w, h, facts.folds), 22, 15, top=6)
    specs: list[Spec] = [
        ("t-data", "N1", "DataSEC", "DataSED", centered(clips, 24, 13), False),
        ("t-dedup", "N2", "Tìm trùng", "chia tập", centered(split_bar, 26, 14), False),
        ("t-model", "N3", "Frame-MobileNet", f"học {facts.folds} phần", model, True),
        ("t-oof", "N4", "Dự đoán", "ngoài mẫu", centered(posterior, 24, 14), False),
        ("t-sebb", "N5", "Chọn tham số", "cSEBB", centered(posterior, 24, 14), True),
        ("t-lbr", "N6", "Học LBR", "chéo lồng nhau", centered(shift, 24, 14), True),
        ("t-eval", "N7", "Đánh giá", "kiểm tra một lần", centered(bars, 24, 14), False),
    ]
    inner = Box(box.x + 2, box.y, box.w - 4, box.h)
    cards = slots(inner, len(specs), ZONE_TOP, gap=6)
    for b, spec in zip(cards, specs, strict=True):
        step_card(c, b, spec, strong=spec[0] == "t-lbr")
    flow(c, cards)
    return box, cards


def detection(c: Canvas, box: Box, facts: OverviewFacts, chain: ChainFacts) -> list[Box]:
    zone(c, box, "z-det", "1. Phát hiện sự kiện", align="center")
    c.logo("pytorch", box.right - 6 - 9, box.y + 3.2, 9)
    model = centered(lambda cc, x, y, w, h: stack(cc, x, y, w, h, facts.folds), 22, 15, top=6)
    window = f"{facts.window_s:g}".replace(".", ",")
    hop = f"{facts.hop_s:g}".replace(".", ",")
    row1: list[Spec] = [
        ("d-upload", "1.1", "Tải lên", "kiểm tra, SHA-256", centered(page, 15, 14), False),
        ("d-mono", "1.2", "Đơn kênh", f"{chain.sample_rate // 1000} kHz",
         centered(lambda cc, x, y, w, h: wave(cc, x, y, w, h, bars=16), 24, 13), False),
        ("d-window", "1.3", f"Cửa sổ {window} s", f"bước {hop} s", centered(windows, 24, 14),
         False),
        ("d-logmel", "1.4", "Log-mel", f"{chain.n_mels} dải", centered(grid(TINT["signal"], 6, 4),
                                                                      22, 14), False),
        ("d-model", "1.5", "Frame-MobileNet", f"{facts.folds} mô hình", model, True),
    ]
    row2: list[Spec] = [  # phải sang trái
        ("d-mean", "1.6", "Trung bình", f"{facts.folds} mô hình", centered(mean, 24, 14), False),
        ("d-merge", "1.7", "Ghép tam giác", "→ ma trận P", centered(triangles, 24, 14), False),
        ("d-sebb", "1.8", "cSEBB", "→ hộp sự kiện", centered(posterior, 24, 14), True),
        ("d-lbr", "1.9", "LBR", "dời biên, chấm lại", centered(shift, 24, 14), True),
        ("d-timeline", "1.10", "Dòng thời gian", "lớp · thời gian", centered(events, 24, 13,
                                                                                  top=7.3), False),
    ]
    top_row = slots(box, 5, ZONE_TOP)
    bottom_row = list(reversed(slots(box, 5, ZONE_TOP + CARD_H + ROW_GAP)))
    for b, spec in zip(top_row, row1, strict=True):
        step_card(c, b, spec)
    for b, spec in zip(bottom_row, row2, strict=True):
        step_card(c, b, spec, strong=spec[0] == "d-lbr")
    flow(c, top_row)
    down(c, top_row[-1], bottom_row[0])
    flow(c, bottom_row)
    return [*top_row, *bottom_row]


def captioning(c: Canvas, box: Box, facts: OverviewFacts) -> list[Box]:
    zone(c, box, "z-cap", "2. Sinh mô tả", align="center")
    specs: list[Spec] = [
        ("c-norm", "2.1", "Chuẩn hóa", "dòng thời gian", centered(events, 24, 13, top=7.3), False),
        ("c-template", "2.2", "Mô tả theo mẫu", "Việt · Anh, gộp lớp", centered(page, 15, 14),
         False),
        ("c-check", "2.3", "Kiểm G1–G3", "trước khi lưu", centered(checked, 22, 14), False),
        ("c-doc", "2.4", "Tài liệu", "mô tả + sự kiện", centered(table, 20, 14), False),
        ("c-embed", "2.5", "BGE-M3", f"{facts.embedding_dim} chiều", embed, True),
    ]
    cards = slots(box, 5, ZONE_TOP)
    for b, spec in zip(cards, specs, strict=True):
        step_card(c, b, spec)
    flow(c, cards)
    return cards


def answering(c: Canvas, box: Box, facts: OverviewFacts) -> tuple[list[Box], Box]:
    zone(c, box, "z-qa", "3. Hỏi đáp (RAG)", align="center")
    row1: list[Spec] = [
        ("q-question", "3.1", "Câu hỏi", "Việt hoặc Anh", centered(page, 15, 14), False),
        ("q-llm", "3.2", facts.llm, "câu hỏi → JSON", llm, True),
        ("q-filter", "3.3", "Bộ lọc F", "thẻ sửa được",
         centered(grid(TINT["feature"], 3), 22, 6, top=10), False),
        ("q-embed", "3.4", "BGE-M3", "nhúng câu hỏi", embed, True),
        ("q-sql", "3.5", "Truy vấn SQL", "lọc + cosin", centered(funnel, 26, 13), False),
    ]
    row2: list[Spec] = [  # phải sang trái
        ("q-ranked", "3.6", "10 kết quả", "thỏa F + bổ sung", centered(ranked, 18, 14), False),
        ("q-evidence", "3.7", "Bằng chứng", "sự kiện làm F đúng", centered(evidence, 24, 13),
         False),
        ("q-answer", "3.8", "Câu trả lời", "mẫu, ≤ 3 bản ghi", centered(page, 15, 14), False),
    ]
    rag = {"q-embed": "R", "q-sql": "R", "q-ranked": "R", "q-evidence": "A", "q-answer": "G"}
    top_row = slots(box, 5, ZONE_TOP)
    bottom = list(reversed(slots(box, 5, ZONE_TOP + CARD_H + ROW_GAP)))
    for b, spec in zip(top_row, row1, strict=True):
        step_card(c, b, spec, rag=rag.get(spec[0], ""))
    for b, spec in zip(bottom[:3], row2, strict=True):
        step_card(c, b, spec, rag=rag.get(spec[0], ""))
    out = bottom[3]
    with c.group(data_node="answer"):
        c.rect(out.x, out.y, out.w, out.h, fill=FIXED[0], stroke=FIXED[1], sw=0.6, rx=1.2,
               box_id="answer")
        table(c, out.cx - 11, out.y + 7, 22, 13)
        c.text(out.cx, out.y + 31, "Trả lời +", size=LABEL, anchor="middle", box="answer",
               fill=INK)
        c.text(out.cx, out.y + 31 + LABEL * 1.12, "bằng chứng", size=LABEL, anchor="middle",
               box="answer", fill=MUTED)
    flow(c, top_row)
    down(c, top_row[-1], bottom[0])
    flow(c, [*bottom[:3], out])
    return [*top_row, *bottom[:3]], out


def sides(c: Canvas, user: Box, store: Box) -> None:
    with c.group(data_node="user"):
        zone(c, user, "z-user", "Người dùng", align="center")
        browser(c, user.x + 5, user.y + 18, user.w - 10, 30)
        for k, word in enumerate(("Giao diện", "web")):
            c.text(user.cx, user.y + 58 + k * LABEL * 1.12, word, size=LABEL, anchor="middle",
                   box="z-user", fill=INK)
        for r, slugs in enumerate((("react", "typescript"), ("vite", "reactquery"))):
            for k, slug in enumerate(slugs):
                c.logo(slug, user.cx - 13 + k * 17, user.y + 72 + r * 14, 9)
        api_y = user.y + user.h / 2 + 30
        c.logo("fastapi", user.cx - 5, api_y, 10)
        c.text(user.cx, api_y + 20, "API", size=7.5, bold=True, fill=INK, anchor="middle",
               box="z-user")
    with c.group(data_node="store"):
        zone(c, store, "z-store", "Kho sự kiện", align="center")
        cylinder(c, store.cx - 16, store.y + 22, 32, 44)
        grid(TINT["signal"], 5)(c, store.cx - 12, store.y + 76, 24, 5)
        c.text(store.cx, store.y + 94, "PostgreSQL", size=LABEL, anchor="middle", box="z-store",
               fill=INK)
        c.text(store.cx, store.y + 102, "+ pgvector", size=LABEL, anchor="middle",
               box="z-store", fill=MUTED)


def legend(c: Canvas, y: float) -> float:
    c.rect(P, y, PAGE_W - 2 * P, 12, box_id="legend")
    base, x = y + 8.6, P + 2
    items = [
        (LEARNED, "tham số học được hoặc đã chọn, khóa sau huấn luyện"),
        (FIXED, "phép tính cố định"),
    ]
    for (fill, edge), text in items:
        c.rect(x, base - 6.4, 9, 6.4, fill=fill, stroke=edge, sw=0.6, rx=1)
        x += 12
        x += c.text(x, base, text, size=LABEL, box="legend", fill=MUTED) + 9
    c.rect(x, base - 6.4, 9, 6.4, fill=FIXED[0], stroke=INK, sw=1.3, rx=1)
    x += 12
    x += c.text(x, base, "LBR, phần nhóm đề xuất", size=LABEL, box="legend", fill=MUTED) + 9
    c.text(x, base, "R, A, G: ba khâu của RAG", size=LABEL, box="legend", fill=MUTED)
    return y + 13


def footer(c: Canvas, y: float) -> float:
    c.rect(P, y, PAGE_W - 2 * P, 12, box_id="footer")
    base, x = y + 9, P + 2
    x += c.text(x, base, "Công cụ:", size=LABEL, box="footer", fill=MUTED) + 5
    for slug, name in TOOLS:
        c.logo(slug, x, base - 6.8, 7.5)
        x += 10
        x += c.text(x, base, name, size=LABEL, box="footer", fill=MUTED) + 8
    c.text(x, base, TEXT_ONLY_TOOLS, size=LABEL, fill=MUTED, box="footer")
    return y + 13


def draw(facts: OverviewFacts, chain: ChainFacts) -> Canvas:
    if facts.recipe != "t2b":
        raise ValueError(f"hình ghi Frame-MobileNet (công thức t2b), manifest ghi {facts.recipe}")
    c = Canvas(PAGE_W, 0)
    train, tcards = training(c, facts)
    two_rows = ZONE_TOP + 2 * CARD_H + ROW_GAP + 6
    one_row = ZONE_TOP + CARD_H + 6
    top = train.bottom + 22
    x0 = P + SIDE_W + 8
    width = PAGE_W - P - SIDE_W - 8 - x0
    det = Box(x0, top, width, two_rows)
    cap = Box(x0, det.bottom + ROW_GAP, width, one_row)
    qa = Box(x0, cap.bottom + ROW_GAP, width, two_rows)
    user = Box(P, top, SIDE_W, qa.bottom - top)
    store = Box(PAGE_W - P - SIDE_W, top, SIDE_W, qa.bottom - top)

    for k in (2, 4, 5):  # trọng số và tham số đã khóa đi xuống chức năng phát hiện
        b = tcards[k]
        arrow(c, ((b.cx, b.bottom + 0.6), (b.cx, det.y - 0.6)), dash="2.4 1.6")
    c.text(tcards[3].cx, train.bottom + 13, "trọng số, tham số đã khóa", size=LABEL,
           italic=True, anchor="middle", fill=MUTED, data_free="1")

    sides(c, user, store)
    dcards = detection(c, det, facts, chain)
    ccards = captioning(c, cap, facts)
    qcards, out = answering(c, qa, facts)

    dy = 25.0
    arrow(c, ((user.right + 0.8, dcards[0].y + dy), (dcards[0].x - 0.8, dcards[0].y + dy)))
    down(c, dcards[-1], ccards[0])
    arrow(c, ((ccards[-1].right + 0.8, ccards[-1].y + dy),
              (store.x - 0.8, ccards[-1].y + dy)))
    arrow(c, ((user.right + 0.8, qcards[0].y + dy), (qcards[0].x - 0.8, qcards[0].y + dy)))
    sql = qcards[4]
    arrow(c, ((sql.right + 0.8, sql.y + dy), (store.x - 0.8, sql.y + dy)), both=True)
    arrow(c, ((out.x - 0.8, out.y + dy), (user.right + 0.8, out.y + dy)))

    c.height = footer(c, legend(c, qa.bottom + 6) + 1)
    if c.height > MAX_HEIGHT_CM * CM:
        raise ValueError(f"hình cao {c.height / CM:.2f} cm, vượt {MAX_HEIGHT_CM} cm")
    return c


def manifest(facts: OverviewFacts, chain: ChainFacts, canvas: Canvas, dpi: int) -> dict:
    from dataclasses import asdict

    from ml.provenance import git_state

    values = asdict(facts)
    values["routes"] = sorted("{} {} {}".format(*r) for r in facts.routes)
    return {
        "git": git_state(ROOT),
        "size_cm": [round(canvas.width / CM, 2), round(canvas.height / CM, 2)],
        "dpi": dpi,
        "icons": "report/assets/tech_icons (Simple Icons 16.38.1, CC0)",
        "facts": values,
        "chain": asdict(chain),
    }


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

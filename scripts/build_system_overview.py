"""Hình tổng quan hệ thống (Hình 1.1 của bản khóa luận tinh gọn) và bản HTML tương tác.

Kiểu hình bài báo (`scripts.figure_glyphs`): trên là quy trình huấn luyện và đánh giá ngoại
tuyến; dưới là phần phục vụ gồm người dùng, API, hai luồng (phân tích bản ghi, hỏi đáp) và kho sự
kiện; trọng số và tham số đi xuống phần phục vụ theo mũi tên nét đứt. Chỉ ghi từ khóa, logo và
hình minh họa nhỏ; chi tiết từng bước nằm ở bản HTML. Số liệu đọc từ mã và manifest
(`scripts.system_overview_facts`).

    .venv/Scripts/python.exe -m scripts.build_system_overview

Ra: report/gon_figures/o01_system_overview.{svg,png,pdf,json} và
report/so_do_tong_quan_he_thong.html.
"""

from __future__ import annotations

import argparse
import json
import sys
from itertools import pairwise
from pathlib import Path

from scripts.figure_glyphs import (
    CM,
    FIXED,
    INK,
    LABEL,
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
    page,
    posterior,
    render,
    split_bar,
    stack,
    table,
    zone,
)
from scripts.svg_figure import Canvas, text_width
from scripts.system_overview_facts import OverviewFacts, collect

OUT_DIR = ROOT / "report" / "gon_figures"
STEM = "o01_system_overview"
HTML_OUT = ROOT / "report" / "so_do_tong_quan_he_thong.html"
MAX_HEIGHT_CM = 20.6  # vùng chữ cao 23,7 cm, chừa chỗ cho chú thích và ghi chú
TITLE = "Tổng quan hệ thống"
DESCRIPTION = ("Trên: huấn luyện và đánh giá ngoại tuyến. Dưới: người dùng, API, luồng phân tích "
               "bản ghi, luồng hỏi đáp và kho sự kiện; trọng số đã khóa đi xuống phần phục vụ.")
P = 6.0
CARD_H = 44.0
TOOLS = (("docker", "Docker"), ("pytest", "pytest"), ("ruff", "ruff"), ("vitest", "Vitest"))
TEXT_ONLY_TOOLS = "Playwright, Python"  # không có logo theo chính sách nhãn hiệu


def row(c: Canvas, zone_box: Box, specs, gap: float, top: float = 16.0) -> list[Box]:
    """Các hộp cùng cỡ xếp ngang trong một vùng; mỗi hộp là một nút của bản tương tác."""
    width = (zone_box.w - 2 * 4 - gap * (len(specs) - 1)) / len(specs)
    boxes = []
    for k, (node, title, sub, draw, learned) in enumerate(specs):
        box = Box(zone_box.x + 4 + k * (width + gap), zone_box.y + top, width, CARD_H)
        with c.group(data_node=node):
            card(c, box, node, title, sub, draw, learned=learned)
        boxes.append(box)
    return boxes


def chain(c: Canvas, boxes: list[Box], dy: float, flow: str, steps: list[str]) -> None:
    for (a, b), step in zip(pairwise(boxes), steps, strict=True):
        with c.group(class_="edge", data_flow=flow, data_step=step):
            arrow(c, ((a.right + 0.8, a.y + dy), (b.x - 0.8, a.y + dy)))


def edge(c: Canvas, pts, flow: str, step: str, **kw) -> None:
    with c.group(class_="edge", data_flow=flow, data_step=step):
        arrow(c, pts, **kw)


def training(c: Canvas, facts: OverviewFacts) -> tuple[Box, list[Box]]:
    box = Box(P, 4, PAGE_W - 2 * P, 65)
    zone(c, box, "z-train", "Huấn luyện và đánh giá (ngoại tuyến)")
    x = box.right - 6 - 9
    for slug in ("scikitlearn", "pytorch"):
        c.logo(slug, x, box.y + 3.2, 9)
        x -= 13
    cards = row(c, Box(box.x + 2, box.y, box.w - 4, box.h), (
        ("t-data", "DataSEC", "DataSED", centered(clips, 40, 14), False),
        ("t-dedup", "Tìm trùng", "chia tập", centered(split_bar, 32, 14), False),
        ("t-model", "Frame-MobileNet", f"huấn luyện {facts.folds} phần",
         centered(lambda cc, x, y, w, h: stack(cc, x, y, w, h, facts.folds), 26, 16, top=5.5),
         True),
        ("t-post", "cSEBB · LBR", "học ngoài mẫu", centered(posterior, 26, 14), True),
        ("t-eval", "Đánh giá", "kiểm tra một lần", centered(bars, 26, 14), False),
    ), gap=10)
    chain(c, cards, 22, "research", ["R1", "R2", "R2", "R3"])
    return box, cards


def upload(c: Canvas, box: Box, facts: OverviewFacts) -> list[Box]:
    zone(c, box, "z-up", "Phân tích bản ghi")
    c.logo("pytorch", box.right - 6 - 9, box.y + 3.2, 9)

    def embed(cc: Canvas, b: Box) -> None:
        cc.logo("huggingface", b.x + 4, b.y + 9.5, 8)
        grid(TINT["signal"], 6)(cc, b.x + 15, b.y + 11, b.w - 19, 5)

    cards = row(c, box, (
        ("u-logmel", "Log-mel", "", centered(grid(TINT["signal"], 8, 5), 26, 15), False),
        ("u-sed", "SED", f"{facts.folds} mô hình",
         centered(lambda cc, x, y, w, h: stack(cc, x, y, w, h, facts.folds), 24, 16, top=5.5),
         True),
        ("u-post", "cSEBB", "LBR", centered(posterior, 27, 15), True),
        ("u-timeline", "Dòng", "thời gian", centered(events, 27, 14, top=7.3), False),
        ("u-caption", "Mô tả", "Việt · Anh", centered(page, 18, 14), False),
        ("u-embed", "BGE-M3", "", embed, True),
    ), gap=7)
    chain(c, cards, 14, "upload", ["4"] * 5)
    return cards


def query(c: Canvas, box: Box, facts: OverviewFacts) -> list[Box]:
    zone(c, box, "z-qu", "Hỏi đáp (RAG)")

    def llm(cc: Canvas, b: Box) -> None:
        cc.logo("qwen", b.cx - 15, b.y + 8, 10)
        arrow(cc, ((b.cx - 2.5, b.y + 13), (b.cx + 1.5, b.y + 13)))
        grid(TINT["feature"], 3)(cc, b.cx + 3, b.y + 10, 12, 6)

    cards = row(c, box, (
        ("q-question", "Câu hỏi", "", centered(page, 18, 13), False),
        ("q-llm", "llama.cpp", facts.llm, llm, True),
        ("q-filter", "Bộ lọc", "lớp · thời gian", centered(grid(TINT["feature"], 3), 24, 6,
                                                            top=10.5), False),
        ("q-retrieval", "Truy hồi lai", "lọc + cosine", centered(funnel, 31, 13), False),
    ), gap=9)
    chain(c, cards, 14, "query", ["B", "C", "D"])
    return cards


def sides(c: Canvas, user: Box, api: Box, store: Box) -> None:
    with c.group(data_node="user"):
        zone(c, user, "z-user", "Người dùng", align="center")
        browser(c, user.x + 5, user.y + 20, user.w - 10, 34)
        c.text(user.cx, user.y + 64, "Giao diện web", size=LABEL, anchor="middle", box="z-user",
               fill=INK)
        for r, slugs in enumerate((("react", "typescript"), ("vite", "reactquery"))):
            for k, slug in enumerate(slugs):
                c.logo(slug, user.cx - 13 + k * 17, user.y + 74 + r * 15, 9)
    with c.group(data_node="api"):
        zone(c, api, "z-api")
        c.logo("fastapi", api.cx - 5, api.y + 58, 10)
        c.text(api.cx, api.y + 78, "API", size=7.5, bold=True, fill=INK, anchor="middle",
               box="z-api")
    with c.group(data_node="store"):
        zone(c, store, "z-store", "Kho sự kiện", align="center")
        cylinder(c, store.cx - 17, store.y + 22, 34, 46)
        grid(TINT["signal"], 6)(c, store.cx - 12, store.y + 78, 24, 5)
        c.text(store.cx, store.y + 96, "PostgreSQL", size=LABEL, anchor="middle",
               box="z-store", fill=INK)
        c.text(store.cx, store.y + 104, "+ pgvector", size=LABEL, anchor="middle",
               box="z-store", fill=MUTED)


def answer(c: Canvas, qu: Box) -> tuple[Box, float]:
    lane = qu.bottom + 18
    text = "Câu trả lời + bằng chứng"
    width = 4 + 22 + 5 + text_width(text, LABEL) + 5
    box = Box(qu.x + (qu.w - width) / 2 - 20, lane - 10, width, 20)
    with c.group(data_node="answer"):
        c.rect(box.x, box.y, box.w, box.h, fill=FIXED[0], stroke=FIXED[1], sw=0.6, rx=1.2,
               box_id="answer")
        table(c, box.x + 4, box.y + 3.5, 22, 13)
        c.text(box.x + 31, lane + 2.4, text, size=LABEL, box="answer", fill=INK)
    return box, lane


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


def draw(facts: OverviewFacts) -> Canvas:
    if facts.recipe != "t2b":
        raise ValueError(f"hình ghi Frame-MobileNet (công thức t2b), manifest ghi {facts.recipe}")
    c = Canvas(PAGE_W, 0)
    train, tcards = training(c, facts)
    top = 85.0
    user = Box(P, top, 56, 138)
    api = Box(user.right + 12, top, 20, 138)
    store = Box(PAGE_W - P - 54.4, top, 54.4, 138)
    width = store.x - 10 - (api.right + 10)
    up = Box(api.right + 10, top, width, 65)
    qu = Box(up.x, up.bottom + 8, width, 65)

    for k in (2, 3):  # trọng số và tham số đã khóa đi xuống luồng phân tích
        b = tcards[k]
        edge(c, ((b.cx, b.bottom + 0.6), (b.cx, up.y - 0.6)), "locked", "R4", dash="2.4 1.6")
    c.text((tcards[2].cx + tcards[3].cx) / 2, train.bottom + 10, "trọng số đã khóa", size=LABEL,
           italic=True, anchor="middle", fill=MUTED, data_free="1")

    sides(c, user, api, store)
    ucards = upload(c, up, facts)
    qcards = query(c, qu, facts)
    ans, lane = answer(c, qu)

    uy, qy = ucards[0].y + 14, qcards[0].y + 14
    edge(c, ((user.right + 0.8, uy), (api.x - 0.8, uy)), "upload", "1 2 7", both=True)
    edge(c, ((api.right + 0.8, uy), (ucards[0].x - 0.8, uy)), "upload", "3")
    edge(c, ((ucards[-1].right + 0.8, uy), (store.x - 0.8, uy)), "upload", "5 6")
    edge(c, ((user.right + 0.8, qy), (api.x - 0.8, qy)), "query", "A C D G", both=True)
    edge(c, ((api.right + 0.8, qy), (qcards[0].x - 0.8, qy)), "query", "A")
    edge(c, ((qcards[-1].right + 0.8, qy), (store.x - 0.8, qy)), "query", "F", both=True)
    last = qcards[-1]
    edge(c, ((last.cx, last.bottom + 0.6), (last.cx, lane), (ans.right + 0.8, lane)), "query",
         "G")
    edge(c, ((ans.x - 0.8, lane), (api.cx, lane), (api.cx, api.bottom + 0.8)), "query", "G")

    c.height = footer(c, ans.bottom + 6)
    if c.height > MAX_HEIGHT_CM * CM:
        raise ValueError(f"hình cao {c.height / CM:.2f} cm, vượt {MAX_HEIGHT_CM} cm")
    return c


def manifest(facts: OverviewFacts, canvas: Canvas, dpi: int) -> dict:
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
    }


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT_DIR)
    parser.add_argument("--html", type=Path, default=HTML_OUT)
    parser.add_argument("--dpi", type=int, default=400)
    parser.add_argument("--no-render", action="store_true", help="chỉ ghi SVG và HTML")
    args = parser.parse_args()
    from scripts.system_overview_html import build_html

    facts = collect()
    canvas = draw(facts)
    svg = canvas.to_svg(TITLE, DESCRIPTION)
    args.output.mkdir(parents=True, exist_ok=True)
    svg_path = args.output / f"{STEM}.svg"
    svg_path.write_text(svg, encoding="utf-8")
    args.html.write_text(build_html(svg, facts), encoding="utf-8")
    print(f"Đã ghi {svg_path} ({canvas.width / CM:.2f} × {canvas.height / CM:.2f} cm) "
          f"và {args.html}")
    if not args.no_render:
        render(svg_path, args.output / f"{STEM}.png", args.output / f"{STEM}.pdf", args.dpi)
        (args.output / f"{STEM}.json").write_text(
            json.dumps(manifest(facts, canvas, args.dpi), ensure_ascii=False, indent=2),
            encoding="utf-8")


if __name__ == "__main__":
    main()

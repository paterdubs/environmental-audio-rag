"""Hình tổng quan hệ thống bản rút gọn: luồng chính của ba chức năng và chu trình huấn luyện.

Khác hình v2/v3: chỉ giữ bước chính (bước phụ gộp theo khoảng số, số hiệu vẫn khớp Chương 4),
vẽ đúng chỗ rẽ nhánh và hợp nhánh của dữ liệu:

- Huấn luyện: chia tập rẽ hai nhánh (train/dev đi huấn luyện, tập kiểm tra giữ riêng đến bước
  đánh giá); bước đánh giá nhận hai đầu vào (hệ đã khóa và tập kiểm tra). Trọng số, tham số
  cSEBB và bộ LBR đã khóa đi xuống đúng bước dùng chúng khi phục vụ (nét đứt).
- Phát hiện và sinh mô tả là một khối (một bản ghi đi qua cả hai): dòng thời gian rẽ hai nhánh
  (vào bước mô tả và vào tài liệu); tài liệu nhận hai đầu vào (mô tả + sự kiện,
  `ml.retrieval.document_builder.build_document`); mô tả trả về người dùng và đi tiếp vào kho.
- Hỏi đáp là khối riêng: câu hỏi rẽ hai nhánh (LLM đổi thành bộ lọc F; BGE-M3 đổi thành vectơ),
  hai nhánh hợp lại ở bước truy hồi (`services/api/app/retrieval.py`: `_parse`,
  `inference.embed`, `store.search(filters, vector)`), rồi bằng chứng (A) và câu trả lời theo
  mẫu (G) trả về người dùng. LLM chỉ ở bước hiểu câu hỏi.

Ba kiểu vẽ cùng bố cục: a (chữ, kiểu bài báo; bản chính), b (có hình minh họa nhỏ),
c (khối tô màu theo chức năng). Số liệu đọc từ mã và manifest.

    .venv/Scripts/python.exe -m scripts.build_system_overview_v4 [--style a b c]

Ra: report/gon4_figures/o01v4{a,b,c}_system_overview.{svg,png,pdf,json}.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from scripts.build_system_overview_v2 import checked, evidence, footer, manifest, shift
from scripts.figure_glyphs import (
    ARROW,
    CM,
    FIXED,
    INK,
    LABEL,
    LEAD,
    LEARNED,
    MUTED,
    PAGE_W,
    ROOT,
    TINT,
    ZONE_EDGE,
    Box,
    arrow,
    bars,
    browser,
    clips,
    cylinder,
    events,
    funnel,
    grid,
    n,
    page,
    posterior,
    render,
    split_bar,
    stack,
    table,
)
from scripts.operation_chain_facts import ChainFacts
from scripts.operation_chain_facts import collect as collect_chain
from scripts.svg_figure import Canvas, text_width
from scripts.system_overview_facts import OverviewFacts
from scripts.system_overview_facts import collect as collect_overview

OUT_DIR = ROOT / "report" / "gon4_figures"
TITLE = "Tổng quan hệ thống"
DESCRIPTION = ("Trên: chu trình huấn luyện và đánh giá ngoại tuyến. Giữa: khối phân tích bản ghi "
               "(phát hiện sự kiện, sinh mô tả). Dưới: hỏi đáp RAG, khối riêng. Hai bên: người "
               "dùng và kho sự kiện.")
P = 6.0
SIDE_W = 44.0
SIDE_GAP = 9.0
MID_X = P + SIDE_W + SIDE_GAP
MID_W = PAGE_W - 2 * P - 2 * SIDE_W - 2 * SIDE_GAP
STORE_X = PAGE_W - P - SIDE_W
TITLE_ROW = 13.0  # chỗ cho tên khung
GLYPH_TOP = 10.0
DASH = "2.4 1.6"
DOT_R = 1.7

Zone = tuple[str, str | None, str | None, float, str]  # nền, viền, nét đứt, độ dày viền, màu tên
Draw = Callable[[Canvas, Box], None]


@dataclass(frozen=True)
class Theme:
    key: str
    card_h: float
    glyphs: bool
    clean: bool  # bỏ số hiệu bước, chú giải và dải công cụ
    fixed: tuple[str, str]
    learned: tuple[str, str]
    train: Zone
    block: Zone  # khung chung của phát hiện + sinh mô tả
    band: Zone  # hai dải bên trong khung chung
    qa: Zone
    side: Zone


_DASHED: Zone = ("#FFFFFF", ZONE_EDGE, "3 2", 0.6, INK)
THEMES = {
    "a": Theme("a", 32.0, False, False, FIXED, LEARNED, _DASHED, ("#FFFFFF", "#404040", None, 1.0, INK),
               ("none", ZONE_EDGE, "3 2", 0.5, INK), _DASHED, _DASHED),
    "b": Theme("b", 44.0, True, False, FIXED, LEARNED, _DASHED, ("#FFFFFF", "#404040", None, 1.0, INK),
               ("none", ZONE_EDGE, "3 2", 0.5, INK), _DASHED, _DASHED),
    "d": Theme("d", 44.0, True, True, FIXED, LEARNED, _DASHED,
               ("#FFFFFF", "#404040", None, 1.0, INK),
               ("none", ZONE_EDGE, "3 2", 0.5, INK), _DASHED, _DASHED),
    "c": Theme("c", 32.0, False, False, ("#FFFFFF", "#7F7F7F"), LEARNED,
               ("#F2F2F2", "#A6A6A6", None, 0.6, INK),
               ("#D5E2F0", "#4F739A", None, 0.9, "#1F3B5C"),
               ("#EEF3F9", None, None, 0.0, "#1F3B5C"),
               ("#FBEEDC", "#B98232", None, 0.9, "#5E3F12"),
               ("#F7F7F7", "#A6A6A6", None, 0.6, INK)),
}


# ------------------------------------------------------------------ hình nhỏ (kiểu b)
def g(glyph, w: float, h: float = 11.0) -> Draw:
    return lambda c, b: glyph(c, b.cx - w / 2, b.y + GLYPH_TOP, w, h)


def embed(c: Canvas, b: Box) -> None:
    c.logo("huggingface", b.cx - 13, b.y + GLYPH_TOP, 8)
    grid(TINT["signal"], 4)(c, b.cx - 3, b.y + GLYPH_TOP + 1.5, 16, 5)


def llm(c: Canvas, b: Box) -> None:
    c.logo("qwen", b.cx - 13, b.y + GLYPH_TOP - 0.5, 9)
    arrow(c, ((b.cx - 2.5, b.y + GLYPH_TOP + 4), (b.cx + 1.5, b.y + GLYPH_TOP + 4)))
    grid(TINT["feature"], 3)(c, b.cx + 3, b.y + GLYPH_TOP + 1.5, 10, 5)


# ------------------------------------------------------------------ bước, khung, nối
@dataclass(frozen=True)
class Step:
    node: str
    number: str
    title: str
    sub: str
    glyph: Draw | None = None
    learned: bool = False
    tag: str = ""  # khâu R, A, G của RAG
    strong: bool = False  # LBR: phần nhóm đề xuất


def step(c: Canvas, th: Theme, box: Box, s: Step) -> None:
    fill, edge = th.learned if s.learned else th.fixed
    with c.group(data_node=s.node):
        c.rect(box.x, box.y, box.w, box.h, fill=fill, stroke=edge, sw=0.6, rx=1.2,
               box_id=s.node)
        if th.glyphs and s.glyph:
            s.glyph(c, box)
        rows = [(t, ink) for t, ink in ((s.title, INK), (s.sub, MUTED)) if t]
        for t, _ in rows:
            if text_width(t, LABEL) > box.w - 3:
                raise ValueError(f"'{t}' rộng hơn hộp {s.node}")
        top = 22.0 if th.glyphs else 10.0
        block = len(rows) * LABEL * LEAD
        base = box.y + top + (box.h - top - block) / 2 + 0.78 * LABEL
        for i, (t, ink) in enumerate(rows):
            c.text(box.cx, base + i * LABEL * LEAD, t, size=LABEL, anchor="middle",
                   box=s.node, fill=ink)
        if not th.clean:
            c.text(box.x + 2.5, box.y + 8, s.number, size=LABEL, bold=True, fill=INK,
                   box=s.node)
        if s.tag:
            c.text(box.right - 2.5, box.y + 8, s.tag, size=LABEL, bold=True, fill=INK,
                   anchor="end", box=s.node)
        if s.strong:
            c.rect(box.x - 1.1, box.y - 1.1, box.w + 2.2, box.h + 2.2, stroke=INK, sw=1.3,
                   rx=1.8)


def frame(c: Canvas, box: Box, zid: str, style: Zone) -> None:
    fill, edge, dash, sw, _ = style
    c.rect(box.x, box.y, box.w, box.h, fill=fill, stroke=edge, sw=sw, rx=2, dash=dash,
           box_id=zid)


def name(c: Canvas, box: Box, zid: str, style: Zone, text: str, align: str = "left") -> None:
    x, anchor = {"left": (box.x + 5, "start"), "center": (box.cx, "middle"),
                 "right": (box.right - 5, "end")}[align]
    c.text(x, box.y + 10, text, size=8, bold=True, fill=style[4], anchor=anchor, box=zid)


def line(c: Canvas, pts) -> None:
    c.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts), stroke=ARROW, sw=0.6)


def dot(c: Canvas, x: float, y: float) -> None:
    c.circle(x, y, DOT_R, fill=ARROW)


def note(c: Canvas, x: float, y: float, text: str, anchor: str = "start") -> None:
    c.text(x, y, text, size=LABEL, italic=True, anchor=anchor, fill=MUTED, data_free="1")


def row(area: Box, count: int, top: float, h: float, gap: float, inset: float = 4.0
        ) -> list[Box]:
    w = (area.w - 2 * inset - gap * (count - 1)) / count
    return [Box(area.x + inset + k * (w + gap), area.y + top, w, h) for k in range(count)]


def mid(b: Box) -> float:
    return b.y + b.h / 2


# ------------------------------------------------------------------ nội dung từng bước
def train_steps(f: OverviewFacts) -> list[Step]:
    model = g(lambda cc, x, y, w, h: stack(cc, x, y, w, h, f.folds), 20, 12)
    return [
        Step("t-data", "N1", "DataSEC", "DataSED", g(clips, 24)),
        Step("t-split", "N2", "Tìm trùng", "chia tập", g(split_bar, 26)),
        Step("t-model", "N3", "Frame-MobileNet", f"học {f.folds} phần", model, True),
        Step("t-oof", "N4", "Dự đoán", "ngoài mẫu", g(posterior, 24)),
        Step("t-sebb", "N5", "Chọn cSEBB", "trên ngoài mẫu", g(posterior, 24), True),
        Step("t-lbr", "N6", "Học LBR", "chéo lồng nhau", g(shift, 24), True, strong=True),
        Step("t-eval", "N7", "Đánh giá", "kiểm tra một lần", g(bars, 24)),
    ]


def detect_steps(f: OverviewFacts, chain: ChainFacts) -> list[Step]:
    model = g(lambda cc, x, y, w, h: stack(cc, x, y, w, h, f.folds), 20, 12)
    return [
        Step("d-prep", "1.1–1.4", "Tiền xử lý", f"{chain.sample_rate // 1000} kHz, log-mel",
             g(grid(TINT["signal"], 6, 4), 22)),
        Step("d-model", "1.5–1.7", "Frame-MobileNet", f"{f.folds} mô hình", model, True),
        Step("d-sebb", "1.8", "cSEBB", "→ hộp sự kiện", g(posterior, 24), True),
        Step("d-lbr", "1.9", "LBR", "dời biên, chấm lại", g(shift, 24), True, strong=True),
        Step("d-timeline", "1.10", "Dòng thời gian", "lớp · thời gian", g(events, 24)),
    ]


def caption_steps(f: OverviewFacts) -> list[Step]:
    return [
        Step("c-caption", "2.1–2.3", "Mô tả theo mẫu", "Việt · Anh, kiểm G1–G3",
             g(checked, 22)),
        Step("c-doc", "2.4", "Tài liệu", "mô tả + sự kiện", g(table, 20)),
        Step("c-embed", "2.5", "BGE-M3", f"{f.embedding_dim} chiều", embed, True),
    ]


def qa_steps(f: OverviewFacts) -> dict[str, Step]:
    return {
        "question": Step("q-question", "3.1", "Câu hỏi", "Việt hoặc Anh", g(page, 13)),
        "llm": Step("q-llm", "3.2–3.3", f"{f.llm} (LLM)", "câu hỏi → bộ lọc F", llm, True),
        "embed": Step("q-embed", "3.4", "BGE-M3", "câu hỏi → vectơ", embed, True, "R"),
        "sql": Step("q-sql", "3.5–3.6", "Truy hồi", "SQL lọc F + cosin", g(funnel, 24),
                    tag="R"),
        "evidence": Step("q-evidence", "3.7", "Bằng chứng", "sự kiện làm F đúng",
                         g(evidence, 24), tag="A"),
        "answer": Step("q-answer", "3.8", "Câu trả lời", "theo mẫu, ≤ 3 bản ghi", g(page, 13),
                       tag="G"),
    }


# ------------------------------------------------------------------ bố cục
@dataclass(frozen=True)
class Layout:
    train: Box
    tcards: list[Box]
    block: Box
    band1: Box
    band2: Box
    bus_y: float
    dcards: list[Box]
    ccards: list[Box]
    qa: Box
    q: dict[str, Box]
    user: Box
    store: Box


def layout(th: Theme) -> Layout:
    ch = th.card_h
    train = Box(P, 4, PAGE_W - 2 * P, 24 + ch + 6)
    tcards = row(train, 7, 24, ch, gap=7, inset=3)
    top = train.bottom + 26
    band_h = TITLE_ROW + ch + 5
    band1 = Box(MID_X + 3, top + 14, MID_W - 6, band_h)
    bus_y = band1.bottom + 4
    band2 = Box(MID_X + 3, bus_y + 4, MID_W - 6, band_h)
    block = Box(MID_X, top, MID_W, band2.bottom + 3 - top)
    dcards = row(band1, 5, TITLE_ROW, ch, gap=8)
    ccards = row(band2, 3, TITLE_ROW, ch, gap=20)
    qa = Box(MID_X, block.bottom + 12, MID_W, TITLE_ROW + 3 + 3 * ch + 18 + 6)
    row_a = TITLE_ROW + 3
    row_b = row_a + ch + 8
    row_c = row_b + ch + 10
    centre = row_a + (ch + 8) / 2
    col = row(qa, 3, 0, ch, gap=20)

    def at(k: int, y: float) -> Box:
        return Box(col[k].x, qa.y + y, col[k].w, ch)

    q = {"question": at(0, centre), "llm": at(1, row_a), "embed": at(1, row_b),
         "sql": at(2, centre), "evidence": at(2, row_c), "answer": at(1, row_c)}
    user = Box(P, top, SIDE_W, qa.bottom - top)
    store = Box(STORE_X, top, SIDE_W, qa.bottom - top)
    return Layout(train, tcards, block, band1, band2, bus_y, dcards, ccards, qa, q, user, store)


# ------------------------------------------------------------------ các phần của hình
def backgrounds(c: Canvas, th: Theme, lay: Layout) -> None:
    frame(c, lay.train, "z-train", th.train)
    frame(c, lay.block, "z-analysis", th.block)
    frame(c, lay.band1, "z-detect", th.band)
    frame(c, lay.band2, "z-caption", th.band)
    frame(c, lay.qa, "z-qa", th.qa)
    frame(c, lay.user, "z-user", th.side)
    frame(c, lay.store, "z-store", th.side)


def names(c: Canvas, th: Theme, lay: Layout) -> None:
    name(c, lay.train, "z-train", th.train, "Huấn luyện và đánh giá (ngoại tuyến)")
    name(c, lay.block, "z-analysis", th.block, "Phân tích bản ghi")
    name(c, lay.band1, "z-detect", th.band, "1. Phát hiện sự kiện")
    name(c, lay.band2, "z-caption", th.band, "2. Sinh mô tả", align="right")
    name(c, lay.qa, "z-qa", th.qa, "3. Hỏi đáp (RAG)")
    name(c, lay.user, "z-user", th.side, "Người dùng", align="center")
    name(c, lay.store, "z-store", th.side, "Kho sự kiện", align="center")
    if th.glyphs:
        x = lay.train.right - 6 - 9
        for slug in ("scikitlearn", "pytorch"):
            c.logo(slug, x, lay.train.y + 3.2, 9)
            x -= 13


def training_flow(c: Canvas, lay: Layout) -> None:
    t = lay.tcards
    for a, b in zip(t[:-1], t[1:], strict=True):
        arrow(c, ((a.right + 0.8, mid(a)), (b.x - 0.8, mid(b))))
    lane = lay.train.y + 17  # tập kiểm tra giữ riêng, chỉ dùng ở bước đánh giá
    arrow(c, ((t[1].cx, t[1].y - 0.8), (t[1].cx, lane), (t[6].cx, lane), (t[6].cx, t[6].y - 0.8)))
    note(c, (t[3].cx + t[4].cx) / 2, lane - 2, "tập kiểm tra, giữ riêng", anchor="middle")
    # Tham số đã khóa đi xuống đúng bước dùng chúng khi phục vụ.
    d = lay.dcards
    tb = lay.train.bottom
    for src, dst, drop in ((t[2], d[1], 0.0), (t[4], d[2], 8.0), (t[5], d[3], 15.0)):
        if src.x < dst.cx < src.right:
            pts = ((dst.cx, src.bottom + 0.8), (dst.cx, dst.y - 0.8))
        else:
            pts = ((src.cx, src.bottom + 0.8), (src.cx, tb + drop), (dst.cx, tb + drop),
                   (dst.cx, dst.y - 0.8))
        arrow(c, pts, dash=DASH)
    note(c, (P + t[2].x) / 2 + 4, tb + 15, "trọng số, tham số đã khóa", anchor="middle")


def analysis_flow(c: Canvas, lay: Layout) -> None:
    d, cc, user, store = lay.dcards, lay.ccards, lay.user, lay.store
    arrow(c, ((user.right + 0.8, mid(d[0])), (d[0].x - 0.8, mid(d[0]))))
    for a, b in zip(d[:-1], d[1:], strict=True):
        arrow(c, ((a.right + 0.8, mid(a)), (b.x - 0.8, mid(b))))
    # Dòng thời gian rẽ hai nhánh: vào bước mô tả và (các sự kiện) vào tài liệu.
    y = lay.bus_y
    arrow(c, ((d[-1].cx, d[-1].bottom + 0.8), (d[-1].cx, y), (cc[0].cx, y),
              (cc[0].cx, cc[0].y - 0.8)))
    arrow(c, ((cc[1].cx, y), (cc[1].cx, cc[1].y - 0.8)))
    dot(c, cc[1].cx, y)
    label_y = lay.band2.y + 10  # hàng tên của dải sinh mô tả, dưới viền dải
    note(c, cc[0].cx + 4, label_y, "dòng thời gian")
    note(c, cc[1].cx + 4, label_y, "các sự kiện")
    # Mô tả rẽ hai nhánh: vào tài liệu và trả về người dùng.
    arrow(c, ((cc[0].right + 0.8, mid(cc[0])), (cc[1].x - 0.8, mid(cc[1]))))
    arrow(c, ((cc[1].right + 0.8, mid(cc[1])), (cc[2].x - 0.8, mid(cc[2]))))
    arrow(c, ((cc[2].right + 0.8, mid(cc[2])), (store.x - 0.8, mid(cc[2]))))
    arrow(c, ((cc[0].x - 0.8, mid(cc[0])), (user.right + 0.8, mid(cc[0]))))


def qa_flow(c: Canvas, lay: Layout) -> None:
    q, user, store = lay.q, lay.user, lay.store
    ques, llm_b, emb, sql = q["question"], q["llm"], q["embed"], q["sql"]
    arrow(c, ((user.right + 0.8, mid(ques)), (ques.x - 0.8, mid(ques))))
    # Câu hỏi rẽ hai nhánh: LLM → bộ lọc F; BGE-M3 → vectơ.
    xf = (ques.right + llm_b.x) / 2
    line(c, ((ques.right, mid(ques)), (xf, mid(ques))))
    for b in (llm_b, emb):
        arrow(c, ((xf, mid(ques)), (xf, mid(b)), (b.x - 0.8, mid(b))))
    dot(c, xf, mid(ques))
    # Hai nhánh hợp lại ở bước truy hồi.
    xm = (llm_b.right + sql.x) / 2
    line(c, ((llm_b.right, mid(llm_b)), (xm, mid(llm_b)), (xm, mid(emb)), (emb.right, mid(emb))))
    arrow(c, ((xm, mid(sql)), (sql.x - 0.8, mid(sql))))
    arrow(c, ((sql.right + 0.8, mid(sql)), (store.x - 0.8, mid(sql))), both=True)
    ev, ans = q["evidence"], q["answer"]
    arrow(c, ((sql.cx, sql.bottom + 0.8), (sql.cx, ev.y - 0.8)))
    arrow(c, ((ev.x - 0.8, mid(ev)), (ans.right + 0.8, mid(ans))))
    arrow(c, ((ans.x - 0.8, mid(ans)), (user.right + 0.8, mid(ans))))
    note(c, (user.right + ans.x) / 2 + 4, mid(ans) - 3, "câu trả lời + bằng chứng",
         anchor="middle")


def sides(c: Canvas, th: Theme, lay: Layout) -> None:
    user, store = lay.user, lay.store
    ret = mid(lay.ccards[0])  # mũi tên trả kết quả phân tích
    with c.group(data_node="user"):
        browser(c, user.x + 6, user.y + 16, user.w - 12, 24)
        for k, word in enumerate(("Giao diện", "web")):
            c.text(user.cx, user.y + 49 + k * LABEL * LEAD, word, size=LABEL, anchor="middle",
                   box="z-user", fill=INK)
        c.text(user.right - 3, ret - 2.5, "kết quả", size=LABEL, anchor="end", box="z-user",
               fill=MUTED, italic=True)
        api = (ret + mid(lay.q["question"])) / 2
        if th.glyphs:
            for r, slugs in enumerate((("react", "typescript"), ("vite", "reactquery"))):
                for k, slug in enumerate(slugs):
                    c.logo(slug, user.cx - 13 + k * 17, ret + 6 + r * 14, 9)
            c.logo("fastapi", user.cx - 5, api + 8, 10)
            c.text(user.cx, api + 28, "API", size=7.5, bold=True, fill=INK, anchor="middle",
                   box="z-user")
        else:
            c.text(user.cx, api, "API", size=7.5, bold=True, fill=INK, anchor="middle",
                   box="z-user")
            c.text(user.cx, api + 8, "FastAPI", size=LABEL, fill=MUTED, anchor="middle",
                   box="z-user")
    with c.group(data_node="store"):
        top, bottom = mid(lay.ccards[2]), mid(lay.q["sql"])
        y = (top + bottom) / 2 - 30
        cylinder(c, store.cx - 15, y, 30, 38)
        c.text(store.cx, y + 52, "PostgreSQL", size=LABEL, anchor="middle", box="z-store",
               fill=INK)
        c.text(store.cx, y + 60, "+ pgvector", size=LABEL, anchor="middle", box="z-store",
               fill=MUTED)


def legend(c: Canvas, th: Theme, y: float) -> float:
    c.rect(P, y, PAGE_W - 2 * P, 23, box_id="legend")
    base, x = y + 8.6, P + 2
    for (fill, edge), text in ((th.learned, "tham số học được hoặc đã chọn, khóa sau huấn luyện"),
                               (th.fixed, "phép tính cố định")):
        c.rect(x, base - 6.4, 9, 6.4, fill=fill, stroke=edge, sw=0.6, rx=1)
        x += 12
        x += c.text(x, base, text, size=LABEL, box="legend", fill=MUTED) + 9
    c.rect(x, base - 6.4, 9, 6.4, fill=th.fixed[0], stroke=INK, sw=1.3, rx=1)
    c.text(x + 12, base, "LBR, phần nhóm đề xuất", size=LABEL, box="legend", fill=MUTED)
    base, x = y + 19, P + 2
    dot(c, x + 3, base - 2.4)
    x += 9
    x += c.text(x, base, "rẽ nhánh", size=LABEL, box="legend", fill=MUTED) + 9
    c.path(f"M{n(x)},{n(base - 2.4)} L{n(x + 14)},{n(base - 2.4)}", stroke=ARROW, sw=0.6,
           dash=DASH)
    x += 17
    x += c.text(x, base, "đưa tham số đã khóa vào phục vụ", size=LABEL, box="legend",
                fill=MUTED) + 9
    c.text(x, base, "R, A, G: ba khâu RAG (truy hồi, ghép bằng chứng, sinh)", size=LABEL,
           box="legend", fill=MUTED)
    return y + 24


def draw(th: Theme, facts: OverviewFacts, chain: ChainFacts) -> Canvas:
    if facts.recipe != "t2b":
        raise ValueError(f"hình ghi Frame-MobileNet (công thức t2b), manifest ghi {facts.recipe}")
    c = Canvas(PAGE_W, 0)
    lay = layout(th)
    backgrounds(c, th, lay)
    names(c, th, lay)
    groups = ((lay.tcards, train_steps(facts)), (lay.dcards, detect_steps(facts, chain)),
              (lay.ccards, caption_steps(facts)))
    for boxes, steps in groups:
        for b, s in zip(boxes, steps, strict=True):
            step(c, th, b, s)
    for key, s in qa_steps(facts).items():
        step(c, th, lay.q[key], s)
    sides(c, th, lay)
    training_flow(c, lay)
    analysis_flow(c, lay)
    qa_flow(c, lay)
    if th.clean:
        c.height = lay.qa.bottom + 4
        return c
    y = legend(c, th, lay.qa.bottom + 6)
    c.height = footer(c, y + 1) if th.glyphs else y + 2
    return c


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--style", nargs="+", choices=sorted(THEMES), default=sorted(THEMES))
    parser.add_argument("--output", type=Path, default=OUT_DIR)
    parser.add_argument("--dpi", type=int, default=400)
    parser.add_argument("--no-render", action="store_true", help="chỉ ghi SVG")
    args = parser.parse_args()
    facts, chain = collect_overview(), collect_chain()
    args.output.mkdir(parents=True, exist_ok=True)
    for key in args.style:
        canvas = draw(THEMES[key], facts, chain)
        stem = f"o01v4{key}_system_overview"
        svg_path = args.output / f"{stem}.svg"
        svg_path.write_text(canvas.to_svg(TITLE, DESCRIPTION), encoding="utf-8")
        print(f"Đã ghi {svg_path} ({canvas.width / CM:.2f} × {canvas.height / CM:.2f} cm)")
        if not args.no_render:
            render(svg_path, args.output / f"{stem}.png", args.output / f"{stem}.pdf", args.dpi)
            (args.output / f"{stem}.json").write_text(
                json.dumps(manifest(facts, chain, canvas, args.dpi), ensure_ascii=False,
                           indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()

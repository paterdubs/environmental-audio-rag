"""Bố cục hình tổng quan hệ thống (khổ in 15,5 × 20 cm, đơn vị point).

Ba vùng xếp từ trên xuống: người dùng và giao diện, phần trực tuyến (Docker Compose, llama.cpp,
ổ đĩa gắn chỉ đọc), quy trình nghiên cứu ngoại tuyến; dưới cùng là dải kiểm thử và chú giải.
Hai luồng thao tác được đánh số: tải lên 1–7 (tròn, xanh), hỏi đáp A–G (vuông, đỏ tía).
Mỗi nhóm phần tử mang `data-node`, `data-flow`, `data-step` để bản HTML tương tác làm sáng.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass

from scripts.svg_figure import INK, LEADING, MUTED, Canvas, text_width, wrap
from scripts.system_overview_facts import OverviewFacts, fmt

CM = 72 / 2.54
W, H = 15.5 * CM, 20.0 * CM
P = 9.0  # lề nội dung
UPLOAD, QUERY, LOCKED = "#1565C0", "#AD1457", "#2E7D32"
STAR_FILL, STAR_EDGE = "#F2B705", "#8A6A00"
KIND = {  # nền, viền
    "plain": ("#F5F6F8", "#BDBDBD"),
    "white": ("#FFFFFF", "#C9CED4"),
    "model": ("#FEF0E4", "#F4A261"),
    "store": ("#E8F1FA", "#8DB9DD"),
    "offline": ("#EDF7EA", "#93CC8B"),
    "query": ("#FFFFFF", QUERY),
}
BODY = 7.0
TABLE_NAMES = {  # tên bảng trong migration → cách gọi trong báo cáo; bảng mới mà thiếu sẽ báo lỗi
    "recordings": "bản ghi", "events": "sự kiện", "event_subclass_predictions": "dự đoán lớp con",
    "captions": "mô tả", "caption_evidence": "bằng chứng của mô tả",
    "retrieval_documents": "tài liệu truy hồi", "runs": "lượt chạy",
}


@dataclass(frozen=True)
class Box:
    x: float
    y: float
    w: float
    h: float

    @property
    def right(self) -> float:
        return self.x + self.w

    @property
    def bottom(self) -> float:
        return self.y + self.h

    @property
    def cx(self) -> float:
        return self.x + self.w / 2


# ------------------------------------------------------------------ ký hiệu nhỏ
def badge(c: Canvas, label: str, x: float, y: float, flow: str, *, sample: bool = False) -> None:
    """Số bước tại tâm (x, y): tải lên là hình tròn, hỏi đáp là hình vuông bo góc. Ô mẫu trong chú
    giải (`sample`) không mang thuộc tính luồng, để bản HTML không làm sáng nó."""
    color = UPLOAD if flow == "upload" else QUERY
    attrs = {"class_": "badge-sample"} if sample else {"data_flow": flow, "data_step": label,
                                                         "class_": "badge"}
    with c.group(**attrs):
        if flow == "upload":
            c.circle(x, y, 5.0, fill=color, stroke="#FFFFFF", sw=0.7)
        else:
            c.rect(x - 5.0, y - 5.0, 10.0, 10.0, fill=color, stroke="#FFFFFF", sw=0.7, rx=2.0)
        c.text(x, y + 2.5, label, size=7, bold=True, fill="#FFFFFF", anchor="middle",
               data_free="1")


def star(c: Canvas, number: int, x: float, y: float) -> float:
    """Dấu đóng góp: ngôi sao vàng và số đóng góp, (x, y) là góc trái giữa. Trả về bề rộng."""
    import math

    r, inner = 3.6, 1.5
    points = []
    for k in range(10):
        radius = r if k % 2 == 0 else inner
        angle = -math.pi / 2 + k * math.pi / 5
        points.append(f"{x + r + radius * math.cos(angle):.2f},{y + radius * math.sin(angle):.2f}")
    with c.group(class_="star", data_contrib=str(number)):
        c.path("M" + " L".join(points) + " Z", fill=STAR_FILL, stroke=STAR_EDGE, sw=0.4)
        width = c.text(x + 2 * r + 0.6, y + 2.5, str(number), size=7, bold=True, fill="#6B4E00",
                       data_free="1")
    return 2 * r + 0.6 + width


def shield(c: Canvas, x: float, y: float, size: float = 6.6) -> None:
    """Khiên nhỏ đánh dấu ràng buộc chống sai; (x, y) là góc trái trên."""
    s = size / 10
    d = (f"M{x + 5 * s:.2f},{y:.2f} L{x + 10 * s:.2f},{y + 2 * s:.2f} "
         f"L{x + 10 * s:.2f},{y + 5.5 * s:.2f} Q{x + 10 * s:.2f},{y + 9 * s:.2f} "
         f"{x + 5 * s:.2f},{y + 11 * s:.2f} Q{x:.2f},{y + 9 * s:.2f} {x:.2f},{y + 5.5 * s:.2f} "
         f"L{x:.2f},{y + 2 * s:.2f} Z")
    c.path(d, fill="#455A64", class_="shield")
    c.path(f"M{x + 2.6 * s:.2f},{y + 5.6 * s:.2f} L{x + 4.4 * s:.2f},{y + 7.4 * s:.2f} "
           f"L{x + 7.6 * s:.2f},{y + 3.8 * s:.2f}", stroke="#FFFFFF", sw=0.7)


def tag(c: Canvas, text: str, x: float, y: float, box: str) -> float:
    """Nhãn mục (nơi trình bày chi tiết), (x, y) là chân chữ. Trả về bề rộng."""
    width = text_width(text, 7, italic=True) + 5
    c.rect(x, y - 6.6, width, 8.8, fill="#FFFFFF", stroke="#AEB6BF", sw=0.45, rx=4.4)
    c.text(x + 2.5, y, text, size=7, italic=True, fill=MUTED, box=box)
    return width


def glyph(c: Canvas, kind: str, x: float, y: float, color: str = MUTED) -> None:
    """Hình minh họa dạng dữ liệu, khung 16 × 7 point, (x, y) là góc trái trên."""
    if kind == "wave":
        ys = (3.5, 1.2, 5.8, 0.4, 6.6, 2.0, 5.0, 3.0, 4.2, 3.5)
        d = "M" + " L".join(f"{x + i * 16 / 9:.2f},{y + v:.2f}" for i, v in enumerate(ys))
        c.path(d, stroke=color, sw=0.6)
    elif kind == "spec":
        shades = ("#FDD0A2", "#FDAE6B", "#F16913", "#FDAE6B", "#FEE6CE", "#F16913")
        for i in range(8):
            for j in range(3):
                c.rect(x + i * 2, y + j * 2.33, 1.8, 2.1, fill=shades[(i * 3 + j * 5) % 6])
    elif kind == "windows":
        for i in range(3):
            c.rect(x + i * 3.6, y + i * 0.9, 8.6, 4.8, stroke=color, sw=0.5, fill="#FFFFFF")
    elif kind == "nn":
        cols = ((x + 1, (1.5, 5.5)), (x + 8, (0.6, 3.5, 6.4)), (x + 15, (3.5,)))
        for (xa, ya_list), (xb, yb_list) in zip(cols, cols[1:], strict=False):
            for ya in ya_list:
                for yb in yb_list:
                    c.path(f"M{xa:.2f},{y + ya:.2f} L{xb:.2f},{y + yb:.2f}", stroke="#C9CED4",
                           sw=0.35)
        for xc, ys in cols:
            for yc in ys:
                c.circle(xc, y + yc, 1.0, fill="#F16913")
    elif kind == "heat":
        shades = ("#FEE6CE", "#FDAE6B", "#F16913", "#A63603", "#F16913", "#FDD0A2", "#FEE6CE",
                  "#FDAE6B")
        for i, shade in enumerate(shades):
            c.rect(x + i * 2, y + 1.5, 1.9, 4, fill=shade)
    elif kind in ("boxes", "refine"):
        c.path(f"M{x:.2f},{y + 6.4:.2f} L{x + 16:.2f},{y + 6.4:.2f}", stroke=color, sw=0.4)
        spans = ((1, 5), (7, 10), (11.5, 15))
        for a, b in spans:
            c.rect(x + a, y + 2, b - a, 3.6, fill="#F16913" if kind == "boxes" else "#A63603")
        if kind == "refine":
            c.path(f"M{x + 0.2:.2f},{y + 0.8:.2f} L{x + 2:.2f},{y + 0.8:.2f}", stroke=INK, sw=0.5)
            c.path(f"M{x + 14:.2f},{y + 0.8:.2f} L{x + 15.8:.2f},{y + 0.8:.2f}", stroke=INK,
                   sw=0.5)
    elif kind == "timeline":
        lanes = (((1, 6), (9, 12)), ((4, 14),), ((2, 4), (11, 15)))
        for j, spans in enumerate(lanes):
            for a, b in spans:
                c.rect(x + a, y + j * 2.4, b - a, 1.8, fill=("#2E7D32", "#6A3D9A", "#00796B")[j])
    elif kind == "text":
        for j, length in enumerate((15, 12, 14)):
            c.path(f"M{x:.2f},{y + 1 + j * 2.4:.2f} L{x + length:.2f},{y + 1 + j * 2.4:.2f}",
                   stroke=color, sw=0.7)
    elif kind == "doc":
        c.path(f"M{x + 4:.2f},{y:.2f} L{x + 10:.2f},{y:.2f} L{x + 12:.2f},{y + 2:.2f} "
               f"L{x + 12:.2f},{y + 7:.2f} L{x + 4:.2f},{y + 7:.2f} Z", stroke=color, sw=0.5,
               fill="#FFFFFF")
        for j in range(3):
            row = y + 2.3 + j * 1.5
            c.path(f"M{x + 5.5:.2f},{row:.2f} L{x + 10.5:.2f},{row:.2f}", stroke=color, sw=0.4)
    elif kind == "vector":
        for i, shade in enumerate(("#9ECAE1", "#4292C6", "#08519C", "#6BAED6", "#2171B5",
                                   "#C6DBEF", "#4292C6")):
            c.rect(x + i * 2.3, y + 1.5, 2.0, 4, fill=shade)
    elif kind == "query":
        c.circle(x + 6, y + 3, 2.6, fill="none", stroke=QUERY, sw=0.8)
        c.path(f"M{x + 7.9:.2f},{y + 4.9:.2f} L{x + 10.2:.2f},{y + 7:.2f}", stroke=QUERY, sw=0.9)
    elif kind == "db":
        c.path(f"M{x:.2f},{y + 1.5:.2f} L{x:.2f},{y + 6.2:.2f} Q{x + 4:.2f},{y + 8:.2f} "
               f"{x + 8:.2f},{y + 6.2:.2f} L{x + 8:.2f},{y + 1.5:.2f}", stroke="#08519C",
               sw=0.6, fill="#DEEBF7")
        c.path(f"M{x:.2f},{y + 1.5:.2f} Q{x + 4:.2f},{y - 0.3:.2f} {x + 8:.2f},{y + 1.5:.2f} "
               f"Q{x + 4:.2f},{y + 3.3:.2f} {x:.2f},{y + 1.5:.2f}", stroke="#08519C", sw=0.6,
               fill="#9ECAE1")
    elif kind == "laptop":
        c.rect(x + 1.5, y, 11, 6.2, stroke=color, sw=0.6, fill="#FFFFFF", rx=0.6)
        c.path(f"M{x:.2f},{y + 7.2:.2f} L{x + 14:.2f},{y + 7.2:.2f}", stroke=color, sw=0.9)
    elif kind == "gpu":
        c.rect(x + 1, y + 0.5, 10, 6, stroke=color, sw=0.6, fill="#FFFFFF", rx=0.5)
        c.rect(x + 4, y + 2.3, 4, 2.4, fill=color)
        for i in range(4):
            c.path(f"M{x + 2.5 + i * 2.3:.2f},{y + 6.5:.2f} L{x + 2.5 + i * 2.3:.2f},{y + 7.6:.2f}",
                   stroke=color, sw=0.5)
    else:
        raise KeyError(f"không có hình minh họa '{kind}'")


# ------------------------------------------------------------------ khối chữ
def card(c: Canvas, box: Box, kind: str, box_id: str, *, dash: str | None = None,
         sw: float = 0.6) -> None:
    fill, stroke = KIND[kind]
    c.rect(box.x, box.y, box.w, box.h, fill=fill, stroke=stroke, sw=sw, rx=3, dash=dash,
           box_id=box_id)


NBSP = "\u00a0"
_BIND = re.compile(r"(\d) (?=[^\s\d/])|([≤×]) |\b(Mục|Chương|Bảng|Hình) (?=\d)")


def keep_units(text: str) -> str:
    """Gắn số với đơn vị theo sau ("16 kHz", "≤ 50") bằng khoảng trắng không ngắt dòng."""
    return _BIND.sub(lambda m: (m.group(1) or m.group(2) or m.group(3)) + NBSP, text)


def wrapped(text: str, width: float, *, size: float = BODY, bold: bool = False,
            max_lines: int | None = None, indent: float = 0.0) -> list[str]:
    text = keep_units(text)
    rows = []
    for row in wrap(text, size, width, bold=bold, indent=indent):
        limit = width - (indent if not rows else 0.0)
        if text_width(row, size, bold) > limit and "-" in row:  # tách tên có gạch nối
            head, tail = row.split("-", 1)
            rows.extend([head + "-", tail])
        else:
            rows.append(row)
    if max_lines is not None and len(rows) > max_lines:
        raise ValueError(f"chữ cần {len(rows)} dòng, tối đa {max_lines}: {text!r}")
    return rows


def body(c: Canvas, x: float, y: float, rows: Sequence[str], box: str, *,
         size: float = BODY, **kwargs: object) -> float:
    """Ghi các dòng từ chân dòng đầu y; trả về y của chân dòng kế tiếp."""
    c.lines(x, y, rows, size=size, box=box, **kwargs)
    return y + len(rows) * size * LEADING


STAR_W = 2 * 3.6 + 0.6 + 4.2 + 2.0  # bề rộng một dấu đóng góp kèm khoảng đệm
SHIELD_W = 8.6
PAD = 2.4


def _lead(stars: Sequence[int], shields: bool) -> float:
    """Khoảng thụt đầu dòng đầu tiên dành cho khiên và dấu đóng góp."""
    return (SHIELD_W if shields else 0.0) + STAR_W * len(stars)


def chip(c: Canvas, box: Box, text: str, kind: str, chip_id: str, *,
         glyph_kind: str | None = None, stars: Sequence[int] = (), shields: bool = False,
         dash: str | None = None, **attrs: object) -> None:
    """Ô nhỏ: hình minh họa (tùy chọn) rồi chữ. Khiên và dấu đóng góp đứng đầu dòng đầu; ô có
    hình minh họa thì dấu đóng góp nằm ở góc phải hàng hình."""
    with c.group(data_node=chip_id, **attrs):
        card(c, box, kind, chip_id, dash=dash, sw=0.55)
        y = box.y + 2.4
        if glyph_kind:
            glyph(c, glyph_kind, box.cx - 8, y)
            x = box.right - 1.2
            for number in reversed(stars):
                x -= STAR_W
                star(c, number, x + 0.6, y + 3.4)
            y += 8.6
            stars = ()
        lead = _lead(stars, shields)
        rows = wrapped(text, box.w - 2 * PAD, indent=lead)
        baseline = y + BODY * 0.86
        x = box.x + PAD
        if shields:
            shield(c, x, baseline - 6.2)
            x += SHIELD_W
        for number in stars:
            star(c, number, x, baseline - 2.5)
            x += STAR_W
        c.text(box.x + PAD + lead, baseline, rows[0], size=BODY, box=chip_id)
        body(c, box.x + PAD, baseline + BODY * LEADING, rows[1:], chip_id)


def chip_height(text: str, width: float, *, glyph_kind: str | None = None,
                shields: bool = False, stars: Sequence[int] = ()) -> float:
    lead = 0.0 if glyph_kind else _lead(stars, shields)
    rows = len(wrapped(text, width - 2 * PAD, indent=lead))
    return 2.4 + (8.6 if glyph_kind else 0) + rows * BODY * LEADING + 2.0


def logo_row(c: Canvas, items: Sequence[tuple[str | None, str]], right: float, baseline: float,
             box: str, size: float = 8.0) -> float:
    """Biểu tượng kèm tên, canh phải tại `right`; tên không có biểu tượng thì chỉ ghi chữ."""
    widths = [(size + 2.2 if slug else 0) + text_width(name, BODY) for slug, name in items]
    x = right - sum(widths) - 6.0 * (len(items) - 1)
    start = x
    for slug, name in items:
        if slug:
            c.logo(slug, x, baseline - size + 1.2, size)
            x += size + 2.2
        c.text(x, baseline, name, size=BODY, fill=INK, box=box)
        x += text_width(name, BODY) + 6.0
    return start


def flow_arrow(c: Canvas, points: Sequence[tuple[float, float]], flow: str, label: str,
               badge_at: tuple[float, float], *, both: bool = False,
               text: str | None = None, text_at: tuple[float, float] | None = None,
               anchor: str = "start") -> None:
    color = UPLOAD if flow == "upload" else QUERY
    with c.group(data_flow=flow, data_step=label, class_="edge"):
        c.arrow(points, color=color, both=both)
        if text and text_at:
            c.text(text_at[0], text_at[1], text, size=BODY, fill=color, anchor=anchor,
                   data_free="1", italic=True)
    badge(c, label, *badge_at, flow)


def facts_line(facts: OverviewFacts) -> dict[str, str]:
    """Các cụm chữ có số, dựng một lần từ số liệu đọc được."""
    train, dev, test = facts.split_sed
    return {
        "upload_check": f"Kiểm tệp {facts.formats}, ≤ {facts.max_mb} MB, ≤ {fmt(facts.max_s)} s",
        "window": f"Cửa sổ {fmt(facts.window_s)} s, bước {fmt(facts.hop_s)} s, trọng số tam giác",
        "ensemble": f"{facts.folds} mô hình SED, trung bình xác suất",
        "probs": f"Xác suất {facts.polyphonic_classes} lớp mỗi 10 ms",
        "vector": f"BGE-M3: vector {facts.embedding_dim} chiều",
        "tables": f"{len(facts.tables)} bảng: " + ", ".join(TABLE_NAMES[t] for t in facts.tables),
        "split": f"D4 chia tập {train}/{dev}/{test}, khóa SHA-256",
        "zenodo": (f"Tải từ Zenodo: DataSEC {fmt(facts.datasec_files)} đoạn, "
                   f"DataSED {fmt(facts.datased_files)} bản ghi"),
        "dedup": (f"D3 tìm trùng 3 tầng: {facts.dup_groups} nhóm, "
                  f"{facts.review_cross} cặp nghe duyệt"),
        "folds": f"Tinh chỉnh {facts.folds} phần trên tập huấn luyện và phát triển",
        "llm": f"{facts.llm} ({facts.llm_quant})",
        "schema": (f"lược đồ: {facts.polyphonic_classes} lớp, {len(facts.predicates)} "
                   "quan hệ thời gian"),
        "families": f"Dòng thời gian theo {facts.families} họ lớp",
        "rq1": (f"Câu hỏi nghiên cứu 1: phân loại {facts.coarse_classes} lớp DataSEC rồi chuyển "
                "sang SED; so nhánh C với B"),
    }

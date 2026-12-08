"""Sơ đồ thực thể – liên kết (ERD) của kho sự kiện, ký hiệu chân quạ (Hình 5.5 bản gọn v2).

Mỗi bảng là một khung: dải tên ở trên, nhóm khóa chính, vạch ngăn, rồi các cột còn lại kèm kiểu
dữ liệu PostgreSQL. Liên kết vẽ theo ký hiệu chân quạ (Information Engineering): phía bảng cha
"đúng một" khi khóa ngoại NOT NULL, phía bảng con "không hoặc nhiều". Toàn bộ bảng, cột, kiểu,
khóa và liên kết đọc từ db/migrations/001_event_store.sql; migration thêm bảng mà bố cục chưa có
chỗ thì lệnh báo lỗi.

    .venv/Scripts/python.exe -m scripts.build_erd_figure

Ra: report/gon2_figures/n08_erd.{svg,png,pdf,json}; PNG và PDF xuất bằng Chromium với bộ kiểm
bố cục của services/frontend/scripts/render_figure.mjs.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from scripts.figure_glyphs import CM, MUTED, PAGE_W, ROOT, render
from scripts.svg_figure import Canvas, text_width

MIGRATION = ROOT / "db" / "migrations" / "001_event_store.sql"
OUT_DIR = ROOT / "report" / "gon2_figures"
STEM = "n08_erd"
TITLE = "Sơ đồ thực thể – liên kết của kho sự kiện"
DESCRIPTION = ("Bảy bảng của kho sự kiện PostgreSQL 16 và pgvector với đủ cột, kiểu, khóa chính, "
               "khóa ngoại; liên kết theo ký hiệu chân quạ.")

FONT, HEAD_FONT = 7.0, 7.6
ROW, HEAD_H, PAD = 9.2, 13.0, 3.0
BOX_W = 128.0
KEY_W = 24.0
ROW_GAP = 30.0
HEAD_FILL, EDGE, LINK = "#DCE6F2", "#595959", "#3A3A3A"
# cột (0, 1, 2) và hàng (0, 1, 2) của từng bảng; bảng mới thiếu ở đây sẽ báo lỗi
LAYOUT = {
    "captions": (0, 0),
    "caption_evidence": (1, 0),
    "events": (2, 0),
    "retrieval_documents": (0, 1),
    "recordings": (1, 1),
    "event_subclass_predictions": (2, 1),
    "runs": (2, 2),
}
_TABLE = re.compile(r"CREATE TABLE (\w+) \((.*?)\n\);", re.S)
_STOP = re.compile(r"\s+(?:NOT NULL|NULL|PRIMARY KEY|REFERENCES|CHECK|DEFAULT|UNIQUE)\b")
_FK = re.compile(r"REFERENCES (\w+)\((\w+)\)")


@dataclass(frozen=True)
class Column:
    name: str
    kind: str
    primary: bool
    references: str | None  # bảng cha nếu là khóa ngoại
    not_null: bool


@dataclass(frozen=True)
class Table:
    name: str
    columns: tuple[Column, ...]

    @property
    def keys(self) -> tuple[Column, ...]:
        return tuple(c for c in self.columns if c.primary)

    @property
    def others(self) -> tuple[Column, ...]:
        return tuple(c for c in self.columns if not c.primary)


def parse(sql: str) -> list[Table]:
    """Bảng, cột (đủ kiểu như viết trong SQL, chữ thường), khóa chính đơn và ghép, khóa ngoại."""
    tables = []
    for name, body in _TABLE.findall(sql):
        rows, composite = [], set()
        for raw in body.split("\n"):
            line = raw.strip().rstrip(",")
            if not line or line.startswith("--"):
                continue
            if line.startswith("PRIMARY KEY"):
                inner = line[line.index("(") + 1:line.index(")")]
                composite = {c.strip() for c in inner.split(",")}
                continue
            if line.startswith(("UNIQUE", "CHECK", "CONSTRAINT", "FOREIGN", "OR ")):
                continue
            column, rest = line.split(None, 1)
            kind = _STOP.split(" " + rest, maxsplit=1)[0].strip().lower()
            fk = _FK.search(line)
            rows.append((column, kind, "PRIMARY KEY" in line, fk.group(1) if fk else None,
                         "NOT NULL" in line or "PRIMARY KEY" in line))
        tables.append(Table(name, tuple(
            Column(c, k, p or c in composite, r, n or c in composite) for c, k, p, r, n in rows)))
    return tables


def height(table: Table) -> float:
    return HEAD_H + PAD + ROW * len(table.columns) + PAD + (1.5 if table.keys else 0.0)


@dataclass(frozen=True)
class Rect:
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


def place(tables: list[Table]) -> dict[str, Rect]:
    names = {t.name for t in tables}
    if names != set(LAYOUT):
        raise KeyError(f"bảng trong migration khác bố cục ERD: {sorted(names ^ set(LAYOUT))}")
    gap = (PAGE_W - 4 - 3 * BOX_W) / 2
    xs = [2 + i * (BOX_W + gap) for i in range(3)]
    by_name = {t.name: t for t in tables}
    rects: dict[str, Rect] = {}
    top = 2.0
    for row in range(1 + max(r for _, r in LAYOUT.values())):
        members = [n for n, (_, r) in LAYOUT.items() if r == row]
        for name in members:
            col = LAYOUT[name][0]
            above = [rects[m] for m, (c, r) in LAYOUT.items() if c == col and r < row]
            y = max([top, *(r.bottom + ROW_GAP for r in above)])
            rects[name] = Rect(xs[col], y, BOX_W, height(by_name[name]))
        if row == 0:  # hàng 2 bắt đầu cùng một đỉnh, dưới bảng cao nhất của hàng 1
            top = max(rects[n].bottom for n in members) + ROW_GAP
    return rects


# ------------------------------------------------------------------ vẽ bảng
def fit(text: str, width: float, size: float = FONT, bold: bool = False) -> None:
    if text_width(text, size, bold) > width:
        raise ValueError(f"'{text}' rộng hơn {width:.1f} pt")


def draw_table(c: Canvas, table: Table, r: Rect) -> None:
    box = f"t_{table.name}"
    c.rect(r.x, r.y, r.w, r.h, fill="#FFFFFF", stroke=EDGE, sw=0.7, box_id=box)
    c.rect(r.x, r.y, r.w, HEAD_H, fill=HEAD_FILL, stroke=EDGE, sw=0.7)
    fit(table.name, r.w - 6, HEAD_FONT, True)
    c.text(r.x + r.w / 2, r.y + HEAD_H - 3.8, table.name, size=HEAD_FONT, bold=True,
           anchor="middle", box=box)
    y = r.y + HEAD_H + PAD
    for index, column in enumerate((*table.keys, *table.others)):
        if table.keys and index == len(table.keys):
            y += 1.5
            c.path(f"M{r.x:.2f},{y - 0.2:.2f} L{r.right:.2f},{y - 0.2:.2f}", stroke=EDGE, sw=0.5)
        base = y + ROW - 2.4
        key = ",".join(k for k, on in (("PK", column.primary), ("FK", column.references))
                        if on)
        if key:
            fit(key, KEY_W - 2, FONT, True)
            c.text(r.x + 3, base, key, size=FONT, bold=True, fill=MUTED, box=box)
        name_w = r.w - KEY_W - 6 - text_width(column.kind, FONT, italic=True) - 4
        fit(column.name, name_w, FONT, column.primary)
        c.text(r.x + 3 + KEY_W, base, column.name, size=FONT, bold=column.primary, box=box)
        c.text(r.right - 3, base, column.kind, size=FONT, italic=True, fill=MUTED,
               anchor="end", box=box)
        y += ROW


# ------------------------------------------------------------------ liên kết chân quạ
def one_only(c: Canvas, p: tuple[float, float], d: tuple[float, float]) -> None:
    """Hai vạch ngang qua đường: đúng một."""
    for k in (4.0, 7.0):
        _bar(c, p, d, k)


def zero_one(c: Canvas, p: tuple[float, float], d: tuple[float, float]) -> None:
    _bar(c, p, d, 4.0)
    _ring(c, p, d, 9.6)


def zero_many(c: Canvas, p: tuple[float, float], d: tuple[float, float]) -> None:
    """Chân quạ (nhiều) sát bảng, vòng tròn (không) ở ngoài: không hoặc nhiều."""
    (x, y), (dx, dy) = p, d
    qx, qy, s = x + dx * 9.0, y + dy * 9.0, 4.2
    parts = [f"M{qx:.2f},{qy:.2f} L{x - dy * s:.2f},{y + dx * s:.2f}",
             f"M{qx:.2f},{qy:.2f} L{x + dy * s:.2f},{y - dx * s:.2f}"]
    c.path(" ".join(parts), stroke=LINK, sw=0.7)
    _ring(c, p, d, 12.6)


def _bar(c: Canvas, p: tuple[float, float], d: tuple[float, float], k: float) -> None:
    (x, y), (dx, dy), s = p, d, 3.6
    cx, cy = x + dx * k, y + dy * k
    c.path(f"M{cx - dy * s:.2f},{cy + dx * s:.2f} L{cx + dy * s:.2f},{cy - dx * s:.2f}",
           stroke=LINK, sw=0.7)


def _ring(c: Canvas, p: tuple[float, float], d: tuple[float, float], k: float) -> None:
    c.circle(p[0] + d[0] * k, p[1] + d[1] * k, 2.5, fill="#FFFFFF", stroke=LINK, sw=0.7)


@dataclass(frozen=True)
class Link:
    child: str
    parent: str
    points: tuple[tuple[float, float], ...]  # từ cạnh bảng con tới cạnh bảng cha
    mandatory: bool


def _direction(a: tuple[float, float], b: tuple[float, float]) -> tuple[float, float]:
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = (dx * dx + dy * dy) ** 0.5
    return dx / length, dy / length


def route(child: Rect, parent: Rect, lane: int) -> tuple[tuple[float, float], ...]:
    """Đường gấp khúc vuông góc: ngang khi hai bảng chồng nhau theo chiều dọc, dọc khi cùng
    cột, còn lại đi ngang từ cạnh bên bảng con rồi xuống cạnh trên bảng cha."""
    low, high = max(child.y, parent.y), min(child.bottom, parent.bottom)
    if high - low > 2 * ROW:
        y = low + HEAD_H + 2.2 * ROW
        return ((child.x, y), (parent.right, y)) if child.x > parent.x \
            else ((child.right, y), (parent.x, y))
    if abs(child.x - parent.x) < 0.01:
        x = child.x + child.w / 2
        return ((x, child.y), (x, parent.bottom)) if child.y > parent.y \
            else ((x, child.bottom), (x, parent.y))
    y = child.y + HEAD_H + (5.6 + 1.3 * lane) * ROW
    if y > child.bottom - 4:
        raise ValueError("bảng con quá thấp để nối đường gấp khúc")
    left = child.x < parent.x
    x = parent.x + parent.w * (0.3 if left else 0.7)
    end_y = parent.y if child.y < parent.y else parent.bottom
    return ((child.right if left else child.x, y), (x, y), (x, end_y))


def links(tables: list[Table], rects: dict[str, Rect]) -> list[Link]:
    out = []
    elbow = 0
    for table in tables:
        for column in table.columns:
            if not column.references:
                continue
            a, b = rects[table.name], rects[column.references]
            overlap = min(a.bottom, b.bottom) - max(a.y, b.y) > 2 * ROW
            same_col = abs(a.x - b.x) < 0.01
            points = route(a, b, elbow)
            if not overlap and not same_col:
                elbow += 1
            out.append(Link(table.name, column.references, points, column.not_null))
    return out


def draw_link(c: Canvas, link: Link) -> None:
    pts = link.points
    c.path("M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts), stroke=LINK, sw=0.7)
    zero_many(c, pts[0], _direction(pts[0], pts[1]))
    (one_only if link.mandatory else zero_one)(c, pts[-1], _direction(pts[-1], pts[-2]))


def legend(c: Canvas, y: float) -> float:
    c.rect(2, y, PAGE_W - 4, 15, box_id="legend")
    x, mid = 4.0, y + 7.5
    items = [(one_only, "đúng một"), (zero_many, "không hoặc nhiều")]
    for glyph, label in items:
        c.path(f"M{x:.2f},{mid:.2f} L{x + 24:.2f},{mid:.2f}", stroke=LINK, sw=0.7)
        glyph(c, (x + 24, mid), (-1.0, 0.0))
        x += 28
        x += c.text(x, mid + 2.4, label, size=FONT, box="legend") + 12
    for key, label in (("PK", "khóa chính"), ("FK", "khóa ngoại (xóa bảng cha thì xóa theo)")):
        x += c.text(x, mid + 2.4, key, size=FONT, bold=True, fill=MUTED, box="legend") + 3
        x += c.text(x, mid + 2.4, label, size=FONT, box="legend") + 12
    tail = "chữ nghiêng: kiểu dữ liệu"
    if x + text_width(tail, FONT, italic=True) > PAGE_W - 4:
        raise ValueError("chú giải tràn bề rộng hình")
    c.text(x, mid + 2.4, tail, size=FONT, italic=True, fill=MUTED, box="legend")
    return y + 15


def draw(tables: list[Table]) -> tuple[Canvas, dict[str, Rect], list[Link]]:
    rects = place(tables)
    found = links(tables, rects)
    c = Canvas(PAGE_W, 0)
    for link in found:  # đường vẽ trước, bảng (nền trắng) đè lên đầu mút nếu có
        draw_link(c, link)
    for table in tables:
        draw_table(c, table, rects[table.name])
    runs = rects.get("runs")
    bottom = max(r.bottom for r in rects.values())
    if runs is not None and not any(link.child == "runs" or link.parent == "runs"
                                    for link in found):
        c.rect(runs.x, runs.bottom + 2, runs.w, 11, box_id="runs_note")
        c.text(runs.x + runs.w / 2, runs.bottom + 10, "bảng độc lập: hồ sơ lần chạy",
               size=FONT, italic=True, fill=MUTED, anchor="middle", box="runs_note")
        bottom = max(bottom, runs.bottom + 13)
    c.height = legend(c, bottom + 8) + 2
    return c, rects, found


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT_DIR)
    parser.add_argument("--dpi", type=int, default=400)
    parser.add_argument("--no-render", action="store_true", help="chỉ ghi SVG")
    args = parser.parse_args()
    tables = parse(MIGRATION.read_text(encoding="utf-8"))
    canvas, _, found = draw(tables)
    args.output.mkdir(parents=True, exist_ok=True)
    svg_path = args.output / f"{STEM}.svg"
    svg_path.write_text(canvas.to_svg(TITLE, DESCRIPTION), encoding="utf-8")
    print(f"Đã ghi {svg_path} ({canvas.width / CM:.2f} × {canvas.height / CM:.2f} cm)")
    if args.no_render:
        return
    render(svg_path, args.output / f"{STEM}.png", args.output / f"{STEM}.pdf", args.dpi)
    from ml.provenance import git_state

    meta = {"git": git_state(ROOT), "dpi": args.dpi, "source": str(MIGRATION.relative_to(ROOT)),
            "size_cm": [round(canvas.width / CM, 2), round(canvas.height / CM, 2)],
            "tables": {t.name: len(t.columns) for t in tables},
            "links": [[link.child, link.parent] for link in found]}
    (args.output / f"{STEM}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2),
                                              encoding="utf-8")


if __name__ == "__main__":
    main()

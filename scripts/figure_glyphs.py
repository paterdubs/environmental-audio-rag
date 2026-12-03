"""Kiểu vẽ chung của hai hình tổng quan (Hình 1.1 và hình chuỗi phép tính ở Chương 4).

Kiểu hình bài báo: khung nhóm nét đứt xám, hộp góc gần vuông, mũi tên một màu, hình minh họa
đơn sắc. Hai màu hộp mang nghĩa: vàng nhạt là bước có tham số học được (khóa sau huấn luyện),
xám nhạt là phép tính cố định. Mọi kích thước tính bằng point (1/72 inch).
"""

from __future__ import annotations

import math
import shutil
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from scripts.svg_figure import Canvas, text_width

ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / "services" / "frontend"
CM = 72 / 2.54
PAGE_W = 15.5 * CM
INK, MUTED, GRID, ARROW = "#1F1F1F", "#595959", "#7F7F7F", "#3A3A3A"
ZONE_EDGE = "#8C8C8C"
FIXED = ("#F2F2F2", "#595959")  # nền, viền
LEARNED = ("#FFF2CC", "#595959")
TINT = {"signal": "#DCE6F2", "feature": "#E2EFDA", "logit": "#FCE4D6"}
LABEL = 7.0  # cỡ chữ nhãn hộp
LEAD = 1.12

Glyph = Callable[[Canvas, float, float, float, float], None]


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


def n(v: float) -> str:
    return f"{v:.2f}"


def hline(c: Canvas, x0: float, x1: float, y: float, *, stroke: str = GRID, sw: float = 0.4,
          dash: str | None = None) -> None:
    c.path(f"M{n(x0)},{n(y)} L{n(x1)},{n(y)}", stroke=stroke, sw=sw, dash=dash)


# ------------------------------------------------------------------ hình minh họa đơn sắc
def wave(c: Canvas, x: float, y: float, w: float, h: float, *, bars: int = 30,
         phase: float = 0.0, sw: float = 0.5) -> None:
    """Sóng âm dạng vạch dọc, đường bao hình sin; chỉ để gợi hình, không phải dữ liệu."""
    mid, parts = y + h / 2, []
    for i in range(bars):
        t = (i + 0.5) / bars
        env = 0.25 + 0.75 * abs(math.sin(5.1 * t + phase)) * math.sin(math.pi * t) ** 0.5
        half = max(0.5, env * h / 2)
        parts.append(f"M{n(x + t * w)},{n(mid - half)} L{n(x + t * w)},{n(mid + half)}")
    c.path(" ".join(parts), stroke=INK, sw=sw)


def grid(tint: str, cols: int, rows: int = 1) -> Glyph:
    """Lưới ô một màu: biểu diễn một ma trận hoặc một vector."""
    def draw(c: Canvas, x: float, y: float, w: float, h: float) -> None:
        cw, ch = w / cols, h / rows
        for i in range(cols):
            for j in range(rows):
                c.rect(x + i * cw, y + j * ch, cw, ch, fill=tint, stroke=GRID, sw=0.35)
    return draw


def events(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Ba hộp sự kiện trên một trục thời gian."""
    hline(c, x, x + w, y + h, stroke=ARROW, sw=0.5)
    for a, b, row in ((0.08, 0.38, 0), (0.55, 0.92, 1), (0.3, 0.5, 2)):
        c.rect(x + a * w, y + row * h / 3.2, (b - a) * w, h / 3.2 - 1.2, fill="#D9D9D9",
               stroke=GRID, sw=0.4)


def page(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Một trang văn bản: mô tả, câu hỏi."""
    c.rect(x, y, w, h, fill="#FFFFFF", stroke=GRID, sw=0.5)
    for j in range(3):
        ly = y + h * (j + 1) / 4
        hline(c, x + 2, x + w - 2 - (j == 2) * w * 0.3, ly, stroke="#8C8C8C", sw=0.6)


def table(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Bảng kết quả: câu trả lời kèm bằng chứng."""
    c.rect(x, y, w, h, fill="#FFFFFF", stroke=GRID, sw=0.5)
    for j in (1, 2):
        hline(c, x, x + w, y + h * j / 3)
    c.path(f"M{n(x + w * 0.4)},{n(y)} L{n(x + w * 0.4)},{n(y + h)}", stroke=GRID, sw=0.4)


def clips(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Hai bộ dữ liệu âm thanh."""
    tw = (w - 3) / 2
    for k in range(2):
        tx = x + k * (tw + 3)
        c.rect(tx, y, tw, h, fill="#FFFFFF", stroke=GRID, sw=0.5)
        wave(c, tx + 1.5, y + 1.2, tw - 3, h - 2.4, bars=12, phase=k * 1.3, sw=0.45)


def split_bar(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Hai đoạn trùng nhau, rồi một thanh chia ba tập theo tỉ lệ 60/20/20."""
    tw = 11.0
    for k in range(2):
        tx = x + k * (tw + 6)
        c.rect(tx, y, tw, 7, fill="#FFFFFF", stroke=GRID, sw=0.45)
        wave(c, tx + 1, y + 0.8, tw - 2, 5.4, bars=7, phase=0.4, sw=0.4)
    for dy in (2.6, 4.4):  # dấu bằng vẽ bằng nét để không thành chữ trôi nổi
        hline(c, x + tw + 1.6, x + tw + 4.4, y + dy, stroke=INK, sw=0.5)
    by = y + 9.6
    for a, b, fill in ((0, 0.6, "#BFBFBF"), (0.6, 0.8, "#D9D9D9"), (0.8, 1.0, "#F2F2F2")):
        c.rect(x + a * w, by, (b - a) * w, h - 9.6, fill=fill, stroke=GRID, sw=0.4)


def stack(c: Canvas, x: float, y: float, w: float, h: float, count: int = 5) -> None:
    """Chồng `count` mô hình."""
    step = 1.5
    cw, ch = w - step * (count - 1), h - step * (count - 1)
    for k in range(count):
        c.rect(x + step * (count - 1 - k), y + step * k, cw, ch, fill="#FFFFFF", stroke=GRID,
               sw=0.45)
    fy = y + step * (count - 1)
    for j in range(3):
        lx = x + cw * (j + 1) / 4
        c.path(f"M{n(lx)},{n(fy + 2)} L{n(lx)},{n(fy + ch - 2)}", stroke=MUTED, sw=0.6)


def posterior(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Đường xác suất, ngưỡng đứt nét và hai hộp sự kiện tách ra."""
    top = h * 0.62
    pts = []
    for i in range(41):
        t = i / 40
        v = (0.15 + 0.8 * math.exp(-((t - 0.3) / 0.11) ** 2)
             + 0.65 * math.exp(-((t - 0.74) / 0.09) ** 2))
        pts.append(f"{n(x + t * w)},{n(y + top - min(v, 1.0) * top)}")
    c.path("M" + " L".join(pts), stroke=INK, sw=0.6)
    hline(c, x, x + w, y + top * 0.5, stroke=MUTED, dash="1.2 0.9")
    by = y + top + 1.6
    for a, b in ((0.2, 0.41), (0.66, 0.83)):
        c.rect(x + a * w, by, (b - a) * w, h - top - 1.6, fill="#D9D9D9", stroke=GRID, sw=0.4)


def bars(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Cột kết quả kèm khoảng tin cậy."""
    vals = (0.45, 0.62, 0.38, 0.8)
    bw = w / len(vals) * 0.55
    for i, v in enumerate(vals):
        bx = x + (i + 0.5) * w / len(vals) - bw / 2
        top = y + h - v * h * 0.85
        c.rect(bx, top, bw, v * h * 0.85, fill="#D9D9D9", stroke=GRID, sw=0.4)
        mx = bx + bw / 2
        c.path(f"M{n(mx)},{n(top - 2)} L{n(mx)},{n(top + 1.6)} M{n(mx - 1)},{n(top - 2)} "
               f"L{n(mx + 1)},{n(top - 2)}", stroke=INK, sw=0.4)
    hline(c, x, x + w, y + h, stroke=INK, sw=0.5)


def funnel(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Phễu lọc cạnh góc giữa hai vector: lọc cứng rồi xếp theo cosine."""
    del w
    fy = y + 1
    c.path(f"M{n(x)},{n(fy)} L{n(x + 14)},{n(fy)} L{n(x + 8.6)},{n(fy + 6)} L{n(x + 8.6)},"
           f"{n(y + h)} L{n(x + 5.4)},{n(y + h - 1.4)} L{n(x + 5.4)},{n(fy + 6)} Z",
           fill="#FFFFFF", stroke=INK, sw=0.5)
    ox, oy = x + 19, y + h - 0.5
    c.path(f"M{n(ox)},{n(oy)} L{n(ox + 11)},{n(oy - 1.8)} M{n(ox)},{n(oy)} L{n(ox + 8.6)},"
           f"{n(oy - 8.2)}", stroke=INK, sw=0.6)
    c.path(f"M{n(ox + 5.6)},{n(oy - 0.9)} Q{n(ox + 5.9)},{n(oy - 3.6)} {n(ox + 4.1)},"
           f"{n(oy - 3.9)}", stroke=MUTED, sw=0.45)


def browser(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Cửa sổ trình duyệt có sóng âm và dòng thời gian."""
    c.rect(x, y, w, h, fill="#FFFFFF", stroke=GRID, sw=0.6)
    hline(c, x, x + w, y + 4, sw=0.5)
    wave(c, x + 3, y + 6, w - 6, 6)
    events(c, x + 3, y + 14, w - 6, h - 17)


def cylinder(c: Canvas, x: float, y: float, w: float, h: float) -> None:
    """Cơ sở dữ liệu."""
    ry = w * 0.16
    c.path(f"M{n(x)},{n(y + ry)} L{n(x)},{n(y + h - ry)} Q{n(x + w / 2)},{n(y + h + ry)} "
           f"{n(x + w)},{n(y + h - ry)} L{n(x + w)},{n(y + ry)} Z", fill=FIXED[0], stroke=MUTED)
    for k in (1, 2):
        ly = y + ry + k * (h - 2 * ry) / 3
        c.path(f"M{n(x)},{n(ly)} Q{n(x + w / 2)},{n(ly + 2 * ry)} {n(x + w)},{n(ly)}",
               stroke=MUTED, sw=0.45)
    c.path(f"M{n(x)},{n(y + ry)} Q{n(x + w / 2)},{n(y - ry)} {n(x + w)},{n(y + ry)} "
           f"Q{n(x + w / 2)},{n(y + 3 * ry)} {n(x)},{n(y + ry)} Z", fill="#FFFFFF", stroke=MUTED)


# ------------------------------------------------------------------ khung, hộp, mũi tên
def zone(c: Canvas, box: Box, box_id: str, title: str | None = None, *,
         align: str = "left") -> None:
    c.rect(box.x, box.y, box.w, box.h, fill="#FFFFFF", stroke=ZONE_EDGE, sw=0.6, rx=2,
           dash="3 2", box_id=box_id)
    if title:
        x, anchor = (box.x + 5, "start") if align == "left" else (box.cx, "middle")
        c.text(x, box.y + 10, title, size=8, bold=True, fill=INK, anchor=anchor, box=box_id)


def card(c: Canvas, box: Box, box_id: str, title: str, sub: str = "",
         draw: Callable[[Canvas, Box], object] | None = None, *, learned: bool = False) -> None:
    """Hộp một bước: hình minh họa ở trên, tên (đen) và chú thích (xám) ở dưới."""
    fill, edge = LEARNED if learned else FIXED
    c.rect(box.x, box.y, box.w, box.h, fill=fill, stroke=edge, sw=0.6, rx=1.2, box_id=box_id)
    if draw:
        draw(c, box)
    rows = [(t, ink) for t, ink in ((title, INK), (sub, MUTED)) if t]
    for t, _ in rows:
        if text_width(t, LABEL) > box.w - 3:
            raise ValueError(f"'{t}' rộng hơn hộp {box_id}")
    block = len(rows) * LABEL * LEAD
    base = box.y + 24 + (box.h - 24 - block) / 2 + 0.78 * LABEL
    for i, (t, ink) in enumerate(rows):
        c.text(box.cx, base + i * LABEL * LEAD, t, size=LABEL, anchor="middle", box=box_id,
               fill=ink)


def centered(glyph: Glyph, w: float, h: float, top: float = 6.5) -> Callable[[Canvas, Box], None]:
    return lambda c, b: glyph(c, b.cx - w / 2, b.y + top, w, h)


def arrow(c: Canvas, pts, *, dash: str | None = None, both: bool = False, **attrs) -> None:
    c.arrow(pts, color=ARROW, sw=0.6, dash=dash, both=both, **attrs)


# ------------------------------------------------------------------ xuất tệp
def render(svg: Path, png: Path, pdf: Path | None, dpi: int) -> None:
    """PNG (và PDF) bằng Chromium; bộ kiểm bố cục chạy trong trang, hỏng thì lệnh dừng."""
    node = shutil.which("node")
    if node is None:
        raise SystemExit("cần Node.js và Playwright trong services/frontend để xuất ảnh")
    command = [node, "scripts/render_figure.mjs", str(svg), "--png", str(png),
               *(["--pdf", str(pdf)] if pdf is not None else []),
               "--width-cm", "15.5", "--dpi", str(dpi)]
    subprocess.run(command, cwd=FRONTEND, check=True)
    from PIL import Image

    with Image.open(png) as image:  # ghi dpi vào tệp để Word đặt đúng khổ khi chèn
        image.load()
    image.save(png, dpi=(dpi, dpi), optimize=True)

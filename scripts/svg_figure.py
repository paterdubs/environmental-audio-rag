"""Bộ vẽ SVG nhỏ cho hình in trong báo cáo: đơn vị là point (1/72 inch), chữ Times New Roman.

Bề rộng chữ đo bằng chính tệp phông (Pillow) để ngắt dòng trước khi vẽ; trình duyệt kiểm lại
lần cuối khi xuất ảnh (services/frontend/scripts/render_figure.mjs). Mỗi chữ nằm trong một khung
mang `data-box`, nhờ vậy bộ kiểm biết chữ có tràn khung hay đè chữ khác không.

Biểu tượng thương hiệu chỉ lấy từ report/assets/tech_icons (Simple Icons đã kiểm, xem
scripts.vendor_tech_icons); các hình nhỏ khác (người dùng, ổ đĩa, sóng âm...) do dự án tự vẽ.
"""

from __future__ import annotations

import json
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ICONS = ROOT / "report" / "assets" / "tech_icons"
SERIF = "'Times New Roman', Times, serif"
INK, MUTED, LINE = "#1F2328", "#57606A", "#8C959F"
DARK_TILE = "#20232A"
LEADING = 1.12  # khoảng cách dòng / cỡ chữ
MIN_FONT_PT = 7.0

_FONT_FILES = {
    (False, False): ("times.ttf", "LiberationSerif-Regular.ttf"),
    (True, False): ("timesbd.ttf", "LiberationSerif-Bold.ttf"),
    (False, True): ("timesi.ttf", "LiberationSerif-Italic.ttf"),
    (True, True): ("timesbi.ttf", "LiberationSerif-BoldItalic.ttf"),
}
_FONT_DIRS = (Path("C:/Windows/Fonts"), Path("/usr/share/fonts/truetype/liberation"),
              Path("/usr/share/fonts/truetype/msttcorefonts"))


@cache
def _font(bold: bool, italic: bool):
    try:
        from PIL import ImageFont
    except ImportError:  # pragma: no cover - Pillow đi kèm matplotlib
        return None
    for name in _FONT_FILES[(bold, italic)]:
        for folder in _FONT_DIRS:
            if (folder / name).is_file():
                return ImageFont.truetype(str(folder / name), 1000)
    return None


def has_metrics() -> bool:
    """Có tệp phông Times New Roman (hoặc Liberation Serif cùng số đo) để ngắt dòng chính xác."""
    return _font(False, False) is not None


def text_width(text: str, size: float, bold: bool = False, italic: bool = False) -> float:
    font = _font(bold, italic)
    if font is None:
        return 0.5 * size * len(text)
    return font.getlength(text) * size / 1000


def wrap(text: str, size: float, width: float, bold: bool = False,
         italic: bool = False, indent: float = 0.0) -> list[str]:
    """Ngắt dòng tham lam theo khoảng trắng; '\\n' là ngắt cứng; dòng đầu hẹp hơn `indent`."""
    lines: list[str] = []
    for paragraph in text.split("\n"):
        current = ""
        for word in paragraph.split(" "):
            candidate = f"{current} {word}".strip()
            limit = width - (indent if not lines else 0.0)
            if current and text_width(candidate, size, bold, italic) > limit:
                lines.append(current)
                current = word
            else:
                current = candidate
        lines.append(current)
    return lines


def lines_height(count: int, size: float) -> float:
    return count * size * LEADING


@dataclass(frozen=True)
class Icon:
    slug: str
    title: str
    hex: str
    d: str


@cache
def brand_icons() -> dict[str, Icon]:
    from scripts.vendor_tech_icons import path_data

    manifest = json.loads((ICONS / "manifest.json").read_text(encoding="utf-8"))
    return {slug: Icon(slug, info["title"], info["hex"],
                       path_data((ICONS / f"{slug}.svg").read_text(encoding="utf-8")))
            for slug, info in manifest["icons"].items()}


def needs_dark_tile(hex_color: str) -> bool:
    from scripts.build_tech_overview import needs_dark_tile as rule

    return rule(hex_color)


def _attrs(values: dict[str, object] | None) -> str:
    if not values:
        return ""
    parts = []
    for key, value in values.items():
        if value is None or value is False:
            continue
        parts.append(f'{key}="{escape(str(value), {chr(34): "&quot;"})}"')
    return (" " + " ".join(parts)) if parts else ""


def _n(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".")


class Canvas:
    """Gom phần tử SVG theo thứ tự vẽ; `boxes` giữ khung có id để bộ kiểm đối chiếu."""

    def __init__(self, width: float, height: float) -> None:
        self.width, self.height = width, height
        self.items: list[str] = []
        self.defs: list[str] = []
        self.boxes: dict[str, tuple[float, float, float, float]] = {}
        self._markers: set[str] = set()
        self._clip = 0

    # ------------------------------------------------------------ cơ bản
    def raw(self, markup: str) -> None:
        self.items.append(markup)

    @contextmanager
    def group(self, **attrs: object) -> Iterator[None]:
        self.items.append(f"<g{_attrs(_dash_keys(attrs))}>")
        yield
        self.items.append("</g>")

    def rect(self, x: float, y: float, w: float, h: float, *, fill: str = "none",
             stroke: str | None = None, sw: float = 0.6, rx: float = 0.0,
             dash: str | None = None, box_id: str | None = None,
             **attrs: object) -> None:
        values = {"id": box_id, "x": _n(x), "y": _n(y), "width": _n(w), "height": _n(h),
                  "rx": _n(rx) if rx else None, "fill": fill, "stroke": stroke,
                  "stroke-width": _n(sw) if stroke else None, "stroke-dasharray": dash,
                  **_dash_keys(attrs)}
        if box_id:
            if box_id in self.boxes:
                raise ValueError(f"id khung trùng: {box_id}")
            self.boxes[box_id] = (x, y, w, h)
            values["data-frame"] = "1"
        self.items.append(f"<rect{_attrs(values)}/>")

    def text(self, x: float, y: float, content: str, *, size: float = 7.0,
             bold: bool = False, italic: bool = False, fill: str = INK,
             anchor: str = "start", box: str | None = None, mono: bool = False,
             **attrs: object) -> float:
        """Một dòng chữ, y là đường chân chữ. Trả về bề rộng đo được."""
        if size < MIN_FONT_PT:
            raise ValueError(f"cỡ chữ {size} pt dưới mức in tối thiểu {MIN_FONT_PT} pt: "
                             f"{content!r}")
        values = {"x": _n(x), "y": _n(y), "font-size": _n(size),
                  "font-weight": "bold" if bold else None,
                  "font-style": "italic" if italic else None, "fill": fill,
                  "text-anchor": anchor if anchor != "start" else None,
                  "font-family": "Consolas, 'Courier New', monospace" if mono else None,
                  "data-box": box, **_dash_keys(attrs)}
        self.items.append(f"<text{_attrs(values)}>{escape(content)}</text>")
        return text_width(content, size, bold, italic)

    def lines(self, x: float, y: float, rows: Sequence[str], *, size: float = 7.0,
              **kwargs: object) -> float:
        """Nhiều dòng, y là chân dòng đầu; trả về chân dòng cuối."""
        for index, row in enumerate(rows):
            self.text(x, y + index * size * LEADING, row, size=size, **kwargs)
        return y + (len(rows) - 1) * size * LEADING

    def path(self, d: str, *, fill: str = "none", stroke: str | None = None,
             sw: float = 0.6, dash: str | None = None, **attrs: object) -> None:
        values = {"d": d, "fill": fill, "stroke": stroke,
                  "stroke-width": _n(sw) if stroke else None, "stroke-dasharray": dash,
                  "stroke-linejoin": "round" if stroke else None, **_dash_keys(attrs)}
        self.items.append(f"<path{_attrs(values)}/>")

    def circle(self, cx: float, cy: float, r: float, *, fill: str, stroke: str | None = None,
               sw: float = 0.5) -> None:
        values = {"cx": _n(cx), "cy": _n(cy), "r": _n(r), "fill": fill, "stroke": stroke,
                  "stroke-width": _n(sw) if stroke else None}
        self.items.append(f"<circle{_attrs(values)}/>")

    def image(self, href: str, x: float, y: float, w: float, h: float, *, rx: float = 2.0,
              stroke: str = LINE) -> None:
        self._clip += 1
        clip = f"clip{self._clip}"
        self.defs.append(f'<clipPath id="{clip}"><rect x="{_n(x)}" y="{_n(y)}" '
                         f'width="{_n(w)}" height="{_n(h)}" rx="{_n(rx)}"/></clipPath>')
        self.items.append(f'<image href="{href}" x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" '
                          f'height="{_n(h)}" preserveAspectRatio="xMidYMid slice" '
                          f'clip-path="url(#{clip})"/>')
        self.rect(x, y, w, h, stroke=stroke, sw=0.5, rx=rx)

    # ------------------------------------------------------------ mũi tên
    def _marker(self, color: str) -> str:
        name = "ah" + color.lstrip("#")
        if name not in self._markers:
            self._markers.add(name)
            self.defs.append(
                f'<marker id="{name}" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="4.6" '
                f'markerHeight="4.6" markerUnits="userSpaceOnUse" orient="auto-start-reverse">'
                f'<path d="M0,0.6 L10,5 L0,9.4 z" fill="{color}"/></marker>')
        return name

    def arrow(self, points: Sequence[tuple[float, float]], *, color: str, sw: float = 0.85,
              dash: str | None = None, both: bool = False, **attrs: object) -> None:
        marker = self._marker(color)
        d = "M" + " L".join(f"{_n(x)},{_n(y)}" for x, y in points)
        values = {"d": d, "fill": "none", "stroke": color, "stroke-width": _n(sw),
                  "stroke-dasharray": dash, "stroke-linejoin": "round",
                  "marker-end": f"url(#{marker})",
                  "marker-start": f"url(#{marker})" if both else None, **_dash_keys(attrs)}
        self.items.append(f"<path{_attrs(values)}/>")

    # ------------------------------------------------------------ biểu tượng
    def logo(self, slug: str, x: float, y: float, size: float) -> float:
        """Biểu tượng thương hiệu nguyên hình, nguyên màu; màu sáng thì đặt trên ô tối."""
        icon = brand_icons()[slug]
        if needs_dark_tile(icon.hex):
            pad = size * 0.16
            self.rect(x - pad, y - pad, size + 2 * pad, size + 2 * pad, fill=DARK_TILE,
                      rx=size * 0.2)
        self.items.append(f'<path transform="translate({_n(x)} {_n(y)}) scale({size / 24:.4f})" '
                          f'd="{icon.d}" fill="#{icon.hex}"><title>{escape(icon.title)}'
                          f'</title></path>')
        return size

    def to_svg(self, title: str, description: str) -> str:
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{_n(self.width)}pt" '
                f'height="{_n(self.height)}pt" viewBox="0 0 {_n(self.width)} {_n(self.height)}" '
                f'font-family="{SERIF}" role="img" aria-labelledby="t d">')
        body = "\n".join(self.items)
        defs = "\n".join(self.defs)
        return (f'{head}\n<title id="t">{escape(title)}</title>\n<desc id="d">'
                f'{escape(description)}</desc>\n<defs>\n{defs}\n</defs>\n'
                f'<rect width="100%" height="100%" fill="#FFFFFF"/>\n{body}\n</svg>\n')


def _dash_keys(attrs: dict[str, object]) -> dict[str, object]:
    """Tham số Python dùng gạch dưới (data_flow) → thuộc tính SVG dùng gạch nối (data-flow)."""
    return {key.rstrip("_").replace("_", "-"): value for key, value in attrs.items()}

"""Chữ công thức trong SVG: một cú pháp nhỏ, dựng thành `<tspan>` (không cần MathJax).

`$...$` bật/tắt chữ nghiêng (biến số), `_{...}` là chỉ số dưới, `^{...}` là chỉ số trên. Dấu `$`
bên trong chỉ số chỉ đánh dấu chỉ số đó in nghiêng. Ví dụ: `"$H$_{$k$} ∈ ℝ^{250×960}"`.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from xml.sax.saxutils import escape

from scripts.svg_figure import MIN_FONT_PT, Canvas, text_width

MATH = 8.5  # cỡ chữ công thức
SCRIPT = 7.0  # chỉ số trên/dưới, bằng mức in tối thiểu
SHIFT = {"sub": -2.3, "super": 3.3}
_TOKEN = re.compile(r"(_\{[^}]*\}|\^\{[^}]*\}|\$)")


def segments(spec: str) -> Iterator[tuple[str, bool, str | None]]:
    """(đoạn chữ, in nghiêng, 'sub'/'super'/None) theo thứ tự xuất hiện."""
    italic = False
    for token in _TOKEN.split(spec):
        if not token:
            continue
        if token == "$":
            italic = not italic
        elif token[:2] in ("_{", "^{"):
            inner = token[2:-1]
            yield inner.replace("$", ""), italic or "$" in inner, \
                "sub" if token[0] == "_" else "super"
        else:
            yield token, italic, None
    if italic:
        raise ValueError(f"thiếu dấu $ đóng: {spec!r}")


def math_width(spec: str, size: float = MATH) -> float:
    return sum(text_width(t, SCRIPT if shift else size, False, it)
               for t, it, shift in segments(spec))


def math(c: Canvas, x: float, y: float, spec: str, *, box: str, size: float = MATH,
         anchor: str = "middle", fill: str = "#1F1F1F") -> float:
    """Một dòng công thức, y là đường chân chữ. Trả về bề rộng đo được."""
    if size < MIN_FONT_PT:
        raise ValueError(f"cỡ chữ {size} pt dưới mức in tối thiểu {MIN_FONT_PT} pt: {spec!r}")
    spans = []
    for text, italic, shift in segments(spec):
        attrs = ['font-style="italic"'] if italic else []
        if shift:
            attrs.append(f'font-size="{SCRIPT:g}" baseline-shift="{SHIFT[shift]:g}"')
        spans.append(f"<tspan {' '.join(attrs)}>{escape(text)}</tspan>" if attrs
                     else escape(text))
    c.raw(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size:g}" text-anchor="{anchor}" '
          f'fill="{fill}" data-box="{box}">{"".join(spans)}</text>')
    return math_width(spec, size)

"""Khối trình bày kiểu trung gian cho bộ slide v3: nhiều hình, vài dòng từ khóa, số vừa phải.

Nằm giữa bộ v1 (câu dài, bảng chữ, chữ 10–13 pt) và bộ v2 (gần như chỉ có số to). Mỗi slide một
hoặc hai hình (hình báo cáo, hình minh họa riêng hoặc biểu đồ PowerPoint), cột bên cạnh có vài
số lớn và 3–5 dòng từ khóa dạng "**Chữ đầu:** phần còn lại". Chữ trên slide không nhỏ hơn
`MIN_PT`; nền dùng chung với bộ v2 (`big.BG`) để đỡ chói khi chiếu.
"""

from __future__ import annotations

from pathlib import Path

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Pt

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import big, ui
from scripts.thesis_slides.big import BAR_GRAY, BG, CARD, INK, MUTED, Series

MIN_PT = 14
TITLE_PT = 26
KEY_PT = 16
CAPTION_PT = 14
MAX_WORDS_FRAME = 18      # mỗi khung chữ
# Chữ trên một slide chính, không tính tiêu đề và chân trang. Đếm bằng `check_style.words`
# (tiếng Việt: mỗi âm tiết một tiếng), trung vị bộ v1 khoảng 155–172, bộ v2 khoảng 28.
MAX_WORDS_SLIDE = 90
MAX_WORDS_APPENDIX = 110  # phụ lục chỉ mở khi được hỏi nên được dày hơn

NAVY, BLUE, GREEN, RED, YELLOW, WHITE = ui.NAVY, ui.BLUE, ui.GREEN, ui.RED, ui.YELLOW, ui.WHITE
LEFT, RIGHT, TOP, BOTTOM, WIDTH = ui.LEFT, ui.RIGHT, 1.38, 6.9, ui.WIDTH


def _style(slide, size: int = TITLE_PT) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = kit.rgb(BG)
    for shape in slide.shapes:
        if shape.name == "Title":
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(size)


def page(deck: Deck, section: int, heading: str):
    """Slide nội dung: nền dịu, tiêu đề từ khóa 26 pt."""
    slide = deck.content(section, heading)
    _style(slide)
    return slide


def appendix(deck: Deck, heading: str):
    slide = deck.appendix_slide(heading)
    _style(slide, 24)
    return slide


def card(slide, x, y, w, h, *, fill=CARD):
    return big.card(slide, x, y, w, h, fill=fill)


def fig(slide, path: Path, x, y, w, h, caption: str | None = None, *, frame=True):
    """Hình trong thẻ sáng; chú thích ngắn (14 pt) nằm trong khung, dưới hình."""
    if frame:
        card(slide, x, y, w, h, fill=WHITE)
    pad = 0.1 if frame else 0.0
    cap_h = 0.36 if caption else 0.0
    shape = kit.picture(slide, path, x + pad, y + pad, w - 2 * pad, h - 2 * pad - cap_h)
    if caption:
        kit.text(slide, x + pad + 0.05, y + h - pad - cap_h, w - 2 * pad - 0.1, cap_h, caption,
                 size=CAPTION_PT, italic=True, color=MUTED, anchor=MSO_ANCHOR.MIDDLE)
    return shape


def heading(slide, x, y, w, text, *, color=NAVY, size=18):
    kit.text(slide, x, y, w, size / 72 * 1.45, text, size=size, bold=True, color=color)
    return y + size / 72 * 1.45


def text_lines(text: str, width: float, size: float) -> int:
    """Ước lượng số dòng của chuỗi trong khung rộng `width` inch (Arial ≈ 0,52 em mỗi ký tự).

    Đo trên ảnh xuất bằng PowerPoint: chữ thường có dấu rộng khoảng 0,45 em, nhưng dòng có chữ
    hoa, chữ số và phần in đậm rộng hơn; thử 0,49 em thì cột hẹp bị chữ đè dòng sau. Ước lượng
    thừa chỉ tạo khoảng trống, nên giữ 0,52 em.
    """
    plain = text.replace("**", "")
    per_line = max(1, int(width / (size / 72 * 0.52)))
    return max(1, -(-len(plain) // per_line))


def fit_size(text: str, width: float, size: int, floor: int = 22) -> int:
    """Cỡ chữ lớn nhất (bước 2 pt, không dưới `floor`) để số in đậm nằm trên một dòng."""
    while size > floor and len(text) * size / 72 * 0.6 > width:
        size -= 2
    return size


def keylines(slide, x, y, w, items, *, size=KEY_PT, gap=0.14, color=NAVY, colors=None):
    """Dòng từ khóa có vạch màu bên trái; mục là chuỗi "**Chữ đầu:** phần còn lại".

    Mỗi dòng một khung chữ (để bộ kiểm đếm được số tiếng từng dòng); chiều cao theo số dòng.
    """
    top = y
    for index, item in enumerate(items):
        height = text_lines(item, w - 0.2, size) * size / 72 * 1.22 + 0.06
        mark = colors[index] if colors else color
        kit.box(slide, x, top + 0.04, 0.08, height - 0.06, fill=mark, line=None)
        kit.text(slide, x + 0.2, top, w - 0.2, height, item, size=size, color=INK, space=0)
        top += height + gap
    return top


def stat(slide, x, y, w, value, label, *, color=NAVY, value_size=36, size=14,
         align=PP_ALIGN.LEFT, label_h=None):
    """Số lớn và nhãn ngắn ngay dưới; trả về y kế tiếp."""
    label_h = label_h if label_h is not None else size / 72 * 1.5 * (2 if len(label) > 26 else 1)
    return big.stat(slide, x, y, w, value, label, color=color, value_size=value_size, size=size,
                    align=align, label_h=label_h)


def stat_cards(slide, items, x, y, w, h, *, cols=None, gap=0.16, value_size=32, size=14):
    """Hàng thẻ số; items = (giá trị, nhãn, màu)."""
    cols = cols or len(items)
    rows = (len(items) + cols - 1) // cols
    cell_w = (w - gap * (cols - 1)) / cols
    cell_h = (h - gap * (rows - 1)) / rows
    for index, (value, label, color) in enumerate(items):
        row, col = divmod(index, cols)
        left, top = x + col * (cell_w + gap), y + row * (cell_h + gap)
        card(slide, left, top, cell_w, cell_h)
        value_h = value_size / 72 * 1.3
        kit.text(slide, left + 0.18, top + 0.08, cell_w - 0.3, value_h, value,
                 size=fit_size(value, cell_w - 0.5, value_size), bold=True, color=color,
                 anchor=MSO_ANCHOR.BOTTOM)
        kit.text(slide, left + 0.18, top + 0.12 + value_h, cell_w - 0.3,
                 cell_h - value_h - 0.18, label, size=size, color=MUTED)


def chip(slide, x, y, w, h, text, *, fill=NAVY, color=WHITE, size=16):
    return big.chip(slide, x, y, w, h, text, fill=fill, color=color, size=size)


def chips(slide, labels, x, y, w, h, *, fills=None, size=15, gap=0.14, color=WHITE):
    """Hàng thẻ chia đều bề ngang."""
    width = (w - gap * (len(labels) - 1)) / len(labels)
    for index, label in enumerate(labels):
        fill = fills[index] if fills else NAVY
        text_color = NAVY if fill == YELLOW else color
        chip(slide, x + index * (width + gap), y, width, h, label, fill=fill, color=text_color,
             size=size)


def chain(slide, items, x, y, w, h, *, size=16, gap=0.45, fills=None):
    big.chain(slide, items, x, y, w, h, size=size, gap=gap, fills=fills)


def message(slide, text, *, y=6.36, h=0.52, color=NAVY, fill=WHITE, x=LEFT, w=WIDTH):
    """Một dòng kết luận ngắn ở đáy slide (in đậm, có vạch màu)."""
    kit.box(slide, x, y, w, h, fill=fill, line=None, rounded=True)
    kit.box(slide, x, y + 0.08, 0.08, h - 0.16, fill=color, line=None)
    kit.text(slide, x + 0.25, y, w - 0.35, h, text, size=17, bold=True, color=color,
             anchor=MSO_ANCHOR.MIDDLE)


def bars(slide, x, y, w, h, categories, series, **options):
    """Biểu đồ cột của `big.bars` với cỡ chữ vừa (nhãn 16 pt, nhóm 14 pt)."""
    options.setdefault("cat_size", 14)
    options.setdefault("label_size", 16)
    options.setdefault("title_size", 16)
    return big.bars(slide, x, y, w, h, categories, series, **options)


def table(slide, header, rows, x, y, w, *, widths=None, row_h=0.42, shade_rows=()):
    """Bảng chữ 14 pt (chỉ dùng ở phụ lục và chỗ thật sự cần so hàng)."""
    return ui.simple_table(slide, header, rows, x, y, w, widths=widths, size=MIN_PT,
                           row_h=row_h, shade_rows=shade_rows)


def closing(deck: Deck, kicker: str, lines: list[str], foot: str, notes: str):
    """Slide kết nền tối: một câu lớn, vài dòng phụ (mỗi dòng một khung); mọi chữ từ 15 pt."""
    slide = deck.dark()
    kit.text(slide, 0.9, 0.95, 11.5, 0.5, kicker, size=18, bold=True, color=YELLOW)
    kit.text(slide, 0.9, 1.6, 11.5, 2.2, lines[0], size=34, bold=True, color=WHITE)
    for index, line in enumerate(lines[1:]):
        kit.text(slide, 0.9, 3.95 + index * 0.6, 11.5, 0.55, line, size=20, color="D6E2F0",
                 bullets=True)
    kit.text(slide, 0.9, 6.45, 11.5, 0.45, foot, size=15, color="A9BCD3", italic=True)
    kit.notes(slide, notes)
    return slide


def comma(value: float, digits: int) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def series(name, values, digits, colors) -> Series:
    labels = [comma(v, digits) if digits else f"{v:,}".replace(",", ".") for v in values]
    return Series(name, values, labels, colors)


def numbered(slide, items, x, y, w, *, size=KEY_PT, step=0.62, color=NAVY):
    """Danh sách có số trong vòng tròn; mục có thể chứa **đậm**."""
    for index, item in enumerate(items):
        top = y + index * step
        kit.badge(slide, x, top + 0.02, str(index + 1), size=0.38, fill=color, color=WHITE,
                  font=MIN_PT, oval=True)
        kit.text(slide, x + 0.52, top, w - 0.52, step, item, size=size, color=INK)


__all__ = ["BAR_GRAY", "BG", "BLUE", "CARD", "GREEN", "INK", "MUTED", "NAVY", "RED", "Series",
           "WHITE", "YELLOW", "bars", "card", "chain", "chip", "chips", "closing", "comma", "fig",
           "fit_size", "heading", "keylines", "message", "numbered", "page", "series", "stat",
           "stat_cards", "table"]

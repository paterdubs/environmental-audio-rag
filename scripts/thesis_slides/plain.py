"""Khối trình bày đơn giản cho bộ slide hội đồng v5.

Người dùng thấy bộ v3/v4 "giống AI" vì nhiều thẻ màu, chip và dải kết luận. Bộ v5 chỉ có: nền
trắng, tiêu đề đánh số theo mục, một hình lớn, vài từ khóa hoặc vài số lớn đặt trên nền trắng
(không khung, không viền, không dải màu). Chữ không nhỏ hơn 14 pt (`check_style`).

Bố cục theo lưới cố định để các slide giống nhau về nhịp (người dùng: thầy rất để ý bố cục):

- `figure_side`: hình một bên, cột số hoặc từ khóa bên kia, căn giữa theo chiều cao hình.
- `figure_row`: hình rộng, một hàng từ khóa hoặc số bên dưới.
- `text_rows`: slide chữ (nội dung, câu hỏi, kết luận).

Mọi khối được căn giữa theo chiều dọc trong vùng nội dung (`CONTENT_TOP`–`CONTENT_BOTTOM`), nên
không còn slide dồn lên nửa trên. Màu số theo nghĩa: xanh đậm là số thường, xanh lá là cải thiện,
đỏ là chỗ lỗi tìm ra.

Đầu slide (`page`): dòng tên phần nhỏ phía trên, tiêu đề đánh số, một câu ý chính màu xám bên dưới,
và vạch tiến độ tám phần (phần đang trình bày tô đậm), để thầy luôn biết đang ở đâu.

Nhãn mức đóng góp (`tags`, thầy dặn tách rõ cái của nhóm và cái dùng lại): ghi ngay sau tên phần,
mỗi mức một màu, cùng màu với sơ đồ đóng góp ở slide 8.1 (`LEVELS`).

Nền (người dùng thấy nền trắng quá trống): nền xám xanh nhạt, nội dung đặt trong một khung trắng bo
góc có bóng mờ, và họa tiết góc phải trên lấy từ bìa IUH (tam giác xanh đậm, vạch vàng chéo).
"""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

from lxml import etree
from PIL import Image
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import ui

NAVY, BLUE, GREEN, RED, WHITE = ui.NAVY, ui.BLUE, ui.GREEN, ui.RED, ui.WHITE
INK = "17212B"
MUTED = "667085"
LEFT, WIDTH = ui.LEFT, ui.WIDTH
RIGHT = LEFT + WIDTH
TOP = 1.9           # dưới tiêu đề và câu ý chính
CONTENT_TOP = 1.98
CONTENT_BOTTOM = 6.72
CONTENT_H = CONTENT_BOTTOM - CONTENT_TOP
TITLE_PT = 28
KICKER_PT = 14
LEAD_PT = 17
SECTIONS = 8
TRACK_DONE, TRACK_TODO = "9DB2CE", "D5DCE5"
PAGE_BG = "EEF2F7"
PANEL_LINE = "DCE3EC"
PANEL_X, PANEL_RIGHT, PANEL_BOTTOM = 0.27, 13.06, 6.88
TRACK_RIGHT = 10.95       # vạch tiến độ dừng trước họa tiết góc
WORD_PT = 20
LABEL_PT = 15
VALUE_PT = 36
CAPTION_PT = 14
CAPTION_H = 0.42
COLUMN_GAP = 0.6
KICKER_W = 6.9            # dòng tên phần dừng trước vạch tiến độ
AMBER, REUSE = "B45309", MUTED
# Bốn mức đóng góp: nhãn trên dòng tên phần và màu trong sơ đồ 8.1 (figures_v5.LEVEL_COLORS).
LEVELS = {
    "propose": ("NHÓM ĐỀ XUẤT", GREEN),
    "extend": ("PHÁT TRIỂN THÊM", AMBER),
    "found": ("NHÓM TÌM RA", RED),
    "reuse": ("DÙNG LẠI", REUSE),
}


@dataclass(frozen=True)
class Num:
    """Một số lớn và nhãn xám bên dưới."""
    value: str
    label: str
    color: str = NAVY
    size: int = VALUE_PT


@dataclass(frozen=True)
class Word:
    """Một dòng từ khóa; `**đậm**` cho chữ đầu."""
    text: str
    size: int = WORD_PT
    color: str = INK


Block = Num | Word


def page(deck: Deck, section: int, heading: str, lead: str | None = None, *,
         chrome: bool = True, tags: Sequence[str] = ()):
    """Slide nội dung: nền xám xanh nhạt, khung trắng chứa nội dung, tiêu đề đánh số theo mục.

    Bỏ ô số phần ("05") của khung chung: số mục đã nằm trong tiêu đề. `chrome` thêm dòng tên phần
    và vạch tiến độ; `lead` là câu ý chính xám dưới tiêu đề (không chứa số cần đọc); `tags` là các
    khóa của `LEVELS`, ghi sau tên phần.
    """
    slide = deck.content(section, heading)
    _dress(slide, f"0{section}", chrome)
    if chrome:
        kit.text(slide, LEFT, 0.3, KICKER_W, 0.32, kicker(section, deck.sections[section], tags),
                 size=KICKER_PT, bold=True, color=BLUE)
        tracker(slide, section, count=len(deck.sections))
    if lead:
        kit.text(slide, LEFT, 1.24, WIDTH - 1.5, 0.42, lead, size=LEAD_PT, color=MUTED)
    return slide


def appendix_page(deck: Deck, heading: str, lead: str | None = None, *,
                  tags: Sequence[str] = ()):
    """Slide phụ lục cùng kiểu `page`, nhưng dòng trên cùng ghi "PHỤ LỤC N · DÀNH CHO HỎI ĐÁP"
    (màu xám) và không có vạch tiến độ; chân trang do `Deck.appendix_slide` ghi."""
    slide = deck.appendix_slide(heading)
    _dress(slide, "PL", True)
    runs = [kit.Run(f"PHỤ LỤC {deck.appendix} · DÀNH CHO HỎI ĐÁP", bold=True, color=MUTED),
            *_tag_runs(tags)]
    kit.text(slide, LEFT, 0.3, KICKER_W + 3.0, 0.32, runs, size=KICKER_PT, bold=True,
             color=MUTED)
    if lead:
        kit.text(slide, LEFT, 1.24, WIDTH - 1.5, 0.42, lead, size=LEAD_PT, color=MUTED)
    return slide


def _dress(slide, badge: str, chrome: bool) -> None:
    """Nền nhạt, tiêu đề cỡ lớn đặt lại chỗ, bỏ ô số phần của khung chung, khung trắng, họa tiết."""
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = kit.rgb(PAGE_BG)
    for shape in list(slide.shapes):
        if shape.name == "Title":
            shape.left, shape.top = Inches(LEFT), Inches(0.62 if chrome else 0.42)
            shape.width, shape.height = Inches(WIDTH), Inches(0.62)
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(TITLE_PT)
        elif shape.has_text_frame and shape.text_frame.text == badge:
            shape._element.getparent().remove(shape._element)
    panel(slide, 1.78 if chrome else 1.25)
    corner(slide)


def kicker(section: int, name: str, tags: Sequence[str] = ()) -> list[kit.Run]:
    """Dòng tên phần, rồi mỗi nhãn mức đóng góp một ô vuông màu và chữ cùng màu."""
    return [kit.Run(f"PHẦN {section} · {name.upper()}", bold=True, color=BLUE), *_tag_runs(tags)]


def _tag_runs(tags: Sequence[str]) -> list[kit.Run]:
    runs = []
    for key in tags:
        label, color = LEVELS[key]
        runs.append(kit.Run(f"     ■ {label}", bold=True, color=color))
    return runs


def panel(slide, top: float) -> None:
    """Khung trắng bo góc nhẹ, viền mảnh, bóng mờ phía dưới; chứa toàn bộ nội dung slide."""
    shape = kit.box(slide, PANEL_X, top, PANEL_RIGHT - PANEL_X, PANEL_BOTTOM - top,
                    fill="FFFFFF", line=PANEL_LINE, rounded=True, name="Panel")
    shape.adjustments[0] = 0.025
    sp_pr = shape._element.spPr
    for old in sp_pr.findall(qn("a:effectLst")):
        sp_pr.remove(old)
    sp_pr.append(etree.fromstring(
        '<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        '<a:outerShdw blurRad="88900" dist="19050" dir="5400000" algn="t" rotWithShape="0">'
        '<a:srgbClr val="1B2A41"><a:alpha val="14000"/></a:srgbClr></a:outerShdw></a:effectLst>'))


def _polygon(slide, points: Sequence[tuple[float, float]], color: str, name: str) -> None:
    builder = slide.shapes.build_freeform(Inches(points[0][0]), Inches(points[0][1]))
    builder.add_line_segments([(Inches(x), Inches(y)) for x, y in points[1:]], close=True)
    shape = builder.convert_to_shape()
    shape.fill.solid()
    shape.fill.fore_color.rgb = kit.rgb(color)
    shape.line.fill.background()
    shape.shadow.inherit = False
    shape.name = name


def corner(slide, *, dark: bool = False) -> None:
    """Họa tiết góc phải trên theo bìa IUH: tam giác xanh đậm, dải xanh, vạch vàng song song."""
    edge = 13.333
    _polygon(slide, [(11.95, 0), (edge, 0), (edge, 1.1)], BLUE if dark else NAVY, "Corner navy")
    _polygon(slide, [(11.55, 0), (11.8, 0), (edge, 1.22), (edge, 1.42)],
             NAVY if dark else BLUE, "Corner blue")
    _polygon(slide, [(11.3, 0), (11.38, 0), (edge, 1.56), (edge, 1.62)], kit.YELLOW,
             "Corner yellow")


def tracker(slide, section: int, *, count: int = SECTIONS, w: float = 0.34, h: float = 0.08,
            gap: float = 0.07) -> None:
    """Mỗi phần một vạch ngắn ở góc phải trên (bộ v5 tám, bộ v6 năm): phần đã qua xanh nhạt, phần
    đang trình bày xanh đậm."""
    x = TRACK_RIGHT - count * w - (count - 1) * gap
    for index in range(1, count + 1):
        color = NAVY if index == section else TRACK_DONE if index < section else TRACK_TODO
        kit.box(slide, x + (index - 1) * (w + gap), 0.42, w, h, fill=color, line=None)


@contextmanager
def area(right: float) -> Iterator[None]:
    """Tạm đặt lề phải của vùng nội dung (bộ v6 theo template IUH v2: dải chữ dọc ở mép phải).

    Các hàm bố cục của module đọc `RIGHT`/`WIDTH` lúc gọi, nên chỉ cần đổi hai biến này; ra khỏi
    khối thì trả lại giá trị cũ, các bộ khác dựng trong cùng tiến trình không bị ảnh hưởng.
    """
    global RIGHT, WIDTH
    saved = RIGHT, WIDTH
    RIGHT, WIDTH = right, right - LEFT
    try:
        yield
    finally:
        RIGHT, WIDTH = saved


# ---------------------------------------------------------------- đo kích thước

def _lines(text: str, w: float, size: float) -> int:
    """Số dòng ước lượng của một đoạn chữ Arial ở cỡ `size` trong bề rộng `w` inch."""
    chars = len(text.replace("**", ""))
    return max(1, round(chars * size * 0.0072 / w + 0.45))


def _line_h(size: float) -> float:
    return size / 72 * 1.3


def block_height(block: Block, w: float) -> float:
    if isinstance(block, Num):
        return block.size / 72 * 1.25 + 0.04 + _lines(block.label, w, LABEL_PT) * _line_h(LABEL_PT)
    return _lines(block.text, w, block.size) * _line_h(block.size)


def blocks_height(blocks: Sequence[Block], w: float, gap: float) -> float:
    return sum(block_height(b, w) for b in blocks) + gap * max(0, len(blocks) - 1)


def fit(path: Path, w: float, h: float) -> tuple[float, float]:
    """Kích thước ảnh khi vừa khung w × h, giữ tỷ lệ."""
    with Image.open(path) as image:
        ratio = image.width / image.height
    return (h * ratio, h) if w / h > ratio else (w, w / ratio)


# ---------------------------------------------------------------- vẽ

def draw_block(slide, x: float, y: float, w: float, block: Block) -> float:
    """Vẽ một khối tại (x, y); trả về y ngay dưới khối."""
    height = block_height(block, w)
    if isinstance(block, Num):
        value_h = block.size / 72 * 1.25
        kit.text(slide, x, y, w, value_h, block.value, size=block.size, bold=True,
                 color=block.color, anchor=MSO_ANCHOR.BOTTOM)
        kit.text(slide, x, y + value_h + 0.04, w, height - value_h - 0.04, block.label,
                 size=LABEL_PT, color=MUTED)
    else:
        kit.text(slide, x, y, w, height, block.text, size=block.size, color=block.color)
    return y + height


def column(slide, x: float, y: float, w: float, blocks: Sequence[Block], *,
           gap: float = 0.45) -> float:
    for block in blocks:
        y = draw_block(slide, x, y, w, block) + gap
    return y - gap


def picture(slide, path: Path, x: float, y: float, w: float, h: float,
            caption: str | None = None) -> None:
    """Ảnh đúng kích thước w × h tại (x, y); chú thích xám nghiêng ngay dưới, canh trái ảnh."""
    slide.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w), Inches(h))
    if caption:
        kit.text(slide, x, y + h + 0.08, max(w, 4.0), CAPTION_H - 0.08, caption,
                 size=CAPTION_PT, italic=True, color=MUTED)


def figure_side(slide, path: Path, blocks: Sequence[Block], *, fig_w: float = 8.0,
                caption: str | None = None, gap: float = 0.45, right: bool = False,
                max_h: float | None = None) -> None:
    """Hình một bên (mặc định trái), cột khối bên kia; cả hai căn giữa theo chiều dọc."""
    cap = CAPTION_H if caption else 0.0
    pic_w, pic_h = fit(path, fig_w, (max_h or CONTENT_H) - cap)
    top = CONTENT_TOP + (CONTENT_H - pic_h - cap) / 2
    col_w = WIDTH - pic_w - COLUMN_GAP
    if right:
        pic_x, col_x = RIGHT - pic_w, LEFT
    else:
        pic_x, col_x = LEFT, LEFT + pic_w + COLUMN_GAP
    picture(slide, path, pic_x, top, pic_w, pic_h, caption)
    col_h = blocks_height(blocks, col_w, gap)
    column(slide, col_x, top + (pic_h - col_h) / 2, col_w, blocks, gap=gap)


def row(slide, y: float, blocks: Sequence[Block], *, x: float | None = None,
        w: float | None = None) -> float:
    """Các khối chia đều theo hàng ngang; trả về chiều cao hàng."""
    x = LEFT if x is None else x
    w = WIDTH if w is None else w
    step = w / len(blocks)
    for index, block in enumerate(blocks):
        draw_block(slide, x + index * step, y, step - 0.4, block)
    return row_height(blocks, w)


def row_height(blocks: Sequence[Block], w: float | None = None) -> float:
    step = (WIDTH if w is None else w) / len(blocks)
    return max(block_height(b, step - 0.4) for b in blocks)


def figure_row(slide, path: Path, blocks: Sequence[Block] = (), *, caption: str | None = None,
               max_fig_h: float = 3.7, gap: float = 0.45) -> None:
    """Hình rộng căn giữa, một hàng khối bên dưới; cả khối căn giữa theo chiều dọc."""
    cap = CAPTION_H if caption else 0.0
    below = row_height(blocks) + gap if blocks else 0.0
    pic_w, pic_h = fit(path, WIDTH, min(max_fig_h, CONTENT_H - cap - below))
    top = CONTENT_TOP + (CONTENT_H - pic_h - cap - below) / 2
    picture(slide, path, LEFT + (WIDTH - pic_w) / 2, top, pic_w, pic_h, caption)
    if blocks:
        row(slide, top + pic_h + cap + gap, blocks)


def text_rows(slide, rows: Sequence[tuple[str, ...]], *, head_w: float = 1.0,
              size: int = 24, head_size: int | None = None, gap: float = 0.5,
              foot: str | None = None, head_color: str = NAVY, sub_size: int = 17) -> None:
    """Slide chữ: mỗi hàng một nhãn đậm bên trái, một câu bên phải và (tùy chọn) một dòng phụ xám
    bên dưới câu; cả khối căn giữa theo chiều dọc."""
    head_size = head_size or size
    body_x = LEFT + 0.3 + head_w
    body_w = RIGHT - body_x

    def heights(row: tuple[str, ...]) -> tuple[float, float]:
        main = max(_lines(row[1], body_w, size) * _line_h(size), _line_h(head_size))
        sub = _lines(row[2], body_w, sub_size) * _line_h(sub_size) + 0.06 if len(row) > 2 else 0
        return main, sub

    sizes = [heights(row) for row in rows]
    foot_h = (_line_h(18) + gap) if foot else 0.0
    total = sum(a + b for a, b in sizes) + gap * (len(rows) - 1) + foot_h
    y = CONTENT_TOP + (CONTENT_H - total) / 2
    for row, (main_h, sub_h) in zip(rows, sizes, strict=True):
        kit.text(slide, LEFT + 0.3, y, head_w, main_h, row[0], size=head_size, bold=True,
                 color=head_color)
        kit.text(slide, body_x, y, body_w, main_h, row[1], size=size, color=INK)
        if len(row) > 2:
            kit.text(slide, body_x, y + main_h + 0.06, body_w, sub_h - 0.06, row[2],
                     size=sub_size, color=MUTED)
        y += main_h + sub_h + gap
    if foot:
        kit.text(slide, body_x, y, body_w, _line_h(18), foot, size=18, color=MUTED)


# ---------------------------------------------------------------- hàm cũ (giữ cho tương thích)

def figure(slide, path: Path, x: float, y: float, w: float, h: float,
           caption: str | None = None):
    """Hình vừa khung, không viền; chú thích xám ngay dưới hình nếu có."""
    cap_h = 0.4 if caption else 0.0
    shape = kit.picture(slide, path, x, y, w, h - cap_h, align="top")
    if caption:
        bottom = (shape.top + shape.height) / 914400
        kit.text(slide, shape.left / 914400, bottom + 0.06, max(shape.width / 914400, 4.0), 0.34,
                 caption, size=CAPTION_PT, italic=True, color=MUTED)
    return shape


def words(slide, x: float, y: float, w: float, items: Sequence[str], *, size: int = WORD_PT,
          gap: float = 0.32, color: str = INK) -> float:
    """Từ khóa, mỗi dòng một khung; `**đậm**` cho chữ đầu. Trả về y sau dòng cuối."""
    for item in items:
        y = draw_block(slide, x, y, w, Word(item, size, color)) + gap
    return y


__all__ = ["AMBER", "BLUE", "CONTENT_TOP", "GREEN", "INK", "LEFT", "LEVELS", "MUTED", "NAVY", "Num",
           "RED", "TOP", "WIDTH", "Word", "appendix_page", "area", "column", "corner", "figure",
           "figure_row", "figure_side", "fit", "kicker", "page", "panel", "picture", "row",
           "text_rows", "tracker", "words"]

"""Khối trình bày kiểu tối giản cho slide báo cáo tiến độ: ít chữ, số to, biểu đồ chữ lớn.

Nền xám xanh dịu thay cho nền trắng để chữ đỡ chói khi chiếu; chữ trên slide không nhỏ hơn
`MIN_PT`. Biểu đồ là biểu đồ PowerPoint (sửa được), nhãn số ghi sẵn bằng dấu phẩy thập phân để
không phụ thuộc cài đặt vùng của máy chiếu, và để bộ kiểm số đọc được.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from lxml import etree
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import ui

BG = "E9EEF3"        # nền slide: xám xanh nhạt, đỡ chói hơn trắng
CARD = "F7F9FB"      # thẻ sáng hơn nền một bậc
INK = "1F2A37"       # chữ thân
MUTED = "4A5565"     # chữ phụ, vẫn đủ tương phản trên nền BG
BAR_GRAY = "98A4B3"  # cột "trước" / hệ so sánh
MIN_PT = 16
TITLE_PT = 30


def page(deck: Deck, section: int, heading: str):
    """Slide nội dung: nền dịu, tiêu đề từ khóa cỡ lớn."""
    slide = deck.content(section, heading)
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = kit.rgb(BG)
    for shape in slide.shapes:
        if shape.name == "Title":
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(TITLE_PT)
    return slide


def card(slide, x, y, w, h, *, fill=CARD):
    return kit.box(slide, x, y, w, h, fill=fill, line=None, rounded=True)


def stat(slide, x, y, w, value, label, *, color=ui.NAVY, value_size=54, size=18,
         align=PP_ALIGN.LEFT, label_h=0.75):
    """Số lớn và nhãn ngắn ngay dưới."""
    value_h = value_size / 72 * 1.3
    kit.text(slide, x, y, w, value_h, value, size=value_size, bold=True, color=color,
             align=align, anchor=MSO_ANCHOR.BOTTOM)
    kit.text(slide, x, y + value_h, w, label_h, label, size=size, color=MUTED, align=align)
    return y + value_h + label_h


def heading(slide, x, y, w, text, *, color=ui.NAVY, size=20, align=PP_ALIGN.LEFT):
    kit.text(slide, x, y, w, size / 72 * 1.5, text, size=size, bold=True, color=color,
             align=align)


def chip(slide, x, y, w, h, text, *, fill=ui.NAVY, color=ui.WHITE, size=18):
    return ui.pill(slide, x, y, w, h, text, fill=fill, color=color, size=size)


def chain(slide, items, x, y, w, h, *, size=20, gap=0.5, fills=None):
    """Chuỗi nhãn nối bằng mũi tên: A → B → C."""
    box_w = (w - gap * (len(items) - 1)) / len(items)
    for index, item in enumerate(items):
        left = x + index * (box_w + gap)
        fill = fills[index] if fills else ui.NAVY
        chip(slide, left, y, box_w, h, item, fill=fill, size=size)
        if index < len(items) - 1:
            kit.arrow(slide, left + box_w + 0.1, y + h / 2 - 0.15, gap - 0.2, 0.3,
                      color=MUTED)


def bullets(slide, x, y, w, items, *, size=22, step=0.72, color=ui.NAVY, mark=None):
    """Danh sách từ khóa có ô số tròn."""
    for index, item in enumerate(items):
        top = y + index * step
        kit.badge(slide, x, top + 0.04, mark or str(index + 1), size=0.42, fill=color,
                  color=ui.WHITE, font=MIN_PT, oval=True)
        kit.text(slide, x + 0.6, top, w - 0.6, step, item, size=size, color=INK,
                 anchor=MSO_ANCHOR.TOP)


# ---------------------------------------------------------------- biểu đồ
@dataclass(frozen=True)
class Series:
    name: str
    values: Sequence[float]
    labels: Sequence[str]
    colors: Sequence[str]  # một màu cho cả dãy, hoặc mỗi cột một màu


def bars(slide, x, y, w, h, categories, series: Sequence[Series], *, horizontal=False,
         title=None, max_value=None, cat_size=18, label_size=20, gap=55, legend=False,
         show_categories=True, title_size=20, headroom=1.22):
    """Biểu đồ cột/thanh, không trục số, không lưới; số ghi ngay trên cột."""
    data = CategoryChartData()
    data.categories = list(categories)
    for item in series:
        data.add_series(item.name, list(item.values))
    kind = XL_CHART_TYPE.BAR_CLUSTERED if horizontal else XL_CHART_TYPE.COLUMN_CLUSTERED
    graphic = slide.shapes.add_chart(kind, Inches(x), Inches(y), Inches(w), Inches(h), data)
    chart = graphic.chart
    chart.font.name, chart.font.size = kit.FONT, Pt(cat_size)
    chart.has_title = bool(title)
    if title:
        frame = chart.chart_title.text_frame
        frame.text = title
        font = frame.paragraphs[0].runs[0].font
        font.size, font.bold, font.name = Pt(title_size), True, kit.FONT
        font.color.rgb = kit.rgb(ui.NAVY)
    chart.has_legend = legend
    if legend:
        chart.legend.position = XL_LEGEND_POSITION.TOP
        chart.legend.include_in_layout = False
        chart.legend.font.size, chart.legend.font.name = Pt(cat_size), kit.FONT
    plot = chart.plots[0]
    plot.gap_width = gap
    if len(series) > 1:
        plot.overlap = -10
    for item, plotted in zip(series, plot.series, strict=True):
        _paint(plotted, item, label_size, w, h)
    value_axis = chart.value_axis
    value_axis.visible = False
    value_axis.has_major_gridlines = False
    value_axis.minimum_scale = 0
    # Chừa khoảng trên cột dài nhất cho nhãn số, để nhãn không chạm tiêu đề hay mép.
    value_axis.maximum_scale = max_value or headroom * max(max(s.values) for s in series)
    axis = chart.category_axis
    axis.tick_labels.font.size, axis.tick_labels.font.name = Pt(cat_size), kit.FONT
    axis.tick_labels.font.color.rgb = kit.rgb(INK)
    axis.format.line.color.rgb = kit.rgb(BAR_GRAY)
    axis.has_major_gridlines = False
    if not show_categories:
        axis.visible = False
    if horizontal:
        axis.reverse_order = True
    _transparent(chart)
    return graphic


def _paint(plotted, item: Series, label_size: int, chart_w: float, chart_h: float) -> None:
    colors = list(item.colors)
    if len(colors) == 1:
        plotted.format.fill.solid()
        plotted.format.fill.fore_color.rgb = kit.rgb(colors[0])
    for index, label in enumerate(item.labels):
        point = plotted.points[index]
        if len(colors) > 1:
            point.format.fill.solid()
            point.format.fill.fore_color.rgb = kit.rgb(colors[index])
        data_label = point.data_label
        frame = data_label.text_frame
        frame.text = label
        frame.word_wrap = False  # "0,2965" không được ngắt thành "0,2 / 965"
        font = frame.paragraphs[0].runs[0].font
        font.size, font.bold, font.name = Pt(label_size), True, kit.FONT
        font.color.rgb = kit.rgb(INK)
        data_label.position = XL_LABEL_POSITION.OUTSIDE_END
        _label_size(data_label._dLbl, label, label_size, chart_w, chart_h)


C15 = "http://schemas.microsoft.com/office/drawing/2012/chart"
LABEL_LAYOUT_URI = "{CE6537A1-D6FC-4f65-9D91-7224C49458BB}"


def _label_size(d_lbl, label: str, size: int, chart_w: float, chart_h: float) -> None:
    """Đặt khung nhãn đủ rộng cho cả chuỗi: PowerPoint tự ngắt nhãn theo bề rộng cột hẹp,
    và chỉ nghe kích thước nhãn qua phần mở rộng c15:layout (Office 2013 trở lên)."""
    width = (len(label) * 0.6 * size / 72 + 0.25) / chart_w
    height = (size / 72 * 1.7) / chart_h
    ext_lst = d_lbl.find(qn("c:extLst"))
    if ext_lst is None:
        ext_lst = etree.SubElement(d_lbl, qn("c:extLst"))
    ext = etree.SubElement(ext_lst, qn("c:ext"), uri=LABEL_LAYOUT_URI)
    layout = etree.SubElement(ext, f"{{{C15}}}layout", nsmap={"c15": C15})
    manual = etree.SubElement(layout, qn("c:manualLayout"))
    etree.SubElement(manual, qn("c:w"), val=f"{min(width, 0.95):.4f}")
    etree.SubElement(manual, qn("c:h"), val=f"{min(height, 0.5):.4f}")


def _no_fill_sppr() -> etree._Element:
    sp_pr = etree.SubElement(etree.Element("dummy"), qn("c:spPr"))
    etree.SubElement(sp_pr, qn("a:noFill"))
    line = etree.SubElement(sp_pr, qn("a:ln"))
    etree.SubElement(line, qn("a:noFill"))
    return sp_pr


def _transparent(chart) -> None:
    """Bỏ nền trắng của vùng biểu đồ và vùng vẽ, để biểu đồ nằm trên nền slide."""
    space = chart._chartSpace
    for old in space.findall(qn("c:spPr")):
        space.remove(old)
    space.find(qn("c:chart")).addnext(_no_fill_sppr())
    plot_area = space.find(qn("c:chart")).find(qn("c:plotArea"))
    for old in plot_area.findall(qn("c:spPr")):
        plot_area.remove(old)
    ext = plot_area.find(qn("c:extLst"))
    if ext is not None:
        ext.addprevious(_no_fill_sppr())
    else:
        plot_area.append(_no_fill_sppr())


def range_line(slide, x, y, w, *, low, high, band, points, ticks, size=18):
    """Trục số ngang: dải xám là khoảng của một nhóm, chấm màu là một điểm có KTC.

    band = (từ, đến, nhãn); points = [(giá trị, KTC dưới, KTC trên, nhãn, màu)];
    ticks = [(giá trị, chữ hiện)].
    """
    def at(value: float) -> float:
        return x + (value - low) / (high - low) * w

    axis_y = y + 1.35
    kit.box(slide, x, axis_y, w, 0.03, fill=MUTED, line=None)
    for value, shown in ticks:
        kit.box(slide, at(value) - 0.01, axis_y - 0.08, 0.03, 0.19, fill=MUTED, line=None)
        kit.text(slide, at(value) - 0.7, axis_y + 0.14, 1.4, 0.4, shown, size=size,
                 color=MUTED, align=PP_ALIGN.CENTER)
    zero = at(0.0)
    ui.line(slide, zero, axis_y - 0.8, zero, axis_y + 0.1, color=MUTED, width=1.5, dash=True)
    start, end, label = band
    kit.box(slide, at(start), axis_y - 0.62, at(end) - at(start), 0.42, fill=BAR_GRAY,
            line=None, rounded=True)
    kit.text(slide, x, y - 0.12, 3.6, 0.4, label, size=size, bold=True, color=MUTED)
    for value, ci_low, ci_high, label, color in points:
        ui.line(slide, at(ci_low), axis_y - 0.41, at(ci_high), axis_y - 0.41, color=color,
                width=4)
        kit.badge(slide, at(value) - 0.17, axis_y - 0.58, "", size=0.34, fill=color,
                  color=color, font=MIN_PT, oval=True)
        kit.text(slide, at(value) - 1.6, y - 0.12, 3.2, 0.4, label, size=size, bold=True,
                 color=color, align=PP_ALIGN.CENTER)


__all__ = ["BAR_GRAY", "BG", "CARD", "INK", "MIN_PT", "MUTED", "Series", "bars", "bullets",
           "card", "chain", "chip", "heading", "page", "range_line", "stat"]

"""Thao tác nhỏ trên tệp pptx có sẵn: nhân bản slide, đổi thứ tự, thay chữ, dựng lại bảng.

Dùng khi bộ slide đã được người dùng sửa tay trong PowerPoint (hình đổi thành hình vẽ,
thẻ có bóng đổ), nên không thể dựng lại từ mã mà chỉ được sửa trên chính tệp đó.
"""

from __future__ import annotations

import copy
import math
from pathlib import Path

from lxml import etree
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

R_ATTRS = (qn("r:embed"), qn("r:link"), qn("r:id"))
SHAPE_TAGS = {qn(f"p:{tag}") for tag in ("sp", "pic", "graphicFrame", "grpSp", "cxnSp")}
EMU_PER_INCH = 914400


def shape(slide, name: str):
    """Hình đầu tiên mang tên `name`; báo lỗi rõ nếu không có."""
    for item in slide.shapes:
        if item.name == name:
            return item
    raise KeyError(f"slide không có hình tên {name!r}")


def shapes_named(slide, prefix: str) -> list:
    return [item for item in slide.shapes if item.name.startswith(prefix)]


def duplicate_slide(prs, source):
    """Nhân bản `source` vào cuối bộ, giữ hình, bảng và ảnh (không dùng cho slide có biểu đồ)."""
    target = prs.slides.add_slide(source.slide_layout)
    tree = target.shapes._spTree
    for child in list(tree):
        if child.tag in SHAPE_TAGS:
            tree.remove(child)
    mapping = {}
    for rel_id, rel in source.part.rels.items():
        if rel.is_external or "slideLayout" in rel.reltype or "notesSlide" in rel.reltype:
            continue
        if "chart" in rel.reltype:
            raise ValueError("duplicate_slide không chép được slide có biểu đồ")
        mapping[rel_id] = target.part.relate_to(rel.target_part, rel.reltype)
    for child in source.shapes._spTree:
        if child.tag in SHAPE_TAGS:
            clone = copy.deepcopy(child)
            _remap_rels(clone, mapping)
            tree.append(clone)
    return target


def _remap_rels(element, mapping: dict[str, str]) -> None:
    for node in element.iter():
        for attr in R_ATTRS:
            value = node.get(attr)
            if value in mapping:
                node.set(attr, mapping[value])


def reorder(prs, slides: list) -> None:
    """Đặt lại thứ tự slide; danh sách phải chứa đủ mọi slide, mỗi slide một lần."""
    id_list = prs.slides._sldIdLst
    by_rid = {item.rId: item for item in id_list}
    wanted = [prs.part.relate_to(slide.part, _SLIDE_REL) for slide in slides]
    if sorted(wanted) != sorted(by_rid) or len(set(wanted)) != len(wanted):
        raise ValueError("thứ tự mới phải gồm đủ mọi slide, không lặp")
    elements = [by_rid[rid] for rid in wanted]
    for item in list(id_list):
        id_list.remove(item)
    for item in elements:
        id_list.append(item)


_SLIDE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide"


def set_text(item, text: str) -> None:
    """Thay chữ của khung, giữ định dạng của lần chạy chữ đầu tiên."""
    frame = item.text_frame
    first = frame.paragraphs[0]
    runs = first.runs
    if not runs:
        raise ValueError(f"khung {item.name!r} không có chữ để giữ định dạng")
    runs[0].text = text
    for extra in runs[1:]:
        extra._r.getparent().remove(extra._r)
    for paragraph in frame.paragraphs[1:]:
        paragraph._p.getparent().remove(paragraph._p)


def set_label(item, label: str, body: str) -> None:
    """Khung có hai lần chạy chữ: nhãn đậm và phần thân."""
    runs = item.text_frame.paragraphs[0].runs
    if len(runs) < 2:
        raise ValueError(f"khung {item.name!r} không có dạng nhãn + thân")
    runs[0].text = label
    runs[1].text = body
    for extra in runs[2:]:
        extra._r.getparent().remove(extra._r)


def set_color(item, rgb: str) -> None:
    for run in item.text_frame.paragraphs[0].runs:
        fill = run._r.get_or_add_rPr().find(qn("a:solidFill"))
        if fill is not None:
            fill.find(qn("a:srgbClr")).set("val", rgb)


def clone_shape(item, slide):
    """Chép một hình chữ (không có ảnh) sang slide khác, trả về hình mới."""
    clone = copy.deepcopy(item._element)
    slide.shapes._spTree.append(clone)
    return slide.shapes[-1]


def remove(item) -> None:
    item._element.getparent().remove(item._element)


def place(item, x: float, y: float, w: float | None = None, h: float | None = None) -> None:
    item.left, item.top = Inches(x), Inches(y)
    if w is not None:
        item.width = Inches(w)
    if h is not None:
        item.height = Inches(h)


def fit_box(size: tuple[int, int], box: tuple[float, float, float, float]):
    """Vị trí ảnh giữ tỷ lệ, canh giữa trong hộp (x, y, w, h) tính bằng inch."""
    width, height = size
    x, y, w, h = box
    scale = min(w / width, h / height)
    out_w, out_h = width * scale, height * scale
    return x + (w - out_w) / 2, y + (h - out_h) / 2, out_w, out_h


def add_picture_fit(slide, path: Path, box: tuple[float, float, float, float]):
    from PIL import Image

    with Image.open(path) as image:
        x, y, w, h = fit_box(image.size, box)
    return slide.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w), Inches(h))


def estimate_lines(text: str, width_in: float, size_pt: float) -> int:
    """Ước lượng số dòng của chữ Times New Roman trong ô rộng `width_in` (dư một chút)."""
    usable = max(width_in - 0.15, 0.3)
    per_line = max(int(usable / (size_pt / 72 * 0.5)), 1)
    lines = 0
    for part in text.split("\n"):
        lines += max(math.ceil(len(part) / per_line), 1)
    return lines


def rebuild_table(frame, rows: list[list[str]], widths: list[float], aligns: list[str],
                  size_pt: float = 16, highlight: frozenset[int] = frozenset()) -> float:
    """Dựng lại bảng theo hàng mới, giữ kiểu ô của hàng tiêu đề và hàng thân.

    Trả về chiều cao bảng tính bằng inch."""
    tbl = frame._element.graphic.graphicData.tbl
    header_tr, body_tr = tbl.tr_lst[0], tbl.tr_lst[1]
    header_tr, body_tr = copy.deepcopy(header_tr), copy.deepcopy(body_tr)
    for tr in list(tbl.tr_lst):
        tbl.remove(tr)
    grid = tbl.tblGrid
    for col in list(grid):
        grid.remove(col)
    for width in widths:
        etree.SubElement(grid, qn("a:gridCol")).set("w", str(int(width * EMU_PER_INCH)))
    total = 0.0
    for index, cells in enumerate(rows):
        tr = copy.deepcopy(header_tr if index == 0 else body_tr)
        _drop_ext(tr)
        _fit_cells(tr, len(widths))
        lines = 1
        for col, (tc, text) in enumerate(zip(tr.tc_lst, cells, strict=True)):
            _fill_cell(tc, text, "ctr" if index == 0 else aligns[col], size_pt,
                       "D9D9D9" if index in highlight else None)
            lines = max(lines, estimate_lines(text, widths[col], size_pt))
        height = lines * size_pt / 72 * 1.22 + 0.14
        tr.set("h", str(int(height * EMU_PER_INCH)))
        total += height
        tbl.append(tr)
    frame.width = Emu(int(sum(widths) * EMU_PER_INCH))
    frame.height = Emu(int(total * EMU_PER_INCH))
    return total


def _drop_ext(tr) -> None:
    for ext in tr.findall(qn("a:extLst")):
        tr.remove(ext)


def _fit_cells(tr, count: int) -> None:
    cells = tr.tc_lst
    while len(cells) > count:
        tr.remove(cells[-1])
        cells = tr.tc_lst
    while len(cells) < count:
        cells[-1].addnext(copy.deepcopy(cells[-1]))
        cells = tr.tc_lst


def _fill_cell(tc, text: str, align: str, size_pt: float, fill: str | None) -> None:
    body = tc.find(qn("a:txBody"))
    paragraphs = body.findall(qn("a:p"))
    first = paragraphs[0]
    for extra in paragraphs[1:]:
        body.remove(extra)
    runs = first.findall(qn("a:r"))
    for extra in runs[1:]:
        first.remove(extra)
    run = runs[0]
    run.find(qn("a:t")).text = text
    run.find(qn("a:rPr")).set("sz", str(int(size_pt * 100)))
    first.find(qn("a:pPr")).set("algn", align)
    if fill is not None:
        tc.find(qn("a:tcPr")).find(qn("a:solidFill")).find(qn("a:srgbClr")).set("val", fill)


def add_arrow(slide, start: tuple[float, float], end: tuple[float, float], rgb: str = "667085"):
    """Mũi tên thẳng từ `start` tới `end` (inch)."""
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_CONNECTOR

    line = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(start[0]), Inches(start[1]),
                                      Inches(end[0]), Inches(end[1]))
    line.line.color.rgb = RGBColor.from_string(rgb)
    line.line.width = Pt(1.75)
    ln = line.line._get_or_add_ln()
    etree.SubElement(ln, qn("a:tailEnd"), type="triangle", w="med", len="med")
    return line


__all__ = ["add_arrow", "add_picture_fit", "clone_shape", "duplicate_slide", "estimate_lines",
           "fit_box", "place", "rebuild_table", "remove", "reorder", "set_color", "set_label",
           "set_text", "shape", "shapes_named"]

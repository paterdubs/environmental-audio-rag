"""Thao tác trên pptx có sẵn (`pptx_ops`) và bộ slide v8 dựng từ bản v7 người dùng sửa tay."""

from __future__ import annotations

from pathlib import Path

import pytest
from pptx import Presentation
from pptx.util import Inches

from scripts.thesis_slides import derive_v8
from scripts.thesis_slides import pptx_ops as ops


def _deck_with_titles(titles: list[str]):
    prs = Presentation()
    for title in titles:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        box = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(4), Inches(1))
        box.name = "Title"
        box.text_frame.paragraphs[0].add_run().text = title
    return prs


def _titles(prs) -> list[str]:
    return [ops.shape(slide, "Title").text_frame.text for slide in prs.slides]


def test_fit_box_keeps_ratio_and_centres() -> None:
    x, y, w, h = ops.fit_box((200, 100), (0.0, 0.0, 4.0, 4.0))
    assert (w, h) == (4.0, 2.0)
    assert (x, y) == (0.0, 1.0)


def test_estimate_lines_grows_with_text() -> None:
    assert ops.estimate_lines("ngắn", 3.0, 14) == 1
    assert ops.estimate_lines("chữ " * 40, 3.0, 14) > 1
    assert ops.estimate_lines("a\nb", 3.0, 14) == 2


def test_duplicate_and_reorder_keep_every_slide_once() -> None:
    prs = _deck_with_titles(["một", "hai"])
    first, second = list(prs.slides)
    copy = ops.duplicate_slide(prs, first)
    ops.set_text(ops.shape(copy, "Title"), "ba")
    ops.reorder(prs, [copy, second, first])
    assert _titles(prs) == ["ba", "hai", "một"]
    with pytest.raises(ValueError):
        ops.reorder(prs, [copy, second])


def test_set_text_keeps_first_run_only() -> None:
    prs = _deck_with_titles(["cũ"])
    box = ops.shape(prs.slides[0], "Title")
    box.text_frame.paragraphs[0].add_run().text = " thừa"
    ops.set_text(box, "mới")
    assert box.text_frame.text == "mới"
    with pytest.raises(KeyError):
        ops.shape(prs.slides[0], "Không có")


@pytest.mark.skipif(not derive_v8.SOURCE.exists(), reason="thiếu bản v7")
def test_v8_order_and_footers(tmp_path: Path) -> None:
    output = derive_v8.build(derive_v8.SOURCE, tmp_path / "v8.pptx")
    slides = list(Presentation(str(output)).slides)
    assert len(slides) == 40
    titles = [next((s.text_frame.text for s in slide.shapes if s.name == "Title"), "")
              for slide in slides]
    main = [title.split(" ")[0] for title in titles[2:18]]
    assert main == ["1.1", "2.1", "2.2", "2.3", "3.1", "3.2", "3.3", "3.4", "3.5", "4.1",
                    "4.2", "5.1", "5.2", "5.3", "5.4", "5.5"]
    footer = next(s for s in slides[11].shapes if s.name == "Footer").text_frame.text
    assert footer.startswith("Phần 4 · Thực nghiệm") and footer.endswith("12 / 20")
    last = next(s for s in slides[-1].shapes if s.name == "Footer").text_frame.text
    assert last.startswith("Phụ lục 20 ")

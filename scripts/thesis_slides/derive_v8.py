"""Dựng bộ slide hội đồng v8 từ bản v7 người dùng đã sửa tay.

Bản v7 (`report/slide_bao_ve_hoi_dong_v7.pptx`) có hình vẽ và thẻ do người dùng chỉnh trong
PowerPoint, nên v8 không dựng lại từ mã mà chép v7 rồi chỉ đổi nội dung, vị trí và thứ tự.
Năm phần bám các chương của `report/KHOA_LUAN_v3.pdf`: Phần 1 = Chương 1, Phần 2 = Chương 2,
Phần 3 = Chương 3 và 4 (dữ liệu ở đầu, theo người dùng), Phần 4 = Chương 5, Phần 5 = Chương 6
và 7. Thêm slide 3.5, 4.1, 4.2 và bốn bảng phụ lục chép đúng từ báo cáo. v7 không bị ghi đè.

Chạy: .venv/Scripts/python.exe -m scripts.thesis_slides.derive_v8
"""

from __future__ import annotations

import argparse
from pathlib import Path

from pptx import Presentation

from scripts.thesis_slides import pptx_ops as ops
from scripts.thesis_slides.v8_content import (
    APPENDIX_TABLES,
    ARCH_BOXES,
    MAIN_TITLES,
    NEW_SLIDES,
    PART_NAMES,
    PICTURE_APPENDIX,
)
from scripts.thesis_slides.v8_diagram import draw_architecture, draw_predicates

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "report" / "slide_bao_ve_hoi_dong_v7.pptx"
OUTPUT = ROOT / "report" / "slide_bao_ve_hoi_dong_v8.pptx"
FIG = ROOT / "report"
AMBER = "B45309"
FOOTER_GAP = "    "
APPENDIX_FOOTER = "Phụ lục {n} · không trình bày, dùng khi được hỏi"

# Số thứ tự slide trong v7 (đếm từ 1).
V7 = {"cover": 1, "agenda": 2, "problem": 3, "data": 4, "functions": 5, "transfer": 6,
      "metrics": 7, "architecture": 8, "baseline": 9, "lbr": 10, "oof": 11, "test": 12,
      "configs": 13, "questions": 14, "conclusion": 15, "contact": 16, "thanks": 17}
# Phụ lục v7 theo thứ tự, slide 18 đến 33.
V7_APPENDIX = list(range(18, 34))


def build(source: Path = SOURCE, output: Path = OUTPUT) -> Path:
    prs = Presentation(str(source))
    slides = list(prs.slides)
    v7 = {key: slides[index - 1] for key, index in V7.items()}
    appendix = [slides[index - 1] for index in V7_APPENDIX]
    new = {
        "describe": ops.duplicate_slide(prs, v7["conclusion"]),
        "deploy": ops.duplicate_slide(prs, v7["conclusion"]),
        "interface": ops.duplicate_slide(prs, v7["questions"]),
        "dcase": ops.duplicate_slide(prs, appendix[10]),
        "goals": ops.duplicate_slide(prs, appendix[10]),
        "parser": ops.duplicate_slide(prs, appendix[11]),
        "modes": ops.duplicate_slide(prs, appendix[8]),
    }
    _fill_describe(new["describe"], v7["lbr"])
    _fill_deploy(new["deploy"])
    _fill_interface(new["interface"], v7["conclusion"])
    for key in ("dcase", "goals", "parser"):
        _fill_table(new[key], APPENDIX_TABLES[key])
    _fill_picture_appendix(new["modes"], v7["lbr"])
    _edit_kept_slides(v7)
    main = [v7["cover"], v7["agenda"], v7["problem"], v7["functions"], v7["metrics"],
            v7["transfer"], v7["data"], v7["architecture"], v7["baseline"], v7["lbr"],
            new["describe"], new["deploy"], new["interface"], v7["oof"], v7["test"],
            v7["configs"], v7["questions"], v7["conclusion"], v7["contact"], v7["thanks"]]
    extra = [*appendix[:4], new["dcase"], *appendix[4:14], new["modes"], new["parser"],
             new["goals"], *appendix[14:]]
    ops.reorder(prs, main + extra)
    _number(main, extra)
    prs.save(str(output))
    return output


def _edit_kept_slides(v7: dict) -> None:
    for key, title in MAIN_TITLES.items():
        ops.set_text(ops.shape(v7[key], "Title"), title)
    ops.set_label(ops.shape(v7["architecture"], "TextBox 7"), "1 · Phát hiện:",
                  " Frame-MobileNet (5 mô hình), cSEBB, LBR")
    ops.set_text(ops.shape(v7["test"], "TextBox 8"),
                 "139 bản ghi kiểm tra; ≈ 51% mức đồng thuận nhãn")


def _common(slide, spec: dict) -> None:
    ops.set_text(ops.shape(slide, "Title"), spec["title"])
    ops.set_text(ops.shape(slide, "TextBox 5"), spec["lead"])


def _add_tag(slide, donor, label: str, rgb: str) -> None:
    tag = ops.clone_shape(ops.shape(donor, "Tags"), slide)
    ops.set_text(tag, f"   ■ {label}")
    ops.set_color(tag, rgb)
    ops.shape(slide, "TextBox 5").width = ops.Inches(8.13)


def _set_cards(slide, cards: list[tuple[str, str]]) -> None:
    for index, (label, body) in enumerate(cards):
        ops.set_label(ops.shape(slide, f"TextBox {8 + index}"), label, body)


def _fill_describe(slide, donor) -> None:
    spec = NEW_SLIDES["describe"]
    _common(slide, spec)
    _add_tag(slide, donor, "PHÁT TRIỂN THÊM", AMBER)
    ops.remove(ops.shape(slide, "Picture 6"))
    draw_predicates(slide)
    ops.set_text(ops.shape(slide, "TextBox 7"), spec["caption"])
    _set_cards(slide, spec["cards"])


def _fill_deploy(slide) -> None:
    spec = NEW_SLIDES["deploy"]
    _common(slide, spec)
    ops.remove(ops.shape(slide, "Picture 6"))
    draw_architecture(slide, ARCH_BOXES)
    ops.set_text(ops.shape(slide, "TextBox 7"), spec["caption"])
    _set_cards(slide, spec["cards"])


def _fill_interface(slide, caption_donor) -> None:
    spec = NEW_SLIDES["interface"]
    _common(slide, spec)
    ops.remove(ops.shape(slide, "Picture 6"))
    donor = ops.shape(caption_donor, "TextBox 7")
    for (figure, caption), x in zip(spec["figures"], (0.70, 6.78), strict=True):
        ops.add_picture_fit(slide, FIG / figure, (x, 1.92, 5.85, 4.40))
        label = ops.clone_shape(donor, slide)
        ops.set_text(label, caption)
        ops.place(label, x, 6.42, 5.85)


def _fill_table(slide, spec: dict) -> None:
    _common(slide, spec)
    frame = next(item for item in slide.shapes if item.has_table)
    height = ops.rebuild_table(frame, spec["rows"], spec["widths"], spec["aligns"],
                               spec["size"], frozenset(spec.get("highlight", ())))
    left = (13.333 - sum(spec["widths"])) / 2
    ops.place(frame, left, 1.95)
    card, accent = ops.shape(slide, "Table Card"), ops.shape(slide, "Table Card Accent")
    ops.place(card, left - 0.17, 1.72, sum(spec["widths"]) + 0.34, height + 0.42)
    ops.place(accent, left - 0.17, 1.72, sum(spec["widths"]) + 0.34)
    note = spec.get("note")
    callout = [item for item in slide.shapes if item.name == "TextBox 7"]
    if callout:
        ops.set_text(callout[0], note)
        top = 1.72 + height + 0.42 + 0.3
        ops.place(callout[0], 0.50, top)
        for accent_bar in ops.shapes_named(slide, "Callout Accent"):
            ops.place(accent_bar, 0.50, top + 0.11)


def _fill_picture_appendix(slide, donor) -> None:
    spec = PICTURE_APPENDIX
    _common(slide, spec)
    ops.set_text(ops.shape(slide, "Tags"), f"   ■ {spec['tag']}")
    ops.set_color(ops.shape(slide, "Tags"), AMBER)
    ops.remove(ops.shape(slide, "Picture 7"))
    ops.add_picture_fit(slide, FIG / spec["figure"], (1.25, 1.94, 10.83, 4.32))
    ops.set_text(ops.shape(slide, "TextBox 8"), spec["caption"])


def _number(main: list, extra: list) -> None:
    total = len(main)
    part = None
    for index, slide in enumerate(main, start=1):
        footer = [item for item in slide.shapes if item.name == "Footer"]
        if not footer:
            continue
        title = ops.shape(slide, "Title").text_frame.text
        part = int(title.split(".")[0])
        ops.set_text(footer[0], f"Phần {part} · {PART_NAMES[part]}{FOOTER_GAP}{index} / {total}")
    for number, slide in enumerate(extra, start=1):
        ops.set_text(ops.shape(slide, "Footer"), APPENDIX_FOOTER.format(n=number))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.output.resolve() == args.source.resolve():
        raise SystemExit("không ghi đè bản v7: hãy chọn tệp đầu ra khác")
    print(build(args.source, args.output))


if __name__ == "__main__":
    main()

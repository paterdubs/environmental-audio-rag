"""Ghi bộ slide và kịch bản lời nói (ghi chú người trình bày) ra Markdown."""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation

from scripts.midterm_slides import deck as base


def save(deck: base.Deck, path: Path) -> None:
    if deck.count != deck.total:
        raise ValueError(f"Số slide chính {deck.count} khác tổng khai báo {deck.total}")
    path.parent.mkdir(parents=True, exist_ok=True)
    base.save(deck, path)


def write_script(pptx: Path, output: Path, *, heading: str, builder: str) -> None:
    lines = [f"# {heading}", "",
             f"> Sinh tự động bởi `{builder}` từ `{pptx.relative_to(base.kit.ROOT).as_posix()}`; "
             "sửa nội dung trong mã dựng, không sửa tay tệp này.", ""]
    for index, slide in enumerate(Presentation(str(pptx)).slides, start=1):
        title = next((s.text_frame.text for s in slide.shapes
                      if s.has_text_frame and s.name == "Title"), "")
        note = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
        lines += [f"## Slide {index}. {title}".rstrip(". "), "", note or "(không có ghi chú)", ""]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines), encoding="utf-8", newline="\n")

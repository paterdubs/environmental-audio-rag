"""Kiểm phong cách trung gian của bộ slide v3: chữ không quá nhỏ, không quá nhiều, slide có hình.

Ba luật, đọc từ tệp .pptx đã dựng (không đọc mã dựng):

1. Mọi chữ trên slide, kể cả trong bảng và biểu đồ, từ `mid.MIN_PT` trở lên; trừ bìa mẫu và
   chân trang (10 pt, chỉ để dò số trang).
2. Mỗi khung chữ không quá `mid.MAX_WORDS_FRAME` tiếng; mỗi slide chính không quá
   `mid.MAX_WORDS_SLIDE` tiếng, slide phụ lục không quá `mid.MAX_WORDS_APPENDIX`. Không tính tiêu
   đề, chân trang và chữ trong biểu đồ; tính chữ trong bảng. Một "tiếng" là một cụm có chữ cái
   hoặc chữ số, nên dấu "·", "→" không bị đếm.
3. Mỗi slide chính có ít nhất một hình hoặc biểu đồ, trừ các slide chữ khai báo theo tiêu đề
   (`TEXT_SLIDES` của từng bộ); slide phụ lục được tính cả bảng. Slide nền tối (không có tiêu đề)
   chỉ kiểm luật 1.

    .venv/Scripts/python.exe -m scripts.thesis_slides.check_style --counts
        report/slide_bao_ve_hoi_dong_v3.pptx report/slide_tien_do_gvhd_v3.pptx
"""

from __future__ import annotations

import argparse
import re
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

from scripts.thesis_slides import mid
from scripts.thesis_slides.check_numbers import PAGE_FOOTER

WORD = re.compile(r"\w")
DECORATIVE = frozenset({"Background", "Logo"})
APPENDIX_FOOTER = re.compile(r"^Phụ lục \d+ ·")


@dataclass(frozen=True)
class Limits:
    min_pt: float = mid.MIN_PT
    words_frame: int = mid.MAX_WORDS_FRAME
    words_slide: int = mid.MAX_WORDS_SLIDE
    words_appendix: int = mid.MAX_WORDS_APPENDIX
    # (tiêu đề slide, giới hạn tiếng) cho slide được phép dày hơn, ví dụ bảng thuật ngữ.
    slide_overrides: tuple[tuple[str, int], ...] = ()


def words(text: str) -> int:
    return sum(1 for token in text.split() if WORD.search(token))


def _small_runs(paragraphs, minimum: float) -> list[str]:
    return [run.text for paragraph in paragraphs for run in paragraph.runs
            if run.text.strip() and run.font.size is not None and run.font.size.pt < minimum]


def _table_cells(shape) -> list:
    return [cell for row in shape.table.rows for cell in row.cells]


def _slide_problems(index: int, slide, text_slides: frozenset[str], limits: Limits) -> list[str]:
    title = next((s.text_frame.text for s in slide.shapes if s.name == "Title"), None)
    texts = [s.text_frame.text for s in slide.shapes if s.has_text_frame]
    appendix = any(APPENDIX_FOOTER.match(text) for text in texts)
    found: list[str] = []
    total, has_visual = 0, False
    for shape in slide.shapes:
        if shape.has_chart:
            has_visual = True
            sizes = [int(value) for value in shape.chart._chartSpace.xpath(".//@sz")]
            if sizes and min(sizes) < limits.min_pt * 100:
                found.append(f"slide {index}: biểu đồ có chữ {min(sizes) / 100:g} pt")
        elif shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            # Ảnh nền template (bộ v6, `iuh_theme.background`) và logo của mẫu KLTN (bộ v7,
            # `kltn_theme`) không phải hình minh họa.
            has_visual = has_visual or shape.name not in DECORATIVE
        elif shape.has_table:
            has_visual = has_visual or appendix
            for cell in _table_cells(shape):
                total += words(cell.text)
                for text in _small_runs(cell.text_frame.paragraphs, limits.min_pt):
                    found.append(f"slide {index}: chữ nhỏ trong bảng: {text!r}")
        elif shape.has_text_frame:
            text = shape.text_frame.text
            if shape.name == "Title" or PAGE_FOOTER.match(text):
                continue
            count = words(text)
            total += count
            if count > limits.words_frame:
                found.append(f"slide {index}: khung {count} tiếng > {limits.words_frame}: {text!r}")
            for small in _small_runs(shape.text_frame.paragraphs, limits.min_pt):
                found.append(f"slide {index}: chữ nhỏ: {small!r}")
    if title is None:
        return found
    limit = limits.words_appendix if appendix else limits.words_slide
    limit = dict(limits.slide_overrides).get(title, limit)
    if total > limit:
        found.append(f"slide {index}: {total} tiếng > {limit} ({title})")
    if not has_visual and title not in text_slides:
        found.append(f"slide {index}: không có hình hay biểu đồ ({title})")
    return found


DEFAULT_LIMITS = Limits()


def problems(path: Path, text_slides: Iterable[str] = (),
             limits: Limits = DEFAULT_LIMITS) -> list[str]:
    """Danh sách vi phạm, rỗng nếu đạt; bỏ qua bìa (slide 1, giữ nguyên từ mẫu IUH)."""
    allowed = frozenset(text_slides)
    found: list[str] = []
    for index, slide in enumerate(list(Presentation(str(path)).slides)[1:], start=2):
        found += _slide_problems(index, slide, allowed, limits)
    return found


def word_counts(path: Path) -> list[tuple[int, int]]:
    """Số tiếng từng slide (như luật 2), để biết slide nào còn dư chỗ."""
    counts = []
    for index, slide in enumerate(list(Presentation(str(path)).slides)[1:], start=2):
        total = 0
        for shape in slide.shapes:
            if shape.has_table:
                total += sum(words(cell.text) for cell in _table_cells(shape))
            elif shape.has_text_frame and shape.name != "Title" and not PAGE_FOOTER.match(
                    shape.text_frame.text):
                total += words(shape.text_frame.text)
        counts.append((index, total))
    return counts


def known_text_slides() -> frozenset[str]:
    from scripts.thesis_slides import (
        defense_v3,
        defense_v5,
        defense_v6,
        defense_v7,
        progress_v3,
        progress_v4,
    )

    return (defense_v3.TEXT_SLIDES | defense_v5.TEXT_SLIDES | defense_v6.TEXT_SLIDES
            | defense_v7.TEXT_SLIDES | progress_v3.TEXT_SLIDES | progress_v4.TEXT_SLIDES)


def limits_for(path: Path) -> Limits:
    """Giới hạn theo bộ: bộ GVHD v4 có tên tiếng Anh kèm theo nên được nới (`progress_v4`); bộ
    hội đồng v5, v6 nới riêng slide so sánh với văn liệu (`WORD_OVERRIDES` của từng bộ); v7, v8 nới
    các bảng phụ lục chép từ báo cáo."""
    if "hoi_dong_v5" in path.name:
        from scripts.thesis_slides import defense_v5
        return Limits(slide_overrides=defense_v5.WORD_OVERRIDES)
    if "hoi_dong_v7" in path.name:
        from scripts.thesis_slides import defense_v7
        return Limits(slide_overrides=defense_v7.WORD_OVERRIDES)
    if "hoi_dong_v8" in path.name:
        from scripts.thesis_slides import defense_v7, v8_content
        return Limits(slide_overrides=defense_v7.WORD_OVERRIDES + v8_content.TABLE_WORD_LIMITS)
    if "hoi_dong_v6" in path.name:
        from scripts.thesis_slides import defense_v6
        return Limits(slide_overrides=defense_v6.WORD_OVERRIDES)
    if "gvhd_v4" not in path.name:
        return DEFAULT_LIMITS
    from scripts.thesis_slides import progress_v4

    return Limits(words_frame=progress_v4.WORDS_FRAME, words_slide=progress_v4.WORDS_SLIDE,
                  slide_overrides=progress_v4.WORD_OVERRIDES)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("pptx", nargs="+", type=Path)
    parser.add_argument("--counts", action="store_true", help="in số tiếng từng slide")
    args = parser.parse_args()
    allowed = known_text_slides()
    failed = False
    for path in args.pptx:
        found = problems(path, allowed, limits_for(path))
        failed = failed or bool(found)
        print(f"{path.name}: {len(found)} vi phạm")
        for line in found:
            print("  " + line)
        if args.counts:
            print("  " + " ".join(f"{index}:{count}" for index, count in word_counts(path)))
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()

"""Bộ bảo vệ bản v5: 26 slide theo tám phần đánh số, kiểu đơn giản (hình lớn, từ khóa, nền trắng).

Người dùng thấy bộ v3/v4 nhiều chữ và "giống AI" (thẻ màu, chip, dải kết luận), nên v5 dựng lại
từ đầu bằng `scripts.thesis_slides.plain`: mỗi slide một hình và tối đa vài từ khóa hoặc vài số.
Không có phụ lục; khi hội đồng hỏi sâu thì mở bộ v3 làm dự phòng. Bìa riêng của v5 ở
`defense5_intro.cover`. Phần 8 (đóng góp và kết luận, `defense5_end`) thêm 15/12 theo ý thầy: tách
rõ phần nhóm đề xuất, phần phát triển thêm, điều nhóm tìm ra và phần dùng lại, đặt cạnh văn liệu.

Ghi chú người nói không viết trong mã: `apply_notes` đọc từng mục "## Slide N" của kịch bản
`report/slide/kich_ban_bao_ve_hoi_dong_v5.md`. `check_sync --main 26 --no-glossary` kiểm mọi số trên
slide có trong lời đọc của đúng slide đó.
"""

from __future__ import annotations

from pathlib import Path

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense5_end, defense5_intro, defense5_results, progress_v4
from scripts.thesis_slides.defense import FOOTER, INFO

SCRIPT = kit.ROOT / "report" / "slide" / "kich_ban_bao_ve_hoi_dong_v5.md"
SECTIONS = {
    1: "Giới thiệu bài toán",
    2: "Tổng quan hệ thống",
    3: "Cơ sở lý thuyết",
    4: "Dữ liệu",
    5: "Phương pháp",
    6: "Độ đo",
    7: "Kết quả",
    8: "Đóng góp và kết luận",
}
SLIDES = [*defense5_intro.SLIDES, *defense5_results.SLIDES, *defense5_end.SLIDES]
TOTAL = len(SLIDES)
APPENDIX: list = []
# Slide chính không có hình, có chủ ý (ba câu hỏi, so sánh, đóng góp chính, kết luận).
TEXT_SLIDES = (defense5_intro.TEXT_SLIDES | defense5_results.TEXT_SLIDES
               | defense5_end.TEXT_SLIDES)
WORD_OVERRIDES = defense5_end.WORD_OVERRIDES


def apply_notes(pres, path: Path = SCRIPT) -> None:
    """Ghi chú của slide N = mục "Slide N" của kịch bản."""
    sections = progress_v4.script_sections(path)
    if sorted(sections) != list(range(1, TOTAL + 1)):
        raise ValueError(f"Kịch bản có mục cho slide {sorted(sections)}, bộ có {TOTAL} slide")
    for number, slide in enumerate(pres.slides, start=1):
        kit.notes(slide, progress_v4.plain(sections[number]))


def build_slides(deck: Deck) -> None:
    for make in SLIDES:
        make(deck)
    apply_notes(deck.pres)


__all__ = ["APPENDIX", "FOOTER", "INFO", "SCRIPT", "SECTIONS", "TEXT_SLIDES", "TOTAL",
           "WORD_OVERRIDES", "apply_notes", "build_slides"]

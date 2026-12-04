"""Bộ bảo vệ bản v3 (kiểu trung gian): 35 slide chính, 9 slide phụ lục.

Cùng sáu phần, cùng thứ tự và lời nói như bản v1 (`defense`), nhưng mỗi slide là một hoặc hai hình
kèm vài số và 3–5 dòng từ khóa (`scripts.thesis_slides.mid`), chữ không nhỏ hơn 14 pt. Nội dung ở
`defense3_intro` (phần 1–2), `defense3_method` (phần 3), `defense3_results` (phần 4) và
`defense3_end` (phần 5–6, phụ lục). Mọi số chép từ bản gọn; `scripts.thesis_slides.check_numbers`
đối chiếu lại.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense3_end, defense3_intro, defense3_method, defense3_results
from scripts.thesis_slides.defense import FOOTER, INFO, SECTIONS, TOTAL, cover

SLIDES = [
    cover,
    *defense3_intro.SLIDES,
    *defense3_method.SLIDES,
    *defense3_results.SLIDES,
    *defense3_end.SLIDES,
]
APPENDIX = defense3_end.APPENDIX
# Slide chính không có hình hay biểu đồ, có chủ ý (danh sách, mục tiêu, đóng góp).
TEXT_SLIDES = defense3_intro.TEXT_SLIDES | defense3_end.TEXT_SLIDES


def build_slides(deck: Deck) -> None:
    for make in SLIDES:
        make(deck)
    for make in APPENDIX:
        make(deck)


__all__ = ["FOOTER", "INFO", "SECTIONS", "TEXT_SLIDES", "TOTAL", "build_slides"]

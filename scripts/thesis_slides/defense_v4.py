"""Bộ bảo vệ bản v4: bản rút gọn của v3 cho buổi trình bày 15–20 phút, chỉ giữ trọng điểm.

16 slide chính lấy nguyên từ các hàm slide của v3 (hình, số, bố cục không đổi), 9 slide phụ lục giữ
nguyên. Bỏ khỏi phần trình bày: mục lục, vì sao, văn liệu, dữ liệu và chia tập, quy tắc kiểm tra,
chuỗi phép tính, năm thế hệ SED, phân loại DataSEC, các slide kết quả phụ (độ phân giải, chọn hệ
ngoài mẫu, đánh đổi, định cỡ, so với nhãn gốc, RQ3 kết hợp), kiến trúc, kiểm trùng, truy hồi và
đóng góp; khi hội đồng hỏi tới thì mở bộ v3 làm dự phòng.

Ghi chú người nói của 16 slide chính không viết trong mã: `apply_notes` đọc từng mục "## Slide N"
của kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v4.md`. Slide phụ lục giữ ghi chú của v3.
`check_sync --main 16 --no-glossary` kiểm mọi số trên slide có trong lời đọc của đúng slide đó.
"""

from __future__ import annotations

from functools import partial
from pathlib import Path

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense3_end, defense3_intro, defense3_method, defense3_results
from scripts.thesis_slides.defense import FOOTER, INFO, SECTIONS, cover
from scripts.thesis_slides.progress_v4 import plain, script_sections

SCRIPT = kit.ROOT / "report" / "slide" / "kich_ban_bao_ve_hoi_dong_v4.md"
RQ3_TITLE = "Câu hỏi 3: chế độ bổ sung cao hơn cả chỉ ngữ nghĩa và kết hợp"

SLIDES = [
    cover,
    defense3_intro.problem,
    defense3_intro.objectives,
    defense3_intro.metrics,
    defense3_method.overview,
    defense3_method.diagnosis,
    defense3_method.lbr,
    defense3_method.captioning,
    defense3_results.rq1,
    defense3_results.lbr_test,
    defense3_results.rq2,
    partial(defense3_results.backfill, heading=RQ3_TITLE),
    defense3_results.thesis,
    defense3_end.interface,
    defense3_end.conclusions,
    defense3_end.closing,
]
TOTAL = len(SLIDES)
APPENDIX = defense3_end.APPENDIX
# Slide chính không có hình hay biểu đồ, có chủ ý (mục tiêu, kết luận).
TEXT_SLIDES = defense3_intro.TEXT_SLIDES | defense3_end.TEXT_SLIDES


def apply_notes(pres, path: Path = SCRIPT) -> None:
    """Ghi chú của slide chính N = mục "Slide N" của kịch bản; phụ lục giữ ghi chú v3."""
    sections = script_sections(path)
    if sorted(sections) != list(range(1, TOTAL + 1)):
        raise ValueError(f"Kịch bản có mục cho slide {sorted(sections)}, bộ có {TOTAL} slide chính")
    for number, slide in enumerate(list(pres.slides)[:TOTAL], start=1):
        kit.notes(slide, plain(sections[number]))


def build_slides(deck: Deck) -> None:
    for make in SLIDES:
        make(deck)
    for make in APPENDIX:
        make(deck)
    apply_notes(deck.pres)


__all__ = ["APPENDIX", "FOOTER", "INFO", "SCRIPT", "SECTIONS", "TEXT_SLIDES", "TOTAL",
           "apply_notes", "build_slides"]

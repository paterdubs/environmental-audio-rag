"""Bộ bảo vệ bản v7: theo mẫu slide KLTN của thầy, năm phần, khoảng 15 phút trình bày.

Thầy gửi mẫu `report/KLTN_Slide.pptx` (21/12) và quy định bố cục năm phần: 1. Tổng quan, 2. Cơ sở
lý thuyết, 3. Mô hình đề xuất, 4. Thực nghiệm, 5. Kết luận. Người dùng yêu cầu dựng lại nội dung
năm phần trước, rồi áp bố cục mẫu; hình và nội dung lấy lại từ bộ v6 (và v5 cho phần lý thuyết).
Bộ chính 23 slide: bìa, nội dung (SmartArt của mẫu), 19 slide của năm phần, thông tin liên hệ, cảm
ơn; slide "công trình công bố" của mẫu bỏ vì nhóm chưa có công bố. Mười một slide phụ lục của bộ v6
(ví dụ LBR, cái giá của LBR, độ phủ, chi tiết ba câu hỏi, kiến trúc, quá trình cải thiện, so với văn
liệu) đặt sau slide cảm ơn, dựng bằng chính hàm của v6 trên giao diện mẫu (`_appendix_theme`).

Ghi chú người nói đọc từ "## Slide N" và "## Phụ lục N" của kịch bản
`report/slide/kich_ban_bao_ve_hoi_dong_v7.md`. Số đối chiếu với báo cáo v3:
`check_sync --main 23 --no-glossary --source report/KHOA_LUAN_v3.docx`.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from scripts.midterm_slides import kit
from scripts.thesis_slides import (
    defense6_appendix,
    defense6_lbr,
    defense6_results,
    defense7_model,
    defense7_overview,
    defense7_results,
    defense_v6,
    iuh_theme,
    kltn_theme,
    progress_v4,
)
from scripts.thesis_slides.kltn_theme import KltnDeck

SCRIPT = kit.ROOT / "report" / "slide" / "kich_ban_bao_ve_hoi_dong_v7.md"
REFERENCE = kit.ROOT / "report" / "KHOA_LUAN_v3.docx"
FOOTER = ""
SECTIONS = {
    1: "Tổng quan",
    2: "Cơ sở lý thuyết",
    3: "Mô hình đề xuất",
    4: "Thực nghiệm",
    5: "Kết luận",
}
SLIDES = [*defense7_overview.SLIDES, *defense7_model.SLIDES, *defense7_results.SLIDES,
          *defense7_results.CLOSING]
TOTAL = len(SLIDES)
APPENDIX = [defense6_lbr.refine, defense6_lbr.rescore, defense6_appendix.lbr_example,
            defense6_appendix.lbr_cost, defense6_results.coverage, defense6_appendix.rq1,
            defense6_appendix.rq2, defense6_appendix.rq3, defense6_appendix.architecture,
            defense6_appendix.journey, defense6_appendix.comparison]
# Tiêu đề hiển thị in hoa (theo mẫu), nên tên slide chữ cũng so ở dạng in hoa.
TEXT_SLIDES = (defense7_overview.TEXT_SLIDES | defense7_model.TEXT_SLIDES
               | defense7_results.TEXT_SLIDES
               | {title.upper() for title in defense6_appendix.TEXT_SLIDES})
WORD_OVERRIDES = tuple((title.upper(), limit) for title, limit in defense6_appendix.WORD_OVERRIDES)


def open_deck() -> KltnDeck:
    return kltn_theme.open_deck(SECTIONS, TOTAL)


@contextmanager
def _appendix_theme() -> Iterator[None]:
    """Hàm phụ lục của v6 gọi `iuh_theme.appendix_page` lúc chạy; tạm trỏ sang giao diện mẫu."""
    saved = iuh_theme.appendix_page
    iuh_theme.appendix_page = kltn_theme.appendix_page
    try:
        yield
    finally:
        iuh_theme.appendix_page = saved


def apply_notes(pres) -> None:
    """Ghi chú của slide N = mục "Slide N"; của phụ lục N = mục "Phụ lục N"."""
    main = progress_v4.script_sections(SCRIPT)
    extra = defense_v6.appendix_sections(SCRIPT)
    if sorted(main) != list(range(1, TOTAL + 1)):
        raise ValueError(f"Kịch bản có mục cho slide {sorted(main)}, bộ có {TOTAL} slide")
    if sorted(extra) != list(range(1, len(APPENDIX) + 1)):
        raise ValueError(f"Kịch bản có mục phụ lục {sorted(extra)}, bộ có {len(APPENDIX)}")
    for number, slide in enumerate(pres.slides, start=1):
        body = main[number] if number <= TOTAL else extra[number - TOTAL]
        kit.notes(slide, progress_v4.plain(body))


def build_slides(deck: KltnDeck) -> None:
    with kltn_theme.times_font():
        for make in SLIDES:
            make(deck)
        deck.finish_main()
        with _appendix_theme():
            for make in APPENDIX:
                make(deck)
    apply_notes(deck.pres)


__all__ = ["APPENDIX", "FOOTER", "REFERENCE", "SCRIPT", "SECTIONS", "TEXT_SLIDES", "TOTAL",
           "WORD_OVERRIDES", "apply_notes", "build_slides", "open_deck"]

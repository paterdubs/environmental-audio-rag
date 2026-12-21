"""Bộ bảo vệ bản v7: theo mẫu slide KLTN của thầy, năm phần, khoảng 15 phút trình bày.

Thầy gửi mẫu `report/KLTN_Slide.pptx` (21/12) và quy định bố cục năm phần: 1. Tổng quan, 2. Cơ sở
lý thuyết, 3. Mô hình đề xuất, 4. Thực nghiệm, 5. Kết luận; slide "công trình công bố" của mẫu bỏ
vì nhóm chưa có công bố. Bản rút gọn (21/12, người dùng thấy 23 slide dài và lan man): bộ chính 17
slide gồm bìa, nội dung (SmartArt của mẫu), 13 slide của năm phần, thông tin liên hệ, cảm ơn; kiến
trúc tổng quan là Hình 1.2 của báo cáo v3; slide 4.3 đặt LBR chính và LBR ứng dụng cạnh nhau.

Phụ lục 16 slide đặt sau slide cảm ơn (`defense7_appendix`): mười bảng số liệu chép từ báo cáo v3,
mở đầu bằng hai vòng chọn bộ mã hóa trước khi chọn Frame-MobileNet, cùng vài hình của bộ v6.

Bộ này không có ghi chú người nói (người dùng 21/12: "không cần kịch bản ở dưới"), nên không có
kịch bản; số trên slide đối chiếu với báo cáo v3 bằng
`check_numbers report/slide_bao_ve_hoi_dong_v7.pptx --source report/KHOA_LUAN_v3.docx`.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from scripts.midterm_slides import kit
from scripts.thesis_slides import (
    defense6_appendix,
    defense6_lbr,
    defense7_appendix,
    defense7_model,
    defense7_overview,
    defense7_results,
    iuh_theme,
    kltn_theme,
)
from scripts.thesis_slides.kltn_theme import KltnDeck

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
APPENDIX = [
    defense7_appendix.round1, defense7_appendix.round2, defense7_appendix.sed_test,
    defense7_appendix.four_measures, defense7_appendix.lbr_context, defense6_lbr.refine,
    defense6_lbr.rescore,
    defense6_appendix.lbr_cost, defense7_appendix.per_class, defense7_appendix.data,
    defense7_appendix.classifier, defense7_appendix.rq1, defense7_appendix.rq2,
    defense7_appendix.rq3, defense7_appendix.contribution, defense6_appendix.comparison,
]
# Tiêu đề hiển thị in hoa (theo mẫu), nên tên slide chữ cũng so ở dạng in hoa.
TEXT_SLIDES = (defense7_overview.TEXT_SLIDES | defense7_model.TEXT_SLIDES
               | defense7_results.TEXT_SLIDES
               | {title.upper() for title in defense6_appendix.TEXT_SLIDES})
WORD_OVERRIDES = (tuple((title.upper(), limit) for title, limit in defense6_appendix.WORD_OVERRIDES)
                  + defense7_appendix.WORD_OVERRIDES)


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


def clear_notes(pres) -> None:
    """Không để ghi chú người nói nào, kể cả ghi chú trống sẵn có trong slide của mẫu."""
    for slide in pres.slides:
        if slide.has_notes_slide:
            slide.notes_slide.notes_text_frame.text = ""


def build_slides(deck: KltnDeck) -> None:
    with kltn_theme.times_font():
        for make in SLIDES:
            make(deck)
        deck.finish_main()
        with _appendix_theme():
            for make in APPENDIX:
                make(deck)
    clear_notes(deck.pres)


__all__ = ["APPENDIX", "FOOTER", "REFERENCE", "SECTIONS", "TEXT_SLIDES", "TOTAL",
           "WORD_OVERRIDES", "build_slides", "clear_notes", "open_deck"]

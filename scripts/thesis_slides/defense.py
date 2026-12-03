# ruff: noqa: E501  (nội dung slide: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ slide 2: bảo vệ khóa luận trước hội đồng (35 slide chính, 9 slide phụ lục).

Nội dung chia theo phần: `defense_intro` (giới thiệu, dữ liệu, cách đánh giá), `defense_method`
(phương pháp), `defense_results` (kết quả), `defense_end` (hệ thống, kết luận, phụ lục). Mọi số chép
từ bản gọn `report/Khoa_luan_environmental_audio_rag_ban_gon.docx`;
`scripts.thesis_slides.check_numbers` đối chiếu lại.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense_end, defense_intro, defense_method, defense_results, ui

FOOTER = "Bảo vệ KLTN · Phạm Hoàng Phát – Thân Trọng Tính · KHDL18A"
SECTIONS = {
    1: "Giới thiệu",
    2: "Dữ liệu và cách đánh giá",
    3: "Phương pháp",
    4: "Kết quả",
    5: "Hệ thống",
    6: "Kết luận",
}
TOTAL = 35
INFO = ui.People(
    footer=FOOTER,
    label="BẢO VỆ KHÓA LUẬN",
    subtitle="Grounded Environmental Sound Event Detection, Captioning, and RAG-based Retrieval",
    date_line="Lớp KHDL18A · Tháng 12/2026",
)


def cover(deck: Deck) -> None:
    ui.cover(deck, INFO, """
Mở đầu (30 giây, Phát). Kính chào thầy cô trong hội đồng. Nhóm em gồm Phạm Hoàng Phát và Thân Trọng Tính, dưới sự hướng dẫn của thầy Huỳnh Công Bằng, xin trình bày khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".
Bài trình bày khoảng 25 phút, gồm sáu phần. Em (Phát) trình bày giới thiệu, dữ liệu và phương pháp; bạn Tính trình bày kết quả, hệ thống và kết luận.""")


SLIDES = [
    cover,
    *defense_intro.SLIDES,
    *defense_method.SLIDES,
    *defense_results.SLIDES,
    *defense_end.SLIDES,
]
APPENDIX = defense_end.APPENDIX


def build_slides(deck: Deck) -> None:
    for make in SLIDES:
        make(deck)
    for make in APPENDIX:
        make(deck)

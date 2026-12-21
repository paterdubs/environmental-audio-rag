"""Bộ hội đồng v7, phần 1–2: bìa, nội dung, Tổng quan (1.1–1.2), Cơ sở lý thuyết (2.1–2.3).

Bố cục năm phần theo mẫu của thầy (21/12): Tổng quan, Cơ sở lý thuyết, Mô hình đề xuất, Thực
nghiệm, Kết luận. Bản rút gọn (21/12, người dùng thấy 23 slide dài và lan man): bài toán và ba câu
hỏi nghiên cứu chung một slide. Lý thuyết (người dùng 21/12: giới thiệu nhanh, bỏ giải mã có ràng
buộc) gồm ba slide: ba chức năng chính trên S-0009 (z22), học chuyển giao (y02), độ đo của từng
chức năng (x04). Số đối chiếu với báo cáo v3 (mục 2.2, 2.4).
"""

from __future__ import annotations

from scripts.thesis_slides import defense5_intro, kltn_theme, plain, ui
from scripts.thesis_slides.kltn_theme import KltnDeck
from scripts.thesis_slides.plain import Word

SLIDE_FIG = ui.SLIDE_FIG
SKETCH = "Sơ đồ dựng tay"
PROBLEM_TITLE = "1.1 Bài toán và câu hỏi nghiên cứu"
FUNCTIONS_TITLE = "2.1 Ba chức năng chính"
TRANSFER_TITLE = "2.2 Học chuyển giao"
METRICS_TITLE = "2.3 Độ đo"


def problem(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 1, PROBLEM_TITLE,
                            "Một bản ghi dài vào; ra dòng thời gian, câu mô tả và câu trả lời")
    plain.figure_row(slide, SLIDE_FIG / "y17_problem.png", [
        Word("**Câu hỏi 1:** học thêm trên DataSEC có giúp phát hiện?", 18),
        Word("**Câu hỏi 2:** mô tả có bám sát sự kiện?", 18),
        Word("**Câu hỏi 3:** câu trả lời có kèm bằng chứng?", 18),
    ], caption="Bản ghi S-0009, nhãn gốc; câu mô tả và câu trả lời là minh họa",
        max_fig_h=3.3, gap=0.4)


def data(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 1, "1.2 Dữ liệu",
                            "Một bộ nhãn yếu để học thêm, một bộ nhãn mạnh để đo kết quả",
                            tags=("reuse",))
    defense5_intro.datasets_body(slide)


def functions(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 2, FUNCTIONS_TITLE,
                            "Bước sau dùng đầu ra của bước trước")
    plain.figure_row(slide, SLIDE_FIG / "z22_three_functions.png", [
        Word("**Phát hiện:** lớp âm, lúc bắt đầu, lúc kết thúc", 18),
        Word("**Sinh mô tả:** chỉ nói điều có trong dòng thời gian", 18),
        Word("**Truy vấn:** tìm bản ghi, trả lời kèm đoạn thời gian", 18),
    ], caption="Bản ghi S-0009, nhãn gốc; câu mô tả và câu trả lời là minh họa",
        max_fig_h=3.6, gap=0.4)


def transfer(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 2, TRANSFER_TITLE,
                            "Học trên dữ liệu lớn trước, rồi huấn luyện tiếp trên dữ liệu nhỏ",
                            tags=("reuse",))
    plain.figure_row(slide, SLIDE_FIG / "y02_transfer.png", [
        Word("**AudioSet:** hơn 5.000 giờ, 527 lớp", 19),
        Word("**DataSEC:** cùng miền môi trường, nhãn theo đoạn", 19),
        Word("**DataSED:** nhãn mạnh, nơi đo kết quả", 19),
    ], caption=SKETCH, max_fig_h=3.0)


def metrics(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 2, METRICS_TITLE,
                            "Mỗi chức năng một thước đo chính", tags=("reuse",))
    plain.figure_row(slide, SLIDE_FIG / "x04_metric_concept.png", [
        Word("**Phát hiện:** F1 theo sự kiện, độ phủ sự kiện", 18),
        Word("**Mô tả:** tỷ lệ ảo giác, tỷ lệ bỏ sót", 18),
        Word("**Truy vấn:** nDCG@10, khẳng định thiếu bằng chứng", 18),
    ], caption="Một sự kiện dài 6 s, bốn dự đoán; minh họa dựng tay", max_fig_h=3.2)


SLIDES = [kltn_theme.cover, kltn_theme.agenda, problem, data, functions, transfer, metrics]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["FUNCTIONS_TITLE", "METRICS_TITLE", "PROBLEM_TITLE", "SLIDES", "TEXT_SLIDES",
           "TRANSFER_TITLE"]

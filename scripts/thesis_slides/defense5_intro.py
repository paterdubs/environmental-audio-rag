"""Bộ hội đồng v5, phần 1–4: bài toán, tổng quan hệ thống, cơ sở lý thuyết, dữ liệu (slide 2–10).

Mỗi slide một hình lớn và vài từ khóa hoặc số (`scripts.thesis_slides.plain`). Số chép từ bản gọn;
lời đọc ở kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v5.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import plain, ui
from scripts.thesis_slides.plain import GREEN, LEFT, MUTED, NAVY, RED, TOP, WIDTH

GON, SLIDE_FIG, SHOTS = ui.GON, ui.SLIDE_FIG, ui.SHOTS
AGENDA_TITLE = "Nội dung"
QUESTIONS_TITLE = "1.2 Câu hỏi nghiên cứu"
# Bảy phần theo bố cục người dùng duyệt; phần 5 ghi đủ ba ý.
AGENDA = [
    "Giới thiệu bài toán",
    "Tổng quan hệ thống",
    "Cơ sở lý thuyết",
    "Dữ liệu",
    "Phương pháp: quá trình cải thiện các phiên bản, chỗ cần cải thiện, phương pháp cải thiện",
    "Độ đo",
    "Kết quả",
]


def agenda(deck: Deck) -> None:
    slide = plain.page(deck, 1, AGENDA_TITLE)
    plain.numbered_list(slide, LEFT + 0.3, TOP + 0.15, 11.5, AGENDA, size=22, gap=0.16)


def problem(deck: Deck) -> None:
    slide = plain.page(deck, 1, "1.1 Bài toán")
    plain.figure(slide, SLIDE_FIG / "x01_s0009_problem.png", LEFT, TOP + 0.1, 8.0, 5.0,
                 "Bản ghi S-0009: sóng âm, log-mel, nhãn gốc")
    plain.words(slide, 8.95, TOP + 0.5, 3.9, [
        "**1.** Dòng thời gian sự kiện",
        "**2.** Mô tả bám sát",
        "**3.** Câu trả lời có bằng chứng",
    ], size=22, gap=0.55)


def questions(deck: Deck) -> None:
    slide = plain.page(deck, 1, QUESTIONS_TITLE)
    rows = [
        ("1", "DataSEC có giúp SED hơn chỉ AudioSet?"),
        ("2", "Ràng buộc giảm ảo giác của mô tả bao nhiêu?"),
        ("3", "Lọc + ngữ nghĩa có hơn từng phần?"),
    ]
    for index, (mark, text) in enumerate(rows):
        y = TOP + 0.45 + index * 1.35
        plain.number(slide, LEFT + 0.3, y - 0.2, 0.9, mark, "", color=NAVY, value_size=44)
        plain.words(slide, LEFT + 1.4, y + 0.1, 10.5, [text], size=26)
    plain.words(slide, LEFT + 1.4, TOP + 4.6, 10.5,
                ["Chỉ nói về nguồn âm: không suy ra tội phạm, khẩn cấp"], size=18, color=MUTED)


def overview(deck: Deck) -> None:
    slide = plain.page(deck, 2, "2.1 Kiến trúc hệ thống")
    plain.figure(slide, GON / "o01_system_overview.png", LEFT, TOP - 0.1, WIDTH, 5.55)


def interface(deck: Deck) -> None:
    slide = plain.page(deck, 2, "2.2 Giao diện ứng dụng")
    plain.figure(slide, SHOTS / "01-overview.png", LEFT, TOP, 8.7, 5.35)
    plain.numbers(slide, 9.6, TOP + 0.2, 3.2, [
        ("3,89 s", "phân tích một bản ghi, CPU"),
        ("0,072", "hệ số thời gian thực"),
        ("0,221 s", "một truy vấn"),
    ])


def theory_sed(deck: Deck) -> None:
    slide = plain.page(deck, 3, "3.1 Phát hiện sự kiện âm thanh (SED)")
    plain.figure(slide, SLIDE_FIG / "y01_sed_pipeline.png", LEFT, TOP + 0.1, WIDTH, 3.15,
                 "Minh họa dựng tay")
    third = WIDTH / 3
    for index, text in enumerate([
            "**Nhãn mạnh:** biết lúc bắt đầu, kết thúc",
            "**Nhãn yếu:** chỉ biết có lớp nào",
            "**cSEBB:** đặt biên nơi xác suất đổi hướng"]):
        plain.words(slide, LEFT + index * third, TOP + 3.75, third - 0.35, [text], size=19)


def theory_transfer(deck: Deck) -> None:
    slide = plain.page(deck, 3, "3.2 Học chuyển giao")
    plain.figure(slide, SLIDE_FIG / "y02_transfer.png", LEFT, TOP + 0.3, 8.3, 3.9)
    plain.number(slide, 9.3, TOP + 0.2, 3.5, "527 lớp", "AudioSet, hơn 5.000 giờ")
    plain.words(slide, 9.3, TOP + 1.75, 3.5, [
        "PANNs CNN14",
        "Frame-MobileNet",
        "BEATs",
    ], size=20, gap=0.2)
    plain.words(slide, 9.3, TOP + 3.65, 3.5, ["Rủi ro: hai bộ dữ liệu chung bản ghi gốc"],
                size=17, color=RED)


def theory_language(deck: Deck) -> None:
    slide = plain.page(deck, 3, "3.3 RAG và giải mã có ràng buộc")
    plain.figure(slide, SLIDE_FIG / "y03_rag_grammar.png", LEFT, TOP + 0.1, WIDTH, 3.35)
    third = WIDTH / 3
    for index, text in enumerate([
            "**Ảo giác:** nhắc điều không có trong nguồn",
            "**Lọc trước:** điều kiện cứng luôn đúng",
            "**BGE-M3:** hỏi tiếng Việt và tiếng Anh"]):
        plain.words(slide, LEFT + index * third, TOP + 3.85, third - 0.35, [text], size=19)


def datasets(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.1 Hai bộ dữ liệu: DataSEC và DataSED")
    plain.figure(slide, GON / "r01_data_profile.png", LEFT, TOP, 8.4, 5.35)
    plain.numbers(slide, 9.3, TOP + 0.3, 3.5, [
        ("5.048", "đoạn DataSEC · 23,71 giờ · nhãn yếu"),
        ("717", "bản ghi DataSED · 18,68 giờ · nhãn mạnh"),
    ], gap=0.6)


def dedup(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.2 Kiểm trùng và chia tập")
    plain.figure(slide, SLIDE_FIG / "y08_duplicate_pair.png", LEFT, TOP, 7.6, 5.0,
                 "Cùng một bản ghi ở hai bộ dữ liệu")
    plain.numbers(slide, 8.6, TOP + 0.1, 4.2, [
        ("1,000000", "độ giống trên 35 s"),
        ("11", "đoạn DataSEC bị loại"),
        ("438 · 137 · 142", "bản ghi huấn luyện · phát triển · kiểm tra"),
    ], colors=[RED, NAVY, GREEN], gap=0.3)


SLIDES = [agenda, problem, questions, overview, interface, theory_sed, theory_transfer,
          theory_language, datasets, dedup]
TEXT_SLIDES = frozenset({AGENDA_TITLE, QUESTIONS_TITLE})

__all__ = ["SLIDES", "TEXT_SLIDES"]

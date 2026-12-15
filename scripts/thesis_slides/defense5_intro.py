"""Bộ hội đồng v5: slide nội dung và phần 1–4 (bài toán, tổng quan hệ thống, cơ sở lý thuyết, dữ
liệu), slide 2–11.

Mỗi slide một hình lớn và vài từ khóa hoặc số, đặt theo lưới của `scripts.thesis_slides.plain`.
Số chép từ bản gọn; lời đọc ở kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v5.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import plain, ui
from scripts.thesis_slides.plain import RED, Num, Word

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
SKETCH = "Sơ đồ dựng tay"


def agenda(deck: Deck) -> None:
    slide = plain.page(deck, 1, AGENDA_TITLE)
    plain.text_rows(slide, [(str(i), item) for i, item in enumerate(AGENDA, start=1)],
                    head_w=0.6, size=24, gap=0.28)


def problem(deck: Deck) -> None:
    slide = plain.page(deck, 1, "1.1 Bài toán")
    plain.figure_side(slide, SLIDE_FIG / "x01_s0009_problem.png", [
        Word("**1.** Dòng thời gian sự kiện", 22),
        Word("**2.** Mô tả bám sát", 22),
        Word("**3.** Câu trả lời có bằng chứng", 22),
    ], fig_w=8.0, caption="Bản ghi S-0009: sóng âm, log-mel, nhãn gốc", gap=0.55)


def questions(deck: Deck) -> None:
    slide = plain.page(deck, 1, QUESTIONS_TITLE)
    plain.text_rows(slide, [
        ("1", "DataSEC có giúp SED hơn chỉ AudioSet?"),
        ("2", "Ràng buộc giảm ảo giác của mô tả bao nhiêu?"),
        ("3", "Lọc + ngữ nghĩa có hơn từng phần?"),
    ], head_w=0.8, size=26, head_size=40, gap=0.75,
        foot="Chỉ nói về nguồn âm: không suy ra tội phạm, khẩn cấp")


def overview(deck: Deck) -> None:
    slide = plain.page(deck, 2, "2.1 Kiến trúc hệ thống")
    plain.figure_row(slide, GON / "o01_system_overview.png", max_fig_h=5.45)


def interface(deck: Deck) -> None:
    slide = plain.page(deck, 2, "2.2 Giao diện ứng dụng")
    plain.figure_side(slide, SHOTS / "01-overview.png", [
        Num("3,89 s", "phân tích một bản ghi, CPU"),
        Num("0,072", "hệ số thời gian thực"),
        Num("0,221 s", "một truy vấn"),
    ], fig_w=8.4)


def theory_sed(deck: Deck) -> None:
    slide = plain.page(deck, 3, "3.1 Phát hiện sự kiện âm thanh (SED)")
    plain.figure_row(slide, SLIDE_FIG / "y01_sed_pipeline.png", [
        Word("**Nhãn mạnh:** biết lúc bắt đầu, kết thúc", 19),
        Word("**Nhãn yếu:** chỉ biết có lớp nào", 19),
        Word("**cSEBB:** đặt biên nơi xác suất đổi hướng", 19),
    ], caption="Minh họa dựng tay", max_fig_h=3.3)


def theory_transfer(deck: Deck) -> None:
    slide = plain.page(deck, 3, "3.2 Học chuyển giao")
    plain.figure_side(slide, SLIDE_FIG / "y02_transfer.png", [
        Num("527 lớp", "AudioSet, hơn 5.000 giờ"),
        Word("PANNs CNN14 · BEATs", 20),
        Word("Frame-MobileNet", 20),
        Word("Rủi ro: hai bộ dữ liệu chung bản ghi gốc", 18, RED),
    ], fig_w=8.0, caption=SKETCH, gap=0.5)


def theory_language(deck: Deck) -> None:
    slide = plain.page(deck, 3, "3.3 RAG và giải mã có ràng buộc")
    plain.figure_row(slide, SLIDE_FIG / "y03_rag_grammar.png", [
        Word("**Ảo giác:** nhắc điều không có trong nguồn", 19),
        Word("**Lọc trước:** điều kiện cứng luôn đúng", 19),
        Word("**BGE-M3:** hỏi tiếng Việt và tiếng Anh", 19),
    ], caption=SKETCH, max_fig_h=3.3)


def datasets(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.1 Hai bộ dữ liệu: DataSEC và DataSED")
    plain.figure_side(slide, GON / "r01_data_profile.png", [
        Num("5.048", "đoạn DataSEC · 23,71 giờ · nhãn yếu"),
        Num("717", "bản ghi DataSED · 18,68 giờ · nhãn mạnh"),
    ], fig_w=8.4, caption="Số tệp DataSEC và số sự kiện DataSED theo lớp", gap=0.7)


def dedup(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.2 Kiểm trùng và chia tập")
    plain.figure_side(slide, SLIDE_FIG / "y08_duplicate_pair.png", [
        Num("1,000000", "độ giống trên 35 s", RED),
        Num("11", "đoạn DataSEC bị loại"),
        Num("438 · 137 · 142", "bản ghi huấn luyện · phát triển · kiểm tra"),
    ], fig_w=7.6, caption="Cùng một bản ghi ở hai bộ dữ liệu")


SLIDES = [agenda, problem, questions, overview, interface, theory_sed, theory_transfer,
          theory_language, datasets, dedup]
TEXT_SLIDES = frozenset({AGENDA_TITLE, QUESTIONS_TITLE})

__all__ = ["SLIDES", "TEXT_SLIDES"]

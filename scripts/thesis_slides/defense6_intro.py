"""Bộ hội đồng v6, slide 1–5: bìa, nội dung, bài toán (phần 1) và luồng bài toán (phần 2).

Bộ v6 cho buổi 10–15 phút: GVHD và giảng viên phản biện đã hiểu sâu hệ thống, nên phần mở đầu chỉ
cần để các thầy cô còn lại nắm được bài toán và ba bước của luồng xử lý. Bìa và giao diện dùng lại
nguyên bộ v5 (`defense5_intro`); slide 2.1 thay sơ đồ kiến trúc chi tiết bằng sơ đồ luồng ba bước
`y10_flow.png` (`figures_v6`), sơ đồ chi tiết chuyển xuống phụ lục. Lời đọc ở kịch bản
`report/slide/kich_ban_bao_ve_hoi_dong_v6.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense5_intro, plain, ui
from scripts.thesis_slides.plain import MUTED, Num, Word

SLIDE_FIG = ui.SLIDE_FIG
AGENDA_TITLE = defense5_intro.AGENDA_TITLE
# Năm phần theo mạch người dùng đưa (bài toán, luồng, điểm mới LBR, kết quả, kết luận).
AGENDA = [
    ("Giới thiệu bài toán", "Đầu vào, đầu ra · Phạm vi"),
    ("Luồng bài toán", "Ba bước · Ba câu hỏi · Ứng dụng"),
    ("Điểm mới: LBR", "Chỗ hỏng · Sửa biên sau mô hình"),
    ("Kết quả và độ đo", "Độ đo · LBR · Ba câu hỏi · Độ phủ"),
    ("Kết luận", "Đóng góp · Hạn chế · Hướng phát triển"),
]


def agenda(deck: Deck) -> None:
    defense5_intro.agenda_grid(deck, AGENDA, split=3)


def problem(deck: Deck) -> None:
    slide = plain.page(deck, 1, "1.1 Bài toán",
                       "Từ một bản ghi dài: biết có âm gì, lúc nào, và hỏi lại được")
    plain.figure_side(slide, SLIDE_FIG / "x01_s0009_problem.png", [
        Word("**1.** Dòng thời gian sự kiện", 22),
        Word("**2.** Mô tả bám sát sự kiện", 22),
        Word("**3.** Trả lời câu hỏi, kèm bằng chứng", 22),
        Word("Chỉ nói về nguồn âm, không suy ra tội phạm hay khẩn cấp", 17, MUTED),
    ], fig_w=7.6, caption="Bản ghi S-0009: sóng âm, log-mel, nhãn gốc", gap=0.5)


def flow(deck: Deck) -> None:
    slide = plain.page(deck, 2, "2.1 Luồng ba bước",
                       "Mô tả và hỏi đáp chỉ dựa trên dòng thời gian mà bước phát hiện tạo ra")
    plain.figure_row(slide, SLIDE_FIG / "y10_flow.png", [
        Num("717", "bản ghi DataSED, có nhãn thời gian"),
        Num("21", "loại âm môi trường"),
        Num("5.048", "đoạn DataSEC, chỉ có nhãn loại âm"),
    ], caption="Sơ đồ dựng tay", max_fig_h=2.8, gap=0.55)


def interface(deck: Deck) -> None:
    slide = plain.page(deck, 2, "2.2 Ứng dụng",
                       "Chạy trên CPU; mỗi câu trả lời bấm vào là nghe lại được đoạn âm thanh")
    defense5_intro.interface_body(slide)


SLIDES = [defense5_intro.cover, agenda, problem, flow, interface]
TEXT_SLIDES = frozenset({AGENDA_TITLE})

__all__ = ["SLIDES", "TEXT_SLIDES"]

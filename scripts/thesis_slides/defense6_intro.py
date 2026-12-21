"""Bộ hội đồng v6, slide 1–4: bìa, nội dung, bài toán (phần 1) và luồng xử lý (phần 2).

GVHD và giảng viên phản biện đã hiểu sâu hệ thống, nên phần mở đầu chỉ cần để các thầy cô còn lại
nắm bài toán và luồng xử lý. Giao diện theo template IUH v2 (`iuh_theme`, người dùng đưa 21/12):
bìa trên nền chevron và tòa nhà, mục lục trên nền xanh. Slide ứng dụng bỏ theo yêu cầu người dùng
(21/12). Lời đọc ở kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v6.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense5_end, iuh_theme, plain, ui
from scripts.thesis_slides.plain import Num

SLIDE_FIG = ui.SLIDE_FIG
AGENDA_TITLE = "Nội dung"
AGENDA = ("Bài toán", "Luồng xử lý", "Điểm mới: LBR", "Kết quả", "Kết luận")


def cover(deck: Deck) -> None:
    iuh_theme.cover(
        deck,
        kind="KHÓA LUẬN TỐT NGHIỆP · NGÀNH KHOA HỌC DỮ LIỆU",
        title="Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường "
              "dựa trên RAG",
        subtitle="Grounded Environmental Sound Event Detection, Captioning, and RAG-based "
                 "Retrieval",
        students=(("Phạm Hoàng Phát", "22703861"), ("Thân Trọng Tính", "22665711")),
        advisors=defense5_end.ADVISORS,
        place="Lớp KHDL18A · TP. Hồ Chí Minh, tháng 12/2026",
    )


def agenda(deck: Deck) -> None:
    iuh_theme.agenda(deck, AGENDA_TITLE, AGENDA, focus=3)


def problem(deck: Deck) -> None:
    slide = iuh_theme.page(deck, 1, "1.1 Bài toán",
                           "Một bản ghi dài vào; ra dòng thời gian, câu mô tả và câu trả lời")
    plain.figure_row(slide, SLIDE_FIG / "y17_problem.png",
                     caption="Bản ghi S-0009, nhãn gốc; câu mô tả và câu trả lời là minh họa",
                     max_fig_h=4.4)


def flow(deck: Deck) -> None:
    slide = iuh_theme.page(deck, 2, "2.1 Luồng xử lý",
                           "Mô tả và hỏi đáp chỉ dựa trên dòng thời gian bước phát hiện tạo ra")
    plain.figure_row(slide, SLIDE_FIG / "y10_flow.png", [
        Num("717", "bản ghi DataSED, có nhãn thời gian"),
        Num("21", "loại âm môi trường"),
        Num("5.048", "đoạn DataSEC, chỉ có nhãn loại âm"),
    ], caption="Sơ đồ dựng tay", max_fig_h=2.8, gap=0.55)


SLIDES = [cover, agenda, problem, flow]
# Mục lục là các hình tròn vẽ bằng shape, không có ảnh.
TEXT_SLIDES: frozenset[str] = frozenset({AGENDA_TITLE})

__all__ = ["AGENDA", "AGENDA_TITLE", "SLIDES", "TEXT_SLIDES"]

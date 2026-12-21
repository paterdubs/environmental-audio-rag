"""Bộ hội đồng v6, slide 1–5: bìa, nội dung, bài toán (phần 1) và luồng bài toán (phần 2).

Bộ v6 cho buổi 10–15 phút: GVHD và giảng viên phản biện đã hiểu sâu hệ thống, nên phần mở đầu chỉ
cần để các thầy cô còn lại nắm được bài toán và ba bước của luồng xử lý. Bìa giữ chữ của bộ v5
trên nền mới; lộ trình và bài toán là hình (`figures_v6_story`), theo yêu cầu dùng hình ví dụ thay
cho chữ; giao diện dùng lại bộ v5; slide 2.1 thay sơ đồ kiến trúc chi tiết bằng sơ đồ luồng ba
bước `y10_flow.png` (`figures_v6`), sơ đồ chi tiết chuyển xuống phụ lục. Lời đọc ở kịch bản
`report/slide/kich_ban_bao_ve_hoi_dong_v6.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense5_intro, plain, ui
from scripts.thesis_slides.plain import Num

SLIDE_FIG = ui.SLIDE_FIG
AGENDA_TITLE = defense5_intro.AGENDA_TITLE


def cover(deck: Deck) -> None:
    """Bìa v5 (chữ, hai cột người), nền đổi sang `y15_cover_bg.png`: khung lục giác của template
    mang hình minh họa đề tài trên bản ghi S-0009 thay cho ảnh khuôn viên."""
    defense5_intro.cover(deck)
    slide = deck.pres.slides[0]
    old = next(shape for shape in slide.shapes if shape.name == "Image 0")
    picture = slide.shapes.add_picture(str(SLIDE_FIG / "y15_cover_bg.png"), old.left, old.top,
                                       old.width, old.height)
    picture.name = "Cover visual"
    old._element.getparent().remove(old._element)
    tree = slide.shapes._spTree
    tree.remove(picture._element)
    tree.insert(2, picture._element)  # sau nvGrpSpPr và grpSpPr: nằm dưới mọi hình khác


def agenda(deck: Deck) -> None:
    slide = plain.page(deck, 1, AGENDA_TITLE, chrome=False)
    plain.figure_row(slide, SLIDE_FIG / "y16_agenda.png", max_fig_h=4.4)


def problem(deck: Deck) -> None:
    slide = plain.page(deck, 1, "1.1 Bài toán",
                       "Một bản ghi dài vào; ra dòng thời gian, câu mô tả và câu trả lời")
    plain.figure_row(slide, SLIDE_FIG / "y17_problem.png",
                     caption="Bản ghi S-0009, nhãn gốc; câu mô tả và câu trả lời là minh họa",
                     max_fig_h=4.4)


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


SLIDES = [cover, agenda, problem, flow, interface]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["SLIDES", "TEXT_SLIDES"]

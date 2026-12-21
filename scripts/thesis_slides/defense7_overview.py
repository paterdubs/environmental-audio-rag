"""Bộ hội đồng v7, phần 1–2: bìa, nội dung, Tổng quan (1.1–1.2), Cơ sở lý thuyết (2.1–2.2).

Bố cục năm phần theo mẫu của thầy (21/12): Tổng quan, Cơ sở lý thuyết, Mô hình đề xuất, Thực
nghiệm, Kết luận. Bản rút gọn (21/12, người dùng thấy 23 slide dài và lan man): bài toán và ba câu
hỏi nghiên cứu chung một slide; lý thuyết còn hai slide (phát hiện sự kiện kèm độ đo, RAG kèm
giải mã có ràng buộc). Hình lấy lại từ bộ v6 (bài toán S-0009) và bộ v5; số đối chiếu với báo
cáo v3.
"""

from __future__ import annotations

from scripts.thesis_slides import defense5_intro, kltn_theme, plain, ui
from scripts.thesis_slides.kltn_theme import KltnDeck
from scripts.thesis_slides.plain import Word

SLIDE_FIG = ui.SLIDE_FIG
SKETCH = "Sơ đồ dựng tay"
PROBLEM_TITLE = "1.1 Bài toán và câu hỏi nghiên cứu"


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


def theory_sed(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 2, "2.1 Phát hiện sự kiện và độ đo",
                            "Từ sóng âm đến hộp sự kiện có giây bắt đầu và giây kết thúc",
                            tags=("reuse",))
    plain.figure_row(slide, SLIDE_FIG / "y01_sed_pipeline.png", [
        Word("**Nhãn mạnh:** biết lúc bắt đầu, kết thúc", 19),
        Word("**F1 theo sự kiện:** đúng lớp, biên lệch trong dung sai 0,2 s", 19),
        Word("**cSEBB:** đặt biên nơi xác suất đổi hướng", 19),
    ], caption="Minh họa dựng tay", max_fig_h=3.3)


def theory_rag(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 2, "2.2 RAG và giải mã có ràng buộc",
                            "Lọc cứng trước, xếp theo nghĩa sau; ngữ pháp chặn từ ngoài danh sách",
                            tags=("reuse", "extend"))
    plain.figure_row(slide, SLIDE_FIG / "y03_rag_grammar.png", [
        Word("**Ảo giác:** nhắc điều không có trong nguồn", 19),
        Word("**Lọc trước:** điều kiện cứng luôn đúng", 19),
        Word("**BGE-M3:** hỏi tiếng Việt và tiếng Anh", 19),
    ], caption=SKETCH, max_fig_h=3.3)


SLIDES = [kltn_theme.cover, kltn_theme.agenda, problem, data, theory_sed, theory_rag]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["PROBLEM_TITLE", "SLIDES", "TEXT_SLIDES"]

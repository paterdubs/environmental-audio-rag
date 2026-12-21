"""Bộ hội đồng v7, phần 1–2: bìa, nội dung, Tổng quan (1.1–1.3), Cơ sở lý thuyết (2.1–2.4).

Bố cục năm phần theo mẫu của thầy (21/12): Tổng quan, Cơ sở lý thuyết, Mô hình đề xuất, Thực
nghiệm, Kết luận. Nội dung lấy lại từ bộ v6 (bài toán S-0009) và bộ v5 (hai bộ dữ liệu, ba câu hỏi
nghiên cứu, ba slide lý thuyết, độ đo); hình giữ nguyên. Giao diện `kltn_theme`. Lời đọc ở kịch
bản `report/slide/kich_ban_bao_ve_hoi_dong_v7.md`; số đối chiếu với báo cáo v3.
"""

from __future__ import annotations

from scripts.thesis_slides import defense5_intro, defense5_results, kltn_theme, plain, ui
from scripts.thesis_slides.kltn_theme import KltnDeck
from scripts.thesis_slides.plain import RED, Num, Word

SLIDE_FIG = ui.SLIDE_FIG
SKETCH = "Sơ đồ dựng tay"
GOALS_TITLE = "1.3 Mục tiêu và câu hỏi nghiên cứu"


def problem(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 1, "1.1 Bài toán",
                            "Một bản ghi dài vào; ra dòng thời gian, câu mô tả và câu trả lời")
    plain.figure_row(slide, SLIDE_FIG / "y17_problem.png",
                     caption="Bản ghi S-0009, nhãn gốc; câu mô tả và câu trả lời là minh họa",
                     max_fig_h=4.4)


def data(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 1, "1.2 Dữ liệu",
                            "Một bộ nhãn yếu để học thêm, một bộ nhãn mạnh để đo kết quả",
                            tags=("reuse",))
    defense5_intro.datasets_body(slide)


def goals(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 1, GOALS_TITLE,
                            "Ba chức năng, ba câu hỏi; mỗi câu hỏi có một đối chứng")
    plain.text_rows(slide, [
        ("1", "DataSEC có giúp phát hiện hơn chỉ học trước trên AudioSet?",
         "Nhánh C so với nhánh B"),
        ("2", "Ràng buộc giảm ảo giác của câu mô tả bao nhiêu?",
         "Bốn cách sinh, cùng danh sách sự kiện"),
        ("3", "Lọc theo điều kiện kết hợp tìm theo nghĩa có hơn từng cách?",
         "Chỉ lọc · chỉ ngữ nghĩa · kết hợp · bổ sung"),
    ], head_w=0.8, size=24, head_size=34, gap=0.4, sub_size=17,
        foot="Phạm vi: chỉ nói về nguồn âm, không suy ra tội phạm, khẩn cấp")


def theory_sed(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 2, "2.1 Phát hiện sự kiện âm thanh",
                            "Từ sóng âm đến hộp sự kiện có giây bắt đầu và giây kết thúc",
                            tags=("reuse",))
    plain.figure_row(slide, SLIDE_FIG / "y01_sed_pipeline.png", [
        Word("**Nhãn mạnh:** biết lúc bắt đầu, kết thúc", 19),
        Word("**Nhãn yếu:** chỉ biết có lớp nào", 19),
        Word("**cSEBB:** đặt biên nơi xác suất đổi hướng", 19),
    ], caption="Minh họa dựng tay", max_fig_h=3.3)


def theory_metrics(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 2, "2.2 Độ đo",
                            "Đúng vị trí và tìm thấy là hai chuyện khác nhau, nên đo cả hai",
                            tags=("reuse",))
    defense5_results.metrics_body(slide)


def theory_transfer(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 2, "2.3 Học chuyển giao",
                            "Học trước trên dữ liệu lớn, rồi chuyển sang bài toán có ít nhãn",
                            tags=("reuse",))
    plain.figure_side(slide, SLIDE_FIG / "y02_transfer.png", [
        Num("527 lớp", "AudioSet, hơn 5.000 giờ"),
        Word("PANNs CNN14 · BEATs · Frame-MobileNet", 20),
        Word("Rủi ro: hai bộ dữ liệu chung bản ghi gốc", 18, RED),
    ], fig_w=8.0, caption=SKETCH, gap=0.5)


def theory_rag(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 2, "2.4 RAG và giải mã có ràng buộc",
                            "Lọc cứng trước, xếp theo nghĩa sau; ngữ pháp chặn từ ngoài danh sách",
                            tags=("reuse", "extend"))
    plain.figure_row(slide, SLIDE_FIG / "y03_rag_grammar.png", [
        Word("**Ảo giác:** nhắc điều không có trong nguồn", 19),
        Word("**Lọc trước:** điều kiện cứng luôn đúng", 19),
        Word("**BGE-M3:** hỏi tiếng Việt và tiếng Anh", 19),
    ], caption=SKETCH, max_fig_h=3.3)


SLIDES = [kltn_theme.cover, kltn_theme.agenda, problem, data, goals, theory_sed, theory_metrics,
          theory_transfer, theory_rag]
# Slide chữ có chủ ý (tiêu đề như hiển thị, in hoa): ba câu hỏi nghiên cứu.
TEXT_SLIDES: frozenset[str] = frozenset({GOALS_TITLE.upper()})

__all__ = ["GOALS_TITLE", "SLIDES", "TEXT_SLIDES"]

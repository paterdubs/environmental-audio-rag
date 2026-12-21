"""Bộ hội đồng v6, phần 4–5 (slide 12–19): kết quả và độ đo, kết luận, cảm ơn.

Dùng lại thân slide của bộ v5 (độ đo, LBR trên tập kiểm tra, độ phủ, sơ đồ đóng góp). Thêm hình
kết quả (`figures_v6_results`): F1 theo từng lớp trên tập kiểm tra (4.3), ba câu hỏi nghiên cứu
mỗi câu một biểu đồ nhỏ (4.4; biểu đồ đầy đủ ở phụ lục), và cặp cột F1 tăng, độ phủ không tăng
ở kết luận. Kết luận nêu cả hạn chế và hướng phát triển theo Chương 7 của bản v3. Lời đọc ở kịch bản
`report/slide/kich_ban_bao_ve_hoi_dong_v6.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense5_end, defense5_results, plain, ui
from scripts.thesis_slides.plain import MUTED, Word

SLIDE_FIG = ui.SLIDE_FIG
QUESTIONS_TITLE = "4.4 Ba câu hỏi nghiên cứu"
CONCLUSION_TITLE = "5.2 Kết luận"


def metrics(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.1 Độ đo",
                       "Đúng vị trí và tìm thấy là hai chuyện khác nhau, nên đo cả hai")
    defense5_results.metrics_body(slide)


def lbr_test(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.2 LBR trên tập kiểm tra",
                       "Chọn trên dữ liệu ngoài mẫu, rồi mở tập kiểm tra một lần",
                       tags=("propose",))
    defense5_results.lbr_test_body(slide)


def per_class(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.3 F1 theo từng loại âm",
                       "LBR chính tăng ở phần lớn các lớp; hai lớp giảm nhẹ",
                       tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "z16_per_class.png",
                     caption="Tập kiểm tra, 139 bản ghi có nhãn", max_fig_h=4.4)


def questions(deck: Deck) -> None:
    slide = plain.page(deck, 4, QUESTIONS_TITLE,
                       "Trên tập kiểm tra, gồm cả kết quả chưa như mong đợi")
    plain.figure_row(slide, SLIDE_FIG / "z17_questions.png", max_fig_h=4.74)


def coverage(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.5 Vì sao: độ phủ sự kiện",
                       "LBR chính tăng F1 nhưng không tăng độ phủ; "
                       "mô tả và truy hồi đi theo độ phủ",
                       tags=("found",))
    defense5_results.thesis_body(slide)


def contribution(deck: Deck) -> None:
    slide = plain.page(deck, 5, "5.1 Dùng lại, phát triển thêm và đề xuất",
                       "Mô hình, thư viện là của người khác; phần của nhóm là các ô có màu")
    defense5_end.contribution_map_body(slide)


def conclusion(deck: Deck) -> None:
    slide = plain.page(deck, 5, CONCLUSION_TITLE,
                       "Một cải thiện rõ và một nhận xét chung")
    plain.figure_side(slide, SLIDE_FIG / "z18_conclusion.png", [
        Word("**Điểm mới:** LBR, sửa biên sau mô hình", 20),
        Word("**Nhận xét:** độ phủ sự kiện quyết định mô tả và truy hồi", 20),
        Word("**Hạn chế:** 139 bản ghi kiểm tra; chưa thử bản ghi thu tại Việt Nam", 18,
             MUTED),
        Word("**Hướng tới:** thu bản ghi tại Việt Nam; thử LBR trên bộ dữ liệu khác", 18,
             MUTED),
    ], fig_w=5.6, caption="Tập kiểm tra: hệ cơ sở → LBR chính", gap=0.6)


def closing(deck: Deck) -> None:
    defense5_end.closing_slide(
        deck, "CẢM ƠN QUÝ THẦY CÔ ĐÃ LẮNG NGHE",
        "LBR sửa đúng chỗ hỏng; độ phủ sự kiện quyết định mô tả và câu trả lời.",
        "Nhóm em rất mong nhận được câu hỏi và góp ý của quý thầy cô.")


SLIDES = [metrics, lbr_test, per_class, questions, coverage, contribution, conclusion, closing]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["SLIDES", "TEXT_SLIDES"]

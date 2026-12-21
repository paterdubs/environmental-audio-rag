"""Bộ hội đồng v6, phần 4–5 (slide 9–13): kết quả, kết luận, cảm ơn.

Sau góp ý 21/12 (bớt khối lượng, nhấn mức cải thiện), phần kết quả chỉ giữ hai slide: mức tăng của
LBR chính trên tập kiểm tra, ghi bằng phần trăm (4.1, `figures_v6_simple`, `derived`), và F1 theo
từng loại âm (4.2). Độ đo, ba câu hỏi nghiên cứu và độ phủ sự kiện chuyển xuống phụ lục (các hàm
`metrics`, `questions`, `coverage` ở đây, gọi từ `defense6_appendix`). Kết luận nêu cả hạn chế và
hướng phát triển theo Chương 7 của bản v3. Lời đọc ở kịch bản
`report/slide/kich_ban_bao_ve_hoi_dong_v6.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense5_end, defense5_results, iuh_theme, plain, ui
from scripts.thesis_slides.plain import GREEN, MUTED, NAVY, Num, Word

SLIDE_FIG = ui.SLIDE_FIG
TEST_TITLE = "4.1 Kết quả trên tập kiểm tra"
CONCLUSION_TITLE = "5.2 Kết luận"


def lbr_test(deck: Deck) -> None:
    slide = iuh_theme.page(deck, 4, TEST_TITLE,
                           "Chọn trên dữ liệu ngoài mẫu, rồi mở tập kiểm tra một lần",
                           tags=("propose",))
    plain.figure_side(slide, SLIDE_FIG / "z19_lbr_gain.png", [
        Num("+64%", "F1 micro: 0,1806 → 0,2965", GREEN, 48),
        Num("+72%", "F1 macro: 0,1366 → 0,2356", GREEN, 48),
        Num("[+0,0741; +0,1593]", "khoảng tin cậy của hiệu micro, không chứa 0", NAVY, 26),
    ], fig_w=6.3, caption="Tập kiểm tra, 139 bản ghi có nhãn", gap=0.45)


def per_class(deck: Deck) -> None:
    slide = iuh_theme.page(deck, 4, "4.2 Theo từng loại âm",
                           "Tăng ở phần lớn các lớp; hai lớp giảm nhẹ", tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "z16_per_class.png",
                     caption="Tập kiểm tra, 139 bản ghi có nhãn", max_fig_h=4.4)


def contribution(deck: Deck) -> None:
    slide = iuh_theme.page(deck, 5, "5.1 Đóng góp",
                           "Mô hình, thư viện là của người khác; phần của nhóm là các ô có màu")
    defense5_end.contribution_map_body(slide)


def conclusion(deck: Deck) -> None:
    slide = iuh_theme.page(deck, 5, CONCLUSION_TITLE, "Một cải thiện rõ và một nhận xét chung")
    plain.figure_side(slide, SLIDE_FIG / "z18_conclusion.png", [
        Word("**Điểm mới:** LBR, sửa biên sau mô hình", 20),
        Word("**Nhận xét:** độ phủ sự kiện quyết định mô tả và truy hồi", 20),
        Word("**Hạn chế:** 139 bản ghi kiểm tra; chưa thử bản ghi thu tại Việt Nam", 18,
             MUTED),
        Word("**Hướng tới:** thu bản ghi tại Việt Nam; thử LBR trên bộ dữ liệu khác", 18,
             MUTED),
    ], fig_w=5.4, caption="Tập kiểm tra: hệ cơ sở → LBR chính", gap=0.55)


def closing(deck: Deck) -> None:
    iuh_theme.closing(
        deck, "Cảm ơn quý thầy cô đã lắng nghe",
        "LBR sửa đúng chỗ hỏng: biên hộp; độ phủ sự kiện quyết định câu trả lời.",
        "Nhóm em rất mong nhận được câu hỏi và góp ý của quý thầy cô.",
        ["Phạm Hoàng Phát · Thân Trọng Tính", "GVHD: " + ", ".join(defense5_end.ADVISORS)])


# ---------------------------------------------------------------- phụ lục


def metrics(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Độ đo",
                                    "Đúng vị trí và tìm thấy là hai chuyện khác nhau")
    defense5_results.metrics_body(slide)


def questions(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Ba câu hỏi nghiên cứu",
                                    "Trên tập kiểm tra, gồm cả kết quả chưa như mong đợi")
    plain.figure_row(slide, SLIDE_FIG / "z17_questions.png", max_fig_h=4.74)


def coverage(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Độ phủ sự kiện",
                                    "LBR chính tăng F1 nhưng không tăng độ phủ", tags=("found",))
    defense5_results.thesis_body(slide)


SLIDES = [lbr_test, per_class, contribution, conclusion, closing]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["CONCLUSION_TITLE", "SLIDES", "TEST_TITLE", "TEXT_SLIDES", "coverage", "metrics",
           "questions"]

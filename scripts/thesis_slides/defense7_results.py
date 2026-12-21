"""Bộ hội đồng v7, phần 4 · Thực nghiệm (4.1–4.3), phần 5 · Kết luận (5.1), liên hệ, cảm ơn.

Bản rút gọn (21/12): so sánh ngoài mẫu (bảy hướng đổi mô hình và LBR trên cùng một biểu đồ), mức
tăng trên tập kiểm tra ghi bằng phần trăm (`derived`), ba câu hỏi nghiên cứu; một slide kết luận.
Thiết lập thực nghiệm, F1 theo loại âm, sơ đồ đóng góp và các bảng số liệu của báo cáo chuyển xuống
phụ lục (`defense7_appendix`). Hình và số lấy lại từ bộ v6; số đối chiếu với báo cáo v3.
"""

from __future__ import annotations

from scripts.thesis_slides import kltn_theme, plain, ui
from scripts.thesis_slides.kltn_theme import KltnDeck
from scripts.thesis_slides.plain import GREEN, MUTED, NAVY, Num, Word

SLIDE_FIG = ui.SLIDE_FIG
OOF_TITLE = "4.1 So sánh ngoài mẫu"
TEST_TITLE = "4.2 Kết quả trên tập kiểm tra"
CONCLUSION_TITLE = "5.1 Kết luận và hướng phát triển"


def out_of_sample(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 4, OOF_TITLE,
                            "Bảy hướng đổi mô hình quanh mức cũ; chỉ LBR vượt hệ cơ sở rõ",
                            tags=("propose",))
    plain.figure_side(slide, SLIDE_FIG / "z14b_oof_lbr.png", [
        Num("−0,0290 … +0,0002", "bảy hướng đổi mô hình so với hệ cơ sở", NAVY, 26),
        Num("+42%", "LBR, F1 ngoài mẫu: 0,2342 → 0,3332", GREEN, 50),
        Num("[+0,0761; +0,1200]", "khoảng tin cậy của hiệu, không chứa 0", GREEN, 26),
    ], fig_w=7.3, caption="564 bản ghi, dự đoán ngoài mẫu", gap=0.5)


def test_result(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 4, TEST_TITLE,
                            "Chọn trên dữ liệu ngoài mẫu, khóa lại, rồi mở tập kiểm tra một lần",
                            tags=("propose",))
    plain.figure_side(slide, SLIDE_FIG / "z19_lbr_gain.png", [
        Num("+64%", "F1 micro: 0,1806 → 0,2965", GREEN, 48),
        Num("+72%", "F1 macro: 0,1366 → 0,2356", GREEN, 48),
        Num("[+0,0741; +0,1593]", "khoảng tin cậy của hiệu micro, không chứa 0", NAVY, 26),
    ], fig_w=6.3, caption="Tập kiểm tra, 139 bản ghi có nhãn", gap=0.45)


def questions(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 4, "4.3 Ba câu hỏi nghiên cứu",
                            "Trên tập kiểm tra, gồm cả kết quả chưa như mong đợi")
    plain.figure_row(slide, SLIDE_FIG / "z17_questions.png", max_fig_h=4.7)


def conclusion(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, 5, CONCLUSION_TITLE, "Một cải thiện rõ và một nhận xét chung")
    plain.figure_side(slide, SLIDE_FIG / "z18_conclusion.png", [
        Word("**Điểm mới:** LBR, sửa biên sau mô hình", 20),
        Word("**Nhận xét:** độ phủ sự kiện quyết định mô tả và truy hồi", 20),
        Word("**Hạn chế:** 139 bản ghi kiểm tra; chưa thử bản ghi thu tại Việt Nam", 18,
             MUTED),
        Word("**Hướng tới:** thu bản ghi tại Việt Nam; thử LBR trên bộ dữ liệu khác", 18,
             MUTED),
    ], fig_w=5.4, caption="Tập kiểm tra: hệ cơ sở → LBR chính", gap=0.55)


SLIDES = [out_of_sample, test_result, questions, conclusion]
# Liên hệ và cảm ơn là slide của mẫu, dời xuống cuối bộ chính sau slide nội dung.
CLOSING = [kltn_theme.contact, kltn_theme.thanks]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["CLOSING", "CONCLUSION_TITLE", "OOF_TITLE", "SLIDES", "TEST_TITLE", "TEXT_SLIDES"]

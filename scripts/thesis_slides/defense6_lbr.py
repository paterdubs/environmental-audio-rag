"""Bộ hội đồng v6, phần 3 (slide 6–9): điểm mới LBR, kể theo đúng quá trình nhóm làm.

Bốn bước: đổi mô hình không vượt hệ cơ sở (3.1), phân rã lỗi tìm ra chỗ hỏng ở biên hộp (3.2),
LBR sửa biên và chấm lại hộp sau mô hình (3.3), và kết quả ngoài mẫu là bước ngoặt (3.4). Hai biểu
đồ 3.1 và 3.4 là cùng một hình c02 của bản gọn tách làm hai lần, cùng trục x (`figures_v6`), để
thấy LBR nằm hẳn bên phải mọi hướng đổi mô hình. Số chép từ bản v3 (`report/KHOA_LUAN_v3.docx`,
mục 4.5 và 6.2); lời đọc ở kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v6.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import plain, ui
from scripts.thesis_slides.plain import GREEN, MUTED, NAVY, RED, Num, Word

SLIDE_FIG = ui.SLIDE_FIG
SECTION = 3


def models(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, "3.1 Đổi mô hình: không vượt hệ cơ sở",
                       "Thay, tổ hợp hay tăng cường mô hình đều cho kết quả quanh mức cũ")
    plain.figure_side(slide, SLIDE_FIG / "z14a_oof_models.png", [
        Num("−0,0290 … +0,0002", "hiệu so với hệ cơ sở, 564 bản ghi ngoài mẫu", NAVY, 30),
        Word("Không hướng nào có khoảng tin cậy nằm hẳn trên 0", 19, MUTED),
    ], fig_w=7.9, gap=0.6)


def diagnosis(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, "3.2 Tìm ra chỗ hỏng: biên hộp",
                       "Mô hình đã nghe thấy, nhưng hộp sự kiện bị loại hoặc lệch biên",
                       tags=("found",))
    plain.figure_row(slide, SLIDE_FIG / "z15_fn_breakdown.png", [
        Num("592 / 3.294", "sự kiện khớp đúng"),
        Num("789", "bị bỏ dù xác suất ≥ 0,9", RED),
        Num("−1,5 s", "lớp dài: hộp mở sớm", RED),
    ], caption="Sự kiện bị hệ cơ sở bỏ sót, dự đoán ngoài mẫu", max_fig_h=3.1)


def mechanism(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, "3.3 LBR: sửa biên và chấm lại hộp",
                       "Học sau mô hình, không huấn luyện lại SED", tags=("propose",))
    plain.figure_side(slide, SLIDE_FIG / "y07_lbr_mechanism.png", [
        Word("**Bộ tinh chỉnh:** dời biên đầu, biên cuối", 19),
        Word("**Bộ chấm lại:** giữ hay bỏ từng hộp", 19),
        Word("**Học trên** dự đoán ngoài mẫu của hệ cơ sở", 19),
        Word("Ebbers 2024: luật cố định · Schmid 2026: học trong mô hình", 16, MUTED),
    ], fig_w=7.0, caption="Minh họa dựng tay", gap=0.45)


def turning_point(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, "3.4 Bước ngoặt: kết quả ngoài mẫu",
                       "Chỉ LBR có khoảng tin cậy nằm hẳn bên phải 0", tags=("propose",))
    plain.figure_side(slide, SLIDE_FIG / "z14b_oof_lbr.png", [
        Num("0,2342 → 0,3332", "F1 ngoài mẫu: hệ cơ sở → LBR chính", GREEN, 30),
        Num("+0,0990", "khoảng tin cậy [+0,0761; +0,1200]", GREEN),
        Num("0,4641", "trần nếu sửa biên hoàn hảo; LBR đi được 43%", NAVY, 30),
    ], fig_w=7.5, gap=0.5)


SLIDES = [models, diagnosis, mechanism, turning_point]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["SLIDES", "TEXT_SLIDES"]

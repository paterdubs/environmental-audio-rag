"""Bộ hội đồng v6, phần 3 (slide 6–11): điểm mới LBR, kể theo đúng quá trình nhóm làm.

Đổi mô hình không vượt hệ cơ sở (3.1), phân rã lỗi tìm ra chỗ hỏng ở biên hộp (3.2), bốn bước của
LBR trên một bản ghi thật (3.3), hai ví dụ sửa biên và chấm lại (3.4, 3.5; hình `figures_v6_lbr`
trên dự đoán ngoài mẫu của hệ cơ sở), và kết quả ngoài mẫu là bước ngoặt (3.6). Hai biểu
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
# Hai bản ghi chọn để minh họa (LBR tăng nhiều sự kiện khớp), không phải bản ghi đại diện.
EXAMPLE_S0156 = "Bản ghi S-0156 (chuông), dự đoán ngoài mẫu; ví dụ chọn để minh họa"
EXAMPLE_S0443 = "Bản ghi S-0443 (xưởng), dự đoán ngoài mẫu; ví dụ chọn để minh họa"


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


def steps(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, "3.3 LBR: bốn bước trên một bản ghi",
                       "Học sau mô hình, không huấn luyện lại SED", tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "y11_lbr_steps.png", caption=EXAMPLE_S0156,
                     max_fig_h=4.4)


def refine(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, "3.4 Ví dụ: sửa biên",
                       "Hộp của hệ cơ sở mở sớm; bộ tinh chỉnh dời biên vào trong dung sai",
                       tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "y12_lbr_refine.png", caption=EXAMPLE_S0443,
                     max_fig_h=4.4)


def rescore(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, "3.5 Ví dụ: chấm lại hộp",
                       "Hộp hệ cơ sở bỏ vì điểm dưới ngưỡng; bộ chấm lại giữ lại",
                       tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "y13_lbr_rescore.png", caption=EXAMPLE_S0156,
                     max_fig_h=4.4)


def turning_point(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, "3.6 Bước ngoặt: kết quả ngoài mẫu",
                       "Chỉ LBR có khoảng tin cậy nằm hẳn bên phải 0", tags=("propose",))
    plain.figure_side(slide, SLIDE_FIG / "z14b_oof_lbr.png", [
        Num("0,2342 → 0,3332", "F1 ngoài mẫu: hệ cơ sở → LBR chính", GREEN, 30),
        Num("+0,0990", "khoảng tin cậy [+0,0761; +0,1200]", GREEN),
        Num("0,4641", "trần nếu sửa biên hoàn hảo; LBR đi được 43%", NAVY, 30),
    ], fig_w=7.5, gap=0.5)


SLIDES = [models, diagnosis, steps, refine, rescore, turning_point]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["SLIDES", "TEXT_SLIDES"]

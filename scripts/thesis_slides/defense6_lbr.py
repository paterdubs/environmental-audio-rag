"""Bộ hội đồng v6, phần 3 (slide 5–8): điểm mới LBR, kể theo đúng quá trình nhóm làm.

Đổi mô hình không vượt hệ cơ sở (3.1), phân rã lỗi tìm ra nguyên nhân ở biên hộp (3.2), ý tưởng
LBR bằng một sơ đồ trước/sau dễ hiểu (3.3, `figures_v6_simple`), và kết quả ngoài mẫu là bước
ngoặt (3.4), ghi mức tăng tương đối (`derived`). Sau góp ý 21/12 (bớt khối lượng, nhấn mức cải
thiện), hai ví dụ chi tiết trên bản ghi thật (S-0443 sửa biên, S-0156 chấm lại) chuyển xuống phụ
lục (`refine`, `rescore` ở đây, gọi từ `defense6_appendix`). Số chép từ bản v3
(`report/KHOA_LUAN_v3.docx`, mục 4.5 và 6.2).
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import iuh_theme, plain, ui
from scripts.thesis_slides.plain import GREEN, MUTED, NAVY, RED, Num, Word

SLIDE_FIG = ui.SLIDE_FIG
SECTION = 3
IDEA_TITLE = "3.3 Ý tưởng LBR"
# Hai bản ghi chọn để minh họa (LBR tăng nhiều sự kiện khớp), không phải bản ghi đại diện.
EXAMPLE_S0156 = "Bản ghi S-0156 (chuông), dự đoán ngoài mẫu; ví dụ chọn để minh họa"
EXAMPLE_S0443 = "Bản ghi S-0443 (xưởng), dự đoán ngoài mẫu; ví dụ chọn để minh họa"


def models(deck: Deck) -> None:
    slide = iuh_theme.page(deck, SECTION, "3.1 Thử đổi mô hình",
                           "Thay, tổ hợp hay tăng cường mô hình đều quanh mức cũ")
    plain.figure_side(slide, SLIDE_FIG / "z14a_oof_models.png", [
        Num("−0,0290 … +0,0002", "hiệu so với hệ cơ sở, 564 bản ghi ngoài mẫu", NAVY, 30),
        Word("Không hướng nào có khoảng tin cậy nằm hẳn trên 0", 19, MUTED),
    ], fig_w=7.6, gap=0.6)


def diagnosis(deck: Deck) -> None:
    slide = iuh_theme.page(deck, SECTION, "3.2 Tìm nguyên nhân",
                           "Mô hình đã nghe thấy, nhưng hộp sự kiện bị loại hoặc lệch biên",
                           tags=("found",))
    plain.figure_row(slide, SLIDE_FIG / "z15_fn_breakdown.png", [
        Num("592 / 3.294", "sự kiện khớp đúng"),
        Num("789", "bị bỏ dù xác suất ≥ 0,9", RED),
        Num("−1,5 s", "lớp dài: hộp mở sớm", RED),
    ], caption="Sự kiện bị hệ cơ sở bỏ sót, dự đoán ngoài mẫu", max_fig_h=3.1)


def idea(deck: Deck) -> None:
    slide = iuh_theme.page(deck, SECTION, IDEA_TITLE,
                           "Học sau mô hình: sửa biên và chấm lại hộp, không huấn luyện lại SED",
                           tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "y18_lbr_idea.png", caption="Sơ đồ minh họa",
                     max_fig_h=4.3)


def turning_point(deck: Deck) -> None:
    slide = iuh_theme.page(deck, SECTION, "3.4 Kết quả ngoài mẫu",
                           "Chỉ LBR vượt hệ cơ sở với khoảng tin cậy không chứa 0",
                           tags=("propose",))
    plain.figure_side(slide, SLIDE_FIG / "z14b_oof_lbr.png", [
        Num("+42%", "F1 ngoài mẫu: 0,2342 → 0,3332", GREEN, 54),
        Num("+0,0990", "khoảng tin cậy [+0,0761; +0,1200]", GREEN, 30),
    ], fig_w=7.3, gap=0.6)


def refine(deck: Deck) -> None:
    """Phụ lục: một ví dụ sửa biên trên bản ghi thật."""
    slide = iuh_theme.appendix_page(deck, "Ví dụ sửa biên: S-0443",
                                    "Hộp của hệ cơ sở mở sớm; bộ tinh chỉnh dời biên vào dung sai",
                                    tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "y12_lbr_refine.png", caption=EXAMPLE_S0443,
                     max_fig_h=4.4)


def rescore(deck: Deck) -> None:
    """Phụ lục: một ví dụ chấm lại hộp trên bản ghi thật."""
    slide = iuh_theme.appendix_page(deck, "Ví dụ chấm lại: S-0156",
                                    "Hộp hệ cơ sở bỏ vì điểm dưới ngưỡng; bộ chấm lại giữ lại",
                                    tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "y13_lbr_rescore.png", caption=EXAMPLE_S0156,
                     max_fig_h=4.4)


SLIDES = [models, diagnosis, idea, turning_point]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["IDEA_TITLE", "SLIDES", "TEXT_SLIDES", "refine", "rescore"]

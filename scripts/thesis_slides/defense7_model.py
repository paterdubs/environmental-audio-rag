"""Bộ hội đồng v7, phần 3 · Mô hình đề xuất (3.1–3.3).

Kiến trúc tổng quan dùng đúng Hình 1.2 của báo cáo v3 (`report/gon3_figures/o01v2_system_overview`,
người dùng 21/12: "lấy trong KHOA_LUAN_v3"), đặt cao hết vùng dưới tiêu đề để chữ trong hình còn đọc
được; cột bên phải gọi tên bốn vùng của hình. Sau đó là chỗ hỏng nhóm tìm ra ở hệ cơ sở (biên hộp)
và LBR bằng một slide bốn bước trên bản ghi thật. Ví dụ sửa biên, chấm lại và cái giá của LBR nằm
ở phụ lục. Số chép từ báo cáo v3 (mục 4.5, 6.4).
"""

from __future__ import annotations

from pptx.util import Inches

from scripts.midterm_slides import kit
from scripts.thesis_slides import kltn_theme, plain, ui
from scripts.thesis_slides.defense6_lbr import EXAMPLE_S0156
from scripts.thesis_slides.kltn_theme import KltnDeck
from scripts.thesis_slides.plain import GREEN, MUTED, RED, Num, Word

SLIDE_FIG = ui.SLIDE_FIG
SECTION = 3
OVERVIEW = kit.ROOT / "report" / "gon3_figures" / "o01v2_system_overview.png"
ARCH_TITLE = "3.1 Kiến trúc tổng quan"
FOUND_TITLE = "3.2 Chỗ hỏng của hệ cơ sở"
STEPS_TITLE = "3.3 LBR: tinh chỉnh biên và chấm lại hộp"
# Hình gần vuông: đặt từ dưới đường kẻ tiêu đề tới trên chân trang.
ARCH_TOP, ARCH_BOTTOM = 1.18, 6.98


def architecture(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, SECTION, ARCH_TITLE)
    pic_w, pic_h = plain.fit(OVERVIEW, plain.WIDTH, ARCH_BOTTOM - ARCH_TOP)
    picture = slide.shapes.add_picture(str(OVERVIEW), Inches(plain.LEFT), Inches(ARCH_TOP),
                                       Inches(pic_w), Inches(pic_h))
    picture.name = "Overview"
    col_x = plain.LEFT + pic_w + 0.5
    blocks = [
        Word("**N1–N7 · huấn luyện:** học, chọn tham số, đánh giá một lần", 19),
        Word("**1 · Phát hiện:** tệp tải lên → dòng thời gian", 19),
        Word("**2 · Sinh mô tả:** mô tả theo mẫu, kiểm G1–G3", 19),
        Word("**3 · Hỏi đáp:** ba khâu R, A, G trên kho sự kiện", 19),
        Word("**Viền đậm:** LBR, phần nhóm đề xuất", 19, GREEN),
        Word("Hình 1.2 của báo cáo, sinh từ mã nguồn và cấu hình", 14, MUTED),
    ]
    col_w = plain.RIGHT - col_x
    height = plain.blocks_height(blocks, col_w, 0.4)
    plain.column(slide, col_x, ARCH_TOP + (pic_h - height) / 2, col_w, blocks, gap=0.4)


def bottleneck(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, SECTION, FOUND_TITLE,
                            "Mô hình đã nghe thấy, nhưng hộp sự kiện bị loại hoặc lệch biên",
                            tags=("found",))
    plain.figure_row(slide, SLIDE_FIG / "z15_fn_breakdown.png", [
        Num("592 / 3.294", "sự kiện khớp đúng"),
        Num("789", "bị bỏ dù xác suất ≥ 0,9", RED),
        Num("−1,5 s", "lớp dài: hộp mở sớm", RED),
    ], caption="Sự kiện bị hệ cơ sở bỏ sót, dự đoán ngoài mẫu", max_fig_h=3.1)


def steps(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, SECTION, STEPS_TITLE,
                            "Hai mô hình cây nhỏ học sau mô hình SED, không huấn luyện lại SED",
                            tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "y11_lbr_steps.png", [
        Word("**Bộ tinh chỉnh:** dời biên đầu, biên cuối", 18),
        Word("**Bộ chấm lại:** giữ hay bỏ từng hộp", 18),
        Word("**Học chéo lồng nhau:** nhãn không lọt vào bước đo", 18, MUTED),
    ], caption=EXAMPLE_S0156, max_fig_h=3.3)


SLIDES = [architecture, bottleneck, steps]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["ARCH_TITLE", "FOUND_TITLE", "OVERVIEW", "SLIDES", "STEPS_TITLE", "TEXT_SLIDES"]

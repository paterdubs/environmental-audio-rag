"""Bộ hội đồng v7, phần 3 · Mô hình đề xuất (3.1–3.5).

Kiến trúc ba bước (hình luồng của bộ v6), chỗ hỏng nhóm tìm ra ở hệ cơ sở (biên hộp), LBR bằng hai
slide (ý tưởng trước/sau, rồi bốn bước trên một bản ghi thật), và cách sinh mô tả, trả lời bám sát
sự kiện (ba luật G1–G3, ảnh ứng dụng, lấy từ bộ v5). Kết quả của LBR nằm ở phần 4. Số chép từ báo
cáo v3 (mục 4.5, 6.2); lời đọc ở kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v7.md`.
"""

from __future__ import annotations

from scripts.thesis_slides import kltn_theme, plain, ui
from scripts.thesis_slides.defense6_lbr import EXAMPLE_S0156
from scripts.thesis_slides.kltn_theme import KltnDeck
from scripts.thesis_slides.plain import MUTED, RED, Num, Word

SLIDE_FIG = ui.SLIDE_FIG
SECTION = 3
FOUND_TITLE = "3.2 Chỗ hỏng của hệ cơ sở"
IDEA_TITLE = "3.3 LBR: ý tưởng"
STEPS_TITLE = "3.4 LBR: bốn bước"


def architecture(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, SECTION, "3.1 Kiến trúc đề xuất",
                            "Mô tả và hỏi đáp chỉ dựa trên dòng thời gian bước phát hiện tạo ra")
    plain.figure_row(slide, SLIDE_FIG / "y10_flow.png", [
        Word("**Phát hiện:** năm mô hình Frame-MobileNet, cSEBB đặt hộp", 18),
        Word("**LBR:** sửa biên và chấm lại hộp, sau mô hình", 18),
        Word("**Mô tả, hỏi đáp:** chỉ dùng dòng thời gian", 18),
    ], caption="Sơ đồ dựng tay", max_fig_h=2.8, gap=0.55)


def bottleneck(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, SECTION, FOUND_TITLE,
                            "Mô hình đã nghe thấy, nhưng hộp sự kiện bị loại hoặc lệch biên",
                            tags=("found",))
    plain.figure_row(slide, SLIDE_FIG / "z15_fn_breakdown.png", [
        Num("592 / 3.294", "sự kiện khớp đúng"),
        Num("789", "bị bỏ dù xác suất ≥ 0,9", RED),
        Num("−1,5 s", "lớp dài: hộp mở sớm", RED),
    ], caption="Sự kiện bị hệ cơ sở bỏ sót, dự đoán ngoài mẫu", max_fig_h=3.1)


def idea(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, SECTION, IDEA_TITLE,
                            "Học sau mô hình: sửa biên và chấm lại hộp, không huấn luyện lại SED",
                            tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "y18_lbr_idea.png", caption="Sơ đồ minh họa",
                     max_fig_h=4.3)


def steps(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, SECTION, STEPS_TITLE,
                            "Hai mô hình cây nhỏ, học trên dự đoán ngoài mẫu của hệ cơ sở",
                            tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "y11_lbr_steps.png", [
        Word("**Bộ tinh chỉnh:** dời biên đầu, biên cuối", 18),
        Word("**Bộ chấm lại:** giữ hay bỏ từng hộp", 18),
        Word("**Học chéo lồng nhau:** nhãn không lọt vào bước đo", 18, MUTED),
    ], caption=EXAMPLE_S0156, max_fig_h=3.3)


def captioning(deck: KltnDeck) -> None:
    slide = kltn_theme.page(deck, SECTION, "3.5 Sinh mô tả và trả lời",
                            "Bộ sinh chỉ thấy danh sách sự kiện; máy kiểm được từng câu",
                            tags=("extend",))
    plain.figure_side(slide, ui.SHOTS / "02-timeline.png", [
        Word("**G1** chỉ nhắc lớp có trong danh sách", 21),
        Word("**G2** mỗi lần nhắc có sự kiện làm bằng chứng", 21),
        Word("**G3** không nguyên nhân, ý định, mức nguy hiểm", 21),
        Word("Câu trả lời: lọc SQL, xếp BGE-M3, kèm giây để nghe lại", 18, MUTED),
    ], fig_w=5.4, caption="Mô tả trong ứng dụng, mỗi lớp một dòng", right=True, gap=0.5)


SLIDES = [architecture, bottleneck, idea, steps, captioning]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["FOUND_TITLE", "IDEA_TITLE", "SLIDES", "STEPS_TITLE", "TEXT_SLIDES"]

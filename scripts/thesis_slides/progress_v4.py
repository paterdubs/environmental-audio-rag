# ruff: noqa: E501  (chuỗi tiếng Việt dài trên slide, ngắt dòng không có lợi)
"""Bộ slide GVHD bản v4: nội dung như v3, viết dễ hiểu hơn và đồng bộ với kịch bản đọc.

Khác v3:

- Thuật ngữ đi theo cặp Việt–Anh ở lần đầu trên mỗi slide; có slide "Thuật ngữ" đọc từ
  `scripts.thesis_slides.glossary` (cùng nguồn với bảng đầu kịch bản).
- Tiêu đề là câu khẳng định dễ hiểu, nhãn dưới mỗi số ghi rõ số đó đo cái gì.
- Bỏ các hình quá dày cho buổi này (dòng thời gian lần chạy, Hình 4.2, 4.4, 6.16, 6.17); thay
  Hình 6.2 và 6.11 bằng biểu đồ PowerPoint dựng từ số trong bản gọn.
- Ghi chú người nói không viết trong mã: `apply_notes` đọc từng mục "## Slide N" của kịch bản
  `report/slide/kich_ban_doc_tien_do_v4.md`, nên slide và lời đọc chỉ có một nguồn lời.

Mọi số chép từ bản gọn; `check_numbers` đối chiếu chữ, ghi chú và nhãn biểu đồ, `check_sync`
kiểm số trên slide có trong lời đọc của đúng slide đó và thuật ngữ có đủ cặp Việt–Anh.
"""

from __future__ import annotations

import re
from pathlib import Path

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import glossary, mid, ui
from scripts.thesis_slides.mid import (
    BAR_GRAY,
    BLUE,
    GREEN,
    MUTED,
    NAVY,
    RED,
    WHITE,
    YELLOW,
    Series,
)
from scripts.thesis_slides.progress import FOOTER, INFO, SECTIONS, oof_grid

TOTAL = 20
SCRIPT = kit.ROOT / "report" / "slide" / "kich_ban_doc_tien_do_v4.md"
GON, SLIDE_FIG, SHOTS = ui.GON, ui.SLIDE_FIG, ui.SHOTS
L, W = mid.LEFT, mid.WIDTH
SYSTEMS = ["Hệ cơ sở", "LBR chính", "LBR ứng dụng"]
SYSTEM_COLORS = [BAR_GRAY, BLUE, GREEN]
STORES = ["Hệ mốc", "Hệ cơ sở", "LBR chính", "LBR ứng dụng"]

AGENDA_TITLE = "Nội dung và bốn kết quả chính"
GLOSSARY_TITLE = "Thuật ngữ dùng trong buổi báo cáo"
TIMELINE_TITLE = "Tám tuần sau giữa kỳ đã làm gì"
LIMITS_TITLE = "Giới hạn · Việc còn lại · Xin ý kiến"

# Giới hạn chữ của bộ v4 (check_style): nới so với v3 vì có thêm tên tiếng Anh trong ngoặc; slide
# thuật ngữ là bảng tra nên được dày hơn.
WORDS_FRAME = 26
WORDS_SLIDE = 125
WORD_OVERRIDES = ((GLOSSARY_TITLE, 260),)


def cover(deck: Deck) -> None:
    ui.cover(deck, INFO, "(ghi chú lấy từ kịch bản đọc)")


def agenda(deck: Deck) -> None:
    slide = mid.page(deck, 1, AGENDA_TITLE)
    mid.card(slide, L, 1.42, 5.65, 5.45)
    mid.heading(slide, L + 0.3, 1.55, 5.0, "Năm phần")
    mid.numbered(slide, [
        "**Giữa kỳ → nay:** còn vấn đề gì, đã làm gì",
        "**Phát hiện sự kiện (SED):** chọn hệ, LBR",
        "**Mô tả và truy hồi:** vai trò của độ phủ",
        "**Ứng dụng và báo cáo:** giao diện, bản gọn",
        "**Tổng kết:** giới hạn, xin ý kiến thầy",
    ], L + 0.3, 2.2, 5.1, step=0.92)
    mid.stat_cards(slide, [
        ("0,164 → 0,297", "F1 theo sự kiện (event-based F1), tập kiểm tra", BLUE),
        ("0,8203", "độ phủ sự kiện (event coverage) của LBR ứng dụng", GREEN),
        ("0,415 → 0,670", "nDCG@10 (điểm xếp hạng 10 kết quả đầu), truy hồi kết hợp", BLUE),
        ("65 → 95", "số câu hỏi có câu trả lời, trên 97 câu", GREEN),
    ], 6.35, 1.42, 6.48, 4.3, cols=2, value_size=30)
    mid.message(slide, "Luận điểm mới: mô tả và câu trả lời tốt lên khi độ phủ tăng", x=6.35,
                w=6.48, y=5.9, h=0.97)


def glossary_slide(deck: Deck) -> None:
    slide = mid.page(deck, 1, GLOSSARY_TITLE)
    terms = glossary.SLIDE_TERMS
    half = (len(terms) + 1) // 2
    width = (W - 0.25) / 2
    for column, chunk in enumerate((terms[:half], terms[half:])):
        rows = [[t.vi, t.en, t.short or t.meaning] for t in chunk]
        mid.table(slide, ["Tiếng Việt", "Tiếng Anh", "Nghĩa"], rows,
                  L + column * (width + 0.25), 1.42, width,
                  widths=[1.75, 1.75, width - 3.5], row_h=0.62)
    mid.keylines(slide, L, 6.45, W, [
        "**Bảng đầy đủ** và định nghĩa chi tiết nằm ở đầu kịch bản đọc"], size=15, color=MUTED)


def midterm(deck: Deck) -> None:
    slide = mid.page(deck, 1, "Giữa kỳ: hệ thống còn ba vấn đề")
    width, gap = 3.97, 0.21
    cols = [L + i * (width + gap) for i in range(3)]
    heads = ["1. F1 còn thấp", "2. Bỏ sót nhiều âm", "3. Thêm bộ lọc lại kém đi"]
    for x, head in zip(cols, heads, strict=True):
        mid.card(slide, x, 1.42, width, 3.0)
        mid.heading(slide, x + 0.22, 1.5, width - 0.4, head, color=RED, size=18)
    mid.stat(slide, cols[0] + 0.22, 2.05, width - 0.4, "0,164",
             "F1 micro của hệ mốc, tập kiểm tra · macro 0,121", color=RED, value_size=54,
             label_h=0.9)
    mid.bars(slide, cols[1] + 0.15, 1.95, width - 0.3, 2.42, ["số hộp dự đoán", "số âm thật"],
             [Series("", [295, 740], ["295", "740"], [RED, BAR_GRAY])], gap=45)
    mid.bars(slide, cols[2] + 0.15, 1.95, width - 0.3, 2.42, ["kết hợp (hybrid)", "chỉ ngữ nghĩa (vector-only)"],
             [Series("", [0.415, 0.526], ["0,415", "0,526"], [RED, BAR_GRAY])], gap=45)
    mid.keylines(slide, L, 4.58, 6.0, [
        "**DataSEC:** tiền huấn luyện (pretraining) thêm không giúp SED"], color=MUTED, size=15)
    mid.keylines(slide, L + 6.33, 4.58, 6.0, [
        "**Chọn hệ trên tập phát triển (dev):** thứ hạng không giữ được, ρ = 0,62"],
        color=MUTED, size=15)
    kit.text(slide, L, 5.55, 6.0, 0.45, "Tên gọi trong báo cáo cuối (mã cũ → tên mới)",
             size=16, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    mid.chips(slide, ["f2 → hệ mốc (hệ giữa kỳ)", "B0 → hệ cơ sở (5 mô hình)",
                      "V2 → LBR chính", "V3 → LBR ứng dụng"],
              L, 6.1, W, 0.62, fills=[MUTED, NAVY, BLUE, GREEN], size=15)


TIMELINE = [
    ("08–14/10", "Chọn hệ mới", "dự đoán ngoài mẫu (out-of-fold)"),
    ("14/10", "Khóa hệ cơ sở", "F1 micro 0,1806"),
    ("08/11", "Thử 4 hướng", "không hướng nào hơn"),
    ("09–10/11", "Làm LBR", "F1 micro 0,2965"),
    ("11/11", "Tra lại tài liệu", "bỏ chữ “lần đầu”"),
    ("23–24/11", "Rà soát độc lập", "thêm chế độ truy hồi bổ sung"),
    ("27/11–03/12", "Viết bản gọn", "134 trang"),
]


def timeline(deck: Deck) -> None:
    slide = mid.page(deck, 1, TIMELINE_TITLE)
    step = W / len(TIMELINE)
    ui.line(slide, L + 0.3, 1.66, mid.RIGHT - 0.3, 1.66, color=BAR_GRAY, width=3)
    for index, (date, head, sub) in enumerate(TIMELINE):
        left = L + index * step
        color = GREEN if head == "Làm LBR" else NAVY
        mid.chip(slide, left + 0.05, 1.45, step - 0.1, 0.42, date, fill=color, size=14)
        kit.text(slide, left + 0.02, 1.98, step - 0.04, 0.4, head, size=16, bold=True,
                 color=color, align=PP_ALIGN.CENTER)
        kit.text(slide, left + 0.02, 2.48, step - 0.04, 0.95, sub, size=14, color=MUTED,
                 align=PP_ALIGN.CENTER)
    mid.heading(slide, L, 3.6, W, "Cách giữ cho số đo trung thực")
    mid.stat_cards(slide, [
        ("218", "lần chạy, mỗi lần lưu cấu hình và phiên bản mã (manifest)", NAVY),
        ("42", "lượt đo SED trên tập kiểm tra (test set), đều ghi sổ", NAVY),
        ("1 lần", "mỗi cấu hình đã khóa đo trên tập kiểm tra", GREEN),
    ], L, 4.15, W, 1.55, value_size=30)
    mid.keylines(slide, L, 5.95, W, [
        "**Tập kiểm tra:** chỉ để chấm điểm cuối; chọn và chỉnh hệ làm trên dữ liệu khác"],
        size=16, color=BLUE)


def selection(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Cách chọn hệ mới: chấm trên 564 bản ghi mô hình chưa học")
    mid.card(slide, L, 1.42, 3.95, 5.45)
    mid.heading(slide, L + 0.22, 1.52, 3.6, "Kiểm chứng chéo 5 phần", size=17)
    kit.text(slide, L + 0.22, 1.92, 3.6, 0.35, "(5-fold cross-validation)", size=14,
             color=MUTED)
    oof_grid(slide, L + 0.2, 2.3, 3.55, 3.0)
    kit.box(slide, L + 0.25, 5.45, 0.3, 0.3, fill=BLUE, line=None)
    kit.text(slide, L + 0.65, 5.37, 3.2, 0.45, "phần mô hình chưa học", size=15, color=MUTED,
             anchor=MSO_ANCHOR.MIDDLE)
    mid.keylines(slide, L + 0.22, 5.92, 3.6, [
        "**Dự đoán ngoài mẫu (out-of-fold):** mỗi bản ghi một lần"], size=15, color=BLUE)
    mid.fig(slide, GON / "c02_oof_candidates.png", 4.65, 1.42, 8.18, 3.9,
            "Chấm: hiệu so với hệ cơ sở · vạch: khoảng tin cậy 95% (95% CI)")
    mid.stat_cards(slide, [
        ("0,2342", "F1 micro ngoài mẫu của hệ cơ sở", NAVY),
        ("7 cách", "cải tiến mô hình: không cách nào hơn hệ cơ sở", MUTED),
        ("+0,0990", "LBR chính hơn hệ cơ sở, khoảng tin cậy không chứa 0", BLUE),
    ], 4.65, 5.47, 8.18, 1.4, value_size=26)


JOURNEY = [
    ("SED v1", 0.0941, MUTED), ("SED v2", 0.1476, MUTED), ("Hệ mốc", 0.1643, NAVY),
    ("Hệ cơ sở", 0.1806, NAVY), ("+ LBR chính", 0.2965, BLUE),
]


def journey(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Năm thế hệ SED (phát hiện sự kiện âm thanh)")
    mid.card(slide, L, 1.42, 7.3, 4.35)
    mid.bars(slide, L + 0.1, 1.48, 7.1, 4.25, [name for name, _, _ in JOURNEY],
             [Series("F1 micro", [v for _, v, _ in JOURNEY],
                     [mid.comma(v, 4) for _, v, _ in JOURNEY], [c for _, _, c in JOURNEY])],
             title="F1 micro trên tập kiểm tra", gap=50)
    x, w = 8.05, 4.78
    mid.heading(slide, x, 1.42, w, "Mỗi thế hệ sửa một nguyên nhân")
    mid.keylines(slide, x, 1.95, w, [
        "**SED v1:** CNN14 nén thời gian 64 lần, biên quá thô",
        "**SED v2:** nén 8 lần, thêm BiGRU (mạng hồi quy) và tăng cường dữ liệu (data augmentation)",
        "**Hệ mốc:** Frame-MobileNet tiền huấn luyện (pretraining) + cSEBB (ghép biên)",
        "**Hệ cơ sở:** 5 mô hình, cửa sổ chồng nhau",
        "**LBR:** sửa biên sau mô hình",
    ], size=15, gap=0.1, colors=[MUTED, MUTED, NAVY, NAVY, BLUE])
    kit.text(slide, L, 5.85, W, 0.38, "Thử thêm, không hơn hệ cơ sở:", size=15, bold=True,
             color=RED, anchor=MSO_ANCHOR.MIDDLE)
    mid.chips(slide, ["BEATs đóng băng (frozen)", "Chưng cất tri thức (knowledge distillation)",
                      "Cửa sổ 20 giây", "Tăng cường âm lượng, dải tần"],
              L, 6.27, W, 0.62, fills=[RED] * 4, size=14)


def diagnosis(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Chẩn đoán: mô hình nghe thấy, bước ghép hộp làm mất")
    mid.fig(slide, GON / "r05_fn_breakdown.png", L, 1.42, W, 3.55,
            "Hình 4.3 · 2.702 âm thật bị bỏ sót, chia theo loại lỗi, trên 564 bản ghi ngoài mẫu")
    mid.stat_cards(slide, [
        ("592 / 3.294", "âm thật được tìm đúng theo chuẩn event-based F1", RED),
        ("789 (53%)", "âm không có hộp nào dù mô hình cho xác suất ≥ 0,9", GREEN),
        ("−1,5 s", "âm kéo dài (tàu hỏa, máy bay): hộp mở sớm", BLUE),
        ("0,4641", "F1 nếu biên được sửa đúng trong ±1 s (đang 0,2342)", NAVY),
    ], L, 5.12, W, 1.25, value_size=28)
    mid.keylines(slide, L, 6.5, W, [
        "**Kết luận:** lỗi nằm sau mô hình → học cách sửa hộp, không huấn luyện lại"],
        size=15, color=BLUE)


def lbr(deck: Deck) -> None:
    slide = mid.page(deck, 2, "LBR: học cách dời biên và chấm lại từng hộp")
    mid.fig(slide, SLIDE_FIG / "x07_lbr_mechanism.png", L, 1.42, 6.85, 5.45,
            "Minh họa dựng tay, không phải dữ liệu")
    x, w = 7.6, 5.23
    end = mid.keylines(slide, x, 1.42, w, [
        "**LBR (Learned Boundary Refinement):** tinh chỉnh biên học được, chạy sau mô hình",
        "**Hai bộ học nhỏ:** cây tăng cường gradient (gradient boosting)",
        "**Đầu vào mỗi hộp:** điểm, độ dài, loại âm, xác suất quanh biên",
        "**Học chéo lồng nhau (nested cross-fitting):** không chấm bản ghi đã học",
        "**Ghi trước (pre-registration):** chốt cấu hình rồi mới mở tập kiểm tra",
    ], size=15, gap=0.1)
    mid.chip(slide, x, end + 0.12, w, 0.62, "LBR chính: ngưỡng cho F1 cao nhất", fill=BLUE,
             size=15)
    mid.chip(slide, x, end + 0.84, w, 0.62, "LBR ứng dụng: ngưỡng cho độ phủ cao nhất",
             fill=GREEN, size=15)


def ci_line(slide, x, y, w, *, low, high, point, top=0.16) -> None:
    """Trục số 0 → `top` với khoảng tin cậy và điểm ước lượng (vẽ bằng hình, không phải ảnh)."""
    scale = w / top
    ui.line(slide, x, y, x + w, y, color=BAR_GRAY, width=1.5)
    # Chỉ ghi số 0 dưới trục: điều cần đọc là khoảng có chạm 0 hay không; vạch phụ không ghi số
    # để không thêm số không có trong báo cáo.
    for tick in (0.0, 0.05, 0.10, 0.15):
        tx = x + tick * scale
        ui.line(slide, tx, y - 0.08, tx, y + 0.08, color=MUTED, width=1.5 if tick else 3)
    kit.text(slide, x - 0.4, y + 0.12, 0.8, 0.35, "0", size=14, bold=True, color=MUTED,
             align=PP_ALIGN.CENTER)
    ui.line(slide, x + low * scale, y - 0.3, x + high * scale, y - 0.3, color=BLUE, width=5)
    kit.badge(slide, x + point * scale - 0.13, y - 0.43, "", size=0.26, fill=NAVY, oval=True)


def lbr_test(deck: Deck) -> None:
    slide = mid.page(deck, 2, "LBR chính trên tập kiểm tra: F1 tăng rõ")
    mid.card(slide, L, 1.42, 5.6, 3.95)
    mid.bars(slide, L + 0.1, 1.5, 5.4, 3.8, ["Micro", "Macro"], [
        mid.series("Hệ cơ sở", [0.1806, 0.1366], 4, [BAR_GRAY]),
        mid.series("LBR chính", [0.2965, 0.2356], 4, [BLUE]),
    ], title="F1 theo sự kiện (event-based F1), 139 bản ghi", legend=True, gap=70)
    x, w = 6.3, 6.53
    mid.card(slide, x, 1.42, w, 3.95)
    mid.heading(slide, x + 0.3, 1.55, w - 0.6, "Hiệu F1 micro: LBR chính − hệ cơ sở", size=17)
    kit.text(slide, x + 0.3, 2.05, w - 0.6, 0.8, "+0,1159", size=40, bold=True, color=BLUE)
    kit.text(slide, x + 0.3, 2.85, w - 0.6, 0.45,
             "khoảng tin cậy 95% (95% CI): +0,0741 đến +0,1593", size=15, color=MUTED)
    ci_line(slide, x + 0.6, 4.25, w - 1.2, low=0.0741, high=0.1593, point=0.1159)
    kit.text(slide, x + 0.3, 4.75, w - 0.6, 0.45, "Cả khoảng nằm bên phải 0: cải thiện đáng tin",
             size=15, bold=True, color=GREEN)
    mid.stat_cards(slide, [
        ("+0,0990 → +0,1159", "ngoài mẫu → tập kiểm tra: cùng hướng, không quá khớp", GREEN),
        ("15 / 2 / 3", "số loại âm F1 tăng / giảm / vẫn bằng 0", NAVY),
        ("0,1892 → 0,3120", "F1 trên 19 loại âm hợp bối cảnh đô thị Việt Nam", BLUE),
    ], L, 5.52, W, 1.35, value_size=26)


def tradeoff(deck: Deck) -> None:
    slide = mid.page(deck, 2, "LBR chính: biên chuẩn hơn, nhưng không tìm thêm âm")
    mid.fig(slide, SLIDE_FIG / "x06_s0009_systems_slide.png", L, 1.42, W, 3.75,
            "Một bản ghi thật của tập phát triển: mỗi hàng là một hệ, mỗi vạch màu là một âm")
    mid.stat_cards(slide, [
        ("0,5351", "độ phủ sự kiện (event coverage) · hệ cơ sở", NAVY),
        ("0,5108", "độ phủ sự kiện · LBR chính", RED),
        ("0,8203", "độ phủ sự kiện · LBR ứng dụng", GREEN),
        ("0,7260 → 0,5965", "F1 theo đoạn 1 giây (segment-based F1) · LBR chính", RED),
    ], L, 5.32, W, 1.2, value_size=28)
    mid.keylines(slide, L, 6.62, W, [
        "**Độ phủ sự kiện:** bao nhiêu phần trăm âm thật được tìm ra, không đòi biên khớp chặt"],
        size=15, color=RED)


def calibration(deck: Deck) -> None:
    slide = mid.page(deck, 2, "F1 khoảng 0,30 là cao hay thấp?")
    mid.fig(slide, GON / "c03_calibration.png", L, 1.42, 7.3, 3.75,
            "Đường đứt: mức hai lần gán nhãn cùng một bản ghi khớp nhau")
    x, w = 8.05, 4.78
    mid.stat_cards(slide, [
        ("51%", "LBR chính so với mức đồng thuận 0,5785 (dung sai 0,2 s, collar)", RED),
        ("98%", "hệ cơ sở, F1 theo đoạn 1 giây (segment-based F1), so với mức 0,7425", GREEN),
    ], x, 1.42, w, 3.75, cols=1, value_size=36)
    mid.heading(slide, L, 5.35, 6.0, "Kết quả đã công bố, chỉ để hình dung độ khó")
    mid.keylines(slide, L, 5.88, 6.0, ["**DCASE 2016 nhiệm vụ 3:** F1 0,015 đến 0,081"], size=15,
                 color=MUTED)
    mid.keylines(slide, L, 6.42, 6.0, ["**DESED, DCASE 2023:** PSDS-1 hệ cơ sở 0,327"], size=15,
                 color=MUTED)
    mid.message(slide, "Nhận ra âm trong từng giây: gần mức đồng thuận; đặt biên đúng: còn khó",
                x=6.75, w=6.08, y=5.88, h=0.98, color=BLUE)


# Số trên tập kiểm tra, chép từ Bảng 6.6 và Bảng 6.11 của báo cáo bản gọn (mục 6.3, 6.5).
CHAIN_PANELS = [
    ("F1 theo sự kiện", [0.1806, 0.2965, 0.2287], 4),
    ("Độ phủ sự kiện", [0.5351, 0.5108, 0.8203], 4),
    ("nDCG@10 kết hợp", [0.383, 0.404, 0.670], 3),
    ("Câu có trả lời /97", [58, 62, 95], 0),
]


def thesis_claim(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Độ phủ sự kiện quyết định chất lượng mô tả và truy hồi")
    for index, (name, color) in enumerate(zip(SYSTEMS, [MUTED, BLUE, GREEN], strict=True)):
        mid.chip(slide, L + index * 2.35, 1.42, 2.2, 0.42, name, fill=color, size=15)
    kit.text(slide, L + 7.2, 1.42, W - 7.2, 0.42, "tiếng Anh: event-based F1 · event coverage", size=15,
             color=MUTED, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    gap = 0.16
    width = (W - gap * 3) / 4
    for index, (name, values, digits) in enumerate(CHAIN_PANELS):
        x = L + index * (width + gap)
        mid.card(slide, x, 1.98, width, 2.75, fill=mid.CARD if index == 0 else ui.GREEN_FILL)
        mid.bars(slide, x + 0.05, 2.02, width - 0.1, 2.68, SYSTEMS,
                 [mid.series(name, values, digits, SYSTEM_COLORS)], title=name, gap=40,
                 show_categories=False, headroom=1.32)
    mid.chain(slide, ["SED bỏ sót một âm", "Mô tả không nhắc âm đó", "Truy hồi không tìm ra"],
              L, 4.92, W, 0.55, size=16, fills=[RED, NAVY, NAVY])
    third = (W - 2 * 0.45) / 3
    for index, text in enumerate([
            "âm đó không có trong danh sách sự kiện",
            "bộ sinh chỉ được nhắc âm có trong danh sách",
            "bộ lọc chỉ trả bản ghi có âm thỏa điều kiện"]):
        kit.text(slide, L + index * (third + 0.45), 5.55, third, 0.55, text, size=15,
                 color=MUTED, align=PP_ALIGN.CENTER)
    mid.message(slide, "Muốn mô tả và câu trả lời đúng hơn: tăng độ phủ, không chỉ tăng F1",
                color=GREEN)


# Mô tả theo mẫu so với nhãn gốc, tập phát triển (bảng RQ2 ba tầng của bản gọn, mục 6.4).
CAPTION_VS_GT = [
    ("Bỏ sót", [0.373, 0.342, 0.415, 0.107], RED),
    ("Ảo giác", [0.011, 0.019, 0.022, 0.178], BAR_GRAY),
]


def captions(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Mô tả (caption): không bịa âm, nhưng vẫn bỏ sót")
    mid.card(slide, L, 1.42, 6.45, 4.55)
    mid.bars(slide, L + 0.1, 1.48, 6.25, 4.45, STORES,
             [mid.series(name, values, 3, [color]) for name, values, color in CAPTION_VS_GT],
             title="Mô tả theo mẫu so với nhãn gốc (ground truth)", legend=True, gap=60,
             label_size=14, title_size=16)
    x, w = 7.2, 5.63
    mid.stat_cards(slide, [
        ("0", "ảo giác (hallucination) so với danh sách dự đoán", GREEN),
        ("0,342–0,415", "bỏ sót (omission) so với nhãn gốc, 3 hệ đầu", RED),
    ], x, 1.42, w, 1.4, value_size=30)
    mid.keylines(slide, x, 3.0, w, [
        "**Ràng buộc (constrained decoding):** suy diễn bối cảnh từ 0,259–0,403 về 0",
        "**LBR ứng dụng:** bỏ sót còn 0,107, ảo giác lên 0,178",
        "**Mô tả gom theo loại âm:** 400 → 119 ký tự",
        "**Nhãn “độ tin cậy thấp”:** đúng 17/98, câu thường đúng 202/228",
    ], size=15, colors=[GREEN, GREEN, BLUE, BLUE])
    mid.message(slide, "Lỗi còn lại của mô tả chủ yếu do SED bỏ sót, không do bộ sinh", color=RED,
                y=6.15, h=0.72)


def retrieval(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Truy hồi: bộ lọc loại mất bản ghi vì SED bỏ sót")
    mid.card(slide, L, 1.42, 6.5, 3.95)
    mid.bars(slide, L + 0.1, 1.48, 6.3, 3.85, STORES, [
        mid.series("Chỉ ngữ nghĩa (vector-only)", [0.526, 0.458, 0.491, 0.630], 3, [BAR_GRAY]),
        mid.series("Kết hợp (hybrid)", [0.415, 0.383, 0.404, 0.670], 3, [BLUE]),
    ], title="nDCG@10, tập kiểm tra", legend=True, gap=60, label_size=14)
    mid.fig(slide, GON / "c09_retrieval_failures.png", 7.2, 1.42, 5.63, 3.95,
            "705 cặp (câu hỏi, bản ghi đúng): xám = bị bộ lọc loại")
    mid.stat_cards(slide, [
        ("349 / 705", "cặp đúng bị bộ lọc loại · hệ cơ sở", RED),
        ("127", "cặp đúng bị loại · LBR ứng dụng", GREEN),
        ("32/97", "câu hỏi không có kết quả nào · hệ mốc, kết hợp", RED),
        ("4–12 câu", "đổi kết quả do bộ phân tích câu hỏi (query parser)", MUTED),
    ], L, 5.52, W, 1.35, value_size=26)


def backfill(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Chế độ bổ sung (backfill): lọc trước, rồi bù kết quả gần nghĩa")
    mid.fig(slide, SLIDE_FIG / "x09_backfill_slots.png", L, 1.42, 6.6, 3.45,
            "Minh họa: 10 ô kết quả của một câu hỏi")
    x, w = 7.3, 5.53
    mid.keylines(slide, x, 1.42, w, [
        "**Chỉ lọc (filter-only):** chỉ trả bản ghi thỏa điều kiện",
        "**Chỉ ngữ nghĩa (vector-only):** xếp theo độ gần nghĩa",
        "**Kết hợp (hybrid):** lọc trước, rồi xếp theo nghĩa",
        "**Bổ sung:** như kết hợp, rồi lấp ô trống bằng kết quả gần nghĩa",
    ], size=15, gap=0.1, colors=[MUTED, MUTED, BLUE, GREEN])
    mid.stat_cards(slide, [
        ("+0,041…+0,097", "nDCG@10 hơn chỉ ngữ nghĩa, ở cả 4 kho", GREEN),
        ("+0,057…+0,160", "hơn kết hợp; mọi khoảng tin cậy đều dương", GREEN),
        ("29–57%", "kết quả thỏa bộ lọc; phần còn lại chỉ gần nghĩa", RED),
    ], L, 5.0, W, 1.3, value_size=28)
    mid.keylines(slide, L, 6.42, W, [
        "**Giao diện:** tách riêng phần gần khớp; câu trả lời chỉ khẳng định trên phần thỏa lọc"],
        size=15, color=BLUE)


def application(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Ứng dụng web: thiết kế lại, chạy được trên CPU")
    mid.fig(slide, SHOTS / "01-overview.png", L, 1.42, 6.75, 5.45,
            "Dòng thời gian theo 5 họ âm, mô tả, bảng sự kiện")
    x, w = 7.4, 5.43
    mid.fig(slide, SHOTS / "04-rag-evidence.png", x, 1.42, w, 3.45,
            "Câu trả lời: bấm mốc thời gian là nghe đoạn đó")
    for index, (value, label, color) in enumerate([
            ("3,89 s", "phân tích một bản ghi (trung vị)", NAVY),
            ("0,22 s", "trả lời một truy vấn", NAVY),
            ("691 / 692", "sự kiện trùng hệ đã đo (GPU)", GREEN)]):
        cell = (w - 2 * 0.14) / 3
        left = x + index * (cell + 0.14)
        mid.card(slide, left, 5.0, cell, 1.87)
        mid.stat(slide, left + 0.12, 5.05, cell - 0.2, value, label, color=color,
                 value_size=24 if "/" in value else 28, label_h=0.95)


def report_changes(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Báo cáo: dùng bản gọn làm bản chính")
    mid.fig(slide, GON / "o01_system_overview.png", L, 1.42, 7.2, 5.45,
            "Hình 1.1 · tổng quan hệ thống, vẽ lại")
    x, w = 7.95, 4.88
    mid.stat_cards(slide, [("134", "trang", NAVY), ("14", "biểu đồ mới", NAVY)],
                   x, 1.42, w, 1.2, value_size=30)
    mid.keylines(slide, x, 2.85, w, [
        "**Luận điểm:** viết lại quanh độ phủ sự kiện (event coverage)",
        "**Thuật ngữ:** mỗi khái niệm một tên tiếng Việt",
        "**Tài liệu liên quan (related work):** bỏ mọi khẳng định “lần đầu”",
        "**QCVN 26:2025 (quy chuẩn tiếng ồn):** hệ chỉ sàng lọc nguồn âm, không đo mức ồn",
    ], size=15, gap=0.16, colors=[NAVY, NAVY, NAVY, GREEN])


COMPARE = [
    ("F1 micro", [0.164, 0.297], ["0,164", "0,297"]),
    ("Số hộp dự đoán /740", [295, 668], ["295", "668"]),
    ("nDCG@10 kết hợp", [0.415, 0.670], ["0,415", "0,670"]),
    ("Câu có trả lời /97", [65, 95], ["65", "95"]),
]
GOALS = [
    ("Dữ liệu", "Đạt"), ("Phân loại", "Đạt"), ("SED", "Một phần"), ("DataSEC", "Âm tính"),
    ("Mô tả", "Đạt"), ("Truy hồi", "Một phần"), ("Ứng dụng", "Có giới hạn"),
]
GOAL_FILL = {"Đạt": GREEN, "Một phần": YELLOW, "Âm tính": BLUE, "Có giới hạn": MUTED}


def compare(deck: Deck) -> None:
    slide = mid.page(deck, 5, "Giữa kỳ → hiện tại")
    gap = 0.16
    width = (W - gap * 3) / 4
    for index, (name, values, labels) in enumerate(COMPARE):
        x = L + index * (width + gap)
        mid.card(slide, x, 1.42, width, 2.85)
        mid.bars(slide, x + 0.05, 1.47, width - 0.1, 2.75, ["Giữa kỳ", "Hiện tại"],
                 [Series(name, values, labels, [BAR_GRAY, BLUE])], title=name, gap=45,
                 headroom=1.32, label_size=18)
    kit.text(slide, L, 4.3, W, 0.38,
             "Hiện tại: F1 là LBR chính; ba biểu đồ còn lại là LBR ứng dụng", size=14,
             italic=True, color=MUTED)
    mid.heading(slide, L, 4.72, 6.0, "Bảy mục tiêu")
    width = (W - 0.12 * 6) / 7
    for index, (goal, level) in enumerate(GOALS):
        x = L + index * (width + 0.12)
        fill = GOAL_FILL[level]
        mid.chip(slide, x, 5.2, width, 0.52, goal, fill=fill,
                 color=NAVY if fill == YELLOW else WHITE, size=15)
        kit.text(slide, x, 5.76, width, 0.4, level, size=15, bold=True, color=MUTED,
                 align=PP_ALIGN.CENTER)
    mid.keylines(slide, L, 6.3, W, [
        "**Phải nói thẳng:** PSDS-2 giảm khi thêm LBR (0,745 → 0,612); DataSEC không giúp SED"],
        size=15, color=RED)


def limits(deck: Deck) -> None:
    slide = mid.page(deck, 5, LIMITS_TITLE)
    gap = 0.2
    width = (W - 2 * gap) / 3
    blocks = [
        ("Giới hạn", RED, [
            "**LBR:** F1 theo đoạn (segment-based F1) và PSDS-2 giảm",
            "**Hệ cơ sở ≈ hệ mốc:** khoảng tin cậy chứa 0",
            "**Tập kiểm tra nhỏ:** 139 bản ghi",
            "**Chưa có** bản ghi thu ở Việt Nam",
            "**Bộ phân tích câu hỏi (query parser):** đúng hoàn toàn 0,855",
        ]),
        ("Việc còn lại", NAVY, [
            "**Nhật ký** tuần 5–7 và tuần 9",
            "**Lời cảm ơn:** nơi, ngày, chữ ký",
            "**Khai báo dùng AI** đúng thực tế",
            "**Không** huấn luyện lại, không mở thêm tập kiểm tra",
        ]),
        ("Xin ý kiến thầy", BLUE, [
            "**Cách nêu** kết quả chính trước hội đồng",
            "**Mức chi tiết** của khai báo dùng AI",
            "**Thời lượng** và số slide buổi bảo vệ",
        ]),
    ]
    for index, (head, color, items) in enumerate(blocks):
        x = L + index * (width + gap)
        mid.card(slide, x, 1.42, width, 5.45)
        mid.heading(slide, x + 0.25, 1.58, width - 0.5, head, color=color, size=20)
        mid.keylines(slide, x + 0.25, 2.3, width - 0.45, items, color=color, size=17, gap=0.2)


SLIDES = [cover, agenda, glossary_slide, midterm, timeline, selection, journey, diagnosis, lbr,
          lbr_test, tradeoff, calibration, thesis_claim, captions, retrieval, backfill,
          application, report_changes, compare, limits]

# Slide chính không có hình hay biểu đồ, có chủ ý.
TEXT_SLIDES = frozenset({AGENDA_TITLE, GLOSSARY_TITLE, TIMELINE_TITLE, LIMITS_TITLE})

SLIDE_HEADING = re.compile(r"^## Slide (\d+) · ", re.MULTILINE)
MARKUP = re.compile(r"\*\*|(?<!\w)\*(?!\s)|(?<!\s)\*(?!\w)")
# Khung "Để hiểu" (khối Pandoc có kiểu riêng): ghi chú để học, không đọc khi trình bày. Nó không
# vào ghi chú PowerPoint và không tính là lời đọc khi đối chiếu số với slide.
STUDY_STYLE = "Study Note"
STUDY_NOTE = re.compile(r'^::: \{custom-style="' + STUDY_STYLE + r'"\}\n.*?^:::\n?',
                        re.MULTILINE | re.DOTALL)


def _raw_sections(path: Path) -> dict[int, str]:
    text = path.read_text(encoding="utf-8")
    marks = list(SLIDE_HEADING.finditer(text))
    sections: dict[int, str] = {}
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(text)
        body = text[mark.end():end]
        body = body.split("\n", 1)[1] if "\n" in body else ""
        sections[int(mark.group(1))] = body.split("\n---")[0].split("\n## ")[0].strip()
    return sections


def script_sections(path: Path = SCRIPT) -> dict[int, str]:
    """Từng mục "## Slide N · …" của kịch bản (thân mục, không gồm tiêu đề và khung "Để hiểu")."""
    return {number: STUDY_NOTE.sub("", body).strip()
            for number, body in _raw_sections(path).items()}


def study_notes(path: Path = SCRIPT) -> dict[int, str]:
    """Khung "Để hiểu" của từng mục slide (chuỗi rỗng nếu mục không có)."""
    return {number: "\n".join(match.group() for match in STUDY_NOTE.finditer(body)).strip()
            for number, body in _raw_sections(path).items()}


def plain(markdown: str) -> str:
    """Bỏ ký hiệu Markdown để đặt vào ghi chú người nói."""
    lines = []
    for line in markdown.splitlines():
        line = line.strip()
        if line.startswith(">"):
            line = line.lstrip("> ").strip()
        if line.startswith("- "):
            line = "• " + line[2:]
        lines.append(MARKUP.sub("", line))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def apply_notes(pres, path: Path = SCRIPT) -> None:
    """Ghi chú người nói của slide N = mục "Slide N" của kịch bản đọc."""
    sections = script_sections(path)
    slides = list(pres.slides)
    if sorted(sections) != list(range(1, len(slides) + 1)):
        raise ValueError(f"Kịch bản có mục cho slide {sorted(sections)}, bộ slide có {len(slides)}")
    for number, slide in enumerate(slides, start=1):
        kit.notes(slide, plain(sections[number]))


def build_slides(deck: Deck) -> None:
    for make in SLIDES:
        make(deck)
    apply_notes(deck.pres)


__all__ = ["CAPTION_VS_GT", "CHAIN_PANELS", "COMPARE", "FOOTER", "GOALS", "GOAL_FILL", "JOURNEY",
           "SCRIPT", "SECTIONS", "STORES", "SYSTEMS", "SYSTEM_COLORS", "TEXT_SLIDES", "TOTAL",
           "WORDS_FRAME", "WORDS_SLIDE", "WORD_OVERRIDES", "apply_notes", "build_slides",
           "plain", "script_sections", "study_notes"]

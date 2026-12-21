"""Bộ hội đồng v5, phần 8: đóng góp và kết luận (slide 22–26).

Thầy dặn hai ý: tách rõ cái nhóm tự làm, cái phát triển từ ý người khác và cái dùng nguyên; và đặt
cạnh tài liệu của người khác để không bị hỏi "sao dùng cái này mà không dùng cái khác". Phần này
làm đúng ba bước người dùng yêu cầu: sơ đồ bốn mức đóng góp (8.1), so với công trình gần nhất
(8.2), rồi nhấn phần thật sự của nhóm (8.3). Mức và cách nói theo bảng sáu đóng góp ở Chương 1 và
văn liệu ở Chương 2 của bản gọn: Đóng góp 1–4 là "áp dụng và mở rộng", LBR là phần nhóm đề xuất.
Lời đọc ở kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v5.md`.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import mid, plain, ui
from scripts.thesis_slides.plain import GREEN, INK, LEFT, MUTED, NAVY, RED, RIGHT, WHITE, Num, Word

SLIDE_FIG = ui.SLIDE_FIG
SECTION = 8
COMPARE_TITLE = "8.2 So với nghiên cứu gần nhất"
KEY_TITLE = "8.3 Đóng góp chính của nhóm"
CONCLUSION_TITLE = "8.4 Kết luận"
# Slide so sánh có tên tác giả và năm cho từng dòng (thầy dặn phải có tài liệu tham khảo), nên
# được dày hơn giới hạn chung của bộ v5.
WORD_OVERRIDES = ((COMPARE_TITLE, 105),)
ADVISORS = ("TS. Huỳnh Công Bằng", "TS. Nguyễn Minh Hạnh")

# (hướng, người khác đã làm (mỗi công trình một dòng), nhóm em thêm); tên và năm theo danh mục tài
# liệu của bản gọn, cách tả theo Chương 2.
COMPARISON = [
    ("Biên sự kiện", ["**Ebbers 2024:** luật cố định", "**Schmid 2026:** học trong mô hình"],
     "Học sau mô hình, không huấn luyện lại"),
    ("Ảo giác mô tả", ["**ECHO 2024, TAC 2026:** đo sau khi sinh"],
     "Chặn lúc sinh; kiểm thời gian, thứ tự"),
    ("Kiểm trùng", ["**Weck & Serra 2023:** trong một bộ", "**Wijngaard 2025:** nhiều bộ"],
     "DataSEC–DataSED, nghe lại 35 cặp"),
    ("RAG sự kiện", ["**LA-RAG 2026:** lọc cửa sổ thời gian"], "Quan hệ giữa hai sự kiện"),
    ("DataSED", ["**Fredianelli 2025:** chưa có mô hình cơ sở"], "Số SED có khoảng tin cậy"),
]


def contribution_map(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, "8.1 Dùng lại, phát triển thêm và đề xuất",
                       "Mô hình, thư viện là của người khác; phần của nhóm là các ô có màu")
    contribution_map_body(slide)


def contribution_map_body(slide) -> None:
    plain.figure_row(slide, SLIDE_FIG / "y09_contribution_map.png", caption="Sơ đồ dựng tay",
                     max_fig_h=4.3)


def comparison(deck: Deck) -> None:
    """Bảng ba cột không khung: hướng, người khác đã làm (xám), nhóm em thêm (đậm màu).

    Mọi hàng cao bằng nhau (đủ cho hai công trình, mỗi công trình một dòng), chữ căn giữa hàng,
    để nhịp các hàng đều nhau."""
    slide = plain.page(deck, SECTION, COMPARE_TITLE)
    comparison_body(slide)


def comparison_body(slide) -> None:
    head_w, col_gap = 2.25, 0.35
    other_x = LEFT + 0.2 + head_w + col_gap
    other_w = 5.0
    ours_x = other_x + other_w + col_gap
    ours_w = plain.RIGHT - ours_x
    size, header_h = 17, 0.42
    height = 2 * plain._line_h(size) + 0.26
    y = plain.CONTENT_TOP + (plain.CONTENT_H - header_h - height * len(COMPARISON)) / 2
    kit.text(slide, other_x, y, other_w, header_h, "Đã có", size=15, bold=True, color=MUTED)
    kit.text(slide, ours_x, y, ours_w, header_h, "Nhóm em thêm", size=15, bold=True, color=NAVY)
    y += header_h
    middle = MSO_ANCHOR.MIDDLE
    for topic, other, ours in COMPARISON:
        kit.box(slide, LEFT + 0.2, y, plain.RIGHT - LEFT - 0.2, 0.012, fill=kit.LINE, line=None)
        kit.text(slide, LEFT + 0.2, y, head_w, height, topic, size=18, bold=True, color=NAVY,
                 anchor=middle)
        kit.text(slide, other_x, y, other_w, height, other, size=size, color=MUTED, space=2,
                 anchor=middle)
        kit.text(slide, ours_x, y, ours_w, height, ours, size=size, color=INK, anchor=middle)
        y += height


def key_contributions(deck: Deck) -> None:
    """Hai cột: phần nhóm đề xuất (LBR) bên trái, ba điều nhóm tìm ra bên phải."""
    slide = plain.page(deck, SECTION, KEY_TITLE, "Phần thật sự của nhóm em")
    col_w, gap = 5.55, 0.42
    left_x = LEFT + 0.2
    right_x = RIGHT - col_w
    left = [
        Word(f"**■ {plain.LEVELS['propose'][0]}**", 16, GREEN),
        Num("0,1806 → 0,2965", "LBR: F1 theo sự kiện, tập kiểm tra", GREEN),
        Num("[+0,0741; +0,1593]", "khoảng tin cậy 95%, không chứa 0", NAVY, 26),
        Word("Sửa đúng chỗ hỏng, không huấn luyện lại SED", 18, MUTED),
    ]
    right = [
        Word(f"**■ {plain.LEVELS['found'][0]}**", 16, RED),
        Num("11", "đoạn DataSEC trùng DataSED, đã loại", RED, 32),
        Num("789", "sự kiện bị bỏ dù xác suất ≥ 0,9", RED, 32),
        Word("**Độ phủ** sự kiện, không phải F1, quyết định mô tả và truy hồi", 20),
    ]
    tallest = max(plain.blocks_height(left, col_w, gap), plain.blocks_height(right, col_w, gap))
    top = plain.CONTENT_TOP + (plain.CONTENT_H - tallest) / 2
    plain.column(slide, left_x, top, col_w, left, gap=gap)
    plain.column(slide, right_x, top, col_w, right, gap=gap)
    divider = (left_x + col_w + right_x) / 2
    kit.box(slide, divider, top, 0.012, tallest, fill=kit.LINE, line=None)


def conclusion(deck: Deck) -> None:
    slide = plain.page(deck, SECTION, CONCLUSION_TITLE,
                       "Ba câu hỏi nghiên cứu và một cải thiện rõ cho bước phát hiện")
    plain.text_rows(slide, [
        ("Câu hỏi 1", "DataSEC không tạo khác biệt đo được (−0,0029)"),
        ("Câu hỏi 2", "Ảo giác về 0; cái giá là bỏ sót"),
        ("Câu hỏi 3", "Bổ sung hơn chỉ ngữ nghĩa (+0,041…+0,097)"),
        ("SED", "LBR chính: 0,1806 → 0,2965"),
    ], head_w=2.2, size=22, gap=0.55,
        foot="Hạn chế: 139 bản ghi kiểm tra, chưa thử bản ghi thu tại Việt Nam")


def closing(deck: Deck) -> None:
    closing_slide(deck, "CẢM ƠN THẦY ĐÃ LẮNG NGHE",
                  "Mô tả và câu trả lời đúng đến đâu là do SED tìm ra bao nhiêu sự kiện.",
                  "Nhóm em rất mong nhận được câu hỏi và góp ý của thầy.")


def closing_slide(deck: Deck, thanks: str, headline: str, invite: str, *,
                  headline_pt: int = 34) -> None:
    """Slide cảm ơn nền tối: một câu tóm tắt lớn ở giữa, tên nhóm và GVHD phía dưới."""
    slide = deck.dark()
    plain.corner(slide, dark=True)
    kit.text(slide, 0.9, 1.9, 11.5, 0.45, thanks, size=18, bold=True, color=mid.YELLOW)
    kit.text(slide, 0.9, 2.5, 11.5, 1.7, headline, size=headline_pt, bold=True, color=WHITE)
    kit.box(slide, 0.9, 4.55, 11.5, 0.015, fill="3E5A80", line=None)
    kit.text(slide, 0.9, 4.75, 11.5, 0.45, invite, size=20, color="D6E2F0")
    kit.text(slide, 0.9, 6.3, 11.5, 0.4, "Phạm Hoàng Phát · Thân Trọng Tính  —  GVHD: "
             + ", ".join(ADVISORS), size=15, color="A9BCD3")


SLIDES = [contribution_map, comparison, key_contributions, conclusion, closing]
TEXT_SLIDES = frozenset({COMPARE_TITLE, KEY_TITLE, CONCLUSION_TITLE})

__all__ = ["ADVISORS", "SLIDES", "TEXT_SLIDES", "WORD_OVERRIDES"]

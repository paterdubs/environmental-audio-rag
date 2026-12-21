"""Bộ hội đồng v5: slide nội dung và phần 1–4 (bài toán, tổng quan hệ thống, cơ sở lý thuyết, dữ
liệu), slide 2–11.

Mỗi slide một hình lớn và vài từ khóa hoặc số, đặt theo lưới của `scripts.thesis_slides.plain`.
Số chép từ bản gọn; lời đọc ở kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v5.md`.
"""

from __future__ import annotations

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import plain, ui
from scripts.thesis_slides.defense5_end import ADVISORS
from scripts.thesis_slides.plain import BLUE, INK, LEFT, MUTED, NAVY, RED, Num, Word

GON, SLIDE_FIG, SHOTS = ui.GON, ui.SLIDE_FIG, ui.SHOTS
AGENDA_TITLE = "Nội dung"
QUESTIONS_TITLE = "1.2 Câu hỏi nghiên cứu"
# Bảy phần theo bố cục người dùng duyệt, thêm phần 8 đóng góp (15/12, thầy dặn tách rõ cái của
# nhóm), kèm các mục con (không ghi số mục để khỏi phải đọc số).
AGENDA = [
    ("Giới thiệu bài toán", "Bài toán · Câu hỏi nghiên cứu"),
    ("Tổng quan hệ thống", "Kiến trúc · Giao diện"),
    ("Cơ sở lý thuyết", "SED · Học chuyển giao · RAG"),
    ("Dữ liệu", "Hai bộ dữ liệu · Kiểm trùng"),
    ("Phương pháp", "Các phiên bản · Chỗ cần sửa · LBR"),
    ("Độ đo", "F1 theo sự kiện · Độ phủ · nDCG@10"),
    ("Kết quả", "Ba câu hỏi · LBR · Độ phủ"),
    ("Đóng góp và kết luận", "Của nhóm, dùng lại · So sánh"),
]
SKETCH = "Sơ đồ dựng tay"


def cover(deck: Deck) -> None:
    """Bìa template (ảnh nền, thẻ xám), chữ dựng lại: loại khóa luận, tên đề tài, hai cột người."""
    slide = deck.pres.slides[0]
    deck.count += 1
    for shape in list(slide.shapes):
        if shape.name not in {"Image 0", "Title card"}:
            shape._element.getparent().remove(shape._element)
    x, w = 0.9, 6.4
    kit.text(slide, x, 2.05, w, 0.34, "KHÓA LUẬN TỐT NGHIỆP · NGÀNH KHOA HỌC DỮ LIỆU", size=14,
             bold=True, color=BLUE)
    kit.text(slide, x, 2.5, w, 1.65, "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự "
             "kiện âm thanh môi trường dựa trên RAG", size=26, bold=True, color=NAVY)
    kit.text(slide, x, 4.2, w, 0.62, "Grounded Environmental Sound Event Detection, Captioning, "
             "and RAG-based Retrieval", size=14, italic=True, color=MUTED)
    kit.box(slide, x, 4.98, w, 0.015, fill=kit.LINE, line=None)
    people = [
        (x, 3.5, "Sinh viên thực hiện", [
            [kit.Run("Phạm Hoàng Phát", bold=True, color=NAVY), kit.Run("  22703861", color=MUTED)],
            [kit.Run("Thân Trọng Tính", bold=True, color=NAVY), kit.Run("  22665711", color=MUTED)],
        ]),
        (x + 3.75, w - 3.75, "Giảng viên hướng dẫn",
         [[kit.Run(name, bold=True, color=NAVY)] for name in ADVISORS]),
    ]
    for left, width, label, lines in people:
        kit.text(slide, left, 5.15, width, 0.32, label, size=14, color=MUTED)
        kit.text(slide, left, 5.5, width, 0.8, lines, size=16, space=2)
    kit.text(slide, x, 6.5, w, 0.32, "Lớp KHDL18A · TP. Hồ Chí Minh, tháng 12/2026", size=14,
             color=MUTED)


def agenda(deck: Deck) -> None:
    agenda_grid(deck, AGENDA, split=4)


def agenda_grid(deck: Deck, items: list[tuple[str, str]], *, split: int) -> None:
    """Hai cột (mục 1..split bên trái): số phần lớn, tên phần đậm, các mục con xám; cả lưới căn
    giữa theo chiều dọc. Bộ v5 tám phần chia 4 + 4, bộ v6 năm phần chia 3 + 2."""
    slide = plain.page(deck, 1, AGENDA_TITLE, chrome=False)
    col_w, num_w, gap = 5.75, 0.62, 0.42
    text_w = col_w - num_w

    def item_h(sub: str) -> float:
        return 0.5 + plain._lines(sub, text_w, 16) * plain._line_h(16)

    columns = [items[:split], items[split:]]
    heights = [sum(item_h(sub) for _, sub in col) + gap * (len(col) - 1) for col in columns]
    top = plain.CONTENT_TOP - 0.35 + (plain.CONTENT_H + 0.35 - max(heights)) / 2
    number = 1
    for index, col in enumerate(columns):
        x, y = LEFT + 0.2 + index * (col_w + 0.6), top
        for name, sub in col:
            kit.text(slide, x, y - 0.04, num_w, 0.55, str(number), size=30, bold=True, color=BLUE)
            kit.text(slide, x + num_w, y, text_w, 0.46, name, size=22, bold=True, color=INK)
            kit.text(slide, x + num_w, y + 0.5, text_w, item_h(sub) - 0.5, sub, size=16,
                     color=MUTED)
            y += item_h(sub) + gap
            number += 1


def problem(deck: Deck) -> None:
    slide = plain.page(deck, 1, "1.1 Bài toán",
                       "Từ một bản ghi dài: biết có âm gì, lúc nào, và hỏi lại được")
    plain.figure_side(slide, SLIDE_FIG / "x01_s0009_problem.png", [
        Word("**1.** Dòng thời gian sự kiện", 22),
        Word("**2.** Mô tả bám sát", 22),
        Word("**3.** Câu trả lời có bằng chứng", 22),
    ], fig_w=8.0, caption="Bản ghi S-0009: sóng âm, log-mel, nhãn gốc", gap=0.55)


def questions(deck: Deck) -> None:
    slide = plain.page(deck, 1, QUESTIONS_TITLE,
                       "Mỗi câu hỏi so với một đối chứng")
    plain.text_rows(slide, [
        ("1", "DataSEC có giúp SED hơn chỉ AudioSet?", "Nhánh C so với nhánh B"),
        ("2", "Ràng buộc giảm ảo giác của mô tả bao nhiêu?",
         "Bốn cách sinh, cùng danh sách sự kiện"),
        ("3", "Lọc + ngữ nghĩa có hơn từng phần?",
         "Chỉ lọc · chỉ ngữ nghĩa · kết hợp · bổ sung"),
    ], head_w=0.8, size=24, head_size=34, gap=0.4, sub_size=16,
        foot="Phạm vi: chỉ nói về nguồn âm, không suy ra tội phạm, khẩn cấp")


def overview(deck: Deck) -> None:
    slide = plain.page(deck, 2, "2.1 Kiến trúc hệ thống",
                       "Huấn luyện một lần rồi khóa; khi phục vụ có hai luồng: phân tích, hỏi đáp")
    overview_body(slide)


def overview_body(slide) -> None:
    plain.figure_row(slide, GON / "o01_system_overview.png", max_fig_h=5.45)


def interface(deck: Deck) -> None:
    slide = plain.page(deck, 2, "2.2 Giao diện ứng dụng",
                       "Chạy trên CPU; mỗi câu trả lời bấm vào là nghe lại được đoạn âm thanh")
    interface_body(slide)


def interface_body(slide) -> None:
    plain.figure_side(slide, SHOTS / "01-overview.png", [
        Num("3,89 s", "phân tích một bản ghi, CPU"),
        Num("0,072", "hệ số thời gian thực"),
        Num("0,221 s", "một truy vấn"),
    ], fig_w=8.4)


def theory_sed(deck: Deck) -> None:
    slide = plain.page(deck, 3, "3.1 Phát hiện sự kiện âm thanh (SED)",
                       "Từ sóng âm đến hộp sự kiện có giây bắt đầu và giây kết thúc",
                       tags=("reuse",))
    plain.figure_row(slide, SLIDE_FIG / "y01_sed_pipeline.png", [
        Word("**Nhãn mạnh:** biết lúc bắt đầu, kết thúc", 19),
        Word("**Nhãn yếu:** chỉ biết có lớp nào", 19),
        Word("**cSEBB:** đặt biên nơi xác suất đổi hướng", 19),
    ], caption="Minh họa dựng tay", max_fig_h=3.3)


def theory_transfer(deck: Deck) -> None:
    slide = plain.page(deck, 3, "3.2 Học chuyển giao",
                       "Học trước trên dữ liệu lớn, rồi chuyển sang bài toán có ít nhãn",
                       tags=("reuse",))
    plain.figure_side(slide, SLIDE_FIG / "y02_transfer.png", [
        Num("527 lớp", "AudioSet, hơn 5.000 giờ"),
        Word("PANNs CNN14 · BEATs", 20),
        Word("Frame-MobileNet", 20),
        Word("Rủi ro: hai bộ dữ liệu chung bản ghi gốc", 18, RED),
    ], fig_w=8.0, caption=SKETCH, gap=0.5)


def theory_language(deck: Deck) -> None:
    slide = plain.page(deck, 3, "3.3 RAG và giải mã có ràng buộc",
                       "Lọc cứng trước, xếp theo nghĩa sau; ngữ pháp chặn từ ngoài danh sách",
                       tags=("reuse", "extend"))
    plain.figure_row(slide, SLIDE_FIG / "y03_rag_grammar.png", [
        Word("**Ảo giác:** nhắc điều không có trong nguồn", 19),
        Word("**Lọc trước:** điều kiện cứng luôn đúng", 19),
        Word("**BGE-M3:** hỏi tiếng Việt và tiếng Anh", 19),
    ], caption=SKETCH, max_fig_h=3.3)


def datasets(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.1 Hai bộ dữ liệu: DataSEC và DataSED",
                       "Một bộ nhãn yếu để học thêm, một bộ nhãn mạnh để đo kết quả",
                       tags=("reuse",))
    datasets_body(slide)


def datasets_body(slide) -> None:
    plain.figure_side(slide, GON / "r01_data_profile.png", [
        Num("5.048", "đoạn DataSEC · 23,71 giờ · nhãn yếu"),
        Num("717", "bản ghi DataSED · 18,68 giờ · nhãn mạnh"),
    ], fig_w=8.4, caption="Số tệp DataSEC và số sự kiện DataSED theo lớp", gap=0.7)


def dedup(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.2 Kiểm trùng và chia tập",
                       "Kiểm trùng giữa hai bộ dữ liệu trước khi chia tập, để không rò dữ liệu",
                       tags=("extend", "found"))
    dedup_body(slide)


def dedup_body(slide) -> None:
    plain.figure_side(slide, SLIDE_FIG / "y08_duplicate_pair.png", [
        Num("1,000000", "độ giống trên 35 s", RED),
        Num("11", "đoạn DataSEC bị loại"),
        Num("438 · 137 · 142", "bản ghi huấn luyện · phát triển · kiểm tra"),
    ], fig_w=7.6, caption="Cùng một bản ghi ở hai bộ dữ liệu")


SLIDES = [cover, agenda, problem, questions, overview, interface, theory_sed, theory_transfer,
          theory_language, datasets, dedup]
TEXT_SLIDES = frozenset({AGENDA_TITLE, QUESTIONS_TITLE})

__all__ = ["SLIDES", "TEXT_SLIDES"]

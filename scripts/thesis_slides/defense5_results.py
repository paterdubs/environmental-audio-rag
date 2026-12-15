"""Bộ hội đồng v5, phần 5–7: phương pháp và quá trình cải thiện, độ đo, kết quả (slide 11–22).

Cùng kiểu `scripts.thesis_slides.plain`: một hình lớn, vài số hoặc từ khóa, nền trắng. Số chép từ
bản gọn; lời đọc ở kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v5.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import mid, plain, ui
from scripts.thesis_slides.big import BAR_GRAY
from scripts.thesis_slides.plain import BLUE, GREEN, LEFT, MUTED, NAVY, RED, TOP, WIDTH

GON, SLIDE_FIG, SHOTS = ui.GON, ui.SLIDE_FIG, ui.SHOTS
CONCLUSION_TITLE = "Kết luận"


def journey(deck: Deck) -> None:
    slide = plain.page(deck, 5, "Năm thế hệ SED: mỗi bước sửa một nguyên nhân")
    plain.figure(slide, GON / "r04_sed_journey.png", LEFT, TOP, 8.2, 5.35,
                 "F1 theo sự kiện trên tập kiểm tra qua các thế hệ")
    plain.words(slide, 9.05, TOP + 0.3, 3.8, [
        "**v1 → v2:** giữ độ phân giải thời gian",
        "**Hệ mốc:** Frame-MobileNet",
        "**Hệ cơ sở:** 5 mô hình, cửa sổ chồng",
        "**LBR:** sửa biên sau mô hình",
    ], size=19, gap=0.4)


def diagnosis(deck: Deck) -> None:
    slide = plain.page(deck, 5, "Tìm chỗ cần sửa: mô hình nghe thấy, hộp mất ở bước ghép")
    plain.figure(slide, GON / "r05_fn_breakdown.png", LEFT, TOP, WIDTH, 3.4,
                 "Phân rã 2.702 sự kiện bị bỏ sót, dự đoán ngoài mẫu")
    plain.numbers_row(slide, LEFT, TOP + 3.7, WIDTH, [
        ("592 / 3.294", "sự kiện khớp đúng"),
        ("789", "bị bỏ dù xác suất ≥ 0,9"),
        ("−1,5 s", "lớp dài: hộp mở sớm"),
    ], colors=[NAVY, RED, RED])


def lbr(deck: Deck) -> None:
    slide = plain.page(deck, 5, "Cách sửa: LBR dời biên rồi chấm lại từng hộp")
    plain.figure(slide, SLIDE_FIG / "y07_lbr_mechanism.png", LEFT, TOP, 7.2, 5.35,
                 "Minh họa dựng tay")
    y = plain.numbers(slide, 8.3, TOP + 0.1, 4.5, [
        ("0,2342 → 0,3332", "F1 ngoài mẫu: hệ cơ sở → LBR chính"),
        ("0,4641", "mức trần nếu sửa biên hoàn hảo"),
    ], colors=[GREEN, MUTED])
    plain.words(slide, 8.3, y + 0.1, 4.5, [
        "Hai cây tăng cường gradient",
        "Không huấn luyện lại SED",
    ], size=19, gap=0.15)


def captioning(deck: Deck) -> None:
    slide = plain.page(deck, 5, "Mô tả bám sát: ba luật kiểm được bằng máy")
    plain.words(slide, LEFT, TOP + 0.3, 6.4, [
        "**G1** chỉ nhắc lớp có trong danh sách",
        "**G2** mỗi lần nhắc có sự kiện làm bằng chứng",
        "**G3** không nguyên nhân, ý định, mức nguy hiểm",
    ], size=21, gap=0.45)
    plain.words(slide, LEFT, TOP + 3.6, 6.4, [
        "Bốn cách sinh: theo mẫu · tự do · ràng buộc · ràng buộc + phủ",
    ], size=18, color=MUTED)
    plain.figure(slide, SHOTS / "02-timeline.png", 7.2, TOP, 5.63, 5.35,
                 "Mô tả trong ứng dụng, mỗi lớp một dòng")


def metrics(deck: Deck) -> None:
    slide = plain.page(deck, 6, "Độ đo: F1 đòi biên khớp, độ phủ chỉ hỏi có phát hiện")
    plain.figure(slide, SLIDE_FIG / "x04_metric_concept.png", LEFT, TOP, WIDTH, 3.45,
                 "Ví dụ dựng tay: một sự kiện 2–8 s, bốn dự đoán")
    half = WIDTH / 2
    plain.words(slide, LEFT, TOP + 3.75, half - 0.4, [
        "**F1 theo sự kiện:** lệch đầu ≤ 0,2 s",
        "**Độ phủ:** dự đoán phủ ≥ 10% sự kiện",
    ], size=19, gap=0.15)
    plain.words(slide, LEFT + half, TOP + 3.75, half, [
        "**Mô tả:** ảo giác, bỏ sót · **Truy hồi:** nDCG@10",
        "**Khoảng tin cậy 95%:** bootstrap 1.000 lần",
    ], size=19, gap=0.15)


def rq1(deck: Deck) -> None:
    slide = plain.page(deck, 7, "Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được")
    plain.figure(slide, GON / "c12_rq1_seeds.png", LEFT, TOP + 0.2, 8.2, 4.4,
                 "F1 qua nhiều lần huấn luyện, tập kiểm tra")
    plain.numbers(slide, 8.9, TOP + 0.1, 3.95, [
        ("−0,0029", "C − B, khoảng tin cậy [−0,0254; 0,0199] chứa 0"),
        ("0,0360 → 0,0621", "A → B: tiền huấn luyện giúp rõ"),
    ], colors=[MUTED, GREEN], gap=0.55, value_size=30)


def lbr_test(deck: Deck) -> None:
    slide = plain.page(deck, 7, "LBR trên tập kiểm tra: F1 tăng, khoảng tin cậy không chứa 0")
    mid.bars(slide, LEFT, TOP, 7.6, 5.3, ["Micro", "Macro"], [
        mid.series("Hệ mốc", [0.1643, 0.1206], 4, [NAVY]),
        mid.series("Hệ cơ sở", [0.1806, 0.1366], 4, [BAR_GRAY]),
        mid.series("LBR chính", [0.2965, 0.2356], 4, [BLUE]),
    ], title="F1 theo sự kiện, 139 bản ghi", legend=True, gap=60, label_size=15)
    y = plain.number(slide, 8.6, TOP + 0.3, 4.2, "+0,1159", "LBR chính − hệ cơ sở (micro)",
                     color=GREEN) + 0.55
    plain.number(slide, 8.6, y, 4.2, "[+0,0741; +0,1593]", "khoảng tin cậy 95%, không chứa 0",
                 value_size=26)


def rq2(deck: Deck) -> None:
    slide = plain.page(deck, 7, "Câu hỏi 2: ràng buộc loại lỗi, cái giá là bỏ sót")
    plain.figure(slide, GON / "c13_rq2_errors.png", LEFT, TOP + 0.2, 8.2, 4.6,
                 "Lỗi theo cách sinh và hệ SED, tập kiểm tra")
    plain.numbers(slide, 9.1, TOP + 0.1, 3.7, [
        ("0,259–0,403", "suy diễn bối cảnh khi viết tự do; ràng buộc: 0"),
        ("0,081", "bỏ sót lớn nhất của ràng buộc"),
        ("0", "bỏ sót của ràng buộc + phủ"),
    ], colors=[GREEN, RED, GREEN], gap=0.3)


def rq3(deck: Deck) -> None:
    slide = plain.page(deck, 7, "Câu hỏi 3: chế độ bổ sung cao hơn hai chế độ gốc")
    plain.figure(slide, GON / "c10_backfill_paired.png", LEFT, TOP + 0.2, 8.2, 4.6,
                 "Hiệu nDCG@10 của chế độ bổ sung, bốn kho")
    plain.numbers(slide, 9.1, TOP + 0.1, 3.7, [
        ("+0,041…+0,097", "so với chỉ ngữ nghĩa"),
        ("349 / 705", "cặp liên quan bị bộ lọc loại"),
        ("29–57%", "kết quả bổ sung thỏa bộ lọc"),
    ], colors=[GREEN, RED, MUTED], gap=0.3)


def thesis(deck: Deck) -> None:
    slide = plain.page(deck, 7, "Luận điểm: mô tả và truy hồi đi theo độ phủ, không theo F1")
    plain.figure(slide, SLIDE_FIG / "x03_coverage_chain.png", LEFT, TOP + 0.1, WIDTH, 3.9)
    plain.words(slide, LEFT, TOP + 4.4, WIDTH, [
        "SED bỏ sót  →  mô tả bỏ sót  →  truy hồi bỏ sót",
    ], size=24, color=NAVY)


def conclusion(deck: Deck) -> None:
    slide = plain.page(deck, 7, CONCLUSION_TITLE)
    rows = [
        ("Câu hỏi 1", "DataSEC không tạo khác biệt đo được (−0,0029)"),
        ("Câu hỏi 2", "Ảo giác về 0; cái giá là bỏ sót"),
        ("Câu hỏi 3", "Bổ sung hơn chỉ ngữ nghĩa (+0,041…+0,097)"),
        ("SED", "LBR chính: 0,1806 → 0,2965"),
    ]
    for index, (head, text) in enumerate(rows):
        y = TOP + 0.3 + index * 0.95
        plain.words(slide, LEFT + 0.3, y, 2.4, [f"**{head}**"], size=22, color=NAVY)
        plain.words(slide, LEFT + 2.9, y, 9.5, [text], size=22)
    plain.words(slide, LEFT + 0.3, TOP + 4.4, 12.0, [
        "Hạn chế: 139 bản ghi kiểm tra, chưa thử bản ghi thu tại Việt Nam",
    ], size=18, color=MUTED)


def closing(deck: Deck) -> None:
    mid.closing(deck, "CẢM ƠN HỘI ĐỒNG ĐÃ LẮNG NGHE", [
        "Mô tả và câu trả lời đúng đến đâu là do SED phát hiện bao nhiêu sự kiện.",
    ], "Nhóm xin được nghe câu hỏi và góp ý của hội đồng.", "Cảm ơn.")


SLIDES = [journey, diagnosis, lbr, captioning, metrics, rq1, lbr_test, rq2, rq3, thesis,
          conclusion, closing]
TEXT_SLIDES = frozenset({CONCLUSION_TITLE})

__all__ = ["SLIDES", "TEXT_SLIDES"]

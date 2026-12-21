"""Bộ hội đồng v5, phần 5–7: phương pháp và quá trình cải thiện, độ đo, kết quả (slide 12–21).

Cùng lưới của `scripts.thesis_slides.plain`: một hình lớn, vài số hoặc từ khóa, nền trắng. Ba biểu
đồ kết quả (z10, z12, z13) là bản Arial của biểu đồ bản gọn (`figures_v5.report_charts_sans`). Số
chép từ bản gọn; lời đọc ở kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v5.md`. Nhãn mức đóng
góp (`tags`) theo sơ đồ slide 8.1 (`defense5_end`).
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import mid, plain, ui
from scripts.thesis_slides.big import BAR_GRAY
from scripts.thesis_slides.plain import BLUE, GREEN, LEFT, MUTED, NAVY, RED, Num, Word

GON, SLIDE_FIG, SHOTS = ui.GON, ui.SLIDE_FIG, ui.SHOTS
CHART_W, CHART_H = 7.4, 4.6


def journey(deck: Deck) -> None:
    slide = plain.page(deck, 5, "5.1 Quá trình cải thiện qua các phiên bản",
                       "Mỗi phiên bản sửa một nguyên nhân đã đo được, không dò tham số mù")
    journey_body(slide)


def journey_body(slide) -> None:
    plain.figure_side(slide, GON / "r04_sed_journey.png", [
        Word("**v1 → v2:** giữ độ phân giải thời gian"),
        Word("**Hệ mốc:** Frame-MobileNet"),
        Word("**Hệ cơ sở:** 5 mô hình, cửa sổ chồng"),
        Word("**LBR:** sửa biên sau mô hình"),
    ], fig_w=8.2, caption="F1 theo sự kiện trên tập kiểm tra qua các thế hệ", gap=0.4)


def diagnosis(deck: Deck) -> None:
    slide = plain.page(deck, 5, "5.2 Tìm chỗ cần cải thiện",
                       "Mô hình đã nghe thấy, nhưng hộp sự kiện bị loại ở bước ghép",
                       tags=("found",))
    plain.figure_row(slide, GON / "r05_fn_breakdown.png", [
        Num("592 / 3.294", "sự kiện khớp đúng"),
        Num("789", "bị bỏ dù xác suất ≥ 0,9", RED),
        Num("−1,5 s", "lớp dài: hộp mở sớm", RED),
    ], caption="Phân rã 2.702 sự kiện bị bỏ sót, dự đoán ngoài mẫu", max_fig_h=3.3)


def lbr(deck: Deck) -> None:
    slide = plain.page(deck, 5, "5.3 Phương pháp cải thiện: LBR",
                       "Sửa biên và chấm lại từng hộp sau mô hình, không huấn luyện lại SED",
                       tags=("propose",))
    plain.figure_side(slide, SLIDE_FIG / "y07_lbr_mechanism.png", [
        Num("0,2342 → 0,3332", "F1 ngoài mẫu: hệ cơ sở → LBR chính", GREEN, 32),
        Num("0,4641", "mức trần nếu sửa biên hoàn hảo"),
        Word("Hai cây tăng cường gradient · không huấn luyện lại SED", 18),
    ], fig_w=7.2, caption="Minh họa dựng tay", gap=0.5)


def captioning(deck: Deck) -> None:
    slide = plain.page(deck, 5, "5.4 Sinh mô tả bám sát sự kiện",
                       "Bộ sinh chỉ thấy danh sách sự kiện; máy kiểm được từng câu",
                       tags=("extend",))
    plain.figure_side(slide, SHOTS / "02-timeline.png", [
        Word("**G1** chỉ nhắc lớp có trong danh sách", 21),
        Word("**G2** mỗi lần nhắc có sự kiện làm bằng chứng", 21),
        Word("**G3** không nguyên nhân, ý định, mức nguy hiểm", 21),
        Word("Bốn cách sinh: theo mẫu · tự do · ràng buộc · ràng buộc + phủ", 18, MUTED),
    ], fig_w=5.4, caption="Mô tả trong ứng dụng, mỗi lớp một dòng", right=True, gap=0.5)


def metrics(deck: Deck) -> None:
    slide = plain.page(deck, 6, "6. Độ đo",
                       "Đúng vị trí và tìm thấy là hai chuyện khác nhau, nên đo cả hai")
    metrics_body(slide)


def metrics_body(slide) -> None:
    plain.figure_row(slide, SLIDE_FIG / "x04_metric_concept.png", [
        Word("**F1 theo sự kiện:** lệch đầu ≤ 0,2 s", 18),
        Word("**Độ phủ:** dự đoán phủ ≥ 10% sự kiện", 18),
        Word("**Mô tả:** ảo giác, bỏ sót · **Truy hồi:** nDCG@10", 18),
        Word("**So sánh:** khoảng tin cậy 95%, bootstrap 1.000 lần", 18),
    ], caption="Ví dụ dựng tay: một sự kiện 2–8 s, bốn dự đoán", max_fig_h=3.4)


def rq1(deck: Deck) -> None:
    slide = plain.page(deck, 7, "7.1 Câu hỏi 1: học thêm trên DataSEC",
                       "Chưa có bằng chứng DataSEC giúp; học trước trên AudioSet thì giúp rõ")
    rq1_body(slide)


def rq1_body(slide) -> None:
    plain.figure_side(slide, SLIDE_FIG / "z12_rq1_seeds.png", [
        Num("−0,0029", "C − B, khoảng tin cậy [−0,0254; 0,0199] chứa 0"),
        Num("0,0360 → 0,0621", "A → B: tiền huấn luyện giúp rõ", GREEN, 30),
    ], fig_w=8.2, caption="F1 qua nhiều lần huấn luyện, tập kiểm tra", gap=0.7)


def lbr_test(deck: Deck) -> None:
    slide = plain.page(deck, 7, "7.2 LBR trên tập kiểm tra",
                       "Cải thiện rõ nhất của đề tài: khoảng tin cậy không chứa 0",
                       tags=("propose",))
    lbr_test_body(slide)


def lbr_test_body(slide) -> None:
    top = plain.CONTENT_TOP + (plain.CONTENT_H - CHART_H) / 2
    mid.bars(slide, LEFT, top, CHART_W, CHART_H, ["Micro", "Macro"], [
        mid.series("Hệ mốc", [0.1643, 0.1206], 4, [NAVY]),
        mid.series("Hệ cơ sở", [0.1806, 0.1366], 4, [BAR_GRAY]),
        mid.series("LBR chính", [0.2965, 0.2356], 4, [BLUE]),
    ], title="F1 theo sự kiện, 139 bản ghi", legend=True, gap=60, label_size=15)
    blocks = [
        Num("+0,1159", "LBR chính − hệ cơ sở (micro)", GREEN),
        Num("[+0,0741; +0,1593]", "khoảng tin cậy 95%, không chứa 0", NAVY, 26),
    ]
    col_x = LEFT + CHART_W + plain.COLUMN_GAP
    col_w = plain.RIGHT - col_x
    col_h = plain.blocks_height(blocks, col_w, 0.7)
    plain.column(slide, col_x, top + (CHART_H - col_h) / 2, col_w, blocks, gap=0.7)


def rq2(deck: Deck) -> None:
    slide = plain.page(deck, 7, "7.3 Câu hỏi 2: mô tả có ràng buộc",
                       "Ràng buộc loại lỗi của bộ sinh; lỗi còn lại đến từ bước phát hiện",
                       tags=("extend",))
    rq2_body(slide)


def rq2_body(slide) -> None:
    plain.figure_side(slide, SLIDE_FIG / "z13_rq2_errors.png", [
        Num("0,259–0,403", "suy diễn bối cảnh khi viết tự do; ràng buộc: 0", RED),
        Num("0,081", "bỏ sót lớn nhất của ràng buộc"),
        Num("0", "bỏ sót của ràng buộc + phủ", GREEN),
    ], fig_w=8.2, caption="Lỗi theo cách sinh và hệ SED, tập kiểm tra")


def rq3(deck: Deck) -> None:
    slide = plain.page(deck, 7, "7.4 Câu hỏi 3: truy hồi kết hợp",
                       "Chế độ bổ sung lấp chỗ trống do bỏ sót, phần gần khớp để riêng",
                       tags=("extend",))
    rq3_body(slide)


def rq3_body(slide) -> None:
    plain.figure_side(slide, SLIDE_FIG / "z10_backfill_paired.png", [
        Num("+0,041…+0,097", "so với chỉ ngữ nghĩa", GREEN, 32),
        Num("349 / 705", "cặp liên quan bị bộ lọc loại", RED),
        Num("29–57%", "kết quả bổ sung thỏa bộ lọc"),
    ], fig_w=8.2, caption="Hiệu nDCG@10 của chế độ bổ sung, bốn kho")


def thesis(deck: Deck) -> None:
    slide = plain.page(deck, 7, "7.5 Nhận xét chung: vai trò của độ phủ",
                       "Độ phủ sự kiện, không phải F1, quyết định mô tả và truy hồi",
                       tags=("found",))
    thesis_body(slide)


def thesis_body(slide) -> None:
    plain.figure_row(slide, SLIDE_FIG / "x03_coverage_chain.png", [
        Word("SED bỏ sót  →  mô tả bỏ sót  →  truy hồi bỏ sót", 24, NAVY),
    ], max_fig_h=3.9, gap=0.6)


SLIDES = [journey, diagnosis, lbr, captioning, metrics, rq1, lbr_test, rq2, rq3, thesis]
TEXT_SLIDES: frozenset[str] = frozenset()

__all__ = ["SLIDES", "TEXT_SLIDES"]

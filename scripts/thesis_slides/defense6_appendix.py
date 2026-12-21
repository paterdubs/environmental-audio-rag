"""Bộ hội đồng v6: mười lăm slide phụ lục, không trình bày, mở khi hội đồng hỏi.

Bộ chính chỉ 13 slide nên những gì bộ v5 có mà v6 bỏ (kiến trúc chi tiết, dữ liệu, kiểm trùng, quá
trình cải thiện, biểu đồ từng câu hỏi, so với văn liệu) nằm ở đây, dùng lại nguyên thân slide v5.
Sau góp ý 21/12 (bớt khối lượng), các slide chi tiết của bộ chính cũng chuyển xuống đây: hai ví dụ
LBR trên bản ghi thật, độ đo, ba câu hỏi nghiên cứu, độ phủ sự kiện. Thứ tự: LBR trước (câu hỏi dễ
gặp nhất), rồi kết quả, rồi hệ thống và dữ liệu. Ghi chú người nói đọc từ các mục "## Phụ lục N" của
kịch bản v6.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import (
    defense5_end,
    defense5_intro,
    defense5_results,
    defense6_lbr,
    defense6_results,
    iuh_theme,
    plain,
    ui,
)
from scripts.thesis_slides.plain import GREEN, NAVY, RED, Num

GON3 = ui.GON.parent / "gon3_figures"
COST_TITLE = "Cái giá của LBR chính"
COMPARE_TITLE = "So với nghiên cứu gần nhất"
# Slide so sánh có tên tác giả và năm cho từng dòng, nên được dày như bộ v5.
WORD_OVERRIDES = ((COMPARE_TITLE, 105),)


def architecture(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Kiến trúc hệ thống",
                                "Huấn luyện một lần rồi khóa; khi phục vụ có hai luồng")
    defense5_intro.overview_body(slide)


def datasets(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Hai bộ dữ liệu: DataSEC và DataSED",
                                "Một bộ nhãn yếu để học thêm, một bộ nhãn mạnh để đo kết quả",
                                tags=("reuse",))
    defense5_intro.datasets_body(slide)


def dedup(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Kiểm trùng và chia tập",
                                "Kiểm trùng giữa hai bộ dữ liệu trước khi chia tập",
                                tags=("extend", "found"))
    defense5_intro.dedup_body(slide)


def lbr_example(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Ví dụ LBR: bản ghi S-0446",
                                "Một hộp thật ở tập phát triển, lớp workshop", tags=("propose",))
    plain.figure_row(slide, GON3 / "n10_lbr_example.png", [
        Num("0,92 s", "cSEBB mở hộp sớm hơn nhãn", NAVY, 30),
        Num("+0,81 s", "bộ tinh chỉnh dời biên đầu", GREEN, 30),
        Num("−0,11 s", "sai số còn lại, trong dung sai", GREEN, 30),
    ], max_fig_h=3.4)


def lbr_cost(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, COST_TITLE,
                                "Đặt biên khớp hơn nhưng không tìm thêm sự kiện thật",
                                tags=("propose",))
    plain.text_rows(slide, [
        ("Độ phủ", "0,5351 → 0,5108", "hệ cơ sở → LBR chính, tập kiểm tra"),
        ("F1 theo đoạn", "0,7260 → 0,5965"),
        ("PSDS", "PSDS-1: 0,3061 → 0,3512 · PSDS-2: 0,7452 → 0,6116",
         "cùng dải ngưỡng log"),
        ("Ứng dụng", "LBR ứng dụng đề ra sau khi xem kết quả ngoài mẫu",
         "nên chỉ là cấu hình cho ứng dụng, không thay số chính"),
    ], head_w=2.4, size=21, gap=0.4, sub_size=16)


def journey(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Quá trình cải thiện qua các phiên bản",
                                "Mỗi phiên bản sửa một nguyên nhân đã đo được")
    defense5_results.journey_body(slide)


def rq1(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Câu hỏi 1: học thêm trên DataSEC",
                                "Chưa có bằng chứng DataSEC giúp; AudioSet thì giúp rõ")
    defense5_results.rq1_body(slide)


def rq2(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Câu hỏi 2: mô tả có ràng buộc",
                                "Lỗi còn lại đến từ bước phát hiện", tags=("extend",))
    defense5_results.rq2_body(slide)


def rq3(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, "Câu hỏi 3: truy hồi kết hợp",
                                "Chế độ bổ sung lấp chỗ trống do bỏ sót", tags=("extend",))
    # Bộ v5 ghi tỷ lệ 29–57% kết quả bổ sung thỏa bộ lọc; bản v3 chỉ còn số đó trên hình, nên
    # slide này dùng tỷ lệ 27% của chế độ chỉ ngữ nghĩa, có trong lời văn bản v3 (mục 6.5).
    plain.figure_side(slide, ui.SLIDE_FIG / "z10_backfill_paired.png", [
        Num("+0,041…+0,097", "bổ sung so với chỉ ngữ nghĩa", GREEN, 32),
        Num("349 / 705", "cặp liên quan bị bộ lọc loại", RED),
        Num("27%", "kết quả chỉ ngữ nghĩa thỏa bộ lọc"),
    ], fig_w=8.2, caption="Hiệu nDCG@10 của chế độ bổ sung, bốn kho")


def comparison(deck: Deck) -> None:
    slide = iuh_theme.appendix_page(deck, COMPARE_TITLE)
    defense5_end.comparison_body(slide)


APPENDIX = [defense6_lbr.refine, defense6_lbr.rescore, lbr_example, lbr_cost,
            defense6_results.coverage, defense6_results.metrics, defense6_results.questions,
            rq1, rq2, rq3, architecture, datasets, dedup, journey, comparison]
TEXT_SLIDES = frozenset({COST_TITLE, COMPARE_TITLE})

__all__ = ["APPENDIX", "TEXT_SLIDES", "WORD_OVERRIDES"]

"""Bộ hội đồng v6, phần 4–5 (slide 10–16): kết quả và độ đo, kết luận, cảm ơn.

Dùng lại thân slide của bộ v5 (độ đo, LBR trên tập kiểm tra, độ phủ, sơ đồ đóng góp); ba câu hỏi
nghiên cứu gộp vào một slide chữ (4.3), biểu đồ chi tiết của từng câu chuyển xuống phụ lục. Kết
luận nêu cả hạn chế và hướng phát triển theo Chương 7 của bản v3. Lời đọc ở kịch bản
`report/slide/kich_ban_bao_ve_hoi_dong_v6.md`.
"""

from __future__ import annotations

from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import defense5_end, defense5_results, plain

QUESTIONS_TITLE = "4.3 Ba câu hỏi nghiên cứu"
CONCLUSION_TITLE = "5.2 Kết luận"


def metrics(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.1 Độ đo",
                       "Đúng vị trí và tìm thấy là hai chuyện khác nhau, nên đo cả hai")
    defense5_results.metrics_body(slide)


def lbr_test(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.2 LBR trên tập kiểm tra",
                       "Chọn trên dữ liệu ngoài mẫu, rồi mở tập kiểm tra một lần",
                       tags=("propose",))
    defense5_results.lbr_test_body(slide)


def questions(deck: Deck) -> None:
    slide = plain.page(deck, 4, QUESTIONS_TITLE,
                       "Gồm cả kết quả chưa như mong đợi")
    plain.text_rows(slide, [
        ("Câu hỏi 1", "DataSEC: chưa thấy khác biệt",
         "−0,0029, khoảng tin cậy chứa 0 · AudioSet giúp rõ: 0,0360 → 0,0621"),
        ("Câu hỏi 2", "Ràng buộc đưa suy diễn bối cảnh về 0",
         "Tự do: 0,259–0,403 · thêm phủ: không bỏ sót"),
        ("Câu hỏi 3", "Kết hợp thua chỉ ngữ nghĩa; bổ sung thì hơn",
         "Ba trong bốn kho: −0,075…−0,111 · bổ sung: +0,041…+0,097"),
    ], head_w=2.0, size=23, head_size=22, gap=0.45, sub_size=17)


def coverage(deck: Deck) -> None:
    slide = plain.page(deck, 4, "4.4 Vì sao: độ phủ sự kiện",
                       "LBR chính tăng F1 nhưng không tăng độ phủ; "
                       "mô tả và truy hồi đi theo độ phủ",
                       tags=("found",))
    defense5_results.thesis_body(slide)


def contribution(deck: Deck) -> None:
    slide = plain.page(deck, 5, "5.1 Dùng lại, phát triển thêm và đề xuất",
                       "Mô hình, thư viện là của người khác; phần của nhóm là các ô có màu")
    defense5_end.contribution_map_body(slide)


def conclusion(deck: Deck) -> None:
    slide = plain.page(deck, 5, CONCLUSION_TITLE,
                       "Một cải thiện rõ và một nhận xét chung")
    plain.text_rows(slide, [
        ("Điểm mới", "LBR: F1 tập kiểm tra 0,1806 → 0,2965",
         "Sửa biên sau mô hình, không huấn luyện lại SED"),
        ("Nhận xét", "Độ phủ sự kiện quyết định mô tả và truy hồi"),
        ("Hạn chế", "139 bản ghi kiểm tra; chưa thử bản ghi thu tại Việt Nam"),
        ("Hướng tới", "Thu bản ghi tại Việt Nam · thử LBR trên bộ dữ liệu khác"),
    ], head_w=2.2, size=22, gap=0.45, sub_size=17)


def closing(deck: Deck) -> None:
    defense5_end.closing_slide(
        deck, "CẢM ƠN QUÝ THẦY CÔ ĐÃ LẮNG NGHE",
        "LBR sửa đúng chỗ hỏng; độ phủ sự kiện quyết định mô tả và câu trả lời.",
        "Nhóm em rất mong nhận được câu hỏi và góp ý của quý thầy cô.")


SLIDES = [metrics, lbr_test, questions, coverage, contribution, conclusion, closing]
TEXT_SLIDES = frozenset({QUESTIONS_TITLE, CONCLUSION_TITLE})

__all__ = ["SLIDES", "TEXT_SLIDES"]

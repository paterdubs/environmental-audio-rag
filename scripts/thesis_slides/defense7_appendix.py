"""Bộ hội đồng v7, phụ lục: bảng số liệu của báo cáo v3 và vài hình của bộ v6, dùng khi được hỏi.

Người dùng (21/12) cần bảng so sánh các mô hình trước khi chọn Frame-MobileNet và vài bảng số liệu
quan trọng của báo cáo `report/KHOA_LUAN_v3.pdf`. Mỗi bảng chép đúng chữ và số của một bảng trong
báo cáo (số bảng ghi ở câu ý chính); bảng nào có khoảng tin cậy trong từng ô (Bảng 6.9, 6.10) thì bỏ
khoảng tin cậy cho đọc được ở cỡ chữ 14 pt và ghi rõ trên slide. Số đối chiếu bằng `check_numbers`
với `report/KHOA_LUAN_v3.docx`.

Thứ tự: hai vòng chọn bộ mã hóa (Bảng 4.3, 4.4), SED trên tập kiểm tra (6.6), F1 theo bốn cách đo
(6.7), LBR so với cách đơn giản hơn (6.5) kèm hai ví dụ và cái giá của LBR, F1 theo loại âm, dữ
liệu (3.1, 3.2), mô hình phân loại DataSEC (6.2), ba câu hỏi nghiên cứu (6.4, 6.9, 6.10), đóng góp,
so với văn liệu.
"""

from __future__ import annotations

from collections.abc import Sequence

from scripts.midterm_slides import kit
from scripts.thesis_slides import defense5_end, kltn_theme, plain, ui
from scripts.thesis_slides.kltn_theme import KltnDeck

SLIDE_FIG = ui.SLIDE_FIG
TABLE_Y = 1.72
NOTE_Y = 6.5
TABLE_PT = 14
ROW_H = 0.36
ROUND1_TITLE = "Vòng chọn thứ nhất: các bộ mã hóa"
ROUND2_TITLE = "Vòng chọn thứ hai: thay bộ mã hóa"
LBR_TABLE_TITLE = "LBR so với các cách đơn giản hơn"
DATA_TITLE = "Dữ liệu: kiểm trùng và tập chia"
# Bảng chép nguyên từ báo cáo dày hơn giới hạn 110 tiếng của slide phụ lục; chỉ dùng khi được hỏi.
TABLE_WORD_LIMIT = 160
WORD_OVERRIDES = tuple((title.upper(), TABLE_WORD_LIMIT)
                       for title in (ROUND1_TITLE, ROUND2_TITLE, LBR_TABLE_TITLE, DATA_TITLE))


def table_slide(deck: KltnDeck, heading: str, lead: str, header: Sequence[str],
                rows: Sequence[Sequence[str]], widths: Sequence[int], *, note: str | None = None,
                shade: Sequence[int] = (), y: float = TABLE_Y, row_h: float = ROW_H):
    """Slide phụ lục một bảng; ô có **…** in đậm, hàng `shade` nền xám (cấu hình đang dùng)."""
    slide = kltn_theme.appendix_page(deck, heading, lead)
    ui.simple_table(slide, list(header), [list(r) for r in rows], plain.LEFT, y, plain.WIDTH,
                    widths=list(widths), size=TABLE_PT, row_h=row_h, shade_rows=tuple(shade),
                    head_fill=kltn_theme.TITLE_BLUE)
    if note:
        kit.text(slide, plain.LEFT, NOTE_Y, plain.WIDTH, 0.4, note, size=14, italic=True,
                 color=plain.MUTED)
    return slide


def round1(deck: KltnDeck) -> None:
    table_slide(deck, ROUND1_TITLE,
                "Bảng 4.3 · kiểm chứng chéo 5 phần trên 134 bản ghi có nhãn của tập phát triển",
                ("Bộ mã hóa", "Số tham số", "Ứng viên", "F1 micro"), [
                    ("CNN14, SED v1", "75,5 triệu", "Nhánh C, tổ hợp 4 mô hình", "0,1620"),
                    ("CNN14, SED v2", "75,5 triệu, thêm BiGRU", "Nhánh B, 1 mô hình", "0,2031"),
                    ("", "", "Nhánh B, tổ hợp 3 mô hình", "0,2212"),
                    ("", "", "Nhánh C, tổ hợp 3 mô hình", "0,2285"),
                    ("", "", "Nhánh B và C, tổ hợp 6 mô hình", "0,2237"),
                    ("BEATs đóng băng", "90,4 triệu (không học), thêm BiGRU",
                     "Tổ hợp 3 mô hình", "0,2286"),
                    ("", "", "BEATs cùng CNN14 v2, 6 mô hình", "0,2070"),
                    ("Frame-MobileNet", "3,0 triệu", "Tổ hợp 3 mô hình (hệ mốc)", "**0,2383**"),
                    ("", "", "Frame-MobileNet cùng CNN14 v2, 6 mô hình", "0,2354"),
                    ("", "", "Hàm mất mát focal, 3 mô hình", "0,2268"),
                    ("", "", "Focal cùng hệ mốc", "0,2319"),
                ], (22, 30, 34, 14), shade=(7,), row_h=0.34,
                note="Hệ mốc chỉ hơn ứng viên thứ hai 0,0029, nhỏ hơn độ lệch chuẩn giữa các "
                     "phần 0,0562")


def round2(deck: KltnDeck) -> None:
    table_slide(deck, ROUND2_TITLE,
                "Bảng 4.4 · sàng lọc trên tập phát triển, rồi so ngoài mẫu trên 564 bản ghi",
                ("Ứng viên", "Sàng lọc (mốc 0,2330)", "Ngoài mẫu, F1 micro",
                 "Hiệu so với hệ cơ sở [KTC 95%]"), [
                    ("Hệ cơ sở: Frame-MobileNet, 5 mô hình", "", "**0,2342**", ""),
                    ("Frame-MobileNet cùng transformer", "0,2559", "0,2136",
                     "−0,0206 [−0,0453; +0,0062]"),
                    ("Như trên, trọng số tiền huấn luyện có chưng cất tri thức", "0,2779",
                     "0,2076", "−0,0267 [−0,0522; −0,0004]"),
                    ("Tổ hợp hệ cơ sở và bản transformer có chưng cất",
                     "ghi trước, không sàng lọc", "0,2305", "−0,0037 [−0,0293; +0,0248]"),
                    ("BEATs huấn luyện tiếp toàn bộ", "0,2509", "0,2052",
                     "−0,0290 [−0,0546; +0,0001]"),
                    ("Tổ hợp hệ cơ sở và BEATs", "ghi trước, không sàng lọc", "0,2303",
                     "−0,0039 [−0,0310; +0,0243]"),
                    ("Frame-MobileNet cùng BiGRU", "0,2318", "dừng ở sàng lọc", ""),
                    ("Frame-MobileNet, thêm đầu ra học biên", "0,2188", "dừng ở sàng lọc", ""),
                ], (42, 17, 15, 26), shade=(0,),
                note="Ứng viên chỉ thay hệ cơ sở khi khoảng tin cậy của hiệu nằm hẳn trên 0")


def sed_test(deck: KltnDeck) -> None:
    table_slide(deck, "SED trên tập kiểm tra",
                "Bảng 6.6 · 139 bản ghi có nhãn, dung sai 0,2 s",
                ("Hệ thống", "Macro", "Micro [KTC 95%]", "Hiệu micro so với hệ cơ sở",
                 "Dự đoán / tham chiếu", "PSDS-1 / PSDS-2 (lưới log)"), [
                    ("Hệ mốc", "0,1206", "0,1643 [0,1103; 0,2242]", "—", "295/740", "—"),
                    ("Hệ cơ sở", "0,1366", "0,1806 [0,1261; 0,2384]", "—", "345/740",
                     "0,3061 / 0,7452"),
                    ("LBR chính", "**0,2356**", "0,2965 [0,2293; 0,3603]",
                     "+0,1159 [+0,0741; +0,1593]", "373/740", "0,3512 / 0,6116"),
                    ("LBR ứng dụng (điểm F1)", "0,1955", "0,2731", "+0,0925 [+0,0549; +0,1331]",
                     "395/740", "0,3369 / 0,6167"),
                    ("LBR ứng dụng (ưu tiên phát hiện)", "0,1754", "0,2287", "—", "668/740",
                     "0,3369 / 0,6167"),
                ], (22, 10, 20, 21, 13, 14), shade=(2,), row_h=0.5,
                note="LBR ứng dụng ưu tiên ít bỏ sót cho ứng dụng; số chính là của LBR chính")


def four_measures(deck: KltnDeck) -> None:
    table_slide(deck, "F1 theo bốn cách đo",
                "Bảng 6.7 · tập kiểm tra, 139 bản ghi; mốc là độ đồng thuận hai lần gán nhãn",
                ("Hệ thống", "Micro, dung sai 0,2 s", "Micro, dung sai 1 s", "F1 theo đoạn 1 s",
                 "Độ phủ sự kiện / độ chính xác theo giao nhau"), [
                    ("Hệ cơ sở", "0,1806", "0,3889", "0,7260", "0,5351 / 0,9706"),
                    ("LBR chính", "0,2965", "0,5157", "0,5965", "0,5108 / 0,9545"),
                    ("LBR ứng dụng (điểm F1)", "0,2731", "0,4652", "0,7752", "0,6486 / 0,9836"),
                    ("LBR ứng dụng (ưu tiên phát hiện)", "0,2287", "0,4190", "0,7821",
                     "0,8203 / 0,7812"),
                    ("Đồng thuận giữa hai lần gán nhãn (8 cặp)", "0,5785", "0,7603", "0,7425", "—"),
                ], (32, 15, 15, 14, 24), shade=(1,), row_h=0.5,
                note="LBR chính đạt khoảng 51% mức đồng thuận theo sự kiện")


def lbr_context(deck: KltnDeck) -> None:
    table_slide(deck, LBR_TABLE_TITLE,
                "Bảng 6.5 · dự đoán ngoài mẫu, 564 bản ghi, 21 lớp",
                ("Cấu hình", "Micro", "Macro", "Δ micro [KTC 95%] so với mốc cùng nhóm"), [
                    ("Hệ cơ sở (mốc)", "0,2342", "0,1797", "—"),
                    ("Ngưỡng riêng từng lớp (thăm dò)", "0,2335", "—", "—"),
                    ("Dịch thời điểm bắt đầu đồng loạt (thăm dò)", "0,2469", "—", "—"),
                    ("LBR bản 1 (chỉ tinh chỉnh biên)", "0,3043", "0,2343",
                     "+0,0701 [+0,0496; +0,0896]"),
                    ("LBR chính", "0,3332", "0,2454", "+0,0990 [+0,0761; +0,1200]"),
                    ("Tổ hợp 3 lần huấn luyện của hệ cơ sở (mốc)", "0,2344", "0,1794", "—"),
                    ("LBR chính học trên một mô hình, áp lên tổ hợp 3 lần huấn luyện", "0,3505",
                     "0,2622", "+0,1160 [+0,0933; +0,1373]"),
                    ("Trần: sửa biên mọi hộp 1-1 trong ±1 s", "0,4641", "—", "—"),
                ], (50, 11, 11, 28), shade=(4,),
                note="LBR chính đi được khoảng 43% quãng đường từ hệ cơ sở tới trần 0,4641")


def data(deck: KltnDeck) -> None:
    slide = kltn_theme.appendix_page(deck, DATA_TITLE,
                                     "Bảng 3.1 và 3.2 · kiểm trùng trước khi chia; tập chia khóa "
                                     "bằng SHA-256")
    ui.simple_table(slide, ["Cổng", "Chỉ báo", "Kết quả", "Diễn giải"], [
        ["D3", "Cặp ứng viên T1/T2/T3", "24/24/45191", "Kiểm ba tầng"],
        ["D3", "Nhóm trùng", "84", "Trong từng bộ và giữa hai bộ"],
        ["D3", "Nhóm xuyên DataSEC–DataSED", "3", "Đã gom vào cùng nhóm trùng"],
        ["D3", "Đoạn bị loại khỏi tiền huấn luyện", "11",
         "Trùng bản ghi DataSED ở tập phát triển hoặc kiểm tra"],
        ["D4", "Cổng DataSEC", "Đạt", "5/5 kiểm tra đạt"],
        ["D4", "Cổng DataSED", "Đạt", "5/5 kiểm tra đạt"],
    ], plain.LEFT, TABLE_Y, plain.WIDTH, widths=[8, 36, 14, 42], size=TABLE_PT, row_h=ROW_H,
        head_fill=kltn_theme.TITLE_BLUE)
    ui.simple_table(slide, ["Bộ dữ liệu", "Bài toán", "Số tệp", "Giờ", "Huấn luyện",
                            "Phát triển", "Kiểm tra", "Nhóm trùng"], [
        ["DataSEC", "Phân loại", "5048", "23,71", "3434", "744", "740", "4873"],
        ["DataSED", "SED đa âm", "717", "18,68", "438", "137", "142", "687"],
    ], plain.LEFT, 4.95, plain.WIDTH, widths=[15, 15, 10, 10, 13, 13, 12, 12], size=TABLE_PT,
        row_h=ROW_H, head_fill=kltn_theme.TITLE_BLUE)


def classifier(deck: KltnDeck) -> None:
    table_slide(deck, "Mô hình phân loại DataSEC",
                "Bảng 6.2 · tập kiểm tra DataSEC, phân loại đúng 676 trên 740 đoạn",
                ("Chỉ số", "Giá trị", "Ghi chú"), [
                    ("Macro-F1 lớp cấp trên (22 lớp)", "0,8466", "740 đoạn kiểm tra"),
                    ("Macro-F1 lớp con, mọi nút (28)", "0,6266",
                     "Gồm cả nút có số mẫu kiểm tra < 10"),
                    ("Macro-F1 lớp con, nút có số mẫu kiểm tra ≥ 10 (5)", "0,8453",
                     "Con số diễn giải được"),
                    ("Tỷ lệ nhất quán cha–con", "0,9526", "203 đoạn có lớp con"),
                    ("ECE trước hiệu chuẩn (T = 1)", "0,033190", "Đầu ra lớp cấp trên"),
                    ("ECE sau hiệu chuẩn nhiệt độ (T = 1,5681, chọn trên tập phát triển)",
                     "0,056394", "Tăng, không giảm"),
                ], (52, 14, 34), row_h=0.45)


def rq1(deck: KltnDeck) -> None:
    table_slide(deck, "Câu hỏi 1: học thêm trên DataSEC",
                "Bảng 6.4 · nhánh B học trước trên AudioSet; nhánh C học thêm trên DataSEC",
                ("Thí nghiệm", "Nhánh", "Số lần chạy", "Macro", "Micro", "KTC 95% (micro)",
                 "p (Welch)"), [
                    ("Câu hỏi 1, SED v1", "B", "3", "—", "0,0610", "[0,0440; 0,0795]", "—"),
                    ("Câu hỏi 1, SED v1", "C", "4", "—", "0,0539", "[0,0391; 0,0699]", "—"),
                    ("Câu hỏi 1, SED v1", "C−B", "—", "—", "−0,0071", "[−0,0164; 0,0021]",
                     "0,2336"),
                    ("Câu hỏi 1, SED v2", "B", "3", "0,1221", "0,1324", "[0,0985; 0,1681]", "—"),
                    ("Câu hỏi 1, SED v2", "C", "3", "0,1147", "0,1294", "[0,0966; 0,1644]", "—"),
                    ("Câu hỏi 1, SED v2", "C−B", "—", "−0,0074", "−0,0029", "[−0,0254; 0,0199]",
                     "0,6965"),
                ], (22, 9, 13, 11, 11, 22, 12), row_h=0.42,
                note="Cả hai khoảng tin cậy của C − B đều chứa 0: câu trả lời là âm tính")


def rq2(deck: KltnDeck) -> None:
    zero = ("0,000", "0,000", "0,000", "0,000")
    table_slide(deck, "Câu hỏi 2: bỏ sót và ảo giác",
                "Bảng 6.9 · tập kiểm tra; khoảng tin cậy ghi trong báo cáo",
                ("Chế độ — chỉ số", "Hệ mốc", "Hệ cơ sở", "LBR chính", "LBR ứng dụng"), [
                    ("Theo mẫu — bỏ sót", *zero),
                    ("Theo mẫu — ảo giác", *zero),
                    ("Tự do — bỏ sót", "0,005", "0,000", "0,004", "0,023"),
                    ("Tự do — ảo giác", "0,011", "0,005", "0,016", "0,022"),
                    ("Ràng buộc — bỏ sót", "0,012", "0,013", "0,007", "0,081"),
                    ("Ràng buộc — ảo giác", *zero),
                    ("Ràng buộc + phủ — bỏ sót", *zero),
                    ("Ràng buộc + phủ — ảo giác", *zero),
                ], (36, 16, 16, 16, 16), shade=(0, 1),
                note="Giao diện dùng mô tả theo mẫu; lỗi còn lại đến từ bước phát hiện")


def rq3(deck: KltnDeck) -> None:
    table_slide(deck, "Câu hỏi 3: truy hồi và câu trả lời",
                "Bảng 6.10 · nDCG@10 trên tập kiểm tra, bộ lọc chuẩn; khoảng tin cậy ghi trong "
                "báo cáo",
                ("Kho", "Chỉ lọc", "Chỉ ngữ nghĩa", "Kết hợp", "Có trả lời",
                 "Khẳng định thiếu bằng chứng", "Trích đúng nhãn gốc"), [
                    ("Hệ mốc", "0,416", "0,526", "0,415", "65/97", "0,000", "0,917"),
                    ("Hệ cơ sở", "0,392", "0,458", "0,383", "58/97", "0,000", "0,915"),
                    ("LBR chính", "0,411", "0,491", "0,404", "62/97", "0,000", "0,899"),
                    ("LBR ứng dụng", "0,683", "0,630", "0,670", "95/97", "0,000", "0,712"),
                ], (18, 12, 14, 12, 12, 17, 15), row_h=0.5,
                note="LBR ứng dụng có độ phủ sự kiện 0,8203 nên bộ lọc ít loại nhầm bản ghi")


def per_class(deck: KltnDeck) -> None:
    slide = kltn_theme.appendix_page(deck, "F1 theo từng loại âm",
                                     "Tăng ở phần lớn các lớp; hai lớp giảm nhẹ", tags=("propose",))
    plain.figure_row(slide, SLIDE_FIG / "z16_per_class.png",
                     caption="Tập kiểm tra, 139 bản ghi có nhãn", max_fig_h=4.4)


def contribution(deck: KltnDeck) -> None:
    slide = kltn_theme.appendix_page(deck, "Đóng góp",
                                     "Mô hình, thư viện là của người khác; phần của nhóm là các ô "
                                     "có màu")
    defense5_end.contribution_map_body(slide)


__all__ = ["DATA_TITLE", "LBR_TABLE_TITLE", "ROUND1_TITLE", "ROUND2_TITLE", "TABLE_WORD_LIMIT",
           "WORD_OVERRIDES", "classifier", "contribution", "data", "lbr_context",
           "four_measures", "per_class", "rq1", "rq2", "rq3", "round1", "round2", "sed_test",
           "table_slide"]

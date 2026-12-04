# ruff: noqa: E501  (ghi chú người nói: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ slide GVHD bản v3: kết quả mới từ sau giữa kỳ, kiểu trung gian (`scripts.thesis_slides.mid`).

So với v2 (chỉ số to): mỗi slide thêm hình báo cáo hoặc hình minh họa, cột từ khóa và vài số;
nội dung rộng hơn (19 slide). Mọi số chép từ bản gọn
`report/Khoa_luan_environmental_audio_rag_ban_gon.docx`; `scripts.thesis_slides.check_numbers`
đối chiếu lại cả chữ, ghi chú và nhãn số trong biểu đồ.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import mid, ui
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

TOTAL = 19
GON, SLIDE_FIG, SHOTS = ui.GON, ui.SLIDE_FIG, ui.SHOTS
L, W = mid.LEFT, mid.WIDTH
SYSTEMS = ["Hệ cơ sở", "LBR chính", "LBR ứng dụng"]
SYSTEM_COLORS = [BAR_GRAY, BLUE, GREEN]
STORES = ["Hệ mốc", "Hệ cơ sở", "LBR chính", "LBR ứng dụng"]


def cover(deck: Deck) -> None:
    ui.cover(deck, INFO, """
Mở đầu (30 giây, Phát). Chào thầy. Lần giữa kỳ nhóm đã báo cáo hệ thống và các kết quả ban đầu, nên lần này nhóm chỉ trình bày những gì mới từ sau giữa kỳ: cách chọn hệ thống mới, chẩn đoán lỗi và bước LBR, phát hiện về độ phủ sự kiện, các thay đổi ở mô tả, truy hồi, ứng dụng và báo cáo. Cuối buổi nhóm xin ý kiến thầy về vài điểm trước khi bảo vệ. Khoảng 15 phút.""")


AGENDA_TITLE = "Nội dung và kết quả chính"
LIMITS_TITLE = "Giới hạn · Việc còn lại · Xin ý kiến"


def agenda(deck: Deck) -> None:
    slide = mid.page(deck, 1, AGENDA_TITLE)
    mid.card(slide, L, 1.42, 5.65, 5.45)
    mid.heading(slide, L + 0.3, 1.55, 5.0, "Năm phần")
    mid.numbered(slide, [
        "**Giữa kỳ → nay:** vấn đề, việc đã làm",
        "**Phát hiện sự kiện:** chọn hệ, LBR",
        "**Mô tả, truy hồi:** độ phủ, bổ sung",
        "**Ứng dụng, báo cáo:** giao diện, bản gọn",
        "**Tổng kết:** giới hạn, xin ý kiến",
    ], L + 0.3, 2.2, 5.1, step=0.92)
    mid.stat_cards(slide, [
        ("0,164 → 0,297", "F1 micro, tập kiểm tra", BLUE),
        ("0,8203", "độ phủ, LBR ứng dụng", GREEN),
        ("0,415 → 0,670", "nDCG@10 truy hồi kết hợp", BLUE),
        ("65 → 95", "câu trả lời được trên 97 câu", GREEN),
    ], 6.35, 1.42, 6.48, 4.3, cols=2, value_size=30)
    mid.message(slide, "Luận điểm mới: mô tả, truy hồi đi theo độ phủ", x=6.35, w=6.48,
                y=5.9, h=0.97)
    kit.notes(slide, """
(45 giây, Phát) Buổi báo cáo gồm năm phần như bên trái. Bốn số bên phải là các thay đổi chính so với giữa kỳ, đều trên tập kiểm tra: F1 theo sự kiện micro từ 0,164 lên 0,297 nhờ LBR chính; cấu hình LBR ứng dụng có độ phủ sự kiện 0,8203; truy hồi kết hợp từ 0,415 lên 0,670; số câu trả lời được từ 65 lên 95 trên 97 câu.
Điều mới quan trọng nhất không phải là một con số mà là luận điểm: mô tả và truy hồi đi theo độ phủ sự kiện, không theo F1. Nhóm sẽ giải thích ở phần 3.""")


def midterm(deck: Deck) -> None:
    slide = mid.page(deck, 1, "Giữa kỳ: ba vấn đề còn lại")
    width, gap = 3.97, 0.21
    cols = [L + i * (width + gap) for i in range(3)]
    heads = ["F1 theo sự kiện thấp", "Bỏ sót nhiều", "Kết hợp thua ngữ nghĩa"]
    for x, head in zip(cols, heads, strict=True):
        mid.card(slide, x, 1.42, width, 3.0)
        mid.heading(slide, x + 0.22, 1.5, width - 0.4, head, color=RED, size=18)
    mid.stat(slide, cols[0] + 0.22, 2.05, width - 0.4, "0,164", "micro, hệ mốc · macro 0,121",
             color=RED, value_size=54)
    mid.bars(slide, cols[1] + 0.15, 1.95, width - 0.3, 2.42, ["dự đoán", "sự kiện chuẩn"],
             [Series("", [295, 740], ["295", "740"], [RED, BAR_GRAY])], gap=45)
    mid.bars(slide, cols[2] + 0.15, 1.95, width - 0.3, 2.42, ["kết hợp", "chỉ ngữ nghĩa"],
             [Series("", [0.415, 0.526], ["0,415", "0,526"], [RED, BAR_GRAY])], gap=45)
    mid.keylines(slide, L, 4.62, 6.0, ["**Thêm DataSEC:** không giúp SED, KTC chứa 0"],
                 color=MUTED)
    mid.keylines(slide, L + 6.33, 4.62, 6.0, ["**Chọn trên tập phát triển:** xếp hạng nhiễu, ρ = 0,62"],
                 color=MUTED)
    kit.text(slide, L, 5.55, 3.0, 0.45, "Tên mới trong báo cáo", size=16, bold=True, color=NAVY,
             anchor=MSO_ANCHOR.MIDDLE)
    mid.chips(slide, ["f2 → hệ mốc", "B0 → hệ cơ sở", "V2 → LBR chính", "V3 → LBR ứng dụng"],
              L, 6.1, W, 0.62, fills=[MUTED, NAVY, BLUE, GREEN], size=16)
    kit.notes(slide, """
(1 phút, Phát) Đây là chỗ giữa kỳ dừng lại, gói trong ba vấn đề. Thứ nhất, hệ khóa lúc đó (từ báo cáo cuối gọi là hệ mốc) có F1 theo sự kiện micro 0,164 trên tập kiểm tra, macro 0,121. Thứ hai, nó bỏ sót nhiều: chỉ dự đoán 295 sự kiện cho 740 sự kiện chuẩn. Thứ ba, truy hồi kết hợp (lọc rồi xếp theo ngữ nghĩa) đạt nDCG@10 0,415, còn thấp hơn chỉ ngữ nghĩa 0,526.
Hai điều nữa: thêm DataSEC không giúp SED (hiệu −0,003, khoảng tin cậy chứa 0); và chọn hệ trên tập phát triển rất nhiễu, tương quan hạng giữa tập phát triển và tập kiểm tra chỉ 0,62.
Hàng dưới là bảng đổi tên: thầy sẽ thấy tên mới trong báo cáo cuối, f2 nay là hệ mốc, B0 là hệ cơ sở, V2 và V3 là hai cấu hình LBR.""")


TIMELINE = [
    ("08–14/10", "Giai đoạn O", "chọn ngoài mẫu"),
    ("14/10", "Khóa hệ cơ sở", "micro 0,1806"),
    ("08/11", "Giai đoạn P", "4 hướng: không vượt"),
    ("09–10/11", "LBR", "micro 0,2965"),
    ("11/11", "Văn liệu", "bỏ “lần đầu”"),
    ("23–24/11", "Rà soát", "truy hồi bổ sung"),
    ("27/11–03/12", "Bản gọn", "134 trang"),
]


def timeline(deck: Deck) -> None:
    slide = mid.page(deck, 1, "Tám tuần sau giữa kỳ")
    step = W / len(TIMELINE)
    ui.line(slide, L + 0.3, 1.66, mid.RIGHT - 0.3, 1.66, color=BAR_GRAY, width=3)
    for index, (date, head, sub) in enumerate(TIMELINE):
        left = L + index * step
        color = GREEN if head == "LBR" else NAVY
        mid.chip(slide, left + 0.05, 1.45, step - 0.1, 0.42, date, fill=color, size=14)
        kit.text(slide, left + 0.02, 1.98, step - 0.04, 0.4, head, size=16, bold=True,
                 color=color, align=PP_ALIGN.CENTER)
        kit.text(slide, left + 0.02, 2.4, step - 0.04, 0.6, sub, size=14, color=MUTED,
                 align=PP_ALIGN.CENTER)
    mid.fig(slide, GON / "r12_run_timeline.png", L, 3.15, 8.3, 3.72,
            "Hình PL.1 · các lần chạy theo ngày")
    x = 9.05
    for index, (value, label, color) in enumerate([
            ("218", "lần chạy, mỗi lần có manifest", NAVY),
            ("42", "lượt đo SED trên tập kiểm tra, ghi sổ", NAVY),
            ("1 lần", "đo kiểm tra cho mỗi cấu hình đã khóa", GREEN)]):
        y = 3.15 + index * 1.27
        mid.card(slide, x, y, 3.78, 1.15)
        mid.stat(slide, x + 0.2, y + 0.02, 3.45, value, label, color=color, value_size=30,
                 label_h=0.45)
    kit.notes(slide, """
(1 phút, Phát) Tám tuần qua chia thành bảy chặng. Tháng 10 là giai đoạn O: tối ưu SED và đổi cách chọn hệ thống sang dự đoán ngoài mẫu; hệ cơ sở được khóa ngày 14/10, micro 0,1806 trên tập kiểm tra. Đầu tháng 11 nhóm thử thêm bốn hướng tăng phát hiện, không hướng nào vượt. Ngày 9 và 10/11 nhóm chẩn đoán lỗi và làm LBR, đây là cải thiện lớn nhất (0,2965). Phần còn lại là tra văn liệu, rà soát độc lập, cải thiện truy hồi và mô tả, và viết lại báo cáo thành bản gọn 134 trang.
Hình dưới là dòng thời gian các lần chạy. 218 lần chạy đều được lưu kèm manifest. Mọi lượt chạm tập kiểm tra đều được ghi sổ: 42 lượt cho SED, và mỗi cấu hình đã khóa chỉ được đo một lần.""")


def selection(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Chọn hệ trên 564 bản ghi ngoài mẫu")
    mid.card(slide, L, 1.42, 3.95, 5.45)
    mid.heading(slide, L + 0.22, 1.52, 3.6, "Kiểm chứng chéo 5 phần", size=17)
    oof_grid(slide, L + 0.2, 2.05, 3.55, 3.2)
    kit.box(slide, L + 0.25, 5.5, 0.3, 0.3, fill=BLUE, line=None)
    kit.text(slide, L + 0.65, 5.42, 3.2, 0.45, "phần mô hình chưa học", size=15, color=MUTED,
             anchor=MSO_ANCHOR.MIDDLE)
    mid.keylines(slide, L + 0.22, 6.0, 3.6, ["**Một lượt** dự đoán cho mỗi bản ghi"],
                 size=15, color=BLUE)
    mid.fig(slide, GON / "c02_oof_candidates.png", 4.65, 1.42, 8.18, 3.9,
            "Hình 6.5 · hiệu so với hệ cơ sở, KTC 95%")
    mid.stat_cards(slide, [
        ("0,2342", "hệ cơ sở, ngoài mẫu", NAVY),
        ("7 hướng", "huấn luyện thêm: −0,0290 đến +0,0002", MUTED),
        ("+0,0990", "LBR chính [0,0761; 0,1200]", BLUE),
    ], 4.65, 5.47, 8.18, 1.4, value_size=26)
    kit.notes(slide, """
(1 phút 15 giây, Phát) Thay đổi phương pháp quan trọng đầu tiên là cách chọn hệ thống. Giữa kỳ nhóm chọn trên tập phát triển 134 bản ghi; sau đó thấy cách này quá nhiễu, ba ứng viên qua vòng sàng lọc đều thua khi đo lại trên dữ liệu lớn hơn, và ngưỡng riêng từng lớp giảm 39–48% khi sang tập kiểm tra.
Nên nhóm gộp tập huấn luyện và phát triển thành 564 bản ghi, chia 5 phần; mỗi bản ghi được dự đoán bởi mô hình chưa học nó, như lưới bên trái. Mọi ứng viên được so trên cùng các dự đoán ngoài mẫu này bằng bootstrap ghép cặp.
Hình phải là Hình 6.5 của báo cáo: bảy hướng huấn luyện thêm (Frame-MobileNet có transformer, BEATs, chưng cất, tăng cường...) cho hiệu từ −0,0290 đến +0,0002, đều nằm trong nhiễu. Chỉ LBR chính vượt rõ, +0,0990 với khoảng tin cậy [+0,0761; +0,1200]. Hệ cơ sở đạt 0,2342 ngoài mẫu và 0,1806 trên tập kiểm tra; hơn hệ mốc +0,0164 nhưng khoảng tin cậy [−0,0128; +0,0495] chứa 0, nên nhóm không gọi là tốt hơn.""")


def journey(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Năm thế hệ SED: mỗi bước sửa một nguyên nhân")
    mid.fig(slide, GON / "r04_sed_journey.png", L, 1.42, 7.55, 4.35,
            "Hình 6.2 · tập kiểm tra (tròn) và điểm chọn (thoi)")
    x, w = 8.3, 4.53
    mid.heading(slide, x, 1.42, w, "Mỗi thế hệ sửa gì")
    mid.keylines(slide, x, 1.95, w, [
        "**SED v1:** CNN14, nén thời gian 64 lần",
        "**SED v2:** nén 8 lần, BiGRU, tăng cường",
        "**Hệ mốc:** Frame-MobileNet + cSEBB",
        "**Hệ cơ sở:** 5 mô hình, cửa sổ chồng",
        "**LBR:** sửa biên sau mô hình",
    ], colors=[MUTED, MUTED, NAVY, NAVY, BLUE])
    kit.text(slide, L, 5.95, 2.6, 0.5, "Không vượt hệ cơ sở:", size=16, bold=True, color=RED,
             anchor=MSO_ANCHOR.MIDDLE)
    mid.chips(slide, ["BEATs đóng băng", "Chưng cất tri thức", "Cửa sổ 20 s", "Âm lượng, dải tần"],
              3.15, 5.95, 9.68, 0.5, fills=[RED] * 4, size=15)
    mid.keylines(slide, L, 6.55, W, ["**Sau hệ cơ sở:** phần còn cải thiện được nằm ở biên hộp, không ở mô hình"],
                 size=15, color=BLUE)
    kit.notes(slide, """
(1 phút, Phát) SED đi qua năm thế hệ, mỗi thế hệ sửa một nguyên nhân đã đo. SED v1 dùng CNN14, nhưng mạng này nén trục thời gian 64 lần, mỗi quyết định ứng với khoảng 0,64 giây. SED v2 chỉ nén 8 lần, thêm BiGRU và tăng cường dữ liệu. Sau đó nhóm thử hai bộ mã hóa tiền huấn luyện theo khung, BEATs và Frame-MobileNet; Frame-MobileNet thắng và trở thành bộ mã hóa của hệ mốc.
Sau giữa kỳ: hệ cơ sở dùng năm mô hình theo năm phần dữ liệu, suy luận cửa sổ chồng nhau, chọn trên dự đoán ngoài mẫu. Bốn hướng thử thêm ở hàng dưới (giai đoạn P) đều không vượt hệ cơ sở. Bước tăng lớn nhất đến từ LBR, là bước hậu xử lý, không phải mô hình mới.""")


def diagnosis(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Chẩn đoán: nghe thấy, mất ở bước ghép")
    mid.fig(slide, GON / "r05_fn_breakdown.png", L, 1.42, 7.85, 3.55,
            "Hình 4.3 · 2.702 sự kiện bị bỏ sót, ngoài mẫu")
    mid.fig(slide, GON / "c11_onset_bias.png", 8.5, 1.42, 4.33, 3.55,
            "Hình 4.4 · lệch bắt đầu theo lớp")
    mid.stat_cards(slide, [
        ("592 / 3.294", "sự kiện chuẩn được khớp đúng", RED),
        ("789 (53%)", "không có hộp nhưng xác suất ≥ 0,9", GREEN),
        ("−1,5 s", "lớp dài: hộp mở sớm có hệ thống", BLUE),
        ("0,4641", "trần nếu sửa biên ±1 s (đang 0,2342)", NAVY),
    ], L, 5.12, W, 1.25, value_size=28)
    mid.keylines(slide, L, 6.5, W, ["**Kết luận:** lỗi có hệ thống nằm sau mô hình → học để sửa, không huấn luyện lại"],
                 size=15, color=BLUE)
    kit.notes(slide, """
(1 phút 15 giây, Phát) Trước khi thử thêm mô hình, nhóm đếm lại lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu, không dùng tập kiểm tra. Hệ chỉ khớp đúng 592 trong 3.294 sự kiện chuẩn; 2.702 sự kiện bị bỏ sót. Trong đó 1.477 sự kiện không có hộp dự đoán cùng lớp nào.
Điểm quan trọng: 789 trong 1.477 sự kiện đó, tức 53%, mô hình vẫn cho xác suất từ 0,9 trở lên. Mô hình đã nghe thấy, chỉ là bước biến xác suất thành hộp làm mất. Thêm 872 sự kiện có hộp nhưng lệch biên, 656 ở biên đầu. Hình phải cho thấy lệch có hướng: lớp dài như tàu hỏa, máy bay phản lực bị mở sớm khoảng 1,5 giây.
Nếu sửa biên trong khoảng 1 giây bằng chính nhãn, F1 lên 0,4641 so với 0,2342. Đây là trần để biết có đáng làm không; từ đó nhóm làm LBR, sửa ở hậu xử lý mà không huấn luyện lại SED.""")


def lbr(deck: Deck) -> None:
    slide = mid.page(deck, 2, "LBR: dời biên, rồi chấm lại từng hộp")
    mid.fig(slide, SLIDE_FIG / "x07_lbr_mechanism.png", L, 1.42, 6.85, 5.45,
            "Minh họa dựng tay, không phải dữ liệu")
    x, w = 7.6, 5.23
    mid.heading(slide, x, 1.42, w, "Cách làm")
    end = mid.keylines(slide, x, 1.95, w, [
        "**Không huấn luyện lại** mô hình SED",
        "**Hai bộ học nhỏ:** cây tăng cường gradient",
        "**Đặc trưng hộp:** điểm, độ dài, lớp, xác suất quanh biên",
        "**Học chéo lồng nhau** trên 564 bản ghi ngoài mẫu",
        "**Ghi trước cấu hình,** rồi mới mở tập kiểm tra",
    ])
    mid.heading(slide, x, end + 0.12, w, "Hai điểm vận hành")
    mid.chip(slide, x, end + 0.68, w, 0.55, "LBR chính → F1 theo sự kiện cao nhất", fill=BLUE,
             size=15)
    mid.chip(slide, x, end + 1.35, w, 0.55, "LBR ứng dụng → độ phủ, chính xác ≥ 0,6",
             fill=GREEN, size=15)
    kit.notes(slide, """
(1 phút 15 giây, Tính) LBR là bước hậu xử lý, không đụng vào mô hình SED. Hình trái là minh họa dựng tay. Nó gồm hai mô hình cây tăng cường gradient nhỏ. Bộ tinh chỉnh nhận đặc trưng của từng hộp (điểm, độ dài, lớp, đường xác suất quanh biên) và dự đoán nên dời thời điểm bắt đầu và kết thúc bao nhiêu, như hộp xám mở sớm được dời về đúng nhãn. Bộ chấm lại ước lượng xác suất hộp đó đúng; hộp được giữ nếu vượt ngưỡng.
Cả hai được học bằng học chéo lồng nhau trên 564 bản ghi ngoài mẫu, nên không có rò rỉ nhãn. Cấu hình được ghi trước rồi mới đo tập kiểm tra.
Từ cùng bộ học, nhóm có hai cấu hình ngưỡng: LBR chính chọn ngưỡng cho F1 cao nhất, là kết quả chính; LBR ứng dụng chọn ngưỡng cho độ phủ cao nhất với độ chính xác theo giao nhau ít nhất 0,6, dùng trong ứng dụng.""")


def lbr_test(deck: Deck) -> None:
    slide = mid.page(deck, 2, "LBR trên tập kiểm tra: +0,1159")
    mid.card(slide, L, 1.42, 5.6, 3.95)
    mid.bars(slide, L + 0.1, 1.5, 5.4, 3.8, ["Micro", "Macro"], [
        mid.series("Hệ cơ sở", [0.1806, 0.1366], 4, [BAR_GRAY]),
        mid.series("LBR chính", [0.2965, 0.2356], 4, [BLUE]),
    ], title="F1 theo sự kiện, 139 bản ghi", legend=True, gap=70)
    mid.fig(slide, GON / "c01_main_differences.png", 6.3, 1.42, 6.53, 3.95,
            "Hình 6.17 · các hiệu chính, KTC 95%")
    mid.stat_cards(slide, [
        ("+0,0990 → +0,1159", "ngoài mẫu → kiểm tra, cùng hướng", GREEN),
        ("15 / 2 / 3", "lớp tăng / giảm / đứng ở 0", NAVY),
        ("0,1892 → 0,3120", "19 lớp bối cảnh đô thị Việt Nam", BLUE),
    ], L, 5.52, W, 1.35, value_size=26)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Tập kiểm tra được mở một lần cho các cấu hình đã khóa. LBR chính: micro tăng từ 0,1806 lên 0,2965, macro từ 0,1366 lên 0,2356; hiệu micro +0,1159 với khoảng tin cậy [+0,0741; +0,1593], không chứa 0. Đây là cải thiện lớn nhất của đề tài.
Hai bằng chứng chống quá khớp: hiệu trên tập kiểm tra cùng hướng với hiệu ngoài mẫu +0,0990; và theo lớp, LBR tăng ở 15 trong 20 lớp, mạnh nhất ở lớp kéo dài bị mở sớm, đúng như chẩn đoán. Ba lớp đứng ở 0: mô hình gốc không sinh hộp đúng lớp thì LBR không sửa được.
Trên 19 lớp của bối cảnh đô thị Việt Nam (chỉ là lọc lớp trên DataSED), LBR chính đạt 0,3120 so với 0,1892.""")


def tradeoff(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Đánh đổi: biên chặt ≠ nghe thêm")
    mid.fig(slide, SLIDE_FIG / "x06_s0009_systems_slide.png", L, 1.42, W, 3.75,
            "Bản ghi S-0009, tập phát triển · LBR: dự đoán ngoài mẫu")
    mid.stat_cards(slide, [
        ("0,5351", "độ phủ · hệ cơ sở", NAVY),
        ("0,5108", "độ phủ · LBR chính", RED),
        ("0,8203", "độ phủ · LBR ứng dụng", GREEN),
        ("0,5965", "F1 theo đoạn · LBR chính (cơ sở 0,7260)", RED),
    ], L, 5.32, W, 1.2, value_size=28)
    mid.keylines(slide, L, 6.62, W, ["**LBR chính:** biên khớp hơn, bỏ hộp yếu, không phát hiện thêm sự kiện"],
                 size=15, color=RED)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Đây là đánh đổi mà giữa kỳ chưa thấy được vì chưa đo độ phủ sự kiện, tức tỷ lệ sự kiện thật được phát hiện mà không đòi biên khớp chặt.
Hình là một bản ghi thật của tập phát triển, S-0009 (LBR là dự đoán ngoài mẫu). Nhãn gốc có tiếng chim suốt bản ghi, sấm, máy bay và xe chạy qua. Hệ mốc và LBR chính chỉ bắt được vài sự kiện; LBR ứng dụng bắt được tiếng chim và sấm nhưng cũng thêm quạ không có trong nhãn và vẫn bỏ sót xe chạy qua.
Số dưới là trên tập kiểm tra: độ phủ của LBR chính còn giảm nhẹ, từ 0,5351 xuống 0,5108, dù F1 tăng; F1 theo đoạn cũng giảm từ 0,7260 xuống 0,5965, PSDS-2 giảm. Nghĩa là nó đặt biên khớp hơn và bỏ các hộp yếu, chứ không phát hiện thêm sự kiện thật. LBR ứng dụng đi hướng ngược lại: 668 hộp cho 740 sự kiện chuẩn, độ phủ 0,8203, đổi lại độ chính xác theo giao nhau thấp hơn (0,7812 so với 0,9706).""")


def calibration(deck: Deck) -> None:
    slide = mid.page(deck, 2, "F1 khoảng 0,30 là cao hay thấp?")
    mid.fig(slide, GON / "c03_calibration.png", L, 1.42, 7.3, 3.75,
            "Hình 6.9 · cạnh mức đồng thuận hai lần gán nhãn")
    x, w = 8.05, 4.78
    mid.stat_cards(slide, [
        ("51%", "LBR chính so với đồng thuận 0,5785", RED),
        ("98%", "hệ cơ sở theo đoạn 1 s so với 0,7425", GREEN),
    ], x, 1.42, w, 3.75, cols=1, value_size=36)
    mid.heading(slide, L, 5.35, 6.0, "Mốc công bố, chỉ để hình dung độ khó")
    mid.keylines(slide, L, 5.88, 6.0, ["**DCASE 2016 nhiệm vụ 3:** F1 0,015 đến 0,081"], size=15,
                 color=MUTED)
    mid.keylines(slide, L, 6.42, 6.0, ["**DESED, DCASE 2023:** PSDS-1 hệ cơ sở 0,327"], size=15,
                 color=MUTED)
    mid.message(slide, "Nhận dạng từng giây gần đồng thuận; biên vẫn là nút thắt", x=6.75,
                w=6.08, y=5.88, h=0.98, color=BLUE)
    kit.notes(slide, """
(1 phút, Tính) Một con số F1 khoảng 0,30 đứng riêng thì khó đọc, nên nhóm đặt cạnh hai mốc. Mốc thứ nhất là độ đồng thuận giữa hai lần gán nhãn trên 8 cặp bản ghi giống hệt của chính DataSED: 0,5785 với dung sai 0,2 giây. LBR chính đạt khoảng 51% mức đó; nhưng theo đoạn 1 giây, hệ cơ sở đạt khoảng 98% của 0,7425. Nghĩa là nhận dạng có hay không trong từng giây đã gần mức đồng thuận, còn định vị biên là nút thắt. Đây không phải khẳng định ngang người, vì mẫu chỉ 8 cặp.
Mốc thứ hai là DCASE: DCASE 2016 nhiệm vụ 3 trên ghi âm đời thực có F1 từ 0,015 đến 0,081; hệ cơ sở DCASE 2023 trên DESED có PSDS-1 0,327. DESED là đoạn 10 giây, phần lớn tổng hợp, nên nhóm không viết là tương đương.""")


# Số trên tập kiểm tra, chép từ Bảng 6.6 và Bảng 6.11 của báo cáo bản gọn (mục 6.3, 6.5).
CHAIN_PANELS = [
    ("F1 theo sự kiện", [0.1806, 0.2965, 0.2287], 4),
    ("Độ phủ sự kiện", [0.5351, 0.5108, 0.8203], 4),
    ("nDCG@10 kết hợp", [0.383, 0.404, 0.670], 3),
    ("Trả lời được /97", [58, 62, 95], 0),
]


def thesis_claim(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Độ phủ quyết định mô tả và truy hồi")
    for index, (name, color) in enumerate(zip(SYSTEMS, [MUTED, BLUE, GREEN], strict=True)):
        mid.chip(slide, L + index * 2.35, 1.42, 2.2, 0.42, name, fill=color, size=15)
    gap = 0.16
    width = (W - gap * 3) / 4
    for index, (name, values, digits) in enumerate(CHAIN_PANELS):
        x = L + index * (width + gap)
        mid.card(slide, x, 1.98, width, 2.75, fill=mid.CARD if index == 0 else ui.GREEN_FILL)
        mid.bars(slide, x + 0.05, 2.02, width - 0.1, 2.68, SYSTEMS,
                 [mid.series(name, values, digits, SYSTEM_COLORS)], title=name, gap=40,
                 show_categories=False, headroom=1.32)
    mid.chain(slide, ["SED bỏ sót", "Mô tả bỏ sót theo", "Truy hồi bỏ sót theo"], L, 4.92, W,
              0.55, size=16, fills=[RED, NAVY, NAVY])
    third = (W - 2 * 0.45) / 3
    for index, text in enumerate([
            "Hộp không có trong danh sách sự kiện",
            "Bộ sinh không thêm nguồn ngoài danh sách",
            "Bộ lọc chỉ trả bản ghi có sự kiện thỏa"]):
        kit.text(slide, L + index * (third + 0.45), 5.55, third, 0.55, text, size=15,
                 color=MUTED, align=PP_ALIGN.CENTER)
    mid.message(slide, "Muốn mô tả, câu trả lời đúng hơn: tăng độ phủ, không chỉ tăng F1",
                color=GREEN)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Từ đây nhóm rút ra luận điểm của báo cáo cuối. Bốn biểu đồ cho ba hệ, trên tập kiểm tra. Biểu đồ đầu là F1 theo sự kiện: LBR chính cao nhất. Nhưng ba biểu đồ nền xanh, độ phủ sự kiện, nDCG@10 của truy hồi kết hợp và số câu trả lời được trên 97, đều xếp theo cùng thứ tự: LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở. LBR chính tăng F1 khoảng 1,6 lần mà truy hồi gần như không đổi.
Lý do ở hàng dưới: bộ sinh có ràng buộc và bộ lọc cứng đều chỉ làm việc trên sự kiện đã lưu. Cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Vậy nên hướng cải tiến có tác dụng là tăng độ phủ, ở SED hoặc ở bước truy hồi, không chỉ tăng F1.""")


def captions(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Mô tả: không bịa, vẫn bỏ sót")
    mid.fig(slide, GON / "c07_caption_vs_gt.png", L, 1.42, 6.45, 4.55,
            "Hình 6.11 · so với dự đoán (rỗng), nhãn gốc (đặc)")
    x, w = 7.2, 5.63
    mid.stat_cards(slide, [
        ("0", "ảo giác so với danh sách dự đoán", GREEN),
        ("0,342–0,415", "bỏ sót so với nhãn gốc, 3 hệ", RED),
    ], x, 1.42, w, 1.4, value_size=30)
    mid.keylines(slide, x, 3.0, w, [
        "**Suy diễn bối cảnh:** tự do 0,259–0,403 → ràng buộc 0",
        "**LBR ứng dụng:** bỏ sót 0,107, ảo giác 0,178",
        "**Mô tả theo lớp:** 400 → 119 ký tự",
        "**Nhãn “độ tin cậy thấp”:** đúng 17/98, câu thường 202/228",
        "**Bộ đo:** bắt 62% nguồn âm ngoài hệ lớp",
    ], size=15, colors=[GREEN, GREEN, BLUE, BLUE, MUTED])
    mid.message(slide, "Lỗi còn lại của mô tả chủ yếu đến từ SED", color=RED, y=6.15, h=0.72)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Với mô tả, giữa kỳ nhóm mới so với danh sách sự kiện dự đoán; ở mức đó bộ sinh có ràng buộc không bịa, và suy diễn bối cảnh của cách viết tự do (0,259 đến 0,403) về 0.
Điểm mới là so thêm với nhãn gốc, trên tập phát triển; hình trái là Hình 6.11, chấm rỗng là so với dự đoán, chấm đặc là so với nhãn gốc. Ở hệ mốc, hệ cơ sở và LBR chính, mô tả theo mẫu bỏ sót 34 đến 42% số lớp có thật (0,342 đến 0,415); LBR ứng dụng giảm xuống 0,107, nhưng ảo giác so với nhãn gốc lên 0,178 vì nó dự đoán cả lớp sai. Lỗi còn lại của mô tả chủ yếu đến từ SED.
Ngoài ra nhóm thêm mô tả theo lớp, ngắn hơn nhiều (400 xuống 119 ký tự) và có nhãn độ tin cậy thấp; mệnh đề "độ tin cậy thấp" chỉ đúng 17/98, mệnh đề thường đúng 202/228, nên nhãn này mang thông tin thật. Bộ đo cũng được đo lại: khớp người đọc (0,896 / 0,936), nhưng chỉ bắt 62% nguồn âm ngoài hệ lớp, nên ảo giác của cách viết tự do là cận dưới.""")


def retrieval(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Truy hồi: lọc cứng bị chặn bởi độ phủ")
    mid.card(slide, L, 1.42, 6.5, 3.95)
    mid.bars(slide, L + 0.1, 1.48, 6.3, 3.85, STORES, [
        mid.series("Chỉ ngữ nghĩa", [0.526, 0.458, 0.491, 0.630], 3, [BAR_GRAY]),
        mid.series("Kết hợp", [0.415, 0.383, 0.404, 0.670], 3, [BLUE]),
    ], title="nDCG@10, tập kiểm tra", legend=True, gap=60, label_size=14)
    mid.fig(slide, GON / "c09_retrieval_failures.png", 7.2, 1.42, 5.63, 3.95,
            "Hình 6.14 · 705 cặp liên quan, chế độ kết hợp")
    mid.stat_cards(slide, [
        ("349 / 705", "cặp liên quan bị lọc · hệ cơ sở", RED),
        ("127", "cặp bị lọc · LBR ứng dụng", GREEN),
        ("32/97", "câu kết hợp rỗng · hệ mốc", RED),
        ("4–12 câu", "đổi kết quả do bộ phân tích câu hỏi", MUTED),
    ], L, 5.52, W, 1.35, value_size=26)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Ở truy hồi, câu hỏi gốc là truy hồi kết hợp (lọc cứng rồi xếp theo ngữ nghĩa) có tốt hơn từng thành phần không. Biểu đồ trái: không, ở ba kho có độ phủ thấp; kết hợp thấp hơn chỉ ngữ nghĩa từ 0,075 đến 0,111. Riêng kho LBR ứng dụng thì đảo lại, 0,670 so với 0,630.
Vì sao? Không phải xếp sai, mà trả quá ít kết quả. Hình phải đếm 705 cặp câu truy vấn và bản ghi liên quan: ở kho hệ cơ sở, 349 cặp bị bộ lọc loại vì SED không dự đoán đủ lớp; ở kho LBR ứng dụng còn 127. Ở kho hệ mốc, 32/97 câu có danh sách kết hợp rỗng. Bộ phân tích câu hỏi chỉ đổi kết quả ở 4 đến 12 trên 97 câu, nhỏ hơn nhiều phần do SED.""")


def backfill(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Chế độ bổ sung: lọc trước, bù gần nghĩa")
    mid.fig(slide, SLIDE_FIG / "x09_backfill_slots.png", L, 1.42, 6.1, 3.3,
            "Minh họa: 10 ô kết quả mỗi câu")
    mid.fig(slide, GON / "c10_backfill_paired.png", 6.75, 1.42, 6.08, 3.3,
            "Hình 6.16 · hiệu nDCG@10, KTC 95%")
    mid.stat_cards(slide, [
        ("+0,041…+0,097", "hơn chỉ ngữ nghĩa, cả 4 kho", GREEN),
        ("+0,057…+0,160", "hơn kết hợp, mọi KTC dương", GREEN),
        ("29–57%", "kết quả thỏa bộ lọc", RED),
    ], L, 4.88, W, 1.3, value_size=28)
    mid.keylines(slide, L, 6.32, 6.0, ["**Ghi trước** định nghĩa, không tham số"], size=15,
                 color=BLUE)
    mid.keylines(slide, L + 6.33, 6.32, 6.0, ["**Giao diện:** tách riêng phần gần khớp"],
                 size=15, color=BLUE)
    kit.notes(slide, """
(1 phút, Tính) Từ phân tích đó, nhóm thêm chế độ bổ sung, minh họa bên trái: giữ danh sách kết hợp ở đầu, rồi lấp chỗ trống bằng kết quả gần nghĩa. Định nghĩa được ghi trước, không có tham số, kiểm trên tập phát triển rồi đo kiểm tra một lần.
Hình phải: chế độ bổ sung cao hơn chỉ ngữ nghĩa +0,041 đến +0,097 và cao hơn kết hợp +0,057 đến +0,160 ở cả bốn kho, mọi khoảng tin cậy dương. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên câu trả lời chỉ khẳng định trên phần thỏa bộ lọc, và giao diện tách riêng phần gần khớp.""")


def application(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Ứng dụng web: thiết kế lại, chạy trên CPU")
    mid.fig(slide, SHOTS / "01-overview.png", L, 1.42, 6.75, 5.45,
            "Dòng thời gian theo 5 họ lớp, mô tả, bảng sự kiện")
    x, w = 7.4, 5.43
    mid.fig(slide, SHOTS / "04-rag-evidence.png", x, 1.42, w, 3.45,
            "Câu trả lời: chip thời gian bấm là nghe")
    for index, (value, label, color) in enumerate([
            ("3,89 s", "một bản ghi", NAVY), ("0,22 s", "một truy vấn", NAVY),
            ("691 / 692", "sự kiện khớp hệ đã đo", GREEN)]):
        cell = (w - 2 * 0.14) / 3
        left = x + index * (cell + 0.14)
        mid.card(slide, left, 5.0, cell, 1.87)
        mid.stat(slide, left + 0.12, 5.05, cell - 0.2, value, label, color=color,
                 value_size=24 if "/" in value else 28, label_h=0.75)
    kit.notes(slide, """
(1 phút, Tính) Ứng dụng được thiết kế lại đầu tháng 12. Màn hình chính bên trái: dòng thời gian có sóng âm và các làn gom theo năm họ lớp, mô tả mỗi câu một dòng, và bảng sự kiện. Bên phải là câu trả lời: có chip thời gian, bấm là nghe đúng đoạn đó; kết quả gần nghĩa để riêng. Người dùng sửa được bộ lọc trước khi tìm.
Ứng dụng phục vụ LBR ứng dụng vì cần ít bỏ sót. Trên CPU, trung vị 3,89 giây cho một lần tải lên và phân tích (p95 11,96 giây), truy vấn kết hợp 0,22 giây. Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: 691 trên 692 sự kiện khớp trên GPU. Mức khớp trên CPU chưa đo.""")


def report_changes(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Báo cáo: bản gọn là bản chính")
    mid.fig(slide, GON / "o01_system_overview.png", L, 1.42, 6.08, 4.05,
            "Hình 1.1 · tổng quan hệ thống, vẽ lại")
    mid.fig(slide, GON / "o02_operation_chain.png", 6.75, 1.42, 6.08, 4.05,
            "Hình 4.2 · chuỗi phép tính, mới")
    mid.stat_cards(slide, [("134", "trang", NAVY), ("14", "biểu đồ mới", NAVY)],
                   L, 5.62, 3.6, 1.25, value_size=30)
    labels = ["Luận điểm: độ phủ", "Thuật ngữ thống nhất", "Bỏ khẳng định “lần đầu”", "QCVN 26:2025"]
    fills = [NAVY, NAVY, NAVY, GREEN]
    half = (W - 3.75 - 0.15) / 2
    for index, (label, fill) in enumerate(zip(labels, fills, strict=True)):
        row, col = divmod(index, 2)
        mid.chip(slide, L + 3.75 + col * (half + 0.15), 5.62 + row * 0.67, half, 0.56, label,
                 fill=fill, size=15)
    kit.notes(slide, """
(1 phút, Phát) Về báo cáo: nhóm làm bản gọn và dùng nó làm bản chính, 134 trang, với 14 biểu đồ mới vẽ từ kết quả đã khóa. Hai hình trên là Hình 1.1 tổng quan hệ thống, vẽ lại kiểu bài báo, và Hình 4.2 chuỗi phép tính mới thêm.
Thay đổi chính: luận điểm viết lại quanh độ phủ sự kiện (mục 2.2.3), có bảng nối câu hỏi, chỉ số và bảng kết quả (mục 4.8); thuật ngữ Việt hóa và thống nhất, mỗi khái niệm một tên; văn liệu được tra lại nên các đóng góp 2 và 3 được trình bày là áp dụng và mở rộng (ECHO, TAC), không còn khẳng định "lần đầu".
Nhóm cũng nối đề tài với QCVN 26:2025/BNNMT về tiếng ồn, nhưng chỉ ở mức công cụ sàng lọc nguồn âm, không đo mức âm. Về minh bạch: sổ test 42 lượt SED, hạn chế gộp vào Chương 7, khai báo dùng AI ở Phụ lục D.""")


COMPARE = [
    ("F1 micro", [0.164, 0.297], ["0,164", "0,297"]),
    ("Dự đoán /740", [295, 668], ["295", "668"]),
    ("nDCG@10 kết hợp", [0.415, 0.670], ["0,415", "0,670"]),
    ("Trả lời được /97", [65, 95], ["65", "95"]),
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
        mid.card(slide, x, 1.42, width, 3.05)
        mid.bars(slide, x + 0.05, 1.47, width - 0.1, 2.95, ["Giữa kỳ", "Hiện tại"],
                 [Series(name, values, labels, [BAR_GRAY, BLUE])], title=name, gap=45,
                 headroom=1.32, label_size=18)
    mid.heading(slide, L, 4.62, 6.0, "Bảy mục tiêu")
    width = (W - 0.12 * 6) / 7
    for index, (goal, level) in enumerate(GOALS):
        x = L + index * (width + 0.12)
        fill = GOAL_FILL[level]
        mid.chip(slide, x, 5.12, width, 0.56, goal, fill=fill,
                 color=NAVY if fill == YELLOW else WHITE, size=15)
        kit.text(slide, x, 5.72, width, 0.4, level, size=15, bold=True, color=MUTED,
                 align=PP_ALIGN.CENTER)
    mid.keylines(slide, L, 6.28, W, ["**Hai điều phải nói:** PSDS-2 giảm khi thêm LBR (0,745 → 0,612); DataSEC vẫn âm tính"],
                 size=15, color=RED)
    kit.notes(slide, """
(1 phút, Phát) Bốn biểu đồ tóm lại giữa kỳ so với hiện tại, đều trên tập kiểm tra. F1 theo sự kiện micro gần gấp đôi, 0,164 lên 0,297 với LBR chính (macro 0,121 lên 0,236). Số sự kiện dự đoán trên 740 tăng từ 295 lên 668 với LBR ứng dụng; truy hồi kết hợp từ 0,415 lên 0,670 và số câu trả lời được từ 65 lên 95 trên 97, cũng với LBR ứng dụng. Hai điều nhóm cũng phải nói: PSDS-2 giảm khi thêm LBR (0,745 xuống 0,612), và kết quả về DataSEC giữ nguyên là âm tính.
Hàng dưới là mức đạt bảy mục tiêu: bốn đạt (dữ liệu, phân loại 22 lớp với macro-F1 0,8466, mô tả, và đo chuyển giao DataSEC với kết quả âm tính), hai một phần (SED mới khoảng 51% mức đồng thuận giữa hai lần gán nhãn; truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho), và ứng dụng đạt nhưng có giới hạn: chạy CPU, chưa thử với người dùng thật.""")


def limits(deck: Deck) -> None:
    slide = mid.page(deck, 5, LIMITS_TITLE)
    gap = 0.2
    width = (W - 2 * gap) / 3
    blocks = [
        ("Giới hạn", RED, [
            "**LBR:** F1 theo đoạn, PSDS-2 giảm",
            "**Hệ cơ sở ≈ hệ mốc:** KTC chứa 0",
            "**Tập kiểm tra:** 139 bản ghi",
            "**Chưa có** bản ghi Việt Nam",
            "**Phân tích câu hỏi:** đúng 0,855",
        ]),
        ("Việc còn lại", NAVY, [
            "**Nhật ký** tuần 5–7 và 9",
            "**Lời cảm ơn:** nơi, ngày, chữ ký",
            "**Khai báo AI** theo thực tế",
            "**Không** huấn luyện lại, không mở tập kiểm tra",
        ]),
        ("Xin ý kiến thầy", BLUE, [
            "**Cách nêu** kết quả chính",
            "**Mức chi tiết** khai báo AI",
            "**Thời lượng,** số slide bảo vệ",
        ]),
    ]
    for index, (head, color, items) in enumerate(blocks):
        x = L + index * (width + gap)
        mid.card(slide, x, 1.42, width, 5.45)
        mid.heading(slide, x + 0.25, 1.58, width - 0.5, head, color=color, size=20)
        mid.keylines(slide, x + 0.25, 2.3, width - 0.45, items, color=color, size=17, gap=0.3)
    kit.notes(slide, """
(1 phút, Phát) Cuối cùng là các giới hạn nhóm sẽ nói thẳng trước hội đồng. LBR có đánh đổi: F1 theo đoạn 0,726 xuống 0,597, PSDS-2 0,745 xuống 0,612. Hệ cơ sở hơn hệ mốc chưa có ý nghĩa thống kê: +0,016, khoảng tin cậy [−0,013; +0,050]. Tập kiểm tra chỉ 139 bản ghi nên khoảng tin cậy rộng, và LBR chưa kiểm trên bộ dữ liệu khác. Chưa thử trên bản ghi thu tại Việt Nam; tập 19 lớp chỉ là lọc lớp trên DataSED. Hai bộ phận đo cũng có lỗi riêng: bộ đo ảo giác chỉ bắt 62% nguồn âm ngoài hệ lớp, bộ phân tích câu hỏi đúng hoàn toàn 0,855.
Phần nhóm còn tự làm là hoàn thiện hồ sơ: nhật ký tuần 5–7 và 9, nơi, ngày, chữ ký ở Lời cảm ơn, sửa khai báo AI theo đúng thực tế. Nhóm không huấn luyện lại và không mở thêm tập kiểm tra.
Nhóm xin ý kiến thầy ba điểm. Một, trước hội đồng nhóm định nêu LBR chính là kết quả chính và LBR ứng dụng là cấu hình cho ứng dụng: thầy thấy cách trình bày này đã ổn chưa? Hai, mức chi tiết của phần khai báo dùng AI ở Phụ lục D. Ba, thời lượng trình bày và số slide cho buổi bảo vệ. Em xin cảm ơn thầy.""")


SLIDES = [cover, agenda, midterm, timeline, selection, journey, diagnosis, lbr, lbr_test,
          tradeoff, calibration, thesis_claim, captions, retrieval, backfill, application, report_changes,
          compare, limits]


# Slide chính không có hình hay biểu đồ, có chủ ý (danh sách nội dung, giới hạn và xin ý kiến).
TEXT_SLIDES = frozenset({AGENDA_TITLE, LIMITS_TITLE})


def build_slides(deck: Deck) -> None:
    for make in SLIDES:
        make(deck)


__all__ = ["CHAIN_PANELS", "COMPARE", "FOOTER", "GOALS", "GOAL_FILL", "SECTIONS", "STORES",
           "SYSTEMS", "SYSTEM_COLORS", "TEXT_SLIDES", "TOTAL", "build_slides"]

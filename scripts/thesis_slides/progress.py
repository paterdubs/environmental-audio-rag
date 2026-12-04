# ruff: noqa: E501  (ghi chú người nói: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ slide 1: báo cáo GVHD các kết quả mới từ sau giữa kỳ (10/2026) đến nay.

Kiểu tối giản (`scripts.thesis_slides.big`): tiêu đề là từ khóa, mỗi slide một hình hoặc biểu đồ
chữ lớn và vài số to; lời giải thích nằm trong ghi chú người nói. Mọi số chép từ bản gọn
`report/Khoa_luan_environmental_audio_rag_ban_gon.docx`; `scripts.thesis_slides.check_numbers`
đối chiếu lại cả chữ, ghi chú và nhãn số trong biểu đồ.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import big, ui
from scripts.thesis_slides.big import BAR_GRAY, CARD, MUTED, Series
from scripts.thesis_slides.ui import (
    BLUE,
    GREEN,
    GREEN_FILL,
    NAVY,
    READ_FILL,
    RED,
    RED_FILL,
    SOFT,
    WHITE,
    YELLOW,
)

FOOTER = "Báo cáo tiến độ KLTN · Phạm Hoàng Phát – Thân Trọng Tính · KHDL18A"
SECTIONS = {
    1: "Từ giữa kỳ đến nay",
    2: "Phát hiện sự kiện",
    3: "Mô tả và truy hồi",
    4: "Ứng dụng và báo cáo",
    5: "Tổng kết",
}
TOTAL = 14
INFO = ui.People(
    footer=FOOTER,
    label="BÁO CÁO TIẾN ĐỘ",
    subtitle="Các kết quả mới từ sau báo cáo giữa kỳ (10/2026) đến bản báo cáo cuối",
    date_line="Lớp KHDL18A · Tháng 12/2026",
)
SYSTEMS = ["Hệ cơ sở", "LBR chính", "LBR ứng dụng"]
SYSTEM_COLORS = [BAR_GRAY, BLUE, GREEN]
STORES = ["Hệ mốc", "Hệ cơ sở", "LBR chính", "LBR ứng dụng"]


def _comma(value: float, digits: int) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def _series(name, values, digits, colors) -> Series:
    labels = [_comma(v, digits) if digits else str(v) for v in values]
    return Series(name, values, labels, colors)


def cover(deck: Deck) -> None:
    ui.cover(deck, INFO, """
Mở đầu (30 giây, Phát). Chào thầy. Lần giữa kỳ nhóm đã báo cáo hệ thống và các kết quả ban đầu, nên lần này nhóm chỉ trình bày những gì mới từ sau giữa kỳ: cách chọn hệ thống mới, bước LBR, phát hiện về độ phủ sự kiện, các thay đổi ở mô tả, truy hồi, ứng dụng và báo cáo. Cuối buổi nhóm xin ý kiến thầy về vài điểm trước khi bảo vệ. Khoảng 12 phút.""")


def midterm(deck: Deck) -> None:
    slide = big.page(deck, 1, "Giữa kỳ: ba vấn đề")
    width, gap = 3.93, 0.27
    cols = [ui.LEFT + i * (width + gap) for i in range(3)]
    heads = ["F1 thấp", "Bỏ sót nhiều", "Truy hồi kết hợp thua"]
    for x, head in zip(cols, heads, strict=True):
        big.card(slide, x, 1.4, width, 3.95)
        big.heading(slide, x + 0.25, 1.52, width - 0.5, head, color=RED, size=22)
    big.stat(slide, cols[0] + 0.25, 2.3, width - 0.5, "0,164", "F1 theo sự kiện, micro\nhệ mốc, tập kiểm tra",
             color=RED, value_size=72, label_h=1.0)
    big.bars(slide, cols[1] + 0.2, 2.1, width - 0.4, 3.15, ["dự đoán", "sự kiện chuẩn"],
             [Series("", [295, 740], ["295", "740"], [RED, BAR_GRAY])], label_size=24, gap=45)
    big.bars(slide, cols[2] + 0.2, 2.1, width - 0.4, 3.15, ["kết hợp", "chỉ ngữ nghĩa"],
             [Series("", [0.415, 0.526], ["0,415", "0,526"], [RED, BAR_GRAY])],
             label_size=24, gap=45)
    kit.text(slide, ui.LEFT, 5.62, 2.0, 0.6, "Tên mới:", size=20, bold=True, color=MUTED,
             anchor=MSO_ANCHOR.MIDDLE)
    names = [("f2 → hệ mốc", 2.25), ("B0 → hệ cơ sở", 2.45), ("V2 → LBR chính", 2.55),
             ("V3 → LBR ứng dụng", 2.95)]
    left = 2.1
    for name, width in names:
        big.chip(slide, left, 5.62, width, 0.6, name, fill=NAVY, size=18)
        left += width + 0.18
    kit.notes(slide, """
(1 phút, Phát) Đây là chỗ giữa kỳ dừng lại, gói trong ba vấn đề. Thứ nhất, hệ khóa lúc đó (từ báo cáo cuối gọi là hệ mốc) có F1 theo sự kiện micro 0,164 trên tập kiểm tra, macro 0,121. Thứ hai, nó bỏ sót nhiều: chỉ dự đoán 295 sự kiện cho 740 sự kiện chuẩn. Thứ ba, truy hồi kết hợp (lọc rồi xếp theo ngữ nghĩa) đạt nDCG@10 0,415, còn thấp hơn chỉ ngữ nghĩa 0,526. Ngoài ra, thêm DataSEC không giúp SED: hiệu −0,003, khoảng tin cậy chứa 0.
Hàng dưới là bảng đổi tên: thầy sẽ thấy tên mới trong báo cáo cuối, f2 nay là hệ mốc, B0 là hệ cơ sở, V2 và V3 là hai cấu hình LBR.""")


TIMELINE = [
    ("08–14/10", "Giai đoạn O", "chọn ngoài mẫu"),
    ("14/10", "Khóa hệ cơ sở", "0,1806"),
    ("08/11", "Giai đoạn P", "4 hướng: không vượt"),
    ("09–10/11", "LBR", "0,2965"),
    ("11/11", "Văn liệu", "bỏ “lần đầu”"),
    ("23–24/11", "Rà soát", "truy hồi bổ sung"),
    ("27/11–03/12", "Bản gọn", "134 trang"),
]


def timeline(deck: Deck) -> None:
    slide = big.page(deck, 1, "Tám tuần sau giữa kỳ")
    step = ui.WIDTH / len(TIMELINE)
    ui.line(slide, ui.LEFT + 0.3, 1.71, ui.RIGHT - 0.3, 1.71, color=BAR_GRAY, width=3)
    for index, (date, head, sub) in enumerate(TIMELINE):
        left = ui.LEFT + index * step
        color = GREEN if head == "LBR" else NAVY
        big.chip(slide, left + 0.06, 1.48, step - 0.12, 0.46, date, fill=color, size=16)
        kit.text(slide, left + 0.04, 2.12, step - 0.08, 0.95, head, size=20, bold=True,
                 color=color, align=PP_ALIGN.CENTER)
        kit.text(slide, left + 0.04, 3.05, step - 0.08, 0.8, sub, size=18, color=MUTED,
                 align=PP_ALIGN.CENTER)
    stats = [("218", "lần chạy, mỗi lần có manifest", NAVY),
             ("42", "lượt đo SED trên tập kiểm tra, đều ghi sổ", NAVY),
             ("1 lần", "đo tập kiểm tra cho mỗi cấu hình", GREEN)]
    width = (ui.WIDTH - 2 * 0.25) / 3
    for index, (value, label, color) in enumerate(stats):
        x = ui.LEFT + index * (width + 0.25)
        big.card(slide, x, 4.15, width, 2.7)
        big.stat(slide, x + 0.3, 4.3, width - 0.6, value, label, color=color, value_size=66,
                 label_h=1.0)
    kit.notes(slide, """
(1 phút, Phát) Tám tuần qua chia thành bảy chặng. Tháng 10 là giai đoạn O: tối ưu SED và đổi cách chọn hệ thống sang dự đoán ngoài mẫu; hệ cơ sở được khóa ngày 14/10, micro 0,1806 trên tập kiểm tra. Đầu tháng 11 nhóm thử thêm bốn hướng tăng phát hiện, không hướng nào vượt. Ngày 9 và 10/11 nhóm chẩn đoán lỗi và làm LBR, đây là cải thiện lớn nhất (0,2965). Phần còn lại là tra văn liệu, rà soát độc lập, cải thiện truy hồi và mô tả, và viết lại báo cáo thành bản gọn 134 trang.
Hàng dưới: 218 lần chạy đều được lưu kèm manifest. Mọi lượt chạm tập kiểm tra đều được ghi sổ: 42 lượt cho SED, và mỗi cấu hình đã khóa chỉ được đo một lần.""")


def oof_grid(slide, x, y, w, h) -> None:
    """Lưới 5 phần × 5 lượt: ô xanh là phần được dự đoán bởi mô hình chưa thấy nó."""
    gap, label_w = 0.08, 1.15
    cell_w = (w - label_w - gap * 4) / 5
    cell_h = (h - 0.5 - gap * 4) / 5
    for col in range(5):
        kit.text(slide, x + label_w + col * (cell_w + gap), y, cell_w, 0.45, f"P{col + 1}",
                 size=18, color=MUTED, align=PP_ALIGN.CENTER)
    for row in range(5):
        top = y + 0.5 + row * (cell_h + gap)
        kit.text(slide, x, top, label_w, cell_h, f"Lượt {row + 1}", size=18, color=MUTED,
                 anchor=MSO_ANCHOR.MIDDLE)
        for col in range(5):
            kit.box(slide, x + label_w + col * (cell_w + gap), top, cell_w, cell_h,
                    fill=BLUE if row == col else "CFD8E3", line=None)


def selection(deck: Deck) -> None:
    slide = big.page(deck, 2, "Chọn trên 564 bản ghi ngoài mẫu")
    big.card(slide, ui.LEFT, 1.4, 4.85, 5.45)
    big.heading(slide, ui.LEFT + 0.25, 1.52, 4.4, "Kiểm chứng chéo 5 phần")
    oof_grid(slide, ui.LEFT + 0.25, 2.15, 4.35, 3.75)
    kit.box(slide, ui.LEFT + 0.3, 6.2, 0.36, 0.36, fill=BLUE, line=None)
    kit.text(slide, ui.LEFT + 0.8, 6.12, 3.9, 0.5, "phần mô hình chưa học", size=18,
             color=MUTED, anchor=MSO_ANCHOR.MIDDLE)
    x = 5.65
    big.heading(slide, x, 1.52, 7.1, "Hiệu F1 micro so với hệ cơ sở")
    big.range_line(slide, x + 0.3, 2.65, 6.5, low=-0.04, high=0.14,
                   band=(-0.0290, 0.0002, "7 hướng huấn luyện thêm"),
                   points=[(0.0990, 0.0761, 0.1200, "LBR chính", BLUE)],
                   ticks=[(0.0, "0")])
    kit.text(slide, x + 0.1, 4.6, 3.2, 0.45, "−0,0290 … +0,0002", size=20, bold=True,
             color=MUTED)
    kit.text(slide, x + 3.75, 4.6, 3.4, 0.45, "+0,0990", size=28, bold=True, color=BLUE,
             align=PP_ALIGN.CENTER)
    big.stat(slide, x + 0.1, 5.15, 3.4, "0,2342", "hệ cơ sở, ngoài mẫu", value_size=40,
             label_h=0.5)
    big.stat(slide, x + 3.75, 5.15, 3.4, "0,1806", "hệ cơ sở, tập kiểm tra", value_size=40,
             label_h=0.5, align=PP_ALIGN.CENTER)
    kit.notes(slide, """
(1 phút 15 giây, Phát) Thay đổi phương pháp quan trọng đầu tiên là cách chọn hệ thống. Giữa kỳ nhóm chọn trên tập phát triển 134 bản ghi; sau đó thấy cách này quá nhiễu, ba ứng viên qua vòng sàng lọc đều thua khi đo lại trên dữ liệu lớn hơn, và ngưỡng riêng từng lớp giảm 39–48% khi sang tập kiểm tra.
Nên nhóm gộp tập huấn luyện và phát triển thành 564 bản ghi, chia 5 phần; mỗi bản ghi được dự đoán bởi mô hình chưa học nó, như lưới bên trái. Mọi ứng viên được so trên cùng các dự đoán ngoài mẫu này bằng bootstrap ghép cặp.
Bên phải: bảy hướng huấn luyện thêm (Frame-MobileNet có transformer, BEATs, chưng cất, tăng cường...) cho hiệu từ −0,0290 đến +0,0002, đều nằm trong nhiễu. Chỉ LBR chính vượt rõ, +0,0990 với khoảng tin cậy [+0,0761; +0,1200]. Hệ cơ sở đạt 0,2342 ngoài mẫu và 0,1806 trên tập kiểm tra; hơn hệ mốc +0,0164 nhưng khoảng tin cậy [−0,0128; +0,0495] chứa 0, nên nhóm không gọi là tốt hơn.""")


def diagnosis(deck: Deck) -> None:
    slide = big.page(deck, 2, "Chẩn đoán: nghe thấy, mất ở hậu xử lý")
    big.card(slide, ui.LEFT, 1.4, 7.7, 5.45)
    big.heading(slide, ui.LEFT + 0.25, 1.52, 7.2, "Hệ cơ sở, 564 bản ghi ngoài mẫu")
    big.bars(slide, ui.LEFT + 0.1, 2.1, 7.45, 4.65,
             ["Sự kiện chuẩn", "Bị bỏ sót", "Không có hộp cùng lớp", "Vẫn nghe thấy (p ≥ 0,9)"],
             [Series("", [3294, 2702, 1477, 789], ["3.294", "2.702", "1.477", "789"],
                     [NAVY, RED, RED, GREEN])], horizontal=True, label_size=24, gap=45)
    x = 8.5
    big.card(slide, x, 1.4, 4.33, 2.6)
    big.stat(slide, x + 0.3, 1.55, 3.8, "−1,5 s", "lớp dài: hộp mở sớm", value_size=60,
             label_h=0.6)
    big.card(slide, x, 4.2, 4.33, 2.65)
    big.stat(slide, x + 0.3, 4.35, 3.8, "0,4641", "trần nếu sửa biên ±1 s\n(hệ cơ sở 0,2342)",
             color=GREEN, value_size=60, label_h=0.95)
    kit.notes(slide, """
(1 phút 15 giây, Phát) Trước khi thử thêm mô hình, nhóm đếm lại lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu. Hệ chỉ khớp đúng 592 trong 3.294 sự kiện chuẩn; 2.702 sự kiện bị bỏ sót. Trong đó 1.477 sự kiện không có hộp dự đoán cùng lớp nào.
Điểm quan trọng là thanh xanh: 789 trong 1.477 sự kiện đó, mô hình vẫn cho xác suất từ 0,9 trở lên. Tức là mô hình đã nghe thấy, chỉ là bước biến xác suất thành hộp làm mất. Lỗi biên cũng có hướng: lớp dài như tàu hỏa, máy bay phản lực bị mở sớm khoảng 1,5 giây.
Nếu sửa biên trong khoảng 1 giây bằng chính nhãn, F1 lên 0,4641 so với 0,2342. Đây là trần để biết có đáng làm không; từ đó nhóm làm LBR, sửa ở hậu xử lý mà không huấn luyện lại SED.""")


def lbr(deck: Deck) -> None:
    slide = big.page(deck, 2, "LBR: sửa biên + chấm lại")
    big.chain(slide, ["Hộp hệ cơ sở", "Sửa biên", "Chấm lại", "Hộp mới"], ui.LEFT, 1.5,
              ui.WIDTH, 0.8, size=22, fills=[MUTED, BLUE, BLUE, GREEN])
    big.card(slide, ui.LEFT, 2.6, 7.6, 4.25)
    big.bars(slide, ui.LEFT + 0.1, 2.7, 7.4, 4.1, ["Micro", "Macro"], [
        _series("Hệ cơ sở", [0.1806, 0.1366], 4, [BAR_GRAY]),
        _series("LBR chính", [0.2965, 0.2356], 4, [BLUE]),
    ], title="F1 theo sự kiện, tập kiểm tra", legend=True, label_size=22, gap=70)
    x = 8.4
    big.stat(slide, x, 2.6, 4.4, "+0,1159", "micro, KTC không chứa 0", color=GREEN,
             value_size=60, label_h=0.55)
    big.chip(slide, x, 4.6, 4.43, 0.85, "LBR chính → F1 cao nhất", fill=BLUE, size=18)
    big.chip(slide, x, 5.7, 4.43, 0.85, "LBR ứng dụng → phủ cao nhất", fill=GREEN, size=18)
    kit.notes(slide, """
(1 phút 15 giây, Tính) LBR là bước hậu xử lý, không đụng vào mô hình SED. Nó gồm hai mô hình cây tăng cường gradient nhỏ. Bộ tinh chỉnh dự đoán nên dời thời điểm bắt đầu và kết thúc của mỗi hộp bao nhiêu. Bộ chấm lại ước lượng xác suất hộp đó đúng; hộp được giữ nếu vượt ngưỡng.
Cả hai được học bằng học chéo lồng nhau trên 564 bản ghi ngoài mẫu, nên không có rò rỉ nhãn. Cấu hình được ghi trước rồi mới đo tập kiểm tra.
Trên tập kiểm tra, micro tăng từ 0,1806 lên 0,2965, macro từ 0,1366 lên 0,2356; hiệu micro +0,1159 với khoảng tin cậy [+0,0741; +0,1593], không chứa 0. Đây là cải thiện lớn nhất của đề tài.
Từ cùng bộ học, nhóm có hai cấu hình ngưỡng: LBR chính chọn ngưỡng cho F1 cao nhất, là kết quả chính; LBR ứng dụng chọn ngưỡng cho độ phủ cao nhất với độ chính xác theo giao nhau ít nhất 0,6, dùng trong ứng dụng.""")


def tradeoff(deck: Deck) -> None:
    slide = big.page(deck, 2, "Đánh đổi: biên chặt ≠ nghe thêm")
    ui.figure(slide, ui.SLIDE_FIG / "x06_s0009_systems_slide.png", ui.LEFT, 1.3, ui.WIDTH, 4.4)
    stats = [("0,5351", "độ phủ · hệ cơ sở", NAVY), ("0,5108", "độ phủ · LBR chính", RED),
             ("0,8203", "độ phủ · LBR ứng dụng", GREEN)]
    width = ui.WIDTH / 3
    for index, (value, label, color) in enumerate(stats):
        big.stat(slide, ui.LEFT + index * width, 5.72, width, value, label, color=color,
                 value_size=40, label_h=0.45, align=PP_ALIGN.CENTER)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Đây là đánh đổi mà giữa kỳ chưa thấy được vì chưa đo độ phủ sự kiện, tức tỷ lệ sự kiện thật được phát hiện mà không đòi biên khớp chặt.
Hình là một bản ghi thật của tập phát triển, S-0009 (LBR là dự đoán ngoài mẫu). Nhãn gốc có tiếng chim suốt bản ghi, sấm, máy bay và xe chạy qua. Hệ mốc và LBR chính chỉ bắt được vài sự kiện; LBR ứng dụng bắt được tiếng chim và sấm nhưng cũng thêm quạ không có trong nhãn và vẫn bỏ sót xe chạy qua.
Ba số dưới là độ phủ trên tập kiểm tra: LBR chính còn giảm nhẹ, từ 0,5351 xuống 0,5108, dù F1 tăng; F1 theo đoạn và PSDS-2 cũng giảm. Nghĩa là nó đặt biên khớp hơn và bỏ các hộp yếu, chứ không phát hiện thêm sự kiện thật. LBR ứng dụng đi hướng ngược lại: 668 hộp cho 740 sự kiện chuẩn, độ phủ 0,8203, đổi lại độ chính xác theo giao nhau thấp hơn (0,7812 so với 0,9706).""")


# Số trên tập kiểm tra, chép từ Bảng 6.6 và Bảng 6.11 của báo cáo bản gọn (mục 6.3, 6.5).
CHAIN_PANELS = [
    ("F1 sự kiện", [0.1806, 0.2965, 0.2287], 4),
    ("Độ phủ", [0.5351, 0.5108, 0.8203], 4),
    ("nDCG@10", [0.383, 0.404, 0.670], 3),
    ("Trả lời /97", [58, 62, 95], 0),
]


def thesis_claim(deck: Deck) -> None:
    slide = big.page(deck, 2, "Độ phủ quyết định mô tả và truy hồi")
    for index, (name, color) in enumerate(zip(SYSTEMS, [MUTED, BLUE, GREEN], strict=True)):
        big.chip(slide, ui.LEFT + index * 2.55, 1.42, 2.4, 0.5, name, fill=color, size=18)
    gap = 0.18
    width = (ui.WIDTH - gap * 3) / 4
    for index, (name, values, digits) in enumerate(CHAIN_PANELS):
        x = ui.LEFT + index * (width + gap)
        big.card(slide, x, 2.1, width, 3.4, fill=CARD if index == 0 else GREEN_FILL)
        big.bars(slide, x + 0.05, 2.15, width - 0.1, 3.3, SYSTEMS,
                 [_series(name, values, digits, SYSTEM_COLORS)], title=name,
                 label_size=18, gap=40, show_categories=False, headroom=1.3)
    big.chain(slide, ["SED bỏ sót", "Mô tả bỏ sót", "Truy hồi bỏ sót"], ui.LEFT, 5.8,
              ui.WIDTH, 0.8, size=22, fills=[RED, NAVY, NAVY])
    kit.notes(slide, """
(1 phút 15 giây, Tính) Từ đây nhóm rút ra luận điểm của báo cáo cuối. Bốn biểu đồ cho ba hệ, trên tập kiểm tra. Biểu đồ đầu là F1 theo sự kiện: LBR chính cao nhất. Nhưng ba biểu đồ nền xanh, độ phủ sự kiện, nDCG@10 của truy hồi kết hợp và số câu trả lời được trên 97, đều xếp theo cùng thứ tự: LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở.
Lý do nằm ở hàng dưới: bộ sinh có ràng buộc và bộ lọc cứng đều chỉ làm việc trên sự kiện đã lưu. Cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Vậy nên hướng cải tiến có tác dụng là tăng độ phủ, ở SED hoặc ở bước truy hồi, không chỉ tăng F1.""")


def captions(deck: Deck) -> None:
    slide = big.page(deck, 3, "Mô tả: không bịa, vẫn bỏ sót")
    big.card(slide, ui.LEFT, 1.4, 4.3, 5.45)
    big.stat(slide, ui.LEFT + 0.3, 1.5, 3.8, "0", "ảo giác so với danh sách dự đoán",
             color=GREEN, value_size=96, label_h=0.9)
    big.stat(slide, ui.LEFT + 0.3, 4.35, 3.8, "400 → 119", "ký tự: mô tả theo lớp",
             value_size=44, label_h=0.6)
    big.card(slide, 5.05, 1.4, 7.78, 5.45)
    big.bars(slide, 5.15, 1.5, 7.58, 5.3, STORES, [
        _series("Bỏ sót", [0.373, 0.342, 0.415, 0.107], 3, [RED, RED, RED, GREEN]),
    ], title="Bỏ sót so với nhãn gốc · mô tả theo mẫu", label_size=24, gap=55)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Với mô tả, giữa kỳ nhóm mới so với danh sách sự kiện dự đoán; ở mức đó bộ sinh có ràng buộc không bịa, và suy diễn bối cảnh của cách viết tự do (0,259 đến 0,403) về 0.
Điểm mới là so thêm với nhãn gốc, trên tập phát triển. Biểu đồ phải: ở hệ mốc, hệ cơ sở và LBR chính, mô tả theo mẫu bỏ sót 34 đến 42% số lớp có thật; LBR ứng dụng giảm xuống 0,107, nhưng ảo giác so với nhãn gốc lên 0,178 vì nó dự đoán cả lớp sai. Lỗi còn lại của mô tả chủ yếu đến từ SED.
Ngoài ra nhóm thêm mô tả theo lớp, ngắn hơn nhiều (400 xuống 119 ký tự) và có nhãn độ tin cậy thấp; mệnh đề "độ tin cậy thấp" chỉ đúng 17/98, mệnh đề thường đúng 202/228, nên nhãn này mang thông tin thật. Bộ đo cũng được đo lại: khớp người đọc (0,896 / 0,936), nhưng chỉ bắt 62% nguồn âm ngoài hệ lớp, nên ảo giác của cách viết tự do là cận dưới.""")


def retrieval(deck: Deck) -> None:
    slide = big.page(deck, 3, "Truy hồi: lọc cứng → bổ sung")
    big.card(slide, ui.LEFT, 1.4, 7.75, 4.35)
    big.bars(slide, ui.LEFT + 0.1, 1.45, 7.55, 4.25, STORES, [
        _series("Chỉ ngữ nghĩa", [0.526, 0.458, 0.491, 0.630], 3, [BAR_GRAY]),
        _series("Kết hợp", [0.415, 0.383, 0.404, 0.670], 3, [BLUE]),
    ], title="nDCG@10, tập kiểm tra", legend=True, label_size=17, gap=60, cat_size=17)
    big.chain(slide, ["Lọc cứng", "Bù gần nghĩa"], ui.LEFT, 6.0, 7.75, 0.8, size=22,
              fills=[NAVY, GREEN])
    x = 8.6
    big.card(slide, x, 1.4, 4.23, 2.6)
    big.stat(slide, x + 0.3, 1.5, 3.7, "349 / 705", "cặp liên quan bị lọc mất\n(kho hệ cơ sở)",
             color=RED, value_size=46, label_h=0.95)
    big.card(slide, x, 4.2, 4.23, 2.65)
    big.stat(slide, x + 0.3, 4.3, 3.7, "+0,041…+0,097", "bổ sung hơn chỉ ngữ nghĩa,\ncả 4 kho",
             color=GREEN, value_size=32, label_h=0.95)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Ở truy hồi, câu hỏi gốc là truy hồi kết hợp (lọc cứng rồi xếp theo ngữ nghĩa) có tốt hơn từng thành phần không. Biểu đồ trái: không, ở ba kho có độ phủ thấp; kết hợp thấp hơn chỉ ngữ nghĩa từ 0,075 đến 0,111. Riêng kho LBR ứng dụng thì đảo lại, 0,670 so với 0,630.
Lý do: ở kho hệ cơ sở, 349 trên 705 cặp liên quan bị bộ lọc loại vì SED không dự đoán đủ lớp; ở kho LBR ứng dụng còn 127.
Cải tiến sau giữa kỳ là chế độ bổ sung, hàng dưới: giữ kết quả thỏa bộ lọc ở đầu danh sách, rồi bù cho đủ bằng kết quả gần nghĩa. Nó cao hơn chỉ ngữ nghĩa +0,041 đến +0,097 ở cả bốn kho, mọi khoảng tin cậy không chứa 0. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên câu trả lời chỉ khẳng định trên phần thỏa bộ lọc, giao diện tách hai phần này.""")


def application(deck: Deck) -> None:
    slide = big.page(deck, 4, "Ứng dụng web: chạy trên CPU")
    ui.figure(slide, ui.SHOTS / "01-overview.png", ui.LEFT, 1.4, 8.1, 5.45)
    x = 8.95
    stats = [("3,89 s", "xử lý một bản ghi", NAVY), ("0,22 s", "một truy vấn", NAVY),
             ("691 / 692", "sự kiện khớp hệ đã đo", GREEN)]
    for index, (value, label, color) in enumerate(stats):
        y = 1.4 + index * 1.85
        big.card(slide, x, y, 3.88, 1.7)
        big.stat(slide, x + 0.25, y + 0.05, 3.45, value, label, color=color, value_size=44,
                 label_h=0.5)
    kit.notes(slide, """
(1 phút, Tính) Ứng dụng được thiết kế lại đầu tháng 12. Màn hình chính: dòng thời gian có sóng âm và các làn gom theo năm họ lớp, mô tả mỗi câu một dòng, và bảng sự kiện. Câu trả lời có chip thời gian, bấm là nghe đúng đoạn đó; kết quả gần nghĩa để riêng. Người dùng sửa được bộ lọc trước khi tìm.
Ứng dụng phục vụ LBR ứng dụng vì cần ít bỏ sót. Trên CPU, trung vị 3,89 giây cho một lần tải lên và phân tích (p95 11,96 giây), truy vấn kết hợp 0,22 giây. Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: 691 trên 692 sự kiện khớp trên GPU. Mức khớp trên CPU chưa đo.""")


def report_changes(deck: Deck) -> None:
    slide = big.page(deck, 4, "Báo cáo: bản gọn là bản chính")
    ui.figure(slide, ui.GON / "o01_system_overview.png", ui.LEFT, 1.4, 7.4, 5.45)
    x = 8.25
    big.card(slide, x, 1.4, 2.2, 1.75)
    big.stat(slide, x + 0.2, 1.45, 1.9, "134", "trang", value_size=54, label_h=0.4)
    big.card(slide, x + 2.38, 1.4, 2.2, 1.75)
    big.stat(slide, x + 2.58, 1.45, 1.9, "14", "biểu đồ mới", value_size=54, label_h=0.4)
    chips = [("Luận điểm: độ phủ", NAVY), ("Thuật ngữ thống nhất", NAVY),
             ("Bỏ khẳng định “lần đầu”", NAVY), ("QCVN 26:2025", GREEN)]
    for index, (label, fill) in enumerate(chips):
        big.chip(slide, x, 3.4 + index * 0.88, 4.58, 0.72, label, fill=fill, size=20)
    kit.notes(slide, """
(1 phút, Phát) Về báo cáo: nhóm làm bản gọn và dùng nó làm bản chính, 134 trang, với 14 biểu đồ mới vẽ từ kết quả đã khóa. Hình bên trái là Hình 1.1 tổng quan hệ thống, vẽ lại kiểu bài báo; nhóm cũng thêm Hình 4.2 chuỗi phép tính.
Thay đổi chính: luận điểm viết lại quanh độ phủ sự kiện (mục 2.2.3), có bảng nối câu hỏi, chỉ số và bảng kết quả (mục 4.8); thuật ngữ Việt hóa và thống nhất, mỗi khái niệm một tên; văn liệu được tra lại nên các đóng góp 2 và 3 được trình bày là áp dụng và mở rộng (ECHO, TAC), không còn khẳng định "lần đầu".
Nhóm cũng nối đề tài với QCVN 26:2025/BNNMT về tiếng ồn, nhưng chỉ ở mức công cụ sàng lọc nguồn âm, không đo mức âm. Về minh bạch: sổ test 42 lượt SED, hạn chế gộp vào Chương 7, khai báo dùng AI ở Phụ lục D.""")


COMPARE = [
    ("F1 micro", [0.164, 0.297], ["0,164", "0,297"]),
    ("Sự kiện /740", [295, 668], ["295", "668"]),
    ("nDCG@10", [0.415, 0.670], ["0,415", "0,670"]),
    ("Trả lời /97", [65, 95], ["65", "95"]),
]
GOALS = [
    ("Dữ liệu", "Đạt"), ("Phân loại", "Đạt"), ("SED", "Một phần"), ("DataSEC", "Âm tính"),
    ("Mô tả", "Đạt"), ("Truy hồi", "Một phần"), ("Ứng dụng", "Có giới hạn"),
]
GOAL_FILL = {"Đạt": GREEN, "Một phần": YELLOW, "Âm tính": BLUE, "Có giới hạn": MUTED}


def compare(deck: Deck) -> None:
    slide = big.page(deck, 5, "Giữa kỳ → hiện tại")
    gap = 0.18
    width = (ui.WIDTH - gap * 3) / 4
    for index, (name, values, labels) in enumerate(COMPARE):
        x = ui.LEFT + index * (width + gap)
        big.card(slide, x, 1.4, width, 3.45)
        big.bars(slide, x + 0.05, 1.45, width - 0.1, 3.35, ["Giữa kỳ", "Hiện tại"],
                 [Series(name, values, labels, [BAR_GRAY, BLUE])], title=name,
                 label_size=22, gap=45, headroom=1.3)
    big.heading(slide, ui.LEFT, 5.0, 6.0, "Bảy mục tiêu")
    width = (ui.WIDTH - 0.12 * 6) / 7
    for index, (goal, level) in enumerate(GOALS):
        x = ui.LEFT + index * (width + 0.12)
        fill = GOAL_FILL[level]
        big.chip(slide, x, 5.55, width, 0.62, goal, fill=fill, color=NAVY if fill == YELLOW else WHITE,
                 size=18)
        kit.text(slide, x, 6.22, width, 0.45, level, size=17, bold=True, color=MUTED,
                 align=PP_ALIGN.CENTER)
    kit.notes(slide, """
(1 phút, Phát) Bốn biểu đồ tóm lại giữa kỳ so với hiện tại, đều trên tập kiểm tra. F1 theo sự kiện micro gần gấp đôi, 0,164 lên 0,297 với LBR chính (macro 0,121 lên 0,236). Số sự kiện dự đoán trên 740 tăng từ 295 lên 668 với LBR ứng dụng; truy hồi kết hợp từ 0,415 lên 0,670 và số câu trả lời được từ 65 lên 95 trên 97, cũng với LBR ứng dụng. Hai điều nhóm cũng phải nói: PSDS-2 giảm khi thêm LBR (0,745 xuống 0,612), và kết quả về DataSEC giữ nguyên là âm tính.
Hàng dưới là mức đạt bảy mục tiêu: bốn đạt (dữ liệu, phân loại 22 lớp với macro-F1 0,8466, mô tả, và đo chuyển giao DataSEC với kết quả âm tính), hai một phần (SED mới khoảng 51% mức đồng thuận giữa hai lần gán nhãn; truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho), và ứng dụng đạt nhưng có giới hạn: chạy CPU, chưa thử với người dùng thật.""")


def limits(deck: Deck) -> None:
    slide = big.page(deck, 5, "Giới hạn · Xin ý kiến thầy")
    width = (ui.WIDTH - 0.33) / 2
    big.card(slide, ui.LEFT, 1.4, width, 5.45)
    big.heading(slide, ui.LEFT + 0.35, 1.6, width - 0.7, "Giới hạn", color=RED, size=26)
    big.bullets(slide, ui.LEFT + 0.35, 2.55, width - 0.7, [
        "LBR: F1 đoạn, PSDS-2 giảm",
        "Hệ cơ sở ≈ hệ mốc",
        "Chỉ 139 bản ghi kiểm tra",
        "Chưa có dữ liệu Việt Nam",
    ], size=24, step=0.95, color=RED)
    x = ui.LEFT + width + 0.33
    big.card(slide, x, 1.4, width, 5.45)
    big.heading(slide, x + 0.35, 1.6, width - 0.7, "Xin ý kiến thầy", color=BLUE, size=26)
    big.bullets(slide, x + 0.35, 2.55, width - 0.7, [
        "Cách nêu kết quả chính",
        "Khai báo AI (Phụ lục D)",
        "Thời lượng bảo vệ",
    ], size=24, step=0.95, color=BLUE, mark="?")
    kit.notes(slide, """
(1 phút, Phát) Cuối cùng là các giới hạn nhóm sẽ nói thẳng trước hội đồng. LBR có đánh đổi: F1 theo đoạn 0,726 xuống 0,597, PSDS-2 0,745 xuống 0,612. Hệ cơ sở hơn hệ mốc chưa có ý nghĩa thống kê: +0,016, khoảng tin cậy [−0,013; +0,050]. Tập kiểm tra chỉ 139 bản ghi nên khoảng tin cậy rộng, và LBR chưa kiểm trên bộ dữ liệu khác. Chưa thử trên bản ghi thu tại Việt Nam; tập 19 lớp chỉ là lọc lớp trên DataSED. Hai bộ phận đo cũng có lỗi riêng: bộ đo ảo giác chỉ bắt 62% nguồn âm ngoài hệ lớp, bộ phân tích câu hỏi đúng hoàn toàn 0,855.
Nhóm xin ý kiến thầy ba điểm. Một, trước hội đồng nhóm định nêu LBR chính là kết quả chính và LBR ứng dụng là cấu hình cho ứng dụng: thầy thấy cách trình bày này đã ổn chưa? Hai, mức chi tiết của phần khai báo dùng AI ở Phụ lục D. Ba, thời lượng trình bày và số slide cho buổi bảo vệ.
Phần nhóm còn tự làm là hoàn thiện hồ sơ: nhật ký tuần 5–7 và 9, nơi, ngày, chữ ký ở Lời cảm ơn, sửa khai báo AI theo đúng thực tế. Nhóm không huấn luyện lại và không mở thêm tập kiểm tra. Em xin cảm ơn thầy.""")


SLIDES = [cover, midterm, timeline, selection, diagnosis, lbr, tradeoff, thesis_claim, captions,
          retrieval, application, report_changes, compare, limits]


def build_slides(deck: Deck) -> None:
    for make in SLIDES:
        make(deck)


__all__ = ["CHAIN_PANELS", "COMPARE", "FOOTER", "SECTIONS", "TOTAL", "build_slides",
           "READ_FILL", "RED_FILL", "GREEN_FILL", "SOFT"]

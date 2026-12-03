# ruff: noqa: E501  (nội dung slide: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ slide 1: báo cáo GVHD các kết quả mới từ sau giữa kỳ (10/2026) đến nay.

Mọi số chép từ bản gọn `report/Khoa_luan_environmental_audio_rag_ban_gon.docx` hoặc bản tóm tắt
`report/tom_tat_ket_qua.docx`; `scripts.thesis_slides.check_numbers` đối chiếu lại.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import ui
from scripts.thesis_slides.ui import (
    BLUE,
    GRAY,
    GREEN,
    GREEN_FILL,
    NAVY,
    READ_FILL,
    RED,
    RED_FILL,
    SOFT,
    WHITE,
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


def cover(deck: Deck) -> None:
    ui.cover(deck, INFO, """
Mở đầu (30 giây, Phát). Chào thầy. Lần giữa kỳ nhóm đã báo cáo hệ thống và các kết quả ban đầu, nên lần này nhóm chỉ trình bày những gì mới từ sau giữa kỳ: cách chọn hệ thống mới, bước LBR, phát hiện về độ phủ sự kiện, các thay đổi ở mô tả, truy hồi, ứng dụng và báo cáo. Cuối buổi nhóm xin ý kiến thầy về vài điểm trước khi bảo vệ. Khoảng 12 phút.""")


def midterm(deck: Deck) -> None:
    slide = deck.content(1, "Giữa kỳ dừng ở đâu: số thấp, và lỗi chặn cả hệ thống")
    ui.tiles(slide, [
        ("0,164", "F1 theo sự kiện micro của hệ mốc trên tập kiểm tra (macro 0,121)", NAVY),
        ("295 / 740", "sự kiện dự đoán so với sự kiện chuẩn: bỏ sót nhiều", RED),
        ("−0,003", "thêm DataSEC cho SED (C − B); KTC [−0,025; +0,020] chứa 0", GRAY),
        ("0,415", "nDCG@10 truy hồi kết hợp, thấp hơn chỉ ngữ nghĩa (0,526)", RED),
    ], ui.LEFT, 1.32, 4.6, 3.5, cols=2, value_size=24, size=12)
    ui.simple_table(slide, ["Phát hiện lúc giữa kỳ", "Số đo", "Việc làm tiếp"], [
        ["Thêm DataSEC không giúp SED", "Hiệu −0,003 [−0,025; +0,020]", "Dồn sức vào SED"],
        ["Lỗi chính là biên và bỏ sót", "886 sự kiện: 112 khớp, 417 lệch biên, 357 bỏ sót", "Sửa biên (LBR), tăng độ phủ"],
        ["Chọn theo tập phát triển không ổn", "Ngưỡng riêng từng lớp giảm 39–48% sang tập kiểm tra", "Chọn trên dự đoán ngoài mẫu"],
        ["F1 theo sự kiện thấp", "Micro 0,164; macro 0,121", "Hệ cơ sở, LBR"],
        ["Mô tả, truy hồi bị chặn bởi bỏ sót", "Kết hợp 0,415 < chỉ ngữ nghĩa 0,526", "Độ phủ sự kiện, truy hồi bổ sung"],
    ], 5.3, 1.32, 7.53, widths=[2.6, 3.0, 2.2], size=12, row_h=0.56)
    kit.text(slide, ui.LEFT, 5.0, 12.0, 0.34,
             "Tên gọi dùng từ báo cáo cuối (hệ mốc là hệ đã khóa ở giữa kỳ)", size=13,
             bold=True, color=GRAY)
    names = [("f2", "hệ mốc"), ("B0", "hệ cơ sở"), ("V2", "LBR chính"), ("V3", "LBR ứng dụng")]
    for index, (old, new) in enumerate(names):
        left = ui.LEFT + index * 3.1
        ui.pill(slide, left, 5.4, 0.62, 0.38, old, fill="C3CBD6", color=NAVY, size=12)
        kit.text(slide, left + 0.7, 5.4, 2.35, 0.38, "→ " + new, size=13, color=NAVY,
                 bold=True, anchor=MSO_ANCHOR.MIDDLE)
    ui.takeaway(slide, "Sau giữa kỳ nhóm dồn sức vào SED: lỗi biên và bỏ sót chặn cả mô tả lẫn truy hồi.")
    kit.notes(slide, """
(1 phút, Phát) Đây là chỗ giữa kỳ dừng lại. Hệ khóa lúc đó, từ báo cáo cuối gọi là hệ mốc, có F1 theo sự kiện micro 0,164 trên tập kiểm tra và chỉ dự đoán 295 sự kiện cho 740 sự kiện chuẩn. Thêm DataSEC không giúp SED. Truy hồi kết hợp còn thấp hơn truy hồi chỉ theo ngữ nghĩa.
Bảng bên phải là năm phát hiện và việc nhóm làm tiếp cho từng cái. Hàng dưới là bảng đổi tên: thầy sẽ thấy tên mới trong báo cáo cuối, ví dụ f2 nay là hệ mốc, B0 là hệ cơ sở, V2 và V3 là hai cấu hình LBR.""")


TIMELINE = [
    ("08–14/10", "Giai đoạn O", "Tối ưu SED; chọn bằng dự đoán ngoài mẫu trên 564 bản ghi"),
    ("14/10", "Khóa hệ cơ sở", "Đo tập kiểm tra một lần: micro 0,1806"),
    ("08/11", "Giai đoạn P", "4 ứng viên tăng phát hiện, không ứng viên nào vượt hệ cơ sở"),
    ("09–10/11", "LBR", "Chẩn đoán lỗi, ghi trước cấu hình rồi đo tập kiểm tra: 0,2965"),
    ("11/11", "Văn liệu", "Rút các khẳng định “lần đầu”; viết báo cáo cuối"),
    ("23–24/11", "Rà soát độc lập", "Truy hồi bổ sung, mô tả theo lớp, QCVN 26:2025"),
    ("27/11–03/12", "Bản gọn", "Bản chính 134 trang, 14 biểu đồ mới, giao diện mới"),
]


def timeline(deck: Deck) -> None:
    slide = deck.content(1, "Tám tuần sau giữa kỳ: từ tối ưu SED đến bản báo cáo gọn")
    step = ui.WIDTH / len(TIMELINE)
    ui.line(slide, ui.LEFT + 0.2, 1.72, ui.RIGHT - 0.2, 1.72, color="C3CBD6", width=3)
    for index, (date, head, body) in enumerate(TIMELINE):
        left = ui.LEFT + index * step
        color = GREEN if head == "LBR" else NAVY
        ui.pill(slide, left + 0.08, 1.52, step - 0.16, 0.4, date, fill=color, size=12)
        kit.text(slide, left + 0.06, 2.05, step - 0.12, 0.36, head, size=13.5, bold=True,
                 color=color, align=PP_ALIGN.CENTER)
        kit.text(slide, left + 0.06, 2.42, step - 0.12, 1.45, body, size=12,
                 align=PP_ALIGN.CENTER)
    ui.figure(slide, ui.GON / "r12_run_timeline.png", ui.LEFT, 3.95, 6.6, 2.95,
              "Hình PL.1: số lần chạy theo ngày và loại")
    ui.tiles(slide, [
        ("218", "lần chạy được lưu trong ml/runs, mỗi lần có manifest", NAVY),
        ("42", "lượt đánh giá SED trên tập kiểm tra, đều ghi vào sổ test", NAVY),
        ("1 lần", "mỗi cấu hình đã khóa chỉ đo trên tập kiểm tra một lần", GREEN),
    ], 7.35, 4.05, 5.48, 2.8, cols=1, value_size=22, size=12.5, gap=0.12)
    kit.notes(slide, """
(1 phút, Phát) Tám tuần qua chia thành bảy chặng. Tháng 10 là giai đoạn O: tối ưu SED và đổi cách chọn hệ thống sang dự đoán ngoài mẫu; hệ cơ sở được khóa ngày 14/10. Đầu tháng 11 nhóm thử thêm bốn hướng tăng phát hiện, không hướng nào vượt. Ngày 9 và 10/11 nhóm chẩn đoán lỗi và làm LBR, đây là cải thiện lớn nhất. Phần còn lại là tra văn liệu, rà soát độc lập, cải thiện truy hồi và mô tả, và viết lại báo cáo thành bản gọn.
Biểu đồ dưới đếm 218 lần chạy theo ngày. Mọi lượt chạm tập kiểm tra đều được ghi sổ: 42 lượt cho SED, và mỗi cấu hình đã khóa chỉ được đo một lần.""")


def oof_grid(slide, x, y, w, h) -> None:
    """Lưới 5 phần × 5 lượt: ô xanh là phần được dự đoán bởi mô hình chưa thấy nó."""
    gap = 0.06
    cell_w = (w - 0.9 - gap * 4) / 5
    cell_h = (h - 0.4 - gap * 4) / 5
    for col in range(5):
        kit.text(slide, x + 0.9 + col * (cell_w + gap), y, cell_w, 0.32, f"Phần {col + 1}",
                 size=11, color=GRAY, align=PP_ALIGN.CENTER)
    for row in range(5):
        top = y + 0.38 + row * (cell_h + gap)
        kit.text(slide, x, top, 0.86, cell_h, f"Lượt {row + 1}", size=11, color=GRAY,
                 anchor=MSO_ANCHOR.MIDDLE)
        for col in range(5):
            held = row == col
            kit.box(slide, x + 0.9 + col * (cell_w + gap), top, cell_w, cell_h,
                    fill=BLUE if held else "DCE3EC", line=None)
            if held:
                kit.text(slide, x + 0.9 + col * (cell_w + gap), top, cell_w, cell_h,
                         "dự đoán", size=10, color=WHITE, align=PP_ALIGN.CENTER,
                         anchor=MSO_ANCHOR.MIDDLE)


def selection(deck: Deck) -> None:
    slide = deck.content(2, "Hệ cơ sở: chọn trên dự đoán ngoài mẫu, không chọn theo tập phát triển")
    ui.panel(slide, ui.LEFT, 1.32, 4.75, 2.0, "Vì sao đổi cách chọn", [
        "Tập phát triển chỉ 134 bản ghi: ba ứng viên vượt vòng sàng lọc trên nó đều thua khi đo lại trên dữ liệu lớn hơn",
        "Ngưỡng riêng từng lớp giảm 39–48% khi sang tập kiểm tra",
    ], size=12.5)
    kit.text(slide, ui.LEFT, 3.45, 4.75, 0.34, "Kiểm chứng chéo 5 phần trên 564 bản ghi", size=13,
             bold=True, color=NAVY)
    oof_grid(slide, ui.LEFT, 3.8, 4.75, 2.36)
    ui.figure(slide, ui.GON / "c02_oof_candidates.png", 5.45, 1.32, 7.38, 3.62,
              "Hình 6.5: hiệu so với hệ cơ sở trên dự đoán ngoài mẫu, KTC 95%")
    ui.tiles(slide, [
        ("0,2342", "micro ngoài mẫu của hệ cơ sở: 5 mô hình, cửa sổ chồng 5 s", NAVY),
        ("0,1806", "tập kiểm tra; hơn hệ mốc +0,0164 [−0,0128; +0,0495], KTC chứa 0", GRAY),
        ("7 hướng", "huấn luyện thêm, hiệu −0,0290 đến +0,0002: không hướng nào vượt", RED),
    ], 5.45, 5.02, 7.38, 1.15, cols=3, value_size=20, size=11.5)
    ui.takeaway(slide, "Trên cùng 564 bản ghi ngoài mẫu, chỉ LBR vượt hệ cơ sở với KTC không chứa 0.")
    kit.notes(slide, """
(1 phút 15 giây, Phát) Thay đổi phương pháp quan trọng đầu tiên là cách chọn hệ thống. Giữa kỳ nhóm chọn trên tập phát triển 134 bản ghi; sau đó thấy cách này quá nhiễu, ba ứng viên qua vòng sàng lọc đều thua khi đo lại trên dữ liệu lớn hơn.
Nên nhóm gộp tập huấn luyện và phát triển thành 564 bản ghi, chia 5 phần; mỗi bản ghi được dự đoán bởi mô hình chưa học nó, như lưới bên trái. Mọi ứng viên được so trên cùng các dự đoán ngoài mẫu này bằng bootstrap ghép cặp.
Hệ cơ sở đạt 0,2342 ngoài mẫu và 0,1806 trên tập kiểm tra; hơn hệ mốc nhưng khoảng tin cậy chứa 0, nên nhóm không gọi là tốt hơn. Bảy hướng huấn luyện thêm (Frame-MobileNet có transformer, BEATs, chưng cất, tăng cường...) đều nằm trong nhiễu. Chỉ các biến thể LBR ở dưới cùng vượt rõ.""")


def diagnosis(deck: Deck) -> None:
    slide = deck.content(2, "Chẩn đoán: mô hình nghe thấy, nhưng hộp bị mất ở hậu xử lý")
    ui.figure(slide, ui.GON / "r05_fn_breakdown.png", ui.LEFT, 1.32, 7.9, 3.15,
              "Hình 4.3: 2.702 sự kiện bị bỏ sót của hệ cơ sở, ngoài mẫu")
    ui.figure(slide, ui.GON / "c11_onset_bias.png", 8.6, 1.32, 4.23, 3.15,
              "Hình 4.4: lệch bắt đầu theo lớp")
    ui.tiles(slide, [
        ("2.702", "trên 3.294 sự kiện bị bỏ sót (hệ cơ sở, 564 bản ghi ngoài mẫu)", RED),
        ("789", "trong 1.477 sự kiện không có hộp cùng lớp, mô hình vẫn cho xác suất ≥ 0,9", NAVY),
        ("−1,5 s", "trung vị lệch bắt đầu của lớp dài: hộp mở sớm có hệ thống", NAVY),
        ("0,4641", "trần nếu sửa biên ±1 s bằng nhãn (oracle), so với 0,2342", GREEN),
    ], ui.LEFT, 4.6, ui.WIDTH, 1.55, cols=4, value_size=24, size=12)
    ui.takeaway(slide, "Lỗi có hệ thống nằm sau mô hình → học để sửa biên và chấm lại hộp, không cần huấn luyện lại SED.")
    kit.notes(slide, """
(1 phút 15 giây, Phát) Trước khi thử thêm mô hình, nhóm đếm lại lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu. 2.702 trên 3.294 sự kiện bị bỏ sót. Biểu đồ trái chia các ca bỏ sót theo kiểu: nhiều nhất là không có hộp nào, rồi đến lệch biên đầu.
Điểm quan trọng ở cột phải của biểu đồ: trong 1.477 sự kiện không có hộp cùng lớp, 789 sự kiện mô hình vẫn cho xác suất từ 0,9 trở lên. Tức là mô hình đã nghe thấy, chỉ là bước biến xác suất thành hộp làm mất. Hình bên phải cho thấy lỗi biên có hướng: lớp dài như tàu hỏa, máy bay phản lực bị mở sớm khoảng 1,5 giây.
Nếu sửa biên trong khoảng 1 giây bằng chính nhãn, F1 lên 0,4641. Đây là trần để biết có đáng làm không; từ đó nhóm làm LBR.""")


def lbr(deck: Deck) -> None:
    slide = deck.content(2, "LBR: hai bộ học nhỏ sửa biên và chấm lại từng hộp")
    steps = [
        ("Hộp và xác suất của hệ cơ sở", "Đầu ra của 5 mô hình, chưa đổi", GRAY),
        ("Bộ tinh chỉnh", "Dự đoán độ dời bắt đầu và kết thúc cho từng hộp (cây tăng cường gradient)", BLUE),
        ("Bộ chấm lại", "Ước lượng xác suất hộp đúng từ đặc trưng hộp và độ dời", BLUE),
    ]
    top = 1.36
    for index, (head, body, color) in enumerate(steps):
        y = top + index * 1.2
        kit.box(slide, ui.LEFT, y, 5.6, 0.95, fill=WHITE, line=color, rounded=True)
        kit.box(slide, ui.LEFT, y, 0.1, 0.95, fill=color, line=None)
        kit.text(slide, ui.LEFT + 0.25, y + 0.06, 5.2, 0.34, head, size=13.5, bold=True,
                 color=color)
        kit.text(slide, ui.LEFT + 0.25, y + 0.42, 5.2, 0.5, body, size=12)
        if index < len(steps) - 1:
            kit.text(slide, ui.LEFT + 2.6, y + 0.93, 0.4, 0.3, "▼", size=12, color=GRAY,
                     align=PP_ALIGN.CENTER)
    y = top + 3 * 1.2
    ui.pill(slide, ui.LEFT, y, 2.72, 0.62, "LBR chính: ngưỡng cho F1 cao nhất", fill=BLUE,
            size=12)
    ui.pill(slide, ui.LEFT + 2.88, y, 2.72, 0.62, "LBR ứng dụng: độ phủ cao nhất, độ chính xác ≥ 0,6",
            fill=GREEN, size=12)
    kit.text(slide, ui.LEFT, y + 0.72, 5.6, 0.9,
             "Học chéo lồng nhau trên 564 bản ghi ngoài mẫu: không bộ học nào được áp lên phần nó đã học. Cấu hình ghi trước, rồi mới đo tập kiểm tra.",
             size=11.5, color=GRAY, italic=True)
    ui.figure(slide, ui.GON / "c01_main_differences.png", 6.35, 1.32, 6.48, 3.45,
              "Hình 6.17: các hiệu chính, KTC 95%")
    ui.tiles(slide, [
        ("0,1806 → 0,2965", "micro, tập kiểm tra; +0,1159 [+0,0741; +0,1593]", BLUE),
        ("0,1366 → 0,2356", "macro, tập kiểm tra", BLUE),
    ], 6.35, 4.88, 6.48, 1.25, cols=2, value_size=20, size=12)
    ui.takeaway(slide, "LBR là cải thiện lớn nhất của đề tài: +0,1159 trên tập kiểm tra, KTC không chứa 0.")
    kit.notes(slide, """
(1 phút 15 giây, Tính) LBR là bước hậu xử lý, không đụng vào mô hình SED. Nó gồm hai mô hình cây tăng cường gradient nhỏ. Bộ tinh chỉnh dự đoán nên dời thời điểm bắt đầu và kết thúc của mỗi hộp bao nhiêu. Bộ chấm lại ước lượng xác suất hộp đó đúng; hộp được giữ nếu vượt ngưỡng.
Cả hai được học bằng học chéo lồng nhau trên 564 bản ghi ngoài mẫu, nên không có rò rỉ nhãn. Từ cùng bộ học, nhóm có hai cấu hình ngưỡng: LBR chính chọn ngưỡng cho F1 cao nhất, là kết quả chính; LBR ứng dụng chọn ngưỡng cho độ phủ cao nhất với độ chính xác theo giao nhau ít nhất 0,6, dùng trong ứng dụng.
Trên tập kiểm tra, micro tăng từ 0,1806 lên 0,2965, macro từ 0,1366 lên 0,2356. Biểu đồ phải đặt hiệu này cạnh các hiệu khác: hai hàng LBR ở dưới là các hiệu duy nhất nằm hẳn bên phải số 0.""")


def tradeoff(deck: Deck) -> None:
    slide = deck.content(2, "Đánh đổi: LBR chính khớp biên hơn, nhưng không bắt thêm sự kiện")
    ui.figure(slide, ui.SLIDE_FIG / "x02_s0009_systems.png", ui.LEFT, 1.32, 6.55, 4.84,
              "Bản ghi S-0009, tập phát triển; LBR: dự đoán ngoài mẫu")
    ui.simple_table(slide, ["Tập kiểm tra", "Hệ cơ sở", "LBR chính", "LBR ứng dụng"], [
        ["F1 sự kiện, micro", "0,1806", "**0,2965**", "0,2287"],
        ["Số hộp / 740", "345", "373", "668"],
        ["Độ phủ sự kiện", "0,5351", "0,5108", "**0,8203**"],
        ["Độ chính xác giao nhau", "**0,9706**", "0,9545", "0,7812"],
        ["F1 theo đoạn 1 s", "0,7260", "0,5965", "**0,7821**"],
        ["PSDS-2 (lưới log)", "**0,7452**", "0,6116", "0,6167"],
    ], 7.25, 1.32, 5.58, widths=[2.2, 1.1, 1.1, 1.18], size=12, row_h=0.44)
    ui.note_box(slide, 7.25, 4.42, 5.58, 1.76, "Hai cấu hình cho hai mục đích", [
        "LBR chính: khi cần biên khớp chặt (kết quả chính)",
        "LBR ứng dụng: khi cần ít bỏ sót (dùng trong ứng dụng)",
        "Trên S-0009, LBR ứng dụng bắt tiếng chim và sấm, nhưng thêm quạ không có trong nhãn và vẫn sót xe chạy qua",
    ], size=12)
    ui.takeaway(slide, "Độ phủ sự kiện của LBR chính còn giảm (0,5351 → 0,5108): đúng hơn về biên, không “nghe” thêm.")
    kit.notes(slide, """
(1 phút 15 giây, Tính) Đây là đánh đổi mà giữa kỳ chưa thấy được vì chưa đo độ phủ sự kiện, tức tỷ lệ sự kiện thật được phát hiện mà không đòi biên khớp chặt.
Bảng phải: LBR chính có F1 theo sự kiện cao nhất nhưng độ phủ còn giảm nhẹ, F1 theo đoạn và PSDS-2 giảm. Nghĩa là nó đặt biên khớp hơn và bỏ các hộp yếu, chứ không phát hiện thêm sự kiện thật. LBR ứng dụng đi hướng ngược lại: 668 hộp cho 740 sự kiện chuẩn, độ phủ 0,8203, đổi lại độ chính xác theo giao nhau thấp hơn.
Hình trái là một bản ghi thật của tập phát triển: nhãn gốc có tiếng chim suốt bản ghi, sấm, máy bay và xe. Hệ mốc và LBR chính chỉ bắt được vài sự kiện; LBR ứng dụng bắt được tiếng chim và sấm nhưng cũng thêm quạ không có trong nhãn và vẫn bỏ sót xe chạy qua.""")


def thesis_claim(deck: Deck) -> None:
    slide = deck.content(2, "Luận điểm mới: mô tả và truy hồi đi theo độ phủ, không theo F1")
    ui.figure(slide, ui.SLIDE_FIG / "x03_coverage_chain.png", ui.LEFT, 1.32, ui.WIDTH, 3.72,
              "Tập kiểm tra; số từ Bảng 6.6, 6.7 và 6.11 của bản gọn")
    ui.flow(slide, [
        ("SED bỏ sót một sự kiện", "Hộp không có trong danh sách sự kiện đã lưu", RED),
        ("Mô tả bỏ sót theo", "Bộ sinh ràng buộc không được thêm nguồn âm ngoài danh sách", NAVY),
        ("Truy hồi bỏ sót theo", "Bộ lọc cứng chỉ trả bản ghi có sự kiện đã lưu thỏa điều kiện", NAVY),
    ], ui.LEFT, 5.13, ui.WIDTH, 1.05, size=12, head_size=13)
    ui.takeaway(slide, "Muốn mô tả và câu trả lời đúng hơn thì phải tăng độ phủ sự kiện, ở SED hoặc ở bước truy hồi.",
                y=6.3, h=0.58)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Từ đây nhóm rút ra luận điểm của báo cáo cuối. Biểu đồ có bốn cột cho ba hệ. Cột đầu là F1 theo sự kiện: LBR chính cao nhất. Nhưng ba cột sau, độ phủ sự kiện, nDCG của truy hồi kết hợp và số câu trả lời được, đều xếp theo cùng thứ tự: LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở.
Lý do nằm ở hàng dưới: bộ sinh có ràng buộc và bộ lọc cứng đều chỉ làm việc trên sự kiện đã lưu. Cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Vậy nên hướng cải tiến có tác dụng là tăng độ phủ, không chỉ tăng F1.""")


def captions(deck: Deck) -> None:
    slide = deck.content(3, "Mô tả: không bịa so với dự đoán, nhưng vẫn bỏ sót so với nhãn gốc")
    ui.figure(slide, ui.GON / "c07_caption_vs_gt.png", ui.LEFT, 1.32, 6.4, 4.86,
              "Hình 6.11: ảo giác và bỏ sót, hai mức so sánh (tập phát triển)")
    ui.tiles(slide, [
        ("0,259–0,403 → 0", "suy diễn bối cảnh: mô tả tự do → mô tả có ràng buộc", GREEN),
        ("34–42%", "số lớp có thật vẫn bị bỏ sót so với nhãn gốc (hệ mốc, hệ cơ sở, LBR chính)", RED),
    ], 7.1, 1.32, 5.73, 1.45, cols=2, value_size=19, size=11.5)
    ui.panel(slide, 7.1, 2.9, 5.73, 3.28, "Mới sau giữa kỳ", [
        "Chấm hai mức: so với danh sách dự đoán (lỗi bộ sinh) và so với nhãn gốc (đúng với âm thanh)",
        "LBR ứng dụng, theo mẫu: bỏ sót so với nhãn gốc còn 0,107, nhưng ảo giác 0,178 (dự đoán sai lớp)",
        "Mô tả theo lớp có rào đón: 400 → 119 ký tự; mệnh đề “độ tin cậy thấp” chỉ đúng 17/98, mệnh đề thường đúng 202/228",
        "Bộ đo: khớp người đọc trên 60 mô tả (0,896 / 0,936), nhưng chỉ bắt 62% nguồn âm ngoài hệ lớp",
    ], size=13)
    ui.takeaway(slide, "Lỗi còn lại của mô tả chủ yếu đến từ SED; LBR ứng dụng giảm bỏ sót vì tăng độ phủ.")
    kit.notes(slide, """
(1 phút 15 giây, Tính) Với mô tả, giữa kỳ nhóm mới so với danh sách sự kiện dự đoán; ở mức đó bộ sinh có ràng buộc không bịa, và suy diễn bối cảnh của cách viết tự do (0,259 đến 0,403) về 0.
Điểm mới là so thêm với nhãn gốc. Hình trái: chấm rỗng là so với dự đoán, chấm đặc là so với nhãn gốc. Ở hệ mốc, hệ cơ sở và LBR chính, bỏ sót so với nhãn gốc 34 đến 42% số lớp; LBR ứng dụng giảm xuống 0,107 nhưng ảo giác lên 0,178 vì nó dự đoán cả lớp sai.
Ngoài ra nhóm thêm mô tả theo lớp, ngắn hơn nhiều và có nhãn độ tin cậy thấp; nhãn này mang thông tin thật. Bộ đo cũng được đo lại: khớp người đọc, nhưng chỉ bắt 62% nguồn âm ngoài hệ lớp, nên ảo giác của cách viết tự do là cận dưới.""")


def retrieval(deck: Deck) -> None:
    slide = deck.content(3, "Truy hồi: lọc cứng loại nửa số cặp liên quan, chế độ bổ sung bù lại")
    ui.figure(slide, ui.GON / "c09_retrieval_failures.png", ui.LEFT, 1.32, 6.08, 2.85,
              "Hình 6.14: 705 cặp (câu truy vấn, bản ghi liên quan), kết hợp")
    ui.figure(slide, ui.GON / "c10_backfill_paired.png", 6.75, 1.32, 6.08, 2.85,
              "Hình 6.16: hiệu nDCG@10 của chế độ bổ sung, KTC 95%")
    ui.tiles(slide, [
        ("349 / 705", "cặp liên quan bị bộ lọc loại ở kho hệ cơ sở; 127 ở kho LBR ứng dụng", RED),
        ("−0,111 … +0,040", "kết hợp − chỉ ngữ nghĩa: âm ở 3 kho độ phủ thấp, dương ở LBR ứng dụng", NAVY),
        ("+0,041 … +0,097", "bổ sung − chỉ ngữ nghĩa, mọi KTC > 0, cả 4 kho", GREEN),
        ("29–57%", "kết quả của chế độ bổ sung thỏa bộ lọc; phần còn lại chỉ là gợi ý gần nghĩa", GRAY),
    ], ui.LEFT, 4.45, ui.WIDTH, 1.6, cols=4, value_size=21, size=12.5)
    ui.takeaway(slide, "Chế độ bổ sung: lọc trước, rồi bù bằng kết quả gần nghĩa; giao diện tách hai phần này.")
    kit.notes(slide, """
(1 phút 15 giây, Tính) Ở truy hồi, câu hỏi gốc là truy hồi kết hợp (lọc cứng rồi xếp theo ngữ nghĩa) có tốt hơn từng thành phần không. Câu trả lời là không ở ba kho có độ phủ thấp: kết hợp thấp hơn chỉ ngữ nghĩa từ 0,075 đến 0,111. Riêng kho LBR ứng dụng thì đảo lại.
Hình trái giải thích: ở kho hệ cơ sở, 349 trên 705 cặp liên quan bị bộ lọc loại vì SED không dự đoán đủ lớp; ở kho LBR ứng dụng còn 127.
Cải tiến sau giữa kỳ là chế độ bổ sung: giữ kết quả thỏa bộ lọc ở đầu danh sách, rồi bù cho đủ bằng kết quả gần nghĩa. Nó cao hơn cả hai chế độ gốc ở cả bốn kho, mọi khoảng tin cậy không chứa 0. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên câu trả lời chỉ khẳng định trên phần thỏa bộ lọc.""")


def application(deck: Deck) -> None:
    slide = deck.content(4, "Ứng dụng: giao diện mới, chạy CPU, câu trả lời có bằng chứng")
    ui.figure(slide, ui.SHOTS / "01-overview.png", ui.LEFT, 1.32, 6.9, 4.86,
              "Giao diện: dòng thời gian theo họ lớp, mô tả, bảng sự kiện")
    ui.figure(slide, ui.SHOTS / "04-rag-evidence.png", 7.6, 1.32, 5.23, 3.3,
              "Câu trả lời có chip thời gian, bấm là nghe")
    ui.tiles(slide, [
        ("3,89 s", "trung vị tải lên + phân tích (p95 11,96 s)", NAVY),
        ("0,22 s", "trung vị một truy vấn kết hợp", NAVY),
        ("691 / 692", "sự kiện khớp kết quả đã khóa (GPU, LBR ứng dụng)", GREEN),
    ], 7.6, 4.72, 5.23, 1.46, cols=3, value_size=21, size=12)
    ui.takeaway(slide, "Ứng dụng phục vụ LBR ứng dụng; người dùng sửa được bộ lọc trước khi tìm.")
    kit.notes(slide, """
(1 phút, Tính) Ứng dụng được thiết kế lại đầu tháng 12. Bên trái là màn hình chính: dòng thời gian có sóng âm và các làn gom theo năm họ lớp, mô tả mỗi câu một dòng, và bảng sự kiện. Bên phải là câu trả lời: mỗi bằng chứng là một chip thời gian, bấm là nghe đúng đoạn đó; kết quả gần nghĩa để riêng.
Ứng dụng phục vụ LBR ứng dụng vì cần ít bỏ sót. Trên CPU, trung vị 3,89 giây cho một lần tải lên và phân tích, truy vấn 0,22 giây. Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: 691 trên 692 sự kiện khớp trên GPU. Mức khớp trên CPU chưa đo.""")


def report_changes(deck: Deck) -> None:
    slide = deck.content(4, "Báo cáo: bản gọn là bản chính, luận điểm và thuật ngữ viết lại")
    ui.figure(slide, ui.GON / "o01_system_overview.png", ui.LEFT, 1.32, 5.0, 3.33, "Hình 1.1 (vẽ lại)")
    ui.figure(slide, ui.GON / "o02_operation_chain.png", ui.LEFT, 4.7, 5.0, 2.2, "Hình 4.2 chuỗi phép tính")
    ui.panel(slide, 5.75, 1.32, 7.08, 4.1, "Thay đổi so với bản giữa kỳ", [
        "**Luận điểm** viết quanh độ phủ sự kiện (mục 2.2.3); bảng nối câu hỏi → chỉ số → bảng kết quả (mục 4.8)",
        "**Thuật ngữ** Việt hóa và thống nhất: hệ mốc, hệ cơ sở, LBR chính, LBR ứng dụng; danh mục viết tắt làm lại",
        "**Văn liệu** tra lại: Đóng góp 2 và 3 rút thành “áp dụng và mở rộng” (ECHO, TAC); bỏ mọi khẳng định “lần đầu”",
        "**Thực tiễn**: nối với QCVN 26:2025/BNNMT; phạm vi chỉ là công cụ sàng lọc nguồn âm",
        "**Hình**: 14 biểu đồ mới vẽ từ kết quả đã khóa, hình công nghệ, Hình 1.1 và Hình 4.2 kiểu bài báo",
        "**Minh bạch**: sổ test 42 lượt SED; hạn chế gộp vào Chương 7; khai báo dùng AI ở Phụ lục D",
    ], size=12.5)
    ui.tiles(slide, [
        ("134 trang", "bản gọn, dùng làm bản chính", NAVY),
        ("14 biểu đồ", "mới, vẽ từ kết quả đã khóa", NAVY),
        ("QCVN 26:2025", "mốc thực tiễn: sàng lọc nguồn âm, không đo mức âm", GREEN),
    ], 5.75, 5.55, 7.08, 1.35, cols=3, value_size=19, size=12)
    kit.notes(slide, """
(1 phút, Phát) Về báo cáo: nhóm làm bản gọn và dùng nó làm bản chính, 134 trang. Thay đổi chính: luận điểm viết lại quanh độ phủ sự kiện; thuật ngữ thống nhất, mỗi khái niệm một tên; văn liệu được tra lại nên các đóng góp 2 và 3 được trình bày là áp dụng và mở rộng, không còn khẳng định "lần đầu".
Nhóm cũng nối đề tài với QCVN 26:2025 về tiếng ồn, nhưng chỉ ở mức công cụ sàng lọc nguồn âm, không đo mức âm. Hình mới đều vẽ từ kết quả đã khóa; bên trái là Hình 1.1 tổng quan hệ thống và Hình 4.2 chuỗi phép tính.""")


def compare(deck: Deck) -> None:
    slide = deck.content(5, "Giữa kỳ so với hiện tại, và mức đạt bảy mục tiêu")
    ui.simple_table(slide, ["Chỉ số (tập kiểm tra)", "Giữa kỳ", "Hiện tại"], [
        ["F1 theo sự kiện, micro", "0,164", "**0,297** (LBR chính)"],
        ["F1 theo sự kiện, macro", "0,121", "**0,236** (LBR chính)"],
        ["Sự kiện dự đoán / 740", "295", "**668** (LBR ứng dụng)"],
        ["Độ phủ sự kiện", "chưa dùng", "0,535 cơ sở; 0,511 LBR chính; 0,820 ứng dụng"],
        ["PSDS-2, hệ cơ sở → LBR chính", "không so được", "0,745 → 0,612 (giảm)"],
        ["nDCG@10, kết hợp", "0,415", "**0,670** (LBR ứng dụng)"],
        ["Câu trả lời được / 97", "65", "**95** (LBR ứng dụng)"],
        ["Bổ sung − chỉ ngữ nghĩa", "chưa có", "+0,041 đến +0,097"],
        ["Thêm DataSEC cho SED (C − B)", "−0,003", "giữ"],
        ["Thời gian xử lý (CPU)", "chưa đo", "3,89 s"],
    ], ui.LEFT, 1.32, 6.55, widths=[2.75, 1.35, 2.45], size=12, row_h=0.47)
    goals = [
        ("1. Dữ liệu, tập chia cố định", "Đạt", "11 đoạn trùng bị loại; khóa bằng mã băm"),
        ("2. Phân loại 22 lớp", "Đạt", "macro-F1 0,8466"),
        ("3. SED và tinh chỉnh biên", "Một phần", "micro 0,297, khoảng 51% mức đồng thuận 0,579"),
        ("4. Đo chuyển giao DataSEC", "Đạt (âm tính)", "không có khác biệt đo được"),
        ("5. Mô tả bám sát sự kiện", "Đạt", "không ảo giác so với dự đoán; lỗi còn lại do SED"),
        ("6. Truy hồi", "Một phần", "kết hợp thấp hơn chỉ ngữ nghĩa ở 3 kho; bổ sung cao hơn ở cả 4"),
        ("7. Ứng dụng web", "Đạt, có giới hạn", "chạy CPU; chưa thử với người dùng thật"),
    ]
    left = 7.3
    kit.text(slide, left, 1.3, 5.5, 0.36, "Bảy mục tiêu", size=14, bold=True, color=NAVY)
    for index, (goal, level, evidence) in enumerate(goals):
        y = 1.72 + index * 0.73
        kit.text(slide, left, y, 3.55, 0.32, goal, size=12.5, bold=True)
        ui.status(slide, left + 3.6, y, 1.93, level)
        kit.text(slide, left, y + 0.31, 5.53, 0.36, evidence, size=11.5, color=GRAY)
    kit.notes(slide, """
(1 phút, Phát) Bảng trái tóm lại các con số giữa kỳ và hiện tại. F1 theo sự kiện micro gần gấp đôi, macro cũng vậy; số sự kiện dự đoán tăng từ 295 lên 668 ở LBR ứng dụng; truy hồi kết hợp từ 0,415 lên 0,670 và số câu trả lời được từ 65 lên 95 trên 97. Hai hàng nhóm cũng phải nói: PSDS-2 giảm khi thêm LBR, và kết quả RQ1 về DataSEC giữ nguyên là âm tính.
Bên phải là mức đạt bảy mục tiêu: bốn đạt, hai một phần (SED mới khoảng 51% mức đồng thuận giữa hai lần gán nhãn; truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho), và ứng dụng đạt nhưng chưa thử với người dùng thật.""")


def limits(deck: Deck) -> None:
    slide = deck.content(5, "Giới hạn cần nói thẳng, và việc xin ý kiến thầy")
    ui.warn(slide, ui.LEFT, 1.32, 6.0, 3.25, "Giới hạn", [
        "LBR đánh đổi: F1 theo đoạn 0,726 → 0,597; PSDS-2 0,745 → 0,612",
        "Hệ cơ sở hơn hệ mốc chưa có ý nghĩa: +0,016 [−0,013; +0,050]",
        "Chỉ 139 bản ghi kiểm tra, khoảng tin cậy rộng; LBR chưa kiểm trên bộ dữ liệu khác",
        "Chưa thử trên bản ghi thu tại Việt Nam; tập 19 lớp chỉ là lọc lớp trên DataSED",
        "Bộ đo ảo giác chỉ bắt 62% nguồn âm ngoài hệ lớp; bộ phân tích câu hỏi đúng hoàn toàn 0,855",
    ], size=12.5)
    ui.note_box(slide, 6.75, 1.32, 6.08, 2.05, "Xin ý kiến thầy", [
        "Trước hội đồng, nhóm định nêu LBR chính là kết quả chính và LBR ứng dụng là cấu hình cho ứng dụng: thầy thấy cách trình bày này đã ổn chưa?",
        "Mức chi tiết của phần khai báo dùng AI (Phụ lục D)",
        "Thời lượng trình bày và số slide cho buổi bảo vệ",
    ], size=12)
    ui.figure(slide, ui.GON / "c03_calibration.png", 6.75, 3.47, 6.08, 2.75,
              "Hình 6.9: ba hệ SED cạnh mức đồng thuận giữa hai lần gán nhãn (8 cặp)")
    ui.panel(slide, ui.LEFT, 4.7, 6.0, 1.48, "Nhóm còn tự làm", [
        "Nhật ký tuần 5–7 và 9; nơi, ngày, chữ ký ở Lời cảm ơn",
        "Sửa khai báo AI theo đúng thực tế; đọc lại toàn bộ bản gọn",
    ], size=12.5, color=GRAY)
    ui.takeaway(slide, "Nhóm không huấn luyện lại hay mở thêm tập kiểm tra; phần còn lại là trình bày và hoàn thiện hồ sơ.")
    kit.notes(slide, """
(1 phút, Phát) Cuối cùng là các giới hạn nhóm sẽ nói thẳng trước hội đồng: LBR có đánh đổi ở F1 theo đoạn và PSDS-2; hệ cơ sở hơn hệ mốc chưa có ý nghĩa thống kê; tập kiểm tra nhỏ; chưa có dữ liệu Việt Nam; và hai bộ phận đo cũng có lỗi riêng. Hình bên phải đặt ba hệ cạnh mức đồng thuận giữa hai lần gán nhãn: khoảng cách lớn nhất ở F1 theo sự kiện dung sai 0,2 s và gần như biến mất ở F1 theo đoạn 1 s, tức định vị biên vẫn là nút thắt.
Nhóm xin ý kiến thầy ba điểm: cách nêu kết quả chính trước hội đồng, mức chi tiết của khai báo dùng AI, và thời lượng trình bày. Phần nhóm còn tự làm là hoàn thiện hồ sơ. Nhóm không huấn luyện lại và không mở thêm tập kiểm tra. Em xin cảm ơn thầy.""")


SLIDES = [cover, midterm, timeline, selection, diagnosis, lbr, tradeoff, thesis_claim, captions,
          retrieval, application, report_changes, compare, limits]


def build_slides(deck: Deck) -> None:
    for make in SLIDES:
        make(deck)


__all__ = ["FOOTER", "SECTIONS", "TOTAL", "build_slides", "READ_FILL", "RED_FILL", "GREEN_FILL",
           "SOFT"]

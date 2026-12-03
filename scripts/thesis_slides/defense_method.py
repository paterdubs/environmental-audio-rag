# ruff: noqa: E501  (nội dung slide: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ bảo vệ, phần 3: phương pháp (slide 12–18)."""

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
    SOFT,
    WHITE,
)


def overview(deck: Deck) -> None:
    slide = deck.content(3, "Tổng quan hệ thống: huấn luyện ngoại tuyến và hai luồng phục vụ")
    ui.figure(slide, ui.GON / "o01_system_overview.png", ui.LEFT, 1.3, ui.WIDTH, 4.92,
              "Hình 1.1: hộp vàng nhạt là bước có tham số học được, khóa sau huấn luyện; hộp xám là phép tính cố định")
    ui.takeaway(slide, "Mọi tham số của bước ghép sự kiện được chọn ngoại tuyến rồi khóa; khi phục vụ chỉ nạp tham số đã khóa.")
    kit.notes(slide, """
(1 phút, Phát) Đây là toàn bộ hệ thống trên một hình. Phần trên là quy trình huấn luyện và đánh giá, chạy một lần trên máy có GPU: chuẩn bị dữ liệu, tìm trùng và chia tập, huấn luyện Frame-MobileNet, chọn tham số cSEBB và học LBR trên dự đoán ngoài mẫu, rồi đo trên tập kiểm tra đúng một lần.
Phần dưới là phục vụ. Người dùng chỉ làm việc với giao diện web, mọi yêu cầu đi qua dịch vụ API. Có hai luồng: phân tích một bản ghi tải lên, từ log-mel đến vector BGE-M3 lưu vào kho sự kiện; và hỏi đáp, trong đó câu hỏi được llama.cpp chuyển thành bộ lọc, kho truy hồi theo bộ lọc và độ gần nghĩa, rồi trả lời kèm bằng chứng.
Nguyên tắc xuyên suốt: tham số được chọn ngoại tuyến rồi khóa, nên đổi điểm vận hành không cần huấn luyện lại.""")


def chain(deck: Deck) -> None:
    slide = deck.content(3, "Chuỗi phép tính: từ tín hiệu âm thanh đến câu trả lời")
    ui.figure(slide, ui.GON / "o02_operation_chain.png", ui.LEFT, 1.3, ui.WIDTH, 3.55,
              "Hình 4.2: chuỗi phép tính của hệ đang phục vụ (hệ cơ sở cộng LBR ứng dụng), kèm kích thước dữ liệu")
    ui.tiles(slide, [
        ("10 s, bước 5 s", "cửa sổ trượt; xác suất các cửa sổ chồng nhau lấy trung bình theo trọng số tam giác", NAVY),
        ("160.000 mẫu", "mỗi cửa sổ 16 kHz → log-mel 128 dải × 1.000 khung 10 ms", NAVY),
        ("5 mô hình", "Frame-MobileNet, bước 40 ms; trung bình xác suất 21 lớp", BLUE),
        ("cSEBB → LBR", "tách hộp sự kiện, rồi dời biên và chấm lại từng hộp", GREEN),
        ("1024 chiều", "BGE-M3 nhúng tài liệu và câu hỏi; trả 10 bản ghi", NAVY),
    ], ui.LEFT, 4.95, ui.WIDTH, 1.22, cols=5, value_size=17, size=10.5)
    ui.takeaway(slide, "Mô tả phục vụ là mô tả theo mẫu; mô hình ngôn ngữ chỉ dùng để phân tích câu hỏi.")
    kit.notes(slide, """
(1 phút, Phát) Hình này viết lại luồng xử lý thành chuỗi phép tính, kèm kích thước dữ liệu ở mỗi bước. Mỗi cửa sổ 10 giây gồm 160.000 mẫu được đổi thành log-mel 128 dải và 1.000 khung 10 mili giây. Năm mô hình Frame-MobileNet cho đặc trưng bước 40 mili giây, đưa về 21 lớp; xác suất của năm mô hình được lấy trung bình, rồi các cửa sổ được ghép theo trọng số tam giác thành ma trận xác suất của cả bản ghi.
cSEBB tách ma trận thành các hộp sự kiện; LBR đọc xác suất quanh mỗi biên để dời biên và chấm lại điểm. Dòng thời gian được viết thành mô tả theo mẫu bằng hai ngôn ngữ, nhúng bằng BGE-M3. Khi hỏi, câu hỏi thành bộ lọc, kho trả 10 bản ghi thỏa bộ lọc gần nghĩa nhất; nếu chưa đủ 10 thì chế độ bổ sung lấp chỗ trống.""")


GENERATIONS = [
    ["SED v1", "CNN14 (AudioSet), nén thời gian 64 lần", "0,0941*"],
    ["SED v2", "Nén 8 lần, BiGRU, 30 vòng, mixup, FilterAugment", "0,1476*"],
    ["Hệ mốc", "3 Frame-MobileNet, cSEBB; chọn trên tập phát triển", "0,1643"],
    ["Hệ cơ sở", "5 mô hình theo phần, cửa sổ chồng 5 s; chọn ngoài mẫu", "0,1806"],
    ["LBR chính", "Hệ cơ sở + tinh chỉnh biên, chấm lại hộp", "**0,2965**"],
]


def journey(deck: Deck) -> None:
    slide = deck.content(3, "Năm thế hệ SED: mỗi bước sửa một nguyên nhân đã đo được")
    ui.figure(slide, ui.GON / "r04_sed_journey.png", ui.LEFT, 1.32, 6.3, 4.84,
              "Hình 6.2: tập kiểm tra (chấm tròn) và điểm dùng để chọn (hình thoi)")
    ui.simple_table(slide, ["Thế hệ", "Thay đổi chính", "Micro kiểm tra"], GENERATIONS,
                    6.95, 1.32, 5.88, widths=[1.25, 3.33, 1.3], size=11.5, row_h=0.5,
                    shade_rows=(4,))
    kit.text(slide, 6.95, 4.42, 5.88, 0.3, "* chấm trên 142 bản ghi (kể cả 3 bản ghi thiếu nhãn)",
             size=10.5, italic=True, color=GRAY)
    ui.panel(slide, 6.95, 4.8, 5.88, 1.36, "Đã thử mà không vượt hệ cơ sở", [
        "BEATs đóng băng; thêm lần huấn luyện; chưng cất tri thức; cửa sổ 20 s; tăng cường âm lượng và dải tần",
    ], color=RED, size=11.5, bullets=False)
    ui.takeaway(slide, "Sau hệ cơ sở, phần còn cải thiện được nằm ở biên hộp chứ không ở mô hình.")
    kit.notes(slide, """
(1 phút, Phát) SED đi qua năm thế hệ, mỗi thế hệ sửa một nguyên nhân đã đo. SED v1 dùng CNN14, nhưng mạng này nén trục thời gian 64 lần, mỗi quyết định ứng với khoảng 0,64 giây. SED v2 chỉ nén 8 lần, thêm BiGRU và tăng cường dữ liệu. Sau đó nhóm thử hai bộ mã hóa tiền huấn luyện theo khung, BEATs và Frame-MobileNet; Frame-MobileNet thắng và trở thành bộ mã hóa của hệ mốc.
Hệ cơ sở dùng năm mô hình theo năm phần dữ liệu, suy luận cửa sổ chồng nhau, chọn trên dự đoán ngoài mẫu. Bốn hướng thử thêm sau đó đều không vượt hệ cơ sở. Bước tăng lớn nhất đến từ LBR, là bước hậu xử lý, không phải mô hình mới.""")


def diagnosis(deck: Deck) -> None:
    slide = deck.content(3, "Chẩn đoán lỗi: mô hình đã nghe thấy, hộp bị mất ở bước ghép")
    ui.figure(slide, ui.GON / "r05_fn_breakdown.png", ui.LEFT, 1.32, 7.9, 3.15,
              "Hình 4.3: 2.702 sự kiện bị hệ cơ sở bỏ sót, dự đoán ngoài mẫu (564 bản ghi)")
    ui.figure(slide, ui.GON / "c11_onset_bias.png", 8.6, 1.32, 4.23, 3.15,
              "Hình 4.4: trung vị lệch bắt đầu theo lớp")
    ui.tiles(slide, [
        ("592 / 3.294", "sự kiện tham chiếu được khớp đúng; 2.702 bị bỏ sót", RED),
        ("789 (53%)", "trong 1.477 sự kiện không có hộp cùng lớp, mô hình vẫn cho xác suất ≥ 0,9", NAVY),
        ("872", "sự kiện có hộp cùng lớp nhưng lệch biên, 656 ở biên đầu", NAVY),
        ("−1,5 s", "trung vị lệch bắt đầu của train, jet_aircrafts: hộp mở sớm có hệ thống", BLUE),
    ], ui.LEFT, 4.6, ui.WIDTH, 1.55, cols=4, value_size=22, size=11.5)
    ui.takeaway(slide, "Lỗi có hệ thống nằm sau mô hình → học để sửa biên và chấm lại hộp, không cần huấn luyện lại SED.")
    kit.notes(slide, """
(1 phút 15 giây, Phát) Trước khi thử thêm mô hình, nhóm đếm lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu, không dùng tập kiểm tra. Hệ chỉ khớp đúng 592 trên 3.294 sự kiện tham chiếu. Trong 2.702 sự kiện bị bỏ sót, 1.477 sự kiện không có hộp cùng lớp nào chồng lên; nhưng 789 trong số đó, tức 53%, mô hình vẫn cho xác suất từ 0,9 trở lên. Nghĩa là mô hình đã nghe thấy, chỉ là hộp bị loại ở bước ghép.
Thêm 872 sự kiện có hộp nhưng lệch biên, phần lớn ở biên đầu. Hình phải cho thấy lệch có hướng: lớp kéo dài như tàu hỏa, máy bay phản lực bị mở sớm khoảng 1,5 giây, còn lớp ngắn như kính vỡ nằm trong dung sai. Một lỗi có hệ thống như vậy có thể học để sửa, và đó là ý tưởng của LBR.""")


LBR_TABLE = [
    ["Hệ cơ sở (mốc)", "0,2342", "—"],
    ["Ngưỡng riêng từng lớp", "0,2335", "—"],
    ["Dịch bắt đầu đồng loạt", "0,2469", "—"],
    ["LBR bản 1 (chỉ tinh chỉnh biên)", "0,3043", "+0,0701 [+0,0496; +0,0896]"],
    ["LBR chính", "**0,3332**", "**+0,0990** [+0,0761; +0,1200]"],
    ["Học trên 1 mô hình, áp lên tổ hợp 3 lần", "0,3505", "+0,1160 [+0,0933; +0,1373]"],
    ["Trần: sửa biên mọi hộp trong ±1 s", "0,4641", "—"],
]


def lbr(deck: Deck) -> None:
    slide = deck.content(3, "LBR: hai bộ học nhỏ sửa biên và chấm lại từng hộp")
    steps = [
        ("Hộp và xác suất của hệ cơ sở", "Đầu ra cSEBB của 5 mô hình, không đổi mô hình", GRAY),
        ("Bộ tinh chỉnh (cây tăng cường gradient)", "Đặc trưng hộp: điểm, độ dài, lớp, xác suất quanh biên → độ dời bắt đầu và kết thúc", BLUE),
        ("Bộ chấm lại (cây tăng cường gradient)", "Đặc trưng hộp + độ dời → xác suất hộp đúng; giữ hộp nếu vượt ngưỡng", BLUE),
    ]
    for index, (head, body, color) in enumerate(steps):
        y = 1.32 + index * 1.08
        kit.box(slide, ui.LEFT, y, 5.6, 0.86, fill=WHITE, line=color, rounded=True)
        kit.box(slide, ui.LEFT, y, 0.1, 0.86, fill=color, line=None)
        kit.text(slide, ui.LEFT + 0.25, y + 0.05, 5.25, 0.32, head, size=13, bold=True, color=color)
        kit.text(slide, ui.LEFT + 0.25, y + 0.38, 5.25, 0.48, body, size=11.5)
        if index < len(steps) - 1:
            kit.text(slide, ui.LEFT + 2.6, y + 0.83, 0.4, 0.26, "▼", size=10, color=GRAY,
                     align=PP_ALIGN.CENTER)
    y = 1.32 + 3 * 1.08
    ui.pill(slide, ui.LEFT, y, 2.72, 0.66, "LBR chính: ngưỡng cho F1 theo sự kiện cao nhất", fill=BLUE, size=11.5)
    ui.pill(slide, ui.LEFT + 2.88, y, 2.72, 0.66, "LBR ứng dụng: độ phủ cao nhất, độ chính xác ≥ 0,6", fill=GREEN, size=11.5)
    kit.box(slide, ui.LEFT, y + 0.82, 5.6, 0.92, fill=GREEN_FILL, line=None, rounded=True)
    kit.text(slide, ui.LEFT + 0.18, y + 0.86, 5.3, 0.86, [
        "**Học chéo lồng nhau** trên 564 bản ghi ngoài mẫu: mô hình áp cho phần k chỉ học trên 4 phần còn lại; ngưỡng và nhãn cho bộ chấm lại đến từ vòng chia bên trong.",
    ], size=11, anchor=MSO_ANCHOR.MIDDLE)
    kit.text(slide, 6.35, 1.3, 6.48, 0.34, "Trên dự đoán ngoài mẫu (564 bản ghi), F1 theo sự kiện micro",
             size=12.5, bold=True, color=NAVY)
    ui.simple_table(slide, ["Cấu hình", "Micro", "Hiệu [KTC 95%]"], LBR_TABLE, 6.35, 1.7, 6.48,
                    widths=[3.0, 0.95, 2.53], size=11.5, row_h=0.47, shade_rows=(4,))
    ui.takeaway(slide, "LBR chính đi được khoảng 43% quãng đường từ hệ cơ sở tới trần sửa biên 0,4641.")
    kit.notes(slide, """
(1 phút 15 giây, Phát) LBR là bước hậu xử lý gồm hai mô hình cây tăng cường gradient nhỏ của scikit-learn. Bộ tinh chỉnh nhận đặc trưng của từng hộp, như điểm, độ dài, lớp và đường xác suất quanh biên, rồi dự đoán nên dời biên bao nhiêu. Bộ chấm lại nhận đặc trưng cùng độ dời đó và ước lượng xác suất hộp đúng; hộp được giữ nếu vượt ngưỡng.
Vì học và chấm trên cùng dữ liệu, nhóm dùng học chéo lồng nhau: mô hình áp lên phần k chỉ học trên bốn phần còn lại. Từ cùng bộ học có hai cấu hình ngưỡng: LBR chính tối đa F1 theo sự kiện, là kết quả chính; LBR ứng dụng tối đa độ phủ với độ chính xác theo giao nhau ít nhất 0,6.
Bảng phải: trên dự đoán ngoài mẫu, cách đơn giản như ngưỡng riêng từng lớp hay dịch biên đồng loạt gần như không giúp; LBR chính đạt 0,3332, và vẫn tăng khi áp lên tổ hợp ba lần huấn luyện khác.""")


def captioning(deck: Deck) -> None:
    slide = deck.content(3, "Mô tả bám sát: ba ràng buộc kiểm được bằng máy, bốn cách sinh")
    rules = [
        ("G1", "Mọi nguồn âm được nhắc đều thuộc danh sách sự kiện"),
        ("G2", "Mỗi lần nhắc gắn với một sự kiện làm bằng chứng"),
        ("G3", "Không có từ về nguyên nhân, ý định, bối cảnh, mức nguy hiểm (emergency, crime, intruder…)"),
    ]
    for index, (code, body) in enumerate(rules):
        y = 1.32 + index * 0.72
        ui.pill(slide, ui.LEFT, y + 0.08, 0.7, 0.44, code, fill=NAVY, size=13)
        kit.text(slide, ui.LEFT + 0.85, y, 4.6, 0.66, body, size=12, anchor=MSO_ANCHOR.MIDDLE)
    modes = [
        ("Theo mẫu", "Câu cố định điền từ danh sách; dùng trong ứng dụng", GREEN),
        ("Tự do", "Qwen3.5-9B chạy trên máy (llama.cpp), không ràng buộc", RED),
        ("Ràng buộc", "Ngữ pháp GBNF sinh cho từng bản ghi: chỉ lớp có trong danh sách, đúng thứ tự", BLUE),
        ("Ràng buộc + phủ", "Như trên, buộc nhắc sự kiện đầu của mỗi lớp", NAVY),
    ]
    kit.text(slide, ui.LEFT, 3.55, 5.5, 0.32, "Bốn cách sinh, trên cùng danh sách sự kiện", size=13,
             bold=True, color=NAVY)
    for index, (head, body, color) in enumerate(modes):
        y = 3.92 + index * 0.56
        ui.pill(slide, ui.LEFT, y + 0.06, 1.75, 0.4, head, fill=color, size=11.5)
        kit.text(slide, ui.LEFT + 1.88, y, 3.7, 0.54, body, size=11, anchor=MSO_ANCHOR.MIDDLE)
    kit.text(slide, 6.35, 1.3, 6.48, 0.34, "Mô tả theo mẫu của hệ mốc trên S-0009 (tập phát triển)",
             size=12.5, bold=True, color=NAVY)
    kit.box(slide, 6.35, 1.7, 6.48, 1.25, fill=SOFT, line=None, rounded=True)
    kit.text(slide, 6.55, 1.76, 6.1, 1.15,
             "“The sound of jet aircrafts can be heard from 0.3 to 10.0 seconds, followed by the sound of birds from 10.0 to 29.2 seconds and the sound of birds from 90.0 to 108.8 seconds.”",
             size=12, italic=True, anchor=MSO_ANCHOR.MIDDLE)
    kit.text(slide, 6.35, 3.0, 6.48, 0.6,
             "Hợp lệ theo G1–G3, nhưng so với nhãn gốc: đặt máy bay phản lực sai chỗ và bỏ qua bốn sự kiện.",
             size=12, bold=True, color=RED)
    kit.text(slide, 6.35, 3.7, 6.48, 0.34, "Mô tả theo lớp (ứng dụng): mỗi lớp một dòng", size=12.5,
             bold=True, color=NAVY)
    kit.box(slide, 6.35, 4.08, 6.48, 1.08, fill=READ_FILL, line=None, rounded=True)
    kit.text(slide, 6.55, 4.12, 6.1, 1.0, [
        "Phát hiện: tiếng chim, 2 lần, 0,0–20,0 giây.",
        [kit.Run("Có thể có (độ tin cậy thấp): ", bold=True, color=GRAY), kit.Run("lớp có điểm thấp được gắn nhãn rào đón")],
    ], size=12, anchor=MSO_ANCHOR.MIDDLE)
    kit.text(slide, 6.35, 5.26, 6.48, 0.9,
             "Tiếng Việt dùng từ điển riêng, giữ dấu khi so khớp: bỏ dấu có thể khiến bộ kiểm G3 khớp nhầm “tới phạm vi” thành “tội phạm”.",
             size=11, italic=True, color=GRAY)
    ui.takeaway(slide, "“0 ảo giác” của hai cách ràng buộc là do cấu tạo; thông tin thật nằm ở cái giá (bỏ sót).")
    kit.notes(slide, """
(1 phút 15 giây, Phát) Bộ sinh mô tả chỉ nhận danh sách sự kiện, không nhận âm thanh. Mỗi mô tả phải thỏa ba ràng buộc G1 đến G3, đều có kiểm thử tự động: chỉ nhắc lớp có trong danh sách, mỗi lần nhắc có bằng chứng, và không có từ về nguyên nhân hay mức nguy hiểm.
Câu hỏi 2 so bốn cách sinh. Cách ràng buộc dùng ngữ pháp GBNF sinh lại cho từng bản ghi, nên mô hình chỉ có thể nhắc lớp có trong danh sách theo đúng thứ tự thời gian. Vì vậy "không ảo giác" của cách này là do cấu tạo; điều cần đo là cái giá, tức bỏ sót.
Ví dụ bên phải là mô tả theo mẫu của hệ mốc trên S-0009: hợp lệ theo G1 đến G3, nhưng so với nhãn gốc thì đặt máy bay sai chỗ và bỏ qua bốn sự kiện. Đây là khoảng cách giữa bám sát dự đoán và đúng với âm thanh. Ứng dụng dùng mô tả theo lớp, mỗi lớp một dòng, có nhãn rào đón khi điểm thấp.""")


def _mode_row(slide, x, y, label, matched, near, color) -> None:
    """Một hàng 10 ô kết quả: ô xanh thỏa bộ lọc, ô xám gần nghĩa, ô trống là không có."""
    ui.pill(slide, x, y, 1.75, 0.36, label, fill=color, size=11)
    for slot in range(10):
        if slot < matched:
            fill, line = GREEN, None
        elif slot < matched + near:
            fill, line = "C3CBD6", None
        else:
            fill, line = WHITE, "C3CBD6"
        kit.box(slide, x + 1.9 + slot * 0.3, y + 0.04, 0.24, 0.28, fill=fill, line=line)


def retrieval(deck: Deck) -> None:
    slide = deck.content(3, "Truy hồi: kho sự kiện SQL, bốn điều kiện thời gian, bốn chế độ")
    ui.figure(slide, ui.SLIDE_FIG / "x05_temporal_predicates.png", ui.LEFT, 1.3, ui.WIDTH, 1.62,
              "Bảng 4.2: bốn điều kiện thời gian giữa sự kiện a và b, viết một lần bằng SQL và một lần bằng Python")
    kit.text(slide, ui.LEFT, 3.06, 5.3, 0.32, "Bốn chế độ, 10 kết quả mỗi câu truy vấn", size=12.5,
             bold=True, color=NAVY)
    rows = [("Chỉ lọc", 4, 0, NAVY), ("Chỉ ngữ nghĩa", 2, 8, GRAY), ("Kết hợp", 4, 0, BLUE),
            ("Bổ sung", 4, 6, GREEN)]
    for index, (label, matched, near, color) in enumerate(rows):
        _mode_row(slide, ui.LEFT, 3.46 + index * 0.46, label, matched, near, color)
    kit.box(slide, ui.LEFT, 5.36, 0.22, 0.2, fill=GREEN, line=None)
    kit.text(slide, ui.LEFT + 0.28, 5.28, 2.0, 0.34, "thỏa bộ lọc", size=10.5, color=GRAY)
    kit.box(slide, ui.LEFT + 1.65, 5.36, 0.22, 0.2, fill="C3CBD6", line=None)
    kit.text(slide, ui.LEFT + 1.93, 5.28, 3.2, 0.34, "gần nghĩa, không thỏa (minh họa)", size=10.5, color=GRAY)
    kit.text(slide, ui.LEFT, 5.62, 5.3, 0.56,
             "Kết hợp: lọc rồi xếp theo vector trong tập đã lọc. Bổ sung: giữ danh sách kết hợp, lấp chỗ trống bằng kết quả gần nghĩa, gắn nhãn “gần khớp”, không làm bằng chứng.",
             size=10.5, italic=True, color=GRAY)
    ui.panel(slide, 5.95, 3.06, 3.35, 3.1, "Kho sự kiện", [
        "PostgreSQL 16 + pgvector: bộ lọc, điều kiện thời gian và xếp hạng vector trong một câu SQL",
        "Tài liệu mỗi bản ghi: mô tả EN, VI, tóm tắt sự kiện → BGE-M3",
        "Mỗi hệ SED một kho, chung 100 câu truy vấn",
    ], size=11)
    ui.panel(slide, 9.45, 3.06, 3.38, 3.1, "Bộ phân tích câu hỏi", [
        "Câu hỏi VI hoặc EN → bộ lọc JSON, ràng buộc bởi lược đồ (21 lớp, 4 điều kiện)",
        "Đúng hình thức, chưa chắc đúng nghĩa (có thể đảo a và b)",
        "Bộ lọc hiện thành thẻ để người dùng sửa trước khi tìm",
    ], size=11, color=BLUE)
    ui.takeaway(slide, "Bộ 100 câu truy vấn: 21 một lớp, 27 nhiều lớp, 30 quan hệ thời gian, 22 thời lượng; 97/100 có bản ghi liên quan.")
    kit.notes(slide, """
(1 phút 15 giây, Phát) Phần cuối của phương pháp là truy hồi. Sự kiện được lưu có cấu trúc trong PostgreSQL với pgvector, để bộ lọc, điều kiện thời gian và xếp hạng vector nằm trong một câu SQL. Hàng trên là bốn điều kiện quan hệ giữa hai sự kiện a và b: trước, sau, chồng nhau và nằm trong. Mỗi điều kiện được viết một lần bằng SQL và một lần bằng Python để tính mức liên quan từ nhãn gốc, có kiểm thử bảo đảm hai cách cho cùng kết quả.
Có bốn chế độ, minh họa ở bên trái: chỉ lọc, chỉ ngữ nghĩa, kết hợp, và bổ sung. Chế độ bổ sung xuất phát từ phân tích lỗi trên tập kiểm tra, nên định nghĩa được ghi trước, kiểm trên tập phát triển rồi mới đo kiểm tra một lần.
Câu hỏi tự nhiên được mô hình ngôn ngữ chuyển thành bộ lọc JSON, hiện thành thẻ để người dùng sửa. Đánh giá dùng bộ 100 câu truy vấn chọn theo nhãn tập huấn luyện. Em xin chuyển lời cho bạn Tính trình bày kết quả.""")


SLIDES = [overview, chain, journey, diagnosis, lbr, captioning, retrieval]

__all__ = ["SLIDES", "RED"]

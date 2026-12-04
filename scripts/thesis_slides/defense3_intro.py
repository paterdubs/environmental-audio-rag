# ruff: noqa: E501  (ghi chú người nói: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ bảo vệ v3, phần 1–2: giới thiệu, văn liệu, dữ liệu và cách đánh giá (slide 2–11).

Kiểu trung gian (`scripts.thesis_slides.mid`): mỗi slide một hoặc hai hình, vài số lớn, 3–5 dòng
từ khóa; lời giải thích nằm trong ghi chú. Số chép từ bản gọn như bộ v1.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import mid, ui
from scripts.thesis_slides.mid import BAR_GRAY, BLUE, GREEN, MUTED, NAVY, RED, WHITE, YELLOW
from scripts.thesis_slides.progress import oof_grid

GON, SLIDE_FIG = ui.GON, ui.SLIDE_FIG
L, W = mid.LEFT, mid.WIDTH
GREEN_FILL = ui.GREEN_FILL

AGENDA_TITLE = "Nội dung và kết quả chính"
WHY_TITLE = "Vì sao: biết nguồn nào, lúc nào, bao lâu"
OBJECTIVES_TITLE = "Bảy mục tiêu, ba câu hỏi nghiên cứu"
RELATED_TITLE = "Văn liệu: phần đã có, phần làm thêm"


def agenda(deck: Deck) -> None:
    slide = mid.page(deck, 1, AGENDA_TITLE)
    mid.card(slide, L, 1.42, 5.65, 5.45)
    mid.numbered(slide, [
        "**Giới thiệu:** vấn đề, câu hỏi",
        "**Dữ liệu:** kiểm trùng, chỉ số",
        "**Phương pháp:** LBR, mô tả, truy hồi",
        "**Kết quả:** ba câu hỏi",
        "**Hệ thống:** kiến trúc, giao diện",
        "**Kết luận:** mức đạt, đóng góp",
    ], L + 0.3, 1.75, 5.1, step=0.86)
    mid.stat_cards(slide, [
        ("0,2965", "F1 micro, LBR chính", BLUE),
        ("0,8203", "độ phủ, LBR ứng dụng", GREEN),
        ("0", "ảo giác, mô tả ràng buộc", GREEN),
        ("+0,041…+0,097", "nDCG@10, chế độ bổ sung", BLUE),
        ("−0,0029", "thêm DataSEC, KTC chứa 0", MUTED),
        ("3,89 s", "một bản ghi, CPU", NAVY),
    ], 6.35, 1.42, 6.48, 4.35, cols=2, value_size=28)
    mid.message(slide, "Luận điểm: đúng đến đâu là do độ phủ sự kiện",
                x=6.35, w=6.48, y=5.92, h=0.95)
    kit.notes(slide, """
(45 giây, Phát) Bài trình bày gồm sáu phần như bên trái. Trước khi vào chi tiết, nhóm nêu kết quả chính ngay từ đầu.
Luận điểm của khóa luận: trong hệ thống này, độ đúng của mô tả và câu trả lời phụ thuộc chủ yếu vào bước phát hiện sự kiện, cụ thể là độ phủ sự kiện. Sáu con số bên phải là bằng chứng chính: LBR nâng F1 theo sự kiện từ 0,1806 lên 0,2965; cấu hình ứng dụng đạt độ phủ 0,8203; mô tả có ràng buộc không ảo giác so với danh sách sự kiện; chế độ truy hồi bổ sung cao hơn chỉ ngữ nghĩa ở cả bốn kho, +0,041 đến +0,097; thêm DataSEC không giúp SED; và ứng dụng chạy được trên CPU, 3,89 giây một bản ghi.""")


def _time_bands(slide, x, y, w) -> None:
    """Ba khung giờ của QCVN 26:2025, vẽ tỷ lệ theo số giờ trong ngày."""
    bands = [("Ban ngày", "06–18 h", 12, YELLOW, NAVY), ("Tối", "18–22 h", 4, BLUE, WHITE),
             ("Ban đêm", "22–06 h", 8, NAVY, WHITE)]
    left = x
    for name, span, hours, fill, color in bands:
        width = w * hours / 24
        kit.box(slide, left, y, width - 0.05, 0.78, fill=fill, line=None)
        kit.text(slide, left, y + 0.02, width - 0.05, 0.38, name, size=15, bold=True, color=color,
                 align=PP_ALIGN.CENTER)
        kit.text(slide, left, y + 0.38, width - 0.05, 0.36, span, size=14, color=color,
                 align=PP_ALIGN.CENTER)
        left += width


def why(deck: Deck) -> None:
    slide = mid.page(deck, 1, WHY_TITLE)
    mid.card(slide, L, 1.42, 5.0, 3.05)
    mid.heading(slide, L + 0.25, 1.52, 4.5, "Vấn đề", color=RED)
    mid.keylines(slide, L + 0.25, 2.08, 4.55, [
        "**Mức ồn trung bình** không cho biết nguồn",
        "**Cùng mức ồn:** xe cộ hay công trường?",
    ], color=RED, gap=0.3)
    x, w = 5.75, 7.08
    mid.heading(slide, x, 1.42, w, "QCVN 26:2025 giới hạn theo")
    mid.chips(slide, ["Loại nguồn", "Khung giờ", "Thời gian phát ra"], x, 1.95, w, 0.48,
              fills=[NAVY, NAVY, NAVY], size=15)
    _time_bands(slide, x, 2.58, w)
    mid.stat_cards(slide, [("65 / 60 / 50 dBA", "công trường, khu vực A / B / C", NAVY)],
                   x, 3.5, w, 1.0, value_size=24)
    mid.heading(slide, L, 4.68, 7.2, "Ánh xạ: lớp → hạng mục nguồn")
    mid.keylines(slide, L, 5.2, 7.2, [
        "**workshop** → công trường, máy móc",
        "**vehicle_pass_by, horn** → giao thông đường bộ",
        "**birds**, lớp sinh vật → ồn nền",
    ], size=15, colors=[NAVY, NAVY, MUTED], gap=0.1)
    mid.card(slide, 8.05, 4.68, 4.78, 2.2, fill=ui.WARN_FILL)
    mid.heading(slide, 8.3, 4.8, 4.3, "Giới hạn", color=ui.WARN_TEXT)
    mid.keylines(slide, 8.3, 5.35, 4.35, [
        "**Không đo dBA:** chỉ sàng lọc",
        "**Không kết luận** vi phạm",
    ], color=ui.WARN_TEXT)
    kit.notes(slide, """
(1 phút, Phát) Giám sát tiếng ồn ngoài trời thường chỉ có mức ồn trung bình. Con số đó cho biết ồn đến đâu, nhưng không cho biết ồn từ đâu: hai đêm cùng mức ồn có thể do xe cộ hoặc công trường.
Ở Việt Nam, QCVN 26:2025/BNNMT, có hiệu lực từ 14/11/2025, đặt giới hạn theo loại nguồn, khung giờ và thời gian phát ra tiếng ồn; ví dụ công trường ở khu vực A, B, C là 65, 60, 50 dBA. Ba yếu tố đó chính là "nguồn nào, lúc nào, bao lâu", tức đầu ra của hệ thống. Hàng dưới là ánh xạ nhóm đề xuất từ lớp âm thanh sang hạng mục nguồn; lớp sinh vật không bị quản lý, là tiếng ồn nền.
Nhóm nói rõ giới hạn ngay từ đầu: hệ thống không đo dBA, quy chuẩn đòi máy đo mức âm loại 1, nên hệ thống chỉ là công cụ sàng lọc, không kết luận vi phạm.""")


def problem(deck: Deck) -> None:
    slide = mid.page(deck, 1, "Bài toán: một bản ghi dài, ba đầu ra kiểm được")
    mid.fig(slide, SLIDE_FIG / "x01_s0009_problem.png", L, 1.42, 7.0, 4.35,
            "Bản ghi S-0009, tập phát triển: sóng âm, log-mel, nhãn gốc")
    outputs = [
        ("1. Dòng thời gian sự kiện", "lớp, bắt đầu, kết thúc, độ tin cậy", BLUE),
        ("2. Mô tả bám sát", "chỉ nhắc nguồn có trong dòng thời gian", GREEN),
        ("3. Câu trả lời có bằng chứng", "mã bản ghi + khoảng thời gian", NAVY),
    ]
    x, w = 7.7, 5.13
    for index, (head, body, color) in enumerate(outputs):
        y = 1.42 + index * 1.5
        mid.card(slide, x, y, w, 1.38)
        kit.box(slide, x, y + 0.12, 0.09, 1.14, fill=color, line=None)
        kit.text(slide, x + 0.28, y + 0.12, w - 0.45, 0.42, head, size=18, bold=True, color=color)
        kit.text(slide, x + 0.28, y + 0.62, w - 0.45, 0.6, body, size=16, color=mid.INK)
    kit.text(slide, L, 6.0, 1.3, 0.55, "Khó vì:", size=17, bold=True, color=RED,
             anchor=MSO_ANCHOR.MIDDLE)
    mid.chips(slide, ["Nhiều nguồn cùng lúc", "Ít nhãn có thời điểm", "LLM dễ ảo giác",
                      "Hai bộ chung bản ghi"], L + 1.35, 6.0, W - 1.35, 0.55,
              fills=[RED] * 4, size=15)
    kit.notes(slide, """
(1 phút, Phát) Đầu vào là một bản ghi âm dài, như bản ghi S-0009 của tập phát triển ở bên trái: sóng âm, phổ log-mel và nhãn gốc với tiếng chim, sấm, máy bay, xe chạy qua, có lúc chồng nhau.
Hệ thống cho ba đầu ra. Thứ nhất là dòng thời gian sự kiện: lớp trong 21 lớp, thời điểm bắt đầu, kết thúc và độ tin cậy, được phép chồng nhau. Thứ hai là câu mô tả chỉ được viết từ dòng thời gian, nên máy kiểm tra được. Thứ ba là câu trả lời cho câu hỏi về lịch sử bản ghi, kèm bằng chứng là mã bản ghi và khoảng thời gian.
Bài toán khó vì bốn lý do ở hàng dưới. Và một điểm nhóm giữ suốt khóa luận: mô tả khớp với dự đoán chưa có nghĩa là đúng với âm thanh; nếu bước phát hiện sai thì mô tả sai theo.""")


GOALS = [
    "Dữ liệu, tập chia khóa",
    "Phân loại DataSEC",
    "SED 21 lớp, sửa biên",
    "Chuyển giao DataSEC → DataSED",
    "Mô tả bám sát",
    "Truy hồi kết hợp",
    "Ứng dụng web",
]
QUESTIONS = [
    ("Câu hỏi 1", "DataSEC có giúp SED hơn chỉ AudioSet?", "nhánh C so với B"),
    ("Câu hỏi 2", "Ràng buộc giảm ảo giác bao nhiêu?", "bốn cách sinh"),
    ("Câu hỏi 3", "Lọc + ngữ nghĩa có hơn từng phần?", "nDCG@10, đúng bộ lọc"),
]


def objectives(deck: Deck) -> None:
    slide = mid.page(deck, 1, OBJECTIVES_TITLE)
    mid.card(slide, L, 1.42, 5.25, 5.45)
    mid.numbered(slide, GOALS, L + 0.25, 1.7, 4.9, size=16, step=0.72)
    x, w = 5.95, 6.88
    for index, (head, question, method) in enumerate(QUESTIONS):
        y = 1.42 + index * 1.36
        mid.card(slide, x, y, w, 1.24)
        mid.chip(slide, x + 0.18, y + 0.16, 1.5, 0.42, head, fill=NAVY, size=14)
        kit.text(slide, x + 1.85, y + 0.1, w - 2.0, 0.55, question, size=17, bold=True,
                 color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
        kit.text(slide, x + 1.85, y + 0.68, w - 2.0, 0.42, method, size=15, color=MUTED)
    mid.chip(slide, x, 5.6, w, 0.52, "Theo lô, ngoài trời, EN/VI", fill=GREEN,
             size=15)
    mid.chip(slide, x, 6.25, w, 0.52, "Không suy ra tội phạm, khẩn cấp",
             fill=RED, size=15)
    kit.notes(slide, """
(1 phút, Phát) Từ bài toán, nhóm đặt bảy mục tiêu ở bên trái, từ chuẩn bị dữ liệu đến ứng dụng web.
Ba câu hỏi nghiên cứu ở bên phải. Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp SED không; phép so đúng là nhánh C (AudioSet rồi DataSEC) với nhánh B (chỉ AudioSet), vì so với nhánh A học từ đầu sẽ trộn tác dụng của tiền huấn luyện nói chung. Câu hỏi 2: ràng buộc mô tả giảm ảo giác bao nhiêu so với viết tự do. Câu hỏi 3: truy hồi kết hợp lọc và ngữ nghĩa so với từng thành phần. Mục tiêu 3 không có câu hỏi riêng: đo bằng F1 theo sự kiện.
Phạm vi: xử lý theo lô; mô tả chỉ nói về nguồn âm, không suy ra tình huống như tội phạm hay khẩn cấp, vì dữ liệu không có cơ sở cho các kết luận đó. "Tiếng kính vỡ lúc 5,4 s" là hợp lệ; "phát hiện đột nhập" thì không.""")


RELATED = [
    ("Chỉ số SED", "Mesaros 2016; PSDS (Bilen 2020)", "thêm độ phủ"),
    ("Ghép biên", "cSEBB (Ebbers 2024); Schmid 2026", "LBR: sửa sau mô hình"),
    ("Tiền huấn luyện", "PANNs; Frame-MobileNet (Morocutti 2025)", "CNN14 cho Câu hỏi 1"),
    ("Ảo giác mô tả", "ECHO (Kuan 2024); TAC (Kumar 2026)", "luật máy kiểm được"),
    ("RAG âm thanh dài", "LA-RAG (Hegde 2026)", "quan hệ giữa hai sự kiện"),
    ("Rò rỉ dữ liệu", "Weck và Serra 2023; Wijngaard 2025", "áp dụng cho DataSEC–DataSED"),
]


def related(deck: Deck) -> None:
    slide = mid.page(deck, 1, RELATED_TITLE)
    gap = 0.16
    width, height = (W - 2 * gap) / 3, 2.22
    for index, (head, prior, ours) in enumerate(RELATED):
        row, col = divmod(index, 3)
        x, y = L + col * (width + gap), 1.42 + row * (height + gap)
        mid.card(slide, x, y, width, height)
        mid.heading(slide, x + 0.22, y + 0.12, width - 0.4, head, size=18)
        kit.text(slide, x + 0.22, y + 0.68, width - 0.4, 0.7, prior, size=14, color=MUTED)
        mid.keylines(slide, x + 0.22, y + 1.42, width - 0.4, [f"**→** {ours}"], size=15,
                     color=BLUE)
    mid.message(slide, "Áp dụng và mở rộng; chưa thấy kết quả SED nào trên DataSED", y=6.32,
                h=0.55)
    kit.notes(slide, """
(1 phút, Phát) Nhóm đã tra văn liệu cho từng phần và đọc toàn văn các nguồn trích. Mỗi ô: dòng xám là công trình gần nhất, dòng xanh là phần nhóm dùng hoặc làm thêm.
Ba điểm đáng chú ý. Về ghép biên, cSEBB của Ebbers đã có, và Schmid 2026 sửa biên ngay khi huấn luyện; LBR của nhóm sửa biên sau mô hình nên không cần huấn luyện lại. Về ảo giác, đã có ECHO và TAC, nên chỉ số của nhóm là mở rộng. Về RAG, LA-RAG đã lưu sự kiện trong SQL với cửa sổ thời gian tuyệt đối; nhóm không thấy điều kiện quan hệ giữa hai sự kiện trong công trình đó, nên bổ sung bốn điều kiện.
Vì vậy nhóm không khẳng định "lần đầu". Trong phạm vi tra cứu, bài gốc của bộ dữ liệu (Fredianelli 2025) và các công trình khác chưa báo kết quả SED theo sự kiện nào trên DataSED.""")


# ------------------------------------------------------------------ phần 2
def metrics(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Chỉ số: F1 đòi biên khớp, độ phủ chỉ hỏi có phát hiện")
    mid.fig(slide, SLIDE_FIG / "x04_metric_concept.png", L, 1.42, 7.3, 3.9,
            "Ví dụ dựng tay: một sự kiện 2–8 s, bốn dự đoán")
    mid.keylines(slide, 8.0, 1.5, 4.83, [
        "**F1 theo sự kiện:** dung sai đầu 0,2 s; chọn hệ bằng micro",
        "**F1 theo đoạn:** từng giây, không phạt lệch biên",
        "**Độ phủ sự kiện:** dự đoán phủ ≥ 10% thời lượng",
        "**PSDS-1/2:** cả dải ngưỡng, chỉ so cùng lưới",
    ], colors=[BLUE, NAVY, GREEN, MUTED], gap=0.2)
    mid.stat_cards(slide, [
        ("Mô tả", "ảo giác, bỏ sót, suy diễn bối cảnh", NAVY),
        ("Truy hồi", "nDCG@10, độ đúng bộ lọc", NAVY),
        ("KTC 95%", "bootstrap ghép cặp, 1.000 lần; chứa 0 → không gọi cải thiện", RED),
    ], L, 5.47, W, 1.4, value_size=24)
    kit.notes(slide, """
(1 phút 15 giây, Phát) Vì kết quả phụ thuộc nhiều vào cách đo, nhóm giải thích chỉ số trước. Hình trái là ví dụ dựng tay: một sự kiện tham chiếu từ 2 đến 8 giây và bốn dự đoán. Dự đoán A khớp cả hai cách đo. Dự đoán B có điểm bắt đầu lệch quá dung sai 0,2 giây: F1 theo sự kiện tính là sai hoàn toàn, nhưng độ phủ vẫn tính là đã phát hiện. Dự đoán C bị cắt đôi, cũng vậy. D bỏ sót thì sai ở cả hai.
Chỉ số chính là F1 theo sự kiện với dung sai 0,2 giây, báo cả micro và macro; nhóm chọn hệ bằng micro vì luật chọn đã ghi trước bằng micro. Bên cạnh là F1 theo đoạn 1 giây, độ phủ sự kiện kèm độ chính xác theo giao nhau, và PSDS chỉ so trên cùng lưới ngưỡng. Mô tả đo ảo giác, bỏ sót, suy diễn bối cảnh, gọi tên quá cụ thể; truy hồi đo nDCG@10 và độ đúng bộ lọc. Mọi so sánh có khoảng tin cậy bootstrap ghép cặp theo bản ghi, 1.000 lần lặp; khoảng chứa 0 thì nhóm không gọi là cải thiện.""")


def datasets(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Hai bộ dữ liệu: lớp lệch mạnh, sự kiện dài ngắn rất khác")
    mid.fig(slide, GON / "r01_data_profile.png", L, 1.42, 6.55, 3.75,
            "Hình 3.1 · số tệp, số sự kiện theo tập")
    mid.fig(slide, GON / "r02_event_duration.png", 7.2, 1.42, 5.63, 3.75,
            "Hình 3.2 · độ dài sự kiện theo lớp, thang log")
    mid.stat_cards(slide, [
        ("5.048 tệp", "DataSEC · 23,71 giờ · phân loại", NAVY),
        ("717 bản ghi", "DataSED · 18,68 giờ · 21 lớp SED", NAVY),
        ("57,5%", "voices + music → lấy mẫu cân bằng", RED),
        ("0,41–296,5 s", "độ dài sự kiện, trung vị 5,8 s", BLUE),
    ], L, 5.32, W, 1.55, value_size=26)
    kit.notes(slide, """
(1 phút, Phát) Nhóm dùng hai bộ dữ liệu công bố năm 2025 của cùng một nhóm tác giả, giấy phép CC BY-NC-SA 4.0 nên nhóm không phát hành trọng số. Mọi thống kê đo trực tiếp từ tệp tải về: bản DataSEC nhóm dùng có 5.048 tệp, khác 4.292 tệp trong bài báo vì lỗi thừa tệp ở lớp Music, được sửa ở bản 4 sau khi dữ liệu đã khóa.
DataSEC gồm các đoạn rời để phân loại, 22 lớp cấp trên và 28 lớp con, rất lệch: voices và music chiếm 57,5%, nên khi huấn luyện nhóm lấy mẫu cân bằng lớp. DataSED gồm 717 bản ghi dài có nhãn mạnh, 4.034 sự kiện đa âm thuộc 21 lớp. Hình phải cho thấy độ dài sự kiện trải từ 0,41 giây đến 296,5 giây, trung vị 5,8 giây. Điều này giải thích một phần vì sao F1 theo sự kiện thấp: lệch 0,2 giây ở một sự kiện dài vẫn bị tính sai hoàn toàn.""")


def _threshold_line(slide, x, y, w) -> None:
    """Trục độ tương đồng 0,85–1,00: vùng nghe lại, vùng trùng, hai mốc đo khi hiệu chuẩn."""
    def at(value: float) -> float:
        return x + w * (value - 0.85) / 0.15
    kit.box(slide, at(0.85), y, at(0.95) - at(0.85), 0.5, fill="FFF4DB", line=None)
    kit.box(slide, at(0.95), y, at(1.0) - at(0.95), 0.5, fill=GREEN_FILL, line=None)
    # Chữ vùng nghe lại nằm trái vạch 0,9205 để vạch đỏ không cắt qua chữ.
    kit.text(slide, at(0.85), y, at(0.9205) - at(0.85) - 0.05, 0.5, "nghe lại 0,85–0,95",
             size=14, color="8A5A00", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    kit.text(slide, at(0.95), y, at(1.0) - at(0.95), 0.5, "trùng", size=14, bold=True,
             color=GREEN, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    ui.line(slide, at(0.9205), y - 0.1, at(0.9205), y + 0.62, color=RED, width=2.5)
    kit.text(slide, at(0.9205) - 1.6, y + 0.66, 3.2, 0.36, "cặp âm cao nhất 0,9205", size=14,
             bold=True, color=RED, align=PP_ALIGN.CENTER)
    ui.line(slide, at(1.0), y - 0.1, at(1.0), y + 0.62, color=GREEN, width=2.5)
    kit.text(slide, at(1.0) - 3.3, y - 0.5, 3.3, 0.36, "cặp dương thấp nhất 1,0000", size=14,
             bold=True, color=GREEN, align=PP_ALIGN.RIGHT)


def dedup(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Hai bộ chung tác giả: kiểm trùng trước khi huấn luyện")
    mid.chain(slide, ["D0 Tệp nén", "D1 Kiểm kê", "D2 Nhãn", "D3 Tìm trùng", "D4 Chia tập"],
              L, 1.42, W, 0.5, size=15, gap=0.35, fills=[MUTED, MUTED, MUTED, RED, BLUE])
    mid.fig(slide, SLIDE_FIG / "x08_duplicate_pair.png", L, 2.12, 6.3, 4.1,
            "Sirens-0046 và S-0233: giống 1,000000 trên 35 s")
    x, w = 7.05, 5.78
    mid.heading(slide, x, 2.12, w, "Ngưỡng tầng 3 chọn bằng dữ liệu", size=17)
    _threshold_line(slide, x + 0.1, 3.12, w - 0.2)
    mid.stat_cards(slide, [
        ("3 nhóm", "trùng giữa hai bộ", RED),
        ("35 cặp", "nghe tay: 10 trùng, 24 khác", NAVY),
        ("11 đoạn", "rò rỉ, 0,2179% DataSEC", RED),
        ("130 đoạn", "tổng bị loại khỏi DataSEC", MUTED),
    ], x, 4.25, w, 1.97, cols=2, value_size=24)
    mid.message(slide, "Không kiểm trùng thì Câu hỏi 1 đo trên dữ liệu mô hình đã nghe",
                y=6.36, h=0.52, color=RED)
    kit.notes(slide, """
(1 phút 15 giây, Phát) Hai bộ dữ liệu cùng tác giả và cùng lĩnh vực, nên nhóm giả định chúng có thể chung bản ghi gốc cho tới khi đo được điều ngược lại. Dữ liệu đi qua năm cổng D0 đến D4; cổng sau chỉ chạy khi cổng trước đạt.
Cổng quan trọng nhất là D3, tìm trùng ở ba tầng: mã băm tệp, mã băm tín hiệu, dấu vân MFCC. Tầng 3 so dấu vân theo từng giây; ngưỡng được chọn bằng dữ liệu (24 cặp dương, 5.000 cặp âm): cặp dương thấp nhất 1,0000, cặp âm cao nhất 0,9205, nên ngưỡng trùng đặt ở 0,95 và vùng 0,85 đến 0,95 được nghe lại bằng tai.
Kết quả xác nhận rủi ro: ba nhóm trùng giữa hai bộ. Hình trái là một ví dụ: Sirens-0046 của DataSEC và S-0233 của DataSED giống nhau 1,000000 trên đoạn chồng 35 giây; hàng dưới là hiệu hai sóng âm. Nhóm nghe tay 35 cặp, cuối cùng loại 11 đoạn DataSEC trùng tập phát triển hoặc kiểm tra của DataSED khỏi dữ liệu tiền huấn luyện; tổng cộng 130 đoạn bị loại.""")


def _split_bar(slide, x, y, w, name, counts) -> None:
    """Một hàng tỷ lệ huấn luyện / phát triển / kiểm tra, số ghi trong thanh."""
    kit.text(slide, x, y, 1.45, 0.52, name, size=16, bold=True, color=NAVY,
             anchor=MSO_ANCHOR.MIDDLE)
    total = sum(value for value, _ in counts)
    left, bar_w = x + 1.5, w - 1.5
    for (value, label), fill in zip(counts, [NAVY, BLUE, GREEN], strict=True):
        width = bar_w * value / total
        kit.box(slide, left, y, width - 0.04, 0.52, fill=fill, line=None)
        kit.text(slide, left, y, width - 0.04, 0.52, label, size=14, bold=True, color=WHITE,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        left += width


def splits(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Tập chia khóa bằng mã băm; độ nhất quán của nhãn")
    x0, w0 = L, 6.95
    mid.card(slide, x0, 1.42, w0, 2.3)
    mid.heading(slide, x0 + 0.22, 1.5, w0 - 0.4, "Chia theo nhóm trùng, khóa SHA-256", size=17)
    _split_bar(slide, x0 + 0.22, 2.08, w0 - 0.44, "DataSEC", [(3434, "3434"), (744, "744"),
                                                               (740, "740")])
    _split_bar(slide, x0 + 0.22, 2.72, w0 - 0.44, "DataSED", [(438, "438"), (137, "137"),
                                                               (142, "142")])
    for index, (label, fill) in enumerate(zip(["huấn luyện", "phát triển", "kiểm tra"],
                                              [NAVY, BLUE, GREEN], strict=True)):
        kit.box(slide, x0 + 1.72 + index * 1.75, 3.38, 0.22, 0.22, fill=fill, line=None)
        kit.text(slide, x0 + 2.0 + index * 1.75, 3.27, 1.5, 0.42, label, size=14, color=MUTED,
                 anchor=MSO_ANCHOR.MIDDLE)
    mid.keylines(slide, x0, 3.95, w0, [
        "**Cổng D4:** 5/5 điều kiện, cả hai bộ",
        "**Thử ngược:** bỏ danh sách loại trừ → hỏng đúng Sirens-0046",
        "**14 bản ghi thiếu nhãn:** chỉ chấm 134 / 139 bản ghi",
    ], colors=[GREEN, BLUE, RED], gap=0.16)
    x, w = 7.65, 5.18
    mid.card(slide, x, 1.42, w, 4.75)
    mid.bars(slide, x + 0.1, 1.5, w - 0.2, 3.0, ["sự kiện, 0,2 s", "theo đoạn, 1 s"],
             [mid.series("F1", [0.5785, 0.7425], 4, [BLUE, GREEN])],
             title="8 cặp gán nhãn hai lần: F1", gap=60)
    mid.stat(slide, x + 0.25, 4.62, 2.2, "67/94", "biên lệch ≤ 0,2 s", color=NAVY, value_size=28)
    mid.stat(slide, x + 2.75, 4.62, 2.2, "2/8", "cặp bất đồng lớp", color=RED, value_size=28)
    mid.message(slide, "Dung sai 0,2 s chặt hơn độ nhất quán của chính nhãn", y=6.32, h=0.55)
    kit.notes(slide, """
(1 phút, Phát) Đơn vị chia là nhóm trùng, không phải từng tệp, nên các tệp giống nhau luôn nằm cùng một tập. DataSEC chia 70/15/15 theo lớp, DataSED 60/20/20 theo bản ghi. Cổng D4 kiểm năm điều kiện; nhóm còn thử ngược để chắc cổng không đạt một cách rỗng: bỏ danh sách loại trừ thì điều kiện thứ năm thất bại đúng ở tệp Sirens-0046. Sau đó hai tập chia được khóa bằng SHA-256.
Hai phát hiện về nhãn. Một, nhãn đa âm chỉ phủ 703/717 bản ghi: 14 bản ghi wind_turbine không có nhãn đa âm; nhóm không chia lại mà chỉ chấm trên bản ghi có nhãn, nên tập phát triển còn 134 và tập kiểm tra còn 139 bản ghi. Hai, DataSED có 8 cặp bản ghi giống hệt được gán nhãn hai lần. Coi một lần gán là dự đoán của lần kia thì F1 theo sự kiện chỉ 0,5785, theo đoạn 1 giây 0,7425; 67/94 biên lệch không quá 0,2 giây, 2/8 cặp bất đồng về lớp. Nhóm dùng các con số này làm mức tham chiếu khi đọc kết quả SED, không phải trần tuyệt đối.""")


def protocol(deck: Deck) -> None:
    slide = mid.page(deck, 2, "Quy tắc: chọn ngoài mẫu, khóa git, kiểm tra một lần")
    mid.card(slide, L, 1.42, 3.95, 3.95)
    mid.heading(slide, L + 0.22, 1.5, 3.6, "564 bản ghi, 5 phần", size=17)
    oof_grid(slide, L + 0.2, 2.0, 3.55, 3.2)
    mid.fig(slide, GON / "r08_dev_vs_test.png", 4.6, 1.42, 4.25, 3.95,
            "Hình PL.3 · phát triển và kiểm tra")
    steps = [("Chọn", "trên dự đoán ngoài mẫu", BLUE), ("Khóa", "commit git trước kiểm tra", NAVY),
             ("Đo", "mỗi cấu hình một lần", GREEN), ("Ghi sổ", "mọi lượt chạm tập kiểm tra", MUTED)]
    for index, (head, body, color) in enumerate(steps):
        y = 1.42 + index * 1.0
        mid.chip(slide, 9.05, y, 1.25, 0.48, head, fill=color, size=15)
        kit.text(slide, 10.42, y - 0.1, 2.41, 0.7, body, size=15, color=mid.INK,
                 anchor=MSO_ANCHOR.MIDDLE)
        if index < len(steps) - 1:
            kit.text(slide, 9.48, y + 0.5, 0.4, 0.45, "▼", size=14, color=MUTED,
                     align=PP_ALIGN.CENTER)
    mid.stat_cards(slide, [
        ("ρ = 0,62", "tương quan hạng phát triển – kiểm tra", RED),
        ("39–48%", "ngưỡng riêng từng lớp giảm khi sang kiểm tra", RED),
        ("42 lượt", "đánh giá SED trên tập kiểm tra, ghi sổ", NAVY),
    ], L, 5.52, W, 1.35, value_size=26)
    kit.notes(slide, """
(1 phút, Phát) Quy tắc đánh giá là phần nhóm giữ chặt nhất. Tập kiểm tra chỉ dùng để đo cấu hình đã khóa: lựa chọn được lưu vào git trước khi sinh dự đoán kiểm tra, mỗi cấu hình chỉ đo một lần, và mọi lượt dùng tập kiểm tra được ghi sổ, tổng 42 lượt cho SED.
Trong quá trình làm, nhóm thấy chọn trên tập phát triển 134 bản ghi quá nhiễu. Hình giữa là 11 ứng viên của vòng chọn hệ mốc: tương quan hạng giữa tập phát triển và tập kiểm tra chỉ 0,62; ngưỡng riêng từng lớp giảm 39 đến 48% khi sang tập kiểm tra. Vì vậy nhóm gộp tập huấn luyện và tập phát triển có nhãn thành 564 bản ghi, chia 5 phần như lưới bên trái; mỗi bản ghi được dự đoán bởi mô hình chưa học nó. Mọi ứng viên sau đó được so trên cùng các dự đoán ngoài mẫu này bằng bootstrap ghép cặp.""")


SLIDES = [agenda, why, problem, objectives, related, metrics, datasets, dedup, splits, protocol]
TEXT_SLIDES = frozenset({AGENDA_TITLE, WHY_TITLE, OBJECTIVES_TITLE, RELATED_TITLE})

__all__ = ["BAR_GRAY", "SLIDES", "TEXT_SLIDES"]

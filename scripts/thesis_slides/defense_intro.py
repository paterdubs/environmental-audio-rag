# ruff: noqa: E501  (nội dung slide: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ bảo vệ, phần 1–2: giới thiệu, văn liệu, dữ liệu và cách đánh giá (slide 2–11)."""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import ui
from scripts.thesis_slides.progress import oof_grid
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
    YELLOW,
)

AGENDA = [
    "**Giới thiệu**: vấn đề, bài toán, câu hỏi nghiên cứu",
    "**Dữ liệu và cách đánh giá**: kiểm trùng, chỉ số, quy tắc tập kiểm tra",
    "**Phương pháp**: SED, tinh chỉnh biên (LBR), mô tả, truy hồi",
    "**Kết quả**: ba câu hỏi nghiên cứu và luận điểm",
    "**Hệ thống**: kiến trúc, giao diện, độ trễ",
    "**Kết luận**: mức đạt, đóng góp, hạn chế",
]


def agenda(deck: Deck) -> None:
    slide = deck.content(1, "Nội dung trình bày và kết quả chính")
    kit.text(slide, ui.LEFT, 1.32, 5.2, 0.36, "Sáu phần", size=14, bold=True, color=GRAY)
    ui.numbered(slide, AGENDA, ui.LEFT, 1.78, 5.3, size=13.5, step=0.72)
    ui.panel(slide, 6.15, 1.32, 6.68, 1.5, "Luận điểm của khóa luận", [
        "Độ đúng của mô tả và câu trả lời phụ thuộc chủ yếu vào bước phát hiện sự kiện, cụ thể là vào **độ phủ sự kiện**: cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót.",
    ], color=NAVY, fill=READ_FILL, line=READ_FILL, size=13.5, bullets=False)
    ui.tiles(slide, [
        ("0,1806 → 0,2965", "F1 theo sự kiện micro trên tập kiểm tra: hệ cơ sở → LBR chính", BLUE),
        ("0,8203", "độ phủ sự kiện của LBR ứng dụng (hệ cơ sở 0,5351)", GREEN),
        ("0", "ảo giác nguồn âm của mô tả có ràng buộc, so với danh sách sự kiện", NAVY),
        ("+0,041 … +0,097", "nDCG@10 của chế độ bổ sung so với chỉ ngữ nghĩa, cả bốn kho", GREEN),
        ("−0,0029", "thêm DataSEC cho SED (C − B), KTC [−0,0254; +0,0199] chứa 0", GRAY),
        ("3,89 s", "trung vị tải lên và phân tích một bản ghi, chạy trên CPU", NAVY),
    ], 6.15, 2.95, 6.68, 3.2, cols=2, value_size=21, size=12)
    ui.takeaway(slide, "Muốn mô tả và câu trả lời đúng hơn thì phải tăng độ phủ sự kiện, không chỉ tăng F1.")
    kit.notes(slide, """
(45 giây, Phát) Bài trình bày gồm sáu phần như bên trái. Trước khi vào chi tiết, nhóm nêu kết quả chính ngay từ đầu.
Bên phải là luận điểm của khóa luận: trong hệ thống này, độ đúng của mô tả và câu trả lời phụ thuộc chủ yếu vào bước phát hiện sự kiện, cụ thể là độ phủ sự kiện. Sáu con số dưới là bằng chứng chính: LBR nâng F1 theo sự kiện từ 0,1806 lên 0,2965; cấu hình ứng dụng đạt độ phủ 0,8203; mô tả có ràng buộc không ảo giác so với danh sách sự kiện; chế độ truy hồi bổ sung cao hơn ở cả bốn kho; thêm DataSEC không giúp SED; và ứng dụng chạy được trên CPU.""")


def _time_bands(slide, x, y, w) -> None:
    """Ba khung giờ của QCVN 26:2025, vẽ tỷ lệ theo số giờ trong ngày."""
    bands = [("06:00–18:00", "Ban ngày", 12, YELLOW, NAVY), ("18:00–22:00", "Buổi tối", 4, BLUE, WHITE),
             ("22:00–06:00", "Ban đêm", 8, NAVY, WHITE)]
    left = x
    for span, name, hours, fill, color in bands:
        width = w * hours / 24
        kit.box(slide, left, y, width - 0.04, 0.62, fill=fill, line=None)
        kit.text(slide, left, y + 0.02, width - 0.04, 0.3, name, size=12, bold=True, color=color,
                 align=PP_ALIGN.CENTER)
        kit.text(slide, left, y + 0.3, width - 0.04, 0.3, span, size=11, color=color,
                 align=PP_ALIGN.CENTER)
        left += width


def why(deck: Deck) -> None:
    slide = deck.content(1, "Vì sao: mức ồn trung bình không cho biết nguồn, lúc nào, bao lâu")
    ui.panel(slide, ui.LEFT, 1.32, 4.2, 2.3, "Vấn đề", [
        "Giám sát tiếng ồn thường chỉ dựa vào mức ồn trung bình",
        "Hai đêm cùng mức ồn có thể do xe cộ hoặc do công trường, cần xử lý khác nhau",
        "Cần biết nguồn nào, lúc nào, kéo dài bao lâu",
    ], size=13)
    kit.text(slide, 4.9, 1.32, 7.93, 0.36, "QCVN 26:2025/BNNMT (thay QCVN 26:2010/BTNMT) đặt giới hạn theo:",
             size=13, bold=True, color=NAVY)
    pills = ["Loại nguồn", "Khung giờ", "Thời gian phát ra tiếng ồn"]
    for index, label in enumerate(pills):
        ui.pill(slide, 4.9 + index * 2.68, 1.74, 2.55, 0.38, label, fill=SOFT, color=NAVY, size=12)
    _time_bands(slide, 4.9, 2.27, 7.93)
    ui.tiles(slide, [
        ("65 / 60 / 50 dBA", "giới hạn công trường ở khu vực A, B, C (theo khung giờ)", NAVY),
        ("+15 dBA", "nới cho cơ sở sản xuất khi tiếng ồn không quá 1 giờ ban ngày", GRAY),
    ], 4.9, 3.0, 7.93, 0.95, cols=2, value_size=18, size=11.5)
    ui.simple_table(slide, ["Lớp của hệ thống", "Hạng mục nguồn trong quy chuẩn (đề xuất ánh xạ)"], [
        ["workshop", "Công trường xây dựng, thiết bị máy móc"],
        ["music", "Loa; cơ sở trong cùng tòa nhà (chỉ nói “có nhạc”)"],
        ["vehicle_pass_by, vehicle_idling, horn", "Phương tiện giao thông đường bộ"],
        ["train", "Đường sắt"],
        ["Lớp sinh vật (birds, …)", "Không bị quản lý: tiếng ồn nền, loại khi chọn lúc đo"],
    ], ui.LEFT, 4.08, 7.6, widths=[3.0, 4.6], size=11.5, row_h=0.36)
    ui.warn(slide, 8.3, 4.08, 4.53, 2.08, "Giới hạn ngay từ đầu", [
        "Hệ thống không đo dBA; quy chuẩn đòi máy đo mức âm loại 1",
        "Chỉ là công cụ sàng lọc: chọn bản ghi, khoảng thời gian để đo hoặc nghe lại",
        "Không kết luận vi phạm, không suy ra “karaoke”",
    ], size=11.5)
    ui.takeaway(slide, "“Nguồn nào, lúc nào, kéo dài bao lâu” chính là đầu ra của dòng thời gian sự kiện.")
    kit.notes(slide, """
(1 phút, Phát) Giám sát tiếng ồn ngoài trời thường chỉ có mức ồn trung bình. Con số đó cho biết ồn đến đâu, nhưng không cho biết ồn từ đâu: hai đêm cùng mức ồn có thể do xe cộ hoặc công trường.
Ở Việt Nam, QCVN 26:2025/BNNMT, có hiệu lực từ 14/11/2025, đặt giới hạn theo loại nguồn, khung giờ và thời gian phát ra tiếng ồn; ví dụ công trường ở khu vực A, B, C là 65, 60, 50 dBA. Ba yếu tố đó chính là "nguồn nào, lúc nào, bao lâu", tức đầu ra của hệ thống. Bảng dưới là ánh xạ nhóm đề xuất từ lớp âm thanh sang hạng mục nguồn.
Nhóm nói rõ giới hạn ngay từ đầu: hệ thống không đo dBA, nên chỉ là công cụ sàng lọc, không phải bằng chứng vi phạm.""")


def problem(deck: Deck) -> None:
    slide = deck.content(1, "Bài toán: một bản ghi dài cho ba đầu ra kiểm chứng được")
    ui.figure(slide, ui.SLIDE_FIG / "x01_s0009_problem.png", ui.LEFT, 1.32, 6.9, 3.95,
              "Bản ghi S-0009 (tập phát triển): sóng âm, phổ log-mel và nhãn gốc")
    outputs = [
        ("1. Dòng thời gian sự kiện", "Mỗi sự kiện: lớp (21 lớp), bắt đầu, kết thúc, độ tin cậy; được phép chồng nhau", BLUE),
        ("2. Mô tả bám sát", "Chỉ được nhắc nguồn âm có trong dòng thời gian; máy kiểm tra được", GREEN),
        ("3. Câu trả lời có bằng chứng", "Trả lời câu hỏi về lịch sử bản ghi, kèm (mã bản ghi, khoảng thời gian)", NAVY),
    ]
    for index, (head, body, color) in enumerate(outputs):
        y = 1.32 + index * 1.33
        kit.box(slide, 7.6, y, 5.23, 1.18, fill=WHITE, line=color, rounded=True)
        kit.box(slide, 7.6, y, 0.1, 1.18, fill=color, line=None)
        kit.text(slide, 7.85, y + 0.08, 4.9, 0.34, head, size=14, bold=True, color=color)
        kit.text(slide, 7.85, y + 0.46, 4.9, 0.7, body, size=12)
    kit.text(slide, ui.LEFT, 5.36, 2.0, 0.34, "Khó vì:", size=13, bold=True, color=RED)
    hard = ["Nhiều nguồn vang cùng lúc (đa âm)", "Nhãn có thời điểm tốn công, nên ít",
            "Mô hình ngôn ngữ dễ viết điều không có (ảo giác)", "Hai bộ dữ liệu có thể chung bản ghi gốc"]
    for index, label in enumerate(hard):
        ui.pill(slide, ui.LEFT + 1.0 + index * 2.85, 5.33, 2.75, 0.62, label, fill=RED_SOFT,
                color=RED, size=11.5)
    ui.takeaway(slide, "“Bám sát dự đoán” chưa chắc “đúng với âm thanh”: khóa luận luôn đo riêng hai mức này.")
    kit.notes(slide, """
(1 phút, Phát) Đầu vào là một bản ghi âm dài, như bản ghi S-0009 của tập phát triển ở bên trái: sóng âm, phổ log-mel và nhãn gốc với tiếng chim, sấm, máy bay, xe chạy qua, có lúc chồng nhau.
Hệ thống cho ba đầu ra. Thứ nhất là dòng thời gian sự kiện: lớp, thời điểm bắt đầu, kết thúc và độ tin cậy. Thứ hai là câu mô tả chỉ được viết từ dòng thời gian, nên máy kiểm tra được. Thứ ba là câu trả lời cho câu hỏi về lịch sử bản ghi, kèm bằng chứng là mã bản ghi và khoảng thời gian.
Bài toán khó vì bốn lý do ở hàng dưới. Và một điểm nhóm giữ suốt khóa luận: mô tả khớp với dự đoán chưa có nghĩa là đúng với âm thanh, nếu bước phát hiện sai thì mô tả sai theo.""")


RED_SOFT = "FDECEA"
GOALS = [
    "Dữ liệu có nguồn gốc rõ, tập chia cố định",
    "Phân loại 22 lớp trên DataSEC",
    "SED 21 lớp trên DataSED và tinh chỉnh biên",
    "Đo chuyển giao DataSEC → DataSED",
    "Mô tả bám sát sự kiện và đo ảo giác",
    "Truy hồi kết hợp lọc và ngữ nghĩa",
    "Ứng dụng web từ đầu đến cuối",
]
QUESTIONS = [
    ("Câu hỏi 1", "Huấn luyện thêm trên DataSEC có giúp SED hơn chỉ dùng tiền huấn luyện AudioSet?", "So nhánh C (AudioSet → DataSEC) với nhánh B (AudioSet), nhiều lần chạy, có KTC"),
    ("Câu hỏi 2", "Buộc mô tả bám sát danh sách sự kiện giảm ảo giác bao nhiêu so với viết tự do?", "Ảo giác và bỏ sót giữa các cách sinh, trên cùng kết quả SED"),
    ("Câu hỏi 3", "Truy hồi kết hợp (lọc rồi xếp theo ngữ nghĩa) so với chỉ lọc, chỉ ngữ nghĩa thì sao?", "nDCG@10 và độ đúng bộ lọc; mức liên quan tính từ nhãn gốc"),
]


def objectives(deck: Deck) -> None:
    slide = deck.content(1, "Bảy mục tiêu, ba câu hỏi nghiên cứu và phạm vi")
    kit.text(slide, ui.LEFT, 1.3, 4.3, 0.34, "Bảy mục tiêu", size=14, bold=True, color=NAVY)
    ui.numbered(slide, GOALS, ui.LEFT, 1.72, 4.4, size=12.5, step=0.5)
    for index, (head, question, method) in enumerate(QUESTIONS):
        y = 1.32 + index * 1.17
        kit.box(slide, 5.15, y, 7.68, 1.06, fill=SOFT, line=None, rounded=True)
        ui.pill(slide, 5.28, y + 0.12, 1.3, 0.36, head, fill=NAVY, size=12)
        kit.text(slide, 6.7, y + 0.06, 6.0, 0.55, question, size=12.5, bold=True, color=NAVY)
        kit.text(slide, 6.7, y + 0.6, 6.0, 0.45, method, size=11.5, color=GRAY)
    ui.panel(slide, 5.15, 4.88, 3.78, 1.3, "Trong phạm vi", [
        "Xử lý theo lô, âm thanh môi trường ngoài trời",
        "Mô tả tiếng Anh (đánh giá) và tiếng Việt (giao diện)",
    ], color=GREEN, size=10.5)
    ui.panel(slide, 9.05, 4.88, 3.78, 1.3, "Loại có chủ ý", [
        "Lời nói, người nói; tội phạm, khẩn cấp",
        "Chấm mức nguy hiểm; thời gian thực",
    ], color=RED, size=10.5)
    kit.text(slide, ui.LEFT, 5.38, 4.4, 0.8,
             "Mục tiêu (3) không có câu hỏi riêng: đo bằng F1 theo sự kiện. Câu hỏi 1 so C với B; so C với A sẽ trộn tác dụng của tiền huấn luyện nói chung.",
             size=11.5, italic=True, color=GRAY)
    ui.takeaway(slide, "Mô tả chỉ nói về nguồn âm nghe được: “tiếng kính vỡ lúc 5,4 s” hợp lệ, “phát hiện đột nhập” thì không.")
    kit.notes(slide, """
(1 phút, Phát) Từ bài toán, nhóm đặt bảy mục tiêu ở bên trái, từ chuẩn bị dữ liệu đến ứng dụng web.
Ba câu hỏi nghiên cứu ở bên phải. Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp SED không; phép so đúng là nhánh C với nhánh B, vì cả hai đều dùng AudioSet, so với nhánh A học từ đầu sẽ trộn tác dụng của tiền huấn luyện nói chung. Câu hỏi 2: ràng buộc mô tả giảm ảo giác bao nhiêu. Câu hỏi 3: truy hồi kết hợp lọc và ngữ nghĩa so với từng thành phần.
Phạm vi: xử lý theo lô; mô tả chỉ nói về nguồn âm, không suy ra tình huống như tội phạm hay khẩn cấp, vì dữ liệu không có cơ sở cho các kết luận đó.""")


RELATED = [
    ["Chỉ số SED", "Mesaros 2016 (F1 theo sự kiện); Bilen 2020 (PSDS, tiêu chí giao nhau)", "Dùng sed_eval, psds_eval; độ phủ theo giao nhau làm chỉ số ứng dụng"],
    ["Ghép biên sự kiện", "Ebbers 2024 (cSEBB, +4,1 điểm PSDS-1 trên 13 hệ DCASE 2023); Schmid 2026 (sửa biên khi huấn luyện)", "LBR: học sửa biên sau mô hình, không huấn luyện lại"],
    ["Tiền huấn luyện", "PANNs (Kong 2020); Schmid 2025 theo khung; Frame-MobileNet (Morocutti 2025)", "CNN14 cho Câu hỏi 1; Frame-MobileNet cho hệ cơ sở"],
    ["Ảo giác mô tả âm thanh", "ECHO (Kuan 2024); TAC (Kumar 2026)", "So với dòng thời gian bằng luật máy kiểm được (thứ tự, bằng chứng, từ cấm)"],
    ["RAG trên âm thanh dài", "LA-RAG (Hegde 2026): sự kiện trong SQL, cửa sổ thời gian tuyệt đối", "Thêm bốn điều kiện quan hệ giữa hai sự kiện bằng SQL"],
    ["Rò rỉ dữ liệu", "Weck và Serra 2023; Wijngaard 2025", "Áp dụng cho cặp DataSEC–DataSED"],
    ["Bộ dữ liệu", "Fredianelli 2025 (Scientific Data)", "Bài gốc không báo mô hình cơ sở SED nào trên DataSED"],
]


def related(deck: Deck) -> None:
    slide = deck.content(1, "Văn liệu: phần đã có và phần đề tài làm thêm")
    ui.simple_table(slide, ["Hướng", "Công trình gần nhất (đọc toàn văn)", "Đề tài dùng hoặc làm thêm"],
                    RELATED, ui.LEFT, 1.32, ui.WIDTH, widths=[2.2, 5.4, 4.73], size=12, row_h=0.58)
    ui.takeaway(slide, "Mỗi phần là áp dụng và mở rộng kỹ thuật đã có; phần riêng là tích hợp thành hệ kiểm chứng được.")
    kit.notes(slide, """
(1 phút, Phát) Nhóm đã tra văn liệu cho từng phần và đọc toàn văn các nguồn trích. Cột giữa là công trình gần nhất, cột phải là phần nhóm dùng hoặc làm thêm.
Ba điểm đáng chú ý. Về ghép biên, cSEBB của Ebbers đã có, và Schmid 2026 sửa biên ngay khi huấn luyện; LBR của nhóm sửa biên sau mô hình nên không cần huấn luyện lại. Về ảo giác, đã có ECHO và TAC, nên chỉ số của nhóm là mở rộng. Về RAG, LA-RAG đã lưu sự kiện trong SQL; nhóm không thấy điều kiện quan hệ giữa hai sự kiện trong công trình đó, nên bổ sung bốn điều kiện.
Vì vậy nhóm không khẳng định "lần đầu"; trong phạm vi tra cứu, chưa có công trình nào báo kết quả SED theo sự kiện trên DataSED.""")


# ------------------------------------------------------------------ phần 2
def metrics(deck: Deck) -> None:
    slide = deck.content(2, "Chỉ số: F1 theo sự kiện đòi biên khớp, độ phủ chỉ hỏi có phát hiện")
    ui.figure(slide, ui.SLIDE_FIG / "x04_metric_concept.png", ui.LEFT, 1.32, 7.4, 2.9,
              "Ví dụ dựng tay: một sự kiện tham chiếu 2–8 s và bốn dự đoán")
    cards = [
        ("F1 theo sự kiện (chỉ số chính)", "Dung sai bắt đầu 0,2 s; micro cộng dồn mọi lớp, macro trung bình theo lớp. Chọn hệ bằng micro.", BLUE),
        ("F1 theo đoạn", "Đoạn 1 s: lớp nào có mặt trong từng giây; không phạt lệch biên dưới 1 s.", NAVY),
        ("Độ phủ sự kiện", "Sự kiện tham chiếu được dự đoán cùng lớp phủ ít nhất 10% thời lượng; kèm độ chính xác theo giao nhau.", GREEN),
        ("PSDS-1 / PSDS-2", "Quét cả dải ngưỡng: PSDS-1 nhấn biên đúng, PSDS-2 nhấn tránh nhầm lớp. Chỉ so trên cùng lưới ngưỡng.", GRAY),
    ]
    for index, (head, body, color) in enumerate(cards):
        y = 1.32 + index * 1.2
        ui.panel(slide, 8.05, y, 4.78, 1.1, head, [body], color=color, size=11.5, bullets=False)
    ui.tiles(slide, [
        ("Mô tả", "ảo giác (nhắc nguồn không có), bỏ sót (lớp không được nhắc), suy diễn bối cảnh, gọi tên quá cụ thể", NAVY),
        ("Truy hồi", "nDCG@10; độ đúng bộ lọc; khẳng định thiếu bằng chứng; mức liên quan tính từ nhãn gốc", NAVY),
        ("KTC 95%", "bootstrap ghép cặp theo bản ghi, 1.000 lần lặp; KTC chứa 0 thì không gọi là cải thiện", RED),
    ], ui.LEFT, 4.35, 7.4, 1.8, cols=3, value_size=17, size=11)
    ui.takeaway(slide, "Một dự đoán có thể đúng về phát hiện mà sai về biên: vì vậy báo cả F1 theo sự kiện lẫn độ phủ sự kiện.")
    kit.notes(slide, """
(1 phút 15 giây, Phát) Vì kết quả phụ thuộc nhiều vào cách đo, nhóm giải thích chỉ số trước. Hình trái là ví dụ dựng tay: một sự kiện tham chiếu từ 2 đến 8 giây và bốn dự đoán. Dự đoán A khớp cả hai cách đo. Dự đoán B có điểm bắt đầu lệch quá dung sai 0,2 giây: F1 theo sự kiện tính là sai hoàn toàn, nhưng độ phủ vẫn tính là đã phát hiện. Dự đoán C bị cắt đôi, cũng vậy. D bỏ sót thì sai ở cả hai.
Chỉ số chính là F1 theo sự kiện với dung sai 0,2 giây, báo cả micro và macro; nhóm chọn hệ bằng micro vì luật chọn đã ghi trước bằng micro. Bên cạnh là F1 theo đoạn 1 giây, độ phủ sự kiện và PSDS. Mọi so sánh có khoảng tin cậy bootstrap ghép cặp; khoảng chứa 0 thì nhóm không gọi là cải thiện.""")


def datasets(deck: Deck) -> None:
    slide = deck.content(2, "Hai bộ dữ liệu: lớp lệch mạnh, độ dài sự kiện trải ba bậc")
    ui.figure(slide, ui.GON / "r01_data_profile.png", ui.LEFT, 1.32, 6.5, 3.35,
              "Hình 3.1: số tệp DataSEC và số sự kiện DataSED theo tập")
    ui.figure(slide, ui.GON / "r02_event_duration.png", 7.15, 1.32, 5.68, 3.35,
              "Hình 3.2: độ dài sự kiện theo lớp (thang log)")
    ui.tiles(slide, [
        ("5.048 tệp · 23,71 giờ", "DataSEC: đoạn rời, 22 lớp cấp trên, 28 lớp con; dùng cho phân loại", NAVY),
        ("717 bản ghi · 18,68 giờ", "DataSED: nhãn mạnh, 4.034 sự kiện đa âm thuộc 21 lớp", NAVY),
        ("57,5%", "DataSEC là voices và music → lấy mẫu cân bằng lớp khi huấn luyện", RED),
        ("0,41 s → 296,5 s", "độ dài sự kiện DataSED, trung vị 5,8 s; lớp ngắn horn, lớp dài propeller_aircrafts", BLUE),
    ], ui.LEFT, 4.78, ui.WIDTH, 1.4, cols=4, value_size=16, size=11.5)
    ui.takeaway(slide, "Với lớp dài hàng chục giây, lệch 0,2 s chỉ là phần rất nhỏ nhưng vẫn bị F1 theo sự kiện tính là sai.")
    kit.notes(slide, """
(1 phút, Phát) Nhóm dùng hai bộ dữ liệu công bố năm 2025 của cùng một nhóm tác giả, giấy phép CC BY-NC-SA 4.0 nên nhóm không phát hành trọng số. Mọi thống kê đo trực tiếp từ tệp tải về: bản DataSEC nhóm dùng có 5.048 tệp, khác 4.292 tệp trong bài báo vì lỗi thừa tệp ở lớp Music, được sửa ở bản 4 sau khi dữ liệu đã khóa.
DataSEC gồm các đoạn rời để phân loại, rất lệch: voices và music chiếm 57,5%, nên khi huấn luyện nhóm lấy mẫu cân bằng lớp. DataSED gồm 717 bản ghi dài có nhãn mạnh, 4.034 sự kiện đa âm thuộc 21 lớp. Hình phải cho thấy độ dài sự kiện trải từ dưới 1 giây đến vài trăm giây. Điều này giải thích một phần vì sao F1 theo sự kiện thấp: lệch 0,2 giây ở một sự kiện dài vẫn bị tính sai hoàn toàn.""")


def _threshold_line(slide, x, y, w) -> None:
    """Trục độ tương đồng 0,85–1,00 với hai ngưỡng và hai mốc đo được khi hiệu chuẩn."""
    def at(value: float) -> float:
        return x + w * (value - 0.85) / 0.15
    kit.box(slide, at(0.85), y, at(0.95) - at(0.85), 0.42, fill="FFF4DB", line=None)
    kit.box(slide, at(0.95), y, at(1.0) - at(0.95), 0.42, fill=GREEN_FILL, line=None)
    kit.text(slide, at(0.85), y + 0.06, at(0.95) - at(0.85), 0.3, "nghe lại bằng tai (0,85–0,95)",
             size=11, color="8A5A00", align=PP_ALIGN.CENTER)
    kit.text(slide, at(0.95), y + 0.06, at(1.0) - at(0.95), 0.3, "trùng (≥ 0,95)", size=11,
             color=GREEN, bold=True, align=PP_ALIGN.CENTER)
    for value, label, color, top in [(0.9205, "cặp âm cao nhất 0,9205", RED, True),
                                     (1.0, "cặp dương thấp nhất 1,0000", GREEN, False)]:
        ui.line(slide, at(value), y - 0.12, at(value), y + 0.54, color=color, width=2.5)
        kit.text(slide, at(value) - 1.6, y + (0.58 if top else -0.42), 1.9 if top else 1.65, 0.32,
                 label, size=10.5, bold=True, color=color,
                 align=PP_ALIGN.CENTER if top else PP_ALIGN.RIGHT)


def dedup(deck: Deck) -> None:
    slide = deck.content(2, "Hai bộ chung tác giả: kiểm trùng ba tầng trước khi huấn luyện")
    ui.flow(slide, [
        ("D0 Tệp nén", "Kích thước, MD5 khớp công bố", GRAY),
        ("D1 Kiểm kê", "Tần số, kênh, SHA-256 từng tệp", GRAY),
        ("D2 Nhãn", "Bảng sự kiện; nhãn gốc không sửa", GRAY),
        ("D3 Tìm trùng", "Mã băm tệp, mã băm tín hiệu, dấu vân MFCC", RED),
        ("D4 Chia tập", "Theo nhóm trùng; 5 kiểm tra", BLUE),
    ], ui.LEFT, 1.32, ui.WIDTH, 1.22, gap=0.3, size=11.5, head_size=13)
    kit.text(slide, ui.LEFT, 2.72, 6.2, 0.34, "Ngưỡng tầng 3 chọn bằng dữ liệu (24 cặp dương, 5.000 cặp âm)",
             size=12.5, bold=True, color=NAVY)
    _threshold_line(slide, ui.LEFT + 0.1, 3.55, 6.0)
    kit.text(slide, ui.LEFT, 4.62, 6.2, 1.5, [
        "Cặp chồng nhau từ 3 s trở lên mới xét; không cặp âm nào đạt 0,95.",
        "Ví dụ: Sirens-0046 (DataSEC) và S-0233 (DataSED) giống nhau 1,000000 trên đoạn chồng dài 35 s: đoạn DataSEC là trích đoạn của bản ghi DataSED.",
    ], size=11.5, bullets=True, color=ui.TEXT)
    ui.tiles(slide, [
        ("3 nhóm", "trùng giữa DataSEC và DataSED (84 nhóm trùng tất cả)", RED),
        ("35 cặp", "nghe và duyệt tay: 10 trùng, 1 không chắc (xử lý như trùng), 24 khác", NAVY),
        ("11 đoạn", "DataSEC trùng tập phát triển hoặc kiểm tra DataSED → loại khỏi tiền huấn luyện (0,2179%)", RED),
        ("130 đoạn", "tổng số bị loại, cộng 119 đoạn trùng ngay trong DataSEC", GRAY),
    ], 6.95, 2.72, 5.88, 3.45, cols=2, value_size=21, size=11.5)
    ui.takeaway(slide, "Rò rỉ giữa hai bộ là có thật; không kiểm trùng thì Câu hỏi 1 sẽ đo trên dữ liệu mô hình đã nghe.")
    kit.notes(slide, """
(1 phút 15 giây, Phát) Hai bộ dữ liệu cùng tác giả và cùng lĩnh vực, nên nhóm giả định chúng có thể chung bản ghi gốc cho tới khi đo được điều ngược lại. Dữ liệu đi qua năm cổng D0 đến D4; cổng sau chỉ chạy khi cổng trước đạt.
Cổng quan trọng nhất là D3, tìm trùng ở ba tầng. Tầng 3 so dấu vân MFCC theo từng giây; ngưỡng được chọn bằng dữ liệu: cặp dương thấp nhất 1,0000, cặp âm cao nhất 0,9205, nên ngưỡng trùng đặt ở 0,95 và vùng 0,85 đến 0,95 được nghe lại bằng tai.
Kết quả xác nhận rủi ro: ba nhóm trùng giữa hai bộ, ví dụ Sirens-0046 và S-0233 giống nhau tuyệt đối trên 35 giây. Nhóm nghe tay 35 cặp, cuối cùng loại 11 đoạn DataSEC khỏi dữ liệu tiền huấn luyện.""")


def splits(deck: Deck) -> None:
    slide = deck.content(2, "Tập chia khóa bằng mã băm; nhãn thiếu và độ nhất quán của nhãn")
    ui.simple_table(slide, ["Bộ", "Chia theo", "Huấn luyện", "Phát triển", "Kiểm tra", "Mã băm"], [
        ["DataSEC", "lớp, 70/15/15", "3434", "744", "740", "e8d3099010ac…"],
        ["DataSED", "bản ghi, 60/20/20", "438", "137", "142", "d2924a5e45c2…"],
    ], ui.LEFT, 1.32, 7.0, widths=[1.1, 1.7, 1.1, 1.05, 0.95, 1.6], size=12, row_h=0.42)
    ui.panel(slide, ui.LEFT, 2.75, 7.0, 2.0, "Cổng D4: năm điều kiện trước khi khóa (cả hai bộ đạt 5/5)", [
        "Không nhóm trùng, mã băm hay cặp trùng nào nằm ở hai tập",
        "Lớp nào cũng có mẫu ở mỗi tập; các đoạn đã loại thật sự vắng mặt",
        "Thử ngược: bỏ danh sách loại trừ → điều kiện thứ năm thất bại, đúng tệp Sirens-0046.wav",
    ], size=12)
    ui.note_box(slide, ui.LEFT, 4.88, 7.0, 1.28, "Bản ghi thiếu nhãn", [
        "Nhãn đa âm chỉ phủ 703/717 bản ghi: 14 bản ghi wind_turbine (S-0704 đến S-0717) → chỉ chấm bản ghi có nhãn: tập phát triển 134, tập kiểm tra 139",
    ], size=11.5)
    kit.text(slide, 7.75, 1.3, 5.08, 0.36, "8 cặp bản ghi giống hệt, được gán nhãn hai lần", size=13,
             bold=True, color=NAVY)
    ui.tiles(slide, [
        ("67/94", "biên sự kiện lệch không quá 0,2 s giữa hai lần gán", NAVY),
        ("2/8", "cặp bất đồng về lớp hoặc số sự kiện", RED),
        ("0,5785", "F1 theo sự kiện giữa hai lần gán (dung sai 0,2 s)", BLUE),
        ("0,7425", "F1 theo đoạn 1 s giữa hai lần gán", GREEN),
    ], 7.75, 1.74, 5.08, 4.42, cols=2, value_size=26, size=12)
    ui.takeaway(slide, "Dung sai 0,2 s chặt hơn độ nhất quán của chính nhãn: 0,5785 là mức đồng thuận quan sát, không phải trần tuyệt đối.")
    kit.notes(slide, """
(1 phút, Phát) Đơn vị chia là nhóm trùng, không phải từng tệp, nên các tệp giống nhau luôn nằm cùng một tập. Cổng D4 kiểm năm điều kiện; nhóm còn thử ngược để chắc cổng không đạt một cách rỗng: bỏ danh sách loại trừ thì điều kiện thứ năm thất bại đúng ở tệp Sirens-0046. Sau đó hai tập chia được khóa bằng SHA-256.
Hai phát hiện về nhãn. Một, 14 bản ghi wind_turbine không có nhãn đa âm; nhóm không chia lại mà chỉ chấm trên bản ghi có nhãn, nên tập kiểm tra còn 139 bản ghi. Hai, DataSED có 8 cặp bản ghi giống hệt được gán nhãn hai lần. Coi một lần gán là dự đoán của lần kia thì F1 theo sự kiện chỉ 0,5785. Nhóm dùng con số này làm mức tham chiếu khi đọc kết quả SED.""")


def protocol(deck: Deck) -> None:
    slide = deck.content(2, "Quy tắc đánh giá: chọn ngoài mẫu, khóa bằng git, đo kiểm tra một lần")
    kit.text(slide, ui.LEFT, 1.3, 5.0, 0.34, "Dự đoán ngoài mẫu: 564 bản ghi có nhãn, chia 5 phần",
             size=13, bold=True, color=NAVY)
    oof_grid(slide, ui.LEFT, 1.72, 5.0, 2.7)
    kit.text(slide, ui.LEFT, 4.5, 5.0, 0.7,
             "Mỗi bản ghi được dự đoán bởi mô hình không học trên nó; hai ứng viên so bằng bootstrap ghép cặp trên cùng 564 bản ghi.",
             size=11.5, color=GRAY, italic=True)
    steps = [
        ("Chọn", "Ngưỡng, cSEBB, LBR, cấu hình: trên tập phát triển và dự đoán ngoài mẫu", BLUE),
        ("Khóa", "Lựa chọn lưu vào git trước khi sinh dự đoán cho tập kiểm tra", NAVY),
        ("Đo", "Tập kiểm tra: mỗi cấu hình đã khóa chỉ đo một lần, không chọn lại", GREEN),
        ("Ghi sổ", "Mọi lượt dùng tập kiểm tra: 42 lượt đánh giá SED", GRAY),
    ]
    for index, (head, body, color) in enumerate(steps):
        y = 1.32 + index * 0.98
        ui.pill(slide, 5.85, y + 0.14, 1.2, 0.5, head, fill=color, size=13)
        kit.text(slide, 7.2, y + 0.06, 5.63, 0.7, body, size=12.5, anchor=MSO_ANCHOR.MIDDLE)
        if index < len(steps) - 1:
            kit.text(slide, 6.25, y + 0.62, 0.4, 0.36, "▼", size=11, color=GRAY, align=PP_ALIGN.CENTER)
    ui.tiles(slide, [
        ("ρ = 0,62", "tương quan hạng tập phát triển – tập kiểm tra ở vòng chọn hệ mốc", RED),
        ("39–48%", "ngưỡng riêng từng lớp giảm khi sang tập kiểm tra (chung: 2–15%)", RED),
    ], 5.85, 5.25, 6.98, 0.92, cols=2, value_size=18, size=11)
    ui.takeaway(slide, "Tập phát triển 134 bản ghi quá nhiễu để xếp hạng → chuyển sang chọn trên dự đoán ngoài mẫu.")
    kit.notes(slide, """
(1 phút, Phát) Quy tắc đánh giá là phần nhóm giữ chặt nhất. Tập kiểm tra chỉ dùng để đo cấu hình đã khóa: lựa chọn được lưu vào git trước khi sinh dự đoán kiểm tra, mỗi cấu hình chỉ đo một lần, và mọi lượt dùng tập kiểm tra được ghi sổ, tổng 42 lượt cho SED.
Trong quá trình làm, nhóm thấy chọn trên tập phát triển 134 bản ghi quá nhiễu: tương quan hạng giữa tập phát triển và tập kiểm tra chỉ 0,62, và ngưỡng riêng từng lớp giảm 39 đến 48% khi sang tập kiểm tra. Vì vậy nhóm gộp tập huấn luyện và tập phát triển có nhãn thành 564 bản ghi, chia 5 phần như lưới bên trái; mỗi bản ghi được dự đoán bởi mô hình chưa học nó. Mọi ứng viên sau đó được so trên cùng các dự đoán ngoài mẫu này.""")


SLIDES = [agenda, why, problem, objectives, related, metrics, datasets, dedup, splits, protocol]

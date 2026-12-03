# ruff: noqa: E501  (nội dung slide: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ bảo vệ, phần 5–6 (slide 31–35) và 9 slide phụ lục. Số chép từ Chương 5–7 và phụ lục bản gọn."""

from __future__ import annotations

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import ui
from scripts.thesis_slides.ui import BLUE, GRAY, GREEN, NAVY, RED

ERD = ui.ROOT / "report" / "final_figures" / "s06_erd.png"


def deployment(deck: Deck) -> None:
    slide = deck.content(5, "Hệ thống: ba dịch vụ chạy cục bộ, API không nạp PyTorch")
    ui.figure(slide, ui.GON / "t01_tech_stack.png", ui.LEFT, 1.32, 4.85, 3.64,
              "Hình 5.1: công nghệ theo tầng, phiên bản đọc từ tệp cấu hình")
    ui.panel(slide, 5.5, 1.32, 3.6, 2.3, "Yêu cầu", [
        "5 chức năng: nhận bản ghi; nguồn, lúc nào, bao lâu; mô tả EN/VI; hỏi EN/VI; kết quả có bằng chứng",
        "3 phi chức năng: chạy trên máy cá nhân, thời gian chấp nhận được, không kết luận ngoài bằng chứng",
    ], size=11)
    ui.panel(slide, 9.23, 1.32, 3.6, 2.3, "Ba lựa chọn chính", [
        "**pgvector**: lọc, điều kiện thời gian và xếp hạng vector trong một câu SQL",
        "**llama.cpp** chạy Qwen3.5-9B trên máy, không gửi dữ liệu ra ngoài",
        "**API không nạp torch**: suy luận là dịch vụ riêng",
    ], size=11)
    ui.flow(slide, [
        ("Tải lên", "WAV, FLAC, OGG, MP3; ≤ 50 MB, ≤ 600 s; trùng SHA-256 → trả mã cũ", BLUE),
        ("Suy luận", "Hệ cơ sở + LBR ứng dụng → dòng thời gian, mô tả, vector", NAVY),
        ("Lưu", "5 bảng ghi trong một giao dịch; lỗi thì hoàn tác", GREEN),
    ], 5.5, 3.78, 7.33, 1.15, size=10.5, head_size=12)
    ui.flow(slide, [
        ("Câu hỏi", "llama.cpp → bộ lọc JSON; người dùng sửa thẻ", BLUE),
        ("Truy hồi", "Một câu SQL: lọc, điều kiện thời gian, vector", NAVY),
        ("Trả lời", "Chỉ khẳng định trên kết quả thỏa bộ lọc, kèm thời điểm", GREEN),
    ], 5.5, 5.05, 7.33, 1.12, size=10.5, head_size=12)
    kit.text(slide, ui.LEFT, 5.05, 4.85, 1.12, [
        "Thiếu llama.cpp: vẫn truy vấn được bằng bộ lọc thủ công",
        "Chưa có: đăng nhập, xử lý luồng thu liên tục",
    ], size=11, bullets=True, color=GRAY)
    ui.takeaway(slide, "Docker Compose dựng db, inference, api bằng một lệnh; dữ liệu không rời máy.")
    kit.notes(slide, """
(1 phút, Tính) Phần 5 là hệ thống. Yêu cầu gồm năm chức năng và ba phi chức năng, trong đó quan trọng nhất là chạy trên máy cá nhân và không kết luận ngoài bằng chứng. Hình trái là công nghệ theo tầng; ba lựa chọn chính: PostgreSQL với pgvector để lọc, điều kiện thời gian và xếp hạng vector nằm trong một câu SQL; llama.cpp chạy mô hình ngôn ngữ trên máy; và API không nạp PyTorch, suy luận tách thành dịch vụ riêng.
Hai luồng ở bên phải. Luồng tải lên kiểm định dạng, kích thước, độ dài; tệp đã có thì trả lại mã cũ; năm bảng được ghi trong một giao dịch, lỗi thì hoàn tác. Luồng hỏi đáp phân tích câu hỏi thành bộ lọc mà người dùng sửa được; nếu không có llama.cpp, vẫn dùng bộ lọc thủ công được.""")


def interface(deck: Deck) -> None:
    slide = deck.content(5, "Giao diện và thời gian xử lý trên CPU")
    ui.figure(slide, ui.SHOTS / "01-overview.png", ui.LEFT, 1.32, 5.75, 4.0,
              "Màn hình chính: dòng thời gian theo họ lớp, mô tả, bảng sự kiện")
    ui.figure(slide, ui.SHOTS / "03-filter-chip.png", 6.4, 1.32, 2.9, 2.46,
              "Câu hỏi → thẻ bộ lọc sửa được")
    ui.figure(slide, ui.SHOTS / "04-rag-evidence.png", 9.45, 1.32, 3.38, 2.46,
              "Câu trả lời, chip thời gian bấm là nghe")
    ui.simple_table(slide, ["Đại lượng (CPU)", "n", "Trung vị", "p95"], [
        ["Tải lên + phân tích (giây)", "10", "3,89", "11,96"],
        ["Hệ số thời gian thực", "10", "0,072", "0,294"],
        ["Truy vấn kết hợp (giây)", "5", "0,221", "0,302"],
        ["Độ dài âm thanh (giây)", "10", "3,4 đến 179,6", "—"],
    ], 6.4, 4.02, 6.43, widths=[2.6, 0.55, 1.75, 1.53], size=11, row_h=0.4)
    kit.text(slide, ui.LEFT, 5.45, 5.75, 0.72, [
        "Hệ phục vụ khớp hệ đã đo: 691 trên 692 sự kiện trùng trên GPU; mức khớp trên CPU chưa đo.",
    ], size=11, color=GRAY, italic=True)
    ui.takeaway(slide, "Phân tích âm thanh chạy trên CPU; chỉ bộ phân tích câu hỏi cần máy chủ llama.cpp.")
    kit.notes(slide, """
(1 phút, Tính) Đây là giao diện. Màn hình chính có dòng thời gian với sóng âm và các làn gom theo họ lớp, mô tả mỗi câu một dòng, và bảng sự kiện. Khi hỏi, câu hỏi được tách thành các thẻ bộ lọc mà người dùng sửa được trước khi tìm; câu trả lời có chip thời gian, bấm là nghe đúng đoạn đó, và phần gần khớp để riêng.
Thời gian đo trên CPU với 10 bản ghi của tập huấn luyện dài từ 3,4 đến 179,6 giây: trung vị 3,89 giây cho một lần tải lên và phân tích, hệ số thời gian thực 0,072; truy vấn 0,221 giây. Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: 691 trên 692 sự kiện trùng trên GPU.""")


GOALS = [
    ("(1) Dữ liệu, tập chia cố định", "Đạt", "Kiểm trùng ba tầng, cổng D4 đạt 5/5, khóa bằng SHA-256"),
    ("(2) Phân loại 22 lớp DataSEC", "Đạt", "Macro-F1 0,8466"),
    ("(3) SED 21 lớp, tinh chỉnh biên", "Một phần", "0,2965; khoảng 51% mức đồng thuận; biên vẫn là nút thắt"),
    ("(4) Chuyển giao DataSEC → DataSED", "Đạt (âm tính)", "Không có khác biệt đo được, cả hai thế hệ SED"),
    ("(5) Mô tả bám sát sự kiện", "Đạt", "Không vi phạm so với dự đoán; lỗi do SED vẫn còn"),
    ("(6) Truy hồi lọc + ngữ nghĩa", "Một phần", "Kết hợp thua ở ba kho; bổ sung cao hơn cả hai"),
    ("(7) Ứng dụng web", "Đạt, có giới hạn", "Chạy CPU; chưa đăng nhập, chưa thử với người dùng thật"),
]


def conclusions(deck: Deck) -> None:
    slide = deck.content(6, "Trả lời ba câu hỏi nghiên cứu và mức đạt bảy mục tiêu")
    answers = [
        ("Câu hỏi 1", "Thêm DataSEC không tạo khác biệt đo được: C − B −0,0029 [−0,0254; +0,0199]. Tiền huấn luyện AudioSet thì giúp rõ.", GRAY),
        ("Câu hỏi 2", "Ràng buộc loại ảo giác, suy diễn bối cảnh, gọi tên quá cụ thể; cái giá là bỏ sót. So với nhãn gốc, lỗi còn lại do SED.", GREEN),
        ("Câu hỏi 3", "Lọc cứng luôn đúng điều kiện nhưng bị chặn bởi độ phủ; chế độ bổ sung hơn chỉ ngữ nghĩa +0,041 đến +0,097.", BLUE),
        ("SED", "LBR chính: 0,1806 → 0,2965, hiệu +0,1159 [+0,0741; +0,1593]; đổi lại F1 theo đoạn và PSDS-2.", NAVY),
    ]
    for index, (head, body, color) in enumerate(answers):
        y = 1.32 + index * 1.2
        ui.pill(slide, ui.LEFT, y + 0.05, 1.35, 0.36, head, fill=color, size=12)
        kit.text(slide, ui.LEFT + 1.5, y, 4.9, 1.1, body, size=11.5)
    left = 7.05
    kit.text(slide, left, 1.28, 5.78, 0.34, "Bảy mục tiêu (Bảng 7.1)", size=13.5, bold=True, color=NAVY)
    for index, (goal, level, evidence) in enumerate(GOALS):
        y = 1.68 + index * 0.65
        kit.text(slide, left, y, 3.75, 0.3, goal, size=11.5, bold=True)
        ui.status(slide, left + 3.85, y, 1.93, level)
        kit.text(slide, left, y + 0.29, 5.78, 0.34, evidence, size=10.5, color=GRAY)
    ui.takeaway(slide, "Bốn mục tiêu đạt, hai đạt một phần, một đạt có giới hạn; kết quả âm tính được báo nguyên văn.")
    kit.notes(slide, """
(1 phút 15 giây, Tính) Phần 6, kết luận. Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được. Câu hỏi 2: ràng buộc loại các lỗi của bộ sinh, cái giá là bỏ sót, và so với nhãn gốc thì lỗi còn lại do SED. Câu hỏi 3: lọc cứng luôn đúng điều kiện nhưng xếp hạng bị chặn bởi độ phủ sự kiện; chế độ bổ sung khắc phục được. Về SED, LBR chính là cải thiện lớn nhất, có đánh đổi.
Bên phải là mức đạt bảy mục tiêu. Hai mục chỉ đạt một phần: SED mới khoảng 51% mức đồng thuận giữa hai lần gán nhãn, và truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho. Ứng dụng đạt nhưng chưa có đăng nhập và chưa thử với người dùng thật.""")


CONTRIBUTIONS = [
    ["1", "Bộ sinh mô tả bám sát sự kiện, máy kiểm tra được", "Có được nhờ cấu tạo ngữ pháp; giao diện dùng mô tả theo mẫu"],
    ["2", "Bộ chỉ số đo mức bám sát của mô tả, có KTC", "Áp dụng và mở rộng; mẫu đối chiếu với người đọc nhỏ"],
    ["3", "Đo chuyển giao có kiểm soát trùng giữa hai bộ dữ liệu", "Áp dụng cho cặp DataSEC–DataSED; kết quả âm tính"],
    ["4", "RAG trên dòng thời gian sự kiện, điều kiện giữa hai sự kiện", "Kết hợp vẫn thua chỉ ngữ nghĩa ở nhóm quan hệ thời gian"],
    ["5", "LBR sau bước phát hiện: +0,1159 trên tập kiểm tra", "Đổi lại F1 theo đoạn, độ phủ, PSDS-2; chưa kiểm bộ dữ liệu khác"],
    ["6", "Giao thức chống chọn theo tập kiểm tra, sổ 42 lượt", "Là quy trình của dự án, không phải phương pháp mới"],
]


def wrapup(deck: Deck) -> None:
    slide = deck.content(6, "Đóng góp, hạn chế và hướng phát triển")
    ui.simple_table(slide, ["Số", "Đóng góp", "Giới hạn"], CONTRIBUTIONS, ui.LEFT, 1.32, 7.4,
                    widths=[0.45, 3.65, 3.3], size=10.5, row_h=0.6)
    ui.warn(slide, 8.05, 1.32, 4.78, 2.35, "Hạn chế", [
        "139 bản ghi kiểm tra, khoảng tin cậy rộng",
        "Chưa thử với bản ghi thu tại Việt Nam",
        "Bộ đo bắt 62% nguồn âm ngoài hệ lớp",
        "Không đo mức âm (dBA): chỉ sàng lọc nguồn âm",
    ], size=11)
    ui.note_box(slide, 8.05, 3.8, 4.78, 2.37, "Hướng phát triển", [
        "**Trước hết**: thử thực địa với bản ghi thu tại Việt Nam",
        "Kiểm LBR trên bộ dữ liệu khác",
        "Bộ mã hóa phân giải thời gian cao hơn cho lớp ngắn",
        "Ghép với máy đo mức âm cho bài toán QCVN 26:2025",
    ], size=11)
    ui.takeaway(slide, "Mỗi đóng góp đi kèm mức khẳng định; không có khẳng định “lần đầu”.")
    kit.notes(slide, """
(1 phút, Tính) Sáu đóng góp, mỗi đóng góp đi kèm giới hạn của nó. Nhóm nói rõ: đóng góp 1 có được nhờ cấu tạo ngữ pháp; đóng góp 2 và 3 là áp dụng và mở rộng các công trình đã có; đóng góp 6 là quy trình của dự án chứ không phải phương pháp mới. Đóng góp có số đo rõ nhất là LBR.
Hạn chế lớn nhất là tập kiểm tra nhỏ và chưa có dữ liệu thu tại Việt Nam. Vì vậy hướng phát triển đầu tiên là thử thực địa; sau đó kiểm LBR trên bộ dữ liệu khác, và nếu muốn đi tới bài toán quy chuẩn tiếng ồn thì phải ghép với máy đo mức âm, vì hệ thống hiện chỉ trả lời nguồn âm nào, lúc nào.""")


def closing(deck: Deck) -> None:
    ui.dark_statement(deck, "CẢM ƠN HỘI ĐỒNG ĐÃ LẮNG NGHE", [
        "Mô tả và câu trả lời đúng đến đâu là do SED phát hiện được bao nhiêu sự kiện.",
        "LBR chính: 0,1806 → 0,2965 trên tập kiểm tra",
        "Mô tả có ràng buộc: không ảo giác so với danh sách sự kiện",
        "Truy hồi: chế độ bổ sung cao hơn cả hai chế độ gốc ở bốn kho",
    ], "Nhóm xin được nghe câu hỏi và góp ý của hội đồng. Phụ lục ở các slide sau.", """
(15 giây, Tính) Tóm lại một câu: mô tả và câu trả lời đúng đến đâu là do SED phát hiện được bao nhiêu sự kiện. Nhóm em xin cảm ơn thầy cô trong hội đồng đã lắng nghe, và xin được nghe câu hỏi cùng góp ý.""")


SLIDES = [deployment, interface, conclusions, wrapup, closing]


# ---------------------------------------------------------------- phụ lục


def appendix_per_class(deck: Deck) -> None:
    slide = deck.appendix_slide("F1 theo lớp: hệ cơ sở và LBR chính, tập kiểm tra")
    ui.figure(slide, ui.GON / "r07_per_class.png", ui.LEFT, 1.32, 7.2, 5.0,
              "Hình 6.7: F1 theo sự kiện theo lớp, 139 bản ghi")
    ui.simple_table(slide, ["Lớp", "n", "Cơ sở", "LBR chính"], [
        ["workshop", "69", "0,4505", "**0,6992**"],
        ["vacuum_cleaner_fan_hairdryer", "17", "0,3030", "**0,5625**"],
        ["cicadas_and_crickets", "70", "0,3182", "**0,5588**"],
        ["music", "36", "**0,5161**", "0,5000"],
        ["propeller_aircrafts", "26", "**0,0976**", "0,0588"],
        ["birds", "29", "0,0000", "0,0000"],
        ["vehicle_idling", "33", "0,0000", "0,0000"],
        ["vehicle_pass_by", "70", "0,0000", "0,0000"],
    ], 7.95, 1.32, 4.88, widths=[2.45, 0.5, 0.9, 1.03], size=10.5, row_h=0.4)
    kit.text(slide, 7.95, 5.1, 4.88, 1.1,
             "Ba lớp cuối đứng ở 0: mô hình gốc không sinh hộp đúng lớp, LBR không có gì để tinh chỉnh.",
             size=11, italic=True, color=GRAY)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi lớp nào được lợi từ LBR. Tăng mạnh nhất ở lớp kéo dài bị mở sớm; hai lớp giảm là music và propeller_aircrafts; ba lớp đứng ở 0.")


def appendix_psds(deck: Deck) -> None:
    slide = deck.appendix_slide("PSDS phụ thuộc lưới ngưỡng; vì sao PSDS-2 giảm")
    ui.figure(slide, ui.GON / "c06_psds_grid.png", ui.LEFT, 1.32, 8.0, 3.4,
              "Hình 6.8: PSDS theo lưới ngưỡng, tập kiểm tra")
    ui.simple_table(slide, ["Đại lượng (chẩn đoán trên tập phát triển)", "Giá trị"], [
        ["Hiệu F1 theo sự kiện micro (v2 − v1)", "+0,0534"],
        ["Δ PSDS-1 (lưới tuyến tính)", "+0,0114"],
        ["Δ PSDS-2 (lưới tuyến tính)", "−0,0078"],
        ["H1 — lưới ngưỡng (PSDS-2)", "đủ điều kiện"],
        ["H2 — lợi ích quanh điểm vận hành", "không"],
        ["H3 — alpha_st = 0 (PSDS-2)", "đủ điều kiện"],
    ], 8.7, 1.32, 4.13, widths=[3.0, 1.13], size=10.5, row_h=0.42)
    ui.note_box(slide, ui.LEFT, 4.85, ui.WIDTH, 1.3, "Đọc", [
        "Với lưới ngưỡng ban đầu, 542 hộp của LBR không bao giờ được tính → mọi so sánh PSDS dùng chung lưới log ghi trước",
        "PSDS-2 thưởng nhận dạng trên toàn dải ngưỡng; LBR bỏ hộp yếu nên mất phần đó",
    ], size=11.5)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi vì sao PSDS-2 giảm khi F1 theo sự kiện tăng. PSDS tính trên cả dải ngưỡng; lưới ngưỡng và tham số alpha_st đều ảnh hưởng.")


def appendix_parser(deck: Deck) -> None:
    slide = deck.appendix_slide("Bộ phân tích câu hỏi và nDCG@10 theo nhóm câu truy vấn")
    ui.simple_table(slide, ["Tập", "n", "Hợp lược đồ", "Đúng hoàn toàn", "Độ chính xác theo lớp", "Đúng điều kiện thời gian"], [
        ["Câu theo mẫu", "200", "1,0000", "0,8550", "1,0000", "0,7667"],
        ["Câu diễn đạt lại", "40", "1,0000", "0,9250", "0,9836", "1,0000"],
    ], ui.LEFT, 1.32, ui.WIDTH, widths=[2.2, 0.8, 1.7, 2.0, 2.6, 3.03], size=11.5, row_h=0.42)
    kit.text(slide, ui.LEFT, 2.65, 7.4, 0.34, "nDCG@10 theo nhóm câu truy vấn: kết hợp / chỉ ngữ nghĩa (tập kiểm tra)",
             size=12.5, bold=True, color=NAVY)
    ui.simple_table(slide, ["Kho", "Thời lượng", "Một lớp", "Nhiều lớp", "Quan hệ thời gian"], [
        ["Hệ mốc", "0,762 / 0,621", "0,761 / 0,733", "0,151 / 0,387", "0,126 / 0,426"],
        ["Hệ cơ sở", "0,701 / 0,583", "0,747 / 0,737", "0,090 / 0,264", "0,134 / 0,330"],
        ["LBR chính", "0,611 / 0,534", "0,773 / 0,774", "0,140 / 0,325", "0,209 / 0,398"],
        ["LBR ứng dụng", "0,827 / 0,650", "0,847 / 0,828", "0,576 / 0,592", "0,501 / 0,501"],
    ], ui.LEFT, 3.05, 7.4, widths=[1.5, 1.45, 1.45, 1.45, 1.55], size=11, row_h=0.45, shade_rows=(3,))
    ui.panel(slide, 8.1, 2.65, 4.73, 3.52, "Đọc", [
        "llama.cpp + Qwen3.5-9B, lược đồ JSON ép 21 lớp và bốn quan hệ thời gian",
        "Lỗi chủ yếu ở điều kiện thời gian: đảo vai trò a và b, nhầm within thành overlaps",
        "Bộ lọc do bộ phân tích sinh ra làm nDCG@10 thấp hơn bộ lọc chuẩn 0,006 đến 0,015",
        "Nhóm câu nhiều lớp và quan hệ thời gian là nơi kết hợp thua rõ nhất",
    ], size=11)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về bộ phân tích câu hỏi. Lỗi của nó ảnh hưởng ít hơn nhiều so với lỗi của SED; giao diện cho người dùng sửa thẻ bộ lọc.")


def appendix_ranking(deck: Deck) -> None:
    slide = deck.appendix_slide("11 ứng viên vòng chọn hệ mốc: tập phát triển và tập kiểm tra")
    rows = [
        ["1", "Hệ mốc", "cSEBB", "0,2383", "0,0562", "0,1643"],
        ["2", "f4", "ngưỡng chung", "0,2354", "0,0585", "0,1543"],
        ["3", "g2", "cSEBB", "0,2319", "0,0418", "0,1722"],
        ["4", "f1", "ngưỡng chung", "0,2286", "0,0601", "**0,1817**"],
        ["5", "d", "ngưỡng chung", "0,2285", "0,0570", "0,1323"],
        ["6", "g1", "ngưỡng chung", "0,2268", "0,0547", "0,1774"],
        ["7", "e", "ngưỡng chung", "0,2237", "0,0665", "0,1392"],
        ["8", "c", "ngưỡng chung", "0,2212", "0,0498", "0,1500"],
        ["9", "f3", "ngưỡng chung", "0,2070", "0,0560", "0,1544"],
        ["10", "b", "ngưỡng chung", "0,2031", "0,0565", "0,1275"],
        ["11", "a", "ngưỡng chung", "0,1620", "0,0226", "0,0945"],
    ]
    ui.simple_table(slide, ["Hạng", "Ứng viên", "Hậu xử lý", "Micro phát triển", "Độ lệch chuẩn", "Micro kiểm tra"],
                    rows, ui.LEFT, 1.32, 7.6, widths=[0.7, 1.2, 1.6, 1.5, 1.3, 1.3], size=11,
                    row_h=0.4, shade_rows=(0,))
    ui.figure(slide, ui.GON / "r08_dev_vs_test.png", 8.3, 1.32, 4.53, 3.2,
              "Hình PL.3: tương quan hạng ρ = 0,62")
    ui.note_box(slide, 8.3, 4.65, 4.53, 1.5, "Vì sao không chọn lại f1", [
        "Chọn lại theo tập kiểm tra là tinh chỉnh trên tập kiểm tra",
        "Chênh lệch giữa các ứng viên nhỏ hơn độ lệch chuẩn giữa các phần",
    ], size=11)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về vòng chọn hệ mốc. Lựa chọn được commit trước khi mở tập kiểm tra.")


def appendix_data_model(deck: Deck) -> None:
    slide = deck.appendix_slide("Mô hình dữ liệu và các điểm cuối API")
    ui.figure(slide, ERD, ui.LEFT, 1.32, 4.6, 4.86, "Sơ đồ bảng của kho sự kiện (PostgreSQL 16 + pgvector)")
    rows = [
        ["API", "POST", "/api/v1/audio/upload", "Nhận tệp, gọi suy luận, lưu sự kiện và mô tả"],
        ["API", "GET", "/api/v1/recordings/{id}/timeline", "Dòng thời gian sự kiện"],
        ["API", "GET", "/api/v1/recordings/{id}/caption", "Mô tả EN/VI kèm bằng chứng"],
        ["API", "GET", "/api/v1/recordings/{id}/audio", "Phát lại tệp gốc"],
        ["API", "POST", "/api/v1/retrieval/parse", "Câu hỏi → bộ lọc JSON"],
        ["API", "POST", "/api/v1/retrieval/query", "Truy hồi và trả lời có bằng chứng"],
        ["API", "GET", "/api/v1/models/status", "Phiên bản mô hình đang phục vụ"],
        ["Suy luận", "POST", "/v1/analyze", "Âm thanh → dòng thời gian, mô tả, vector"],
        ["Suy luận", "POST", "/v1/embed", "Nhúng câu hỏi bằng BGE-M3"],
    ]
    ui.simple_table(slide, ["Dịch vụ", "Lệnh", "Đường dẫn", "Chức năng"], rows, 5.3, 1.32, 7.53,
                    widths=[0.95, 0.7, 2.9, 2.98], size=10.5, row_h=0.42)
    kit.text(slide, 5.3, 5.6, 7.53, 0.55,
             "Phản hồi theo một khuôn {success, data, error, meta}; API không nạp PyTorch.",
             size=11, italic=True, color=GRAY)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về cơ sở dữ liệu và API. Mỗi bản ghi có sự kiện, mô tả, tài liệu và vector; truy vấn ghép lọc, điều kiện thời gian và vector trong một câu SQL.")


def appendix_ledger(deck: Deck) -> None:
    slide = deck.appendix_slide("Sổ ghi các lượt mở tập kiểm tra và sổ đăng ký lần chạy")
    ui.simple_table(slide, ["Nhóm lượt chạm tập kiểm tra", "Số mục"], [
        ["Đánh giá SED trên tập kiểm tra", "42"],
        ["Mô tả (Câu hỏi 2)", "35"],
        ["Truy hồi (Câu hỏi 3) / câu trả lời", "20"],
        ["Loại bỏ / chẩn đoán SED", "13"],
        ["Parity phục vụ", "8"],
        ["Đánh giá SED ghi git dirty", "10"],
    ], ui.LEFT, 1.32, 4.6, widths=[3.6, 1.0], size=11, row_h=0.4)
    ui.simple_table(slide, ["Loại lần chạy", "n", "Hoàn tất", "Khoảng ngày"], [
        ["Huấn luyện SED", "103", "99", "22/09 – 08/11"],
        ["Suy luận lại", "51", "—", "08/10 – 08/11"],
        ["Tổ hợp mô hình SED", "25", "—", "25/09 – 14/10"],
        ["Huấn luyện bộ phân loại", "8", "6", "23/09"],
        ["**Tổng**", "**218**", "**214**", "—"],
    ], 5.3, 1.32, 7.53, widths=[3.0, 1.0, 1.3, 2.23], size=11, row_h=0.4)
    ui.figure(slide, ui.GON / "r12_run_timeline.png", 5.3, 3.75, 7.53, 2.45,
              "Hình PL.1: dòng thời gian các lần chạy")
    kit.text(slide, ui.LEFT, 4.3, 4.6, 1.9, [
        "Mọi lượt mở tập kiểm tra được ghi sổ",
        "Lựa chọn hệ commit trước khi mở tập kiểm tra",
        "Lượt ghi git dirty được công khai, không chạy lại để tránh mở thêm",
    ], size=11, bullets=True)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi nhóm có tinh chỉnh trên tập kiểm tra không. Sổ ghi đủ từng lượt; lựa chọn được commit trước khi mở.")


def appendix_workload(deck: Deck) -> None:
    slide = deck.appendix_slide("Khối lượng công việc và đường huấn luyện")
    ui.tiles(slide, [
        ("456", "commit, 22/09 đến 25/11", NAVY),
        ("58,916", "dòng mã Python", NAVY),
        ("938", "hàm kiểm thử pytest", GREEN),
        ("50", "ADR ghi quyết định thiết kế", BLUE),
        ("285", "báo cáo đo sinh tự động", BLUE),
        ("103 + 8", "lần huấn luyện SED + phân loại", GRAY),
    ], ui.LEFT, 1.32, ui.WIDTH, 1.25, cols=6, value_size=22, size=11)
    ui.figure(slide, ui.GON / "r03_training_curves.png", ui.LEFT, 2.72, ui.WIDTH, 3.5,
              "Hình PL.2: đường huấn luyện 5 phần dữ liệu của hệ cơ sở")
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về khối lượng. Số đếm từ lịch sử git và cây mã nguồn, không chép tay.")


def appendix_taxonomy(deck: Deck) -> None:
    slide = deck.appendix_slide("Hệ 22 lớp và số sự kiện đa âm trong DataSED")
    rows = [
        ["bells", "116"], ["birds", "267"], ["cat_fights_and_moans", "138"], ["chicken_coop", "166"],
        ["cicadas_and_crickets", "419"], ["crows_seagulls_magpies", "160"],
        ["dog_barkings_and_howlings", "271"], ["glass_breaking", "120"], ["horn", "139"],
        ["jet_aircrafts", "87"], ["lawn_mower_brush_cutter_olive_shaker", "135"],
    ]
    rows2 = [
        ["music", "142"], ["propeller_aircrafts", "125"], ["sirens_and_alarms", "129"],
        ["thunder_fireworks_gunshot", "129"], ["train", "133"], ["vacuum_cleaner_fan_hairdryer", "133"],
        ["vehicle_idling", "152"], ["vehicle_pass_by", "287"], ["voices", "359"],
        ["wind_turbine", "0"], ["workshop", "427"],
    ]
    ui.simple_table(slide, ["class_id", "Sự kiện"], rows, ui.LEFT, 1.32, 5.0, widths=[3.9, 1.1],
                    size=10.5, row_h=0.4)
    ui.simple_table(slide, ["class_id", "Sự kiện"], rows2, 5.65, 1.32, 4.4, widths=[3.3, 1.1],
                    size=10.5, row_h=0.4, shade_rows=(9,))
    ui.panel(slide, 10.2, 1.32, 2.63, 4.85, "Ghi chú", [
        "wind_turbine không có trong nhãn đa âm → SED dùng 21 lớp",
        "Hai lớp gộp (sirens_and_alarms, thunder_fireworks_gunshot) không tách bằng suy đoán",
        "class_id giữ tiếng Anh, không dịch",
    ], size=11)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về hệ lớp. 22 lớp cấp trên; DataSEC có thêm 28 lớp con.")


def appendix_roles(deck: Deck) -> None:
    slide = deck.appendix_slide("Phân công công việc")
    rows = [
        ["1", "Dữ liệu: kiểm tệp nén, kiểm kê, tìm bản trùng, chia tập", "Phạm Hoàng Phát", "Thân Trọng Tính"],
        ["2", "Mô hình phân loại DataSEC và Câu hỏi 1", "Thân Trọng Tính", "Phạm Hoàng Phát"],
        ["3", "Mô hình SED, hậu xử lý, chọn trên dự đoán ngoài mẫu", "Phạm Hoàng Phát", "Thân Trọng Tính"],
        ["4", "Tinh chỉnh biên học được (LBR) và chỉ số ứng dụng", "Thân Trọng Tính", "Phạm Hoàng Phát"],
        ["5", "Mô tả bám sát sự kiện, bộ đo và Câu hỏi 2", "Thân Trọng Tính", "Phạm Hoàng Phát"],
        ["6", "Kho sự kiện, truy hồi, câu trả lời và Câu hỏi 3", "Phạm Hoàng Phát", "Thân Trọng Tính"],
        ["7", "Dịch vụ suy luận và API, giao diện web, Docker Compose", "Thân Trọng Tính", "Phạm Hoàng Phát"],
        ["8", "Tra cứu văn liệu và bối cảnh quy chuẩn", "Phạm Hoàng Phát", "Thân Trọng Tính"],
        ["9", "Báo cáo, slide và tài liệu tái lập", "Cả hai", "—"],
    ]
    ui.simple_table(slide, ["TT", "Mảng công việc", "Phụ trách chính", "Kiểm chéo"], rows, ui.LEFT, 1.32,
                    ui.WIDTH, widths=[0.6, 6.53, 2.6, 2.6], size=12, row_h=0.5)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về phân công. Mỗi mảng có một người phụ trách chính và một người kiểm chéo.")


APPENDIX = [appendix_per_class, appendix_psds, appendix_parser, appendix_ranking,
            appendix_data_model, appendix_ledger, appendix_workload, appendix_taxonomy,
            appendix_roles]

__all__ = ["APPENDIX", "SLIDES", "RED"]

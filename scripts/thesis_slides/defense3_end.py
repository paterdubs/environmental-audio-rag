# ruff: noqa: E501  (ghi chú người nói: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ bảo vệ v3, phần 5–6 (slide 31–35) và 9 slide phụ lục, kiểu trung gian.

Số chép từ Chương 5–7 và phụ lục bản gọn. Phụ lục chỉ mở khi được hỏi nên được dùng bảng (chữ 14 pt)
và nhiều chữ hơn slide chính (`mid.MAX_WORDS_APPENDIX`).
"""

from __future__ import annotations

from pptx.enum.text import PP_ALIGN

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import mid, ui
from scripts.thesis_slides.mid import BAR_GRAY, BLUE, GREEN, MUTED, NAVY, RED, WHITE, YELLOW
from scripts.thesis_slides.progress_v3 import GOAL_FILL, GOALS

GON, SHOTS = ui.GON, ui.SHOTS
L, W = mid.LEFT, mid.WIDTH
ERD = ui.ROOT / "report" / "final_figures" / "s06_erd.png"
CONCLUSIONS_TITLE = "Trả lời ba câu hỏi và mức đạt bảy mục tiêu"
WRAPUP_TITLE = "Đóng góp, hạn chế và hướng phát triển"


def deployment(deck: Deck) -> None:
    slide = mid.page(deck, 5, "Hệ thống: ba dịch vụ chạy cục bộ, API không nạp PyTorch")
    mid.fig(slide, GON / "t01_tech_stack.png", L, 1.42, 4.6, 4.0,
            "Hình 5.1 · công nghệ theo tầng")
    x, w = 5.3, 7.53
    mid.keylines(slide, x, 1.42, w, [
        "**pgvector:** lọc, thời gian, vector trong một câu SQL",
        "**llama.cpp:** Qwen3.5-9B chạy trên máy",
        "**API không nạp PyTorch:** suy luận tách riêng",
    ], colors=[NAVY, BLUE, GREEN])
    mid.chain(slide, ["Tải lên: ≤ 50 MB", "Hệ cơ sở + LBR", "5 bảng, một giao dịch"], x, 3.0,
              w, 0.7, size=15, fills=[BLUE, NAVY, GREEN])
    mid.chain(slide, ["Hỏi: câu → bộ lọc", "Lọc, thời gian, vector", "Trả lời có thời điểm"],
              x, 3.95, w, 0.7, size=15, fills=[BLUE, NAVY, GREEN])
    mid.keylines(slide, x, 4.95, w, [
        "**Thiếu llama.cpp:** vẫn lọc thủ công được",
        "**Chưa có:** đăng nhập, xử lý luồng thu liên tục",
    ], size=15, color=MUTED, gap=0.1)
    mid.message(slide, "Docker Compose dựng db, inference, api bằng một lệnh; dữ liệu không rời máy")
    kit.notes(slide, """
(1 phút, Tính) Phần 5 là hệ thống. Yêu cầu gồm năm chức năng và ba phi chức năng, trong đó quan trọng nhất là chạy trên máy cá nhân và không kết luận ngoài bằng chứng. Hình trái là công nghệ theo tầng; ba lựa chọn chính: PostgreSQL với pgvector để lọc, điều kiện thời gian và xếp hạng vector nằm trong một câu SQL; llama.cpp chạy Qwen3.5-9B trên máy, không gửi dữ liệu ra ngoài; và API không nạp PyTorch, suy luận tách thành dịch vụ riêng.
Hai luồng ở giữa. Luồng tải lên nhận WAV, FLAC, OGG, MP3, tối đa 50 MB và 600 giây; tệp đã có thì trả lại mã cũ theo SHA-256; năm bảng được ghi trong một giao dịch, lỗi thì hoàn tác. Luồng hỏi đáp phân tích câu hỏi thành bộ lọc mà người dùng sửa được, truy hồi bằng một câu SQL, và chỉ khẳng định trên kết quả thỏa bộ lọc, kèm thời điểm. Nếu không có llama.cpp, vẫn dùng bộ lọc thủ công được.""")


def interface(deck: Deck) -> None:
    slide = mid.page(deck, 5, "Giao diện và thời gian xử lý trên CPU")
    mid.fig(slide, SHOTS / "01-overview.png", L, 1.42, 6.4, 4.8,
            "Màn hình chính: làn theo họ lớp, mô tả, bảng sự kiện")
    x, w = 7.1, 5.73
    half = (w - 0.14) / 2
    mid.fig(slide, SHOTS / "03-filter-chip.png", x, 1.42, half, 2.4, "Thẻ bộ lọc sửa được")
    mid.fig(slide, SHOTS / "04-rag-evidence.png", x + half + 0.14, 1.42, half, 2.4,
            "Chip thời gian: bấm là nghe")
    mid.stat_cards(slide, [
        ("3,89 s", "một bản ghi · p95 11,96 s", NAVY),
        ("0,072", "hệ số thời gian thực", NAVY),
        ("0,221 s", "một truy vấn kết hợp", NAVY),
        ("691 / 692", "sự kiện khớp, GPU", GREEN),
    ], x, 3.98, w, 2.27, cols=2, value_size=26)
    mid.message(slide, "Phân tích âm thanh chạy trên CPU; chỉ bộ phân tích câu hỏi cần llama.cpp")
    kit.notes(slide, """
(1 phút, Tính) Đây là giao diện. Màn hình chính có dòng thời gian với sóng âm và các làn gom theo năm họ lớp, mô tả mỗi câu một dòng, và bảng sự kiện. Khi hỏi, câu hỏi được tách thành các thẻ bộ lọc mà người dùng sửa được trước khi tìm; câu trả lời có chip thời gian, bấm là nghe đúng đoạn đó, và phần gần khớp để riêng.
Thời gian đo trên CPU với 10 bản ghi của tập huấn luyện dài từ 3,4 đến 179,6 giây: trung vị 3,89 giây cho một lần tải lên và phân tích, p95 11,96 giây, hệ số thời gian thực 0,072; truy vấn kết hợp 0,221 giây. Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: 691 trên 692 sự kiện trùng trên GPU; mức khớp trên CPU chưa đo.""")


ANSWERS = [
    ("−0,0029", "Câu hỏi 1: DataSEC không tạo khác biệt đo được", MUTED),
    ("0", "Câu hỏi 2: ảo giác so với danh sách; giá là bỏ sót", GREEN),
    ("+0,041…+0,097", "Câu hỏi 3: bổ sung hơn chỉ ngữ nghĩa", BLUE),
    ("0,1806 → 0,2965", "SED: LBR chính; đổi lại PSDS-2", NAVY),
]


def conclusions(deck: Deck) -> None:
    slide = mid.page(deck, 6, CONCLUSIONS_TITLE)
    mid.stat_cards(slide, ANSWERS, L, 1.42, W, 1.7, value_size=30)
    mid.heading(slide, L, 3.6, 6.0, "Bảy mục tiêu")
    width = (W - 0.12 * 6) / 7
    for index, (goal, level) in enumerate(GOALS):
        x = L + index * (width + 0.12)
        fill = GOAL_FILL[level]
        mid.chip(slide, x, 4.15, width, 0.7, goal, fill=fill,
                 color=NAVY if fill == YELLOW else WHITE, size=16)
        kit.text(slide, x, 4.95, width, 0.45, level, size=16, bold=True, color=MUTED,
                 align=PP_ALIGN.CENTER)
    mid.message(slide, "Bốn đạt, hai một phần, một có giới hạn; kết quả âm tính báo nguyên văn")
    kit.notes(slide, """
(1 phút 15 giây, Tính) Phần 6, kết luận. Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được, C trừ B −0,0029 với khoảng tin cậy [−0,0254; +0,0199]; tiền huấn luyện AudioSet thì giúp rõ. Câu hỏi 2: ràng buộc loại ảo giác, suy diễn bối cảnh và gọi tên quá cụ thể; cái giá là bỏ sót, và so với nhãn gốc thì lỗi còn lại do SED. Câu hỏi 3: lọc cứng luôn đúng điều kiện nhưng bị chặn bởi độ phủ sự kiện; chế độ bổ sung hơn chỉ ngữ nghĩa +0,041 đến +0,097. Về SED, LBR chính là cải thiện lớn nhất, 0,1806 lên 0,2965, đổi lại F1 theo đoạn và PSDS-2.
Hàng dưới là mức đạt bảy mục tiêu: dữ liệu, phân loại và mô tả đạt; đo chuyển giao DataSEC đạt với kết quả âm tính. Hai mục chỉ đạt một phần: SED mới khoảng 51% mức đồng thuận giữa hai lần gán nhãn, và truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho. Ứng dụng đạt nhưng có giới hạn: chạy CPU, chưa có đăng nhập và chưa thử với người dùng thật.""")


CONTRIBUTIONS = [
    "**Mô tả bám sát:** máy kiểm tra được",
    "**Bộ chỉ số:** áp dụng, mở rộng",
    "**Đo chuyển giao:** kiểm soát trùng, âm tính",
    "**RAG** trên dòng thời gian sự kiện",
    "**LBR:** +0,1159 trên tập kiểm tra",
    "**Giao thức** chống chọn theo tập kiểm tra",
]


def wrapup(deck: Deck) -> None:
    slide = mid.page(deck, 6, WRAPUP_TITLE)
    mid.card(slide, L, 1.42, 6.4, 5.45)
    mid.numbered(slide, CONTRIBUTIONS, L + 0.3, 1.75, 5.85, step=0.82)
    x, w = 7.1, 5.73
    blocks = [
        ("Hạn chế", RED, 1.42, ["**139 bản ghi:** KTC rộng", "**Chưa thử** bản ghi Việt Nam",
                                "**Không đo** mức âm dBA"]),
        ("Hướng phát triển", GREEN, 4.2, ["**Thực địa** tại Việt Nam", "**LBR** trên dữ liệu khác",
                                         "**Máy đo mức âm** cho QCVN"]),
    ]
    for head, color, y, items in blocks:
        mid.card(slide, x, y, w, 2.67)
        mid.heading(slide, x + 0.25, y + 0.12, w - 0.5, head, color=color)
        mid.keylines(slide, x + 0.25, y + 0.72, w - 0.45, items, color=color, gap=0.16)
    kit.notes(slide, """
(1 phút, Tính) Sáu đóng góp, mỗi đóng góp đi kèm giới hạn của nó. Nhóm nói rõ: đóng góp 1 có được nhờ cấu tạo ngữ pháp, giao diện dùng mô tả theo mẫu; đóng góp 2 và 3 là áp dụng và mở rộng các công trình đã có (ECHO, TAC), và đóng góp 3 cho kết quả âm tính; đóng góp 4 vẫn thua chỉ ngữ nghĩa ở nhóm quan hệ thời gian; đóng góp 6 là quy trình của dự án chứ không phải phương pháp mới. Đóng góp có số đo rõ nhất là LBR, +0,1159 trên tập kiểm tra, đổi lại F1 theo đoạn, độ phủ và PSDS-2, và chưa kiểm trên bộ dữ liệu khác. Nhóm không khẳng định "lần đầu".
Hạn chế lớn nhất là tập kiểm tra nhỏ, 139 bản ghi, và chưa có dữ liệu thu tại Việt Nam; bộ đo cũng chỉ bắt 62% nguồn âm ngoài hệ lớp. Vì vậy hướng phát triển đầu tiên là thử thực địa; sau đó kiểm LBR trên bộ dữ liệu khác, và nếu muốn đi tới bài toán QCVN 26:2025 thì phải ghép với máy đo mức âm, vì hệ thống hiện chỉ trả lời nguồn âm nào, lúc nào.""")


def closing(deck: Deck) -> None:
    mid.closing(deck, "CẢM ƠN HỘI ĐỒNG ĐÃ LẮNG NGHE", [
        "Mô tả và câu trả lời đúng đến đâu là do SED phát hiện bao nhiêu sự kiện.",
        "LBR chính: 0,1806 → 0,2965 trên tập kiểm tra",
        "Mô tả có ràng buộc: không ảo giác so với danh sách sự kiện",
        "Truy hồi: chế độ bổ sung cao hơn cả hai chế độ gốc ở bốn kho",
    ], "Nhóm xin được nghe câu hỏi và góp ý của hội đồng. Phụ lục ở các slide sau.", """
(15 giây, Tính) Tóm lại một câu: mô tả và câu trả lời đúng đến đâu là do SED phát hiện được bao nhiêu sự kiện. Nhóm em xin cảm ơn thầy cô trong hội đồng đã lắng nghe, và xin được nghe câu hỏi cùng góp ý.""")


SLIDES = [deployment, interface, conclusions, wrapup, closing]
TEXT_SLIDES = frozenset({CONCLUSIONS_TITLE, WRAPUP_TITLE})


# ---------------------------------------------------------------- phụ lục


def appendix_per_class(deck: Deck) -> None:
    slide = mid.appendix(deck, "F1 theo lớp: hệ cơ sở và LBR chính, tập kiểm tra")
    mid.fig(slide, GON / "r07_per_class.png", L, 1.42, 6.2, 5.45,
            "Hình 6.7 · F1 theo sự kiện theo lớp, 139 bản ghi")
    mid.table(slide, ["Lớp", "n", "Cơ sở", "LBR chính"], [
        ["workshop", "69", "0,4505", "**0,6992**"],
        ["vacuum_cleaner_fan_hairdryer", "17", "0,3030", "**0,5625**"],
        ["cicadas_and_crickets", "70", "0,3182", "**0,5588**"],
        ["music", "36", "**0,5161**", "0,5000"],
        ["propeller_aircrafts", "26", "**0,0976**", "0,0588"],
        ["birds", "29", "0,0000", "0,0000"],
        ["vehicle_idling", "33", "0,0000", "0,0000"],
        ["vehicle_pass_by", "70", "0,0000", "0,0000"],
    ], 6.85, 1.42, 5.98, widths=[3.15, 0.55, 1.0, 1.28])
    mid.keylines(slide, 6.85, 5.75, 5.98, ["**Ba lớp cuối đứng ở 0:** không có hộp đúng lớp, LBR không có gì để sửa"],
                 size=15, color=RED)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi lớp nào được lợi từ LBR. Tăng mạnh nhất ở lớp kéo dài bị mở sớm; hai lớp giảm là music và propeller_aircrafts; ba lớp đứng ở 0.")


def appendix_psds(deck: Deck) -> None:
    slide = mid.appendix(deck, "PSDS phụ thuộc lưới ngưỡng; vì sao PSDS-2 giảm")
    mid.fig(slide, GON / "c06_psds_grid.png", L, 1.42, 7.8, 3.6,
            "Hình 6.8 · PSDS theo lưới ngưỡng, tập kiểm tra")
    mid.table(slide, ["Chẩn đoán, tập phát triển", "Giá trị"], [
        ["Δ F1 micro (v2 − v1)", "+0,0534"],
        ["Δ PSDS-1, lưới tuyến tính", "+0,0114"],
        ["Δ PSDS-2, lưới tuyến tính", "−0,0078"],
        ["H1: lưới ngưỡng (PSDS-2)", "đủ điều kiện"],
        ["H2: quanh điểm vận hành", "không"],
        ["H3: alpha_st = 0 (PSDS-2)", "đủ điều kiện"],
    ], 8.45, 1.42, 4.38, widths=[2.88, 1.5])
    mid.keylines(slide, L, 5.25, W, [
        "**Lưới ban đầu:** 542 hộp LBR không được tính → mọi PSDS dùng lưới log",
        "**PSDS-2** thưởng nhận dạng trên cả dải ngưỡng; LBR bỏ hộp yếu nên mất phần đó",
    ], size=15, colors=[RED, BLUE], gap=0.12)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi vì sao PSDS-2 giảm khi F1 theo sự kiện tăng. PSDS tính trên cả dải ngưỡng; lưới ngưỡng và tham số alpha_st đều ảnh hưởng.")


# nDCG@10 theo nhóm câu truy vấn, kho hệ mốc, tập kiểm tra (Bảng PL của bản gọn).
PARSER_GROUPS = ["Thời lượng", "Một lớp", "Nhiều lớp", "Quan hệ thời gian"]


def appendix_parser(deck: Deck) -> None:
    slide = mid.appendix(deck, "Bộ phân tích câu hỏi và nDCG@10 theo nhóm câu truy vấn")
    mid.stat_cards(slide, [
        ("1,0000", "hợp lược đồ, 240 câu", GREEN),
        ("0,8550", "đúng hoàn toàn, 200 câu theo mẫu", NAVY),
        ("0,9250", "đúng hoàn toàn, 40 câu diễn đạt lại", NAVY),
        ("0,7667", "đúng điều kiện thời gian, câu theo mẫu", RED),
    ], L, 1.42, W, 1.3, value_size=28)
    mid.card(slide, L, 2.9, 7.4, 3.97)
    mid.bars(slide, L + 0.1, 2.96, 7.2, 3.87, PARSER_GROUPS, [
        mid.series("Kết hợp", [0.762, 0.761, 0.151, 0.126], 3, [BLUE]),
        mid.series("Chỉ ngữ nghĩa", [0.621, 0.733, 0.387, 0.426], 3, [BAR_GRAY]),
    ], title="nDCG@10 theo nhóm câu, kho hệ mốc", legend=True, gap=60, label_size=14)
    mid.keylines(slide, 8.1, 2.9, 4.73, [
        "**Lược đồ JSON** ép 21 lớp và bốn quan hệ",
        "**Lỗi chính:** đảo vai trò a và b, nhầm within thành overlaps",
        "**Bộ lọc sinh ra:** nDCG@10 thấp hơn bộ lọc chuẩn 0,006 đến 0,015",
        "**Nhiều lớp, quan hệ thời gian:** kết hợp thua rõ nhất",
    ], size=15, colors=[NAVY, RED, MUTED, BLUE], gap=0.14)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về bộ phân tích câu hỏi. llama.cpp chạy Qwen3.5-9B với lược đồ JSON. Lỗi của nó ảnh hưởng ít hơn nhiều so với lỗi của SED; giao diện cho người dùng sửa thẻ bộ lọc.")


RANKING = [
    ["Hệ mốc", "cSEBB", "0,2383", "0,0562", "0,1643"],
    ["f4", "ngưỡng chung", "0,2354", "0,0585", "0,1543"],
    ["g2", "cSEBB", "0,2319", "0,0418", "0,1722"],
    ["f1", "ngưỡng chung", "0,2286", "0,0601", "**0,1817**"],
    ["d", "ngưỡng chung", "0,2285", "0,0570", "0,1323"],
    ["g1", "ngưỡng chung", "0,2268", "0,0547", "0,1774"],
    ["e", "ngưỡng chung", "0,2237", "0,0665", "0,1392"],
    ["c", "ngưỡng chung", "0,2212", "0,0498", "0,1500"],
    ["f3", "ngưỡng chung", "0,2070", "0,0560", "0,1544"],
    ["b", "ngưỡng chung", "0,2031", "0,0565", "0,1275"],
    ["a", "ngưỡng chung", "0,1620", "0,0226", "0,0945"],
]


def appendix_ranking(deck: Deck) -> None:
    slide = mid.appendix(deck, "11 ứng viên vòng chọn hệ mốc: tập phát triển và tập kiểm tra")
    mid.table(slide, ["Ứng viên", "Hậu xử lý", "Micro phát triển", "Độ lệch chuẩn", "Micro kiểm tra"],
              RANKING, L, 1.42, 7.6, widths=[1.2, 1.75, 1.6, 1.5, 1.55], row_h=0.4,
              shade_rows=(0,))
    mid.fig(slide, GON / "r08_dev_vs_test.png", 8.3, 1.42, 4.53, 3.45,
            "Hình PL.3 · tương quan hạng ρ = 0,62")
    mid.keylines(slide, 8.3, 5.05, 4.53, [
        "**Không chọn lại f1:** đó là tinh chỉnh trên tập kiểm tra",
        "**Chênh lệch** nhỏ hơn độ lệch chuẩn giữa các phần",
    ], size=15, colors=[RED, MUTED], gap=0.12)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về vòng chọn hệ mốc. Bảng xếp theo micro trên tập phát triển; lựa chọn được commit trước khi mở tập kiểm tra.")


API_ROWS = [
    ["API", "POST", "/api/v1/audio/upload", "Nhận tệp, phân tích, lưu"],
    ["API", "GET", "/api/v1/recordings/{id}/timeline", "Dòng thời gian"],
    ["API", "GET", "/api/v1/recordings/{id}/caption", "Mô tả EN/VI, bằng chứng"],
    ["API", "GET", "/api/v1/recordings/{id}/audio", "Phát lại tệp gốc"],
    ["API", "POST", "/api/v1/retrieval/parse", "Câu hỏi → bộ lọc JSON"],
    ["API", "POST", "/api/v1/retrieval/query", "Truy hồi, trả lời"],
    ["API", "GET", "/api/v1/models/status", "Mô hình đang phục vụ"],
    ["Suy luận", "POST", "/v1/analyze", "Âm thanh → sự kiện, mô tả, vector"],
    ["Suy luận", "POST", "/v1/embed", "Nhúng câu hỏi, BGE-M3"],
]


def appendix_data_model(deck: Deck) -> None:
    slide = mid.appendix(deck, "Mô hình dữ liệu và các điểm cuối API")
    mid.fig(slide, ERD, L, 1.42, 4.4, 4.5, "Kho sự kiện: PostgreSQL 16 + pgvector")
    mid.keylines(slide, L, 6.07, 4.4, ["**Phản hồi:** {success, data, error, meta}"], size=15,
                 color=MUTED)
    mid.table(slide, ["Dịch vụ", "Lệnh", "Đường dẫn", "Chức năng"], API_ROWS, 5.1, 1.42, 7.73,
              widths=[1.05, 0.75, 3.43, 2.5], row_h=0.5)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về cơ sở dữ liệu và API. Mỗi bản ghi có sự kiện, mô tả, tài liệu và vector; truy vấn ghép lọc, điều kiện thời gian và vector trong một câu SQL. Phản hồi theo một khuôn {success, data, error, meta}; API không nạp PyTorch.")


def appendix_ledger(deck: Deck) -> None:
    slide = mid.appendix(deck, "Sổ ghi các lượt mở tập kiểm tra và sổ đăng ký lần chạy")
    mid.stat_cards(slide, [
        ("42", "đánh giá SED", NAVY), ("35", "mô tả, Câu hỏi 2", NAVY),
        ("20", "truy hồi, câu trả lời", NAVY), ("13", "loại bỏ, chẩn đoán SED", MUTED),
        ("8", "parity phục vụ", MUTED), ("10", "ghi git dirty, công khai", RED),
    ], L, 1.42, W, 1.3, value_size=30)
    mid.fig(slide, GON / "r12_run_timeline.png", L, 2.9, 7.6, 3.97,
            "Hình PL.1 · dòng thời gian 218 lần chạy")
    x, w = 8.3, 4.53
    mid.stat_cards(slide, [
        ("103", "huấn luyện SED, 99 hoàn tất", NAVY),
        ("51 + 25", "suy luận lại + tổ hợp mô hình", NAVY),
    ], x, 2.9, w, 2.1, cols=1, value_size=26)
    mid.keylines(slide, x, 5.15, w, [
        "**Lựa chọn** commit trước khi mở tập kiểm tra",
        "**Lượt git dirty:** không chạy lại để khỏi mở thêm",
    ], size=15, colors=[GREEN, RED], gap=0.12)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi nhóm có tinh chỉnh trên tập kiểm tra không. Sổ ghi đủ từng lượt: 42 đánh giá SED, 35 cho mô tả, 20 cho truy hồi và câu trả lời. Sổ đăng ký có 218 lần chạy, 214 hoàn tất. Lựa chọn được commit trước khi mở; các lượt ghi git dirty được công khai, không chạy lại để tránh mở thêm.")


def appendix_workload(deck: Deck) -> None:
    slide = mid.appendix(deck, "Khối lượng công việc và đường huấn luyện")
    mid.stat_cards(slide, [
        ("456", "commit, 22/09 đến 25/11", NAVY),
        ("58,916", "dòng mã Python", NAVY),
        ("938", "hàm kiểm thử pytest", GREEN),
        ("50", "ADR ghi quyết định", BLUE),
        ("285", "báo cáo đo tự động", BLUE),
        ("103 + 8", "huấn luyện SED + phân loại", MUTED),
    ], L, 1.42, W, 1.3, value_size=28)
    mid.fig(slide, GON / "r03_training_curves.png", L, 2.9, W, 3.97,
            "Hình PL.2 · đường huấn luyện 5 phần dữ liệu của hệ cơ sở")
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về khối lượng. Số đếm từ lịch sử git và cây mã nguồn, không chép tay.")


TAXONOMY_LEFT = [
    ["bells", "116"], ["birds", "267"], ["cat_fights_and_moans", "138"], ["chicken_coop", "166"],
    ["cicadas_and_crickets", "419"], ["crows_seagulls_magpies", "160"],
    ["dog_barkings_and_howlings", "271"], ["glass_breaking", "120"], ["horn", "139"],
    ["jet_aircrafts", "87"], ["lawn_mower_brush_cutter_olive_shaker", "135"],
]
TAXONOMY_RIGHT = [
    ["music", "142"], ["propeller_aircrafts", "125"], ["sirens_and_alarms", "129"],
    ["thunder_fireworks_gunshot", "129"], ["train", "133"], ["vacuum_cleaner_fan_hairdryer", "133"],
    ["vehicle_idling", "152"], ["vehicle_pass_by", "287"], ["voices", "359"],
    ["wind_turbine", "0"], ["workshop", "427"],
]


def appendix_taxonomy(deck: Deck) -> None:
    slide = mid.appendix(deck, "Hệ 22 lớp và số sự kiện đa âm trong DataSED")
    mid.table(slide, ["class_id", "Sự kiện"], TAXONOMY_LEFT, L, 1.42, 4.75, widths=[3.8, 0.95],
              row_h=0.4)
    mid.table(slide, ["class_id", "Sự kiện"], TAXONOMY_RIGHT, 5.4, 1.42, 4.2, widths=[3.25, 0.95],
              row_h=0.4, shade_rows=(9,))
    mid.keylines(slide, 9.85, 1.42, 2.98, [
        "**wind_turbine** không có nhãn đa âm → SED 21 lớp",
        "**Lớp gộp** không tách bằng suy đoán",
        "**class_id** giữ tiếng Anh",
    ], size=15, colors=[RED, NAVY, MUTED], gap=0.2)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về hệ lớp. 22 lớp cấp trên; DataSEC có thêm 28 lớp con. Hai lớp gộp sirens_and_alarms và thunder_fireworks_gunshot không tách bằng suy đoán.")


ROLES = [
    ["1", "Dữ liệu: kiểm kê, tìm trùng, chia tập", "Phát", "Tính"],
    ["2", "Phân loại DataSEC, Câu hỏi 1", "Tính", "Phát"],
    ["3", "SED, hậu xử lý, chọn ngoài mẫu", "Phát", "Tính"],
    ["4", "LBR và chỉ số ứng dụng", "Tính", "Phát"],
    ["5", "Mô tả bám sát, bộ đo, Câu hỏi 2", "Tính", "Phát"],
    ["6", "Kho sự kiện, truy hồi, Câu hỏi 3", "Phát", "Tính"],
    ["7", "Suy luận, API, giao diện, Docker Compose", "Tính", "Phát"],
    ["8", "Văn liệu, bối cảnh quy chuẩn", "Phát", "Tính"],
    ["9", "Báo cáo, slide, tái lập", "Cả hai", "—"],
]


def appendix_roles(deck: Deck) -> None:
    slide = mid.appendix(deck, "Phân công công việc")
    mid.table(slide, ["TT", "Mảng công việc", "Phụ trách chính", "Kiểm chéo"], ROLES, L, 1.42, W,
              widths=[0.6, 7.53, 2.1, 2.1], row_h=0.5)
    kit.notes(slide, "Phụ lục: dùng khi được hỏi về phân công. Phát là Phạm Hoàng Phát, Tính là Thân Trọng Tính. Mỗi mảng có một người phụ trách chính và một người kiểm chéo.")


APPENDIX = [appendix_per_class, appendix_psds, appendix_parser, appendix_ranking,
            appendix_data_model, appendix_ledger, appendix_workload, appendix_taxonomy,
            appendix_roles]

__all__ = ["APPENDIX", "SLIDES", "TEXT_SLIDES"]

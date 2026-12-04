# ruff: noqa: E501  (ghi chú người nói: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ bảo vệ v3, phần 3: phương pháp (slide 12–18), kiểu trung gian."""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import mid, ui
from scripts.thesis_slides.mid import BAR_GRAY, BLUE, GREEN, MUTED, NAVY, RED

GON, SLIDE_FIG, SHOTS = ui.GON, ui.SLIDE_FIG, ui.SHOTS
L, W = mid.LEFT, mid.WIDTH


def overview(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Tổng quan: huấn luyện ngoại tuyến, hai luồng phục vụ")
    mid.fig(slide, GON / "o01_system_overview.png", L, 1.42, W, 4.8,
            "Hình 1.1 · vàng nhạt: tham số học được, khóa sau huấn luyện; xám: phép tính cố định")
    mid.message(slide, "Tham số chọn ngoại tuyến rồi khóa; khi phục vụ chỉ nạp tham số đã khóa",
                y=6.36, h=0.52)
    kit.notes(slide, """
(1 phút, Phát) Đây là toàn bộ hệ thống trên một hình. Phần trên là quy trình huấn luyện và đánh giá, chạy một lần trên máy có GPU: chuẩn bị dữ liệu, tìm trùng và chia tập, huấn luyện Frame-MobileNet, chọn tham số cSEBB và học LBR trên dự đoán ngoài mẫu, rồi đo trên tập kiểm tra đúng một lần.
Phần dưới là phục vụ. Người dùng chỉ làm việc với giao diện web, mọi yêu cầu đi qua dịch vụ API. Có hai luồng: phân tích một bản ghi tải lên, từ log-mel đến vector BGE-M3 lưu vào kho sự kiện; và hỏi đáp, trong đó câu hỏi được llama.cpp chuyển thành bộ lọc, kho truy hồi theo bộ lọc và độ gần nghĩa, rồi trả lời kèm bằng chứng.
Nguyên tắc xuyên suốt: tham số được chọn ngoại tuyến rồi khóa, nên đổi điểm vận hành không cần huấn luyện lại.""")


def chain(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Chuỗi phép tính: từ tín hiệu đến câu trả lời")
    mid.fig(slide, GON / "o02_operation_chain.png", L, 1.42, 7.7, 5.45,
            "Hình 4.2 · hệ đang phục vụ: hệ cơ sở + LBR ứng dụng")
    mid.stat_cards(slide, [
        ("10 s / 5 s", "cửa sổ / bước, trọng số tam giác", NAVY),
        ("128 × 1.000", "log-mel mỗi cửa sổ, 16 kHz", NAVY),
        ("5 mô hình", "Frame-MobileNet, bước 40 ms", BLUE),
        ("cSEBB → LBR", "tách hộp, rồi sửa biên", GREEN),
        ("1024 chiều", "BGE-M3; trả 10 bản ghi", NAVY),
    ], 8.35, 1.42, 12.83 - 8.35, 5.45, cols=1, gap=0.12, value_size=22)
    kit.notes(slide, """
(1 phút, Phát) Hình này viết lại luồng xử lý thành chuỗi phép tính, kèm kích thước dữ liệu ở mỗi bước. Mỗi cửa sổ 10 giây gồm 160.000 mẫu được đổi thành log-mel 128 dải và 1.000 khung 10 mili giây. Năm mô hình Frame-MobileNet cho đặc trưng bước 40 mili giây, đưa về 21 lớp; xác suất của năm mô hình được lấy trung bình, rồi các cửa sổ chồng nhau 5 giây được ghép theo trọng số tam giác thành ma trận xác suất của cả bản ghi.
cSEBB tách ma trận thành các hộp sự kiện; LBR đọc xác suất quanh mỗi biên để dời biên và chấm lại điểm. Dòng thời gian được viết thành mô tả theo mẫu bằng hai ngôn ngữ, nhúng bằng BGE-M3 1024 chiều. Khi hỏi, câu hỏi thành bộ lọc, kho trả 10 bản ghi thỏa bộ lọc gần nghĩa nhất; nếu chưa đủ 10 thì chế độ bổ sung lấp chỗ trống. Mô tả phục vụ là mô tả theo mẫu; mô hình ngôn ngữ chỉ dùng để phân tích câu hỏi.""")


def journey(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Năm thế hệ SED: mỗi bước sửa một nguyên nhân")
    mid.fig(slide, GON / "r04_sed_journey.png", L, 1.42, 7.4, 4.4,
            "Hình 6.2 · kiểm tra (tròn), điểm chọn (thoi)")
    x, w = 8.1, 4.73
    mid.heading(slide, x, 1.42, w, "Micro trên tập kiểm tra")
    end = mid.keylines(slide, x, 1.95, w, [
        "**SED v1:** CNN14, nén 64 lần · 0,0941",
        "**SED v2:** nén 8 lần, BiGRU · 0,1476",
        "**Hệ mốc:** Frame-MobileNet, cSEBB · 0,1643",
        "**Hệ cơ sở:** 5 mô hình, ngoài mẫu · 0,1806",
        "**LBR chính:** sửa biên sau mô hình · 0,2965",
    ], colors=[MUTED, MUTED, NAVY, NAVY, BLUE], gap=0.12)
    kit.text(slide, x, end, w, 0.4, "v1, v2: 142 bản ghi", size=14, italic=True,
             color=MUTED)
    kit.text(slide, L, 5.98, 2.6, 0.5, "Không vượt hệ cơ sở:", size=16, bold=True, color=RED,
             anchor=MSO_ANCHOR.MIDDLE)
    mid.chips(slide, ["BEATs đóng băng", "Chưng cất tri thức", "Cửa sổ 20 s", "Âm lượng, dải tần"],
              3.15, 5.98, 9.68, 0.5, fills=[RED] * 4, size=15)
    mid.keylines(slide, L, 6.58, W, ["**Sau hệ cơ sở:** còn cải thiện ở biên hộp, không ở mô hình"],
                 size=15, color=BLUE)
    kit.notes(slide, """
(1 phút, Phát) SED đi qua năm thế hệ, mỗi thế hệ sửa một nguyên nhân đã đo; số bên phải là F1 theo sự kiện micro trên tập kiểm tra. SED v1 dùng CNN14, nhưng mạng này nén trục thời gian 64 lần, mỗi quyết định ứng với khoảng 0,64 giây. SED v2 chỉ nén 8 lần, thêm BiGRU, 30 vòng huấn luyện, mixup và FilterAugment. Sau đó nhóm thử hai bộ mã hóa tiền huấn luyện theo khung, BEATs và Frame-MobileNet; Frame-MobileNet thắng và trở thành bộ mã hóa của hệ mốc.
Hệ cơ sở dùng năm mô hình theo năm phần dữ liệu, suy luận cửa sổ chồng 5 giây, chọn trên dự đoán ngoài mẫu. Bốn hướng thử thêm ở hàng dưới đều không vượt hệ cơ sở. Bước tăng lớn nhất đến từ LBR, là bước hậu xử lý, không phải mô hình mới. Lưu ý: hai thế hệ đầu được chấm trên 142 bản ghi, kể cả 3 bản ghi thiếu nhãn.""")


def diagnosis(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Chẩn đoán: mô hình nghe thấy, hộp mất ở bước ghép")
    mid.fig(slide, GON / "r05_fn_breakdown.png", L, 1.42, 7.85, 3.6,
            "Hình 4.3 · 2.702 sự kiện bị bỏ sót, ngoài mẫu")
    mid.fig(slide, GON / "c11_onset_bias.png", 8.5, 1.42, 4.33, 3.6,
            "Hình 4.4 · lệch bắt đầu theo lớp")
    mid.stat_cards(slide, [
        ("592 / 3.294", "sự kiện tham chiếu được khớp đúng", RED),
        ("789 (53%)", "không có hộp nhưng xác suất ≥ 0,9", GREEN),
        ("872", "có hộp nhưng lệch biên, 656 ở biên đầu", NAVY),
        ("−1,5 s", "lớp dài: hộp mở sớm có hệ thống", BLUE),
    ], L, 5.17, W, 1.25, value_size=28)
    mid.keylines(slide, L, 6.55, W, ["**Kết luận:** lỗi có hệ thống nằm sau mô hình → học để sửa, không huấn luyện lại"],
                 size=15, color=BLUE)
    kit.notes(slide, """
(1 phút 15 giây, Phát) Trước khi thử thêm mô hình, nhóm đếm lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu, không dùng tập kiểm tra. Hệ chỉ khớp đúng 592 trên 3.294 sự kiện tham chiếu. Trong 2.702 sự kiện bị bỏ sót, 1.477 sự kiện không có hộp cùng lớp nào chồng lên; nhưng 789 trong số đó, tức 53%, mô hình vẫn cho xác suất từ 0,9 trở lên. Nghĩa là mô hình đã nghe thấy, chỉ là hộp bị loại ở bước ghép.
Thêm 872 sự kiện có hộp nhưng lệch biên, 656 ở biên đầu. Hình phải cho thấy lệch có hướng: lớp kéo dài như tàu hỏa, máy bay phản lực bị mở sớm khoảng 1,5 giây, còn lớp ngắn như kính vỡ nằm trong dung sai. Một lỗi có hệ thống như vậy có thể học để sửa, và đó là ý tưởng của LBR.""")


# F1 theo sự kiện micro ngoài mẫu (564 bản ghi), chép từ Bảng 4.3 của bản gọn.
LBR_OOF = [("Cơ sở", 0.2342, BAR_GRAY), ("Ngưỡng lớp", 0.2335, BAR_GRAY),
           ("Dịch đầu", 0.2469, BAR_GRAY), ("LBR bản 1", 0.3043, BLUE),
           ("LBR chính", 0.3332, BLUE), ("Trần ±1 s", 0.4641, MUTED)]


def lbr(deck: Deck) -> None:
    slide = mid.page(deck, 3, "LBR: dời biên, rồi chấm lại từng hộp")
    mid.fig(slide, SLIDE_FIG / "x07_lbr_mechanism.png", L, 1.42, 6.2, 5.45,
            "Minh họa dựng tay, không phải dữ liệu")
    x, w = 6.9, 5.93
    mid.card(slide, x, 1.42, w, 3.15)
    mid.bars(slide, x + 0.1, 1.48, w - 0.2, 3.05, [name for name, _, _ in LBR_OOF],
             [mid.series("F1", [value for _, value, _ in LBR_OOF], 4,
                         [color for _, _, color in LBR_OOF])],
             title="Ngoài mẫu, 564 bản ghi: F1 micro", gap=45, cat_size=14, label_size=14)
    mid.keylines(slide, x, 4.72, w, [
        "**Hai cây tăng cường gradient:** tinh chỉnh biên, chấm lại hộp",
        "**Học chéo lồng nhau:** không rò nhãn, không huấn luyện lại SED",
    ], colors=[BLUE, GREEN], gap=0.12)
    half = (w - 0.14) / 2
    mid.chip(slide, x, 6.25, half, 0.55, "LBR chính → F1", fill=BLUE, size=15)
    mid.chip(slide, x + half + 0.14, 6.25, half, 0.55, "LBR ứng dụng → độ phủ", fill=GREEN,
             size=15)
    kit.notes(slide, """
(1 phút 15 giây, Phát) LBR là bước hậu xử lý gồm hai mô hình cây tăng cường gradient nhỏ của scikit-learn; hình trái là minh họa dựng tay. Bộ tinh chỉnh nhận đặc trưng của từng hộp, như điểm, độ dài, lớp và đường xác suất quanh biên, rồi dự đoán nên dời biên bao nhiêu, như hộp xám mở sớm được dời về đúng nhãn. Bộ chấm lại nhận đặc trưng cùng độ dời đó và ước lượng xác suất hộp đúng; hộp được giữ nếu vượt ngưỡng.
Vì học và chấm trên cùng dữ liệu, nhóm dùng học chéo lồng nhau: mô hình áp lên phần k chỉ học trên bốn phần còn lại. Từ cùng bộ học có hai cấu hình ngưỡng: LBR chính tối đa F1 theo sự kiện, là kết quả chính; LBR ứng dụng tối đa độ phủ với độ chính xác theo giao nhau ít nhất 0,6.
Biểu đồ phải, trên dự đoán ngoài mẫu: cách đơn giản như ngưỡng riêng từng lớp hay dịch biên đồng loạt gần như không giúp; LBR bản 1 chỉ tinh chỉnh biên đạt 0,3043, LBR chính 0,3332, tức đi được khoảng 43% quãng đường từ hệ cơ sở tới trần sửa biên 0,4641. LBR vẫn tăng khi áp lên tổ hợp ba lần huấn luyện khác, 0,3505.""")


CAPTION_RULES = [
    ("G1", "Chỉ nhắc lớp có trong danh sách"),
    ("G2", "Mỗi lần nhắc có sự kiện làm bằng chứng"),
    ("G3", "Không nguyên nhân, ý định, mức nguy hiểm"),
]


def captioning(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Mô tả bám sát: ba ràng buộc kiểm được bằng máy")
    x, w = L, 6.2
    for index, (code, body) in enumerate(CAPTION_RULES):
        y = 1.42 + index * 0.72
        mid.chip(slide, x, y + 0.04, 0.85, 0.5, code, fill=NAVY, size=16)
        kit.text(slide, x + 1.0, y, w - 1.0, 0.58, body, size=16, color=mid.INK,
                 anchor=MSO_ANCHOR.MIDDLE)
    mid.heading(slide, x, 3.72, w, "Bốn cách sinh, cùng danh sách sự kiện", size=17)
    half = (w - 0.14) / 2
    for index, (label, fill) in enumerate([("Theo mẫu", GREEN), ("Tự do (Qwen3.5-9B)", RED),
                                           ("Ràng buộc (GBNF)", BLUE), ("Ràng buộc + phủ", NAVY)]):
        row, col = divmod(index, 2)
        mid.chip(slide, x + col * (half + 0.14), 4.25 + row * 0.66, half, 0.52, label,
                 fill=fill, size=15)
    mid.keylines(slide, x, 5.65, w, [
        "**Ràng buộc:** ngữ pháp sinh cho từng bản ghi",
        "**Hợp lệ ≠ đúng:** S-0009 bỏ qua 4 sự kiện",
    ], size=15, colors=[BLUE, RED], gap=0.1)
    mid.fig(slide, SHOTS / "02-timeline.png", 6.95, 1.42, 5.88, 5.45,
            "Ứng dụng: mô tả theo lớp, mỗi lớp một dòng")
    kit.notes(slide, """
(1 phút 15 giây, Phát) Bộ sinh mô tả chỉ nhận danh sách sự kiện, không nhận âm thanh. Mỗi mô tả phải thỏa ba ràng buộc G1 đến G3, đều có kiểm thử tự động: chỉ nhắc lớp có trong danh sách, mỗi lần nhắc có bằng chứng, và không có từ về nguyên nhân, ý định, bối cảnh hay mức nguy hiểm, như emergency, crime, intruder.
Câu hỏi 2 so bốn cách sinh. Theo mẫu là câu cố định điền từ danh sách. Tự do là Qwen3.5-9B chạy trên máy bằng llama.cpp. Cách ràng buộc dùng ngữ pháp GBNF sinh lại cho từng bản ghi, nên mô hình chỉ có thể nhắc lớp có trong danh sách theo đúng thứ tự thời gian; ràng buộc cộng phủ còn buộc nhắc sự kiện đầu của mỗi lớp. Vì vậy "không ảo giác" của cách ràng buộc là do cấu tạo; điều cần đo là cái giá, tức bỏ sót.
Hợp lệ chưa phải là đúng: mô tả theo mẫu của hệ mốc trên S-0009 hợp lệ theo G1 đến G3, nhưng so với nhãn gốc thì đặt máy bay phản lực sai chỗ và bỏ qua bốn sự kiện. Hình phải là mô tả theo lớp trong ứng dụng, mỗi lớp một dòng; lớp có điểm thấp được gắn nhãn rào đón "có thể có (độ tin cậy thấp)". Tiếng Việt dùng từ điển riêng, giữ dấu khi so khớp: bỏ dấu có thể khiến bộ kiểm G3 khớp nhầm "tới phạm vi" thành "tội phạm".""")


def retrieval(deck: Deck) -> None:
    slide = mid.page(deck, 3, "Truy hồi: kho sự kiện SQL, bốn quan hệ, bốn chế độ")
    mid.fig(slide, SLIDE_FIG / "x05_temporal_predicates.png", L, 1.42, 7.0, 2.12,
            "Bốn quan hệ giữa a và b, bằng SQL và Python")
    mid.fig(slide, SLIDE_FIG / "x09_backfill_slots.png", L, 3.69, 7.0, 3.18,
            "Bốn chế độ, 10 kết quả mỗi câu (minh họa)")
    x, w = 7.65, 12.83 - 7.65
    mid.heading(slide, x, 1.42, w, "Kho sự kiện", size=17)
    end = mid.keylines(slide, x, 1.92, w, [
        "**PostgreSQL + pgvector:** lọc, thời gian, vector trong một câu SQL",
        "**BGE-M3:** mô tả EN, VI và tóm tắt sự kiện",
    ], size=15, gap=0.1)
    mid.heading(slide, x, end + 0.08, w, "Bộ phân tích câu hỏi", size=17, color=BLUE)
    mid.keylines(slide, x, end + 0.58, w, [
        "**Câu hỏi → JSON** theo lược đồ 21 lớp, 4 quan hệ",
        "**Thẻ bộ lọc:** người dùng sửa trước khi tìm",
    ], size=15, color=BLUE, gap=0.1)
    mid.stat_cards(slide, [
        ("100 câu", "truy vấn theo nhãn tập huấn luyện", NAVY),
        ("97 câu", "có bản ghi liên quan, tập kiểm tra", GREEN),
    ], x, 5.45, w, 1.42, value_size=28)
    kit.notes(slide, """
(1 phút 15 giây, Phát) Phần cuối của phương pháp là truy hồi. Sự kiện được lưu có cấu trúc trong PostgreSQL với pgvector, để bộ lọc, điều kiện thời gian và xếp hạng vector nằm trong một câu SQL. Hàng trên là bốn điều kiện quan hệ giữa hai sự kiện a và b: trước, sau, chồng nhau và nằm trong. Mỗi điều kiện được viết một lần bằng SQL và một lần bằng Python để tính mức liên quan từ nhãn gốc, có kiểm thử bảo đảm hai cách cho cùng kết quả.
Có bốn chế độ, minh họa ở bên trái: chỉ lọc, chỉ ngữ nghĩa, kết hợp (lọc rồi xếp theo vector trong tập đã lọc), và bổ sung (giữ danh sách kết hợp, lấp chỗ trống bằng kết quả gần nghĩa, gắn nhãn gần khớp, không làm bằng chứng). Chế độ bổ sung xuất phát từ phân tích lỗi trên tập kiểm tra, nên định nghĩa được ghi trước, kiểm trên tập phát triển rồi mới đo kiểm tra một lần.
Câu hỏi tự nhiên tiếng Việt hoặc tiếng Anh được mô hình ngôn ngữ chuyển thành bộ lọc JSON theo lược đồ, hiện thành thẻ để người dùng sửa; đúng hình thức nhưng chưa chắc đúng nghĩa, có thể đảo a và b. Đánh giá dùng bộ 100 câu truy vấn chọn theo nhãn tập huấn luyện: 21 câu một lớp, 27 nhiều lớp, 30 quan hệ thời gian, 22 thời lượng; 97/100 câu có bản ghi liên quan. Em xin chuyển lời cho bạn Tính trình bày kết quả.""")


SLIDES = [overview, chain, journey, diagnosis, lbr, captioning, retrieval]

__all__ = ["LBR_OOF", "SLIDES"]

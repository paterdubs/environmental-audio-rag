# ruff: noqa: E501  (nội dung slide: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ bảo vệ, phần 4: kết quả (slide 19–30). Số chép từ Chương 6 của bản gọn."""

from __future__ import annotations

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import ui
from scripts.thesis_slides.ui import BLUE, GRAY, GREEN, NAVY, RED


def classifier(deck: Deck) -> None:
    slide = deck.content(4, "Phân loại DataSEC: macro-F1 0,8466 trên 22 lớp cấp trên")
    ui.tiles(slide, [
        ("0,8466", "macro-F1, 22 lớp cấp trên, 740 đoạn kiểm tra", BLUE),
        ("0,9135", "tỷ lệ phân loại đúng (676 trên 740 đoạn)", NAVY),
        ("0,8453", "macro-F1 lớp con có ít nhất 10 mẫu kiểm tra (5 lớp); mọi lớp con: 0,6266", NAVY),
        ("0,9526", "tỷ lệ nhất quán: lớp con đoán thuộc đúng lớp cấp trên đoán", GREEN),
    ], ui.LEFT, 1.32, 5.3, 3.3, cols=2, value_size=26, size=11.5)
    ui.warn(slide, ui.LEFT, 4.75, 5.3, 1.42, "Kết quả âm tính được báo nguyên văn", [
        "Hiệu chuẩn nhiệt độ (T chọn trên tập phát triển): ECE tăng 0,0332 → 0,0564",
        "Hai lớp yếu nhất: vehicle_idling 0,6154, vehicle_pass_by 0,6538",
    ], size=11.5)
    kit.text(slide, 6.05, 1.3, 6.78, 0.34, "Bảng 6.3: kết quả công bố theo phiên bản dữ liệu (không so trực tiếp được)",
             size=12.5, bold=True, color=NAVY)
    ui.simple_table(slide, ["Nguồn", "Dữ liệu, cách chia", "Mô hình", "Đúng", "Macro-F1"], [
        ["Artuso và cs. 2025", "Tiền thân DataSEC, 21 lớp; tập kiểm định", "CLAP + tuyến tính", "0,9183", "—"],
        ["**Khóa luận**", "Bản 3, 5.048 tệp; chia theo nhóm trùng", "PANNs CNN14", "0,9135", "0,8466"],
        ["Dự án GitHub", "Bản 4, 4.292 tệp; không chia theo nguồn", "PANNs CNN14", "0,9572", "0,9203"],
        ["Dự án GitHub", "Bản 4, như trên", "CLAP + tuyến tính", "0,9709", "0,9534"],
    ], 6.05, 1.72, 6.78, widths=[1.45, 2.4, 1.33, 0.75, 0.85], size=11, row_h=0.5, shade_rows=(1,))
    ui.note_box(slide, 6.05, 4.4, 6.78, 1.77, "Đọc đúng mức", [
        "Ba điều kiện khác nhau: phiên bản dữ liệu, tập đo, cách chia",
        "Khóa luận chia theo nhóm trùng sau khi kiểm rò rỉ; dự án trên bản 4 tự ghi không chia được theo nguồn",
        "Dự án GitHub không qua bình duyệt",
    ], size=11.5)
    ui.takeaway(slide, "Mục tiêu (2) đạt; mô hình này cũng là bước giữa của nhánh C trong Câu hỏi 1.")
    kit.notes(slide, """
(45 giây, Tính) Em xin trình bày kết quả. Trước hết là mô hình phân loại trên DataSEC: macro-F1 0,8466 trên 22 lớp cấp trên của tập kiểm tra, tỷ lệ đúng 0,9135. Ở lớp con, nếu chỉ tính các lớp có ít nhất 10 mẫu kiểm tra thì macro-F1 là 0,8453. Nhóm cũng báo nguyên văn một kết quả âm tính: hiệu chuẩn nhiệt độ làm ECE tăng chứ không giảm.
Bảng phải đặt kết quả cạnh các kết quả đã công bố, chỉ để thấy bối cảnh, không xếp hạng, vì phiên bản dữ liệu, tập đo và cách chia khác nhau; đặc biệt nhóm chia theo nhóm trùng sau khi kiểm rò rỉ.""")


def rq1(deck: Deck) -> None:
    slide = deck.content(4, "Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được")
    ui.figure(slide, ui.GON / "c12_rq1_seeds.png", ui.LEFT, 1.32, 6.3, 3.62,
              "Hình 6.1: F1 theo sự kiện micro qua nhiều lần huấn luyện, tập kiểm tra")
    ui.simple_table(slide, ["Thế hệ", "Nhánh", "Số lần", "Micro", "KTC 95%", "p (Welch)"], [
        ["SED v1", "B", "3", "0,0610", "[0,0440; 0,0795]", "—"],
        ["SED v1", "C", "4", "0,0539", "[0,0391; 0,0699]", "—"],
        ["SED v1", "**C − B**", "—", "**−0,0071**", "**[−0,0164; 0,0021]**", "0,2336"],
        ["SED v2", "B", "3", "0,1324", "[0,0985; 0,1681]", "—"],
        ["SED v2", "C", "3", "0,1294", "[0,0966; 0,1644]", "—"],
        ["SED v2", "**C − B**", "—", "**−0,0029**", "**[−0,0254; 0,0199]**", "0,6965"],
    ], 7.0, 1.32, 5.83, widths=[0.85, 0.9, 0.7, 0.95, 1.6, 0.83], size=11, row_h=0.42)
    ui.tiles(slide, [
        ("0,0360 → 0,0621", "nhánh A (học từ đầu) → nhánh B (AudioSet): tiền huấn luyện nói chung giúp rõ", GREEN),
        ("0,0472–0,0660", "nhánh C qua 4 lần huấn luyện SED v1: phủ trọn khoảng của nhánh B", RED),
    ], 7.0, 4.42, 5.83, 1.55, cols=2, value_size=17, size=11)
    kit.text(slide, ui.LEFT, 5.05, 6.3, 1.1, [
        "Huấn luyện SED không cho kết quả giống hệt nhau giữa các lần chạy, kể cả cùng hạt giống → mọi so sánh dùng nhiều lần chạy.",
        "PSDS-2 của SED v2 tăng +0,0279 (p = 0,0193), nhưng là một trong nhiều chỉ số so, chưa hiệu chỉnh.",
    ], size=11.5, bullets=True)
    ui.takeaway(slide, "Không có bằng chứng DataSEC giúp; không loại trừ lợi ích nhỏ hơn cận trên KTC (+0,0199 với SED v2).")
    kit.notes(slide, """
(1 phút, Tính) Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp SED không. Vì huấn luyện SED không cho kết quả giống hệt nhau giữa các lần chạy, nhóm trả lời bằng nhiều lần chạy cho mỗi nhánh, với cả hai thế hệ SED. Ở cả hai, hiệu C trừ B âm nhẹ và khoảng tin cậy chứa 0; p của kiểm định Welch là 0,2336 và 0,6965.
Hình trái cho thấy dao động giữa các lần huấn luyện lớn ngang hoặc lớn hơn hiệu giữa hai nhánh. Ngược lại, tiền huấn luyện nói chung giúp rõ: nhánh A học từ đầu chỉ đạt 0,0360.
Kết luận: không có bằng chứng DataSEC cải thiện F1 theo sự kiện. Đây là kết quả âm tính, và nhóm nói rõ nó không loại trừ một lợi ích nhỏ hơn cận trên khoảng tin cậy.""")


def resolution(deck: Deck) -> None:
    slide = deck.content(4, "SED v1 → v2: độ phân giải thời gian là nút thắt đầu tiên")
    ui.figure(slide, ui.GON / "c04_resolution_ceiling.png", ui.LEFT, 1.32, 6.7, 3.32,
              "Hình 6.3: trần F1 khi ra quyết định theo khối (trái) và phân rã 886 sự kiện (phải), tập phát triển")
    ui.figure(slide, ui.GON / "c05_v2_ablation.png", 7.4, 1.32, 5.43, 3.32,
              "Hình 6.4: đóng góp từng thay đổi của SED v2, tập phát triển")
    ui.tiles(slide, [
        ("0,6294", "trần F1 theo sự kiện của CNN14 (khối khoảng 0,64 s) kể cả nhận dạng hoàn hảo", RED),
        ("112 → 148", "sự kiện khớp dung sai trên 886 sự kiện tập phát triển, v1 → v2", NAVY),
        ("−0,0840", "F1 khi quay về nén thời gian 64 lần: thay đổi có tác dụng rõ nhất", RED),
        ("+0,0536", "SED v2 − v1 trên tập kiểm tra, KTC [+0,0261; +0,0853]", GREEN),
    ], ui.LEFT, 4.77, ui.WIDTH, 1.4, cols=4, value_size=21, size=11)
    ui.takeaway(slide, "Nới dung sai 0,2 s lên 1 s làm F1 của nhánh B tăng khoảng ba lần (0,062 → 0,185): lỗi nằm ở biên.")
    kit.notes(slide, """
(1 phút, Tính) Vì sao F1 theo sự kiện của thế hệ đầu thấp? Chẩn đoán trên tập phát triển cho hai nguyên nhân. Thứ nhất, CNN14 ra quyết định theo khối khoảng 0,64 giây, nên kể cả nhận dạng hoàn hảo thì F1 tối đa chỉ 0,6294, đường xanh bên trái. Thứ hai, trong 886 sự kiện, chỉ 112 khớp, 417 đúng lớp nhưng lệch biên, 357 bị bỏ sót.
SED v2 sửa độ phân giải. Hình phải là thí nghiệm bỏ từng thay đổi: quay về nén 64 lần làm F1 giảm 0,0840, còn bỏ tăng cường dữ liệu hay đổi trọng số không tách được khỏi dao động. Trên tập kiểm tra, v2 hơn v1 +0,0536, khoảng tin cậy không chứa 0.""")


def selection(deck: Deck) -> None:
    slide = deck.content(4, "Chọn hệ: tập phát triển xếp hạng kém → chọn trên dự đoán ngoài mẫu")
    ui.figure(slide, ui.GON / "r08_dev_vs_test.png", ui.LEFT, 1.32, 5.1, 3.62,
              "Hình PL.3: 11 ứng viên vòng chọn hệ mốc, tập phát triển và tập kiểm tra")
    ui.figure(slide, ui.GON / "c02_oof_candidates.png", 5.8, 1.32, 7.03, 3.62,
              "Hình 6.5: hiệu so với hệ cơ sở, dự đoán ngoài mẫu 564 bản ghi, KTC 95%")
    ui.tiles(slide, [
        ("0,1643", "hệ mốc trên tập kiểm tra; ứng viên hạng tư tập phát triển đạt 0,1817 nhưng không chọn lại", NAVY),
        ("0,2342", "hệ cơ sở, micro ngoài mẫu; trên tập kiểm tra 0,1806", BLUE),
        ("+0,0164", "hệ cơ sở − hệ mốc, KTC [−0,0128; +0,0495] chứa 0: không gọi là tốt hơn", GRAY),
        ("−0,0290 … +0,0002", "bảy hướng thay mô hình, huấn luyện thêm, tăng cường: không hướng nào vượt", RED),
    ], ui.LEFT, 5.05, ui.WIDTH, 1.12, cols=4, value_size=18, size=10.5)
    ui.takeaway(slide, "Trên cùng 564 bản ghi ngoài mẫu, chỉ các biến thể LBR có KTC nằm hẳn bên phải 0.")
    kit.notes(slide, """
(1 phút, Tính) Đây là lý do nhóm đổi cách chọn hệ. Hình trái: 11 ứng viên của vòng chọn hệ mốc; trục ngang là tập phát triển, trục dọc là tập kiểm tra; tương quan hạng chỉ 0,62. Ứng viên hạng tư trên tập phát triển lại cao nhất trên tập kiểm tra, 0,1817, nhưng nhóm không chọn lại, vì chọn lại theo tập kiểm tra chính là tinh chỉnh trên tập kiểm tra.
Từ đó nhóm chọn trên dự đoán ngoài mẫu của 564 bản ghi. Hệ cơ sở được chọn theo cách này. Hình phải đặt mọi ứng viên khác cạnh hệ cơ sở: bảy hướng thay hoặc tổ hợp mô hình đều nằm trong nhiễu; chỉ các biến thể LBR ở dưới cùng vượt rõ.""")


SED_TEST = [
    ["Hệ mốc", "0,1206", "0,1643 [0,1103; 0,2242]", "—", "295"],
    ["Hệ cơ sở", "0,1366", "0,1806 [0,1261; 0,2384]", "—", "345"],
    ["LBR chính", "**0,2356**", "**0,2965** [0,2293; 0,3603]", "**+0,1159** [+0,0741; +0,1593]", "373"],
    ["LBR ứng dụng (điểm F1)", "0,1955", "0,2731", "+0,0925 [+0,0549; +0,1331]", "395"],
    ["LBR ứng dụng (ưu tiên phát hiện)", "0,1754", "0,2287", "—", "**668**"],
]


def lbr_test(deck: Deck) -> None:
    slide = deck.content(4, "LBR trên tập kiểm tra: +0,1159, khoảng tin cậy không chứa 0")
    ui.simple_table(slide, ["Hệ (139 bản ghi)", "Macro", "Micro [KTC 95%]", "Hiệu so với hệ cơ sở", "Dự đoán / 740"],
                    SED_TEST, ui.LEFT, 1.32, 7.15,
                    widths=[2.0, 0.8, 1.85, 1.75, 0.75], size=11, row_h=0.5, shade_rows=(2,))
    ui.figure(slide, ui.GON / "c01_main_differences.png", 7.8, 1.32, 5.03, 3.3,
              "Hình 6.17: các hiệu chính, KTC 95%")
    ui.tiles(slide, [
        ("+0,0990 → +0,1159", "hiệu LBR chính: ngoài mẫu → tập kiểm tra, cùng hướng", GREEN),
        ("15 / 2 / 3", "lớp tăng / giảm / đứng ở 0 (20 lớp có ≥ 10 sự kiện)", NAVY),
        ("0,1892 → 0,3120", "trên 19 lớp bối cảnh đô thị Việt Nam (chỉ là lọc lớp trên DataSED)", BLUE),
    ], ui.LEFT, 4.5, 7.15, 1.67, cols=3, value_size=15, size=11)
    kit.text(slide, 7.8, 4.72, 5.03, 1.45, [
        "Tăng lớn nhất ở lớp kéo dài bị mở sớm: vacuum_cleaner_fan_hairdryer, cicadas_and_crickets, workshop (+0,24 đến +0,26)",
        "Ba lớp đứng ở 0: không có hộp đúng lớp thì không có gì để tinh chỉnh",
    ], size=11, bullets=True)
    ui.takeaway(slide, "LBR là cải thiện lớn nhất của đề tài; hệ thống cuối là hệ cơ sở cộng LBR, LBR chính là số chính.")
    kit.notes(slide, """
(1 phút, Tính) Tập kiểm tra được mở một lần cho các cấu hình đã khóa. LBR chính đạt F1 theo sự kiện micro 0,2965 và macro 0,2356, so với 0,1806 và 0,1366 của hệ cơ sở. Hiệu micro là +0,1159, khoảng tin cậy không chứa 0, và cùng hướng với kết quả ngoài mẫu +0,0990. Sự nhất quán giữa hai lần đo độc lập này là bằng chứng chống quá khớp mạnh hơn bất kỳ lượt đo đơn lẻ nào.
Theo lớp, LBR tăng ở 15 trong 20 lớp, mạnh nhất ở các lớp kéo dài bị mở sớm, đúng như chẩn đoán. Ba lớp đứng ở 0 cho thấy giới hạn: mô hình gốc không sinh hộp đúng lớp thì LBR không sửa được. Trên 19 lớp của bối cảnh đô thị Việt Nam, LBR chính đạt 0,3120.""")


def tradeoff(deck: Deck) -> None:
    slide = deck.content(4, "Đánh đổi: LBR chính khớp biên hơn nhưng không bắt thêm sự kiện")
    ui.figure(slide, ui.SLIDE_FIG / "x02_s0009_systems.png", ui.LEFT, 1.32, 5.75, 4.84,
              "Bản ghi S-0009, tập phát triển; LBR: dự đoán ngoài mẫu")
    ui.simple_table(slide, ["Tập kiểm tra", "Hệ cơ sở", "LBR chính", "LBR ứng dụng"], [
        ["F1 sự kiện, dung sai 0,2 s", "0,1806", "**0,2965**", "0,2287"],
        ["F1 sự kiện, dung sai 1 s", "0,3889", "**0,5157**", "0,4190"],
        ["F1 theo đoạn 1 s", "0,7260", "0,5965", "**0,7821**"],
        ["Độ phủ sự kiện", "0,5351", "0,5108", "**0,8203**"],
        ["Độ chính xác theo giao nhau", "**0,9706**", "0,9545", "0,7812"],
        ["PSDS-1 (lưới log)", "0,3061", "**0,3512**", "0,3369"],
        ["PSDS-2 (lưới log)", "**0,7452**", "0,6116", "0,6167"],
    ], 6.45, 1.32, 6.38, widths=[2.5, 1.25, 1.25, 1.38], size=11.5, row_h=0.42)
    ui.note_box(slide, 6.45, 4.82, 6.38, 1.35, "Hai cấu hình cho hai mục đích", [
        "LBR chính: khi cần biên khớp chặt (kết quả chính)",
        "LBR ứng dụng: khi cần ít bỏ sót (ứng dụng minh họa); dưới lưới ngưỡng ban đầu, 542 hộp của LBR không được tính → mọi PSDS dùng lưới log",
    ], size=11)
    ui.takeaway(slide, "Độ phủ sự kiện của LBR chính còn giảm (0,5351 → 0,5108): đúng hơn về biên, không “nghe” thêm.")
    kit.notes(slide, """
(1 phút 15 giây, Tính) LBR có đánh đổi. Bảng phải: LBR chính có F1 theo sự kiện cao nhất ở cả dung sai 0,2 giây và 1 giây, và PSDS-1 tăng. Nhưng F1 theo đoạn giảm từ 0,7260 xuống 0,5965, PSDS-2 giảm, và độ phủ sự kiện còn giảm nhẹ. Tức là LBR chính đặt biên khớp hơn và bỏ hộp yếu, chứ không phát hiện thêm sự kiện thật.
LBR ứng dụng đi hướng ngược lại: 668 hộp cho 740 sự kiện chuẩn, độ phủ 0,8203, đổi lại độ chính xác theo giao nhau thấp hơn. Hình trái là S-0009: LBR ứng dụng bắt được tiếng chim và sấm, nhưng cũng thêm quạ không có trong nhãn và vẫn sót xe chạy qua.
Một lưu ý về PSDS: chỉ số này phụ thuộc lưới ngưỡng; với lưới ban đầu, 542 hộp của LBR không bao giờ được tính, nên mọi so sánh PSDS dùng chung lưới log.""")


def calibration(deck: Deck) -> None:
    slide = deck.content(4, "F1 theo sự kiện khoảng 0,30 là cao hay thấp?")
    ui.figure(slide, ui.GON / "c03_calibration.png", ui.LEFT, 1.32, 6.35, 3.62,
              "Hình 6.9: ba hệ SED cạnh mức đồng thuận giữa hai lần gán nhãn (đường đứt nét, 8 cặp)")
    ui.tiles(slide, [
        ("51%", "LBR chính (0,2965) so với đồng thuận 0,5785 ở dung sai 0,2 s", RED),
        ("98%", "hệ cơ sở (0,7260) so với đồng thuận 0,7425 ở F1 theo đoạn 1 s", GREEN),
    ], ui.LEFT, 5.05, 6.35, 1.12, cols=2, value_size=22, size=11)
    kit.text(slide, 7.05, 1.3, 5.78, 0.34, "Bảng 6.8: mốc công bố, chỉ để hình dung độ khó", size=12.5,
             bold=True, color=NAVY)
    ui.simple_table(slide, ["Bối cảnh", "Chỉ số", "Mốc công bố"], [
        ["DCASE 2016 nhiệm vụ 3, ghi âm đời thực", "F1 sự kiện, chỉ xét bắt đầu", "0,015 đến 0,081 (16 hệ); hệ cơ sở 0,063"],
        ["DCASE 2022 nhiệm vụ 4, DESED", "PSDS-1 / PSDS-2", "Hệ cơ sở 0,315 / 0,543"],
        ["DCASE 2023 nhiệm vụ 4A, DESED", "PSDS-1 / PSDS-2", "Hệ cơ sở 0,327 / 0,538; có BEATs 0,510 / 0,798"],
        ["DCASE 2023 nhiệm vụ 4B, MAESTRO Real", "F1 micro / macro", "Hệ cơ sở 0,7413 / 0,3528"],
        ["**Khóa luận** (tập kiểm tra, 21 lớp)", "F1 sự kiện; PSDS", "0,2965 / 0,2356; PSDS-1 0,3061–0,3512"],
    ], 7.05, 1.7, 5.78, widths=[2.2, 1.45, 2.13], size=10, row_h=0.5, shade_rows=(4,))
    kit.text(slide, 7.05, 5.5, 5.78, 0.72,
             "DESED: đoạn 10 s, 10 lớp, phần lớn tổng hợp. DataSED: bản ghi trung bình 94 s, 21 lớp, chỉ 564 bản ghi có nhãn để huấn luyện. Nhóm không viết “tương đương DESED”.",
             size=10, italic=True, color=GRAY)
    ui.takeaway(slide, "Nhận dạng “có hay không trong từng giây” đã gần mức đồng thuận; định vị biên chính xác vẫn là nút thắt.")
    kit.notes(slide, """
(1 phút, Tính) Một con số F1 khoảng 0,30 đứng riêng thì khó đọc, nên nhóm đặt cạnh hai mốc. Mốc thứ nhất là độ đồng thuận giữa hai lần gán nhãn trên 8 cặp bản ghi của chính DataSED: 0,5785 với dung sai 0,2 giây. LBR chính đạt khoảng 51% mức đó; nhưng theo đoạn 1 giây, hệ cơ sở đạt khoảng 98%. Nghĩa là nhận dạng có hay không trong từng giây đã gần mức đồng thuận, còn định vị biên là nút thắt. Đây không phải khẳng định ngang người, vì mẫu chỉ 8 cặp và đo trên các bản ghi khác nhau.
Mốc thứ hai là DCASE. PSDS của đề tài cùng cỡ các hệ cơ sở DCASE trên DESED, nhưng DESED là đoạn 10 giây, phần lớn tổng hợp, nên nhóm không viết là tương đương.""")


def rq2(deck: Deck) -> None:
    slide = deck.content(4, "Câu hỏi 2: ràng buộc loại lỗi của bộ sinh, cái giá là bỏ sót")
    ui.figure(slide, ui.GON / "c13_rq2_errors.png", ui.LEFT, 1.32, 7.0, 3.6,
              "Hình 6.10: bỏ sót, ảo giác và suy diễn bối cảnh theo cách sinh và hệ SED, tập kiểm tra")
    ui.tiles(slide, [
        ("0", "mọi chỉ số của cách theo mẫu, EN và VI, cả bốn hệ: bộ đo không báo lỗi giả", GREEN),
        ("0,005–0,022", "ảo giác nguồn âm của cách tự do: hiếm khi bịa nguồn âm", NAVY),
        ("0,259–0,403 → 0", "suy diễn bối cảnh: tự do → có ràng buộc", GREEN),
        ("0,126–0,140 → 0", "gọi tên quá cụ thể: tự do → có ràng buộc", GREEN),
    ], 7.7, 1.32, 5.13, 3.6, cols=2, value_size=19, size=11)
    ui.simple_table(slide, ["Bỏ sót của cách ràng buộc", "Hệ mốc", "Hệ cơ sở", "LBR chính", "LBR ứng dụng"], [
        ["Ràng buộc", "0,012", "0,013", "0,007", "**0,081**"],
        ["Ràng buộc + phủ", "0,000", "0,000", "0,000", "0,000"],
    ], ui.LEFT, 5.05, 7.0, widths=[2.4, 1.1, 1.1, 1.1, 1.3], size=11.5, row_h=0.37)
    kit.text(slide, 7.7, 5.05, 5.13, 1.1, [
        "LBR ứng dụng: 668 sự kiện trên 139 bản ghi, cách ràng buộc chỉ nhắc một phần; hiệu so với hệ mốc +0,069 [+0,041; +0,097]",
        "So với câu theo mẫu: ràng buộc BLEU-4 0,358, CIDEr 3,60; tự do 0,015 và 0,116",
    ], size=10.5, bullets=True)
    ui.takeaway(slide, "Ràng buộc + phủ không kém tự do ở chỉ số nào; ứng dụng dùng mô tả theo mẫu vì 0 lỗi và không tốn tính toán.")
    kit.notes(slide, """
(1 phút, Tính) Câu hỏi 2 so bốn cách sinh trên cùng danh sách sự kiện của bốn hệ SED, trên tập kiểm tra. Ba kết quả. Một, cách theo mẫu cho 0 ở mọi chỉ số, chứng tỏ bộ đo không báo lỗi giả trên mô tả đúng. Hai, viết tự do hiếm khi bịa nguồn âm, chỉ 0,005 đến 0,022, nhưng hay thêm bối cảnh, tỷ lệ 0,259 đến 0,403, và gọi tên quá cụ thể. Hai cách có ràng buộc đưa các lỗi này về 0.
Ba, cái giá của ràng buộc là bỏ sót, tăng khi danh sách dày: 0,081 với LBR ứng dụng. Cách ràng buộc cộng phủ giữ bỏ sót bằng 0. Vì câu ràng buộc gần như câu theo mẫu, ứng dụng dùng luôn mô tả theo mẫu.""")


def rq2_ground_truth(deck: Deck) -> None:
    slide = deck.content(4, "So với nhãn gốc, mô tả vẫn bỏ sót 34–42% lớp có thật: lỗi do SED")
    ui.figure(slide, ui.GON / "c07_caption_vs_gt.png", ui.LEFT, 1.32, 6.1, 3.75,
              "Hình 6.11: so với dự đoán (rỗng) và với nhãn gốc (đặc), tập phát triển")
    ui.figure(slide, ui.GON / "c08_checker_sensitivity.png", 6.8, 1.32, 6.03, 3.75,
              "Hình 6.12: độ nhạy của bộ đo với lỗi cố tình chèn vào")
    ui.tiles(slide, [
        ("0,342 → 0,415", "bỏ sót của mô tả theo mẫu so với nhãn gốc: hệ cơ sở → LBR chính", RED),
        ("0,107", "bỏ sót so với nhãn gốc của LBR ứng dụng (ảo giác 0,178: dự đoán sai lớp)", GREEN),
        ("17/98 và 202/228", "mệnh đề “độ tin cậy thấp” đúng / mệnh đề thường đúng (trong mẫu)", NAVY),
        ("62%", "nguồn âm ngoài hệ lớp bị bộ đo bắt; trong 21 lớp: 1859/1860", GRAY),
    ], ui.LEFT, 5.2, ui.WIDTH, 0.98, cols=4, value_size=17, size=10.5)
    ui.takeaway(slide, "Trong cùng một hệ, bốn cách sinh lệch nhau nhiều nhất 0,056; đổi hệ SED lệch 0,16 đến 0,20.")
    kit.notes(slide, """
(1 phút, Tính) "Không ảo giác so với dự đoán" chưa có nghĩa là đúng với âm thanh. Nhóm chấm lại chính các mô tả đã sinh trên tập phát triển, lần này so với nhãn gốc, không gọi lại mô hình ngôn ngữ. Hình trái: chấm rỗng là so với dự đoán, chấm đặc là so với nhãn gốc. Ở hệ mốc, hệ cơ sở và LBR chính, mọi cách sinh bỏ sót 34 đến 42% số lớp có thật. Chênh lệch giữa các cách sinh nhỏ hơn nhiều chênh lệch giữa các hệ SED. Vậy độ đúng của mô tả chủ yếu do SED quyết định.
Nhóm cũng đo chính bộ đo, hình phải: lỗi trong 21 lớp bị bắt gần hết, nhưng nguồn âm ngoài hệ lớp chỉ bắt 62%, nên ảo giác của cách tự do là cận dưới. Nhãn "độ tin cậy thấp" của mô tả theo lớp có mang thông tin: mệnh đề có nhãn này chỉ đúng 17 trên 98 lần.""")


RQ3_TABLE = [
    ["Hệ mốc", "0,416", "0,526", "0,415", "−0,111", "65/97"],
    ["Hệ cơ sở", "0,392", "0,458", "0,383", "−0,075", "58/97"],
    ["LBR chính", "0,411", "0,491", "0,404", "−0,087", "62/97"],
    ["LBR ứng dụng", "**0,683**", "**0,630**", "**0,670**", "**+0,040**", "**95/97**"],
]


def rq3(deck: Deck) -> None:
    slide = deck.content(4, "Câu hỏi 3: kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho độ phủ thấp")
    ui.simple_table(slide, ["Kho (tập kiểm tra)", "Chỉ lọc", "Chỉ ngữ nghĩa", "Kết hợp", "Kết hợp − ngữ nghĩa", "Có trả lời"],
                    RQ3_TABLE, ui.LEFT, 1.32, 6.6,
                    widths=[1.5, 0.85, 1.15, 0.9, 1.25, 0.95], size=11, row_h=0.46, shade_rows=(3,))
    kit.text(slide, ui.LEFT, 3.7, 6.6, 0.3, "nDCG@10, bộ lọc chuẩn, tiếng Anh; hiệu có KTC 95% không chứa 0 ở cả bốn kho",
             size=10.5, italic=True, color=GRAY)
    ui.tiles(slide, [
        ("1,000 vs 0,271–0,493", "độ đúng bộ lọc: kết hợp so với chỉ ngữ nghĩa", GREEN),
        ("0,000", "khẳng định thiếu bằng chứng ở mọi cấu hình", GREEN),
        ("0,126 vs 0,426", "nhóm quan hệ thời gian ở kho hệ mốc: kết hợp vs ngữ nghĩa", RED),
        ("0,915 → 0,712", "trích đúng nhãn gốc: hệ cơ sở → LBR ứng dụng", GRAY),
    ], ui.LEFT, 4.08, 6.6, 2.08, cols=2, value_size=17, size=10.5)
    ui.figure(slide, ui.GON / "c14_rq3_queries.png", 7.3, 1.32, 5.53, 4.84,
              "Hình 6.13: hiệu từng câu truy vấn; số câu thua / hòa / thắng ở trên")
    ui.takeaway(slide, "LBR chính tăng F1 khoảng 1,6 lần mà truy hồi gần như không đổi (0,383 → 0,404); LBR ứng dụng: 0,670.")
    kit.notes(slide, """
(1 phút 15 giây, Tính) Câu hỏi 3, trên tập kiểm tra với bộ lọc chuẩn, bốn kho dựng từ bốn hệ SED. Với ba kho đầu, chế độ kết hợp thấp hơn chế độ chỉ ngữ nghĩa từ 0,075 đến 0,111, khoảng tin cậy không chứa 0; hình phải cho thấy hiệu âm không do vài câu ngoại lai: ở kho hệ mốc, kết hợp thua 49 câu, thắng 15 câu. Riêng kho LBR ứng dụng thì đảo lại, và trả lời được 95 trên 97 câu.
Nhưng chế độ chỉ ngữ nghĩa không tôn trọng điều kiện: chỉ khoảng 27% kết quả của nó thỏa bộ lọc, so với 1,000 của kết hợp. Câu trả lời không bao giờ khẳng định thiếu bằng chứng. Điểm đáng chú ý nhất: LBR chính tăng F1 khoảng 1,6 lần mà truy hồi gần như không đổi. Truy hồi phụ thuộc vào việc sự kiện nào được phát hiện, không vào độ khớp biên.""")


def backfill(deck: Deck) -> None:
    slide = deck.content(4, "Vì sao: bộ lọc loại nửa số cặp liên quan; chế độ bổ sung bù lại")
    ui.figure(slide, ui.GON / "c09_retrieval_failures.png", ui.LEFT, 1.32, 6.08, 3.05,
              "Hình 6.14: 705 cặp (câu truy vấn, bản ghi liên quan), chế độ kết hợp")
    ui.figure(slide, ui.GON / "c10_backfill_paired.png", 6.75, 1.32, 6.08, 3.05,
              "Hình 6.16: hiệu nDCG@10 của chế độ bổ sung, KTC 95%")
    ui.tiles(slide, [
        ("349 / 705", "cặp liên quan bị loại vì sự kiện dự đoán không thỏa bộ lọc (kho hệ cơ sở); 127 ở LBR ứng dụng", RED),
        ("32/97", "câu truy vấn có danh sách kết hợp rỗng ở kho hệ mốc", RED),
        ("+0,041 … +0,097", "bổ sung − chỉ ngữ nghĩa; so với kết hợp +0,057 … +0,160; mọi KTC > 0", GREEN),
        ("29–57%", "kết quả của chế độ bổ sung thỏa bộ lọc; phần còn lại chỉ là gợi ý", GRAY),
    ], ui.LEFT, 4.5, ui.WIDTH, 1.67, cols=4, value_size=19, size=11)
    ui.takeaway(slide, "Bộ phân tích câu hỏi chỉ đổi kết quả ở 4 đến 12 trên 97 câu: phần lớn lỗi truy hồi đến từ SED.")
    kit.notes(slide, """
(1 phút, Tính) Vì sao kết hợp thua? Không phải xếp sai, mà trả quá ít kết quả. Hình trái đếm 705 cặp câu truy vấn và bản ghi liên quan: ở kho hệ cơ sở, 349 cặp bị bộ lọc loại vì SED không dự đoán đủ lớp và quan hệ trong câu truy vấn; ở kho LBR ứng dụng còn 127, đúng như dự đoán từ độ phủ cao hơn. Bộ phân tích câu hỏi chỉ đổi kết quả ở 4 đến 12 câu, nhỏ hơn nhiều phần do SED.
Từ đó nhóm thêm chế độ bổ sung: giữ danh sách kết hợp, lấp chỗ trống bằng kết quả gần nghĩa. Định nghĩa được ghi trước, không có tham số. Hình phải: cao hơn cả hai chế độ gốc ở cả bốn kho, mọi khoảng tin cậy dương. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên giao diện tách riêng phần gần khớp và câu trả lời chỉ khẳng định trên phần thỏa bộ lọc.""")


def thesis(deck: Deck) -> None:
    slide = deck.content(4, "Luận điểm: mô tả và truy hồi đi theo độ phủ sự kiện, không theo F1")
    ui.figure(slide, ui.SLIDE_FIG / "x03_coverage_chain.png", ui.LEFT, 1.32, ui.WIDTH, 3.72,
              "Tập kiểm tra; số từ Bảng 6.6, 6.7 và 6.11 của báo cáo")
    ui.flow(slide, [
        ("SED bỏ sót một sự kiện", "Hộp không có trong danh sách sự kiện đã lưu", RED),
        ("Mô tả bỏ sót theo", "Bộ sinh có ràng buộc không thêm nguồn âm ngoài danh sách", NAVY),
        ("Truy hồi bỏ sót theo", "Bộ lọc cứng chỉ trả bản ghi có sự kiện đã lưu thỏa điều kiện", NAVY),
    ], ui.LEFT, 5.13, ui.WIDTH, 1.05, size=12, head_size=13)
    ui.takeaway(slide, "Hướng cải tiến có tác dụng là tăng độ phủ sự kiện, ở SED (LBR ứng dụng) hoặc ở truy hồi (chế độ bổ sung).",
                y=6.3, h=0.58)
    kit.notes(slide, """
(1 phút, Tính) Các kết quả ghép thành một luận điểm. Biểu đồ có bốn cột cho ba hệ. Cột đầu là F1 theo sự kiện: LBR chính cao nhất. Nhưng ba cột sau, độ phủ sự kiện, nDCG của truy hồi kết hợp và số câu trả lời được, đều xếp cùng thứ tự: LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở.
Lý do ở hàng dưới: bộ sinh có ràng buộc và bộ lọc cứng chỉ làm việc trên sự kiện đã lưu. Cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Điều này giải thích kết quả thoạt nhìn trái chiều: chỉ số chính tăng mà truy hồi không tăng. Hướng cải tiến có tác dụng là tăng độ phủ, ở SED hoặc ở bước truy hồi.""")


SLIDES = [classifier, rq1, resolution, selection, lbr_test, tradeoff, calibration, rq2,
          rq2_ground_truth, rq3, backfill, thesis]

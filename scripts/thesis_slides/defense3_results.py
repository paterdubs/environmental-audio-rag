# ruff: noqa: E501  (ghi chú người nói: câu tiếng Việt dài, ngắt dòng không có lợi)
"""Bộ bảo vệ v3, phần 4: kết quả (slide 19–30), kiểu trung gian. Số chép từ Chương 6 của bản gọn."""

from __future__ import annotations

from pptx.enum.text import PP_ALIGN

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import mid, ui
from scripts.thesis_slides.mid import BAR_GRAY, BLUE, GREEN, MUTED, NAVY, RED
from scripts.thesis_slides.progress_v3 import CHAIN_PANELS, STORES, SYSTEM_COLORS, SYSTEMS

GON, SLIDE_FIG = ui.GON, ui.SLIDE_FIG
L, W = mid.LEFT, mid.WIDTH


# Kết quả phân loại trên 740 đoạn kiểm tra DataSEC (Bảng 6.2 của bản gọn).
CLASSIFIER = [("Macro-F1", 0.8466), ("Đúng", 0.9135), ("Lớp con ≥ 10 mẫu", 0.8453),
              ("Mọi lớp con", 0.6266), ("Nhất quán", 0.9526)]


def classifier(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Phân loại DataSEC: macro-F1 0,8466, 22 lớp cấp trên")
    mid.card(slide, L, 1.42, 6.3, 3.45)
    mid.bars(slide, L + 0.1, 1.48, 6.1, 3.35, [name for name, _ in CLASSIFIER],
             [mid.series("Kết quả", [value for _, value in CLASSIFIER], 4,
                         [BLUE, NAVY, NAVY, BAR_GRAY, GREEN])],
             title="Tập kiểm tra DataSEC, 740 đoạn", gap=50, label_size=15)
    x, w = 7.0, 5.83
    mid.heading(slide, x, 1.42, w, "Kết quả công bố, khác phiên bản dữ liệu")
    mid.keylines(slide, x, 1.98, w, [
        "**Artuso và cs. 2025:** tiền thân DataSEC, CLAP · đúng 0,9183",
        "**Khóa luận:** bản 3, chia theo nhóm trùng · đúng 0,9135",
        "**Dự án GitHub, bản 4:** CNN14 0,9572 · CLAP 0,9709",
        "**Không so trực tiếp:** khác dữ liệu, tập đo, cách chia",
    ], size=15, colors=[MUTED, BLUE, MUTED, RED], gap=0.12)
    mid.stat_cards(slide, [
        ("0,0332 → 0,0564", "ECE tăng sau hiệu chuẩn nhiệt độ", RED),
        ("0,6154 · 0,6538", "lớp yếu nhất: vehicle_idling, vehicle_pass_by", NAVY),
    ], L, 5.02, W, 1.2, value_size=26)
    mid.message(slide, "Mục tiêu 2 đạt; mô hình này là bước giữa của nhánh C (Câu hỏi 1)")
    kit.notes(slide, """
(45 giây, Tính) Em xin trình bày kết quả. Trước hết là mô hình phân loại trên DataSEC: macro-F1 0,8466 trên 22 lớp cấp trên của tập kiểm tra, tỷ lệ đúng 0,9135, tức 676 trên 740 đoạn. Ở lớp con, nếu chỉ tính các lớp có ít nhất 10 mẫu kiểm tra thì macro-F1 là 0,8453; tính mọi lớp con thì 0,6266. Tỷ lệ nhất quán, tức lớp con đoán thuộc đúng lớp cấp trên đoán, là 0,9526.
Nhóm báo nguyên văn một kết quả âm tính: hiệu chuẩn nhiệt độ làm ECE tăng từ 0,0332 lên 0,0564 chứ không giảm. Bên phải là các kết quả đã công bố, chỉ để thấy bối cảnh, không xếp hạng: phiên bản dữ liệu, tập đo và cách chia khác nhau; nhóm chia theo nhóm trùng sau khi kiểm rò rỉ, còn dự án trên bản 4 tự ghi là không chia được theo nguồn và không qua bình duyệt.""")


def rq1(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được")
    mid.fig(slide, GON / "c12_rq1_seeds.png", L, 1.42, 7.0, 3.55,
            "Hình 6.1 · F1 micro qua nhiều lần huấn luyện, tập kiểm tra")
    mid.keylines(slide, L, 5.12, 7.0, [
        "**Nhánh A → B:** 0,0360 → 0,0621, tiền huấn luyện giúp rõ",
        "**Không tất định:** cùng hạt giống, kết quả vẫn khác",
    ], size=15, colors=[GREEN, MUTED], gap=0.1)
    x, w = 7.7, 5.13
    mid.stat_cards(slide, [
        ("−0,0071", "C − B, SED v1 · KTC [−0,0164; 0,0021] · p 0,2336", NAVY),
        ("−0,0029", "C − B, SED v2 · KTC [−0,0254; 0,0199] · p 0,6965", NAVY),
    ], x, 1.42, w, 3.55, cols=1, value_size=36)
    mid.keylines(slide, x, 5.12, w, ["**PSDS-2 của v2:** +0,0279 (p = 0,0193), chưa hiệu chỉnh"],
                 size=15, color=MUTED)
    mid.message(slide, "Không có bằng chứng DataSEC giúp; không loại trừ lợi ích dưới +0,0199")
    kit.notes(slide, """
(1 phút, Tính) Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp SED không. Vì huấn luyện SED không cho kết quả giống hệt nhau giữa các lần chạy, kể cả cùng hạt giống, nhóm trả lời bằng nhiều lần chạy cho mỗi nhánh, với cả hai thế hệ SED. Ở cả hai, hiệu C trừ B âm nhẹ và khoảng tin cậy chứa 0; p của kiểm định Welch là 0,2336 và 0,6965.
Hình trái cho thấy dao động giữa các lần huấn luyện lớn ngang hoặc lớn hơn hiệu giữa hai nhánh. Ngược lại, tiền huấn luyện nói chung giúp rõ: nhánh A học từ đầu chỉ đạt 0,0360, nhánh B từ AudioSet 0,0621. PSDS-2 của SED v2 tăng +0,0279 với p = 0,0193, nhưng đó là một trong nhiều chỉ số được so và chưa hiệu chỉnh.
Kết luận: không có bằng chứng DataSEC cải thiện F1 theo sự kiện. Đây là kết quả âm tính, và nhóm nói rõ nó không loại trừ một lợi ích nhỏ hơn cận trên khoảng tin cậy, +0,0199 với SED v2.""")


def resolution(deck: Deck) -> None:
    slide = mid.page(deck, 4, "SED v1 → v2: độ phân giải thời gian là nút thắt đầu tiên")
    mid.fig(slide, GON / "c04_resolution_ceiling.png", L, 1.42, 6.7, 3.4,
            "Hình 6.3 · trần F1 theo khối, phân rã 886 sự kiện")
    mid.fig(slide, GON / "c05_v2_ablation.png", 7.4, 1.42, 5.43, 3.4,
            "Hình 6.4 · bỏ từng thay đổi của SED v2")
    mid.stat_cards(slide, [
        ("0,6294", "trần F1 của CNN14 kể cả nhận dạng hoàn hảo", RED),
        ("112 → 148", "sự kiện khớp trên 886, tập phát triển", NAVY),
        ("−0,0840", "khi quay về nén thời gian 64 lần", RED),
        ("+0,0536", "v2 − v1, tập kiểm tra, KTC [+0,0261; +0,0853]", GREEN),
    ], L, 4.97, W, 1.25, value_size=28)
    mid.keylines(slide, L, 6.4, W, ["**Nới dung sai 0,2 s → 1 s:** F1 nhánh B 0,062 → 0,185, lỗi nằm ở biên"],
                 size=15, color=BLUE)
    kit.notes(slide, """
(1 phút, Tính) Vì sao F1 theo sự kiện của thế hệ đầu thấp? Chẩn đoán trên tập phát triển cho hai nguyên nhân. Thứ nhất, CNN14 ra quyết định theo khối khoảng 0,64 giây, nên kể cả nhận dạng hoàn hảo thì F1 tối đa chỉ 0,6294, đường xanh bên trái. Thứ hai, trong 886 sự kiện, chỉ 112 khớp, 417 đúng lớp nhưng lệch biên, 357 bị bỏ sót.
SED v2 sửa độ phân giải. Hình phải là thí nghiệm bỏ từng thay đổi: quay về nén 64 lần làm F1 giảm 0,0840, còn bỏ tăng cường dữ liệu hay đổi trọng số không tách được khỏi dao động. Trên tập kiểm tra, v2 hơn v1 +0,0536, khoảng tin cậy không chứa 0. Nới dung sai từ 0,2 lên 1 giây làm F1 của nhánh B tăng khoảng ba lần, từ 0,062 lên 0,185: lỗi nằm ở biên.""")


def selection(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Chọn hệ trên dự đoán ngoài mẫu: chỉ LBR vượt rõ")
    mid.fig(slide, GON / "c02_oof_candidates.png", L, 1.42, 7.6, 4.0,
            "Hình 6.5 · hiệu so với hệ cơ sở, 564 bản ghi, KTC 95%")
    mid.stat_cards(slide, [
        ("0,2342", "hệ cơ sở, ngoài mẫu · tập kiểm tra 0,1806", BLUE),
        ("+0,0164", "hơn hệ mốc, KTC [−0,0128; +0,0495] chứa 0", MUTED),
        ("7 hướng", "huấn luyện thêm: −0,0290 đến +0,0002", RED),
    ], 8.3, 1.42, 4.53, 4.0, cols=1, value_size=30)
    mid.keylines(slide, L, 5.6, W, [
        "**0,1817:** ứng viên hạng tư tập phát triển, cao nhất tập kiểm tra, không chọn lại",
    ], size=15, color=MUTED)
    mid.message(slide, "Chỉ các biến thể LBR có khoảng tin cậy nằm hẳn bên phải 0", color=BLUE)
    kit.notes(slide, """
(1 phút, Tính) Vòng chọn hệ mốc cho thấy tập phát triển xếp hạng kém: ứng viên hạng tư trên tập phát triển lại cao nhất trên tập kiểm tra, 0,1817, nhưng nhóm không chọn lại, vì chọn lại theo tập kiểm tra chính là tinh chỉnh trên tập kiểm tra.
Từ đó nhóm chọn trên dự đoán ngoài mẫu của 564 bản ghi. Hệ cơ sở được chọn theo cách này: 0,2342 ngoài mẫu, 0,1806 trên tập kiểm tra; hơn hệ mốc +0,0164, nhưng khoảng tin cậy chứa 0 nên nhóm không gọi là tốt hơn. Hình đặt mọi ứng viên khác cạnh hệ cơ sở: bảy hướng thay hoặc tổ hợp mô hình cho hiệu từ −0,0290 đến +0,0002, đều nằm trong nhiễu; chỉ các biến thể LBR ở dưới cùng vượt rõ.""")


def lbr_test(deck: Deck) -> None:
    slide = mid.page(deck, 4, "LBR trên tập kiểm tra: +0,1159, khoảng tin cậy không chứa 0")
    mid.card(slide, L, 1.42, 5.6, 3.55)
    mid.bars(slide, L + 0.1, 1.48, 5.4, 3.45, ["Micro", "Macro"], [
        mid.series("Hệ mốc", [0.1643, 0.1206], 4, [MUTED]),
        mid.series("Hệ cơ sở", [0.1806, 0.1366], 4, [BAR_GRAY]),
        mid.series("LBR chính", [0.2965, 0.2356], 4, [BLUE]),
    ], title="F1 theo sự kiện, 139 bản ghi", legend=True, gap=60, label_size=14)
    mid.fig(slide, GON / "c01_main_differences.png", 6.3, 1.42, 6.53, 3.55,
            "Hình 6.17 · các hiệu chính, KTC 95%")
    mid.stat_cards(slide, [
        ("+0,1159", "LBR chính − cơ sở, KTC [+0,0741; +0,1593]", GREEN),
        ("+0,0990", "cùng hiệu ngoài mẫu: cùng hướng", BLUE),
        ("15 / 2 / 3", "lớp tăng / giảm / đứng ở 0", NAVY),
        ("0,1892 → 0,3120", "19 lớp bối cảnh đô thị Việt Nam", BLUE),
    ], L, 5.12, W, 1.12, value_size=26)
    mid.message(slide, "Hệ thống cuối: hệ cơ sở + LBR; LBR chính là số chính", color=GREEN)
    kit.notes(slide, """
(1 phút, Tính) Tập kiểm tra được mở một lần cho các cấu hình đã khóa. LBR chính đạt F1 theo sự kiện micro 0,2965 và macro 0,2356, so với 0,1806 và 0,1366 của hệ cơ sở, 0,1643 và 0,1206 của hệ mốc. Hiệu micro là +0,1159, khoảng tin cậy [+0,0741; +0,1593] không chứa 0, và cùng hướng với kết quả ngoài mẫu +0,0990. Sự nhất quán giữa hai lần đo độc lập này là bằng chứng chống quá khớp mạnh hơn bất kỳ lượt đo đơn lẻ nào.
Theo lớp, LBR tăng ở 15 trong 20 lớp, mạnh nhất ở các lớp kéo dài bị mở sớm như vacuum_cleaner_fan_hairdryer, cicadas_and_crickets, workshop, đúng như chẩn đoán. Ba lớp đứng ở 0 cho thấy giới hạn: mô hình gốc không sinh hộp đúng lớp thì LBR không sửa được. Trên 19 lớp của bối cảnh đô thị Việt Nam, chỉ là lọc lớp trên DataSED, LBR chính đạt 0,3120 so với 0,1892.""")


def tradeoff(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Đánh đổi: LBR chính khớp biên, không bắt thêm sự kiện")
    mid.fig(slide, SLIDE_FIG / "x06_s0009_systems_slide.png", L, 1.42, 7.0, 2.95,
            "Bản ghi S-0009 · LBR: dự đoán ngoài mẫu")
    mid.card(slide, L, 4.5, 7.0, 2.38)
    mid.bars(slide, L + 0.1, 4.54, 6.8, 2.3, ["F1 sự kiện", "F1 theo đoạn", "Độ phủ"], [
        mid.series(name, values, 4, [color]) for name, values, color in zip(SYSTEMS, [
            [0.1806, 0.7260, 0.5351], [0.2965, 0.5965, 0.5108], [0.2287, 0.7821, 0.8203]],
            SYSTEM_COLORS, strict=True)
    ], legend=True, gap=55, label_size=14)
    x, w = 7.7, 5.13
    mid.stat_cards(slide, [
        ("0,3061 → 0,3512", "PSDS-1, lưới log: cơ sở → LBR chính", GREEN),
        ("0,7452 → 0,6116", "PSDS-2, lưới log: cơ sở → LBR chính", RED),
    ], x, 1.42, w, 2.6, cols=1, value_size=30)
    mid.keylines(slide, x, 4.2, w, [
        "**LBR chính:** biên khớp, bỏ hộp yếu",
        "**LBR ứng dụng:** 668 hộp cho 740 sự kiện, ít bỏ sót",
    ], size=15, colors=[BLUE, GREEN], gap=0.12)
    mid.message(slide, "Biên chặt hơn ≠ nghe thêm", x=x, w=w, color=RED)
    kit.notes(slide, """
(1 phút 15 giây, Tính) LBR có đánh đổi. Biểu đồ dưới, trên tập kiểm tra: LBR chính có F1 theo sự kiện cao nhất, nhưng F1 theo đoạn giảm từ 0,7260 xuống 0,5965 và độ phủ sự kiện còn giảm nhẹ, 0,5351 xuống 0,5108. Bên phải, PSDS-1 tăng còn PSDS-2 giảm. Tức là LBR chính đặt biên khớp hơn và bỏ hộp yếu, chứ không phát hiện thêm sự kiện thật.
LBR ứng dụng đi hướng ngược lại: 668 hộp cho 740 sự kiện chuẩn, độ phủ 0,8203, đổi lại độ chính xác theo giao nhau thấp hơn, 0,7812 so với 0,9706. Hình trên là S-0009: LBR ứng dụng bắt được tiếng chim và sấm, nhưng cũng thêm quạ không có trong nhãn và vẫn sót xe chạy qua.
Một lưu ý về PSDS: chỉ số này phụ thuộc lưới ngưỡng; với lưới ban đầu, 542 hộp của LBR không bao giờ được tính, nên mọi so sánh PSDS dùng chung lưới log.""")


def calibration(deck: Deck) -> None:
    slide = mid.page(deck, 4, "F1 theo sự kiện khoảng 0,30 là cao hay thấp?")
    mid.fig(slide, GON / "c03_calibration.png", L, 1.42, 6.5, 3.7,
            "Hình 6.9 · cạnh mức đồng thuận hai lần gán nhãn (8 cặp)")
    mid.keylines(slide, L, 5.3, 6.5, ["**DESED:** đoạn 10 s, phần lớn tổng hợp → không viết “tương đương”"],
                 size=15, color=MUTED)
    x, w = 7.2, 5.63
    mid.stat_cards(slide, [
        ("51%", "LBR chính so với đồng thuận 0,5785", RED),
        ("98%", "hệ cơ sở theo đoạn 1 s so với 0,7425", GREEN),
    ], x, 1.42, w, 1.6, value_size=34)
    mid.heading(slide, x, 3.2, w, "Mốc DCASE, chỉ để hình dung độ khó", size=17)
    mid.keylines(slide, x, 3.72, w, [
        "**2016, nhiệm vụ 3:** F1 0,015 đến 0,081",
        "**2023, 4A (DESED):** PSDS-1 0,327; có BEATs 0,510",
        "**2023, 4B (MAESTRO):** F1 micro 0,7413",
    ], size=15, color=MUTED, gap=0.1)
    mid.message(slide, "Nhận dạng từng giây gần đồng thuận; định vị biên vẫn là nút thắt", color=BLUE)
    kit.notes(slide, """
(1 phút, Tính) Một con số F1 khoảng 0,30 đứng riêng thì khó đọc, nên nhóm đặt cạnh hai mốc. Mốc thứ nhất là độ đồng thuận giữa hai lần gán nhãn trên 8 cặp bản ghi của chính DataSED: 0,5785 với dung sai 0,2 giây. LBR chính đạt khoảng 51% mức đó; nhưng theo đoạn 1 giây, hệ cơ sở đạt khoảng 98% của 0,7425. Nghĩa là nhận dạng có hay không trong từng giây đã gần mức đồng thuận, còn định vị biên là nút thắt. Đây không phải khẳng định ngang người, vì mẫu chỉ 8 cặp và đo trên các bản ghi khác nhau.
Mốc thứ hai là DCASE: nhiệm vụ 3 năm 2016 trên ghi âm đời thực có F1 từ 0,015 đến 0,081; hệ cơ sở năm 2023 trên DESED có PSDS-1 0,327, hệ dùng BEATs 0,510; trên MAESTRO, F1 micro 0,7413. PSDS của đề tài cùng cỡ các hệ cơ sở DCASE trên DESED, nhưng DESED là đoạn 10 giây, phần lớn tổng hợp, nên nhóm không viết là tương đương.""")


def rq2(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Câu hỏi 2: ràng buộc loại lỗi của bộ sinh, cái giá là bỏ sót")
    mid.fig(slide, GON / "c13_rq2_errors.png", L, 1.42, 6.5, 3.6,
            "Hình 6.10 · lỗi theo cách sinh và hệ SED, tập kiểm tra")
    x, w = 7.2, 5.63
    mid.card(slide, x, 1.42, w, 2.65)
    mid.bars(slide, x + 0.1, 1.46, w - 0.2, 2.57, STORES,
             [mid.series("Bỏ sót", [0.012, 0.013, 0.007, 0.081], 3,
                         [MUTED, BAR_GRAY, BLUE, GREEN])],
             title="Bỏ sót của cách ràng buộc", gap=50, label_size=15)
    mid.keylines(slide, x, 4.25, w, ["**Ràng buộc + phủ:** bỏ sót 0 ở cả bốn hệ"], size=15,
                 color=GREEN)
    mid.stat_cards(slide, [
        ("0", "lỗi của cách theo mẫu, EN và VI", GREEN),
        ("0,005–0,022", "ảo giác nguồn âm, viết tự do", NAVY),
        ("0,259–0,403 → 0", "suy diễn bối cảnh: tự do → ràng buộc", GREEN),
        ("0,126–0,140 → 0", "gọi tên quá cụ thể", GREEN),
    ], L, 5.17, W, 1.08, value_size=24)
    mid.message(slide, "Ứng dụng dùng mô tả theo mẫu: 0 lỗi, không tốn tính toán")
    kit.notes(slide, """
(1 phút, Tính) Câu hỏi 2 so bốn cách sinh trên cùng danh sách sự kiện của bốn hệ SED, trên tập kiểm tra. Ba kết quả. Một, cách theo mẫu cho 0 ở mọi chỉ số, chứng tỏ bộ đo không báo lỗi giả trên mô tả đúng. Hai, viết tự do hiếm khi bịa nguồn âm, chỉ 0,005 đến 0,022, nhưng hay thêm bối cảnh, tỷ lệ 0,259 đến 0,403, và gọi tên quá cụ thể, 0,126 đến 0,140. Hai cách có ràng buộc đưa các lỗi này về 0.
Ba, cái giá của ràng buộc là bỏ sót, tăng khi danh sách dày: 0,081 với LBR ứng dụng, biểu đồ phải. Cách ràng buộc cộng phủ giữ bỏ sót bằng 0 và không kém viết tự do ở chỉ số nào. Vì câu ràng buộc gần như câu theo mẫu (BLEU-4 0,358 so với câu mẫu), ứng dụng dùng luôn mô tả theo mẫu: 0 lỗi và không tốn tính toán.""")


def rq2_ground_truth(deck: Deck) -> None:
    slide = mid.page(deck, 4, "So với nhãn gốc: mô tả vẫn bỏ sót 34–42% lớp có thật")
    mid.fig(slide, GON / "c07_caption_vs_gt.png", L, 1.42, 5.6, 3.65,
            "Hình 6.11 · so với dự đoán (rỗng), nhãn gốc (đặc)")
    mid.fig(slide, GON / "c08_checker_sensitivity.png", 6.3, 1.42, 6.53, 3.65,
            "Hình 6.12 · độ nhạy bộ đo với lỗi chèn vào")
    mid.stat_cards(slide, [
        ("0,342–0,415", "bỏ sót so với nhãn gốc, ba hệ đầu", RED),
        ("0,107", "bỏ sót của LBR ứng dụng (ảo giác 0,178)", GREEN),
        ("17/98", "mệnh đề “độ tin cậy thấp” đúng", NAVY),
        ("62%", "nguồn âm ngoài hệ lớp bị bộ đo bắt", MUTED),
    ], L, 5.2, W, 1.05, value_size=24)
    mid.message(slide, "Trong một hệ, các cách sinh lệch ≤ 0,056; đổi hệ SED lệch 0,16 đến 0,20",
                color=RED)
    kit.notes(slide, """
(1 phút, Tính) "Không ảo giác so với dự đoán" chưa có nghĩa là đúng với âm thanh. Nhóm chấm lại chính các mô tả đã sinh trên tập phát triển, lần này so với nhãn gốc, không gọi lại mô hình ngôn ngữ. Hình trái: chấm rỗng là so với dự đoán, chấm đặc là so với nhãn gốc. Ở hệ mốc, hệ cơ sở và LBR chính, mọi cách sinh bỏ sót 34 đến 42% số lớp có thật. LBR ứng dụng giảm xuống 0,107 nhưng ảo giác so với nhãn gốc lên 0,178, vì nó dự đoán cả lớp sai. Trong cùng một hệ, bốn cách sinh lệch nhau nhiều nhất 0,056; đổi hệ SED lệch 0,16 đến 0,20. Vậy độ đúng của mô tả chủ yếu do SED quyết định.
Nhóm cũng đo chính bộ đo, hình phải: lỗi trong 21 lớp bị bắt gần hết, nhưng nguồn âm ngoài hệ lớp chỉ bắt 62%, nên ảo giác của cách tự do là cận dưới. Nhãn "độ tin cậy thấp" của mô tả theo lớp có mang thông tin: mệnh đề có nhãn này chỉ đúng 17 trên 98 lần, mệnh đề thường đúng 202 trên 228.""")


def rq3(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Câu hỏi 3: kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho độ phủ thấp")
    mid.card(slide, L, 1.42, 6.5, 3.55)
    mid.bars(slide, L + 0.1, 1.48, 6.3, 3.45, STORES, [
        mid.series("Chỉ ngữ nghĩa", [0.526, 0.458, 0.491, 0.630], 3, [BAR_GRAY]),
        mid.series("Kết hợp", [0.415, 0.383, 0.404, 0.670], 3, [BLUE]),
    ], title="nDCG@10, tập kiểm tra", legend=True, gap=60, label_size=14)
    mid.fig(slide, GON / "c14_rq3_queries.png", 7.2, 1.42, 5.63, 3.55,
            "Hình 6.13 · hiệu từng câu truy vấn")
    mid.stat_cards(slide, [
        ("1,000", "độ đúng bộ lọc · kết hợp", GREEN),
        ("0,271–0,493", "độ đúng bộ lọc · chỉ ngữ nghĩa", RED),
        ("0,000", "khẳng định thiếu bằng chứng", GREEN),
        ("95/97", "câu trả lời được · LBR ứng dụng", GREEN),
    ], L, 5.12, W, 1.12, value_size=26)
    mid.message(slide, "LBR chính tăng F1 khoảng 1,6 lần, truy hồi gần như không đổi (0,383 → 0,404)",
                color=RED)
    kit.notes(slide, """
(1 phút 15 giây, Tính) Câu hỏi 3, trên tập kiểm tra với bộ lọc chuẩn, bốn kho dựng từ bốn hệ SED. Với ba kho đầu, chế độ kết hợp thấp hơn chế độ chỉ ngữ nghĩa từ 0,075 đến 0,111, khoảng tin cậy không chứa 0; hình phải cho thấy hiệu âm không do vài câu ngoại lai: ở kho hệ mốc, kết hợp thua 49 câu, thắng 15 câu. Riêng kho LBR ứng dụng thì đảo lại, 0,670 so với 0,630, và trả lời được 95 trên 97 câu.
Nhưng chế độ chỉ ngữ nghĩa không tôn trọng điều kiện: chỉ 0,271 đến 0,493 kết quả của nó thỏa bộ lọc, so với 1,000 của kết hợp. Câu trả lời không bao giờ khẳng định thiếu bằng chứng. Điểm đáng chú ý nhất: LBR chính tăng F1 khoảng 1,6 lần mà truy hồi gần như không đổi. Truy hồi phụ thuộc vào việc sự kiện nào được phát hiện, không vào độ khớp biên.""")


BACKFILL_TITLE = "Vì sao: bộ lọc loại nửa số cặp liên quan; chế độ bổ sung bù lại"


def backfill(deck: Deck, heading: str = BACKFILL_TITLE) -> None:
    """`heading` đổi được cho bộ rút gọn v4, nơi slide này đứng một mình cho Câu hỏi 3."""
    slide = mid.page(deck, 4, heading)
    mid.fig(slide, GON / "c09_retrieval_failures.png", L, 1.42, 6.08, 3.3,
            "Hình 6.14 · 705 cặp liên quan, chế độ kết hợp")
    mid.fig(slide, GON / "c10_backfill_paired.png", 6.75, 1.42, 6.08, 3.3,
            "Hình 6.16 · hiệu nDCG@10 của chế độ bổ sung")
    mid.stat_cards(slide, [
        ("349 / 705", "cặp bị lọc · hệ cơ sở (127 ở LBR ứng dụng)", RED),
        ("32/97", "câu kết hợp rỗng · kho hệ mốc", RED),
        ("+0,041…+0,097", "bổ sung − chỉ ngữ nghĩa, mọi KTC > 0", GREEN),
        ("29–57%", "kết quả bổ sung thỏa bộ lọc", MUTED),
    ], L, 4.87, W, 1.25, value_size=26)
    mid.keylines(slide, L, 6.32, W, ["**Bộ phân tích câu hỏi:** chỉ đổi 4 đến 12 trên 97 câu; lỗi chủ yếu từ SED"],
                 size=15, color=BLUE)
    kit.notes(slide, """
(1 phút, Tính) Vì sao kết hợp thua? Không phải xếp sai, mà trả quá ít kết quả. Hình trái đếm 705 cặp câu truy vấn và bản ghi liên quan: ở kho hệ cơ sở, 349 cặp bị bộ lọc loại vì SED không dự đoán đủ lớp và quan hệ trong câu truy vấn; ở kho LBR ứng dụng còn 127, đúng như dự đoán từ độ phủ cao hơn. Ở kho hệ mốc, 32 trên 97 câu có danh sách kết hợp rỗng. Bộ phân tích câu hỏi chỉ đổi kết quả ở 4 đến 12 câu, nhỏ hơn nhiều phần do SED.
Từ đó nhóm thêm chế độ bổ sung: giữ danh sách kết hợp, lấp chỗ trống bằng kết quả gần nghĩa. Định nghĩa được ghi trước, không có tham số. Hình phải: cao hơn chỉ ngữ nghĩa +0,041 đến +0,097 và cao hơn kết hợp +0,057 đến +0,160 ở cả bốn kho, mọi khoảng tin cậy dương. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên giao diện tách riêng phần gần khớp và câu trả lời chỉ khẳng định trên phần thỏa bộ lọc.""")


def thesis(deck: Deck) -> None:
    slide = mid.page(deck, 4, "Luận điểm: mô tả và truy hồi đi theo độ phủ, không theo F1")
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
    mid.message(slide, "Hướng có tác dụng: tăng độ phủ, ở SED (LBR ứng dụng) hoặc ở truy hồi (bổ sung)",
                color=GREEN)
    kit.notes(slide, """
(1 phút, Tính) Các kết quả ghép thành một luận điểm. Bốn biểu đồ cho ba hệ, trên tập kiểm tra. Biểu đồ đầu là F1 theo sự kiện: LBR chính cao nhất. Nhưng ba biểu đồ nền xanh, độ phủ sự kiện, nDCG@10 của truy hồi kết hợp và số câu trả lời được trên 97, đều xếp cùng thứ tự: LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở.
Lý do ở hàng dưới: bộ sinh có ràng buộc và bộ lọc cứng chỉ làm việc trên sự kiện đã lưu. Cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Điều này giải thích kết quả thoạt nhìn trái chiều: chỉ số chính tăng mà truy hồi không tăng. Hướng cải tiến có tác dụng là tăng độ phủ, ở SED hoặc ở bước truy hồi.""")


SLIDES = [classifier, rq1, resolution, selection, lbr_test, tradeoff, calibration, rq2,
          rq2_ground_truth, rq3, backfill, thesis]

__all__ = ["CLASSIFIER", "SLIDES"]

# Kịch bản báo cáo tiến độ cho GVHD

> Sinh tự động bởi `scripts.build_progress_slides` từ `report/slide_tien_do_gvhd_v3.pptx`; sửa nội dung trong mã dựng, không sửa tay tệp này.

## Slide 1

Mở đầu (30 giây, Phát). Chào thầy. Lần giữa kỳ nhóm đã báo cáo hệ thống và các kết quả ban đầu, nên lần này nhóm chỉ trình bày những gì mới từ sau giữa kỳ: cách chọn hệ thống mới, chẩn đoán lỗi và bước LBR, phát hiện về độ phủ sự kiện, các thay đổi ở mô tả, truy hồi, ứng dụng và báo cáo. Cuối buổi nhóm xin ý kiến thầy về vài điểm trước khi bảo vệ. Khoảng 15 phút.

## Slide 2. Nội dung và kết quả chính

(45 giây, Phát) Buổi báo cáo gồm năm phần như bên trái. Bốn số bên phải là các thay đổi chính so với giữa kỳ, đều trên tập kiểm tra: F1 theo sự kiện micro từ 0,164 lên 0,297 nhờ LBR chính; cấu hình LBR ứng dụng có độ phủ sự kiện 0,8203; truy hồi kết hợp từ 0,415 lên 0,670; số câu trả lời được từ 65 lên 95 trên 97 câu.
Điều mới quan trọng nhất không phải là một con số mà là luận điểm: mô tả và truy hồi đi theo độ phủ sự kiện, không theo F1. Nhóm sẽ giải thích ở phần 3.

## Slide 3. Giữa kỳ: ba vấn đề còn lại

(1 phút, Phát) Đây là chỗ giữa kỳ dừng lại, gói trong ba vấn đề. Thứ nhất, hệ khóa lúc đó (từ báo cáo cuối gọi là hệ mốc) có F1 theo sự kiện micro 0,164 trên tập kiểm tra, macro 0,121. Thứ hai, nó bỏ sót nhiều: chỉ dự đoán 295 sự kiện cho 740 sự kiện chuẩn. Thứ ba, truy hồi kết hợp (lọc rồi xếp theo ngữ nghĩa) đạt nDCG@10 0,415, còn thấp hơn chỉ ngữ nghĩa 0,526.
Hai điều nữa: thêm DataSEC không giúp SED (hiệu −0,003, khoảng tin cậy chứa 0); và chọn hệ trên tập phát triển rất nhiễu, tương quan hạng giữa tập phát triển và tập kiểm tra chỉ 0,62.
Hàng dưới là bảng đổi tên: thầy sẽ thấy tên mới trong báo cáo cuối, f2 nay là hệ mốc, B0 là hệ cơ sở, V2 và V3 là hai cấu hình LBR.

## Slide 4. Tám tuần sau giữa kỳ

(1 phút, Phát) Tám tuần qua chia thành bảy chặng. Tháng 10 là giai đoạn O: tối ưu SED và đổi cách chọn hệ thống sang dự đoán ngoài mẫu; hệ cơ sở được khóa ngày 14/10, micro 0,1806 trên tập kiểm tra. Đầu tháng 11 nhóm thử thêm bốn hướng tăng phát hiện, không hướng nào vượt. Ngày 9 và 10/11 nhóm chẩn đoán lỗi và làm LBR, đây là cải thiện lớn nhất (0,2965). Phần còn lại là tra văn liệu, rà soát độc lập, cải thiện truy hồi và mô tả, và viết lại báo cáo thành bản gọn 134 trang.
Hình dưới là dòng thời gian các lần chạy. 218 lần chạy đều được lưu kèm manifest. Mọi lượt chạm tập kiểm tra đều được ghi sổ: 42 lượt cho SED, và mỗi cấu hình đã khóa chỉ được đo một lần.

## Slide 5. Chọn hệ trên 564 bản ghi ngoài mẫu

(1 phút 15 giây, Phát) Thay đổi phương pháp quan trọng đầu tiên là cách chọn hệ thống. Giữa kỳ nhóm chọn trên tập phát triển 134 bản ghi; sau đó thấy cách này quá nhiễu, ba ứng viên qua vòng sàng lọc đều thua khi đo lại trên dữ liệu lớn hơn, và ngưỡng riêng từng lớp giảm 39–48% khi sang tập kiểm tra.
Nên nhóm gộp tập huấn luyện và phát triển thành 564 bản ghi, chia 5 phần; mỗi bản ghi được dự đoán bởi mô hình chưa học nó, như lưới bên trái. Mọi ứng viên được so trên cùng các dự đoán ngoài mẫu này bằng bootstrap ghép cặp.
Hình phải là Hình 6.5 của báo cáo: bảy hướng huấn luyện thêm (Frame-MobileNet có transformer, BEATs, chưng cất, tăng cường...) cho hiệu từ −0,0290 đến +0,0002, đều nằm trong nhiễu. Chỉ LBR chính vượt rõ, +0,0990 với khoảng tin cậy [+0,0761; +0,1200]. Hệ cơ sở đạt 0,2342 ngoài mẫu và 0,1806 trên tập kiểm tra; hơn hệ mốc +0,0164 nhưng khoảng tin cậy [−0,0128; +0,0495] chứa 0, nên nhóm không gọi là tốt hơn.

## Slide 6. Năm thế hệ SED: mỗi bước sửa một nguyên nhân

(1 phút, Phát) SED đi qua năm thế hệ, mỗi thế hệ sửa một nguyên nhân đã đo. SED v1 dùng CNN14, nhưng mạng này nén trục thời gian 64 lần, mỗi quyết định ứng với khoảng 0,64 giây. SED v2 chỉ nén 8 lần, thêm BiGRU và tăng cường dữ liệu. Sau đó nhóm thử hai bộ mã hóa tiền huấn luyện theo khung, BEATs và Frame-MobileNet; Frame-MobileNet thắng và trở thành bộ mã hóa của hệ mốc.
Sau giữa kỳ: hệ cơ sở dùng năm mô hình theo năm phần dữ liệu, suy luận cửa sổ chồng nhau, chọn trên dự đoán ngoài mẫu. Bốn hướng thử thêm ở hàng dưới (giai đoạn P) đều không vượt hệ cơ sở. Bước tăng lớn nhất đến từ LBR, là bước hậu xử lý, không phải mô hình mới.

## Slide 7. Chẩn đoán: nghe thấy, mất ở bước ghép

(1 phút 15 giây, Phát) Trước khi thử thêm mô hình, nhóm đếm lại lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu, không dùng tập kiểm tra. Hệ chỉ khớp đúng 592 trong 3.294 sự kiện chuẩn; 2.702 sự kiện bị bỏ sót. Trong đó 1.477 sự kiện không có hộp dự đoán cùng lớp nào.
Điểm quan trọng: 789 trong 1.477 sự kiện đó, tức 53%, mô hình vẫn cho xác suất từ 0,9 trở lên. Mô hình đã nghe thấy, chỉ là bước biến xác suất thành hộp làm mất. Thêm 872 sự kiện có hộp nhưng lệch biên, 656 ở biên đầu. Hình phải cho thấy lệch có hướng: lớp dài như tàu hỏa, máy bay phản lực bị mở sớm khoảng 1,5 giây.
Nếu sửa biên trong khoảng 1 giây bằng chính nhãn, F1 lên 0,4641 so với 0,2342. Đây là trần để biết có đáng làm không; từ đó nhóm làm LBR, sửa ở hậu xử lý mà không huấn luyện lại SED.

## Slide 8. LBR: dời biên, rồi chấm lại từng hộp

(1 phút 15 giây, Tính) LBR là bước hậu xử lý, không đụng vào mô hình SED. Hình trái là minh họa dựng tay. Nó gồm hai mô hình cây tăng cường gradient nhỏ. Bộ tinh chỉnh nhận đặc trưng của từng hộp (điểm, độ dài, lớp, đường xác suất quanh biên) và dự đoán nên dời thời điểm bắt đầu và kết thúc bao nhiêu, như hộp xám mở sớm được dời về đúng nhãn. Bộ chấm lại ước lượng xác suất hộp đó đúng; hộp được giữ nếu vượt ngưỡng.
Cả hai được học bằng học chéo lồng nhau trên 564 bản ghi ngoài mẫu, nên không có rò rỉ nhãn. Cấu hình được ghi trước rồi mới đo tập kiểm tra.
Từ cùng bộ học, nhóm có hai cấu hình ngưỡng: LBR chính chọn ngưỡng cho F1 cao nhất, là kết quả chính; LBR ứng dụng chọn ngưỡng cho độ phủ cao nhất với độ chính xác theo giao nhau ít nhất 0,6, dùng trong ứng dụng.

## Slide 9. LBR trên tập kiểm tra: +0,1159

(1 phút 15 giây, Tính) Tập kiểm tra được mở một lần cho các cấu hình đã khóa. LBR chính: micro tăng từ 0,1806 lên 0,2965, macro từ 0,1366 lên 0,2356; hiệu micro +0,1159 với khoảng tin cậy [+0,0741; +0,1593], không chứa 0. Đây là cải thiện lớn nhất của đề tài.
Hai bằng chứng chống quá khớp: hiệu trên tập kiểm tra cùng hướng với hiệu ngoài mẫu +0,0990; và theo lớp, LBR tăng ở 15 trong 20 lớp, mạnh nhất ở lớp kéo dài bị mở sớm, đúng như chẩn đoán. Ba lớp đứng ở 0: mô hình gốc không sinh hộp đúng lớp thì LBR không sửa được.
Trên 19 lớp của bối cảnh đô thị Việt Nam (chỉ là lọc lớp trên DataSED), LBR chính đạt 0,3120 so với 0,1892.

## Slide 10. Đánh đổi: biên chặt ≠ nghe thêm

(1 phút 15 giây, Tính) Đây là đánh đổi mà giữa kỳ chưa thấy được vì chưa đo độ phủ sự kiện, tức tỷ lệ sự kiện thật được phát hiện mà không đòi biên khớp chặt.
Hình là một bản ghi thật của tập phát triển, S-0009 (LBR là dự đoán ngoài mẫu). Nhãn gốc có tiếng chim suốt bản ghi, sấm, máy bay và xe chạy qua. Hệ mốc và LBR chính chỉ bắt được vài sự kiện; LBR ứng dụng bắt được tiếng chim và sấm nhưng cũng thêm quạ không có trong nhãn và vẫn bỏ sót xe chạy qua.
Số dưới là trên tập kiểm tra: độ phủ của LBR chính còn giảm nhẹ, từ 0,5351 xuống 0,5108, dù F1 tăng; F1 theo đoạn cũng giảm từ 0,7260 xuống 0,5965, PSDS-2 giảm. Nghĩa là nó đặt biên khớp hơn và bỏ các hộp yếu, chứ không phát hiện thêm sự kiện thật. LBR ứng dụng đi hướng ngược lại: 668 hộp cho 740 sự kiện chuẩn, độ phủ 0,8203, đổi lại độ chính xác theo giao nhau thấp hơn (0,7812 so với 0,9706).

## Slide 11. F1 khoảng 0,30 là cao hay thấp?

(1 phút, Tính) Một con số F1 khoảng 0,30 đứng riêng thì khó đọc, nên nhóm đặt cạnh hai mốc. Mốc thứ nhất là độ đồng thuận giữa hai lần gán nhãn trên 8 cặp bản ghi giống hệt của chính DataSED: 0,5785 với dung sai 0,2 giây. LBR chính đạt khoảng 51% mức đó; nhưng theo đoạn 1 giây, hệ cơ sở đạt khoảng 98% của 0,7425. Nghĩa là nhận dạng có hay không trong từng giây đã gần mức đồng thuận, còn định vị biên là nút thắt. Đây không phải khẳng định ngang người, vì mẫu chỉ 8 cặp.
Mốc thứ hai là DCASE: DCASE 2016 nhiệm vụ 3 trên ghi âm đời thực có F1 từ 0,015 đến 0,081; hệ cơ sở DCASE 2023 trên DESED có PSDS-1 0,327. DESED là đoạn 10 giây, phần lớn tổng hợp, nên nhóm không viết là tương đương.

## Slide 12. Độ phủ quyết định mô tả và truy hồi

(1 phút 15 giây, Tính) Từ đây nhóm rút ra luận điểm của báo cáo cuối. Bốn biểu đồ cho ba hệ, trên tập kiểm tra. Biểu đồ đầu là F1 theo sự kiện: LBR chính cao nhất. Nhưng ba biểu đồ nền xanh, độ phủ sự kiện, nDCG@10 của truy hồi kết hợp và số câu trả lời được trên 97, đều xếp theo cùng thứ tự: LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở. LBR chính tăng F1 khoảng 1,6 lần mà truy hồi gần như không đổi.
Lý do ở hàng dưới: bộ sinh có ràng buộc và bộ lọc cứng đều chỉ làm việc trên sự kiện đã lưu. Cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Vậy nên hướng cải tiến có tác dụng là tăng độ phủ, ở SED hoặc ở bước truy hồi, không chỉ tăng F1.

## Slide 13. Mô tả: không bịa, vẫn bỏ sót

(1 phút 15 giây, Tính) Với mô tả, giữa kỳ nhóm mới so với danh sách sự kiện dự đoán; ở mức đó bộ sinh có ràng buộc không bịa, và suy diễn bối cảnh của cách viết tự do (0,259 đến 0,403) về 0.
Điểm mới là so thêm với nhãn gốc, trên tập phát triển; hình trái là Hình 6.11, chấm rỗng là so với dự đoán, chấm đặc là so với nhãn gốc. Ở hệ mốc, hệ cơ sở và LBR chính, mô tả theo mẫu bỏ sót 34 đến 42% số lớp có thật (0,342 đến 0,415); LBR ứng dụng giảm xuống 0,107, nhưng ảo giác so với nhãn gốc lên 0,178 vì nó dự đoán cả lớp sai. Lỗi còn lại của mô tả chủ yếu đến từ SED.
Ngoài ra nhóm thêm mô tả theo lớp, ngắn hơn nhiều (400 xuống 119 ký tự) và có nhãn độ tin cậy thấp; mệnh đề "độ tin cậy thấp" chỉ đúng 17/98, mệnh đề thường đúng 202/228, nên nhãn này mang thông tin thật. Bộ đo cũng được đo lại: khớp người đọc (0,896 / 0,936), nhưng chỉ bắt 62% nguồn âm ngoài hệ lớp, nên ảo giác của cách viết tự do là cận dưới.

## Slide 14. Truy hồi: lọc cứng bị chặn bởi độ phủ

(1 phút 15 giây, Tính) Ở truy hồi, câu hỏi gốc là truy hồi kết hợp (lọc cứng rồi xếp theo ngữ nghĩa) có tốt hơn từng thành phần không. Biểu đồ trái: không, ở ba kho có độ phủ thấp; kết hợp thấp hơn chỉ ngữ nghĩa từ 0,075 đến 0,111. Riêng kho LBR ứng dụng thì đảo lại, 0,670 so với 0,630.
Vì sao? Không phải xếp sai, mà trả quá ít kết quả. Hình phải đếm 705 cặp câu truy vấn và bản ghi liên quan: ở kho hệ cơ sở, 349 cặp bị bộ lọc loại vì SED không dự đoán đủ lớp; ở kho LBR ứng dụng còn 127. Ở kho hệ mốc, 32/97 câu có danh sách kết hợp rỗng. Bộ phân tích câu hỏi chỉ đổi kết quả ở 4 đến 12 trên 97 câu, nhỏ hơn nhiều phần do SED.

## Slide 15. Chế độ bổ sung: lọc trước, bù gần nghĩa

(1 phút, Tính) Từ phân tích đó, nhóm thêm chế độ bổ sung, minh họa bên trái: giữ danh sách kết hợp ở đầu, rồi lấp chỗ trống bằng kết quả gần nghĩa. Định nghĩa được ghi trước, không có tham số, kiểm trên tập phát triển rồi đo kiểm tra một lần.
Hình phải: chế độ bổ sung cao hơn chỉ ngữ nghĩa +0,041 đến +0,097 và cao hơn kết hợp +0,057 đến +0,160 ở cả bốn kho, mọi khoảng tin cậy dương. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên câu trả lời chỉ khẳng định trên phần thỏa bộ lọc, và giao diện tách riêng phần gần khớp.

## Slide 16. Ứng dụng web: thiết kế lại, chạy trên CPU

(1 phút, Tính) Ứng dụng được thiết kế lại đầu tháng 12. Màn hình chính bên trái: dòng thời gian có sóng âm và các làn gom theo năm họ lớp, mô tả mỗi câu một dòng, và bảng sự kiện. Bên phải là câu trả lời: có chip thời gian, bấm là nghe đúng đoạn đó; kết quả gần nghĩa để riêng. Người dùng sửa được bộ lọc trước khi tìm.
Ứng dụng phục vụ LBR ứng dụng vì cần ít bỏ sót. Trên CPU, trung vị 3,89 giây cho một lần tải lên và phân tích (p95 11,96 giây), truy vấn kết hợp 0,22 giây. Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: 691 trên 692 sự kiện khớp trên GPU. Mức khớp trên CPU chưa đo.

## Slide 17. Báo cáo: bản gọn là bản chính

(1 phút, Phát) Về báo cáo: nhóm làm bản gọn và dùng nó làm bản chính, 134 trang, với 14 biểu đồ mới vẽ từ kết quả đã khóa. Hai hình trên là Hình 1.1 tổng quan hệ thống, vẽ lại kiểu bài báo, và Hình 4.2 chuỗi phép tính mới thêm.
Thay đổi chính: luận điểm viết lại quanh độ phủ sự kiện (mục 2.2.3), có bảng nối câu hỏi, chỉ số và bảng kết quả (mục 4.8); thuật ngữ Việt hóa và thống nhất, mỗi khái niệm một tên; văn liệu được tra lại nên các đóng góp 2 và 3 được trình bày là áp dụng và mở rộng (ECHO, TAC), không còn khẳng định "lần đầu".
Nhóm cũng nối đề tài với QCVN 26:2025/BNNMT về tiếng ồn, nhưng chỉ ở mức công cụ sàng lọc nguồn âm, không đo mức âm. Về minh bạch: sổ test 42 lượt SED, hạn chế gộp vào Chương 7, khai báo dùng AI ở Phụ lục D.

## Slide 18. Giữa kỳ → hiện tại

(1 phút, Phát) Bốn biểu đồ tóm lại giữa kỳ so với hiện tại, đều trên tập kiểm tra. F1 theo sự kiện micro gần gấp đôi, 0,164 lên 0,297 với LBR chính (macro 0,121 lên 0,236). Số sự kiện dự đoán trên 740 tăng từ 295 lên 668 với LBR ứng dụng; truy hồi kết hợp từ 0,415 lên 0,670 và số câu trả lời được từ 65 lên 95 trên 97, cũng với LBR ứng dụng. Hai điều nhóm cũng phải nói: PSDS-2 giảm khi thêm LBR (0,745 xuống 0,612), và kết quả về DataSEC giữ nguyên là âm tính.
Hàng dưới là mức đạt bảy mục tiêu: bốn đạt (dữ liệu, phân loại 22 lớp với macro-F1 0,8466, mô tả, và đo chuyển giao DataSEC với kết quả âm tính), hai một phần (SED mới khoảng 51% mức đồng thuận giữa hai lần gán nhãn; truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho), và ứng dụng đạt nhưng có giới hạn: chạy CPU, chưa thử với người dùng thật.

## Slide 19. Giới hạn · Việc còn lại · Xin ý kiến

(1 phút, Phát) Cuối cùng là các giới hạn nhóm sẽ nói thẳng trước hội đồng. LBR có đánh đổi: F1 theo đoạn 0,726 xuống 0,597, PSDS-2 0,745 xuống 0,612. Hệ cơ sở hơn hệ mốc chưa có ý nghĩa thống kê: +0,016, khoảng tin cậy [−0,013; +0,050]. Tập kiểm tra chỉ 139 bản ghi nên khoảng tin cậy rộng, và LBR chưa kiểm trên bộ dữ liệu khác. Chưa thử trên bản ghi thu tại Việt Nam; tập 19 lớp chỉ là lọc lớp trên DataSED. Hai bộ phận đo cũng có lỗi riêng: bộ đo ảo giác chỉ bắt 62% nguồn âm ngoài hệ lớp, bộ phân tích câu hỏi đúng hoàn toàn 0,855.
Phần nhóm còn tự làm là hoàn thiện hồ sơ: nhật ký tuần 5–7 và 9, nơi, ngày, chữ ký ở Lời cảm ơn, sửa khai báo AI theo đúng thực tế. Nhóm không huấn luyện lại và không mở thêm tập kiểm tra.
Nhóm xin ý kiến thầy ba điểm. Một, trước hội đồng nhóm định nêu LBR chính là kết quả chính và LBR ứng dụng là cấu hình cho ứng dụng: thầy thấy cách trình bày này đã ổn chưa? Hai, mức chi tiết của phần khai báo dùng AI ở Phụ lục D. Ba, thời lượng trình bày và số slide cho buổi bảo vệ. Em xin cảm ơn thầy.

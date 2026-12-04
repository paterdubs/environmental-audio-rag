# Kịch bản báo cáo tiến độ cho GVHD

> Sinh tự động bởi `scripts.build_progress_slides` từ `report/slide_tien_do_gvhd_v2.pptx`; sửa nội dung trong mã dựng, không sửa tay tệp này.

## Slide 1

Mở đầu (30 giây, Phát). Chào thầy. Lần giữa kỳ nhóm đã báo cáo hệ thống và các kết quả ban đầu, nên lần này nhóm chỉ trình bày những gì mới từ sau giữa kỳ: cách chọn hệ thống mới, bước LBR, phát hiện về độ phủ sự kiện, các thay đổi ở mô tả, truy hồi, ứng dụng và báo cáo. Cuối buổi nhóm xin ý kiến thầy về vài điểm trước khi bảo vệ. Khoảng 12 phút.

## Slide 2. Giữa kỳ: ba vấn đề

(1 phút, Phát) Đây là chỗ giữa kỳ dừng lại, gói trong ba vấn đề. Thứ nhất, hệ khóa lúc đó (từ báo cáo cuối gọi là hệ mốc) có F1 theo sự kiện micro 0,164 trên tập kiểm tra, macro 0,121. Thứ hai, nó bỏ sót nhiều: chỉ dự đoán 295 sự kiện cho 740 sự kiện chuẩn. Thứ ba, truy hồi kết hợp (lọc rồi xếp theo ngữ nghĩa) đạt nDCG@10 0,415, còn thấp hơn chỉ ngữ nghĩa 0,526. Ngoài ra, thêm DataSEC không giúp SED: hiệu −0,003, khoảng tin cậy chứa 0.
Hàng dưới là bảng đổi tên: thầy sẽ thấy tên mới trong báo cáo cuối, f2 nay là hệ mốc, B0 là hệ cơ sở, V2 và V3 là hai cấu hình LBR.

## Slide 3. Tám tuần sau giữa kỳ

(1 phút, Phát) Tám tuần qua chia thành bảy chặng. Tháng 10 là giai đoạn O: tối ưu SED và đổi cách chọn hệ thống sang dự đoán ngoài mẫu; hệ cơ sở được khóa ngày 14/10, micro 0,1806 trên tập kiểm tra. Đầu tháng 11 nhóm thử thêm bốn hướng tăng phát hiện, không hướng nào vượt. Ngày 9 và 10/11 nhóm chẩn đoán lỗi và làm LBR, đây là cải thiện lớn nhất (0,2965). Phần còn lại là tra văn liệu, rà soát độc lập, cải thiện truy hồi và mô tả, và viết lại báo cáo thành bản gọn 134 trang.
Hàng dưới: 218 lần chạy đều được lưu kèm manifest. Mọi lượt chạm tập kiểm tra đều được ghi sổ: 42 lượt cho SED, và mỗi cấu hình đã khóa chỉ được đo một lần.

## Slide 4. Chọn trên 564 bản ghi ngoài mẫu

(1 phút 15 giây, Phát) Thay đổi phương pháp quan trọng đầu tiên là cách chọn hệ thống. Giữa kỳ nhóm chọn trên tập phát triển 134 bản ghi; sau đó thấy cách này quá nhiễu, ba ứng viên qua vòng sàng lọc đều thua khi đo lại trên dữ liệu lớn hơn, và ngưỡng riêng từng lớp giảm 39–48% khi sang tập kiểm tra.
Nên nhóm gộp tập huấn luyện và phát triển thành 564 bản ghi, chia 5 phần; mỗi bản ghi được dự đoán bởi mô hình chưa học nó, như lưới bên trái. Mọi ứng viên được so trên cùng các dự đoán ngoài mẫu này bằng bootstrap ghép cặp.
Bên phải: bảy hướng huấn luyện thêm (Frame-MobileNet có transformer, BEATs, chưng cất, tăng cường...) cho hiệu từ −0,0290 đến +0,0002, đều nằm trong nhiễu. Chỉ LBR chính vượt rõ, +0,0990 với khoảng tin cậy [+0,0761; +0,1200]. Hệ cơ sở đạt 0,2342 ngoài mẫu và 0,1806 trên tập kiểm tra; hơn hệ mốc +0,0164 nhưng khoảng tin cậy [−0,0128; +0,0495] chứa 0, nên nhóm không gọi là tốt hơn.

## Slide 5. Chẩn đoán: nghe thấy, mất ở hậu xử lý

(1 phút 15 giây, Phát) Trước khi thử thêm mô hình, nhóm đếm lại lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu. Hệ chỉ khớp đúng 592 trong 3.294 sự kiện chuẩn; 2.702 sự kiện bị bỏ sót. Trong đó 1.477 sự kiện không có hộp dự đoán cùng lớp nào.
Điểm quan trọng là thanh xanh: 789 trong 1.477 sự kiện đó, mô hình vẫn cho xác suất từ 0,9 trở lên. Tức là mô hình đã nghe thấy, chỉ là bước biến xác suất thành hộp làm mất. Lỗi biên cũng có hướng: lớp dài như tàu hỏa, máy bay phản lực bị mở sớm khoảng 1,5 giây.
Nếu sửa biên trong khoảng 1 giây bằng chính nhãn, F1 lên 0,4641 so với 0,2342. Đây là trần để biết có đáng làm không; từ đó nhóm làm LBR, sửa ở hậu xử lý mà không huấn luyện lại SED.

## Slide 6. LBR: sửa biên + chấm lại

(1 phút 15 giây, Tính) LBR là bước hậu xử lý, không đụng vào mô hình SED. Nó gồm hai mô hình cây tăng cường gradient nhỏ. Bộ tinh chỉnh dự đoán nên dời thời điểm bắt đầu và kết thúc của mỗi hộp bao nhiêu. Bộ chấm lại ước lượng xác suất hộp đó đúng; hộp được giữ nếu vượt ngưỡng.
Cả hai được học bằng học chéo lồng nhau trên 564 bản ghi ngoài mẫu, nên không có rò rỉ nhãn. Cấu hình được ghi trước rồi mới đo tập kiểm tra.
Trên tập kiểm tra, micro tăng từ 0,1806 lên 0,2965, macro từ 0,1366 lên 0,2356; hiệu micro +0,1159 với khoảng tin cậy [+0,0741; +0,1593], không chứa 0. Đây là cải thiện lớn nhất của đề tài.
Từ cùng bộ học, nhóm có hai cấu hình ngưỡng: LBR chính chọn ngưỡng cho F1 cao nhất, là kết quả chính; LBR ứng dụng chọn ngưỡng cho độ phủ cao nhất với độ chính xác theo giao nhau ít nhất 0,6, dùng trong ứng dụng.

## Slide 7. Đánh đổi: biên chặt ≠ nghe thêm

(1 phút 15 giây, Tính) Đây là đánh đổi mà giữa kỳ chưa thấy được vì chưa đo độ phủ sự kiện, tức tỷ lệ sự kiện thật được phát hiện mà không đòi biên khớp chặt.
Hình là một bản ghi thật của tập phát triển, S-0009 (LBR là dự đoán ngoài mẫu). Nhãn gốc có tiếng chim suốt bản ghi, sấm, máy bay và xe chạy qua. Hệ mốc và LBR chính chỉ bắt được vài sự kiện; LBR ứng dụng bắt được tiếng chim và sấm nhưng cũng thêm quạ không có trong nhãn và vẫn bỏ sót xe chạy qua.
Ba số dưới là độ phủ trên tập kiểm tra: LBR chính còn giảm nhẹ, từ 0,5351 xuống 0,5108, dù F1 tăng; F1 theo đoạn và PSDS-2 cũng giảm. Nghĩa là nó đặt biên khớp hơn và bỏ các hộp yếu, chứ không phát hiện thêm sự kiện thật. LBR ứng dụng đi hướng ngược lại: 668 hộp cho 740 sự kiện chuẩn, độ phủ 0,8203, đổi lại độ chính xác theo giao nhau thấp hơn (0,7812 so với 0,9706).

## Slide 8. Độ phủ quyết định mô tả và truy hồi

(1 phút 15 giây, Tính) Từ đây nhóm rút ra luận điểm của báo cáo cuối. Bốn biểu đồ cho ba hệ, trên tập kiểm tra. Biểu đồ đầu là F1 theo sự kiện: LBR chính cao nhất. Nhưng ba biểu đồ nền xanh, độ phủ sự kiện, nDCG@10 của truy hồi kết hợp và số câu trả lời được trên 97, đều xếp theo cùng thứ tự: LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở.
Lý do nằm ở hàng dưới: bộ sinh có ràng buộc và bộ lọc cứng đều chỉ làm việc trên sự kiện đã lưu. Cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Vậy nên hướng cải tiến có tác dụng là tăng độ phủ, ở SED hoặc ở bước truy hồi, không chỉ tăng F1.

## Slide 9. Mô tả: không bịa, vẫn bỏ sót

(1 phút 15 giây, Tính) Với mô tả, giữa kỳ nhóm mới so với danh sách sự kiện dự đoán; ở mức đó bộ sinh có ràng buộc không bịa, và suy diễn bối cảnh của cách viết tự do (0,259 đến 0,403) về 0.
Điểm mới là so thêm với nhãn gốc, trên tập phát triển. Biểu đồ phải: ở hệ mốc, hệ cơ sở và LBR chính, mô tả theo mẫu bỏ sót 34 đến 42% số lớp có thật; LBR ứng dụng giảm xuống 0,107, nhưng ảo giác so với nhãn gốc lên 0,178 vì nó dự đoán cả lớp sai. Lỗi còn lại của mô tả chủ yếu đến từ SED.
Ngoài ra nhóm thêm mô tả theo lớp, ngắn hơn nhiều (400 xuống 119 ký tự) và có nhãn độ tin cậy thấp; mệnh đề "độ tin cậy thấp" chỉ đúng 17/98, mệnh đề thường đúng 202/228, nên nhãn này mang thông tin thật. Bộ đo cũng được đo lại: khớp người đọc (0,896 / 0,936), nhưng chỉ bắt 62% nguồn âm ngoài hệ lớp, nên ảo giác của cách viết tự do là cận dưới.

## Slide 10. Truy hồi: lọc cứng → bổ sung

(1 phút 15 giây, Tính) Ở truy hồi, câu hỏi gốc là truy hồi kết hợp (lọc cứng rồi xếp theo ngữ nghĩa) có tốt hơn từng thành phần không. Biểu đồ trái: không, ở ba kho có độ phủ thấp; kết hợp thấp hơn chỉ ngữ nghĩa từ 0,075 đến 0,111. Riêng kho LBR ứng dụng thì đảo lại, 0,670 so với 0,630.
Lý do: ở kho hệ cơ sở, 349 trên 705 cặp liên quan bị bộ lọc loại vì SED không dự đoán đủ lớp; ở kho LBR ứng dụng còn 127.
Cải tiến sau giữa kỳ là chế độ bổ sung, hàng dưới: giữ kết quả thỏa bộ lọc ở đầu danh sách, rồi bù cho đủ bằng kết quả gần nghĩa. Nó cao hơn chỉ ngữ nghĩa +0,041 đến +0,097 ở cả bốn kho, mọi khoảng tin cậy không chứa 0. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên câu trả lời chỉ khẳng định trên phần thỏa bộ lọc, giao diện tách hai phần này.

## Slide 11. Ứng dụng web: chạy trên CPU

(1 phút, Tính) Ứng dụng được thiết kế lại đầu tháng 12. Màn hình chính: dòng thời gian có sóng âm và các làn gom theo năm họ lớp, mô tả mỗi câu một dòng, và bảng sự kiện. Câu trả lời có chip thời gian, bấm là nghe đúng đoạn đó; kết quả gần nghĩa để riêng. Người dùng sửa được bộ lọc trước khi tìm.
Ứng dụng phục vụ LBR ứng dụng vì cần ít bỏ sót. Trên CPU, trung vị 3,89 giây cho một lần tải lên và phân tích (p95 11,96 giây), truy vấn kết hợp 0,22 giây. Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: 691 trên 692 sự kiện khớp trên GPU. Mức khớp trên CPU chưa đo.

## Slide 12. Báo cáo: bản gọn là bản chính

(1 phút, Phát) Về báo cáo: nhóm làm bản gọn và dùng nó làm bản chính, 134 trang, với 14 biểu đồ mới vẽ từ kết quả đã khóa. Hình bên trái là Hình 1.1 tổng quan hệ thống, vẽ lại kiểu bài báo; nhóm cũng thêm Hình 4.2 chuỗi phép tính.
Thay đổi chính: luận điểm viết lại quanh độ phủ sự kiện (mục 2.2.3), có bảng nối câu hỏi, chỉ số và bảng kết quả (mục 4.8); thuật ngữ Việt hóa và thống nhất, mỗi khái niệm một tên; văn liệu được tra lại nên các đóng góp 2 và 3 được trình bày là áp dụng và mở rộng (ECHO, TAC), không còn khẳng định "lần đầu".
Nhóm cũng nối đề tài với QCVN 26:2025/BNNMT về tiếng ồn, nhưng chỉ ở mức công cụ sàng lọc nguồn âm, không đo mức âm. Về minh bạch: sổ test 42 lượt SED, hạn chế gộp vào Chương 7, khai báo dùng AI ở Phụ lục D.

## Slide 13. Giữa kỳ → hiện tại

(1 phút, Phát) Bốn biểu đồ tóm lại giữa kỳ so với hiện tại, đều trên tập kiểm tra. F1 theo sự kiện micro gần gấp đôi, 0,164 lên 0,297 với LBR chính (macro 0,121 lên 0,236). Số sự kiện dự đoán trên 740 tăng từ 295 lên 668 với LBR ứng dụng; truy hồi kết hợp từ 0,415 lên 0,670 và số câu trả lời được từ 65 lên 95 trên 97, cũng với LBR ứng dụng. Hai điều nhóm cũng phải nói: PSDS-2 giảm khi thêm LBR (0,745 xuống 0,612), và kết quả về DataSEC giữ nguyên là âm tính.
Hàng dưới là mức đạt bảy mục tiêu: bốn đạt (dữ liệu, phân loại 22 lớp với macro-F1 0,8466, mô tả, và đo chuyển giao DataSEC với kết quả âm tính), hai một phần (SED mới khoảng 51% mức đồng thuận giữa hai lần gán nhãn; truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho), và ứng dụng đạt nhưng có giới hạn: chạy CPU, chưa thử với người dùng thật.

## Slide 14. Giới hạn · Xin ý kiến thầy

(1 phút, Phát) Cuối cùng là các giới hạn nhóm sẽ nói thẳng trước hội đồng. LBR có đánh đổi: F1 theo đoạn 0,726 xuống 0,597, PSDS-2 0,745 xuống 0,612. Hệ cơ sở hơn hệ mốc chưa có ý nghĩa thống kê: +0,016, khoảng tin cậy [−0,013; +0,050]. Tập kiểm tra chỉ 139 bản ghi nên khoảng tin cậy rộng, và LBR chưa kiểm trên bộ dữ liệu khác. Chưa thử trên bản ghi thu tại Việt Nam; tập 19 lớp chỉ là lọc lớp trên DataSED. Hai bộ phận đo cũng có lỗi riêng: bộ đo ảo giác chỉ bắt 62% nguồn âm ngoài hệ lớp, bộ phân tích câu hỏi đúng hoàn toàn 0,855.
Nhóm xin ý kiến thầy ba điểm. Một, trước hội đồng nhóm định nêu LBR chính là kết quả chính và LBR ứng dụng là cấu hình cho ứng dụng: thầy thấy cách trình bày này đã ổn chưa? Hai, mức chi tiết của phần khai báo dùng AI ở Phụ lục D. Ba, thời lượng trình bày và số slide cho buổi bảo vệ.
Phần nhóm còn tự làm là hoàn thiện hồ sơ: nhật ký tuần 5–7 và 9, nơi, ngày, chữ ký ở Lời cảm ơn, sửa khai báo AI theo đúng thực tế. Nhóm không huấn luyện lại và không mở thêm tập kiểm tra. Em xin cảm ơn thầy.

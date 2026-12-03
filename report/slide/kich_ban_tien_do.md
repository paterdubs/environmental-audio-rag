# Kịch bản báo cáo tiến độ cho GVHD

> Sinh tự động bởi `scripts.build_progress_slides` từ `report/slide_tien_do_gvhd.pptx`; sửa nội dung trong mã dựng, không sửa tay tệp này.

## Slide 1

Mở đầu (30 giây, Phát). Chào thầy. Lần giữa kỳ nhóm đã báo cáo hệ thống và các kết quả ban đầu, nên lần này nhóm chỉ trình bày những gì mới từ sau giữa kỳ: cách chọn hệ thống mới, bước LBR, phát hiện về độ phủ sự kiện, các thay đổi ở mô tả, truy hồi, ứng dụng và báo cáo. Cuối buổi nhóm xin ý kiến thầy về vài điểm trước khi bảo vệ. Khoảng 12 phút.

## Slide 2. Giữa kỳ dừng ở đâu: số thấp, và lỗi chặn cả hệ thống

(1 phút, Phát) Đây là chỗ giữa kỳ dừng lại. Hệ khóa lúc đó, từ báo cáo cuối gọi là hệ mốc, có F1 theo sự kiện micro 0,164 trên tập kiểm tra và chỉ dự đoán 295 sự kiện cho 740 sự kiện chuẩn. Thêm DataSEC không giúp SED. Truy hồi kết hợp còn thấp hơn truy hồi chỉ theo ngữ nghĩa.
Bảng bên phải là năm phát hiện và việc nhóm làm tiếp cho từng cái. Hàng dưới là bảng đổi tên: thầy sẽ thấy tên mới trong báo cáo cuối, ví dụ f2 nay là hệ mốc, B0 là hệ cơ sở, V2 và V3 là hai cấu hình LBR.

## Slide 3. Tám tuần sau giữa kỳ: từ tối ưu SED đến bản báo cáo gọn

(1 phút, Phát) Tám tuần qua chia thành bảy chặng. Tháng 10 là giai đoạn O: tối ưu SED và đổi cách chọn hệ thống sang dự đoán ngoài mẫu; hệ cơ sở được khóa ngày 14/10. Đầu tháng 11 nhóm thử thêm bốn hướng tăng phát hiện, không hướng nào vượt. Ngày 9 và 10/11 nhóm chẩn đoán lỗi và làm LBR, đây là cải thiện lớn nhất. Phần còn lại là tra văn liệu, rà soát độc lập, cải thiện truy hồi và mô tả, và viết lại báo cáo thành bản gọn.
Biểu đồ dưới đếm 218 lần chạy theo ngày. Mọi lượt chạm tập kiểm tra đều được ghi sổ: 42 lượt cho SED, và mỗi cấu hình đã khóa chỉ được đo một lần.

## Slide 4. Hệ cơ sở: chọn trên dự đoán ngoài mẫu, không chọn theo tập phát triển

(1 phút 15 giây, Phát) Thay đổi phương pháp quan trọng đầu tiên là cách chọn hệ thống. Giữa kỳ nhóm chọn trên tập phát triển 134 bản ghi; sau đó thấy cách này quá nhiễu, ba ứng viên qua vòng sàng lọc đều thua khi đo lại trên dữ liệu lớn hơn.
Nên nhóm gộp tập huấn luyện và phát triển thành 564 bản ghi, chia 5 phần; mỗi bản ghi được dự đoán bởi mô hình chưa học nó, như lưới bên trái. Mọi ứng viên được so trên cùng các dự đoán ngoài mẫu này bằng bootstrap ghép cặp.
Hệ cơ sở đạt 0,2342 ngoài mẫu và 0,1806 trên tập kiểm tra; hơn hệ mốc nhưng khoảng tin cậy chứa 0, nên nhóm không gọi là tốt hơn. Bảy hướng huấn luyện thêm (Frame-MobileNet có transformer, BEATs, chưng cất, tăng cường...) đều nằm trong nhiễu. Chỉ các biến thể LBR ở dưới cùng vượt rõ.

## Slide 5. Chẩn đoán: mô hình nghe thấy, nhưng hộp bị mất ở hậu xử lý

(1 phút 15 giây, Phát) Trước khi thử thêm mô hình, nhóm đếm lại lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu. 2.702 trên 3.294 sự kiện bị bỏ sót. Biểu đồ trái chia các ca bỏ sót theo kiểu: nhiều nhất là không có hộp nào, rồi đến lệch biên đầu.
Điểm quan trọng ở cột phải của biểu đồ: trong 1.477 sự kiện không có hộp cùng lớp, 789 sự kiện mô hình vẫn cho xác suất từ 0,9 trở lên. Tức là mô hình đã nghe thấy, chỉ là bước biến xác suất thành hộp làm mất. Hình bên phải cho thấy lỗi biên có hướng: lớp dài như tàu hỏa, máy bay phản lực bị mở sớm khoảng 1,5 giây.
Nếu sửa biên trong khoảng 1 giây bằng chính nhãn, F1 lên 0,4641. Đây là trần để biết có đáng làm không; từ đó nhóm làm LBR.

## Slide 6. LBR: hai bộ học nhỏ sửa biên và chấm lại từng hộp

(1 phút 15 giây, Tính) LBR là bước hậu xử lý, không đụng vào mô hình SED. Nó gồm hai mô hình cây tăng cường gradient nhỏ. Bộ tinh chỉnh dự đoán nên dời thời điểm bắt đầu và kết thúc của mỗi hộp bao nhiêu. Bộ chấm lại ước lượng xác suất hộp đó đúng; hộp được giữ nếu vượt ngưỡng.
Cả hai được học bằng học chéo lồng nhau trên 564 bản ghi ngoài mẫu, nên không có rò rỉ nhãn. Từ cùng bộ học, nhóm có hai cấu hình ngưỡng: LBR chính chọn ngưỡng cho F1 cao nhất, là kết quả chính; LBR ứng dụng chọn ngưỡng cho độ phủ cao nhất với độ chính xác theo giao nhau ít nhất 0,6, dùng trong ứng dụng.
Trên tập kiểm tra, micro tăng từ 0,1806 lên 0,2965, macro từ 0,1366 lên 0,2356. Biểu đồ phải đặt hiệu này cạnh các hiệu khác: hai hàng LBR ở dưới là các hiệu duy nhất nằm hẳn bên phải số 0.

## Slide 7. Đánh đổi: LBR chính khớp biên hơn, nhưng không bắt thêm sự kiện

(1 phút 15 giây, Tính) Đây là đánh đổi mà giữa kỳ chưa thấy được vì chưa đo độ phủ sự kiện, tức tỷ lệ sự kiện thật được phát hiện mà không đòi biên khớp chặt.
Bảng phải: LBR chính có F1 theo sự kiện cao nhất nhưng độ phủ còn giảm nhẹ, F1 theo đoạn và PSDS-2 giảm. Nghĩa là nó đặt biên khớp hơn và bỏ các hộp yếu, chứ không phát hiện thêm sự kiện thật. LBR ứng dụng đi hướng ngược lại: 668 hộp cho 740 sự kiện chuẩn, độ phủ 0,8203, đổi lại độ chính xác theo giao nhau thấp hơn.
Hình trái là một bản ghi thật của tập phát triển: nhãn gốc có tiếng chim suốt bản ghi, sấm, máy bay và xe. Hệ mốc và LBR chính chỉ bắt được vài sự kiện; LBR ứng dụng bắt được tiếng chim và sấm nhưng cũng thêm quạ không có trong nhãn và vẫn bỏ sót xe chạy qua.

## Slide 8. Luận điểm mới: mô tả và truy hồi đi theo độ phủ, không theo F1

(1 phút 15 giây, Tính) Từ đây nhóm rút ra luận điểm của báo cáo cuối. Biểu đồ có bốn cột cho ba hệ. Cột đầu là F1 theo sự kiện: LBR chính cao nhất. Nhưng ba cột sau, độ phủ sự kiện, nDCG của truy hồi kết hợp và số câu trả lời được, đều xếp theo cùng thứ tự: LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở.
Lý do nằm ở hàng dưới: bộ sinh có ràng buộc và bộ lọc cứng đều chỉ làm việc trên sự kiện đã lưu. Cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Vậy nên hướng cải tiến có tác dụng là tăng độ phủ, không chỉ tăng F1.

## Slide 9. Mô tả: không bịa so với dự đoán, nhưng vẫn bỏ sót so với nhãn gốc

(1 phút 15 giây, Tính) Với mô tả, giữa kỳ nhóm mới so với danh sách sự kiện dự đoán; ở mức đó bộ sinh có ràng buộc không bịa, và suy diễn bối cảnh của cách viết tự do (0,259 đến 0,403) về 0.
Điểm mới là so thêm với nhãn gốc. Hình trái: chấm rỗng là so với dự đoán, chấm đặc là so với nhãn gốc. Ở hệ mốc, hệ cơ sở và LBR chính, bỏ sót so với nhãn gốc 34 đến 42% số lớp; LBR ứng dụng giảm xuống 0,107 nhưng ảo giác lên 0,178 vì nó dự đoán cả lớp sai.
Ngoài ra nhóm thêm mô tả theo lớp, ngắn hơn nhiều và có nhãn độ tin cậy thấp; nhãn này mang thông tin thật. Bộ đo cũng được đo lại: khớp người đọc, nhưng chỉ bắt 62% nguồn âm ngoài hệ lớp, nên ảo giác của cách viết tự do là cận dưới.

## Slide 10. Truy hồi: lọc cứng loại nửa số cặp liên quan, chế độ bổ sung bù lại

(1 phút 15 giây, Tính) Ở truy hồi, câu hỏi gốc là truy hồi kết hợp (lọc cứng rồi xếp theo ngữ nghĩa) có tốt hơn từng thành phần không. Câu trả lời là không ở ba kho có độ phủ thấp: kết hợp thấp hơn chỉ ngữ nghĩa từ 0,075 đến 0,111. Riêng kho LBR ứng dụng thì đảo lại.
Hình trái giải thích: ở kho hệ cơ sở, 349 trên 705 cặp liên quan bị bộ lọc loại vì SED không dự đoán đủ lớp; ở kho LBR ứng dụng còn 127.
Cải tiến sau giữa kỳ là chế độ bổ sung: giữ kết quả thỏa bộ lọc ở đầu danh sách, rồi bù cho đủ bằng kết quả gần nghĩa. Nó cao hơn cả hai chế độ gốc ở cả bốn kho, mọi khoảng tin cậy không chứa 0. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên câu trả lời chỉ khẳng định trên phần thỏa bộ lọc.

## Slide 11. Ứng dụng: giao diện mới, chạy CPU, câu trả lời có bằng chứng

(1 phút, Tính) Ứng dụng được thiết kế lại đầu tháng 12. Bên trái là màn hình chính: dòng thời gian có sóng âm và các làn gom theo năm họ lớp, mô tả mỗi câu một dòng, và bảng sự kiện. Bên phải là câu trả lời: mỗi bằng chứng là một chip thời gian, bấm là nghe đúng đoạn đó; kết quả gần nghĩa để riêng.
Ứng dụng phục vụ LBR ứng dụng vì cần ít bỏ sót. Trên CPU, trung vị 3,89 giây cho một lần tải lên và phân tích, truy vấn 0,22 giây. Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: 691 trên 692 sự kiện khớp trên GPU. Mức khớp trên CPU chưa đo.

## Slide 12. Báo cáo: bản gọn là bản chính, luận điểm và thuật ngữ viết lại

(1 phút, Phát) Về báo cáo: nhóm làm bản gọn và dùng nó làm bản chính, 134 trang. Thay đổi chính: luận điểm viết lại quanh độ phủ sự kiện; thuật ngữ thống nhất, mỗi khái niệm một tên; văn liệu được tra lại nên các đóng góp 2 và 3 được trình bày là áp dụng và mở rộng, không còn khẳng định "lần đầu".
Nhóm cũng nối đề tài với QCVN 26:2025 về tiếng ồn, nhưng chỉ ở mức công cụ sàng lọc nguồn âm, không đo mức âm. Hình mới đều vẽ từ kết quả đã khóa; bên trái là Hình 1.1 tổng quan hệ thống và Hình 4.2 chuỗi phép tính.

## Slide 13. Giữa kỳ so với hiện tại, và mức đạt bảy mục tiêu

(1 phút, Phát) Bảng trái tóm lại các con số giữa kỳ và hiện tại. F1 theo sự kiện micro gần gấp đôi, macro cũng vậy; số sự kiện dự đoán tăng từ 295 lên 668 ở LBR ứng dụng; truy hồi kết hợp từ 0,415 lên 0,670 và số câu trả lời được từ 65 lên 95 trên 97. Hai hàng nhóm cũng phải nói: PSDS-2 giảm khi thêm LBR, và kết quả RQ1 về DataSEC giữ nguyên là âm tính.
Bên phải là mức đạt bảy mục tiêu: bốn đạt, hai một phần (SED mới khoảng 51% mức đồng thuận giữa hai lần gán nhãn; truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho), và ứng dụng đạt nhưng chưa thử với người dùng thật.

## Slide 14. Giới hạn cần nói thẳng, và việc xin ý kiến thầy

(1 phút, Phát) Cuối cùng là các giới hạn nhóm sẽ nói thẳng trước hội đồng: LBR có đánh đổi ở F1 theo đoạn và PSDS-2; hệ cơ sở hơn hệ mốc chưa có ý nghĩa thống kê; tập kiểm tra nhỏ; chưa có dữ liệu Việt Nam; và hai bộ phận đo cũng có lỗi riêng. Hình bên phải đặt ba hệ cạnh mức đồng thuận giữa hai lần gán nhãn: khoảng cách lớn nhất ở F1 theo sự kiện dung sai 0,2 s và gần như biến mất ở F1 theo đoạn 1 s, tức định vị biên vẫn là nút thắt.
Nhóm xin ý kiến thầy ba điểm: cách nêu kết quả chính trước hội đồng, mức chi tiết của khai báo dùng AI, và thời lượng trình bày. Phần nhóm còn tự làm là hoàn thiện hồ sơ. Nhóm không huấn luyện lại và không mở thêm tập kiểm tra. Em xin cảm ơn thầy.

# Kịch bản bảo vệ khóa luận trước hội đồng (bộ slide v4, bản rút gọn)

Dùng cùng `report/slide_bao_ve_hoi_dong_v4.pptx`: 16 slide chính, 9 slide phụ lục. Tệp này là nguồn của ghi chú người nói trong PowerPoint: sửa lời ở đây rồi dựng lại slide (`scripts.build_defense_slides --style v4`), không sửa ghi chú trong PowerPoint.

**Cách dùng**

- Chữ thường: đọc thành tiếng. Dòng *Chỉ vào* (in nghiêng): lúc đó đưa chuột tới đâu, không đọc.
- Thời lượng: khoảng 15 phút. Mốc ghi ở từng slide đã tính chỗ dừng để chỉ hình.
- Hai người trình bày: Phát đọc slide 1–8, Tính đọc slide 9–16. Chỗ đổi người có dấu ⇄.
- Mọi số hiện trên slide đều có trong lời đọc của slide đó (`check_sync` kiểm). Với câu có số, đọc ý trước rồi mới đọc số.
- Bộ này bỏ nhiều slide của bộ v3 (dữ liệu, chia tập, năm thế hệ SED, đánh đổi PSDS, so với nhãn gốc, kiến trúc…). Khi hội đồng hỏi tới các phần đó, mở phụ lục, hoặc mở bộ v3 `report/slide_bao_ve_hoi_dong_v3.pptx` làm dự phòng.

---

## Slide 1 · Bìa (khoảng 20 giây, Phát)

Kính chào thầy cô trong hội đồng. Nhóm em gồm Phạm Hoàng Phát và Thân Trọng Tính, dưới sự hướng dẫn của thầy Huỳnh Công Bằng, xin trình bày khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".

Em (Phát) trình bày bài toán và phương pháp; bạn Tính trình bày kết quả và kết luận.

---

## Slide 2 · Bài toán: một bản ghi dài, ba đầu ra kiểm được (khoảng 1 phút 15 giây, Phát)

Máy đo tiếng ồn chỉ cho biết bản ghi ồn bao nhiêu, không cho biết tiếng ồn đến từ nguồn nào, bắt đầu lúc nào, kéo dài bao lâu. Đề tài trả lời ba câu đó.

*Chỉ vào: hình bản ghi S-0009 bên trái.*

Đầu vào là một bản ghi dài, như bản ghi S-0009 bên trái: tiếng chim, sấm, máy bay, xe chạy qua, có lúc chồng lên nhau.

*Chỉ vào: ba đầu ra bên phải.*

Hệ thống cho ba đầu ra. Một là dòng thời gian sự kiện: loại âm, giây bắt đầu, giây kết thúc và độ tin cậy. Hai là câu mô tả, chỉ được viết từ dòng thời gian, nên máy kiểm tra được. Ba là câu trả lời cho câu hỏi về lịch sử các bản ghi, kèm bằng chứng là mã bản ghi và khoảng thời gian.

*Chỉ vào: hàng "Khó vì".*

Bài toán khó vì bốn lý do: nhiều nguồn âm cùng lúc; ít dữ liệu có nhãn thời điểm; mô hình ngôn ngữ dễ bịa ra điều không có; và hai bộ dữ liệu dùng chung bản ghi gốc, nên phải kiểm trùng trước khi huấn luyện.

---

## Slide 3 · Bảy mục tiêu, ba câu hỏi nghiên cứu (khoảng 45 giây, Phát)

*Chỉ vào: bảy mục tiêu bên trái.*

Nhóm đặt bảy mục tiêu, từ chuẩn bị dữ liệu, phát hiện sự kiện 21 lớp, đến ứng dụng web.

*Chỉ vào: ba câu hỏi bên phải.*

Ba câu hỏi nghiên cứu. Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp phát hiện sự kiện hơn chỉ dùng AudioSet không. Câu hỏi 2: ràng buộc bộ sinh mô tả giảm ảo giác được bao nhiêu. Câu hỏi 3: truy hồi kết hợp lọc và ngữ nghĩa có hơn từng thành phần không.

Về phạm vi: hệ thống chỉ nói về nguồn âm. "Tiếng kính vỡ lúc 5,4 giây" là hợp lệ; "phát hiện đột nhập" thì không, vì dữ liệu không có cơ sở cho kết luận đó.

---

## Slide 4 · Chỉ số: F1 đòi biên khớp, độ phủ chỉ hỏi có phát hiện (khoảng 1 phút, Phát)

Kết quả phụ thuộc nhiều vào cách đo, nên em giải thích chỉ số trước.

*Chỉ vào: ví dụ dựng tay bên trái.*

Hình trái là ví dụ dựng tay: một sự kiện từ 2 đến 8 giây và bốn dự đoán. Chỉ số chính là F1 theo sự kiện: dự đoán chỉ được tính đúng khi điểm bắt đầu lệch không quá 0,2 giây. Dự đoán B lệch hơn mức đó nên bị tính sai, dù đã tìm ra âm. Vì vậy nhóm đo thêm độ phủ sự kiện: sự kiện được tính là đã phát hiện nếu dự đoán phủ ít nhất 10% thời lượng của nó. Hai chỉ số này sẽ xếp các hệ khác nhau, và đó là luận điểm ở cuối bài.

*Chỉ vào: dòng cuối bên phải.*

Mọi so sánh có khoảng tin cậy 95% bằng bootstrap ghép cặp 1.000 lần; khoảng chứa 0 thì nhóm không gọi là cải thiện.

---

## Slide 5 · Tổng quan: huấn luyện ngoại tuyến, hai luồng phục vụ (khoảng 1 phút, Phát)

Đây là toàn bộ hệ thống trên một hình.

*Chỉ vào: vùng trên của hình.*

Phần trên là huấn luyện ngoại tuyến, chạy một lần: chuẩn bị dữ liệu, tìm trùng và chia tập, huấn luyện mô hình phát hiện sự kiện Frame-MobileNet, học bước sửa biên LBR trên dự đoán ngoài mẫu, rồi đo trên tập kiểm tra đúng một lần. Sau đó mọi tham số được khóa.

*Chỉ vào: vùng dưới của hình.*

Phần dưới là phục vụ, có hai luồng. Luồng phân tích: bản ghi tải lên được phát hiện sự kiện, viết mô tả, rồi lưu vào kho sự kiện PostgreSQL kèm vector. Luồng hỏi đáp: câu hỏi được mô hình ngôn ngữ chạy trên máy đổi thành bộ lọc, kho tìm theo bộ lọc và độ gần nghĩa, rồi trả lời kèm bằng chứng.

---

## Slide 6 · Chẩn đoán: mô hình nghe thấy, hộp mất ở bước ghép (khoảng 1 phút, Phát)

Trước khi thử thêm mô hình, nhóm đếm lỗi của hệ cơ sở trên dự đoán ngoài mẫu, không dùng tập kiểm tra.

*Chỉ vào: Hình 4.3 bên trái.*

Hệ chỉ khớp đúng 592 trên 3.294 sự kiện tham chiếu, bỏ sót 2.702. Trong số bị bỏ sót, 1.477 sự kiện không có hộp cùng lớp nào; nhưng với 789 sự kiện trong đó, tức 53%, mô hình vẫn cho xác suất từ 0,9 trở lên: mô hình đã nghe thấy, chỉ là hộp bị loại ở bước ghép. Thêm 872 sự kiện có hộp nhưng lệch biên, 656 ở biên đầu.

*Chỉ vào: Hình 4.4 bên phải.*

Độ lệch có hướng: các lớp kéo dài bị mở sớm khoảng 1,5 giây. Lỗi có hệ thống như vậy thì học để sửa được, không cần huấn luyện lại mô hình.

---

## Slide 7 · LBR: dời biên, rồi chấm lại từng hộp (khoảng 1 phút 15 giây, Phát)

*Chỉ vào: hình minh họa bên trái.*

Từ chẩn đoán đó, nhóm đề xuất LBR, một bước hậu xử lý gồm hai mô hình cây tăng cường gradient nhỏ; hình trái là minh họa dựng tay. Mô hình thứ nhất tinh chỉnh biên: dự đoán nên dời đầu và cuối hộp bao nhiêu. Mô hình thứ hai chấm lại từng hộp và giữ hộp có điểm vượt ngưỡng, nhờ vậy lấy lại các hộp có xác suất cao đã bị loại. LBR không huấn luyện lại mô hình phát hiện, và dùng học chéo lồng nhau để không rò nhãn.

Có hai cấu hình. LBR chính chọn ngưỡng cho F1 theo sự kiện cao nhất, là kết quả chính. LBR ứng dụng dùng cùng bộ tinh chỉnh biên, nhưng bộ chấm lại học theo cách chấm giao nhau và ngưỡng chọn cho độ phủ cao nhất; cấu hình này dùng trong ứng dụng.

*Chỉ vào: biểu đồ bên phải.*

Trên dự đoán ngoài mẫu của 564 bản ghi, hệ cơ sở đạt 0,2342. Cách đơn giản gần như không giúp: ngưỡng riêng từng lớp 0,2335, dịch biên đầu đồng loạt 0,2469. LBR bản 1 chỉ tinh chỉnh biên đạt 0,3043, LBR chính 0,3332; mức trần nếu sửa biên hoàn hảo trong một giây là 0,4641.

---

## Slide 8 · Mô tả bám sát: ba ràng buộc kiểm được bằng máy (khoảng 1 phút, Phát ⇄)

*Chỉ vào: ba ràng buộc G1–G3.*

Bộ sinh mô tả chỉ nhận danh sách sự kiện, không nghe âm thanh, và phải thỏa ba ràng buộc kiểm được bằng máy: G1, chỉ nhắc lớp có trong danh sách; G2, mỗi lần nhắc có sự kiện làm bằng chứng; G3, không nói nguyên nhân, ý định hay mức nguy hiểm.

*Chỉ vào: bốn cách sinh.*

Câu hỏi 2 so bốn cách sinh trên cùng danh sách: theo mẫu; viết tự do bằng Qwen3.5-9B chạy trên máy; ràng buộc bằng ngữ pháp GBNF sinh riêng cho từng bản ghi; và ràng buộc cộng phủ, buộc nhắc sự kiện đầu của mỗi lớp.

Lưu ý: hợp lệ chưa phải là đúng. Trên S-0009, mô tả hợp lệ vẫn bỏ qua bốn sự kiện có thật, vì bước phát hiện đã bỏ sót chúng.

⇄ Phần kết quả, bạn Tính xin trình bày.

---

## Slide 9 · Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được (khoảng 1 phút, Tính)

Em xin trình bày kết quả. Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp không. Trước đó nhóm đã kiểm trùng giữa hai bộ dữ liệu và loại 11 đoạn DataSEC trùng với bản ghi DataSED, để phép so không bị rò dữ liệu.

*Chỉ vào: hai ô số bên phải.*

Vì huấn luyện không cho kết quả giống hệt nhau giữa các lần chạy, nhóm so bằng nhiều lần chạy. Hiệu nhánh C trừ nhánh B là −0,0071 với SED v1, khoảng tin cậy từ −0,0164 đến 0,0021, p bằng 0,2336; và −0,0029 với SED v2, khoảng từ −0,0254 đến 0,0199, p bằng 0,6965. Cả hai khoảng đều chứa 0.

*Chỉ vào: Hình 6.1 bên trái.*

Ngược lại, tiền huấn luyện nói chung giúp rõ: nhánh A học từ đầu đạt 0,0360, nhánh B từ AudioSet 0,0621. PSDS-2 của v2 tăng 0,0279 với p bằng 0,0193, nhưng chưa hiệu chỉnh cho nhiều phép so. Kết luận: không có bằng chứng DataSEC giúp; đây là kết quả âm tính, không loại trừ một lợi ích nhỏ dưới 0,0199.

---

## Slide 10 · LBR trên tập kiểm tra: +0,1159, khoảng tin cậy không chứa 0 (khoảng 1 phút, Tính)

*Chỉ vào: biểu đồ cột bên trái.*

Tập kiểm tra 139 bản ghi được mở một lần cho các cấu hình đã khóa. LBR chính đạt F1 theo sự kiện micro 0,2965 và macro 0,2356, so với 0,1806 và 0,1366 của hệ cơ sở, 0,1643 và 0,1206 của hệ mốc.

*Chỉ vào: các ô số bên phải.*

Hiệu micro so với hệ cơ sở là +0,1159, khoảng tin cậy 95% từ 0,0741 đến 0,1593, không chứa 0, và cùng hướng với hiệu ngoài mẫu +0,0990. LBR tăng ở 15 lớp, giảm ở 2 lớp, và 3 lớp đứng ở 0: mô hình gốc không sinh hộp đúng lớp thì LBR không có gì để sửa. Trên 19 lớp hợp với bối cảnh đô thị Việt Nam, LBR chính đạt 0,3120 so với 0,1892.

---

## Slide 11 · Câu hỏi 2: ràng buộc loại lỗi của bộ sinh, cái giá là bỏ sót (khoảng 1 phút, Tính)

Câu hỏi 2, trên tập kiểm tra: bốn cách sinh, với danh sách sự kiện của bốn hệ phát hiện.

*Chỉ vào: các ô số bên phải.*

Cách theo mẫu có 0 lỗi ở mọi chỉ số, cho thấy bộ đo không báo lỗi giả. Viết tự do ít khi bịa nguồn âm, từ 0,005 đến 0,022, nhưng hay thêm bối cảnh, từ 0,259 đến 0,403, và gọi tên quá cụ thể, từ 0,126 đến 0,140. Hai cách có ràng buộc đưa các lỗi này về 0.

*Chỉ vào: biểu đồ bỏ sót.*

Cái giá là bỏ sót: 0,012 ở hệ mốc, 0,013 ở hệ cơ sở, 0,007 ở LBR chính, và lên 0,081 với LBR ứng dụng vì danh sách dày hơn. Ràng buộc cộng phủ giữ bỏ sót bằng 0 ở cả bốn hệ. Ứng dụng dùng mô tả theo mẫu: 0 lỗi và không tốn tính toán.

---

## Slide 12 · Câu hỏi 3: chế độ bổ sung cao hơn cả chỉ ngữ nghĩa và kết hợp (khoảng 1 phút, Tính)

Câu hỏi 3. Chế độ kết hợp lọc cứng rồi xếp theo nghĩa nên luôn đúng điều kiện, nhưng ở ba kho độ phủ thấp nó còn thấp hơn chế độ chỉ ngữ nghĩa.

*Chỉ vào: Hình 6.14 bên trái.*

Lý do không phải xếp sai, mà trả quá ít kết quả. Trong 705 cặp câu hỏi và bản ghi liên quan, ở kho hệ cơ sở có 349 cặp bị bộ lọc loại vì bước phát hiện bỏ sót sự kiện; ở kho LBR ứng dụng chỉ còn 127. Ở kho hệ mốc, 32 trên 97 câu có danh sách kết hợp rỗng. Bộ phân tích câu hỏi chỉ làm đổi kết quả ở 4 đến 12 câu, nên lỗi chủ yếu đến từ bước phát hiện.

*Chỉ vào: Hình 6.16 bên phải.*

Vì vậy nhóm thêm chế độ bổ sung: giữ danh sách kết hợp ở đầu, lấp chỗ trống bằng kết quả gần nghĩa. Chế độ này cao hơn chỉ ngữ nghĩa từ +0,041 đến +0,097 nDCG@10, và cao hơn cả kết hợp, ở cả bốn kho, mọi khoảng tin cậy đều dương. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên giao diện tách riêng phần gần khớp.

---

## Slide 13 · Luận điểm: mô tả và truy hồi đi theo độ phủ, không theo F1 (khoảng 1 phút, Tính)

Các kết quả ghép thành một luận điểm.

*Chỉ vào: biểu đồ đầu tiên.*

Về F1 theo sự kiện, LBR chính cao nhất: 0,2965, so với 0,1806 của hệ cơ sở và 0,2287 của LBR ứng dụng.

*Chỉ vào: ba biểu đồ nền xanh.*

Nhưng ba biểu đồ nền xanh xếp theo thứ tự khác. Độ phủ sự kiện: 0,5351, 0,5108 và 0,8203. nDCG@10 của truy hồi kết hợp: 0,383, 0,404 và 0,670. Số câu trả lời được trên 97 câu: 58, 62 và 95. LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở.

*Chỉ vào: hàng dưới.*

Lý do: bộ sinh mô tả và bộ lọc chỉ làm việc trên sự kiện đã phát hiện. Cái gì bước phát hiện bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Vậy hướng có tác dụng là tăng độ phủ: ở bước phát hiện như LBR ứng dụng, hoặc ở bước truy hồi như chế độ bổ sung.

---

## Slide 14 · Giao diện và thời gian xử lý trên CPU (khoảng 45 giây, Tính)

*Chỉ vào: ảnh màn hình chính.*

Đây là giao diện. Màn hình chính có dòng thời gian với sóng âm và các làn gom theo họ lớp, mô tả mỗi lớp một dòng, và bảng sự kiện. Khi hỏi, câu hỏi được tách thành các thẻ bộ lọc sửa được; câu trả lời có chip thời gian, bấm là nghe đúng đoạn đó.

*Chỉ vào: các ô số.*

Trên CPU, một lần tải lên và phân tích mất trung vị 3,89 giây, p95 là 11,96 giây, hệ số thời gian thực 0,072; một truy vấn kết hợp mất 0,221 giây. Hệ đang phục vụ khớp với hệ đã đo: 691 trên 692 sự kiện trùng khi chạy trên GPU.

---

## Slide 15 · Trả lời ba câu hỏi và mức đạt bảy mục tiêu (khoảng 1 phút, Tính)

*Chỉ vào: bốn ô số hàng trên.*

Để kết luận. Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được, hiệu −0,0029. Câu hỏi 2: ràng buộc đưa ảo giác so với danh sách sự kiện về 0; cái giá là bỏ sót, và lỗi còn lại đến từ bước phát hiện. Câu hỏi 3: chế độ bổ sung cao hơn chỉ ngữ nghĩa từ +0,041 đến +0,097. Về phát hiện sự kiện, LBR chính nâng F1 từ 0,1806 lên 0,2965, đổi lại PSDS-2 giảm.

*Chỉ vào: bảy mục tiêu hàng dưới.*

Trong bảy mục tiêu: bốn mục đạt, trong đó đo chuyển giao DataSEC đạt với kết quả âm tính; hai mục đạt một phần là phát hiện sự kiện và truy hồi; ứng dụng đạt nhưng có giới hạn. Hạn chế lớn nhất là tập kiểm tra nhỏ, 139 bản ghi, chưa thử với bản ghi thu tại Việt Nam và chưa đo mức âm; đó cũng là hướng phát triển tiếp theo.

---

## Slide 16 · Cảm ơn (khoảng 15 giây, Tính)

Tóm lại một câu: mô tả và câu trả lời đúng đến đâu là do bước phát hiện tìm ra bao nhiêu sự kiện; LBR chính nâng F1 từ 0,1806 lên 0,2965 trên tập kiểm tra. Nhóm em xin cảm ơn thầy cô trong hội đồng đã lắng nghe, và xin được nghe câu hỏi cùng góp ý.

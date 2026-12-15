# Kịch bản bảo vệ khóa luận trước hội đồng (bộ slide v5)

Dùng cùng `report/slide_bao_ve_hoi_dong_v5.pptx`: 23 slide (bìa, nội dung, 21 slide của bảy phần), bảy phần (giới thiệu bài toán, tổng quan hệ thống, cơ sở lý thuyết, dữ liệu, phương pháp, độ đo, kết quả). Tệp này là nguồn của ghi chú người nói trong PowerPoint: sửa lời ở đây rồi dựng lại slide (`scripts.build_defense_slides --style v5`), không sửa ghi chú trong PowerPoint.

**Cách dùng**

- Chữ thường: đọc thành tiếng. Dòng *Chỉ vào* (in nghiêng): lúc đó đưa chuột tới đâu, không đọc.
- Thời lượng: khoảng 18 phút. Slide chỉ có hình và vài từ khóa, nên phần giải thích nằm trong lời đọc.
- Hai người trình bày: Phát đọc slide 1–11 (phần 1–4: bài toán, hệ thống, lý thuyết, dữ liệu), Tính đọc slide 12–23 (phần 5–7: phương pháp, độ đo, kết quả). Chỗ đổi người có dấu ⇄.
- Mọi số hiện trên slide đều có trong lời đọc của slide đó (`check_sync` kiểm). Với câu có số, đọc ý trước rồi mới đọc số.
- Bộ này không có phụ lục. Khi hội đồng hỏi sâu (chia tập, PSDS, kiến trúc, so với nhãn gốc…), mở bộ v3 `report/slide_bao_ve_hoi_dong_v3.pptx` làm dự phòng.

---

## Slide 1 · Bìa (khoảng 20 giây, Phát)

Kính chào thầy cô trong hội đồng. Nhóm em gồm Phạm Hoàng Phát và Thân Trọng Tính, dưới sự hướng dẫn của thầy Huỳnh Công Bằng, xin trình bày khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".

Bài gồm bảy phần. Em (Phát) trình bày bài toán, hệ thống, cơ sở lý thuyết và dữ liệu; bạn Tính trình bày phương pháp, độ đo và kết quả.

---

## Slide 2 · Nội dung (khoảng 20 giây, Phát)

*Chỉ vào: danh sách bảy phần.*

Bài trình bày gồm bảy phần: giới thiệu bài toán, tổng quan hệ thống, cơ sở lý thuyết, dữ liệu, phương pháp, độ đo và kết quả. Phần phương pháp đi theo quá trình cải thiện qua các phiên bản: tìm chỗ cần cải thiện, rồi đề xuất phương pháp cải thiện.

---

## Slide 3 · 1.1 Bài toán (khoảng 1 phút, Phát)

Phần 1, giới thiệu bài toán. Máy đo tiếng ồn chỉ cho biết bản ghi ồn bao nhiêu, không cho biết tiếng ồn đến từ nguồn nào, bắt đầu lúc nào, kéo dài bao lâu. Đề tài trả lời ba câu đó.

*Chỉ vào: hình bản ghi S-0009.*

Đầu vào là một bản ghi dài, như bản ghi S-0009 này: tiếng chim, sấm, máy bay, xe chạy qua, có lúc chồng lên nhau.

*Chỉ vào: ba dòng bên phải.*

Hệ thống cho ba đầu ra. Một là dòng thời gian sự kiện: loại âm, giây bắt đầu, giây kết thúc. Hai là câu mô tả, chỉ được viết từ dòng thời gian, nên máy kiểm tra được. Ba là câu trả lời cho câu hỏi về lịch sử các bản ghi, kèm bằng chứng là mã bản ghi và khoảng thời gian.

---

## Slide 4 · 1.2 Câu hỏi nghiên cứu (khoảng 40 giây, Phát)

Đề tài đặt ba câu hỏi nghiên cứu.

Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp phát hiện sự kiện hơn chỉ dùng tiền huấn luyện AudioSet không. Câu hỏi 2: buộc mô tả bám sát danh sách sự kiện giảm ảo giác được bao nhiêu. Câu hỏi 3: truy hồi kết hợp lọc theo điều kiện và tìm theo nghĩa có hơn từng thành phần không.

*Chỉ vào: dòng xám cuối.*

Về phạm vi: hệ thống chỉ nói về nguồn âm. "Tiếng kính vỡ lúc 5,4 giây" là hợp lệ; "phát hiện đột nhập" thì không, vì dữ liệu không có cơ sở cho kết luận đó.

---

## Slide 5 · 2.1 Kiến trúc hệ thống (khoảng 1 phút, Phát)

Phần 2, tổng quan hệ thống. Đây là toàn bộ hệ thống trên một hình.

*Chỉ vào: vùng trên của hình.*

Phần trên là huấn luyện ngoại tuyến, chạy một lần: chuẩn bị dữ liệu, tìm trùng và chia tập, huấn luyện mô hình phát hiện sự kiện Frame-MobileNet, học bước sửa biên LBR trên dự đoán ngoài mẫu, rồi đo trên tập kiểm tra đúng một lần. Sau đó mọi tham số được khóa.

*Chỉ vào: vùng dưới của hình.*

Phần dưới là phục vụ, có hai luồng. Luồng phân tích: bản ghi tải lên được phát hiện sự kiện, viết mô tả, rồi lưu vào kho sự kiện PostgreSQL kèm vector. Luồng hỏi đáp: câu hỏi được mô hình ngôn ngữ chạy trên máy đổi thành bộ lọc, kho tìm theo bộ lọc và độ gần nghĩa, rồi trả lời kèm bằng chứng.

---

## Slide 6 · 2.2 Giao diện ứng dụng (khoảng 45 giây, Phát)

*Chỉ vào: ảnh màn hình.*

Đây là giao diện. Màn hình chính có dòng thời gian với sóng âm và các làn gom theo họ lớp, mô tả mỗi lớp một dòng, và bảng sự kiện. Khi hỏi, câu hỏi được tách thành các thẻ bộ lọc sửa được; câu trả lời có chip thời gian, bấm là nghe đúng đoạn đó.

*Chỉ vào: ba số bên phải.*

Hệ thống chạy được trên CPU: phân tích một bản ghi mất trung vị 3,89 giây, hệ số thời gian thực 0,072, tức nhanh hơn thời gian thật nhiều lần; một truy vấn mất 0,221 giây.

---

## Slide 7 · 3.1 Phát hiện sự kiện âm thanh (SED) (khoảng 1 phút, Phát)

Phần 3, cơ sở lý thuyết. Phát hiện sự kiện âm thanh, viết tắt SED, đi qua bốn bước như hình.

*Chỉ vào: bốn khung từ trái sang phải.*

Sóng âm được đổi thành phổ log-mel. Mô hình cho xác suất của từng lớp tại từng khung thời gian. Sau đó một bước ghép biến đường xác suất thành hộp sự kiện có giây bắt đầu và giây kết thúc. Hình này là minh họa dựng tay.

*Chỉ vào: ba từ khóa dưới hình.*

Có hai kiểu nhãn: nhãn mạnh ghi rõ lúc bắt đầu và kết thúc của từng sự kiện; nhãn yếu chỉ cho biết lớp nào có mặt. Ở bước ghép, nhóm dùng cSEBB: đặt biên tại nơi xác suất đổi hướng, còn ngưỡng chỉ quyết định giữ hay bỏ sự kiện.

---

## Slide 8 · 3.2 Học chuyển giao (khoảng 50 giây, Phát)

Dữ liệu có nhãn thời điểm rất ít, nên mô hình được học trước trên dữ liệu lớn rồi chuyển sang bài toán của nhóm.

*Chỉ vào: số bên phải.*

Nguồn chính là AudioSet, hơn 5.000 giờ, 527 lớp. Nhóm dùng ba bộ mã hóa đã học trước: PANNs CNN14, Frame-MobileNet và BEATs.

*Chỉ vào: ba nhánh trong hình.*

Câu hỏi 1 so ba nhánh: nhánh A học từ đầu; nhánh B học trước trên AudioSet; nhánh C học thêm trên DataSEC rồi mới sang DataSED. Câu hỏi là C có hơn B không.

*Chỉ vào: dòng đỏ.*

Rủi ro: hai bộ dữ liệu dùng chung bản ghi gốc, nên phải kiểm trùng trước, nếu không phép so sẽ bị rò dữ liệu.

---

## Slide 9 · 3.3 RAG và giải mã có ràng buộc (khoảng 50 giây, Phát)

*Chỉ vào: hàng trên của hình.*

Phần hỏi đáp dùng RAG: câu hỏi được đổi thành bộ lọc SQL theo lớp và thời gian, các bản ghi thỏa bộ lọc được xếp theo độ gần nghĩa bằng BGE-M3, rồi câu trả lời kèm bằng chứng. Lọc trước thì điều kiện cứng, như "kính vỡ trước còi", luôn đúng. BGE-M3 cho phép hỏi bằng tiếng Việt và tiếng Anh trên cùng một kho.

*Chỉ vào: hàng dưới của hình.*

Phần mô tả dùng giải mã có ràng buộc: từ danh sách sự kiện, nhóm sinh một ngữ pháp GBNF riêng cho bản ghi đó, và mô hình ngôn ngữ chỉ được sinh những từ ngữ pháp cho phép. Mục tiêu là chặn ảo giác, tức nhắc điều không có trong nguồn.

---

## Slide 10 · 4.1 Hai bộ dữ liệu: DataSEC và DataSED (khoảng 50 giây, Phát)

*Chỉ vào: hai số bên phải.*

Phần 4, dữ liệu. Đề tài dùng hai bộ dữ liệu công bố của cùng một nhóm tác giả. DataSEC có 5.048 đoạn, 23,71 giờ, chỉ có nhãn theo đoạn, tức nhãn yếu. DataSED có 717 bản ghi, 18,68 giờ, có nhãn mạnh cho 21 lớp; đây là bộ để đo kết quả chính.

*Chỉ vào: biểu đồ.*

Phân bố lớp rất lệch: ở DataSEC, voices chiếm 37,6% và music 19,8%, trong khi lớp nhỏ nhất chỉ có 50 tệp. Vì vậy khi huấn luyện, nhóm lấy mẫu cân bằng giữa các lớp.

---

## Slide 11 · 4.2 Kiểm trùng và chia tập (khoảng 50 giây, Phát ⇄)

*Chỉ vào: hình hai sóng âm.*

Trước khi chia tập, nhóm so dấu vân tay âm thanh giữa hai bộ dữ liệu. Rủi ro là có thật: đoạn Sirens-0046 của DataSEC trùng với bản ghi S-0233 của DataSED, độ giống 1,000000 trên 35 s.

*Chỉ vào: các số bên phải.*

Sau khi nghe duyệt tay các cặp nghi ngờ, nhóm loại 11 đoạn DataSEC trùng với bản ghi DataSED. DataSED được chia theo nhóm bản ghi trùng thành 438 bản ghi huấn luyện, 137 phát triển và 142 kiểm tra. Tập kiểm tra chỉ mở một lần cho các cấu hình đã khóa.

⇄ Phần phương pháp và kết quả, bạn Tính xin trình bày.

---

## Slide 12 · 5.1 Quá trình cải thiện qua các phiên bản (khoảng 50 giây, Tính)

Em xin trình bày phần 5, phương pháp, theo ba bước: quá trình cải thiện qua các phiên bản, tìm chỗ cần cải thiện, và phương pháp cải thiện. Hệ phát hiện sự kiện đi qua năm thế hệ; mỗi bước sửa một nguyên nhân đo được, không dò tham số mù.

*Chỉ vào: biểu đồ, từ trái sang phải.*

Từ v1 sang v2, nhóm giảm nén theo thời gian để giữ độ phân giải. Hệ mốc thay bộ mã hóa bằng Frame-MobileNet đã học trước theo khung. Hệ cơ sở dùng 5 mô hình, mỗi phần dữ liệu một mô hình, và suy luận với cửa sổ chồng nhau. Bước cuối là LBR, sửa biên sau mô hình, không huấn luyện lại.

---

## Slide 13 · 5.2 Tìm chỗ cần cải thiện (khoảng 1 phút, Tính)

Trước khi thử thêm mô hình, nhóm đếm lỗi của hệ cơ sở trên dự đoán ngoài mẫu, không dùng tập kiểm tra.

*Chỉ vào: biểu đồ phân rã.*

Hình phân rã 2.702 sự kiện bị bỏ sót. Hệ chỉ khớp đúng 592 trên 3.294 sự kiện tham chiếu. Nhưng có 789 sự kiện bị bỏ dù mô hình cho xác suất từ 0,9 trở lên: mô hình đã nghe thấy, chỉ là hộp bị loại ở bước ghép.

*Chỉ vào: số đỏ cuối.*

Độ lệch còn có hướng: với các lớp kéo dài, hộp mở sớm khoảng −1,5 s. Lỗi có hệ thống như vậy thì học để sửa được.

---

## Slide 14 · 5.3 Phương pháp cải thiện: LBR (khoảng 1 phút, Tính)

*Chỉ vào: hình minh họa.*

Từ chẩn đoán đó, nhóm đề xuất LBR, gồm hai mô hình cây tăng cường gradient nhỏ. Mô hình thứ nhất dời biên đầu và cuối của hộp. Mô hình thứ hai chấm lại từng hộp và giữ hộp có điểm vượt ngưỡng, nhờ vậy lấy lại các hộp có xác suất cao đã bị loại. LBR không huấn luyện lại SED, và dùng học chéo lồng nhau để không rò nhãn.

*Chỉ vào: hai số bên phải.*

Trên dự đoán ngoài mẫu, F1 theo sự kiện tăng từ 0,2342 của hệ cơ sở lên 0,3332 với LBR chính. Mức trần nếu sửa biên hoàn hảo là 0,4641, nên vẫn còn chỗ để cải thiện.

---

## Slide 15 · 5.4 Sinh mô tả bám sát sự kiện (khoảng 50 giây, Tính)

*Chỉ vào: ba luật G1–G3.*

Bộ sinh mô tả chỉ nhận danh sách sự kiện, không nghe âm thanh, và phải thỏa ba luật kiểm được bằng máy: G1, chỉ nhắc lớp có trong danh sách; G2, mỗi lần nhắc có sự kiện làm bằng chứng; G3, không nói nguyên nhân, ý định hay mức nguy hiểm.

*Chỉ vào: dòng xám.*

Câu hỏi 2 so bốn cách sinh trên cùng danh sách: theo mẫu; viết tự do bằng mô hình ngôn ngữ chạy trên máy; ràng buộc bằng ngữ pháp; và ràng buộc cộng phủ, buộc nhắc sự kiện đầu của mỗi lớp.

*Chỉ vào: ảnh bên phải.*

Ảnh bên phải là mô tả trong ứng dụng, mỗi lớp một dòng.

---

## Slide 16 · 6. Độ đo (khoảng 1 phút, Tính)

Phần 6, độ đo. Kết quả phụ thuộc nhiều vào cách đo, nên em giải thích độ đo trước khi đọc kết quả.

*Chỉ vào: hình ví dụ.*

Hình là ví dụ dựng tay: một sự kiện và bốn dự đoán. Chỉ số chính là F1 theo sự kiện: dự đoán chỉ được tính đúng khi điểm bắt đầu lệch không quá 0,2 s. Một dự đoán tìm ra âm nhưng lệch hơn mức đó vẫn bị tính sai. Vì vậy nhóm đo thêm độ phủ sự kiện: sự kiện được tính là đã phát hiện nếu dự đoán phủ ít nhất 10% thời lượng của nó.

*Chỉ vào: hai cột chữ dưới hình.*

Mô tả được đo bằng tỷ lệ ảo giác và bỏ sót; truy hồi bằng nDCG@10. Mọi so sánh có khoảng tin cậy 95% bằng bootstrap ghép cặp 1.000 lần; khoảng chứa 0 thì nhóm không gọi là cải thiện.

---

## Slide 17 · 7.1 Câu hỏi 1: học thêm trên DataSEC (khoảng 50 giây, Tính)

Phần 7, kết quả. Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp không.

*Chỉ vào: biểu đồ.*

Vì huấn luyện không cho kết quả giống hệt nhau giữa các lần chạy, nhóm so bằng nhiều lần chạy. Các điểm của nhánh B và nhánh C nằm chồng lên nhau.

*Chỉ vào: hai số bên phải.*

Hiệu C trừ B là −0,0029, khoảng tin cậy từ −0,0254 đến 0,0199, chứa 0: không có bằng chứng DataSEC giúp. Ngược lại, tiền huấn luyện nói chung giúp rõ: nhánh A học từ đầu đạt 0,0360, nhánh B từ AudioSet đạt 0,0621.

---

## Slide 18 · 7.2 LBR trên tập kiểm tra (khoảng 1 phút, Tính)

*Chỉ vào: biểu đồ cột.*

Tập kiểm tra 139 bản ghi được mở một lần cho các cấu hình đã khóa. LBR chính đạt F1 theo sự kiện micro 0,2965 và macro 0,2356, so với 0,1806 và 0,1366 của hệ cơ sở, 0,1643 và 0,1206 của hệ mốc.

*Chỉ vào: hai số bên phải.*

Hiệu micro so với hệ cơ sở là +0,1159, khoảng tin cậy 95% từ +0,0741 đến +0,1593, không chứa 0. Đây là cải thiện rõ nhất của đề tài.

---

## Slide 19 · 7.3 Câu hỏi 2: mô tả có ràng buộc (khoảng 1 phút, Tính)

Câu hỏi 2, trên tập kiểm tra: bốn cách sinh, với danh sách sự kiện của bốn hệ phát hiện.

*Chỉ vào: số xanh đầu tiên.*

Viết tự do ít khi bịa nguồn âm, nhưng hay thêm bối cảnh không có trong bằng chứng: từ 0,259 đến 0,403 số mô tả. Hai cách có ràng buộc đưa lỗi này về 0.

*Chỉ vào: hai số còn lại.*

Cái giá là bỏ sót: cao nhất 0,081 khi danh sách sự kiện dày. Ràng buộc cộng phủ giữ bỏ sót bằng 0 ở cả bốn hệ. Nói cách khác, ràng buộc loại lỗi của bộ sinh; lỗi còn lại đến từ bước phát hiện.

---

## Slide 20 · 7.4 Câu hỏi 3: truy hồi kết hợp (khoảng 1 phút, Tính)

Câu hỏi 3. Chế độ kết hợp lọc cứng rồi xếp theo nghĩa nên luôn đúng điều kiện, nhưng nhiều khi trả quá ít kết quả.

*Chỉ vào: số đỏ.*

Lý do nằm ở bước phát hiện: trong 705 cặp câu hỏi và bản ghi liên quan, ở kho hệ cơ sở có 349 cặp bị bộ lọc loại vì sự kiện bị bỏ sót.

*Chỉ vào: biểu đồ.*

Vì vậy nhóm thêm chế độ bổ sung: giữ danh sách kết hợp ở đầu, lấp chỗ trống bằng kết quả gần nghĩa. Biểu đồ là hiệu nDCG@10 ở bốn kho: chế độ bổ sung cao hơn chỉ ngữ nghĩa từ +0,041 đến +0,097, và cao hơn cả chế độ kết hợp. Cái giá là chỉ 29–57% kết quả thỏa bộ lọc, nên giao diện tách riêng phần gần khớp.

---

## Slide 21 · 7.5 Nhận xét chung: vai trò của độ phủ (khoảng 1 phút, Tính)

Các kết quả ghép thành một luận điểm.

*Chỉ vào: biểu đồ đầu tiên.*

Về F1 theo sự kiện, LBR chính cao nhất: 0,2965, so với 0,1806 của hệ cơ sở và 0,2287 của LBR ứng dụng.

*Chỉ vào: ba biểu đồ còn lại.*

Nhưng ba biểu đồ còn lại xếp theo thứ tự khác. Độ phủ sự kiện: 0,5351, 0,5108 và 0,8203. nDCG@10 của truy hồi kết hợp: 0,383, 0,404 và 0,670. Số câu trả lời được trên 97 câu: 58, 62 và 95. LBR ứng dụng, cấu hình ưu tiên phát hiện, cao nhất, còn LBR chính gần như bằng hệ cơ sở.

*Chỉ vào: dòng dưới.*

Lý do: bộ sinh mô tả và bộ lọc chỉ làm việc trên sự kiện đã phát hiện. SED bỏ sót thì mô tả bỏ sót, và truy hồi cũng bỏ sót. Vậy hướng có tác dụng là tăng độ phủ: ở bước phát hiện, hoặc ở bước truy hồi như chế độ bổ sung.

---

## Slide 22 · 7.6 Kết luận (khoảng 1 phút, Tính)

Để kết luận.

Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được, hiệu −0,0029. Câu hỏi 2: ràng buộc đưa ảo giác so với danh sách sự kiện về 0; cái giá là bỏ sót. Câu hỏi 3: chế độ bổ sung cao hơn chỉ ngữ nghĩa từ +0,041 đến +0,097. Về phát hiện sự kiện, LBR chính nâng F1 từ 0,1806 lên 0,2965.

*Chỉ vào: dòng xám.*

Hạn chế lớn nhất là tập kiểm tra nhỏ, 139 bản ghi, và chưa thử với bản ghi thu tại Việt Nam; đó cũng là hướng phát triển tiếp theo.

---

## Slide 23 · Cảm ơn (khoảng 15 giây, Tính)

Tóm lại một câu: mô tả và câu trả lời đúng đến đâu là do bước phát hiện tìm ra bao nhiêu sự kiện. Nhóm em xin cảm ơn thầy cô trong hội đồng đã lắng nghe, và xin được nghe câu hỏi cùng góp ý.

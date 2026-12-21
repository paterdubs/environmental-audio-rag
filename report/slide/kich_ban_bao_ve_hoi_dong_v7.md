# Kịch bản bảo vệ khóa luận trước hội đồng (bộ slide v7, theo mẫu của thầy)

Dùng cùng `report/slide_bao_ve_hoi_dong_v7.pptx`: 23 slide chính và 11 slide phụ lục. Bộ chính đi theo mẫu `KLTN_Slide.pptx` của thầy: bìa, nội dung, năm phần (1. Tổng quan, 2. Cơ sở lý thuyết, 3. Mô hình đề xuất, 4. Thực nghiệm, 5. Kết luận), thông tin liên hệ, cảm ơn. Tệp này là nguồn của ghi chú người nói trong PowerPoint: sửa lời ở đây rồi dựng lại slide (`scripts.build_defense_slides --style v7`), không sửa ghi chú trong PowerPoint. Bản Word để cầm đọc: `scripts.thesis_slides.script_docx --source report/slide/kich_ban_bao_ve_hoi_dong_v7.md`.

**Cách dùng**

- Chữ thường: đọc thành tiếng, giọng nói chuyện với hội đồng, không cần thuộc từng chữ. Dòng *Chỉ vào* (in nghiêng): lúc đó đưa chuột tới đâu, không đọc.
- Thời lượng: khoảng 15 phút nếu đọc đủ. Khi thiếu giờ có thể bỏ slide 8 (học chuyển giao), slide 18 (theo từng loại âm) và slide 20 (đóng góp); bỏ slide nào thì nói một câu nối sang slide sau.
- Hai người trình bày: Phát đọc slide 1–11 (tổng quan, cơ sở lý thuyết, kiến trúc và chỗ hỏng nhóm em tìm ra), Tính đọc slide 12–23 (LBR, sinh mô tả, thực nghiệm, kết luận). Chỗ đổi người có dấu ⇄.
- Mọi số hiện trên slide đều có trong lời đọc của slide đó (`check_sync` kiểm). Phần trăm cải thiện tính từ hai số F1 trong báo cáo: ví dụ 0,1806 lên 0,2965 là tăng khoảng 64%. Với câu có số, nói ý trước rồi mới đọc số, đọc chậm.
- Nhãn màu ở cuối dòng dưới tiêu đề (dùng lại, phát triển thêm, nhóm tìm ra, nhóm đề xuất) cho biết phần đó thuộc mức đóng góp nào; giải thích ở slide 20.
- Phụ lục (sau slide cảm ơn) không trình bày; mở khi hội đồng hỏi. Mỗi slide phụ lục có lời gợi ý trả lời ở cuối tệp này.

---

## Slide 1 · Bìa (khoảng 20 giây, Phát)

Dạ, nhóm em xin kính chào quý thầy cô trong hội đồng. Nhóm em gồm em, Phạm Hoàng Phát, và bạn Thân Trọng Tính, dưới sự hướng dẫn của Tiến sĩ Huỳnh Công Bằng và Tiến sĩ Nguyễn Minh Hạnh. Hôm nay nhóm em xin trình bày khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".

---

## Slide 2 · Nội dung (khoảng 15 giây, Phát)

*Chỉ vào: năm mục, từ trên xuống.*

Bài trình bày có năm phần: tổng quan, cơ sở lý thuyết, mô hình đề xuất, thực nghiệm và kết luận. Phần chính là mô hình đề xuất, với bước LBR nhóm em đưa ra. Em trình bày tới chỗ hỏng nhóm em tìm ra ở phần 3; bạn Tính trình bày từ LBR trở đi ạ.

---

## Slide 3 · 1.1 Bài toán (khoảng 1 phút, Phát)

Thưa quý thầy cô, một máy đo tiếng ồn hiện nay chỉ cho biết nơi đó ồn bao nhiêu, không cho biết đó là tiếng gì, bắt đầu lúc nào, kéo dài bao lâu.

*Chỉ vào: sóng âm bên trái.*

Đầu vào là một bản ghi âm dài, ví dụ bản ghi S-0009 dài khoảng hai phút, có tiếng chim, tiếng sấm hoặc pháo, máy bay, xe chạy qua, có lúc chồng lên nhau.

*Chỉ vào: ba ô bên phải.*

Hệ thống cho ra ba thứ. Một là dòng thời gian: mỗi loại âm một làn, thanh màu cho biết âm bắt đầu và kết thúc ở giây nào. Hai là câu mô tả, viết chỉ từ dòng thời gian nên máy kiểm tra được là có nói sai không. Ba là hỏi đáp: hỏi "xe chạy qua lúc nào", hệ thống trả lời khoảng giây nào, bấm vào là nghe lại. Câu mô tả và câu trả lời trên hình là minh họa nhóm em viết từ nhãn gốc.

---

## Slide 4 · 1.2 Dữ liệu (khoảng 45 giây, Phát)

*Chỉ vào: hai số bên phải.*

Nhóm em dùng hai bộ dữ liệu đã công bố, của cùng một nhóm tác giả. DataSEC có 5.048 đoạn âm ngắn, tổng 23,71 giờ, chỉ có nhãn loại âm, tức là nhãn yếu. DataSED có 717 bản ghi dài, 18,68 giờ, có nhãn giây bắt đầu và kết thúc cho 21 loại âm, tức là nhãn mạnh; đây là bộ nhóm em dùng để huấn luyện và chấm điểm chính.

*Chỉ vào: biểu đồ.*

Phân bố lớp rất lệch: ở DataSEC, tiếng người nói và tiếng nhạc chiếm hơn một nửa. Vì vậy khi huấn luyện, nhóm em lấy mẫu cân bằng giữa các lớp.

---

## Slide 5 · 1.3 Mục tiêu và câu hỏi nghiên cứu (khoảng 45 giây, Phát)

Mục tiêu của đề tài là một hệ thống làm được ba việc: phát hiện sự kiện có giây bắt đầu và kết thúc, sinh câu mô tả bám sát sự kiện, và trả lời câu hỏi có bằng chứng. Để đo cho rõ, nhóm em đặt ba câu hỏi nghiên cứu, mỗi câu so với một đối chứng.

*Chỉ vào: từng dòng.*

Câu hỏi 1: cho mô hình học thêm trên DataSEC thì có phát hiện tốt hơn chỉ học trước trên AudioSet không. Câu hỏi 2: bắt câu mô tả phải bám danh sách sự kiện thì ảo giác giảm bao nhiêu. Câu hỏi 3: kết hợp lọc theo điều kiện với tìm theo nghĩa có tốt hơn dùng riêng từng cách không.

*Chỉ vào: dòng xám cuối.*

Về phạm vi, hệ thống chỉ nói về nguồn âm. Nói "có tiếng kính vỡ lúc 5,4 giây" là hợp lệ; nói "có đột nhập" thì không, vì dữ liệu không đủ cơ sở cho kết luận như vậy.

---

## Slide 6 · 2.1 Phát hiện sự kiện âm thanh (khoảng 50 giây, Phát)

Sang phần 2, cơ sở lý thuyết. Bài toán đầu tiên là phát hiện sự kiện âm thanh, viết tắt là SED.

*Chỉ vào: bốn khung từ trái sang phải.*

Sóng âm được đổi thành phổ log-mel. Mô hình nhận phổ này và cho ra xác suất của từng lớp tại từng khung thời gian. Bước ghép biến đường xác suất thành các hộp sự kiện, mỗi hộp có giây bắt đầu và giây kết thúc.

*Chỉ vào: ba từ khóa dưới hình.*

Nhãn mạnh ghi rõ thời điểm bắt đầu và kết thúc; nhãn yếu chỉ cho biết trong đoạn có lớp nào. Ở bước ghép, nhóm em dùng cSEBB: biên hộp đặt tại chỗ xác suất đổi hướng, còn ngưỡng chỉ quyết định giữ hay bỏ hộp.

---

## Slide 7 · 2.2 Độ đo (khoảng 50 giây, Phát)

*Chỉ vào: hình ví dụ.*

Chỉ số chính là F1 theo sự kiện: một dự đoán chỉ tính là đúng khi đúng lớp và điểm bắt đầu lệch không quá 0,2 giây. Chỉ số này rất khắt khe, nên nhóm em đo thêm độ phủ sự kiện: sự kiện được xem là đã tìm thấy nếu dự đoán phủ ít nhất 10% thời lượng của nó. Đúng vị trí và tìm thấy là hai chuyện khác nhau, nên đo cả hai.

*Chỉ vào: hàng chữ dưới hình.*

Câu mô tả đo bằng tỷ lệ ảo giác và bỏ sót; truy hồi đo bằng nDCG@10. Mọi phép so sánh có khoảng tin cậy 95%, bootstrap ghép cặp 1.000 lần; khoảng nào chứa 0 thì nhóm em không gọi là cải thiện.

---

## Slide 8 · 2.3 Học chuyển giao (khoảng 40 giây, Phát, có thể bỏ)

Dữ liệu có nhãn thời điểm rất ít, nên nhóm em dùng học chuyển giao: học trước trên dữ liệu lớn rồi mới chuyển sang bài toán của mình.

*Chỉ vào: số bên phải.*

Nguồn học trước là AudioSet, hơn 5.000 giờ với 527 lớp. Nhóm em đã thử ba bộ mã hóa học trước: PANNs CNN14, BEATs và Frame-MobileNet.

*Chỉ vào: ba nhánh trong hình.*

Câu hỏi 1 trả lời bằng cách so ba nhánh: nhánh A học từ đầu, nhánh B học trước trên AudioSet, nhánh C học thêm DataSEC rồi mới sang DataSED. Rủi ro là hai bộ dữ liệu dùng chung một số bản ghi gốc, nên phải kiểm trùng trước khi so.

---

## Slide 9 · 2.4 RAG và giải mã có ràng buộc (khoảng 45 giây, Phát)

*Chỉ vào: hàng trên của hình.*

Phần hỏi đáp dùng RAG. Câu hỏi được đổi thành bộ lọc SQL theo lớp và thời gian; bản ghi thỏa bộ lọc được xếp theo độ gần nghĩa bằng mô hình BGE-M3; rồi hệ thống trả lời kèm bằng chứng. Lọc trước nên điều kiện cứng như "kính vỡ trước tiếng còi" luôn đúng, và hỏi bằng tiếng Việt hay tiếng Anh đều được.

*Chỉ vào: hàng dưới của hình.*

Phần mô tả dùng giải mã có ràng buộc: từ danh sách sự kiện của bản ghi, nhóm em sinh một ngữ pháp riêng, và mô hình ngôn ngữ chỉ được sinh những từ ngữ pháp cho phép. Mục tiêu là chặn ảo giác, tức là nói điều không có trong nguồn.

---

## Slide 10 · 3.1 Kiến trúc đề xuất (khoảng 45 giây, Phát)

Sang phần 3, mô hình đề xuất.

*Chỉ vào: hình, từ trái sang phải.*

Hệ thống chạy ba bước. Bước một là phát hiện sự kiện bằng năm mô hình Frame-MobileNet, rồi cSEBB đặt hộp. Ô xanh lá ngay sau đó là LBR, bước nhóm em đề xuất: sửa biên và chấm lại hộp sau mô hình. Từ dòng thời gian, bước hai sinh câu mô tả, bước ba trả lời câu hỏi theo kiểu RAG.

Điều quan trọng: mô tả và hỏi đáp chỉ dùng những gì bước phát hiện tìm ra. Bước một sai thì hai bước sau sai theo, nên nhóm em dồn sức vào bước một.

---

## Slide 11 · 3.2 Chỗ hỏng của hệ cơ sở (khoảng 1 phút, Phát ⇄)

Trước khi đề xuất gì, nhóm em đếm lỗi của hệ cơ sở trên dự đoán ngoài mẫu, không đụng tới tập kiểm tra.

*Chỉ vào: số đầu tiên.*

Hệ cơ sở chỉ khớp đúng 592 trên 3.294 sự kiện.

*Chỉ vào: cột đỏ bên phải.*

Điều bất ngờ: có tới 789 sự kiện bị bỏ sót dù mô hình cho xác suất từ 0,9 trở lên. Nghĩa là mô hình đã nghe thấy, chỉ là hộp sự kiện bị loại khi ghép hộp. Phần lớn số còn lại là có hộp nhưng lệch biên.

*Chỉ vào: số đỏ cuối.*

Độ lệch có hướng: với các lớp kéo dài như tàu hỏa, hộp thường mở sớm khoảng −1,5 giây. Lỗi có hệ thống thì học để sửa được. Đó là ý tưởng của LBR.

⇄ Phần LBR và thực nghiệm, em xin mời bạn Tính trình bày ạ.

---

## Slide 12 · 3.3 LBR: ý tưởng (khoảng 1 phút, Tính)

Dạ, em là Tính. Từ chẩn đoán đó, nhóm em đề xuất LBR, tức tinh chỉnh biên học được.

*Chỉ vào: hàng trên cùng.*

LBR đứng ngay sau mô hình phát hiện. Mô hình giữ nguyên, không phải huấn luyện lại; LBR chỉ sửa các hộp mô hình đưa ra.

*Chỉ vào: hình trái.*

Việc thứ nhất là sửa biên. Hộp của hệ cơ sở mở sớm, đóng muộn so với nhãn thật nên bị tính sai. LBR nhìn đường xác suất quanh mỗi biên và dời biên vào đúng chỗ.

*Chỉ vào: hình phải.*

Việc thứ hai là chấm lại. Hộp đúng nhưng điểm dưới ngưỡng thì hệ cơ sở bỏ. LBR chấm lại từng hộp, nên giữ được những hộp đúng như vậy.

---

## Slide 13 · 3.4 LBR: bốn bước (khoảng 50 giây, Tính)

*Chỉ vào: bốn khung từ trái sang phải.*

Cụ thể LBR có bốn bước, minh họa trên bản ghi S-0156, tiếng chuông. Một, lấy các hộp ứng viên từ cSEBB, kể cả hộp điểm thấp. Hai, quanh mỗi biên đọc đường xác suất trong một cửa sổ, thành một vector đặc trưng. Ba, bộ tinh chỉnh dự đoán nên dời biên bao nhiêu. Bốn, bộ chấm lại quyết định giữ hay bỏ từng hộp.

*Chỉ vào: dòng xám dưới hình.*

Hai bộ đều là mô hình cây nhỏ, học trên dự đoán ngoài mẫu của hệ cơ sở theo kiểu học chéo lồng nhau, nên nhãn không lọt vào bước đo.

---

## Slide 14 · 3.5 Sinh mô tả và trả lời (khoảng 45 giây, Tính)

*Chỉ vào: ba luật G1–G3.*

Về sinh mô tả, bộ sinh chỉ nhận danh sách sự kiện chứ không nghe âm thanh, và phải theo ba luật máy kiểm được. G1: chỉ nhắc lớp có trong danh sách. G2: mỗi lần nhắc có một sự kiện làm bằng chứng. G3: không nói nguyên nhân, ý định hay mức nguy hiểm.

*Chỉ vào: dòng xám, rồi ảnh bên phải.*

Câu trả lời cũng vậy: lọc bằng SQL, xếp bằng BGE-M3, và luôn kèm giây bắt đầu, kết thúc để người dùng bấm nghe lại. Ảnh là mô tả thực tế trong ứng dụng, mỗi lớp một dòng.

---

## Slide 15 · 4.1 Thiết lập thực nghiệm (khoảng 50 giây, Tính)

Sang phần 4, thực nghiệm. Trước khi chia tập, nhóm em kiểm trùng giữa hai bộ dữ liệu.

*Chỉ vào: hình hai sóng âm.*

Ví dụ đoạn Sirens-0046 của DataSEC trùng hoàn toàn bản ghi S-0233 của DataSED, độ giống 1,000000 trên 35 giây.

*Chỉ vào: các số bên phải.*

Sau khi nghe lại các cặp nghi ngờ, nhóm em loại 11 đoạn DataSEC. DataSED chia theo nhóm bản ghi trùng: 438 bản ghi huấn luyện, 137 phát triển, 142 kiểm tra. Mọi lựa chọn mô hình làm trên dự đoán ngoài mẫu năm phần; tập kiểm tra chỉ mở một lần, cho cấu hình đã khóa.

---

## Slide 16 · 4.2 So sánh ngoài mẫu (khoảng 1 phút, Tính)

*Chỉ vào: các dòng phía trên biểu đồ.*

Cách thông thường để phát hiện tốt hơn là đổi mô hình mạnh hơn. Nhóm em đã thử bảy hướng: thêm transformer, mô hình BEATs, tổ hợp nhiều mô hình, tăng cường dữ liệu. Trên dự đoán ngoài mẫu của 564 bản ghi, hiệu so với hệ cơ sở chỉ từ −0,0290 đến +0,0002, không hướng nào có khoảng tin cậy nằm hẳn trên 0.

*Chỉ vào: ba dòng xanh lá dưới cùng.*

Còn LBR nằm hẳn bên phải. F1 theo sự kiện ngoài mẫu tăng từ 0,2342 lên 0,3332, tức tăng khoảng 42%. Khoảng tin cậy của hiệu từ +0,0761 đến +0,1200, không chứa 0. Đây là bước ngoặt của đề tài.

---

## Slide 17 · 4.3 Kết quả trên tập kiểm tra (khoảng 1 phút, Tính)

LBR được chọn hoàn toàn trên dữ liệu ngoài mẫu, khóa lại, rồi mới mở tập kiểm tra một lần.

*Chỉ vào: cặp cột bên trái.*

Trên tập kiểm tra gồm 139 bản ghi có nhãn, F1 micro tăng từ 0,1806 lên 0,2965, tức tăng khoảng 64%.

*Chỉ vào: cặp cột bên phải.*

F1 macro, tức trung bình đều các loại âm, tăng từ 0,1366 lên 0,2356, khoảng 72%.

*Chỉ vào: số cuối bên phải.*

Khoảng tin cậy 95% của hiệu micro từ +0,0741 đến +0,1593, không chứa 0. Đây là cải thiện rõ nhất của đề tài, cùng hướng với kết quả ngoài mẫu.

---

## Slide 18 · 4.4 Theo từng loại âm (khoảng 30 giây, Tính, có thể bỏ)

*Chỉ vào: chấm xám rồi chấm xanh lá.*

Nhìn theo từng loại âm, vẫn trên 139 bản ghi kiểm tra: chấm xám là hệ cơ sở, chấm xanh lá là LBR. 16 trên 21 lớp tăng, nên cải thiện không đến từ một vài lớp. Hai lớp giảm nhẹ là nhạc và máy bay cánh quạt; ba lớp vẫn bằng 0 là chỗ còn phải làm tiếp.

---

## Slide 19 · 4.5 Ba câu hỏi nghiên cứu (khoảng 1 phút, Tính)

Còn đây là câu trả lời cho ba câu hỏi nghiên cứu, cả những kết quả không như nhóm em mong đợi.

*Chỉ vào: biểu đồ trái.*

Câu hỏi 1: học thêm trên DataSEC chưa tạo khác biệt đo được, hiệu chỉ −0,0029, khoảng tin cậy chứa 0. Ngược lại, học trước trên AudioSet giúp rõ: từ 0,0360 khi học từ đầu lên 0,0621.

*Chỉ vào: biểu đồ giữa.*

Câu hỏi 2: khi viết tự do, mô hình ngôn ngữ hay thêm bối cảnh không có trong bằng chứng, từ 0,259 đến 0,403 số mô tả. Ràng buộc bằng ngữ pháp đưa lỗi này về 0.

*Chỉ vào: biểu đồ phải.*

Câu hỏi 3: ở ba trong bốn kho, kết hợp lọc rồi xếp theo nghĩa lại thấp hơn chỉ tìm theo nghĩa, vì bộ lọc loại mất bản ghi mà bước phát hiện đã bỏ sót sự kiện. Nhóm em thêm chế độ bổ sung, lấp chỗ trống bằng kết quả gần nghĩa; chế độ này cao nhất ở cả bốn kho, hơn chỉ ngữ nghĩa từ +0,041 đến +0,097.

---

## Slide 20 · 5.1 Đóng góp (khoảng 30 giây, Tính, có thể bỏ)

Sang phần 5, kết luận. Nhóm em xin nói rõ đâu là phần của nhóm em.

*Chỉ vào: hàng xám dưới cùng, rồi các hàng có màu.*

Hàng xám là phần dùng lại: bộ dữ liệu, mô hình nghe âm thanh, mô hình ngôn ngữ, cơ sở dữ liệu. Hàng viền cam là phần phát triển thêm từ ý đã có; hàng viền đỏ là những điều nhóm em tìm ra khi đo. Ô duy nhất tô đặc là phần nhóm em đề xuất: LBR.

---

## Slide 21 · 5.2 Kết luận và hướng phát triển (khoảng 45 giây, Tính)

*Chỉ vào: hai cặp cột.*

Nhờ LBR, F1 theo sự kiện trên tập kiểm tra tăng rõ. Nhưng độ phủ sự kiện, tức tìm thấy được bao nhiêu sự kiện, gần như không đổi; vì vậy mô tả và hỏi đáp chưa tốt lên theo. Muốn cả hệ thống tốt hơn thì phải tìm thấy nhiều sự kiện hơn.

*Chỉ vào: hai dòng xám bên phải.*

Hạn chế: tập kiểm tra chỉ có 139 bản ghi, và chưa thử với bản ghi thu tại Việt Nam. Hướng phát triển là thu bản ghi tại Việt Nam, và thử LBR trên bộ dữ liệu khác.

---

## Slide 22 · Thông tin liên hệ (khoảng 10 giây, Tính)

Đây là thông tin liên hệ của nhóm em, mã số sinh viên 22703861 và 22665711, cùng thông tin của thầy cô hướng dẫn, nếu quý thầy cô cần trao đổi thêm sau buổi bảo vệ.

---

## Slide 23 · Cảm ơn (khoảng 15 giây, Tính)

Tóm lại: LBR sửa đúng chỗ hỏng ở biên hộp, tăng F1 trên tập kiểm tra khoảng 64%. Phần trình bày của nhóm em đến đây là kết thúc. Nhóm em xin cảm ơn quý thầy cô đã lắng nghe, và rất mong nhận được câu hỏi và góp ý của quý thầy cô ạ.

---

# Phụ lục: gợi ý trả lời khi hội đồng hỏi

Các mục dưới đây là ghi chú của 11 slide phụ lục (sau slide cảm ơn). Không trình bày; mở đúng slide khi được hỏi. Độ đo, ba câu hỏi, dữ liệu, kiểm trùng đã nằm trong bộ chính (slide 4, 7, 15, 19).

---

## Phụ lục 1 · Ví dụ sửa biên: S-0443

Khi hỏi: LBR sửa biên trên một bản ghi thật ra sao.

*Chỉ vào: ba làn phía trên.*

Ví dụ thứ nhất là bản ghi S-0443, tiếng xưởng, có năm sự kiện. Hệ cơ sở có đủ năm hộp, nhưng chỉ một hộp khớp: các hộp còn lại lệch biên quá dung sai. Sau LBR, cả năm hộp đều khớp.

*Chỉ vào: hai ô phóng to.*

Phóng to biên đầu của hai sự kiện: vạch xanh của hệ cơ sở nằm sớm hơn nhãn, ra ngoài dải dung sai 0,2 giây; vạch xanh lá sau LBR nằm trong dải. Đây đúng là kiểu lỗi mở sớm nhóm em thấy ở phần chẩn đoán.

Đây là ví dụ nhóm em chọn vì LBR sửa được nhiều sự kiện, không phải bản ghi đại diện; kết quả chung ở slide 16 và 17.

---

## Phụ lục 2 · Ví dụ chấm lại: S-0156

Khi hỏi: LBR chấm lại hộp trên một bản ghi thật ra sao.

*Chỉ vào: đường xác suất và làn hộp ứng viên.*

Bản ghi S-0156, tiếng chuông. Mô hình nghe thấy cả năm tiếng chuông: đường xác suất lên cao ở cả năm chỗ, và chỗ nào cũng có hộp ứng viên.

*Chỉ vào: hộp viền đỏ đứt nét.*

Nhưng hệ cơ sở chỉ giữ hộp có điểm từ 0,9, nên một hộp có điểm sát ngưỡng bị bỏ; trong các hộp còn lại cũng chỉ hai hộp khớp.

*Chỉ vào: làn LBR chính.*

LBR chấm lại nên giữ hộp đó, đồng thời sửa biên các hộp khác: cả năm sự kiện đều khớp. Đây là cùng loại lỗi với 789 sự kiện bị bỏ dù xác suất cao ở phần chẩn đoán.

Đây cũng là ví dụ chọn để minh họa, không phải bản ghi đại diện.

---

## Phụ lục 3 · Ví dụ LBR: bản ghi S-0446

Khi hỏi: LBR sửa một hộp cụ thể như thế nào.

Đây là một hộp thật ở tập phát triển, lớp workshop. cSEBB mở hộp sớm hơn nhãn 0,92 giây, dù đường xác suất chỉ tăng vọt ngay trước biên đúng. Bộ tinh chỉnh dời biên đầu thêm 0,81 giây; sai số còn −0,11 giây ở biên đầu và 0,04 giây ở biên cuối, nằm trong dung sai, nên hộp thành khớp đúng. Đây là ví dụ nhóm em chọn để minh họa, không đại diện cho mọi hộp.

Nếu hỏi LBR làm cụ thể thế nào: lấy các hộp ứng viên từ bước ghép hộp, kể cả hộp có điểm chỉ từ 0,5; quanh mỗi biên đọc đường xác suất trong cửa sổ bốn giây về mỗi phía, thành 147 đặc trưng; bộ tinh chỉnh (cây tăng cường gradient) dự đoán biên nên dời bao nhiêu; bộ chấm lại tính xác suất hộp là đúng rồi giữ hay bỏ. Hai bộ học trên dự đoán ngoài mẫu theo kiểu học chéo lồng nhau. Khác Ebbers năm 2024 đặt biên bằng luật cố định, và Schmid năm 2026 học biên trong mô hình, LBR học sau mô hình.

---

## Phụ lục 4 · Cái giá của LBR chính

Khi hỏi: LBR có làm xấu chỉ số nào không; vì sao ứng dụng dùng cấu hình khác.

Có. LBR chính đặt biên khớp hơn nhưng không tìm thêm sự kiện thật: độ phủ sự kiện giảm nhẹ từ 0,5351 xuống 0,5108, F1 theo đoạn giảm từ 0,7260 xuống 0,5965. Trên cùng dải ngưỡng log, PSDS-1 (đòi biên khớp) tăng từ 0,3061 lên 0,3512, còn PSDS-2 (chỉ đòi chồng lấp ít) giảm từ 0,7452 xuống 0,6116. LBR ứng dụng ưu tiên tìm đủ sự kiện, nhưng được đề ra sau khi xem kết quả ngoài mẫu, nên chỉ là cấu hình cho ứng dụng, không thay LBR chính làm số chính.

Nếu hỏi thêm cách đơn giản hơn: ngưỡng riêng từng lớp chỉ cho 0,2335, dịch thời điểm bắt đầu đồng loạt cho 0,2469, đều thấp hơn hẳn LBR chính. Áp LBR lên tổ hợp 3 lần huấn luyện khác, mức tăng vẫn là +0,1160, nên LBR không chỉ khớp với một mô hình.

Nếu hỏi còn cải thiện được bao nhiêu: nếu biết trước biên đúng và sửa hoàn hảo, mức trần ngoài mẫu là 0,4641; LBR chính đi được khoảng 43% quãng đường từ hệ cơ sở tới mức trần đó.

---

## Phụ lục 5 · Độ phủ sự kiện

Khi hỏi: LBR tăng F1 vậy mô tả và hỏi đáp có tốt lên không.

*Chỉ vào: biểu đồ đầu tiên.*

Nếu chỉ nhìn F1 theo sự kiện, LBR chính cao nhất.

*Chỉ vào: ba biểu đồ còn lại.*

Nhưng ở độ phủ sự kiện, ở truy hồi và ở số câu trả lời được, LBR ứng dụng mới đứng đầu, còn LBR chính gần như ngang hệ cơ sở. LBR ứng dụng là cấu hình ưu tiên tìm đủ sự kiện, dùng trong ứng dụng.

*Chỉ vào: dòng dưới.*

Lý do là mô tả và bộ lọc chỉ làm việc trên những sự kiện đã được phát hiện: SED bỏ sót thì mô tả bỏ sót, truy hồi cũng bỏ sót. LBR chính đặt biên khớp hơn nhưng không tìm thêm sự kiện. Vì vậy muốn cả hệ thống tốt lên thì phải tăng độ phủ sự kiện, chứ không chỉ tăng F1.

---

## Phụ lục 6 · Câu hỏi 1 chi tiết

Khi hỏi: vì sao DataSEC không giúp.

Huấn luyện nhiều lần không cho kết quả giống hệt nhau, nên nhóm em so bằng nhiều lần chạy. Hiệu nhánh C trừ nhánh B là −0,0029, khoảng tin cậy từ −0,0254 đến 0,0199, chứa 0. DataSEC chỉ có nhãn loại âm, không có giây, nên giúp mô hình nhận ra âm nhưng không giúp đặt biên, mà lỗi chính lại nằm ở biên.

---

## Phụ lục 7 · Câu hỏi 2 chi tiết

Khi hỏi: bốn cách sinh mô tả khác nhau thế nào.

Bốn cách: theo mẫu; viết tự do bằng mô hình ngôn ngữ chạy trên máy; ràng buộc bằng ngữ pháp sinh từ danh sách sự kiện; ràng buộc cộng phủ, bắt nhắc sự kiện đầu tiên của mỗi lớp. Viết tự do thêm bối cảnh từ 0,259 đến 0,403 số mô tả; hai cách ràng buộc đưa về 0. Bỏ sót của ràng buộc cao nhất 0,081 khi danh sách dày; ràng buộc cộng phủ giữ bỏ sót bằng 0.

---

## Phụ lục 8 · Câu hỏi 3 chi tiết

Khi hỏi: vì sao kết hợp lại thua chỉ ngữ nghĩa.

Trong 705 cặp câu hỏi và bản ghi liên quan, ở kho của hệ cơ sở có 349 cặp bị bộ lọc loại, vì sự kiện đã bị bỏ sót từ bước phát hiện. Chế độ bổ sung giữ danh sách kết hợp ở đầu, lấp phần trống bằng kết quả gần nghĩa: cao hơn chỉ ngữ nghĩa từ +0,041 đến +0,097. Đổi lại, chế độ chỉ ngữ nghĩa chỉ có khoảng 27% kết quả thỏa bộ lọc, còn chế độ kết hợp luôn thỏa; vì vậy giao diện tách riêng phần gần khớp.

---

## Phụ lục 9 · Kiến trúc hệ thống

Khi hỏi: hệ thống gồm những khối nào, chạy ra sao.

Hệ thống có hai giai đoạn. Huấn luyện một lần rồi khóa: dữ liệu được kiểm trùng và chia tập, năm mô hình Frame-MobileNet học trên năm phần dữ liệu, rồi cSEBB đặt hộp và LBR sửa hộp. Khi phục vụ có hai luồng: luồng phân tích nhận bản ghi, chạy phát hiện, sinh mô tả, lưu sự kiện vào PostgreSQL; luồng hỏi đáp tách câu hỏi thành bộ lọc, lọc bằng SQL rồi xếp theo vector BGE-M3, và trả lời kèm bằng chứng.

---

## Phụ lục 10 · Quá trình cải thiện qua các phiên bản

Khi hỏi: trước LBR nhóm đã làm những gì.

Từ v1 sang v2, nhóm em giảm mức nén theo thời gian để giữ độ phân giải. Hệ mốc dùng Frame-MobileNet, loại đã học trước theo từng khung. Hệ cơ sở dùng 5 mô hình, mỗi mô hình học trên một phần dữ liệu, và suy luận bằng cửa sổ chồng nhau. Bước cuối là LBR.

---

## Phụ lục 11 · So với nghiên cứu gần nhất

Khi hỏi: khác gì so với các nghiên cứu khác.

Biên sự kiện: Ebbers năm 2024 dùng luật cố định, Schmid năm 2026 học trong mô hình; LBR học sau mô hình. Ảo giác mô tả: ECHO năm 2024 và TAC năm 2026 đo sau khi sinh; nhóm em chặn lúc sinh và kiểm cả thời gian, thứ tự. Kiểm trùng: Weck và Serra năm 2023 trong một bộ, Wijngaard năm 2025 giữa nhiều bộ; nhóm em áp cho DataSEC và DataSED, nghe lại 35 cặp. RAG: LA-RAG năm 2026 lọc theo cửa sổ thời gian; nhóm em thêm quan hệ trước, sau giữa hai sự kiện. DataSED: bài của Fredianelli năm 2025 chưa có mô hình cơ sở; trong phạm vi nhóm em tra cứu, chưa thấy ai báo kết quả SED trên bộ này.

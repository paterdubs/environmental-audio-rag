# Kịch bản bảo vệ khóa luận trước hội đồng (bộ slide v5)

Dùng cùng `report/slide_bao_ve_hoi_dong_v5.pptx`: 26 slide (bìa, nội dung, 24 slide của tám phần), tám phần (giới thiệu bài toán, tổng quan hệ thống, cơ sở lý thuyết, dữ liệu, phương pháp, độ đo, kết quả, đóng góp và kết luận). Tệp này là nguồn của ghi chú người nói trong PowerPoint: sửa lời ở đây rồi dựng lại slide (`scripts.build_defense_slides --style v5`), không sửa ghi chú trong PowerPoint. Bản Word để cầm đọc: `scripts.thesis_slides.script_docx --source report/slide/kich_ban_bao_ve_hoi_dong_v5.md`.

**Cách dùng**

- Chữ thường: đọc thành tiếng, giọng nói chuyện với thầy, không cần thuộc từng chữ. Dòng *Chỉ vào* (in nghiêng): lúc đó đưa chuột tới đâu, không đọc.
- Thời lượng: khoảng 23 phút (slide 5 dài nhất, khoảng 3 phút, vì giải thích từng ô của hình; phần 8 về đóng góp thêm khoảng 3 phút). Nếu bị giới hạn 20 phút, rút slide 5 còn khoảng 1 phút (chỉ đọc hai luồng, bỏ phần giải thích từng ô). Slide chỉ có hình và vài từ khóa, nên phần giải thích nằm trong lời đọc.
- Hai người trình bày: Phát đọc slide 1–11 (phần 1–4: bài toán, hệ thống, lý thuyết, dữ liệu), Tính đọc slide 12–26 (phần 5–8: phương pháp, độ đo, kết quả, đóng góp và kết luận). Chỗ đổi người có dấu ⇄.
- Mọi số hiện trên slide đều có trong lời đọc của slide đó (`check_sync` kiểm). Với câu có số, nói ý trước rồi mới đọc số, đọc chậm.
- Nhãn màu sau tên phần ở góc trên (dùng lại, phát triển thêm, nhóm tìm ra, nhóm đề xuất) cho biết phần đó thuộc mức đóng góp nào. Không cần đọc ở từng slide: giới thiệu một câu ở slide 2, giải thích đủ ở slide 22.
- Bộ này không có phụ lục. Khi thầy hỏi sâu (chia tập, PSDS, kiến trúc, so với nhãn gốc…), mở bộ v3 `report/slide_bao_ve_hoi_dong_v3.pptx` làm dự phòng.

---

## Slide 1 · Bìa (khoảng 20 giây, Phát)

Dạ, em xin kính chào thầy. Nhóm em gồm hai thành viên là em, Phạm Hoàng Phát, và bạn Thân Trọng Tính, dưới sự hướng dẫn của thầy Huỳnh Công Bằng. Hôm nay nhóm em xin trình bày khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".

Em sẽ trình bày phần đầu, gồm bài toán, hệ thống, cơ sở lý thuyết và dữ liệu; sau đó bạn Tính trình bày phương pháp, độ đo và kết quả ạ.

---

## Slide 2 · Nội dung (khoảng 20 giây, Phát)

*Chỉ vào: danh sách tám phần.*

Bài trình bày của nhóm em gồm tám phần như thầy thấy trên màn hình: giới thiệu bài toán, tổng quan hệ thống, cơ sở lý thuyết, dữ liệu, phương pháp, độ đo, kết quả, và cuối cùng là đóng góp và kết luận. Riêng phần phương pháp, nhóm em kể theo đúng quá trình làm: hệ thống đã cải thiện qua các phiên bản ra sao, nhóm em tìm ra chỗ cần cải thiện bằng cách nào, và đã cải thiện bằng phương pháp gì.

Ở góc trên mỗi slide, nhóm em ghi rõ phần đó là dùng lại của người khác, phát triển thêm, điều nhóm em tìm ra, hay phần nhóm em đề xuất, để thầy dễ phân biệt.

---

## Slide 3 · 1.1 Bài toán (khoảng 1 phút, Phát)

Đầu tiên là phần 1, giới thiệu bài toán. Thưa thầy, một máy đo tiếng ồn hiện nay chỉ cho mình biết nơi đó ồn bao nhiêu. Nó không cho biết tiếng ồn đến từ đâu, bắt đầu lúc nào và kéo dài bao lâu. Đề tài của nhóm em muốn trả lời đúng ba câu đó.

*Chỉ vào: hình bản ghi S-0009.*

Đầu vào là một bản ghi âm dài, ví dụ bản ghi S-0009 này. Trong đó có tiếng chim, tiếng sấm, máy bay, xe chạy qua, và có lúc các âm chồng lên nhau.

*Chỉ vào: ba dòng bên phải.*

Từ bản ghi đó, hệ thống cho ra ba thứ. Thứ nhất là dòng thời gian sự kiện: loại âm gì, bắt đầu ở giây nào, kết thúc ở giây nào. Thứ hai là câu mô tả, và câu này chỉ được viết dựa trên dòng thời gian, nên máy kiểm tra được là nó có nói sai hay không. Thứ ba là trả lời câu hỏi về lịch sử các bản ghi, và câu trả lời luôn kèm bằng chứng là mã bản ghi và khoảng thời gian cụ thể.

---

## Slide 4 · 1.2 Câu hỏi nghiên cứu (khoảng 40 giây, Phát)

Để làm rõ bài toán, nhóm em đặt ra ba câu hỏi nghiên cứu.

Câu hỏi 1: nếu cho mô hình học thêm trên bộ DataSEC thì nó có phát hiện sự kiện tốt hơn so với chỉ học trước trên AudioSet hay không. Câu hỏi 2: khi bắt câu mô tả phải bám sát danh sách sự kiện, thì ảo giác giảm được bao nhiêu. Câu hỏi 3: khi truy hồi, kết hợp lọc theo điều kiện với tìm theo nghĩa có tốt hơn dùng riêng từng cách hay không.

*Chỉ vào: dòng xám cuối.*

Nhóm em cũng xin nói rõ phạm vi: hệ thống chỉ nói về nguồn âm. Ví dụ, nói "có tiếng kính vỡ lúc 5,4 giây" là hợp lệ; còn nói "phát hiện có đột nhập" thì không, vì dữ liệu không đủ cơ sở cho kết luận như vậy.

---

## Slide 5 · 2.1 Kiến trúc hệ thống (khoảng 3 phút, Phát)

*Chỉ vào: cả hình.*

Thưa thầy, đây là toàn bộ hệ thống của nhóm em trên một hình. Hình có ba phần: phần học ở hàng trên cùng, phần phân tích bản ghi ở giữa, và phần hỏi đáp ở dưới. Em xin đi lần lượt từng ô.

**Phần học, hàng trên cùng**

*Chỉ vào: ô DataSEC, DataSED.*

Ô đầu tiên là dữ liệu. DataSED gồm 717 bản ghi dài, 21 loại âm, và người gán nhãn ghi rõ từng âm bắt đầu và kết thúc ở giây nào. Đây là dữ liệu chính để huấn luyện và chấm điểm. DataSEC gồm các đoạn âm ngắn chỉ có nhãn loại âm, không có giây. Nhóm em dùng nó để thử xem học thêm từ đây có giúp phát hiện sự kiện không.

*Chỉ vào: ô "Tìm trùng, chia tập".*

Ô này làm hai việc. Một là tìm những tệp giống nhau, kể cả giữa hai bộ dữ liệu, để cùng một âm thanh không nằm ở cả phần học lẫn phần thi. Hai là chia DataSED thành ba phần: 438 bản ghi để học, 137 bản ghi để thi thử, và 142 bản ghi để thi thật.

*Chỉ vào: ô Frame-MobileNet.*

Đây là mô hình nghe âm thanh. Nó là một mạng nhỏ, cho biết ở từng khoảnh khắc mỗi loại âm có khả năng xuất hiện bao nhiêu. Chữ "huấn luyện 5 phần" nghĩa là nhóm em gộp 564 bản ghi có nhãn rồi chia làm năm phần; mỗi mô hình học bốn phần và dự đoán phần còn lại. Kết quả là năm mô hình, và mỗi bản ghi có một dự đoán đến từ mô hình chưa từng học bản ghi đó.

*Chỉ vào: ô cSEBB · LBR.*

Mô hình chỉ cho xác suất, chưa phải sự kiện. Bước cSEBB gom những khoảnh khắc liên tiếp có xác suất cao thành một sự kiện có giờ bắt đầu và giờ kết thúc. Bước LBR sửa lại các giờ đó cho đúng hơn và chấm lại độ tin cậy của từng sự kiện. LBR học trên đúng những dự đoán "chưa từng học bản ghi đó", nên nó không học thuộc đáp án.

*Chỉ vào: ô Đánh giá.*

Đây là bài thi thật. Tập kiểm tra chỉ được mở đúng một lần, sau khi mọi lựa chọn đã khóa.

*Chỉ vào: hai mũi tên "trọng số đã khóa".*

Học xong, mọi thứ được khóa lại và đưa xuống phần giữa. Khi hệ thống chạy cho người dùng, nó không học thêm nữa.

**Người dùng và API**

*Chỉ vào: ô Giao diện web.*

Giao diện web là nơi người dùng tải tệp lên, xem sự kiện trên dòng thời gian, nghe lại, và đặt câu hỏi.

*Chỉ vào: ô API.*

API là cổng nhận yêu cầu. Nó kiểm tra tệp có đúng định dạng, không quá lớn, không quá dài, rồi nối giao diện với phần phân tích và với kho.

**Phân tích bản ghi, khung giữa**

*Chỉ vào: lần lượt từng ô, từ trái sang phải.*

Ô Log-mel chuẩn bị âm thanh, đưa về cùng một chuẩn trước khi vào mô hình.

Ô SED, năm mô hình, là bước nghe. SED là phát hiện sự kiện âm thanh. Bản ghi được cắt thành các đoạn 10 giây, trượt mỗi 5 giây; cả năm mô hình chạy độc lập rồi lấy trung bình. Đây là lần duy nhất hệ thống nghe âm thanh.

Ô cSEBB · LBR làm đúng như ở phần học: gom xác suất thành sự kiện và sửa giờ cho đúng.

Ô Dòng thời gian là danh sách các sự kiện theo thứ tự, mỗi sự kiện có loại âm, giây bắt đầu và giây kết thúc.

Ô Mô tả Việt, Anh viết một câu từ dòng thời gian, bằng câu mẫu cố định. Vì vậy mô tả không nhắc tới thứ chưa được phát hiện.

Ô BGE-M3 đổi mô tả thành một dãy số gọi là vector nhúng, để về sau tìm được theo nghĩa chứ không chỉ theo từ khóa.

**Kho sự kiện**

*Chỉ vào: ô PostgreSQL + pgvector.*

Kho lưu bản ghi, từng sự kiện, mô tả và dãy số. PostgreSQL là cơ sở dữ liệu; pgvector là phần mở rộng cho phép so độ giống giữa các dãy số.

**Hỏi đáp, khung dưới**

*Chỉ vào: lần lượt từng ô, từ trái sang phải.*

Ô Câu hỏi: người dùng hỏi bằng tiếng Việt hoặc tiếng Anh.

Ô llama.cpp, Qwen: llama.cpp là chương trình chạy mô hình ngôn ngữ ngay trên máy. Qwen chỉ có một việc là đổi câu hỏi thành điều kiện lọc, không tự trả lời.

Ô Bộ lọc, lớp và thời gian: điều kiện có ba dạng. Một là các loại âm phải cùng có mặt. Hai là quan hệ thời gian giữa hai âm, như trước, sau, chồng nhau, nằm trong. Ba là một âm kéo dài hơn một số giây.

Ô Truy hồi lai: lọc kho theo điều kiện trước, rồi xếp hạng những bản ghi còn lại theo độ giống với câu hỏi. Nếu kết quả ít, hệ thống bổ sung thêm vài bản ghi gần nghĩa và gắn nhãn rõ là chưa chắc thỏa điều kiện.

*Chỉ vào: ô "Câu trả lời + bằng chứng" và mũi tên quay về API.*

Ô cuối là câu trả lời. Câu trả lời được dựng từ chính các sự kiện trong kho, kèm bản ghi và giây cụ thể để người dùng nghe lại; nó chỉ nói những gì có trong kho nên không bịa. Câu trả lời đi về API rồi đến giao diện.

*Chỉ vào: dòng "Công cụ" ở dưới cùng.*

Dòng cuối liệt kê công cụ hỗ trợ: Docker để chạy các dịch vụ, pytest, Vitest và Playwright để kiểm thử, ruff để kiểm lỗi cách viết mã. Hệ thống được viết chủ yếu bằng Python.

---

## Slide 6 · 2.2 Giao diện ứng dụng (khoảng 45 giây, Phát)

*Chỉ vào: ảnh màn hình.*

Đây là giao diện ứng dụng của nhóm em. Màn hình chính có dòng thời gian với sóng âm, các sự kiện được xếp thành làn theo họ lớp; bên dưới là mô tả, mỗi lớp một dòng, và bảng sự kiện. Khi thầy đặt câu hỏi, câu hỏi được tách thành các thẻ bộ lọc, có thể sửa trực tiếp; câu trả lời có các chip thời gian, bấm vào là nghe đúng đoạn âm thanh đó.

*Chỉ vào: ba số bên phải.*

Hệ thống chạy được trên CPU, không cần GPU. Phân tích một bản ghi mất trung vị 3,89 giây, hệ số thời gian thực là 0,072, nghĩa là xử lý nhanh hơn thời gian thật rất nhiều lần. Một lần truy vấn mất khoảng 0,221 giây.

---

## Slide 7 · 3.1 Phát hiện sự kiện âm thanh (SED) (khoảng 1 phút, Phát)

Sang phần 3, cơ sở lý thuyết. Bài toán đầu tiên là phát hiện sự kiện âm thanh, viết tắt là SED. Thầy có thể theo dõi bốn bước trên hình.

*Chỉ vào: bốn khung từ trái sang phải.*

Sóng âm trước hết được đổi thành phổ log-mel. Mô hình nhận phổ này và cho ra xác suất của từng lớp tại từng khung thời gian. Sau đó có một bước ghép, biến đường xác suất thành các hộp sự kiện, mỗi hộp có giây bắt đầu và giây kết thúc. Hình này là minh họa nhóm em tự dựng.

*Chỉ vào: ba từ khóa dưới hình.*

Ở đây có hai loại nhãn. Nhãn mạnh ghi rõ thời điểm bắt đầu và kết thúc của từng sự kiện; nhãn yếu chỉ cho biết trong đoạn có lớp nào. Ở bước ghép, nhóm em dùng cSEBB: biên của hộp được đặt tại chỗ xác suất đổi hướng, còn ngưỡng chỉ dùng để quyết định giữ hay bỏ sự kiện.

---

## Slide 8 · 3.2 Học chuyển giao (khoảng 50 giây, Phát)

Khó khăn lớn là dữ liệu có nhãn thời điểm rất ít. Vì vậy nhóm em dùng học chuyển giao: cho mô hình học trước trên một bộ dữ liệu lớn, rồi mới chuyển sang bài toán của mình.

*Chỉ vào: số bên phải.*

Nguồn học trước chính là AudioSet, hơn 5.000 giờ âm thanh với 527 lớp. Nhóm em đã dùng ba bộ mã hóa học trước: PANNs CNN14, BEATs và Frame-MobileNet.

*Chỉ vào: ba nhánh trong hình.*

Câu hỏi 1 được trả lời bằng cách so ba nhánh. Nhánh A học từ đầu; nhánh B học trước trên AudioSet; nhánh C học thêm DataSEC rồi mới sang DataSED. Điều nhóm em cần biết là nhánh C có hơn nhánh B hay không.

*Chỉ vào: dòng đỏ.*

Ở đây có một rủi ro: hai bộ dữ liệu này dùng chung một số bản ghi gốc. Nếu không kiểm trùng trước thì phép so sánh sẽ bị rò dữ liệu.

---

## Slide 9 · 3.3 RAG và giải mã có ràng buộc (khoảng 50 giây, Phát)

*Chỉ vào: hàng trên của hình.*

Phần hỏi đáp dùng RAG. Câu hỏi được đổi thành bộ lọc SQL theo lớp và theo thời gian; các bản ghi thỏa bộ lọc được xếp theo độ gần nghĩa bằng mô hình BGE-M3; rồi hệ thống trả lời kèm bằng chứng. Vì lọc trước, nên những điều kiện cứng như "kính vỡ trước tiếng còi" luôn được đảm bảo. BGE-M3 cũng cho phép thầy hỏi bằng tiếng Việt hay tiếng Anh trên cùng một kho.

*Chỉ vào: hàng dưới của hình.*

Phần mô tả dùng giải mã có ràng buộc. Từ danh sách sự kiện của từng bản ghi, nhóm em sinh ra một ngữ pháp GBNF riêng, và mô hình ngôn ngữ chỉ được phép sinh những từ mà ngữ pháp cho phép. Mục tiêu là chặn ảo giác, tức là chặn việc mô hình nói ra điều không có trong nguồn.

---

## Slide 10 · 4.1 Hai bộ dữ liệu: DataSEC và DataSED (khoảng 50 giây, Phát)

*Chỉ vào: hai số bên phải.*

Tiếp theo là phần 4, dữ liệu. Nhóm em dùng hai bộ dữ liệu đã công bố, của cùng một nhóm tác giả. DataSEC có 5.048 đoạn, tổng 23,71 giờ, chỉ có nhãn theo đoạn, tức là nhãn yếu. DataSED có 717 bản ghi, 18,68 giờ, có nhãn mạnh cho 21 lớp; đây là bộ nhóm em dùng để đo kết quả chính.

*Chỉ vào: biểu đồ.*

Thầy có thể thấy phân bố lớp rất lệch. Ở DataSEC, lớp voices chiếm 37,6% và music chiếm 19,8%, trong khi lớp nhỏ nhất chỉ có 50 tệp. Vì vậy khi huấn luyện, nhóm em lấy mẫu cân bằng giữa các lớp.

---

## Slide 11 · 4.2 Kiểm trùng và chia tập (khoảng 50 giây, Phát ⇄)

*Chỉ vào: hình hai sóng âm.*

Trước khi chia tập, nhóm em so dấu vân tay âm thanh giữa hai bộ dữ liệu, và rủi ro rò dữ liệu là có thật. Thầy xem ví dụ này: đoạn Sirens-0046 của DataSEC trùng hoàn toàn với bản ghi S-0233 của DataSED, độ giống 1,000000 trên 35 giây.

*Chỉ vào: các số bên phải.*

Sau khi nghe và duyệt tay các cặp nghi ngờ, nhóm em loại 11 đoạn DataSEC trùng với DataSED. DataSED được chia theo nhóm bản ghi trùng, gồm 438 bản ghi huấn luyện, 137 bản ghi phát triển và 142 bản ghi kiểm tra. Tập kiểm tra chỉ được mở một lần, cho các cấu hình đã khóa.

⇄ Phần tiếp theo về phương pháp và kết quả, em xin mời bạn Tính trình bày ạ.

---

## Slide 12 · 5.1 Quá trình cải thiện qua các phiên bản (khoảng 50 giây, Tính)

Dạ, em là Tính, em xin trình bày tiếp phần 5, phương pháp. Em đi theo ba bước: hệ thống đã cải thiện qua các phiên bản ra sao, nhóm em tìm chỗ cần cải thiện thế nào, và phương pháp cải thiện là gì. Hệ phát hiện sự kiện của nhóm em đi qua năm thế hệ, và mỗi lần thay đổi đều nhắm vào một nguyên nhân đã đo được, chứ không dò tham số một cách mù quáng.

*Chỉ vào: biểu đồ, từ trái sang phải.*

Từ v1 sang v2, nhóm em giảm mức nén theo thời gian để giữ độ phân giải. Ở hệ mốc, bộ mã hóa được thay bằng Frame-MobileNet, loại đã học trước theo từng khung. Hệ cơ sở dùng 5 mô hình, mỗi mô hình học trên một phần dữ liệu, và suy luận bằng cửa sổ chồng nhau. Bước cuối là LBR, sửa biên sau mô hình mà không cần huấn luyện lại.

---

## Slide 13 · 5.2 Tìm chỗ cần cải thiện (khoảng 1 phút, Tính)

Trước khi thử thêm mô hình mới, nhóm em ngồi đếm lỗi của hệ cơ sở trên dự đoán ngoài mẫu. Bước này hoàn toàn không đụng tới tập kiểm tra.

*Chỉ vào: biểu đồ phân rã.*

Biểu đồ này phân rã 2.702 sự kiện bị bỏ sót. Hệ chỉ khớp đúng 592 trên 3.294 sự kiện tham chiếu. Điều đáng chú ý là có 789 sự kiện bị bỏ dù mô hình cho xác suất từ 0,9 trở lên. Nghĩa là mô hình đã nghe thấy âm thanh, chỉ là hộp sự kiện bị loại ở bước ghép.

*Chỉ vào: số đỏ cuối.*

Độ lệch này còn có hướng rõ ràng: với các lớp kéo dài, hộp thường mở sớm khoảng −1,5 giây. Một lỗi có hệ thống như vậy thì mình có thể học để sửa.

---

## Slide 14 · 5.3 Phương pháp cải thiện: LBR (khoảng 1 phút, Tính)

*Chỉ vào: hình minh họa.*

Từ chẩn đoán đó, nhóm em đề xuất LBR, gồm hai mô hình cây tăng cường gradient nhỏ. Mô hình thứ nhất dời biên đầu và biên cuối của từng hộp. Mô hình thứ hai chấm lại từng hộp và giữ những hộp có điểm vượt ngưỡng, nhờ đó lấy lại được các hộp có xác suất cao trước đây bị loại. LBR không phải huấn luyện lại SED, và nhóm em dùng học chéo lồng nhau để không bị rò nhãn.

*Chỉ vào: hai số bên phải.*

Trên dự đoán ngoài mẫu, F1 theo sự kiện tăng từ 0,2342 của hệ cơ sở lên 0,3332 với LBR chính. Nếu sửa biên hoàn hảo thì mức trần là 0,4641, nên vẫn còn chỗ để cải thiện tiếp.

---

## Slide 15 · 5.4 Sinh mô tả bám sát sự kiện (khoảng 50 giây, Tính)

*Chỉ vào: ba luật G1–G3.*

Về sinh mô tả, bộ sinh chỉ nhận danh sách sự kiện chứ không nghe âm thanh, và phải tuân theo ba luật mà máy kiểm tra được. G1: chỉ nhắc những lớp có trong danh sách. G2: mỗi lần nhắc đều có một sự kiện làm bằng chứng. G3: không nói về nguyên nhân, ý định hay mức độ nguy hiểm.

*Chỉ vào: dòng xám.*

Để trả lời câu hỏi 2, nhóm em so bốn cách sinh trên cùng một danh sách: theo mẫu; viết tự do bằng mô hình ngôn ngữ chạy trên máy; ràng buộc bằng ngữ pháp; và ràng buộc cộng phủ, tức là bắt buộc nhắc sự kiện đầu tiên của mỗi lớp.

*Chỉ vào: ảnh bên phải.*

Bên phải là mô tả thực tế trong ứng dụng, mỗi lớp một dòng.

---

## Slide 16 · 6. Độ đo (khoảng 1 phút, Tính)

Sang phần 6, độ đo. Thưa thầy, kết quả của bài toán này phụ thuộc rất nhiều vào cách đo, nên em xin giải thích độ đo trước khi đọc kết quả.

*Chỉ vào: hình ví dụ.*

Hình này là ví dụ nhóm em tự dựng: một sự kiện thật và bốn dự đoán. Chỉ số chính là F1 theo sự kiện: một dự đoán chỉ được tính đúng khi điểm bắt đầu lệch không quá 0,2 giây. Nghĩa là dự đoán đã tìm ra âm nhưng lệch hơn mức đó vẫn bị tính sai. Vì vậy nhóm em đo thêm độ phủ sự kiện: một sự kiện được xem là đã phát hiện nếu dự đoán phủ được ít nhất 10% thời lượng của nó.

*Chỉ vào: hàng chữ dưới hình.*

Câu mô tả được đo bằng tỷ lệ ảo giác và tỷ lệ bỏ sót; truy hồi được đo bằng nDCG@10. Mọi phép so sánh đều có khoảng tin cậy 95%, tính bằng bootstrap ghép cặp 1.000 lần. Khoảng nào chứa 0 thì nhóm em không gọi là cải thiện.

---

## Slide 17 · 7.1 Câu hỏi 1: học thêm trên DataSEC (khoảng 50 giây, Tính)

Và đây là phần 7, kết quả. Đầu tiên là câu hỏi 1: học thêm trên DataSEC có giúp hay không.

*Chỉ vào: biểu đồ.*

Vì huấn luyện nhiều lần không cho kết quả giống hệt nhau, nhóm em so bằng nhiều lần chạy chứ không dựa vào một lần. Thầy có thể thấy các điểm của nhánh B và nhánh C nằm chồng lên nhau.

*Chỉ vào: hai số bên phải.*

Hiệu C trừ B là −0,0029, khoảng tin cậy từ −0,0254 đến 0,0199, chứa 0. Như vậy là chưa có bằng chứng DataSEC giúp ích. Ngược lại, học trước nói chung thì giúp rõ: nhánh A học từ đầu chỉ đạt 0,0360, còn nhánh B học trước trên AudioSet đạt 0,0621.

---

## Slide 18 · 7.2 LBR trên tập kiểm tra (khoảng 1 phút, Tính)

*Chỉ vào: biểu đồ cột.*

Tiếp theo là kết quả của LBR trên tập kiểm tra gồm 139 bản ghi, tập này được mở đúng một lần cho các cấu hình đã khóa. LBR chính đạt F1 theo sự kiện micro 0,2965 và macro 0,2356. Để so sánh, hệ cơ sở đạt 0,1806 và 0,1366, còn hệ mốc đạt 0,1643 và 0,1206.

*Chỉ vào: hai số bên phải.*

Hiệu micro so với hệ cơ sở là +0,1159, khoảng tin cậy 95% từ +0,0741 đến +0,1593, không chứa 0. Đây là cải thiện rõ nhất của đề tài.

---

## Slide 19 · 7.3 Câu hỏi 2: mô tả có ràng buộc (khoảng 1 phút, Tính)

Câu hỏi 2, cũng trên tập kiểm tra: nhóm em chạy bốn cách sinh, với danh sách sự kiện từ bốn hệ phát hiện khác nhau.

*Chỉ vào: số đỏ đầu tiên.*

Cách viết tự do ít khi bịa ra nguồn âm, nhưng lại hay thêm bối cảnh không có trong bằng chứng, từ 0,259 đến 0,403 số mô tả. Hai cách có ràng buộc đưa lỗi này về 0.

*Chỉ vào: hai số còn lại.*

Cái giá phải trả là bỏ sót, cao nhất là 0,081 khi danh sách sự kiện dày. Còn ràng buộc cộng phủ thì giữ bỏ sót bằng 0 ở cả bốn hệ. Nói cách khác, ràng buộc đã loại được lỗi của bộ sinh; lỗi còn lại đến từ bước phát hiện.

---

## Slide 20 · 7.4 Câu hỏi 3: truy hồi kết hợp (khoảng 1 phút, Tính)

Câu hỏi 3. Chế độ kết hợp lọc cứng trước rồi mới xếp theo nghĩa, nên kết quả luôn đúng điều kiện, nhưng nhiều khi trả về quá ít kết quả.

*Chỉ vào: số đỏ.*

Nguyên nhân lại nằm ở bước phát hiện: trong 705 cặp câu hỏi và bản ghi liên quan, ở kho của hệ cơ sở có tới 349 cặp bị bộ lọc loại, vì sự kiện đã bị bỏ sót từ trước.

*Chỉ vào: biểu đồ.*

Vì vậy nhóm em thêm chế độ bổ sung: giữ danh sách kết hợp ở đầu, phần còn trống thì lấp bằng các kết quả gần nghĩa. Biểu đồ là hiệu nDCG@10 ở bốn kho: chế độ bổ sung cao hơn chỉ ngữ nghĩa từ +0,041 đến +0,097, và cao hơn cả chế độ kết hợp. Đổi lại, chỉ 29–57% kết quả bổ sung là thỏa bộ lọc, nên trên giao diện nhóm em tách riêng phần gần khớp.

---

## Slide 21 · 7.5 Nhận xét chung: vai trò của độ phủ (khoảng 1 phút, Tính)

Từ các kết quả trên, nhóm em rút ra một nhận xét chung.

*Chỉ vào: biểu đồ đầu tiên.*

Nếu chỉ nhìn F1 theo sự kiện, LBR chính cao nhất, đạt 0,2965, so với 0,1806 của hệ cơ sở và 0,2287 của LBR ứng dụng.

*Chỉ vào: ba biểu đồ còn lại.*

Nhưng ba biểu đồ còn lại lại xếp theo thứ tự khác. Độ phủ sự kiện lần lượt là 0,5351, 0,5108 và 0,8203. nDCG@10 của truy hồi kết hợp là 0,383, 0,404 và 0,670. Số câu trả lời được trên 97 câu là 58, 62 và 95. Ở cả ba chỉ số này, LBR ứng dụng, tức cấu hình ưu tiên phát hiện, đứng đầu, còn LBR chính gần như ngang hệ cơ sở.

*Chỉ vào: dòng dưới.*

Lý do là bộ sinh mô tả và bộ lọc chỉ làm việc trên những sự kiện đã được phát hiện. SED bỏ sót thì mô tả bỏ sót, và truy hồi cũng bỏ sót theo. Vì vậy hướng thật sự có tác dụng là tăng độ phủ, ở bước phát hiện, hoặc ở bước truy hồi như chế độ bổ sung.

---

## Slide 22 · 8.1 Dùng lại, phát triển thêm và đề xuất (khoảng 1 phút, Tính)

Phần cuối, nhóm em xin nói rõ đâu là đóng góp của nhóm em và đâu là phần dùng lại của người khác. Sơ đồ này có năm cột theo các khâu của hệ thống, và bốn hàng theo bốn mức.

*Chỉ vào: hàng xám dưới cùng.*

Hàng dưới cùng là phần nhóm em dùng lại: các bộ dữ liệu DataSEC, DataSED và AudioSet; các mô hình PANNs, BEATs, Frame-MobileNet cùng cách đặt biên cSEBB; mô hình ngôn ngữ Qwen chạy bằng llama.cpp; BGE-M3 với PostgreSQL và pgvector; và hai thư viện tính chỉ số. Với các thành phần này nhóm em chỉ chọn, cấu hình và so sánh, nên không tính là đóng góp.

*Chỉ vào: hàng viền cam.*

Hàng thứ hai là phần nhóm em phát triển thêm từ ý đã có, trong báo cáo ghi là áp dụng và mở rộng: kiểm trùng giữa hai bộ dữ liệu, ngữ pháp riêng cho từng bản ghi khi sinh mô tả, điều kiện trước, sau giữa hai sự kiện cùng chế độ bổ sung khi truy hồi, và chỉ số bám sát có xét thời gian.

*Chỉ vào: hàng viền đỏ.*

Hàng thứ ba là những điều nhóm em tìm ra khi đo: hai bộ dữ liệu chung bản ghi gốc; hộp sự kiện đúng bị loại ở bước ghép; độ phủ sự kiện quyết định mô tả và truy hồi; và kết quả SED trên DataSED, bộ mà bài công bố chưa có mô hình cơ sở.

*Chỉ vào: ô xanh lá.*

Ô duy nhất tô đặc là phần nhóm em đề xuất: LBR. Nhãn màu ở góc trên các slide trước cũng theo đúng bốn mức này.

---

## Slide 23 · 8.2 So với nghiên cứu gần nhất (khoảng 1 phút 15 giây, Tính)

Với mỗi phần phát triển thêm, nhóm em đặt cạnh công trình gần nhất mà nhóm em đã đọc, để thầy thấy nhóm em làm thêm được gì.

*Chỉ vào: dòng Biên sự kiện.*

Về biên sự kiện, Ebbers và cộng sự năm 2024 đặt biên bằng một luật cố định, chính là cSEBB nhóm em đang dùng; Schmid và cộng sự năm 2026 đưa phần học biên vào trong mô hình, nên muốn dùng phải huấn luyện lại. LBR của nhóm em học sau mô hình, nên không phải huấn luyện lại.

*Chỉ vào: các dòng còn lại.*

Về ảo giác của mô tả, ECHO năm 2024 và TAC năm 2026 đo lỗi sau khi mô tả đã sinh ra, và ECHO không xét thời gian. Nhóm em chặn ngay lúc sinh bằng ngữ pháp, và kiểm cả thời gian lẫn thứ tự.

Về kiểm trùng, Weck và Serra năm 2023 tìm bản trùng giữa các tập của một bộ dữ liệu, còn Wijngaard và cộng sự năm 2025 đo mức chồng lấn giữa nhiều bộ. Nhóm em áp vào cặp DataSEC và DataSED, và nghe lại 35 cặp nghi ngờ trước khi loại.

Về RAG, LA-RAG năm 2026 lưu sự kiện trong cơ sở dữ liệu SQL và lọc theo cửa sổ thời gian; nhóm em thêm điều kiện quan hệ giữa hai sự kiện, để hỏi được câu như "tiếng còi xe sau tiếng chó sủa".

Cuối cùng, bài công bố DataSED của Fredianelli và cộng sự năm 2025 chưa có mô hình cơ sở, và trong phạm vi nhóm em tra cứu thì chưa thấy ai báo kết quả SED trên bộ này. Vì vậy kết quả của nhóm em, có kèm khoảng tin cậy, có thể làm mốc cho người làm sau.

---

## Slide 24 · 8.3 Đóng góp chính của nhóm (khoảng 1 phút, Tính)

Nếu phải nói gọn phần thật sự của nhóm em, thì đó là một phương pháp nhóm em đề xuất và ba điều nhóm em tìm ra.

*Chỉ vào: cột trái.*

Phương pháp là LBR. Trên tập kiểm tra, F1 theo sự kiện tăng từ 0,1806 lên 0,2965; khoảng tin cậy 95% của hiệu từ +0,0741 đến +0,1593, không chứa 0. Bên trong LBR là cây tăng cường gradient có sẵn; phần của nhóm em là tìm đúng chỗ hỏng rồi sửa ở đó, không phải huấn luyện lại SED.

*Chỉ vào: cột phải.*

Ba điều nhóm em tìm ra. Thứ nhất, 11 đoạn DataSEC trùng với bản ghi DataSED, nhóm em đã loại trước khi chia tập. Thứ hai, 789 sự kiện bị bỏ dù mô hình đã nghe ra với xác suất từ 0,9 trở lên, và đó là lý do nhóm em làm LBR. Thứ ba, độ phủ sự kiện, chứ không phải F1, quyết định mô tả và truy hồi đúng đến đâu.

---

## Slide 25 · 8.4 Kết luận (khoảng 1 phút, Tính)

Em xin tóm tắt lại kết luận.

Câu hỏi 1: học thêm DataSEC không tạo ra khác biệt đo được, hiệu chỉ −0,0029. Câu hỏi 2: ràng buộc đưa ảo giác so với danh sách sự kiện về 0, đổi lại là bỏ sót. Câu hỏi 3: chế độ bổ sung cao hơn chỉ ngữ nghĩa từ +0,041 đến +0,097. Về phát hiện sự kiện, LBR chính nâng F1 từ 0,1806 lên 0,2965.

*Chỉ vào: dòng xám.*

Hạn chế lớn nhất là tập kiểm tra còn nhỏ, chỉ 139 bản ghi, và hệ thống chưa được thử với bản ghi thu tại Việt Nam. Đó cũng là hướng nhóm em muốn phát triển tiếp.

---

## Slide 26 · Cảm ơn (khoảng 15 giây, Tính)

Tóm lại trong một câu: mô tả và câu trả lời đúng đến đâu là do bước phát hiện tìm ra được bao nhiêu sự kiện. Phần trình bày của nhóm em đến đây là kết thúc. Nhóm em xin cảm ơn thầy đã lắng nghe, và rất mong nhận được câu hỏi và góp ý của thầy ạ.

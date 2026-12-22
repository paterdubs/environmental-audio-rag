
# Phần C. Câu hỏi theo slide phụ lục

Slide phụ lục chỉ mở khi được hỏi. Hội đồng hay hỏi lại đúng con số đang hiện trên màn hình, nên mỗi câu dưới đây gắn với một bảng.

## Slide 21–22 · Hai vòng chọn bộ mã hóa

### C1. Hệ mốc chỉ hơn ứng viên thứ hai 0,0029, nhỏ hơn độ lệch chuẩn 0,0562. Sao vẫn chọn?

*[T] · Slide 21 · Mục 4.3; Bảng 4.3*

::: {custom-style="Trả lời"}
Dạ, vì luật chọn đã ghi trước khi có số: lấy ứng viên có F1 micro trung bình cao nhất qua 5 phần của tập phát triển, và chọn xong mới mở tập kiểm tra. Nhóm em giữ đúng luật đó, nhưng không viết hệ mốc "tốt hơn" ứng viên thứ hai, vì chênh 0,0029 nằm trong nhiễu. Bằng chứng nhiễu thật sự lớn: trên tập kiểm tra, BEATs đóng băng (đứng thứ tư trên tập phát triển) đạt micro 0,1817, cao hơn hệ mốc 0,1643, và nhóm em không chọn lại.
:::

**Hỏi tiếp:**

- *"Biết BEATs cao hơn trên tập kiểm tra mà không đổi, có cứng nhắc quá không?"* Đổi sau khi xem tập kiểm tra là chọn mô hình trên tập kiểm tra, và số kiểm tra mất ý nghĩa. Nhóm em báo cả hai số để người đọc thấy.

### C2. "Tổ hợp 3 mô hình" là gì? Sao trộn 6 mô hình hai họ lại thấp hơn?

*[T] · Slide 21 · Mục 4.3; Bảng 4.3*

::: {custom-style="Trả lời"}
Dạ, tổ hợp là lấy trung bình xác suất của nhiều lần huấn luyện cùng cấu hình (khác hạt giống ngẫu nhiên), rồi mới ghép hộp. Trong Bảng 4.3, trộn hai họ bộ mã hóa không giúp: BEATs cùng CNN14 v2 (6 mô hình) đạt 0,2070, thấp hơn BEATs riêng 0,2286; Frame-MobileNet cùng CNN14 v2 đạt 0,2354, thấp hơn hệ mốc 0,2383. Nhóm em ghi nhận kết quả, chưa phân tích nguyên nhân.
:::

### C3. Ở vòng hai, ba ứng viên vượt mốc sàng lọc mà ngoài mẫu lại thua. Giải thích?

*[T] · Slide 22 · Mục 4.3, 6.4; Bảng 4.4*

::: {custom-style="Trả lời"}
Dạ, sàng lọc là so một lần huấn luyện trên tập phát triển với mốc 0,2330; ngoài mẫu là so trên 564 bản ghi. Ba ứng viên (transformer 0,2559, có chưng cất 0,2779, BEATs huấn luyện tiếp 0,2509) đều vượt mốc ở sàng lọc, nhưng ngoài mẫu đều thấp hơn hệ cơ sở 0,2342. Nhóm em hiểu là 134 bản ghi của tập phát triển quá ít để xếp hạng các hệ chênh nhau vài phần trăm. Vì vậy quyết định cuối luôn dựa trên 564 bản ghi, và một ứng viên chỉ thay hệ cơ sở khi khoảng tin cậy của hiệu nằm hẳn trên 0.
:::

### C4. Bản có chưng cất tri thức có khoảng tin cậy [−0,0522; −0,0004]. Nghĩa là nó kém hơn có ý nghĩa?

*[T] · Slide 22 · Bảng 4.4*

::: {custom-style="Trả lời"}
Dạ đúng, đó là ứng viên duy nhất có khoảng tin cậy nằm hẳn dưới 0, tức ngoài mẫu nó kém hơn hệ cơ sở ở mức phân biệt được với nhiễu. Các ứng viên khác có khoảng tin cậy chứa 0. Điều này khớp với kết luận chung: thay bộ mã hóa không cải thiện, có trường hợp còn làm kém đi.
:::

### C5. Sao có ứng viên "dừng ở sàng lọc", có ứng viên "ghi trước, không sàng lọc"?

*[T] · Slide 22 · Mục 4.3*

::: {custom-style="Trả lời"}
Dạ, ứng viên đơn lẻ phải qua sàng lọc trên tập phát triển trước, vì đo ngoài mẫu tốn 5 lần huấn luyện. BiGRU (0,2318) và đầu ra học biên (0,2188) không vượt mốc 0,2330 nên dừng ở đó. Hai tổ hợp với hệ cơ sở thì được ghi vào danh sách ứng viên từ trước, không cần sàng lọc, vì chúng dùng lại các mô hình đã huấn luyện cho ngoài mẫu.
:::

## Slide 23–25 · Bảng kết quả SED

### C6. Hệ mốc không có PSDS ở Bảng 6.6. Sao vậy?

*[P] · Slide 23 · Mục 2.2.3; Bảng 6.6*

::: {custom-style="Trả lời"}
Dạ, PSDS phụ thuộc vào lưới ngưỡng dùng để quét, và hai hệ chỉ so được PSDS khi tính trên cùng một lưới (mục 2.2.3). Bảng 6.6 chỉ ghi PSDS tính trên lưới log cho các hệ đo cùng lưới đó; hệ mốc không có số trên lưới này nên để trống, thay vì đặt cạnh một số tính khác cách.
:::

### C7. Hai điểm của LBR ứng dụng có cùng PSDS 0,3369 / 0,6167. Có nhầm không?

*[P] · Slide 23 · Bảng 6.6*

::: {custom-style="Trả lời"}
Dạ không nhầm. Hai điểm là cùng một mô hình LBR ứng dụng, chỉ khác ngưỡng giữ hộp. PSDS quét toàn bộ dải ngưỡng nên không phụ thuộc điểm làm việc; vì vậy hai dòng có cùng PSDS nhưng khác F1, khác số dự đoán (395 và 668).
:::

### C8. LBR chính tăng F1 theo sự kiện mà F1 theo đoạn lại giảm, từ 0,7260 xuống 0,5965. Vì sao?

*[P] · Slide 24, 29 · Mục 6.4; Bảng 6.7*

::: {custom-style="Trả lời"}
Dạ, hai chỉ số đo hai việc khác nhau. F1 theo sự kiện thưởng việc đặt biên đúng trong 0,2 giây; F1 theo đoạn chỉ hỏi trong từng giây có lớp đó hay không. LBR chính đặt biên khớp hơn nhưng không phát hiện thêm sự kiện thật: độ phủ của nó 0,5108, thấp hơn 0,5351 của hệ cơ sở. Nên nó được điểm ở chỉ số khắt khe về biên và mất điểm ở chỉ số về sự có mặt. Đó là lý do nhóm em có thêm LBR ứng dụng: ở điểm F1, nó cao hơn hệ cơ sở ở cả năm cột của Bảng 6.7.
:::

### C9. Sao hai lần gán nhãn của chính người chỉ đồng thuận 0,5785?

*[P] · Slide 24 · Mục 3.4, 6.5*

::: {custom-style="Trả lời"}
Dạ, DataSED có 8 cặp bản ghi giống hệt nhau được gán nhãn hai lần. Chỉ 67 trên 94 biên lệch không quá 0,2 giây, nên F1 theo sự kiện giữa hai lần gán là 0,5785. Nghĩa là dung sai 0,2 giây chặt hơn độ nhất quán của chính người gán nhãn. Nhóm em gọi 0,5785 là mức đồng thuận quan sát, không coi là trần tuyệt đối, vì mẫu chỉ có 8 cặp. Theo đoạn 1 giây, đồng thuận là 0,7425 và hệ cơ sở đạt 0,7260.
:::

::: {custom-style="Lưu ý"}
Không nói "hệ thống ngang người" hay "đạt 98% con người". Nói: "theo đoạn 1 giây, hệ cơ sở gần mức đồng thuận quan sát trên 8 cặp".
:::

### C10. So với DCASE thì kết quả của nhóm đứng ở đâu?

*[P] · Slide 25 · Mục 6.5; Bảng 6.8*

::: {custom-style="Trả lời"}
Dạ, không so trực tiếp được vì dữ liệu và chỉ số khác nhau, nên bảng chỉ để đặt bối cảnh. Mốc gần về dữ liệu nhất là DCASE 2016 nhiệm vụ 3, ghi âm đời thực: F1 theo sự kiện, chỉ xét thời điểm bắt đầu, từ 0,015 đến 0,081 trên 16 hệ. Mốc gần về chỉ số là DESED của DCASE 2022–2023: PSDS của hệ cơ sở cùng cỡ với của nhóm, nhưng DESED là đoạn 10 giây, 10 lớp, phần lớn tổng hợp. Vì vậy nhóm em không viết "tương đương DCASE".
:::

## Slide 26–30 · LBR chi tiết

### C11. Trần 0,4641 tính thế nào? Sao không phải 1?

*[P] · Slide 26 · Mục 6.4; Bảng 6.5*

::: {custom-style="Trả lời"}
Dạ, trần là thí nghiệm giả định: với mỗi hộp đã ghép một-một với một sự kiện thật, nếu biết trước biên đúng thì sửa biên trong khoảng ±1 giây. Trần chỉ sửa biên, không tạo hộp mới, nên các sự kiện không có hộp nào vẫn bị bỏ sót; vì vậy trần không đến 1. LBR chính đi được khoảng 43% quãng đường từ 0,2342 tới 0,4641.
:::

### C12. Bộ chấm lại đóng góp bao nhiêu so với chỉ tinh chỉnh biên?

*[P] · Slide 26 · Bảng 6.5*

::: {custom-style="Trả lời"}
Dạ, LBR bản 1 chỉ tinh chỉnh biên đạt 0,3043, hiệu +0,0701 so với hệ cơ sở. Thêm bộ chấm lại thành LBR chính 0,3332, hiệu +0,0990. Phần lớn mức tăng đến từ sửa biên; phần còn lại, từ 0,3043 lên 0,3332, đến từ bộ chấm lại: nó giữ lại hộp tốt mà ngưỡng 0,9 bỏ đi và loại hộp báo nhầm.
:::

### C13. Hai ví dụ S-0443 và S-0156 có phải chọn ca đẹp?

*[P] · Slide 10, 27, 28 · Mục 4.5*

::: {custom-style="Trả lời"}
Dạ đúng, slide ghi rõ "ví dụ chọn để minh họa". Ví dụ chỉ để thấy cơ chế: S-0443 cho thấy sửa biên (hộp hệ cơ sở mở sớm 0,1 đến 0,6 giây), S-0156 cho thấy chấm lại. Kết luận dựa trên số tổng hợp ở Bảng 6.5 và 6.6, không dựa trên ví dụ. Cũng có bản ghi LBR làm kém đi, và theo lớp có 2 lớp giảm (Hình 6.3).
:::

::: {custom-style="Lưu ý"}
Theo nhật ký dự án (không có trong báo cáo): chính bản ghi S-0009 ở slide 3 có ít sự kiện khớp hơn khi qua LBR, nên nhóm không dùng nó làm ví dụ LBR. Chỉ nêu nếu bị hỏi "có ca nào LBR làm hỏng không".
:::

### C14. PSDS-1 tăng mà PSDS-2 giảm, nghĩa là gì?

*[P] · Slide 29 · Mục 2.2.3, 6.4*

::: {custom-style="Trả lời"}
Dạ, PSDS-1 nhấn mạnh định vị đúng (đòi chồng lấn cao, tham số 0,7), nên LBR chính tăng nó từ 0,3061 lên 0,3512, khớp với việc LBR sửa biên. PSDS-2 nhấn mạnh tránh nhầm lớp và chỉ đòi chồng lấn thấp (tham số 0,1), và LBR chính giảm nó từ 0,7452 xuống 0,6116. Điều này cùng chiều với độ phủ và F1 theo đoạn: LBR chính giỏi biên hơn nhưng không tìm thêm sự kiện. Cả hai số tính trên cùng lưới ngưỡng log, nên so được.
:::

### C15. Lớp nào giảm, và vì sao?

*[P] · Slide 30 · Mục 6.4; Hình 6.3*

::: {custom-style="Trả lời"}
Dạ, trong 20 lớp có ít nhất 10 sự kiện ở tập kiểm tra, hai lớp giảm là `music` và `propeller_aircrafts`, và giảm nhẹ. Nhóm em chưa phân tích riêng nguyên nhân của hai lớp này. Ba lớp đứng ở 0 cho thấy giới hạn chung: mô hình gốc không sinh hộp đúng lớp thì LBR không có gì để sửa.
:::

## Slide 31–33 · Dữ liệu, phân loại, Câu hỏi 1

### C16. 45.191 cặp ứng viên ở tầng 3, nhóm nghe hết à?

*[P] · Slide 31 · Mục 3.3; Bảng 3.1*

::: {custom-style="Trả lời"}
Dạ không. Tầng 3 so dấu vân tay âm học (hệ số MFCC theo từng giây) bằng độ tương đồng cosine trên đoạn chồng nhau dài nhất, nên sinh rất nhiều cặp chỉ giống nhau trong khoảng ngắn. Nhóm em chỉ coi là trùng khi hai đoạn chồng nhau từ 3 giây trở lên và độ tương đồng từ 0,95; ngưỡng này chọn trên 24 cặp giống hệt nhau (thấp nhất 1,0000) và 5.000 cặp ngẫu nhiên khác lớp (cao nhất 0,9205). Chỉ cặp giữa hai bộ dữ liệu có độ tương đồng từ 0,85 đến 0,95 mới được nghe lại: 35 cặp, kết quả 10 trùng, 1 không chắc, 24 khác nhau.
:::

### C17. Cột "Nhóm trùng" 4873 nghĩa là gì?

*[P] · Slide 31 · Bảng 3.2*

::: {custom-style="Trả lời"}
Dạ, đó là số nhóm dùng khi chia tập: mỗi nhóm gồm các đoạn có liên hệ trùng, đoạn không trùng với ai tự thành một nhóm. Cả nhóm luôn nằm trọn trong một tập, nên hai bản sao không thể rơi vào hai tập khác nhau. DataSED có 687 nhóm cho 717 bản ghi theo cùng nguyên tắc.
:::

### C18. "Khóa tập chia bằng SHA-256" là gì?

*[P] · Slide 31, 38 · Mục 3.3*

::: {custom-style="Trả lời"}
Dạ, sau khi qua cổng kiểm rò rỉ, tệp tập chia được ghi lại mã băm SHA-256. Mỗi lần chạy, công cụ kiểm tra lại mã băm; nếu tệp bị sửa dù một byte thì công cụ dừng. Nhờ vậy mọi số trong báo cáo gắn với đúng một cách chia, không thể lặng lẽ chia lại.
:::

### C19. Phân loại đạt 0,8466 mà SED chỉ 0,30. Sao chênh nhiều vậy?

*[P] · Slide 32 · Mục 6.1, 6.4*

::: {custom-style="Trả lời"}
Dạ, hai bài toán khác nhau. Phân loại chỉ cần gán một nhãn cho một đoạn ngắn đã cắt sẵn. SED phải tìm mọi sự kiện trong bản ghi dài, nhiều âm chồng nhau, và đặt biên đúng trong 0,2 giây. Phần nhận dạng của SED không quá tệ: theo đoạn 1 giây, hệ cơ sở đạt 0,7260. Cái khó là biên.
:::

### C20. Hiệu chuẩn nhiệt độ làm ECE tăng. Sao vẫn báo?

*[P] · Slide 32 · Mục 6.1; Bảng 6.2*

::: {custom-style="Trả lời"}
Dạ, vì đó là kết quả thật. Nhiệt độ T = 1,5681 được chọn trên tập phát triển; áp lên tập kiểm tra thì ECE tăng từ 0,0332 lên 0,0564. Nhóm em báo nguyên văn là kết quả âm tính, không chỉnh lại T trên tập kiểm tra cho số đẹp. Mô hình phân loại chỉ dùng làm bước giữa cho nhánh C, nên kết quả này không ảnh hưởng tới hệ thống cuối.
:::

### C21. Câu hỏi 1 dùng cả p Welch và khoảng tin cậy bootstrap. Sao cần hai cách?

*[P] · Slide 33 · Mục 2.2.7, 6.2; Bảng 6.4*

::: {custom-style="Trả lời"}
Dạ, hai cách trả lời hai câu khác nhau. Kiểm định t Welch so điểm của các lần huấn luyện giữa hai nhánh, tức xét dao động do huấn luyện. Bootstrap ghép cặp lấy mẫu lại theo bản ghi, tức xét dao động do dữ liệu kiểm tra. Ở SED v2, p Welch là 0,6965 và khoảng tin cậy [−0,0254; +0,0199] chứa 0; hai cách cùng kết luận không có khác biệt đo được.
:::

## Slide 34–37 · Câu hỏi 2, Câu hỏi 3, bộ phân tích câu hỏi

### C22. Sao cách ràng buộc bỏ sót 0,081 với LBR ứng dụng, cao hơn hẳn ba hệ kia?

*[P] · Slide 34 · Mục 6.6; Bảng 6.9*

::: {custom-style="Trả lời"}
Dạ, vì danh sách sự kiện của LBR ứng dụng dày hơn nhiều (668 dự đoán so với 345 đến 395 ở các hệ khác). Ngữ pháp ràng buộc chỉ cho mô hình nhắc các sự kiện có trong danh sách và theo đúng thứ tự, nhưng không bắt nhắc đủ, nên danh sách càng dày thì càng nhiều sự kiện bị bỏ qua. Cách ràng buộc + phủ buộc nhắc đủ mọi lớp nên bỏ sót bằng 0 với cả bốn hệ.
:::

### C23. Trích đúng nhãn gốc của LBR ứng dụng chỉ 0,712, thấp hơn ba kho kia. Có đáng lo?

*[T] · Slide 35 · Mục 6.7; Bảng 6.10*

::: {custom-style="Trả lời"}
Dạ, đó là cái giá của độ phủ. LBR ứng dụng giữ nhiều hộp hơn, và độ chính xác theo giao nhau 0,7812 nghĩa là hơn một phần năm số hộp không chồng lên sự kiện thật nào. Khi một hộp báo nhầm được dùng làm bằng chứng thì trích dẫn đó không khớp nhãn gốc. Đổi lại, kho này trả lời được 95 trên 97 câu và nDCG@10 kết hợp 0,670. Ứng dụng chấp nhận đánh đổi này vì người dùng nghe lại được từng bằng chứng.
:::

### C24. "Chỉ lọc" khác "kết hợp" thế nào?

*[T] · Slide 35 · Mục 4.7*

::: {custom-style="Trả lời"}
Dạ, cả hai chỉ trả bản ghi thỏa mọi điều kiện. Chỉ lọc xếp theo lúc xuất hiện của lớp được hỏi; kết hợp xếp theo độ gần nghĩa giữa câu hỏi và tài liệu của bản ghi. Chỉ ngữ nghĩa thì không lọc, chỉ xếp theo độ gần nghĩa.
:::

### C25. Vì sao bộ phân tích câu hỏi đúng hoàn toàn trên câu diễn đạt lại (0,925) cao hơn câu theo mẫu (0,855)?

*[T] · Slide 37 · Mục 6.7; Bảng 6.11*

::: {custom-style="Trả lời"}
Dạ, hai tập khác nhau về cỡ và thành phần: tập theo mẫu có 200 câu, tập diễn đạt lại chỉ 40 câu. Lỗi tập trung ở điều kiện thời gian: tập theo mẫu đúng điều kiện thời gian 0,767, thường do đảo vai trò hai sự kiện a và b. Nhóm em không so hai con số này như một kết luận, chỉ dùng để biết loại lỗi chính; vì vậy giao diện cho người dùng sửa thẻ bộ lọc trước khi tìm.
:::

## Slide 38–40 · Mục tiêu, đóng góp, văn liệu

### C26. Hai mục tiêu "Đạt một phần". Như vậy khóa luận chưa hoàn thành?

*[P] · Slide 38 · Mục 7.2; Bảng 7.1*

::: {custom-style="Trả lời"}
Dạ, nhóm em tự đánh giá theo bằng chứng. Mục tiêu 3 (SED và tinh chỉnh biên): LBR chính đạt 0,2965, khoảng 51% mức đồng thuận theo sự kiện, nên định vị biên vẫn là nút thắt. Mục tiêu 6 (truy hồi kết hợp): chế độ kết hợp thấp hơn chỉ ngữ nghĩa ở ba kho, dù chế độ bổ sung cao hơn cả hai. Năm mục tiêu còn lại đạt, trong đó mục tiêu 4 đạt với kết quả âm tính. Nhóm em thấy ghi "đạt một phần" đúng hơn là ghi "đạt" rồi để hội đồng tự phát hiện.
:::

### C27. Trên sơ đồ đóng góp, phần nào thật sự là của nhóm?

*[P, T] · Slide 39 · Mục 1.5; Bảng 1.3*

::: {custom-style="Trả lời"}
Dạ, mô hình và thư viện (Frame-MobileNet, cSEBB, BGE-M3, Qwen, PostgreSQL, pgvector) là của người khác; phần của nhóm là các ô có màu. Bảng 1.3 ghi sáu đóng góp và nói rõ mức của từng cái. LBR (đóng góp 5) là phần nhóm em đề xuất và là đóng góp chính. Bộ chỉ số đo bám sát (2), kiểm trùng giữa hai bộ dữ liệu (3) và RAG có điều kiện thời gian giữa hai sự kiện (4) đã có công trình gần, nên báo cáo gọi là áp dụng và mở rộng. Bộ sinh không ảo giác (1) có được nhờ cấu tạo của ngữ pháp, còn giao thức đánh giá (6) là quy trình, không phải phương pháp mới.
:::

### C28. So với nghiên cứu gần nhất, nhóm thêm được gì?

*[P] · Slide 40 · Mục 2.3, 2.5, 2.6, 2.8*

::: {custom-style="Trả lời"}
Dạ, theo bốn mảng. Biên sự kiện: Ebbers 2024 đặt biên bằng luật cố định, Schmid 2026 học biên trong mô hình và phải huấn luyện lại; nhóm em học sửa biên sau mô hình, không huấn luyện lại. Ảo giác mô tả: ECHO và TAC đo sau khi sinh; nhóm em chặn lúc sinh và kiểm cả thời gian, thứ tự. Kiểm trùng: Weck & Serra kiểm trong một bộ, Wijngaard khảo sát nhiều bộ; nhóm em kiểm giữa DataSEC và DataSED và nghe lại 35 cặp. RAG sự kiện: LA-RAG lọc theo cửa sổ thời gian; nhóm em thêm điều kiện quan hệ giữa hai sự kiện. Riêng DataSED, bài gốc không báo mô hình cơ sở nào, và trong phạm vi tra cứu nhóm em không thấy công trình nào báo kết quả SED theo sự kiện trên bộ này; số của nhóm, có khoảng tin cậy, là một mốc để người sau so.
:::

::: {custom-style="Lưu ý"}
Không dùng chữ "đầu tiên" hay "lần đầu": báo cáo cố ý tránh. Luôn kèm "trong phạm vi tra cứu" (mục 2.8 ghi phạm vi tra cứu ở mức khóa luận).
:::

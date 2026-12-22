
# Phần B. Câu hỏi theo từng slide chính

Phần này đi theo thứ tự slide. Câu nào đã có ở Phần A thì chỉ ghi số câu để tra.

## Slide 3 · Bài toán và câu hỏi nghiên cứu

### B1. Câu mô tả và câu trả lời trên slide có phải do hệ thống sinh ra không?

*[P] · Slide 3, 4 · Mục 4.6; Hình 4.8*

::: {custom-style="Trả lời"}
Dạ không. Như ghi dưới hình, câu mô tả và câu trả lời trên slide là minh họa, viết từ nhãn gốc của bản ghi S-0009 để thầy cô thấy ba đầu ra. Mô tả thật trong ứng dụng được gộp theo lớp, mỗi lớp một mệnh đề, ví dụ "Phát hiện: tiếng chim, 2 lần, 0,0–20,0 giây."; lớp có điểm thấp thì ghi "Có thể có (độ tin cậy thấp)".

Còn mô tả thật mà hệ mốc sinh cho chính S-0009 nằm ở Hình 4.8: câu hợp lệ theo ba ràng buộc, nhưng đặt tiếng máy bay phản lực sai chỗ và bỏ qua bốn sự kiện. Nhóm em đưa ví dụ đó vào báo cáo để cho thấy mô tả chỉ đúng tới mức SED đúng.
:::

### B2. Đầu vào có giới hạn gì?

*[T] · Slide 3 · Mục 4.3 (bước 1.1), Bảng 5.1*

::: {custom-style="Trả lời"}
Dạ, hệ thống nhận tệp WAV, FLAC, OGG hoặc MP3, không quá 50 MB và không dài quá 600 giây. Tệp được đổi về đơn kênh 16 kHz như lúc huấn luyện. Hệ thống tính mã băm SHA-256; tệp đã có trong kho thì trả lại bản ghi cũ thay vì phân tích lại. Xử lý theo lô: tải cả tệp lên rồi mới phân tích, chưa xử lý luồng âm thanh liên tục.
:::

**Hỏi tiếp:** *"Bản ghi dài một tiếng thì sao?"* Hiện bị từ chối vì quá 600 giây; về kỹ thuật có thể cắt thành nhiều tệp, nhưng nhóm em chưa làm và chưa đo.

### B3. Vì sao chọn ba câu hỏi nghiên cứu này?

*[P] · Slide 3 · Mục 1.4; Bảng 1.2*

::: {custom-style="Trả lời"}
Dạ, mỗi câu gắn với một rủi ro của từng chức năng. Câu hỏi 1 gắn với phát hiện: hai bộ dữ liệu cùng lĩnh vực nên học thêm trên DataSEC có thể giúp, nhưng phải đo mới biết. Câu hỏi 2 gắn với sinh mô tả: mô hình ngôn ngữ có thể nhắc nguồn âm không có thật, nên cần đo ràng buộc giảm ảo giác bao nhiêu và cái giá là gì. Câu hỏi 3 gắn với truy vấn: lọc điều kiện thì đúng điều kiện nhưng có thể bỏ sót, tìm theo nghĩa thì linh hoạt nhưng không bảo đảm điều kiện, nên cần đo kết hợp có tốt hơn không. Ba câu ứng với mục tiêu (4), (5), (6) trong bảy mục tiêu.
:::

### B4. Phát hiện sự kiện âm thanh khác phân loại âm thanh thế nào?

*[T] · Slide 3, 4 · Mục 2.1*

::: {custom-style="Trả lời"}
Dạ, phân loại trả lời "đoạn này là âm gì", mỗi đoạn một nhãn, như DataSEC. Phát hiện sự kiện trả lời "cái gì xảy ra và khi nào": với một bản ghi dài, đầu ra là danh sách sự kiện, mỗi sự kiện có lớp, lúc bắt đầu, lúc kết thúc. Trong môi trường thật nhiều nguồn kêu cùng lúc, nên SED đa âm cho phép nhiều sự kiện chồng nhau. Về mô hình, phân loại dùng softmax chọn một lớp; SED dùng sigmoid cho từng lớp tại từng khung, nên mỗi khung có thể có nhiều lớp.
:::

## Slide 4 · Ba chức năng chính

### B5. Nếu bước phát hiện sai thì hai bước sau thế nào?

*[P] · Slide 4, 18 · Mục 1.6, 6.6, 6.7, 6.8*

::: {custom-style="Trả lời"}
Dạ, lỗi lan theo, và đó chính là luận điểm của đề tài. Bộ sinh mô tả có ràng buộc không tự thêm nguồn âm, bộ lọc chỉ trả bản ghi có sự kiện đã lưu, nên cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Vì vậy nhóm em luôn chấm mô tả hai lần: so với danh sách sự kiện dự đoán (đo lỗi của riêng bộ sinh) và so với nhãn gốc (đo độ đúng với âm thanh thật). So với danh sách dự đoán, cách có ràng buộc không ảo giác; so với nhãn gốc, mọi cách sinh vẫn bỏ sót khoảng 34% đến 42% số lớp có thật.
:::

### B6. Sao không sinh mô tả thẳng từ âm thanh bằng mô hình âm thanh–ngôn ngữ lớn?

*[P] · Slide 4, 40 · Mục 2.5*

::: {custom-style="Trả lời"}
Dạ, có những hệ làm như vậy, ví dụ TAC (2026) sinh mô tả kèm mốc thời gian trực tiếp từ âm thanh. Nhóm em chọn sinh từ dòng thời gian sự kiện vì muốn mô tả kiểm được bằng máy: mỗi nguồn âm được nhắc phải có một sự kiện làm bằng chứng, nên ảo giác định nghĩa được chính xác và đếm được bằng luật. Với mô hình sinh thẳng từ âm thanh, muốn đo ảo giác phải dùng thêm một mô hình chấm, như TAC làm. Nhóm em chưa chạy mô hình âm thanh–ngôn ngữ nào để so trên DataSED; đó là hạn chế.
:::

## Slide 5 · Độ đo

### B7. Vì sao số chính là F1 theo sự kiện, không phải F1 theo đoạn? Dung sai 0,2 giây lấy từ đâu?

*[P] · Slide 5 · Mục 2.2.1, 2.2.2*

::: {custom-style="Trả lời"}
Dạ, vì đề tài cần biết sự kiện bắt đầu và kết thúc lúc nào, mà F1 theo đoạn 1 giây không phạt lệch biên dưới 1 giây. F1 theo sự kiện đòi mỗi dự đoán khớp một sự kiện thật cùng lớp: biên đầu lệch tối đa 0,2 giây, biên cuối lệch tối đa 0,2 giây hoặc 20% độ dài sự kiện, lấy số lớn hơn. Đây là cấu hình chuẩn của thư viện sed_eval theo Mesaros và cộng sự (2016), thư viện dùng trong các thử thách DCASE; nhóm em không tự viết lại chỉ số. Báo cáo vẫn báo kèm F1 theo đoạn, F1 với dung sai 1 giây và độ phủ sự kiện ở Bảng 6.7.
:::

**Hỏi tiếp:** *"Sự kiện dài 6 giây thì dung sai cuối bao nhiêu?"* 1,2 giây (20% của 6 giây).

### B8. Micro và macro khác gì? Tại sao chọn hệ bằng micro?

*[P] · Slide 5 · Mục 2.2.2*

::: {custom-style="Trả lời"}
Dạ, micro cộng dồn số đúng, số báo nhầm và số bỏ sót của mọi lớp rồi mới tính F1, nên lớp nhiều sự kiện chi phối. Macro tính F1 từng lớp rồi lấy trung bình, nên lớp hiếm nặng ngang lớp phổ biến. Báo cáo nêu cả hai: LBR chính đạt micro 0,2965 và macro 0,2356. Việc chọn hệ dùng micro vì luật chọn đã ghi trước bằng micro, và micro ít dao động hơn trên tập phát triển nhỏ. Theo quy ước của sed_eval, lớp mà hệ không dự đoán lần nào bị bỏ khỏi trung bình macro; báo cáo có ghi điều này.
:::

### B9. Khoảng tin cậy 95% tính thế nào? Sao lấy mẫu theo bản ghi?

*[P] · Slide 5 · Mục 2.2.7*

::: {custom-style="Trả lời"}
Dạ, nhóm em dùng bootstrap ghép cặp theo bản ghi. Mỗi lần lặp, lấy có hoàn lại 139 bản ghi, cộng dồn số đúng, nhầm, sót của cả hai hệ trên đúng mẫu đó rồi tính hiệu F1. Lặp 1.000 lần; khoảng tin cậy 95% là phân vị 2,5% và 97,5% của các hiệu. Ghép cặp nghĩa là hai hệ được chấm trên cùng mẫu bản ghi, nên khác biệt do bản ghi khó dễ bị trừ đi. Lấy mẫu theo bản ghi chứ không theo sự kiện vì các sự kiện trong một bản ghi phụ thuộc nhau. Luật của nhóm: hiệu có khoảng tin cậy chứa 0 thì không gọi là cải thiện.
:::

**Hỏi tiếp:** *"1.000 lần có đủ không?"* Với mục đích xem khoảng tin cậy có chứa 0 không thì đủ, vì các hiệu chính nằm xa 0 (cận dưới +0,0741); nhóm em không thử số lần lặp khác.

### B10. Độ phủ sự kiện khác độ đầy đủ (recall) thế nào?

*[P] · Slide 5, 16 · Mục 2.2.3; Hình 2.1*

::: {custom-style="Trả lời"}
Dạ, độ phủ sự kiện là một dạng recall nhưng dễ hơn. Recall trong F1 theo sự kiện đòi khớp biên 0,2 giây. Độ phủ chỉ đòi các dự đoán cùng lớp phủ ít nhất 10% thời lượng của sự kiện thật, theo tiêu chí GTC của Bilen và cộng sự (2020). Ví dụ ở slide 5: dự đoán bắt đầu muộn 0,7 giây trên sự kiện 6 giây thì F1 tính là một lần bỏ sót cộng một lần báo nhầm, nhưng độ phủ vẫn tính là đã phát hiện. Đi kèm là độ chính xác theo giao nhau: trong các hộp hệ báo, bao nhiêu hộp chồng ít nhất 10% lên sự kiện thật cùng lớp.
:::

### B11. PSDS là gì? PSDS-1 khác PSDS-2 thế nào?

*[P] · Slide 23, 29 · Mục 2.2.3*

::: {custom-style="Trả lời"}
Dạ, PSDS là điểm phát hiện âm thanh đa âm. Nó không gắn với một ngưỡng mà quét cả dải ngưỡng: ở mỗi ngưỡng tính tỷ lệ sự kiện được phát hiện và số báo nhầm mỗi giờ, rồi lấy diện tích dưới đường cong đó, chuẩn hóa về 0 đến 1, có phạt hệ chỉ tốt ở vài lớp. PSDS-1 đòi mức chồng lấn cao (tham số 0,7) nên nhấn mạnh định vị đúng; PSDS-2 chỉ đòi chồng lấn thấp (tham số 0,1) nhưng phạt nhầm lớp, nên nhấn mạnh tránh nhầm lớp. Hai hệ chỉ so được PSDS khi tính trên cùng một lưới ngưỡng; vì vậy Bảng 6.6 ghi rõ PSDS tính trên lưới log.
:::

### B12. nDCG@10 là gì? Sao không dùng độ chính xác ở 10 kết quả đầu?

*[T] · Slide 5, 35 · Mục 2.2.6*

::: {custom-style="Trả lời"}
Dạ, nDCG@10 đo thứ tự của 10 kết quả đầu: bản ghi liên quan đứng càng cao càng được nhiều điểm, chia cho điểm của thứ tự lý tưởng nên nằm trong 0 đến 1. Ví dụ trên slide 5: kết quả đúng nằm ở đầu danh sách thì điểm cao. Độ chính xác ở 10 kết quả đầu không phân biệt bản ghi đúng đứng thứ nhất hay thứ mười, còn với người dùng thì kết quả đầu quan trọng hơn. Bản ghi liên quan được tính từ nhãn gốc theo đúng nghĩa của bộ lọc, và chỉ tính trên 97 câu truy vấn có ít nhất một bản ghi liên quan.
:::

### B13. Ảo giác và bỏ sót của mô tả đo thế nào?

*[P] · Slide 5, 34 · Mục 2.2.5*

::: {custom-style="Trả lời"}
Dạ, nhóm em dùng một từ điển cụm từ để tìm các lần mô tả nhắc tới nguồn âm. Ảo giác là tỷ lệ lần nhắc mà lớp không có trong danh sách sự kiện; bỏ sót là tỷ lệ lớp có trong danh sách mà mô tả không nhắc. Ví dụ: danh sách có tiếng chim và còi báo động, mô tả viết "tiếng chim hót, rồi một chiếc xe chạy qua" thì "xe" là ảo giác và còi bị bỏ sót. Ngoài ra còn ba cờ: thêm bối cảnh (như "buổi sáng yên bình"), dùng từ cấm (như "nguy hiểm"), và gọi tên quá cụ thể (như "tiếng súng" khi lớp chỉ là sấm, pháo hoặc súng).
:::

**Hỏi tiếp:** *"Từ điển có đáng tin không?"* Đối chiếu với một người đọc trên 60 mô tả: độ chính xác 0,896, độ đầy đủ 0,936. Khi cố tình chèn nguồn âm sai, bộ đo bắt được 1859/1860 ca nếu nguồn âm thuộc 21 lớp nhưng chỉ 62% nếu nằm ngoài hệ lớp; vì vậy ảo giác của cách viết tự do là cận dưới.

## Slide 6 · Học chuyển giao

### B14. Sao so nhánh C với nhánh B mà không so với nhánh A?

*[P] · Slide 6 · Mục 1.4, 6.2*

::: {custom-style="Trả lời"}
Dạ, vì câu hỏi là học thêm trên DataSEC có giúp hay không. Nhánh B và C đều bắt đầu từ AudioSet, chỉ khác ở chỗ C học thêm phân loại trên DataSEC trước. So C với B thì phần khác biệt chỉ còn là tác dụng của DataSEC. Nếu so C với A, nhánh học từ đầu, thì hiệu gồm cả tác dụng của AudioSet, không tách được. Nhánh A vẫn có để cho thấy tiền huấn luyện nói chung giúp rõ: 0,0360 so với 0,0621 của nhánh B.
:::

### B15. Mô hình học trên AudioSet có thể đã nghe dữ liệu kiểm tra?

*[P] · Slide 6 · Mục 2.4, 7.3*

::: {custom-style="Trả lời"}
Dạ, rủi ro này có thật và nhóm em không định lượng được. Bài báo của DataSEC và DataSED cho biết một phần âm thanh lấy từ Freesound và AudioSet, nên mô hình tiền huấn luyện trên AudioSet có thể đã nghe một phần âm thanh gốc. Nhóm em không có danh sách nguồn từng tệp để loại trừ. Báo cáo ghi điều này ở mục 2.4 và trong hạn chế. Phần kiểm được thì nhóm em đã kiểm: trùng giữa DataSEC và DataSED.
:::

### B16. Nhãn yếu và nhãn mạnh khác nhau thế nào?

*[P] · Slide 6, 7 · Mục 2.1*

::: {custom-style="Trả lời"}
Dạ, nhãn yếu chỉ cho biết đoạn có lớp nào, không cho biết lúc nào; DataSEC có nhãn theo đoạn. Nhãn mạnh ghi khoảng thời gian của từng sự kiện; DataSED có nhãn mạnh nên dùng để huấn luyện và đo SED. Nhãn mạnh tốn công hơn và khó nhất quán hơn, vì biên của âm thanh môi trường thường mờ, ví dụ tiếng xe to dần rồi nhỏ dần.
:::

## Slide 7 · Dữ liệu

### B17. Bài báo ghi DataSEC có 4.292 tệp, sao các em có 5.048?

*[P] · Slide 7 · Mục 3.1*

::: {custom-style="Trả lời"}
Dạ, nhóm em dùng bản 3 trên Zenodo, có 5.048 tệp, do lỗi thừa tệp ở lớp Music; lỗi này được sửa ở bản 4. Khi phát hiện, tập chia đã khóa và các thí nghiệm đã chạy, nên nhóm em giữ bản 3, đo mọi thống kê trực tiếp từ tệp tải về, và ghi vào hạn chế. Chạy lại Câu hỏi 1 với bản 4 nằm trong hướng phát triển.
:::

### B18. Dữ liệu lệch lớp nặng, các em xử lý thế nào?

*[T] · Slide 7 · Mục 3.1, 4.2, 4.3; Hình 3.1*

::: {custom-style="Trả lời"}
Dạ, ở DataSEC, `voices` và `music` chiếm 57,5% số tệp, lớp nhỏ nhất chỉ 50 tệp. Khi huấn luyện mô hình phân loại, nhóm em lấy mẫu cân bằng giữa các lớp. Ở SED, hàm mất mát entropy chéo nhị phân có trọng số cho khung có sự kiện, chặn ở 10. Khi báo kết quả, nhóm em báo cả macro để lớp hiếm không bị che, và F1 từng lớp ở Hình 6.3; lớp con có dưới 10 mẫu kiểm tra chỉ báo bằng số tuyệt đối.
:::

### B19. Sao không tự thu dữ liệu tại Việt Nam?

*[P] · Slide 18 · Mục 7.3, 7.4*

::: {custom-style="Trả lời"}
Dạ, vì nhãn mạnh rất tốn công: phải nghe và đánh dấu biên từng sự kiện, mà ngay cả nhãn của DataSED gán hai lần cũng chỉ khớp 0,5785. Trong thời gian khóa luận, nhóm em chọn dữ liệu công bố để có nhãn chuẩn và tái lập được. Thu bản ghi tại Việt Nam là hướng phát triển ưu tiên nhất: kiểm định tính trước, rồi gán nhãn một tập nhỏ.
:::

### B20. Giấy phép dữ liệu có cho phép dùng không?

*[P] · Mục 3.1*

::: {custom-style="Trả lời"}
Dạ, hai bộ theo giấy phép CC BY-NC-SA 4.0: được dùng cho nghiên cứu, phải ghi nguồn, không dùng thương mại, sản phẩm phái sinh phải cùng giấy phép. Vì vậy nhóm em không phát hành trọng số mô hình.
:::

### B21. Tập chia thế nào? Sao tập kiểm tra là 139 chứ không phải 142?

*[P] · Slide 31 · Mục 3.3, 3.4; Bảng 3.2*

::: {custom-style="Trả lời"}
Dạ, DataSED chia 60/20/20 theo bản ghi: 438, 137, 142. Chia theo nhóm trùng nên bản ghi giống nhau luôn cùng một tập. Bản nhãn đa âm chỉ phủ 703 trên 717 bản ghi: 14 bản ghi lớp `wind_turbine` không có nhãn đa âm nhưng vẫn nằm trong tập chia. Vì tập chia đã khóa, nhóm em không chia lại mà chỉ chấm trên bản ghi có nhãn: tập phát triển còn 134, tập kiểm tra còn 139. Một số kết quả cũ của SED v1, v2 chấm trên cả 142 bản ghi; báo cáo ghi rõ khi trích.
:::

## Slide 8 · Kiến trúc tổng quan

### B22. Giải thích nhanh sơ đồ: một tệp đi qua hệ thống thế nào?

*[T] · Slide 8 · Hình 1.2, 4.1; Bảng 4.1*

::: {custom-style="Trả lời"}
Dạ, khung trên là phần huấn luyện, chạy một lần trên GPU để học và khóa tham số: chia tập, huấn luyện năm mô hình Frame-MobileNet, sinh dự đoán ngoài mẫu, chọn tham số cSEBB, học LBR, rồi đánh giá cuối trên tập kiểm tra giữ riêng. Tham số đã khóa đi theo mũi tên nét đứt xuống phần phục vụ.

Khi người dùng tải tệp lên: tệp được kiểm và chuẩn hóa, cắt cửa sổ 10 giây trượt 5 giây, qua năm mô hình, lấy trung bình, ghép cửa sổ thành ma trận xác suất cho cả bản ghi; cSEBB tạo hộp, LBR dời biên và chấm lại, ra dòng thời gian. Dòng thời gian rẽ hai nhánh: sinh mô tả, và vào tài liệu truy hồi. Tài liệu được nhúng bằng BGE-M3, rồi tất cả ghi vào kho. Khi người dùng hỏi: câu hỏi rẽ hai nhánh, mô hình ngôn ngữ cho bộ lọc, BGE-M3 cho vector; hai nhánh hợp ở bước truy hồi trong kho, rồi ghép bằng chứng và viết câu trả lời.
:::

**Hỏi tiếp:** Tài liệu `report/giai_thich_hai_so_do.docx` giải thích từng ô của Hình 1.2 và từng phép tính của Hình 4.1 với số thật trên bản ghi S-0574; dùng tài liệu đó khi thầy hỏi chi tiết một ô.

### B23. Sao phát hiện và sinh mô tả chung một khối, hỏi đáp tách riêng?

*[T] · Slide 8 · Mục 1.7*

::: {custom-style="Trả lời"}
Dạ, vì hai chức năng đầu chạy liền nhau mỗi khi tải tệp lên: dòng thời gian của bước phát hiện là đầu vào của bước sinh mô tả, và kết quả được ghi vào kho trong cùng một giao dịch. Hỏi đáp chạy vào lúc khác, mỗi khi người dùng đặt câu hỏi, và đọc kho chứa nhiều bản ghi đã tải trước đó. Hai khối chỉ gặp nhau ở kho sự kiện.
:::

### B24. Các ký hiệu trên sơ đồ nghĩa là gì?

*[T] · Slide 8 · Mục 1.7*

::: {custom-style="Trả lời"}
Dạ, hộp vàng nhạt có tham số học được hoặc đã chọn rồi khóa; hộp xám là phép tính cố định. Hộp viền đậm là LBR, phần nhóm em đề xuất. Chấm tròn đặc là chỗ một đầu ra rẽ thành hai nhánh. Mũi tên nét đứt là tham số đã khóa nạp từ phần huấn luyện xuống phần phục vụ. Chữ R, A, G ở góc hộp là ba khâu của RAG: truy hồi, ghép bằng chứng, sinh câu trả lời. Hình gộp các bước phụ; Chương 4 đánh số đầy đủ từng bước.
:::

### B25. Khi người dùng tải tệp lên, mô hình có học thêm không?

*[T] · Slide 8 · Mục 4.1*

::: {custom-style="Trả lời"}
Dạ không. Phần ngoại tuyến chạy một lần để học và khóa mọi tham số; khi phục vụ, hệ thống chỉ dùng tham số đã khóa. Mô hình LBR được ghi mã băm SHA-256 vào manifest, và khi nạp, hệ thống từ chối tệp có mã băm khác. Nhờ tách như vậy có thể đổi điểm vận hành (ngưỡng, cSEBB, LBR) mà không huấn luyện lại mô hình.
:::

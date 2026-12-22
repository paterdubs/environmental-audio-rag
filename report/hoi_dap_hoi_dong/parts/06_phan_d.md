
# Phần D. Câu hỏi chung kết hợp với báo cáo

Đây là các câu hội đồng thường hỏi khi lật báo cáo chứ không nhìn slide: phương pháp đánh giá, lựa chọn mô hình, RAG, ứng dụng thực tế, quá trình làm. Con số có nhãn "(nhật ký dự án)" hay "(ADR)" không có trong báo cáo; chỉ dùng khi bị hỏi sâu.

## Đánh giá và thống kê

### D1. Sao không báo một con số mà phải chạy nhiều lần?

*[P] · Mục 2.2.7, 6.2*

::: {custom-style="Trả lời"}
Dạ, vì huấn luyện trên GPU không cho kết quả giống hệt nhau giữa hai lần chạy cùng cấu hình. Ở SED v1, nhánh C trải từ 0,0472 đến 0,0660, phủ trọn khoảng của nhánh B (0,0557 đến 0,0651). Nếu chỉ chạy mỗi nhánh một lần, nhóm em có thể kết luận ngược chiều tùy lần chạy. Vì vậy mọi so sánh giữa hai cấu hình huấn luyện dùng nhiều lần chạy, và hiệu nhỏ hơn dao động giữa các lần chạy không được gọi là cải thiện.
:::

### D2. Khoảng tin cậy bootstrap lấy mẫu theo gì? Sao không theo sự kiện?

*[P] · Mục 2.2.7*

::: {custom-style="Trả lời"}
Dạ, lấy mẫu lại theo bản ghi, 1.000 lần, khoảng 95% là phân vị 2,5% và 97,5%. Không theo sự kiện vì các sự kiện trong một bản ghi phụ thuộc nhau: cùng micro, cùng cảnh, cùng người gán nhãn. Lấy theo sự kiện sẽ coi chúng độc lập và cho khoảng tin cậy hẹp quá mức. Với truy hồi, đơn vị lấy mẫu là câu truy vấn.
:::

### D3. So nhiều cấu hình như vậy mà không hiệu chỉnh so sánh bội?

*[P] · Mục 6.8*

::: {custom-style="Trả lời"}
Dạ đúng, khoảng tin cậy không hiệu chỉnh cho việc so nhiều lần, và báo cáo ghi điều này ở mục 6.8. Bù lại, chỉ so sánh LBR chính với hệ cơ sở được định trước làm so sánh chính. Khoảng tin cậy của nó [+0,0741; +0,1593] cách 0 khá xa, nên dù hiệu chỉnh chặt hơn thì kết luận nhiều khả năng vẫn giữ; còn các so sánh khác nhóm em chỉ dùng để mô tả.
:::

### D4. Tập phát triển dự báo tập kiểm tra tốt không?

*[T] · Mục 6.8*

::: {custom-style="Trả lời"}
Dạ không tốt: ở vòng chọn hệ mốc, tương quan hạng Spearman giữa thứ hạng trên tập phát triển và trên tập kiểm tra chỉ 0,62. Đó là lý do nhóm em chuyển sang chọn trên dự đoán ngoài mẫu 564 bản ghi. Với LBR chính, hiệu ngoài mẫu và hiệu trên tập kiểm tra cùng hướng, nên ít khả năng là quá khớp.
:::

### D5. Làm sao chắc không có rò rỉ nhãn khi LBR học trên chính dự đoán ngoài mẫu?

*[P] · Mục 4.5*

::: {custom-style="Trả lời"}
Dạ, có hai lớp bảo vệ. Một, dự đoán đầu vào của LBR là ngoài mẫu: mỗi bản ghi được dự đoán bởi mô hình chưa học nó. Hai, LBR được đánh giá bằng học chéo lồng nhau: mô hình LBR dùng để chấm một phần không được học trên phần đó, kể cả ngưỡng. Số ngoài mẫu 0,3332 là số của học chéo. Cuối cùng, LBR được khóa trước rồi đo trên tập kiểm tra, cho +0,1159.
:::

## Mô hình phát hiện

### D6. Mô hình SED nhận gì, trả gì, học thế nào?

*[T] · Mục 4.1, 4.3; Hình 4.1*

::: {custom-style="Trả lời"}
Dạ, âm thanh được đưa về 16 kHz, cắt cửa sổ 10 giây (160.000 mẫu), trượt mỗi bước 5 giây. Mỗi cửa sổ thành phổ log-mel, qua Frame-MobileNet ra 21 xác suất cho mỗi bước 40 ms. Các cửa sổ chồng nhau được ghép bằng trung bình có trọng số tam giác, rồi lấy trung bình năm mô hình (mỗi phần dữ liệu một mô hình) thành ma trận xác suất của cả bản ghi. Mô hình học bằng entropy chéo nhị phân có trọng số cho khung có sự kiện, với Mixup và FilterAugment.
:::

**Hỏi tiếp:**

- *"Sao dùng sigmoid, không dùng softmax?"* Vì nhiều âm có thể vang cùng lúc: mỗi lớp có xác suất độc lập từ 0 đến 1, không buộc tổng bằng 1.
- *"Sao trọng số tam giác?"* Khung ở giữa cửa sổ có đủ ngữ cảnh hai phía nên đáng tin hơn khung ở rìa; trọng số tam giác cho khung giữa nặng hơn.
- *"Năm mô hình thì chậm gấp năm?"* Đúng là suy luận năm lần; trên CPU, một bản ghi vẫn có trung vị 3,89 giây vì Frame-MobileNet chỉ 3,0 triệu tham số.

### D7. Vì sao chia hệ thống thành nhiều bước thay vì một mô hình đầu cuối?

*[P, T] · Mục 4.1*

::: {custom-style="Trả lời"}
Dạ, vì mỗi bước kiểm được riêng. Có dòng thời gian sự kiện ở giữa thì mô tả và câu trả lời đều truy được về một sự kiện cụ thể; đo được lỗi nằm ở bước nào (chính nhờ vậy mới tìm ra 789 sự kiện bị bỏ ở bước ghép hộp); và thay được một bước mà không huấn luyện lại bước khác, như LBR thêm sau mô hình. Cái giá là lỗi của SED lan xuống hai bước sau; báo cáo đo điều này ở mục 6.6 và 6.7.
:::

### D8. Nhãn của bạn gán ra sao? Nhóm có tự gán nhãn không?

*[P] · Mục 3.1, 3.4*

::: {custom-style="Trả lời"}
Dạ, nhóm em không gán nhãn mới; dùng nhãn công bố của hai bộ dữ liệu. DataSEC có nhãn theo đoạn lấy từ cây thư mục; DataSED có nhãn theo sự kiện với lúc bắt đầu và kết thúc. Nhóm em không sửa nhãn gốc; chỗ nghi ngờ (như 14 bản ghi thiếu nhãn đa âm, hay hai lần gán nhãn lệch nhau) được ghi lại và xử lý bằng quy tắc đánh giá, không sửa dữ liệu.
:::

## RAG và mô hình ngôn ngữ

### D9. Vì sao chọn BGE-M3?

*[T] · Mục 2.6, 4.7*

::: {custom-style="Trả lời"}
Dạ, vì người dùng hỏi được bằng tiếng Việt hoặc tiếng Anh trên cùng một kho. BGE-M3 là mô hình nhúng đa ngữ, đưa câu hỏi tiếng Việt và tài liệu tiếng Anh vào cùng không gian 1024 chiều. Phương án dịch câu hỏi sang tiếng Anh trước thì dễ dịch sai thuật ngữ âm học; theo ghi chép quyết định, máy dịch từng đổi "horn" thành "sừng" và "train" thành "huấn luyện" (ADR).
:::

### D10. Sao dùng PostgreSQL + pgvector mà không dùng FAISS, Milvus hay Chroma?

*[T] · Mục 4.7, 5.2*

::: {custom-style="Trả lời"}
Dạ, vì điều kiện "A trước B" là phép nối giữa các sự kiện, viết tự nhiên bằng SQL. Với pgvector, lọc cứng theo điều kiện và xếp hạng theo vector nằm trong một câu truy vấn, trên một cơ sở dữ liệu có giao dịch. Kho vector riêng phải lọc ở chỗ khác rồi ghép kết quả, dễ lệch nhau. Quy mô của đề tài nhỏ nên không cần kho vector chuyên dụng.
:::

### D11. Mỗi bản ghi được nhúng thành một vector hay nhiều? Có chia nhỏ (chunking) không?

*[T] · Mục 4.6, 4.7*

::: {custom-style="Trả lời"}
Dạ, mỗi bản ghi một tài liệu $d$, gồm mô tả và danh sách sự kiện, nhúng thành một vector. Nhóm em không chia nhỏ vì đơn vị trả lời là bản ghi; thời gian chi tiết đã nằm trong bảng sự kiện và được bộ lọc dùng trực tiếp. Hạn chế là với bản ghi rất dài, một vector khó đại diện mọi đoạn; đó là hướng có thể cải thiện.
:::

### D12. Sao không dùng BM25, tìm theo từ khóa, hay bộ xếp hạng lại (reranker)?

*[T] · Mục 4.7*

::: {custom-style="Trả lời"}
Dạ, nhóm em chưa thử, và đó là hạn chế. Lý do ưu tiên: tài liệu sinh từ mẫu câu theo 21 lớp, nên phần khớp tên lớp đã được bộ lọc làm chính xác hơn tìm từ khóa; câu hỏi của Câu hỏi nghiên cứu 3 là lọc cứng kết hợp xếp hạng ngữ nghĩa có tốt hơn từng thành phần không. Kết quả cho thấy chỗ hỏng nằm ở độ phủ của SED (349 trên 705 cặp bị loại ở kho hệ cơ sở), không ở bước xếp hạng, nên một bộ xếp hạng lại khó sửa được.
:::

### D13. Vì sao chọn Qwen3.5-9B chạy trên máy mà không gọi GPT hay Gemini?

*[T] · Mục 4.6, 4.7, 5.2*

::: {custom-style="Trả lời"}
Dạ, ba lý do. Một, ép ngữ pháp cần can thiệp vào xác suất từng token lúc sinh; llama.cpp cho làm việc đó, còn dịch vụ đóng thì không. Hai, âm thanh và câu hỏi không rời máy. Ba, nhóm em chủ động được phiên bản mô hình và cấu hình sinh, nên thí nghiệm lặp lại được. Mô hình chạy bằng llama.cpp ở dạng lượng tử hóa Q4_K_M (ADR) để vừa GPU của nhóm.
:::

### D14. Có bị chèn lệnh (prompt injection) qua câu hỏi không?

*[T] · Mục 4.7*

::: {custom-style="Trả lời"}
Dạ, rủi ro bị giới hạn ở hai chỗ. Đầu ra của bộ phân tích câu hỏi bị ép theo lược đồ JSON: lớp chỉ được chọn trong 21 lớp, điều kiện thời gian chỉ là bốn loại, nên dù câu hỏi chứa lệnh lạ, đầu ra vẫn chỉ là một bộ lọc hợp lệ. Câu trả lời thì được ghép từ mẫu câu, không do mô hình ngôn ngữ viết, nên không thể bị điều khiển để nói điều khác. Nhóm em chưa kiểm thử tấn công riêng; điều nói ở đây là do thiết kế.
:::

### D15. Sao không dùng LLM làm giám khảo hay RAGAS để chấm câu trả lời?

*[T] · Mục 2.2.6, 4.8*

::: {custom-style="Trả lời"}
Dạ, vì câu trả lời ở đây kiểm được bằng máy, tất định: so với nhãn gốc xem bản ghi có liên quan không, bằng chứng có đúng không, có khẳng định thiếu bằng chứng không. Dùng một mô hình ngôn ngữ khác để chấm sẽ thêm lỗi của chính mô hình chấm. Với mô tả tự do, bộ đo từ điển đã được một người đọc đối chiếu trên 60 mô tả (độ chính xác 0,896, độ đầy đủ 0,936).
:::

### D16. Thầy hỏi: "Vậy rốt cuộc LLM làm gì trong hệ thống?"

*[T] · Mục 2.6, 4.6, 4.7*

::: {custom-style="Trả lời"}
Dạ, trong ứng dụng, mô hình ngôn ngữ chỉ làm một việc: đổi câu hỏi tự nhiên thành bộ lọc JSON. Mô tả và câu trả lời trong ứng dụng đều ghép từ mẫu câu. Trong thí nghiệm Câu hỏi 2, mô hình ngôn ngữ viết mô tả theo ba cách (tự do, ràng buộc, ràng buộc + phủ) để đo ảo giác. Nhóm em cố ý để mô hình ngôn ngữ ở chỗ lỗi của nó sửa được: bộ lọc hiện thành thẻ cho người dùng sửa trước khi tìm.
:::

## Ứng dụng thực tế

### D17. Hệ thống xử lý âm thanh lạ ngoài 21 lớp thế nào?

*[P] · Mục 3.2, 7.3*

::: {custom-style="Trả lời"}
Dạ, hệ thống chỉ biết 21 lớp. Âm ngoài hệ lớp hoặc bị bỏ qua, hoặc bị gán nhầm sang lớp gần nhất; nhóm em chưa đo tỷ lệ này. Báo cáo ghi đây là giới hạn, cùng với việc chưa thử trên bản ghi ngoài hai bộ dữ liệu.
:::

### D18. Ghi âm nơi công cộng có vấn đề quyền riêng tư không?

*[T] · Mục 5.1, 5.3*

::: {custom-style="Trả lời"}
Dạ, có, và nhóm em giảm rủi ro bằng thiết kế. Hệ thống chỉ nhận biết có tiếng người (lớp `voices`), không chép lời nói thành chữ. Mọi thứ chạy trên máy, không gửi âm thanh hay câu hỏi lên dịch vụ ngoài. Nếu triển khai thật thì cần thêm quy định lưu trữ và quyền truy cập; phần đó ngoài phạm vi khóa luận.
:::

### D19. Nếu đưa vào dùng thật ở một khu dân cư, cần thêm gì?

*[P, T] · Mục 1.3, 7.3, 7.4*

::: {custom-style="Trả lời"}
Dạ, cần bốn việc. Một, đánh giá trên bản ghi thu tại chỗ, vì hệ mới đo trên hai bộ dữ liệu công bố. Hai, ghép với máy đo mức ồn, vì hệ không đo dBA; hệ thống cho biết nguồn âm và lúc xảy ra, còn máy đo cho biết vượt ngưỡng QCVN hay không. Ba, xử lý dạng luồng và cảnh báo. Bốn, đăng nhập và quản lý dữ liệu. Vì vậy báo cáo gọi hệ là công cụ sàng lọc: giúp chọn đoạn cần nghe lại hoặc đo, không thay phép đo theo quy chuẩn.
:::

## Quá trình làm và dùng AI

### D20. Khó khăn lớn nhất là gì?

*[P, T] · Mục 3.3, 4.5, 6.2*

::: {custom-style="Trả lời"}
Dạ, có bốn khó khăn chính. Một, hai bộ dữ liệu cùng nhóm tác giả và có trùng bản ghi gốc; nhóm em kiểm ba tầng, nghe lại 35 cặp và loại 11 đoạn. Hai, F1 theo sự kiện rất khó tăng: các hướng đổi mô hình không vượt hệ cơ sở, nên nhóm em chuyển sang đếm lỗi, và chính bước đó dẫn tới LBR. Ba, huấn luyện không cho kết quả giống hệt nhau giữa các lần, nên mỗi so sánh phải chạy nhiều lần trên laptop GPU. Bốn, giữ kỷ luật tập kiểm tra: mọi lựa chọn làm trên dữ liệu khác và ghi luật chọn trước, chậm hơn nhưng số đáng tin hơn.
:::

**Hỏi tiếp (chọn kể nếu thầy hỏi thêm, đều là nhật ký dự án):**

- Cách tìm trùng ban đầu cho tới 52,6% cặp ngẫu nhiên khác lớp vượt ngưỡng nghi trùng; phải chuẩn hóa dấu vân âm thanh theo thống kê toàn bộ dữ liệu mới tách được.
- Có lần phát hiện lỗi ghép cửa sổ dự đoán làm lệch khoảng 10 giây cuối mỗi bản ghi; nhóm em sửa rồi tính lại toàn bộ số đã có.
- Ngữ pháp ràng buộc bản đầu làm mô hình lặp câu; phải thiết kế lại thành một câu liệt kê sự kiện theo thời gian, mỗi sự kiện tối đa một lần.

### D21. Nhóm có dùng AI để làm đề tài không? Dùng thế nào?

*[P, T] · Phụ lục (khai báo sử dụng trí tuệ nhân tạo)*

::: {custom-style="Trả lời"}
Dạ có, và báo cáo đã khai báo. Nhóm em dùng trợ lý lập trình dựa trên mô hình ngôn ngữ lớn (Claude của Anthropic và Codex của OpenAI) để hỗ trợ viết, rà soát và kiểm thử mã nguồn, tra cứu và tóm tắt tài liệu, và biên tập câu chữ. Quyết định thiết kế, việc dùng tập kiểm tra và kết luận do nhóm em quyết định; mọi con số do script sinh ra từ kết quả đã lưu và chạy lại được; mọi nguồn trích được nhóm đọc toàn văn. Nhóm em chịu trách nhiệm toàn bộ nội dung. Qwen3.5-9B trong Chương 4 là thành phần của hệ thống được nghiên cứu, không phải công cụ viết báo cáo.
:::

::: {custom-style="Lưu ý"}
Trả lời thẳng, không né. Nếu thầy hỏi tiếp "vậy em hiểu code tới đâu", mời thầy chỉ một bước bất kỳ trên Hình 4.1 và giải thích bước đó bằng tài liệu `giai_thich_hai_so_do.docx` đã ôn.
:::

### D22. Người khác chạy lại kết quả được không?

*[P, T] · Phụ lục B*

::: {custom-style="Trả lời"}
Dạ được. Mỗi lần chạy ghi một manifest gồm cấu hình, hạt giống ngẫu nhiên, phiên bản mã, mã băm của tập chia, hệ lớp, đặc trưng và tham số ghép sự kiện. Dự đoán thô lưu riêng có mã băm, nên chọn lại ngưỡng không cần chạy lại mô hình. Sổ có 218 lần chạy; trong 103 lần huấn luyện SED, 99 lần hoàn tất và 4 lần dừng đều có lý do. Dự án có 51 ADR ghi lại từng quyết định thiết kế. Trước khi viết báo cáo, mọi lần chạy và trọng số được trích đã được kiểm tồn tại và ghi SHA-256. Hệ thống chạy lại bằng Docker Compose.
:::

### D23. Hai em chia việc thế nào, ai làm gì?

*[P, T] · Phụ lục D*

::: {custom-style="Trả lời"}
Dạ, như câu A12: Phát phụ trách dữ liệu, phương pháp (LBR và sinh mô tả có ràng buộc) và đánh giá; Tính phụ trách mô hình, kho sự kiện, truy hồi và ứng dụng. Quyết định thiết kế, mọi lần dùng tập kiểm tra và kết luận do cả hai cùng duyệt; báo cáo, slide do cả hai viết. Mã nguồn lưu từ một tài khoản chung nên lịch sử git không phản ánh phân công.
:::

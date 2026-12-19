# KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

Khóa luận bắt đầu từ một bản ghi hai phút như S-0009 (⟪fig:problem⟫): đo mức ồn không cho biết trong đó có những nguồn âm nào, xuất hiện lúc nào, và cũng không hỏi lại được về sau. Nhóm đã xây một hệ thống phát hiện sự kiện, sinh mô tả bám sát sự kiện và trả lời câu hỏi có trích dẫn. Kết luận chung là: **trong hệ thống này, độ đúng của mô tả và câu trả lời phụ thuộc chủ yếu vào bước phát hiện sự kiện, cụ thể là vào độ phủ sự kiện.** LBR chính nâng F1 theo sự kiện micro trên tập kiểm tra từ 0,1806 lên 0,2965 nhưng không tăng độ phủ, nên không làm truy hồi hay mô tả tốt lên rõ rệt; hai bước sau chỉ tốt lên khi độ phủ tăng, như ở LBR ứng dụng (độ phủ 0,8203, nDCG@10 kết hợp 0,670; ⟪fig:coverage⟫) và ở chế độ bổ sung. Mọi con số trong chương trích từ Chương 6.

## Kết quả đạt được

Về dữ liệu, kiểm tra trùng lặp ba tầng tìm ra ba nhóm bản ghi chung nguồn giữa DataSEC và DataSED; 11 đoạn DataSEC bị loại trước khi huấn luyện, và mọi tập chia được khóa bằng mã băm. Về phát hiện sự kiện, hệ cuối là hệ cơ sở cộng LBR. Trên 139 bản ghi kiểm tra, LBR chính đạt F1 theo sự kiện micro 0,2965 và macro 0,2356, so với 0,1806 và 0,1366 của hệ cơ sở; hiệu micro là +0,1159 [+0,0741; +0,1593]. LBR ứng dụng đạt độ phủ sự kiện 0,8203 với độ chính xác theo giao nhau 0,7812 và được dùng trong ứng dụng minh họa.

Về mô tả, ràng buộc bằng ngữ pháp đưa ảo giác nguồn âm, suy diễn bối cảnh, gọi tên quá cụ thể và từ cấm về 0 với cả bốn hệ SED. Về truy hồi, bốn điều kiện quan hệ thời gian giữa hai sự kiện được cài bằng SQL, và câu trả lời không có khẳng định thiếu bằng chứng. Một ứng dụng web chạy trên máy cá nhân cho phép tải bản ghi lên, xem dòng thời gian, đọc mô tả song ngữ và hỏi bằng câu tự nhiên, với bằng chứng bấm được tới đúng khoảng thời gian.

## Trả lời các câu hỏi nghiên cứu

Câu hỏi nghiên cứu 1 hỏi huấn luyện thêm trên DataSEC có giúp SED không. Nhóm không tìm thấy bằng chứng: với cả hai thế hệ SED và nhiều lần huấn luyện, hiệu C − B về F1 theo sự kiện micro có khoảng tin cậy chứa 0 (SED v1: −0,0071 [−0,0164; +0,0021]; SED v2: −0,0029 [−0,0254; +0,0199]).

Câu hỏi nghiên cứu 2 hỏi ràng buộc giảm ảo giác bao nhiêu. So với danh sách sự kiện dự đoán, ảo giác nguồn âm của cách viết tự do vốn đã thấp (0,005 đến 0,022). Thứ ràng buộc thật sự loại bỏ là suy diễn bối cảnh (0,259 đến 0,403 số mô tả, xuống 0) và gọi tên quá cụ thể (0,126 đến 0,140, xuống 0). Cái giá là bỏ sót khi danh sách sự kiện dày, và cách ràng buộc + phủ khắc phục được điều này. So với nhãn gốc, mọi cách sinh đều bỏ sót khoảng 34% đến 42% số lớp có thật, nên độ đúng với âm thanh do SED quyết định.

Câu hỏi nghiên cứu 3 hỏi truy hồi kết hợp có tốt hơn từng thành phần không. Xét theo nDCG@10 thì không. Trên ba kho của hệ mốc, hệ cơ sở và LBR chính, chế độ kết hợp thấp hơn chế độ chỉ ngữ nghĩa (hiệu từ −0,075 đến −0,111); trên kho của LBR ứng dụng, chiều này đảo lại (+0,040). Điều bộ lọc đem lại là kết quả thỏa điều kiện: 1,000 so với khoảng 0,27 của chế độ chỉ ngữ nghĩa ở ba kho này. Chế độ bổ sung giữ ưu điểm đó cho phần đầu danh sách và cao hơn chế độ chỉ ngữ nghĩa từ +0,041 đến +0,097, đổi lại chỉ 29% đến 57% kết quả thỏa bộ lọc.

⟪tbl:goals⟫ đối chiếu bảy mục tiêu ở Chương 1 với mức đạt được.

@@CAP:tbl:goals|Bảy mục tiêu và mức đạt được@@

@@COLWIDTHS:34,14,52@@

| Mục tiêu | Mức đạt | Ghi chú |
|---|---|---|
| (1) Dữ liệu có nguồn gốc rõ, tập chia cố định | Đạt | Kiểm trùng ba tầng, cổng D4 đạt 5/5, tập chia khóa bằng SHA-256 |
| (2) Phân loại 22 lớp trên DataSEC | Đạt | Macro-F1 0,8466 trên tập kiểm tra |
| (3) SED 21 lớp và tinh chỉnh biên | Đạt một phần | LBR chính đạt F1 theo sự kiện micro 0,2965, khoảng 51% mức đồng thuận giữa hai lần gán nhãn; định vị biên vẫn là nút thắt |
| (4) Đo chuyển giao từ DataSEC sang DataSED | Đạt (kết quả âm tính) | Không có khác biệt đo được với cả hai thế hệ SED |
| (5) Mô tả bám sát sự kiện và đo ảo giác | Đạt | Không vi phạm so với dự đoán; so với nhãn gốc, lỗi do SED vẫn còn |
| (6) Truy hồi kết hợp lọc và ngữ nghĩa | Đạt một phần | Chế độ kết hợp thấp hơn chỉ ngữ nghĩa ở ba kho; chế độ bổ sung cao hơn cả hai |
| (7) Ứng dụng web từ đầu đến cuối | Đạt, có giới hạn | Chạy trên CPU; chưa có đăng nhập, chưa xử lý luồng, chưa thử với người dùng thật |

@@NOTE:Nguồn: tổng hợp từ Chương 3 đến Chương 6; mức đạt do nhóm đánh giá theo bằng chứng đã nêu.@@

Về các đóng góp, sau khi tra cứu văn liệu, nhóm trình bày mỗi đóng góp là áp dụng và mở rộng kỹ thuật đã có. Bộ sinh có ràng buộc (Đóng góp 1) đúng nhờ cấu tạo, và ứng dụng dùng mô tả theo mẫu. Chỉ số bám sát, kiểm soát rò rỉ và RAG có điều kiện quan hệ giữa hai sự kiện (Đóng góp 2 đến 4) mở rộng hoặc áp dụng các công trình đã có. LBR (Đóng góp 5) là kết quả định lượng mạnh nhất, nhưng đánh đổi PSDS-2 và độ phủ sự kiện, và chưa được kiểm trên bộ dữ liệu khác. Giao thức đánh giá (Đóng góp 6) là quy trình của dự án, không phải phương pháp mới.

## Hạn chế

Hạn chế lớn nhất là hệ thống chưa được thử trên bản ghi thu tại Việt Nam hay trên bất kỳ dữ liệu nào ngoài DataSEC và DataSED; kết quả trên 19 lớp chỉ là phép lọc lớp trên DataSED. Dữ liệu cũng còn rủi ro: có thể trùng nguồn với AudioSet (không định lượng được), bốn lớp con DataSEC có ít mẫu, và bản DataSEC nhóm dùng chưa phải bản mới nhất. Nhãn có giới hạn riêng: độ đồng thuận 0,5785 chỉ đo trên 8 cặp, và dung sai 0,2 s chặt hơn độ nhất quán của chính nhãn.

Về thống kê, tập kiểm tra chỉ có 139 bản ghi có nhãn, nên nửa độ rộng khoảng tin cậy của hiệu micro khoảng 0,022 đến 0,043; cải tiến nhỏ hơn cỡ đó không phân biệt được với nhiễu. Huấn luyện SED không cho kết quả giống hệt nhau giữa các lần chạy, nên mọi so sánh SED cần nhiều lần huấn luyện. LBR được thiết kế trên chính dữ liệu ngoài mẫu dùng để chọn; kiểm tra trên tổ hợp ba hạt giống và trên tập kiểm tra giảm rủi ro quá khớp, nhưng LBR chưa được kiểm trên bộ dữ liệu khác. LBR ứng dụng còn được đề ra sau khi xem kết quả chọn ngoài mẫu, nên nó là cấu hình cho ứng dụng, không phải số chính. PSDS phụ thuộc dải ngưỡng, và LBR đánh đổi PSDS-2 lấy F1 theo sự kiện.

Các bộ phận khác cũng có giới hạn. Bộ đo mô tả dựa trên từ điển, chỉ được đối chiếu với một người đọc trên 60 mô tả, và bỏ lọt nguồn âm nằm ngoài hệ lớp. Kết quả Câu hỏi nghiên cứu 3 với bộ lọc chuẩn giả định bộ phân tích câu hỏi không sai, và câu hỏi tổng quát kiểu "có những sự kiện gì trong bản ghi này?" chưa được hỗ trợ. Khâu sinh của RAG dùng mẫu câu cố định: câu trả lời luôn có bằng chứng nhưng cứng, chỉ trả lời được ba loại điều kiện (lớp, thời lượng, quan hệ thời gian giữa hai sự kiện), và không tóm tắt hay so sánh nhiều bản ghi bằng lời tự nhiên. Ứng dụng chưa có đăng nhập nên chưa sẵn sàng đưa lên mạng công khai, và mức khớp của bản chạy trên CPU chưa được đo cho LBR ứng dụng. Cuối cùng, việc tra cứu văn liệu ở mức khóa luận, không phải tổng quan hệ thống đầy đủ.

## Hướng phát triển

Hướng ưu tiên nhất là thử thực địa: thu bản ghi tại Việt Nam (đường phố, công trường, khu dân cư) và đánh giá trên đó, trước bằng kiểm tra định tính rồi bằng một tập nhỏ có nhãn.

Các hướng còn lại nối tiếp những hạn chế ở trên: dùng DataSEC bản 4 để chạy lại Câu hỏi nghiên cứu 1; kiểm LBR trên một bộ dữ liệu khác và thử huấn luyện chung nhãn mạnh của DataSED với nhãn yếu của DataSEC; đối chiếu bộ đo mô tả với nhiều người đọc; thay cách nối của chế độ bổ sung bằng điểm trộn có trọng số chọn trên tập phát triển và hỗ trợ câu hỏi tổng quát về bản ghi đang mở; thử một mô hình ngôn ngữ ở khâu sinh câu trả lời nhưng ràng buộc bằng ngữ pháp sinh từ các sự kiện bằng chứng, như cách đã làm với mô tả ở Câu hỏi nghiên cứu 2, rồi đo số khẳng định thiếu bằng chứng như hiện nay; thêm đăng nhập, xử lý luồng liên tục và đo độ trễ trên nhiều máy cho ứng dụng.


## Slide 12 · Kiến trúc triển khai

### B45. Sao tách dịch vụ API không dùng PyTorch?

*[T] · Slide 12 · Mục 5.2, 5.3; Hình 5.2*

::: {custom-style="Trả lời"}
Dạ, dịch vụ suy luận nạp PyTorch và các mô hình (SED, LBR, BGE-M3); dịch vụ API chỉ nhận yêu cầu, điều phối và đọc ghi kho. Tách như vậy có ba lợi ích: API khởi động nhanh; kiểm thử được trên máy không có GPU; và lỗi ở mô hình không làm hỏng phần lưu trữ. Có một kiểm thử tự động chặn việc API dùng PyTorch. Khi một dịch vụ phụ thuộc chưa sẵn sàng, API trả mã 503 thay vì làm hỏng cả yêu cầu.
:::

### B46. Không có GPU thì hệ thống có chạy được không?

*[T] · Slide 12 · Mục 5.3, 5.7; Bảng 5.2*

::: {custom-style="Trả lời"}
Dạ, phân tích âm thanh chạy được trên CPU: mọi số độ trễ trong Bảng 5.2 đo trên CPU. Phần hiểu câu hỏi cần máy chủ llama.cpp; trong ứng dụng, nhóm em chạy llama.cpp riêng để dùng GPU. Nếu llama.cpp không chạy, người dùng vẫn tự đặt bộ lọc bằng thẻ và truy vấn được; chỉ mất bước đổi câu tự nhiên thành bộ lọc.
:::

### B47. Con số 3,89 giây đo thế nào? "Nhanh hơn thời gian thật 14 lần" nghĩa là gì?

*[T] · Slide 12 · Mục 5.7; Bảng 5.2*

::: {custom-style="Trả lời"}
Dạ, nhóm em đo trên CPU với cấu hình LBR ứng dụng, 10 bản ghi của tập huấn luyện dài từ 3,4 đến 179,6 giây. Thời gian từ lúc tải lên đến lúc có kết quả có trung vị 3,89 giây, phân vị 95% là 11,96 giây. Hệ số thời gian thực là thời gian xử lý chia độ dài âm thanh, trung vị 0,072, tức xử lý nhanh hơn thời gian thật khoảng 14 lần. Một truy vấn kết hợp trung vị 0,221 giây. Đây là số đo trên một máy, với 10 lần đo, nên phân vị 95% gần như là giá trị lớn nhất.
:::

### B48. "Khớp 691 trên 692 sự kiện" là gì?

*[T] · Slide 12 · Mục 5.3*

::: {custom-style="Trả lời"}
Dạ, đó là phép kiểm bản phục vụ có cho ra đúng kết quả đã đo không. Nhóm em chạy dịch vụ suy luận trên GPU với dữ liệu đã có kết quả khóa, rồi so sự kiện: 691 trên 692 sự kiện khớp, lệch không quá 0,2 giây. Nhờ vậy số trong báo cáo là số của chính hệ thống đang chạy, không phải của một bản khác. Mức khớp của bản chạy trên CPU thì chưa đo; báo cáo ghi điều này trong hạn chế.
:::

### B49. Ứng dụng có đăng nhập, bảo mật, nhiều người dùng không?

*[T] · Slide 12 · Mục 5.1, 7.3*

::: {custom-style="Trả lời"}
Dạ, chưa. Ứng dụng là bản minh họa chạy trên máy cá nhân: chưa có đăng nhập nên chưa sẵn sàng đưa lên mạng công khai. Bù lại, mọi thứ chạy cục bộ, không cần mạng, nên âm thanh và câu hỏi không rời máy. Đầu vào được kiểm định dạng, dung lượng, độ dài; khi phân tích hay ghi lỗi, API hoàn tác giao dịch và xóa tệp vừa lưu. Đăng nhập và xử lý luồng nằm trong hướng phát triển.
:::

### B50. Nếu kho có hàng chục nghìn bản ghi, hoặc cần chạy theo thời gian thực thì sao?

*[T] · Slide 12 · Mục 4.7, 7.3*

::: {custom-style="Trả lời"}
Dạ, nhóm em chưa thử ở quy mô đó. Về thiết kế, vector đã có chỉ mục HNSW và điều kiện lọc là truy vấn SQL trên bảng sự kiện, đều là cách PostgreSQL và pgvector dùng cho kho lớn; nhưng nhóm em chưa đo độ trễ khi kho lớn. Về thời gian thực, hệ thống hiện xử lý theo lô; cần thêm cắt luồng thành cửa sổ, nối sự kiện giữa các cửa sổ và cảnh báo. Đó là hướng phát triển, không phải điều nhóm em đã làm.
:::

### B51. Vì sao dùng Docker Compose?

*[T] · Slide 12 · Mục 5.3*

::: {custom-style="Trả lời"}
Dạ, để chạy lại cả hệ thống bằng một lệnh trên máy khác, với cùng phiên bản thư viện. Compose chạy ba dịch vụ: cơ sở dữ liệu, suy luận, API kèm giao diện. llama.cpp chạy riêng để dùng GPU. Mô hình và trọng số được nạp từ máy, không tải qua mạng, nên chạy được khi không có mạng.
:::

## Slide 13 · Giao diện

### B52. Bản ghi trong ứng dụng lấy từ tập huấn luyện, vậy kết quả đẹp có phải vì mô hình đã học nó?

*[T] · Slide 13 · Mục 5.6*

::: {custom-style="Trả lời"}
Dạ đúng, và nhóm em chọn như vậy có chủ ý. Lịch sử của ứng dụng gieo sẵn 20 bản ghi chỉ lấy từ tập huấn luyện, phủ đủ 21 lớp, và giao diện không hiển thị dữ liệu kiểm tra. Lý do là giữ tập kiểm tra tách hẳn khỏi mọi thứ ngoài lượt đánh giá đã khóa. Vì mô hình đã học các bản ghi này, ứng dụng chỉ minh họa cách hệ thống hoạt động, không minh họa độ chính xác; độ chính xác là các số trên tập kiểm tra ở Chương 6.
:::

### B53. Người dùng kiểm chứng câu trả lời thế nào?

*[T] · Slide 13 · Mục 5.6; Hình 5.6*

::: {custom-style="Trả lời"}
Dạ, mỗi câu trả lời hiện thành thẻ theo từng bản ghi, có dòng thời gian thu nhỏ cho thấy điều kiện được thỏa ra sao. Bấm vào một khoảng thời gian là phát đúng đoạn âm thanh đó, nên người dùng nghe lại được thay vì tin suông. Bộ lọc đã áp cũng hiện kèm câu trả lời.
:::

### B54. Kết quả "gần khớp" trên giao diện là gì?

*[T] · Slide 13, 36 · Mục 4.7, 6.7; Hình 4.11*

::: {custom-style="Trả lời"}
Dạ, đó là phần của chế độ bổ sung. Khi số bản ghi thỏa bộ lọc ít hơn 10, hệ thống lấp chỗ trống bằng các bản ghi gần nghĩa nhất theo vector, nhưng gắn nhãn "gần khớp, không thỏa bộ lọc". Câu trả lời chỉ khẳng định trên phần thỏa bộ lọc; phần gần khớp chỉ được nêu tên, không làm bằng chứng. Lý do: bộ lọc chạy trên sự kiện dự đoán, nên bản ghi thật sự liên quan mà SED bỏ sót sự kiện vẫn có thể nằm trong phần gần khớp.
:::

## Slide 14 · So sánh ngoài mẫu

### B55. Dự đoán ngoài mẫu là gì? Sao chọn trên đó mà không chọn trên tập phát triển?

*[T] · Slide 14 · Mục 4.3, 6.3, 6.4*

::: {custom-style="Trả lời"}
Dạ, nhóm em chia 564 bản ghi có nhãn của tập huấn luyện và tập phát triển thành 5 phần, huấn luyện 5 mô hình, mỗi mô hình học trên bốn phần. Mỗi bản ghi được dự đoán bởi mô hình chưa học nó; ghép lại thì có dự đoán ngoài mẫu cho cả 564 bản ghi. Năm mô hình đó cũng chính là năm thành viên của hệ cơ sở.

Nhóm em chuyển sang chọn trên 564 bản ghi vì tập phát triển 134 bản ghi quá nhiễu: ở vòng chọn hệ mốc, thứ hạng trên tập phát triển và trên tập kiểm tra chỉ tương quan hạng 0,62; và ở vòng sau, ba ứng viên qua sàng lọc trên tập phát triển đều đảo chiều khi đo ngoài mẫu.
:::

### B56. Bảy hướng là gì? Sao không hướng nào thắng?

*[T] · Slide 14, 22 · Mục 4.3, 6.4; Bảng 4.4; Hình 6.2*

::: {custom-style="Trả lời"}
Dạ, gồm: Frame-MobileNet thêm transformer; bản đó với trọng số có chưng cất tri thức; BEATs huấn luyện tiếp toàn bộ; hai tổ hợp hệ cơ sở với các mô hình đó; thêm lần huấn luyện; và tăng cường âm lượng cùng dải tần. Trên 564 bản ghi ngoài mẫu, hiệu so với hệ cơ sở từ −0,0290 đến +0,0002, không hướng nào có khoảng tin cậy nằm hẳn trên 0.

Nhóm em hiểu là mô hình không phải chỗ hỏng chính. Phân tích lỗi cho thấy mô hình thường đã nghe thấy (789 sự kiện bị bỏ có xác suất từ 0,9), nhưng hộp bị loại hoặc lệch biên; đổi mô hình mạnh hơn không sửa được khâu ghép hộp. Chỉ các biến thể LBR, sửa đúng khâu đó, có khoảng tin cậy bên phải 0.
:::

### B57. "+42%" trên slide tính thế nào?

*[T] · Slide 14*

::: {custom-style="Trả lời"}
Dạ, đó là mức tăng tương đối của F1 micro ngoài mẫu: từ 0,2342 lên 0,3332, tức hiệu tuyệt đối +0,0990, bằng khoảng 42% của 0,2342. Khoảng tin cậy ghi trên slide [+0,0761; +0,1200] là của hiệu tuyệt đối.
:::

::: {custom-style="Lưu ý"}
Khi bị hỏi, luôn nói cả số tuyệt đối. Phần trăm tương đối nghe to nên dễ bị hỏi vặn "từ thấp lên vẫn thấp".
:::

## Slide 15 · Kết quả trên tập kiểm tra

### B58. +64%, +72% và "51% mức đồng thuận" là gì?

*[P] · Slide 15 · Bảng 6.6, 6.7*

::: {custom-style="Trả lời"}
Dạ, +64% là mức tăng tương đối của F1 micro từ 0,1806 lên 0,2965; +72% là của F1 macro từ 0,1366 lên 0,2356. Hiệu micro tuyệt đối +0,1159, khoảng tin cậy [+0,0741; +0,1593] không chứa 0. 51% là tỷ lệ 0,2965 so với 0,5785, F1 theo sự kiện giữa hai lần gán nhãn trên 8 cặp bản ghi.
:::

### B59. Sao số trên tập kiểm tra thấp hơn số ngoài mẫu, mà mức tăng lại lớn hơn?

*[P] · Slide 14, 15 · Mục 6.4, 6.8*

::: {custom-style="Trả lời"}
Dạ, hai tập khác bản ghi nên mức tuyệt đối khác nhau: hệ cơ sở đạt 0,2342 ngoài mẫu và 0,1806 trên tập kiểm tra; LBR chính đạt 0,3332 và 0,2965. Nhóm em không có giải thích chắc chắn cho chênh lệch mức tuyệt đối. Điều nhóm em dựa vào là hướng: hiệu ngoài mẫu +0,0990 và hiệu trên tập kiểm tra +0,1159 cùng chiều, cùng cỡ, khoảng tin cậy hai bên chồng nhau. Vì vậy ít khả năng LBR chỉ khớp với dữ liệu dùng để thiết kế nó.
:::

### B60. Macro tăng tương đối nhiều hơn micro, nghĩa là gì?

*[P] · Slide 15, 30 · Mục 6.4; Hình 6.3*

::: {custom-style="Trả lời"}
Dạ, nghĩa là mức tăng không chỉ nằm ở vài lớp phổ biến. Trên 20 lớp có ít nhất 10 sự kiện ở tập kiểm tra, LBR tăng ở 15 lớp, giảm ở 2 lớp (`music` và `propeller_aircrafts`), và 3 lớp đứng yên ở 0. Mức tăng lớn nhất ở các lớp kéo dài bị đoán sớm biên đầu, như máy hút bụi, quạt, máy sấy tóc và tiếng xưởng, tăng 0,24 đến 0,26. Ba lớp ở 0 cho thấy giới hạn: mô hình gốc không sinh hộp đúng lớp thì LBR không có gì để sửa.
:::

## Slide 16 · LBR chính và LBR ứng dụng

Câu A6 trả lời vì sao có hai cấu hình.

### B61. LBR ứng dụng có F1 thấp, sao lại dùng trong ứng dụng? Độ chính xác 0,7812 nghĩa là gì?

*[T] · Slide 16, 23, 24 · Bảng 6.6, 6.7*

::: {custom-style="Trả lời"}
Dạ, ứng dụng là công cụ sàng lọc: bỏ sót một sự kiện thì người dùng không bao giờ biết để nghe lại, còn báo thừa thì người dùng bấm nghe và loại được. Vì vậy ứng dụng ưu tiên độ phủ. LBR ứng dụng ở điểm ưu tiên phát hiện có độ phủ 0,8203, nghĩa là khoảng 82% sự kiện thật có hộp cùng lớp chồng ít nhất 10%. Độ chính xác theo giao nhau 0,7812 nghĩa là trong các hộp hệ báo, khoảng 78% chồng lên một sự kiện thật cùng lớp, còn lại là báo nhầm. Cấu hình này dự đoán 668 sự kiện cho 740 sự kiện thật, so với 373 của LBR chính. Đổi lại, F1 theo sự kiện micro chỉ 0,2287 vì nhiều hộp chồng đúng nhưng biên chưa khớp 0,2 giây.
:::

## Slide 17 · Ba câu hỏi nghiên cứu

### B62. Tóm tắt câu trả lời cho ba câu hỏi nghiên cứu

*[P, T] · Slide 17 · Mục 7.2*

::: {custom-style="Trả lời"}
Dạ. Câu hỏi 1: học thêm trên DataSEC không tạo khác biệt đo được; hiệu C − B với SED v2 là −0,0029, khoảng tin cậy [−0,0254; +0,0199]. Câu hỏi 2: ảo giác nguồn âm của cách viết tự do vốn đã thấp, 0,005 đến 0,022; thứ ràng buộc thật sự loại bỏ là thêm bối cảnh (0,259 đến 0,403 số mô tả, xuống 0) và gọi tên quá cụ thể; cái giá là bỏ sót khi danh sách dày, và cách ràng buộc cộng phủ khắc phục được. So với nhãn gốc, mọi cách sinh vẫn bỏ sót 34% đến 42% số lớp có thật. Câu hỏi 3: xét theo nDCG@10 thì kết hợp không tốt hơn; ở ba kho đầu nó thấp hơn chỉ ngữ nghĩa 0,075 đến 0,111, nhưng mọi kết quả của nó thỏa điều kiện, còn chỉ ngữ nghĩa chỉ khoảng 27%. Chế độ bổ sung cao hơn cả hai ở cả bốn kho.
:::

### B63. Câu hỏi 3 cho thấy kết hợp thua chỉ ngữ nghĩa. Vậy phần truy vấn thất bại?

*[T] · Slide 17, 35, 36 · Mục 6.7; Hình 6.6, 6.7*

::: {custom-style="Trả lời"}
Dạ, giả thuyết ban đầu của Câu hỏi 3 bị bác ở chỉ số nDCG@10, và nhóm em báo nguyên văn. Nhưng nhóm em tìm được nguyên nhân và cách sửa. Nguyên nhân là bộ lọc chạy trên sự kiện dự đoán: ở kho hệ cơ sở, trong 705 cặp câu truy vấn và bản ghi liên quan có 349 cặp bị loại vì sự kiện dự đoán không thỏa bộ lọc; ở kho hệ mốc, 32 trên 97 câu có danh sách rỗng. Còn bộ phân tích câu hỏi chỉ làm đổi kết quả ở 4 đến 12 trên 97 câu. Từ đó nhóm em thử chế độ bổ sung: giữ danh sách kết hợp và lấp chỗ trống bằng kết quả gần nghĩa. Chế độ này cao hơn chỉ ngữ nghĩa 0,041 đến 0,097 và cao hơn kết hợp 0,057 đến 0,160 ở cả bốn kho, khoảng tin cậy đều không chứa 0. Ngoài ra, tỷ lệ khẳng định thiếu bằng chứng của câu trả lời là 0 ở mọi cấu hình.
:::

::: {custom-style="Lưu ý"}
Nói rõ chế độ bổ sung được nghĩ ra sau khi xem lỗi trên tập kiểm tra; nhóm ghi lại trước, kiểm trên tập phát triển, rồi đo tập kiểm tra một lần (mục 4.7). Đừng để thầy tự phát hiện điều này.
:::

## Slide 18 · Kết luận

### B64. "Độ phủ quyết định mô tả và truy hồi": bằng chứng ở đâu? Có phải quan hệ nhân quả?

*[P] · Slide 18 · Mục 1.6, 6.8, 7; Hình 6.5*

::: {custom-style="Trả lời"}
Dạ, bằng chứng là so sánh giữa các kho dựng từ các hệ SED khác nhau trên cùng bộ câu hỏi. LBR chính có F1 gấp khoảng 1,6 lần hệ cơ sở, nhưng độ phủ không tăng (0,5351 xuống 0,5108), và nDCG@10 kết hợp gần như không đổi (0,383 so với 0,404). LBR ứng dụng có độ phủ 0,8203 thì nDCG@10 lên 0,670, trả lời được 95 trên 97 câu so với 58 đến 65 ở ba kho kia, và mô tả bỏ sót so với nhãn gốc chỉ 0,107. Về cơ chế: bộ sinh có ràng buộc không tự thêm nguồn âm và bộ lọc chỉ trả bản ghi có sự kiện thỏa điều kiện, nên cái gì SED bỏ sót thì hai bước sau cũng bỏ sót.

Về nhân quả, nhóm em chỉ có bốn kho để so, nên nói là "phụ thuộc chủ yếu" và có cơ chế giải thích, không nói là đã chứng minh nhân quả. Độ phủ cũng có cái giá: ở LBR ứng dụng, tỷ lệ trích đúng nhãn gốc giảm (0,712 so với 0,915), và ảo giác của mô tả so với nhãn gốc tăng (0,022 lên 0,178).
:::

### B65. Nếu có thêm ba tháng, nhóm làm gì trước?

*[P] · Slide 18 · Mục 7.4*

::: {custom-style="Trả lời"}
Dạ, thu bản ghi tại Việt Nam (đường phố, công trường, khu dân cư) và đánh giá trên đó, vì đó là hạn chế lớn nhất: chưa biết hệ thống làm việc thế nào ngoài hai bộ dữ liệu. Sau đó là kiểm LBR trên một bộ dữ liệu khác, để biết nó có tổng quát không. Về kỹ thuật, nhóm em sẽ tìm cách tăng độ phủ sự kiện mà không mất biên, vì độ phủ mới là thứ làm mô tả và truy hồi tốt lên.
:::

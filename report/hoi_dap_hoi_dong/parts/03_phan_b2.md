
## Slide 9 · Chỗ hỏng của hệ cơ sở

### B26. Các số 592 / 3.294 và 789 đo trên tập nào? Sao không phân tích trên tập kiểm tra?

*[P] · Slide 9 · Mục 4.5; Hình 4.2*

::: {custom-style="Trả lời"}
Dạ, đo trên dự đoán ngoài mẫu của 564 bản ghi thuộc tập huấn luyện và tập phát triển, không dùng tập kiểm tra. Dự đoán ngoài mẫu nghĩa là mỗi bản ghi được dự đoán bởi mô hình chưa học nó. Trên đó, hệ cơ sở chỉ khớp đúng 592 trong 3.294 sự kiện thật. Trong 2.702 sự kiện bị bỏ sót, 1.477 không có hộp cùng lớp nào chồng lên, nhưng 789 trong số đó có xác suất lớn nhất từ 0,9 trở lên. Thêm 872 sự kiện có hộp nhưng lệch biên, phần lớn ở biên đầu.

Nhóm em không phân tích lỗi trên tập kiểm tra vì phân tích đó dẫn tới thiết kế LBR; nếu làm trên tập kiểm tra thì tập kiểm tra không còn đo được LBR một cách khách quan.
:::

### B27. Mô hình chắc từ 0,9 trở lên mà vẫn bị bỏ, vì sao?

*[P] · Slide 9, 10, 28 · Mục 4.4, 4.5*

::: {custom-style="Trả lời"}
Dạ, vì quyết định giữ hay bỏ không dựa vào đỉnh xác suất mà dựa vào điểm của hộp. cSEBB đặt biên tại chỗ xác suất tăng và giảm mạnh nhất, và điểm của hộp là xác suất trung bình trong hộp; hệ cơ sở chỉ giữ hộp có điểm từ 0,9. Hộp mở sớm hoặc kéo sang vùng xác suất thấp thì trung bình tụt dưới 0,9 và bị bỏ, dù đỉnh đã vượt 0,9. Ví dụ S-0156 ở slide 10 và 28: hộp chuông có điểm 0,88, đúng lớp và gần đúng biên, bị hệ cơ sở bỏ; LBR dời biên rồi chấm lại và giữ hộp đó.
:::

::: {custom-style="Lưu ý"}
Câu "trung bình tụt dưới 0,9" là cơ chế thấy được trong ví dụ, không phải con số đo cho cả 789 sự kiện. Nếu thầy hỏi "bao nhiêu trong 789 là do vậy", trả lời nhóm em chưa phân rã tiếp.
:::

### B28. Vì sao lớp kéo dài bị mở hộp sớm khoảng 1,5 giây?

*[P] · Slide 9 · Mục 4.5; Hình 4.3*

::: {custom-style="Trả lời"}
Dạ, nhóm em đo được hiện tượng nhưng chưa kiểm nguyên nhân. Lớp ngắn như kính vỡ hay còi xe nằm trong dung sai, còn lớp kéo dài như tàu hỏa, máy bay phản lực bị đoán sớm, trung vị khoảng −1,5 giây. Giả thuyết của nhóm em: các nguồn này to dần, mô hình nghe thấy từ lúc âm còn nhỏ, còn người gán nhãn đặt biên khi âm đã rõ. Điều quan trọng là độ lệch có hướng và khác nhau theo lớp, nên học được; đó là lý do LBR có vector lớp một-nóng trong đặc trưng.
:::

### B29. Trần 0,4641 nghĩa là gì?

*[P] · Slide 26 · Mục 4.5; Bảng 6.5*

::: {custom-style="Trả lời"}
Dạ, đó là F1 micro ngoài mẫu nếu biết trước biên đúng và sửa biên của mọi hộp khớp một-một trong phạm vi ±1 giây. Đây là trần lý thuyết, không đạt được trong thực tế, nhưng nó cho thấy chỉ riêng việc sửa biên đã có thể nâng F1 từ 0,2342 lên 0,4641 mà không cần mô hình tốt hơn. LBR chính đạt 0,3332, tức đi được khoảng 43% quãng đường từ hệ cơ sở tới trần đó.
:::

## Slide 10 · LBR

Câu A3 giải thích bốn bước. Các câu dưới đây là câu hỏi sâu hơn.

### B30. 147 đặc trưng gồm những gì? Sao chọn cửa sổ ±4 giây, bước 0,08 giây?

*[P] · Slide 10 · Mục 4.5; Bảng 4.5*

::: {custom-style="Trả lời"}
Dạ, 147 đặc trưng chia làm bốn nhóm. Bốn giá trị thông tin hộp: điểm cSEBB, độ dài hộp, lúc bắt đầu, khoảng từ lúc kết thúc đến cuối bản ghi. 21 giá trị một-nóng cho lớp của hộp, để học độ lệch riêng từng lớp. 101 giá trị xác suất của chính lớp đó từ 4 giây trước đến 4 giây sau biên, mỗi 0,08 giây. 21 giá trị xác suất lớn nhất của 20 lớp còn lại, lấy mỗi 0,4 giây, cho biết lúc đó có âm khác át đi không. Điểm nằm ngoài bản ghi ghi −1.

Cửa sổ ±4 giây phủ dư độ lệch điển hình của lớp dài (trung vị khoảng −1,5 giây), và cũng là giới hạn của đích học: hộp cần dời quá 4 giây không dùng để học. Cửa sổ và bước lấy từ lượt thăm dò đầu tiên rồi giữ cố định; nhóm em không dò các giá trị này, nên không khẳng định chúng là tốt nhất.
:::

### B31. Sao dùng cây tăng cường gradient mà không dùng mạng nơ-ron?

*[P] · Slide 10 · Mục 2.7, 4.5*

::: {custom-style="Trả lời"}
Dạ, vì dữ liệu học của LBR là dạng bảng: mỗi hộp là một vector 147 hay 271 số, và chỉ có dự đoán ngoài mẫu của 564 bản ghi. Với dữ liệu bảng cỡ nhỏ, cây tăng cường gradient là lựa chọn thông thường: học nhanh trên CPU, ít siêu tham số, không cần chuẩn hóa đặc trưng, và chịu được giá trị −1 cho điểm ngoài bản ghi. Học nhanh cũng quan trọng vì học chéo lồng nhau phải học lại mô hình nhiều lần. Bộ tinh chỉnh dùng sai số tuyệt đối để ít bị kéo bởi vài hộp lệch rất xa. Nhóm em chưa thử mạng nơ-ron cho bước này nên không khẳng định cây tốt hơn.
:::

### B32. Học chéo lồng nhau là gì, sao phải lồng hai vòng?

*[P] · Slide 10 · Mục 2.7, 4.5; Hình 4.6*

::: {custom-style="Trả lời"}
Dạ, quy tắc là: nhãn của phần dữ liệu thứ k không được dùng ở bất kỳ bước nào áp lên phần k. Vòng ngoài chia 564 bản ghi thành 5 phần, giống các phần của hệ cơ sở; với phần k, LBR chỉ học trên bốn phần còn lại rồi áp lên phần k. Phải có vòng trong vì bộ chấm lại cần học trên những hộp đã được dời bởi bộ tinh chỉnh; nếu bộ tinh chỉnh đã thấy nhãn của chính các hộp đó thì độ dời quá đẹp và bộ chấm lại học sai. Nên trong bốn phần học, mỗi phần j nhận độ dời từ một bộ tinh chỉnh học trên ba phần kia. Ngưỡng cũng chọn trong bốn phần đó. Lặp cho cả năm phần thì có dự đoán ngoài mẫu của LBR trên đủ 564 bản ghi, so trực tiếp được với hệ cơ sở. Có kiểm thử tự động: đổi nhãn của phần đang được dự đoán thì kết quả của phần đó không đổi.
:::

**Hỏi tiếp:** *"Nếu không học chéo thì sao?"* Theo nhật ký dự án (ADR-0045, không có trong báo cáo): áp mô hình cuối lên chính dữ liệu đã học cho F1 micro khoảng 0,50, so với 0,33 khi học chéo; khoảng cách đó là mức quá khớp sẽ bị tính nhầm thành cải thiện.

### B33. Sao ngưỡng đầu vào của LBR là 0,5, còn ngưỡng của bộ chấm lại lại rất thấp?

*[P] · Slide 10 · Mục 4.5*

::: {custom-style="Trả lời"}
Dạ, ngưỡng đầu vào 0,5 thấp hơn 0,9 của hệ cơ sở để LBR có cơ hội cứu những hộp đúng mà hệ cơ sở bỏ, như hộp 0,88 của S-0156. Ngưỡng của bộ chấm lại là ngưỡng trên điểm mới, không cùng thang với điểm cSEBB. Nó được chọn trong lưới 26 giá trị từ 0,005 đến 0,85 theo luật ghi trước; với LBR chính, ngưỡng chọn nằm trong khoảng 0,005 đến 0,03 vì bộ chấm lại cho điểm rất lệch về hai phía (mục 4.5). Ngưỡng thấp không có nghĩa là giữ gần hết: điểm dồn về hai đầu nên ngưỡng nhỏ vẫn loại các hộp bị chấm gần 0. Trên tập kiểm tra, LBR chính chỉ giữ 373 sự kiện cho 740 sự kiện thật, gần với 345 của hệ cơ sở (Bảng 6.6).
:::

### B34. LBR có chỉ khớp với đúng mô hình đã dùng để học nó không?

*[P] · Slide 26 · Mục 4.5; Bảng 4.6, 6.5*

::: {custom-style="Trả lời"}
Dạ, nhóm em kiểm điều này: LBR học trên xác suất của hệ cơ sở, rồi áp nguyên lên xác suất của một tổ hợp 3 lần huấn luyện khác. Mức tăng vẫn giữ, +0,1160 với khoảng tin cậy [+0,0933; +0,1373] so với chính tổ hợp đó trước LBR. Nghĩa là LBR không chỉ khớp với một mô hình cụ thể, ít nhất trong cùng họ mô hình. Còn với bộ dữ liệu khác hay họ mô hình khác thì nhóm em chưa kiểm.
:::

### B35. LBR khác cSEBB và khác cách của Schmid thế nào?

*[P] · Slide 10, 40 · Mục 2.3*

::: {custom-style="Trả lời"}
Dạ, cSEBB của Ebbers và cộng sự (2024) là luật cố định: đặt biên tại chỗ xác suất đổi hướng, ngưỡng chỉ quyết định giữ hay bỏ. LBR không thay cSEBB mà nối tiếp sau nó: nhận hộp của cSEBB rồi học cách dời biên và chấm lại từ dữ liệu. Schmid và cộng sự (2026) thêm vào mô hình bộ phận học riêng biên đầu và biên cuối, nên phải huấn luyện lại mô hình. LBR học sau mô hình, trên xác suất đã có, nên gắn được vào hệ đang chạy mà không huấn luyện lại. Nhóm em chưa chạy cách của Schmid trên DataSED để so cùng điều kiện; đó là hạn chế.
:::

### B36. LBR tốn thêm bao nhiêu thời gian khi chạy?

*[T] · Slide 12 · Bảng 5.2*

::: {custom-style="Trả lời"}
Dạ, nhóm em không đo riêng thời gian của LBR. Số đo được là cả chuỗi tải lên và phân tích trên CPU, gồm năm mô hình SED, cSEBB, LBR, sinh mô tả và nhúng: trung vị 3,89 giây mỗi bản ghi, nhanh hơn thời gian thật khoảng 14 lần. LBR chỉ chạy ba mô hình cây trên các hộp ứng viên, nên nhóm em cho rằng nó không phải phần chậm nhất; nhưng đó là nhận định, chưa có số đo riêng. Nếu thầy cần, nhóm em có thể đo tách từng bước.
:::

## Slide 11 · Sinh mô tả và truy vấn

### B37. Mô tả trong ứng dụng được sinh thế nào?

*[P] · Slide 11 · Mục 4.6; Hình 4.7*

::: {custom-style="Trả lời"}
Dạ, năm bước. Bước 2.1 kiểm từng sự kiện (lớp hợp lệ, thời điểm trong độ dài bản ghi, điểm trong 0 đến 1) và sắp theo thời gian; sự kiện sai thì dừng với lỗi. Bước 2.2 sinh mô tả bằng mẫu câu, gộp theo lớp: mỗi lớp một mệnh đề gồm tên nguồn âm, số lần, lúc bắt đầu sớm nhất và lúc kết thúc muộn nhất, ví dụ "Phát hiện: tiếng chim, 2 lần, 0,0–20,0 giây."; nếu điểm cao nhất của lớp dưới 0,4756 thì ghi "Có thể có (độ tin cậy thấp)". Bước 2.3 kiểm từ cấm. Bước 2.4 ghép tài liệu truy hồi gồm hai mô tả và danh sách sự kiện. Bước 2.5 nhúng tài liệu bằng BGE-M3 thành vector 1.024 chiều rồi ghi tất cả vào kho trong một giao dịch.
:::

**Hỏi tiếp:**

- *"Ngưỡng 0,4756 ở đâu ra?"* Là phân vị 33,3% điểm sự kiện của LBR ứng dụng trên tập phát triển. Nhãn "độ tin cậy thấp" mang thông tin thật: mệnh đề có nhãn này chỉ đúng với nhãn gốc 17/98 lần, mệnh đề không có nhãn đúng 202/228 lần (đo trong mẫu, trên chính tập dùng để chọn ngưỡng).
- *"Sao gộp theo lớp?"* Vì LBR ứng dụng cho danh sách sự kiện dày; viết mỗi sự kiện một câu thì mô tả rất dài. Mô tả gộp dài 119 ký tự so với 400 của mô tả mỗi sự kiện một câu, vẫn không ảo giác hay bỏ sót lớp.

### B38. G1, G2, G3 là gì?

*[P] · Slide 11 · Mục 4.6*

::: {custom-style="Trả lời"}
Dạ, là ba ràng buộc mà mọi mô tả phải thỏa, đều có kiểm thử tự động. G1: mọi nguồn âm được nhắc đều thuộc danh sách sự kiện. G2: mỗi lần nhắc gắn với một sự kiện làm bằng chứng. G3: không có từ về nguyên nhân, ý định, bối cảnh hay mức nguy hiểm, như khẩn cấp, tội phạm, kẻ đột nhập; danh sách tiếng Anh có 23 từ và có danh sách tiếng Việt tương ứng. Với mô tả theo mẫu, G1 và G2 đúng theo cấu tạo; G3 được kiểm, vi phạm thì dừng thay vì lưu.
:::

**Hỏi tiếp:** *"Sao so từ cấm giữ nguyên dấu?"* Để cụm "tới phạm vi" không bị nhận nhầm thành "tội phạm" khi bỏ dấu.

### B39. Sao ứng dụng không dùng mô hình ngôn ngữ để viết mô tả, trong khi đã thí nghiệm?

*[P] · Slide 11, 34 · Mục 4.6, 6.6*

::: {custom-style="Trả lời"}
Dạ, vì thí nghiệm Câu hỏi 2 cho thấy câu của cách có ràng buộc gần như câu theo mẫu (BLEU-4 0,358 và CIDEr 3,60 khi so với câu theo mẫu), còn cách viết tự do thì thêm bối cảnh vào 0,259 đến 0,403 số mô tả. Mô tả theo mẫu không có lỗi đo được, không cần GPU, và cho cùng kết quả mỗi lần chạy. Vậy dùng mô hình ngôn ngữ trong ứng dụng chỉ thêm chi phí mà không thêm độ đúng.
:::

### B40. Giải mã có ràng buộc bằng ngữ pháp hoạt động thế nào?

*[P] · Slide 11 · Mục 2.7, 4.6*

::: {custom-style="Trả lời"}
Dạ, mô hình ngôn ngữ sinh từng token theo phân phối xác suất. Giải mã có ràng buộc chỉ cho phép những token mà sau khi thêm vào, chuỗi vẫn là phần đầu của một câu hợp lệ theo ngữ pháp; token khác bị gán xác suất 0. llama.cpp hỗ trợ việc này bằng ngữ pháp dạng GBNF. Nhóm em sinh ngữ pháp riêng cho từng bản ghi từ danh sách sự kiện: một câu, tên nguồn âm lấy từ từ điển, thời điểm lấy đúng từ sự kiện, đi theo thứ tự thời gian, mỗi sự kiện nhắc tối đa một lần. Mô hình chỉ còn chọn nhắc sự kiện nào, dùng liên từ nào và dừng ở đâu. Vì vậy nó không thể nhắc nguồn âm ngoài danh sách. Cách "ràng buộc + phủ" bắt buộc nhắc sự kiện đầu tiên của mỗi lớp, nên bỏ sót bằng 0.
:::

**Hỏi tiếp:** *"Vậy 0 ảo giác là hiển nhiên, đo làm gì?"* Xem E5.

### B41. Mô hình ngôn ngữ hiểu câu hỏi thế nào? Hiểu sai thì sao?

*[T] · Slide 11, 37 · Mục 4.7; Bảng 6.11*

::: {custom-style="Trả lời"}
Dạ, câu hỏi tiếng Việt hoặc tiếng Anh được gửi cho Qwen3.5-9B chạy trên máy, kèm lời nhắc có chỉ dẫn và bốn ví dụ mẫu. Đầu ra bị ép theo một lược đồ JSON sinh từ 21 lớp và bốn điều kiện thời gian, nên không thể tạo ra lớp hay điều kiện không tồn tại: trên 240 câu thử, 240 đầu ra đúng lược đồ. Nhưng mô hình vẫn có thể hiểu sai nghĩa, nhất là đảo vai trò hai lớp trong điều kiện thời gian: độ đúng điều kiện thời gian là 0,767 trên câu theo mẫu. Vì vậy giao diện tách hai bước: hệ thống hiện bộ lọc thành thẻ, người dùng sửa nếu sai rồi mới bấm tìm. Nếu mô hình ngôn ngữ không chạy, người dùng vẫn tự đặt bộ lọc được.
:::

### B42. Bốn quan hệ thời gian định nghĩa chính xác thế nào?

*[T] · Slide 11 · Mục 4.7; Hình 4.10*

::: {custom-style="Trả lời"}
Dạ, với hai sự kiện a và b trong cùng bản ghi và dung sai ε (mặc định 0): before là a kết thúc không muộn hơn lúc b bắt đầu cộng ε; after là a bắt đầu không sớm hơn lúc b kết thúc trừ ε; overlaps là hai khoảng giao nhau; within là a nằm trọn trong b. Một cặp thỏa within thì cũng thỏa overlaps. Mỗi điều kiện viết một lần bằng SQL để truy hồi và một lần bằng Python để tính mức liên quan từ nhãn gốc; có kiểm thử chạy SQL và so với Python để hai cách cho cùng kết quả.
:::

**Hỏi tiếp:** *"Trong câu trả lời có chữ 'sau đó', vậy hai sự kiện có thể chồng nhau không?"* Có. Mẫu câu nối các sự kiện bằng "sau đó" theo thứ tự lúc bắt đầu, nên "sau đó" chỉ nghĩa là bắt đầu muộn hơn, không phải không chồng nhau. Điều kiện before thì chặt hơn: a phải kết thúc trước khi b bắt đầu.

### B43. Hệ thống trả lời được những câu hỏi nào, không trả lời được những câu nào?

*[T] · Slide 11 · Mục 1.4, 4.7, 7.3*

::: {custom-style="Trả lời"}
Dạ, trả lời được ba loại điều kiện, dùng riêng hoặc kết hợp: những lớp phải có mặt ("bản ghi nào có tiếng chim và tiếng nhạc"), thời lượng tối thiểu của một lớp ("tiếng tàu kéo dài hơn 10 giây"), và quan hệ thời gian giữa hai lớp ("tiếng chim trước tiếng còi xe"). Chưa trả lời được câu hỏi tổng quát về bản ghi đang mở như "trong bản ghi này có những âm gì", câu hỏi theo giờ tuyệt đối, hay câu hỏi về độ to. Báo cáo ghi các giới hạn này ở mục 7.3.
:::

### B44. Sao lọc điều kiện trước rồi mới xếp theo vector?

*[T] · Slide 11 · Mục 2.6, 4.7*

::: {custom-style="Trả lời"}
Dạ, vì tìm theo vector không bảo đảm điều kiện cứng. Một bản ghi có tiếng còi xe trước tiếng chim có thể rất gần nghĩa với câu "tiếng chim trước tiếng còi xe", nhưng sai điều kiện. Số đo cho thấy điều đó: chế độ chỉ ngữ nghĩa chỉ có khoảng 27% kết quả thỏa bộ lọc ở ba kho đầu, còn chế độ kết hợp 100%. Lọc trong cùng một câu SQL với xếp hạng vector cũng đơn giản hơn ghép hai hệ riêng. Cái giá là bộ lọc chạy trên sự kiện dự đoán, nên bản ghi liên quan mà SED bỏ sót sự kiện sẽ bị loại; chế độ bổ sung ra đời để bù chỗ này.
:::

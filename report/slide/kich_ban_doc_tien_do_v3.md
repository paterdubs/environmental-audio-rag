# Kịch bản đọc: báo cáo tiến độ với GVHD (bộ slide v3)

Dùng cùng `report/slide_tien_do_gvhd_v3.pptx` (19 slide). Viết để đọc thành tiếng trong lúc chia sẻ màn hình.

**Cách dùng**

- Dòng *Chỉ vào* (in nghiêng) cho biết lúc đó đưa chuột tới đâu trên slide, không cần đọc lên.
- Đoạn có ghi **(có thể bỏ)** dùng để rút ngắn khi thiếu giờ.
- Thời lượng: đọc đủ khoảng 24 phút (tính 170 tiếng mỗi phút; số đọc lâu hơn chữ), bỏ các đoạn (có thể bỏ) còn khoảng 22 phút. Cần ngắn hơn nữa thì ở slide 4, 6, 11 và 17 chỉ đọc câu đầu và câu kết luận, còn khoảng 19 phút.
- Số đọc đúng như trên slide, ví dụ 0,2965 đọc "không phẩy hai chín sáu lăm". Với số dài, đọc ý chính trước rồi mới đọc số.
- Nếu hai người cùng trình bày, chia như ghi chú trong tệp PowerPoint: Phát đọc slide 1–7 và 17–19, Tính đọc slide 8–16. Chỗ đổi người có đánh dấu ⇄.
- Cuối tệp có sáu câu thầy có thể hỏi, kèm ý trả lời.

---

## Slide 1 · Bìa (khoảng 30 giây)

Dạ em chào thầy. Hôm nay nhóm em xin báo cáo tiến độ khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".

Ở buổi giữa kỳ nhóm em đã trình bày hệ thống và các kết quả ban đầu. Vì vậy hôm nay em chỉ trình bày những gì mới làm từ sau giữa kỳ đến bản báo cáo cuối. Cuối buổi nhóm em có ba điểm muốn xin ý kiến thầy trước khi bảo vệ.

*(Sang slide 2)*

---

## Slide 2 · Nội dung và kết quả chính (khoảng 1 phút)

*Chỉ vào: danh sách năm phần bên trái.*

Phần báo cáo gồm năm phần: từ giữa kỳ đến nay; phát hiện sự kiện; mô tả và truy hồi; ứng dụng và báo cáo; cuối cùng là tổng kết.

*Chỉ vào: bốn ô số bên phải.*

Bốn ô bên phải là bốn thay đổi chính so với giữa kỳ, tất cả đo trên tập kiểm tra:

- F1 theo sự kiện micro tăng từ **0,164 lên 0,297**, nhờ một bước gọi là LBR mà em sẽ trình bày ở phần 2.
- Cấu hình LBR dùng cho ứng dụng có độ phủ sự kiện **0,8203**, tức hơn bốn phần năm số sự kiện thật được phát hiện.
- Truy hồi kết hợp: nDCG@10 từ **0,415 lên 0,670**.
- Số câu hỏi trả lời được tăng từ **65 lên 95**, trên tổng 97 câu.

*Chỉ vào: dòng "Luận điểm mới" ở dưới.*

Tuy vậy, điều mới quan trọng nhất không phải một con số mà là luận điểm ở dòng dưới: chất lượng mô tả và truy hồi đi theo **độ phủ sự kiện**, không đi theo F1. Em sẽ quay lại luận điểm này ở phần 3.

*(Sang slide 3)*

---

## Slide 3 · Giữa kỳ: ba vấn đề còn lại (khoảng 1 phút 30 giây)

Trước hết, em nhắc lại chỗ giữa kỳ dừng lại, gói trong ba vấn đề.

*Chỉ vào: ô đỏ "F1 theo sự kiện thấp".*

Thứ nhất, hệ thống khóa lúc đó (trong báo cáo cuối gọi là **hệ mốc**) có F1 theo sự kiện micro chỉ **0,164** trên tập kiểm tra, macro **0,121**.

*Chỉ vào: ô giữa, hai cột 295 và 740.*

Thứ hai, nó bỏ sót nhiều. Cột đỏ là **295** sự kiện dự đoán, cột xám là **740** sự kiện chuẩn, nghĩa là dự đoán chưa tới một nửa số sự kiện có thật.

*Chỉ vào: ô phải, 0,415 và 0,526.*

Thứ ba, truy hồi kết hợp (lọc theo nhãn rồi xếp theo ngữ nghĩa) đạt nDCG@10 **0,415**, lại thấp hơn tìm chỉ theo ngữ nghĩa là **0,526**. Nói cách khác, thêm bộ lọc làm kết quả tệ đi. nDCG@10 là điểm chất lượng xếp hạng của 10 kết quả đầu, bằng 1 là xếp hoàn hảo.

*Chỉ vào: hai dòng dưới ba ô.*

Ngoài ra còn hai điều. Thêm dữ liệu DataSEC không giúp SED, vì khoảng tin cậy của hiệu chứa 0. Và chọn hệ thống trên tập phát triển rất nhiễu: tương quan hạng giữa tập phát triển và tập kiểm tra chỉ **0,62**.

*Chỉ vào: bốn nút tên mới ở hàng cuối.*

Hàng cuối là bảng đổi tên. Trong báo cáo cuối, f2 gọi là hệ mốc, B0 là hệ cơ sở, còn V2 và V3 là hai cấu hình LBR: **LBR chính** và **LBR ứng dụng**. Từ đây em dùng tên mới.

*(Sang slide 4)*

---

## Slide 4 · Tám tuần sau giữa kỳ (khoảng 1 phút)

*Chỉ vào: dòng thời gian bảy chặng ở trên, đi từ trái sang phải.*

Tám tuần sau giữa kỳ chia thành bảy chặng.

- Từ 8 đến 14/10 là **giai đoạn O**: tối ưu SED và đổi cách chọn hệ thống sang dự đoán ngoài mẫu. Ngày 14/10 nhóm em khóa **hệ cơ sở**, đạt micro **0,1806** trên tập kiểm tra.
- Ngày 8/11 là **giai đoạn P**: thử thêm bốn hướng để tăng khả năng phát hiện, nhưng không hướng nào vượt hệ cơ sở.
- Ngày 9 và 10/11 là chặng quan trọng nhất: chẩn đoán lỗi rồi làm **LBR**, đưa micro lên **0,2965**.
- Sau đó: tra lại văn liệu và bỏ các khẳng định "lần đầu"; rà soát độc lập và thêm chế độ truy hồi bổ sung; cuối cùng viết lại báo cáo thành **bản gọn 134 trang**.

*Chỉ vào: biểu đồ cột phía dưới, rồi ba ô số bên phải.*

**(có thể bỏ)** Biểu đồ dưới là số lần chạy theo ngày. Tổng cộng **218** lần chạy, lần nào cũng lưu manifest để tái lập. Mọi lần đo trên tập kiểm tra đều được ghi sổ: **42** lượt cho SED. Mỗi cấu hình đã khóa chỉ được đo trên tập kiểm tra **một lần**.

*(Sang slide 5)*

---

## Slide 5 · Chọn hệ trên 564 bản ghi ngoài mẫu (khoảng 1 phút 30 giây)

Sang phần 2, phát hiện sự kiện. Thay đổi phương pháp đầu tiên là **cách chọn hệ thống**.

Ở giữa kỳ, nhóm em chọn hệ trên tập phát triển 134 bản ghi. Cách này hóa ra quá nhiễu: ba ứng viên qua vòng sàng lọc đều thua khi đo lại trên dữ liệu lớn hơn.

*Chỉ vào: lưới 5 × 5 bên trái.*

Vì vậy nhóm gộp tập huấn luyện và tập phát triển thành **564 bản ghi** rồi chia 5 phần, như lưới bên trái. Ở mỗi lượt, ô xanh là phần mô hình chưa học. Như vậy mỗi bản ghi có đúng một dự đoán từ mô hình chưa từng thấy nó, gọi là **dự đoán ngoài mẫu**. Mọi ứng viên đều được so trên cùng các dự đoán này bằng bootstrap ghép cặp.

*Chỉ vào: hình bên phải, các dòng xám quanh vạch 0, rồi các dòng xanh ở dưới.*

Ở hình bên phải, mỗi dòng là hiệu so với hệ cơ sở, kèm khoảng tin cậy 95%. Bảy hướng huấn luyện thêm (thêm transformer, BEATs, chưng cất tri thức, tăng cường dữ liệu…) có hiệu từ **−0,0290 đến +0,0002**, đều nằm quanh 0. Chỉ các dòng LBR màu xanh ở dưới là tách hẳn khỏi 0; LBR chính hơn hệ cơ sở **+0,0990**.

*Chỉ vào: ô 0,2342.*

Còn hệ cơ sở đạt **0,2342** trên dự đoán ngoài mẫu. Trên tập kiểm tra, nó hơn hệ mốc +0,0164, nhưng khoảng tin cậy chứa 0, nên nhóm em **không gọi là tốt hơn**.

*(Sang slide 6)*

---

## Slide 6 · Năm thế hệ SED (khoảng 1 phút)

*Chỉ vào: biểu đồ bên trái, đi từ v1 sang phải.*

Hình bên trái là năm thế hệ SED trên cùng tập kiểm tra. Chấm tròn là kết quả kiểm tra, hình thoi là điểm dùng lúc chọn hệ.

*Chỉ vào: danh sách "Mỗi thế hệ sửa gì" bên phải.*

Mỗi thế hệ sửa một nguyên nhân đã đo được:

- **SED v1** dùng CNN14, nhưng mạng này nén trục thời gian 64 lần, mỗi quyết định ứng với khoảng 0,64 giây, quá thô để đặt biên.
- **SED v2** chỉ nén 8 lần, thêm BiGRU và tăng cường dữ liệu.
- **Hệ mốc** dùng bộ mã hóa Frame-MobileNet đã tiền huấn luyện theo khung, cộng hậu xử lý cSEBB.
- **Hệ cơ sở**, làm sau giữa kỳ: năm mô hình theo năm phần dữ liệu, suy luận bằng cửa sổ chồng nhau.
- Cuối cùng là **LBR**: sửa biên sau mô hình.

*Chỉ vào: bốn nút đỏ ở hàng dưới.*

**(có thể bỏ)** Hàng đỏ phía dưới là các hướng đã thử thêm mà không vượt hệ cơ sở: BEATs đóng băng, chưng cất tri thức, cửa sổ 20 giây, và tăng cường âm lượng, dải tần.

Kết luận ở dòng cuối: sau hệ cơ sở, phần còn cải thiện được **nằm ở biên hộp, không nằm ở mô hình**. Slide sau là bằng chứng.

*(Sang slide 7)*

---

## Slide 7 · Chẩn đoán: nghe thấy, mất ở bước ghép (khoảng 1 phút 30 giây)

Trước khi thử thêm mô hình, nhóm em đếm lại lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu. Bước này không dùng tập kiểm tra.

*Chỉ vào: ô "592 / 3.294", rồi biểu đồ thanh xanh bên trái.*

Hệ chỉ khớp đúng **592 trên 3.294** sự kiện chuẩn, tức **2.702** sự kiện bị bỏ sót. Biểu đồ thanh chia các sự kiện bị bỏ sót theo loại lỗi; thanh dài nhất, 995 sự kiện, là trường hợp không có hộp nào chồng lên.

*Chỉ vào: ô "789 (53%)", rồi cột cam cao nhất ở biểu đồ giữa.*

Điểm quan trọng nằm ở ô thứ hai. Có 1.477 sự kiện không có hộp dự đoán cùng lớp. Trong đó **789 sự kiện, tức 53%**, mô hình vẫn cho xác suất từ **0,9 trở lên**, chính là cột cam cao nhất ở biểu đồ giữa. Nghĩa là **mô hình đã nghe thấy**, nhưng bước biến xác suất thành hộp sự kiện làm mất.

*Chỉ vào: hình bên phải, các thanh đỏ dài ở dưới.*

Hình bên phải cho thấy lỗi biên có hướng: với các lớp kéo dài như tàu hỏa hay máy bay phản lực, hộp bị mở sớm khoảng **1,5 giây** một cách có hệ thống.

*Chỉ vào: ô "0,4641".*

Nếu sửa biên trong khoảng 1 giây bằng chính nhãn, F1 lên **0,4641**, so với 0,2342 hiện tại. Đây là mức trần, chỉ để biết hướng này có đáng làm không.

Kết luận ở dòng dưới: lỗi có hệ thống nằm **sau mô hình**. Vì vậy nhóm em học một bước để sửa nó, không huấn luyện lại mô hình.

*(Sang slide 8)*

---

## Slide 8 · LBR: dời biên, rồi chấm lại từng hộp (khoảng 1 phút 30 giây) ⇄ *Tính*

LBR là viết tắt của *Learned Boundary Refinement*, tức tinh chỉnh biên học được, kèm chấm lại hộp. Đây là bước hậu xử lý chạy sau mô hình SED và không huấn luyện lại mô hình.

*Chỉ vào: hình minh họa bên trái. Nói rõ đây là hình dựng tay.*

Hình bên trái là minh họa dựng tay, không phải dữ liệu thật. LBR gồm hai bộ học nhỏ, đều là cây tăng cường gradient.

*Chỉ vào: nửa trên, "1. Bộ tinh chỉnh".*

Bộ thứ nhất là **bộ tinh chỉnh**. Với mỗi hộp, nó đọc điểm, độ dài, lớp và đường xác suất quanh biên, rồi dự đoán nên dời thời điểm bắt đầu và kết thúc bao nhiêu. Như trong hình, hộp của hệ cơ sở mở sớm; sau tinh chỉnh, hộp được dời về gần nhãn gốc.

*Chỉ vào: nửa dưới, "2. Bộ chấm lại", vạch ngưỡng đỏ.*

Bộ thứ hai là **bộ chấm lại**: nó ước lượng xác suất mỗi hộp là đúng. Hộp nào trên vạch ngưỡng đỏ thì giữ, dưới thì bỏ.

*Chỉ vào: danh sách "Cách làm" bên phải.*

Hai bộ này được học bằng **học chéo lồng nhau** trên 564 bản ghi ngoài mẫu, nên không bị rò nhãn. Cấu hình được ghi trước, rồi mới mở tập kiểm tra.

*Chỉ vào: hai nút xanh dưới cùng.*

Hai cấu hình khác nhau ở cách chọn ngưỡng:

- **LBR chính** lấy ngưỡng cho F1 theo sự kiện cao nhất; đây là kết quả chính của báo cáo.
- **LBR ứng dụng** lấy ngưỡng cho độ phủ cao nhất, với điều kiện độ chính xác theo giao nhau ít nhất 0,6; cấu hình này dùng trong ứng dụng.

*(Sang slide 9)*

---

## Slide 9 · LBR trên tập kiểm tra: +0,1159 (khoảng 1 phút 30 giây)

Tập kiểm tra được mở một lần cho các cấu hình đã khóa.

*Chỉ vào: biểu đồ cột bên trái.*

Trên 139 bản ghi, LBR chính tăng micro từ **0,1806 lên 0,2965**, macro từ **0,1366 lên 0,2356**.

*Chỉ vào: hình bên phải, dòng dưới cùng.*

Hình bên phải là các hiệu chính kèm khoảng tin cậy 95%. Dòng dưới cùng là LBR chính so với hệ cơ sở: **+0,1159**, và khoảng tin cậy **không chứa 0**. Đây là cải thiện lớn nhất của đề tài.

*Chỉ vào: ba ô số ở dưới.*

Ba ô dưới trả lời câu hỏi LBR có quá khớp không.

- Ô một: hiệu trên dự đoán ngoài mẫu là +0,0990, sang tập kiểm tra là +0,1159, **cùng hướng và cùng cỡ**.
- Ô hai: theo lớp, LBR tăng ở **15** lớp, giảm ở 2 lớp, 3 lớp đứng ở 0. Tăng mạnh nhất ở các lớp kéo dài bị mở sớm, đúng như chẩn đoán. Ba lớp đứng ở 0 vì mô hình gốc không sinh hộp đúng lớp; LBR chỉ sửa được hộp đã có.
- Ô ba: trên 19 lớp phù hợp bối cảnh đô thị Việt Nam, F1 tăng từ **0,1892 lên 0,3120**. Đây chỉ là lọc lớp trên DataSED, chưa phải dữ liệu thu tại Việt Nam.

*(Sang slide 10)*

---

## Slide 10 · Đánh đổi: biên chặt ≠ nghe thêm (khoảng 1 phút 45 giây)

Tuy vậy, LBR có đánh đổi, và đây là điều giữa kỳ chưa thấy được vì lúc đó nhóm chưa đo **độ phủ sự kiện**. Độ phủ sự kiện là tỷ lệ sự kiện thật có hộp dự đoán cùng lớp phủ ít nhất 10% thời lượng. Nói gọn, nó đo có phát hiện ra sự kiện hay không, mà không đòi biên khớp chặt.

*Chỉ vào: hình dòng thời gian ở trên, hàng "Nhãn gốc" trước.*

Hình trên là một bản ghi thật, S-0009 trong tập phát triển; kết quả LBR ở đây là dự đoán ngoài mẫu. Hàng đầu là nhãn gốc: tiếng chim suốt bản ghi (xanh lá), sấm (đỏ), máy bay phản lực (xanh dương) và xe chạy qua (vàng).

*Chỉ vào: lần lượt ba hàng dưới.*

Hệ mốc và LBR chính chỉ bắt được vài đoạn. LBR ứng dụng ở hàng cuối bắt được tiếng chim và sấm, nhưng thêm tiếng quạ (tím) không có trong nhãn và vẫn bỏ sót xe chạy qua.

*Chỉ vào: bốn ô số ở dưới.*

Bốn ô dưới là số trên tập kiểm tra. Độ phủ của hệ cơ sở là **0,5351**. Ở LBR chính, độ phủ còn **giảm nhẹ xuống 0,5108**, dù F1 tăng. F1 theo đoạn cũng giảm, từ 0,7260 xuống **0,5965**. Tức là LBR chính làm **biên khớp hơn**, nhưng **không phát hiện thêm sự kiện thật**.

LBR ứng dụng đi hướng ngược lại: dự đoán 668 sự kiện cho 740 sự kiện chuẩn, độ phủ **0,8203**. Đổi lại, độ chính xác theo giao nhau thấp hơn, 0,7812 so với 0,9706 của hệ cơ sở.

*(Sang slide 11)*

---

## Slide 11 · F1 khoảng 0,30 là cao hay thấp? (khoảng 1 phút 15 giây)

F1 khoảng 0,30 nghe thấp, nên nhóm em đặt nó cạnh hai mốc.

*Chỉ vào: đường đứt nét trong hình, rồi ô 51%.*

Mốc thứ nhất là các đường đứt nét: mức đồng thuận giữa hai lần gán nhãn trên **8 cặp** bản ghi giống hệt nhau của chính DataSED, tức cùng một âm thanh được gán nhãn hai lần. Với dung sai 0,2 giây, hai lần gán chỉ đồng thuận **0,5785**. LBR chính đạt khoảng **51%** mức đó.

*Chỉ vào: nhóm cột bên phải "F1 theo đoạn 1 s", rồi ô 98%.*

Nhưng ở F1 theo đoạn 1 giây, hệ cơ sở đạt khoảng **98%** của mức đồng thuận 0,7425. Như vậy, nhận ra trong từng giây có âm gì thì đã gần mức đồng thuận; **đặt biên chính xác** mới là nút thắt. Vì mẫu chỉ có 8 cặp, nhóm em không khẳng định là ngang người.

*Chỉ vào: hai dòng "Mốc công bố" ở dưới.*

**(có thể bỏ)** Mốc thứ hai là các kết quả đã công bố. Ở DCASE 2016 nhiệm vụ 3, trên ghi âm đời thực, F1 chỉ từ 0,015 đến 0,081. Hệ cơ sở DCASE 2023 trên DESED có PSDS-1 là 0,327. Dữ liệu khác nhau nên các mốc này chỉ để hình dung độ khó, không so trực tiếp.

*(Sang slide 12)*

---

## Slide 12 · Độ phủ quyết định mô tả và truy hồi (khoảng 1 phút 15 giây)

Sang phần 3, mô tả và truy hồi. Từ các kết quả trên, nhóm em rút ra **luận điểm của báo cáo cuối**.

*Chỉ vào: ba nhãn màu ở trên, rồi biểu đồ đầu tiên.*

Bốn biểu đồ so ba hệ trên tập kiểm tra: xám là hệ cơ sở, xanh dương là LBR chính, xanh lá là LBR ứng dụng. Ở biểu đồ đầu, F1 theo sự kiện, LBR chính cao nhất.

*Chỉ vào: ba biểu đồ nền xanh còn lại, quét từ trái sang phải.*

Nhưng ba biểu đồ nền xanh là độ phủ sự kiện, nDCG@10 của truy hồi kết hợp, và số câu trả lời được trên 97. Cả ba đều xếp cùng một thứ tự: **LBR ứng dụng vượt hẳn**, với nDCG@10 **0,670** và **95** câu trả lời được, còn LBR chính gần như ngang hệ cơ sở. LBR chính tăng F1 khoảng 1,6 lần mà truy hồi gần như không đổi.

*Chỉ vào: chuỗi ba khối đỏ, xanh đậm ở dưới.*

Lý do nằm ở chuỗi phía dưới. SED bỏ sót thì sự kiện đó không có trong danh sách. Bộ sinh mô tả không thêm nguồn âm ngoài danh sách, nên mô tả bỏ sót theo. Bộ lọc chỉ trả bản ghi có sự kiện thỏa điều kiện, nên truy hồi cũng bỏ sót theo.

*Chỉ vào: dòng xanh lá cuối.*

Vì vậy, muốn mô tả và câu trả lời đúng hơn thì phải **tăng độ phủ**, ở SED hoặc ở bước truy hồi, chứ không chỉ tăng F1.

*(Sang slide 13)*

---

## Slide 13 · Mô tả: không bịa, vẫn bỏ sót (khoảng 1 phút 30 giây)

*Chỉ vào: ô "0" ở góc trên.*

Với mô tả, ô đầu là kết quả đã có từ giữa kỳ. So với danh sách sự kiện dự đoán, bộ sinh có ràng buộc **không bịa**: ảo giác bằng 0. Suy diễn bối cảnh của cách viết tự do, từ 0,259 đến 0,403, cũng về 0 khi có ràng buộc.

*Chỉ vào: hình bên trái, phân biệt chấm rỗng và chấm đặc, cột "Bỏ sót" bên phải hình.*

Điểm mới là so thêm với **nhãn gốc**, trên tập phát triển. Trong hình, chấm rỗng là so với dự đoán, chấm đặc là so với nhãn gốc; nửa trái là ảo giác, nửa phải là bỏ sót. Ở hệ mốc, hệ cơ sở và LBR chính, mô tả bỏ sót **0,342 đến 0,415**, tức 34 đến 42% số lớp có thật. LBR ứng dụng giảm bỏ sót xuống **0,107**, nhưng ảo giác so với nhãn gốc lên **0,178**, vì nó dự đoán cả những lớp sai.

*Chỉ vào: dòng đỏ ở dưới cùng.*

Kết luận ở dòng đỏ: lỗi còn lại của mô tả **chủ yếu đến từ SED**, không phải từ bộ sinh.

*Chỉ vào: ba dòng cuối của danh sách bên phải.*

**(có thể bỏ)** Ngoài ra có ba việc nhỏ. Mô tả gom theo lớp ngắn đi từ 400 xuống 119 ký tự. Nhãn "độ tin cậy thấp" mang thông tin thật: mệnh đề gắn nhãn này chỉ đúng 17 trên 98 lần, còn mệnh đề thường đúng 202 trên 228 lần. Và bộ đo ảo giác chỉ bắt được 62% nguồn âm nằm ngoài hệ lớp, nên ảo giác đo được của cách viết tự do chỉ là cận dưới.

*(Sang slide 14)*

---

## Slide 14 · Truy hồi: lọc cứng bị chặn bởi độ phủ (khoảng 1 phút 15 giây)

Ở truy hồi, câu hỏi gốc là: kết hợp, tức lọc cứng rồi xếp theo ngữ nghĩa, có tốt hơn từng thành phần không.

*Chỉ vào: biểu đồ cột bên trái, ba cặp đầu rồi cặp cuối.*

Trong biểu đồ trái, xám là chỉ ngữ nghĩa, xanh là kết hợp. Ở ba kho đầu, nơi độ phủ thấp, kết hợp đều thấp hơn chỉ ngữ nghĩa, chênh từ 0,075 đến 0,111. Chỉ ở kho LBR ứng dụng thì đảo lại: **0,670 so với 0,630**.

*Chỉ vào: hình bên phải, phần xám của các thanh.*

Vì sao? Không phải do xếp sai thứ tự, mà do **trả về quá ít kết quả**. Hình phải đếm 705 cặp (câu truy vấn, bản ghi liên quan); phần xám là các cặp bị bộ lọc loại vì SED không dự đoán đủ lớp.

*Chỉ vào: bốn ô số ở dưới.*

- Ở kho hệ cơ sở, **349 trên 705** cặp bị loại, gần một nửa.
- Ở kho LBR ứng dụng chỉ còn **127**.
- Ở kho hệ mốc, **32 trên 97** câu có danh sách kết hợp rỗng hoàn toàn.

**(có thể bỏ)** Bộ phân tích câu hỏi thành bộ lọc cũng có lỗi, nhưng chỉ làm đổi kết quả ở **4 đến 12** trên 97 câu, nhỏ hơn nhiều so với phần do SED.

*(Sang slide 15)*

---

## Slide 15 · Chế độ bổ sung: lọc trước, bù gần nghĩa (khoảng 1 phút 15 giây)

Từ phân tích đó, nhóm em thêm **chế độ bổ sung**.

*Chỉ vào: hình minh họa 10 ô bên trái, hàng "Kết hợp" rồi hàng "Bổ sung".*

Hình trái minh họa 10 ô kết quả của một câu hỏi. Chỉ lọc và kết hợp thường chỉ lấp được vài ô xanh rồi để trống. Chỉ ngữ nghĩa thì lấp đủ, nhưng phần lớn kết quả không thỏa bộ lọc. Chế độ bổ sung giữ các kết quả thỏa bộ lọc ở đầu, rồi **lấp các ô trống bằng kết quả gần nghĩa**. Định nghĩa được ghi trước và không có tham số để chỉnh; nhóm kiểm trên tập phát triển rồi đo tập kiểm tra một lần.

*Chỉ vào: hình bên phải, rồi hai ô xanh lá.*

Kết quả ở hình phải: so với chỉ ngữ nghĩa, chế độ bổ sung cao hơn **+0,041 đến +0,097**; so với kết hợp, cao hơn **+0,057 đến +0,160**. Điều này đúng ở cả bốn kho, và mọi khoảng tin cậy đều dương.

*Chỉ vào: ô đỏ "29–57%".*

Cái giá là chỉ **29 đến 57%** kết quả thỏa bộ lọc. Vì vậy câu trả lời chỉ khẳng định dựa trên phần thỏa bộ lọc, còn giao diện **tách riêng phần gần khớp** để người dùng không nhầm.

*(Sang slide 16)*

---

## Slide 16 · Ứng dụng web: thiết kế lại, chạy trên CPU (khoảng 1 phút)

Sang phần 4, ứng dụng và báo cáo. Ứng dụng web được thiết kế lại vào đầu tháng 12.

*Chỉ vào: ảnh lớn bên trái.*

Ảnh trái là màn hình chính: dòng thời gian có sóng âm, mỗi lớp một làn, các làn gom và tô màu theo 5 họ lớp; bên dưới là mô tả, mỗi câu một dòng, và bảng sự kiện.

*Chỉ vào: ảnh bên phải.*

Ảnh phải là màn hình câu trả lời. Mỗi bằng chứng có chip thời gian, bấm vào là nghe đúng đoạn đó; kết quả gần nghĩa được để riêng. Người dùng cũng sửa được bộ lọc trước khi tìm.

*Chỉ vào: ba ô số.*

Ứng dụng dùng LBR ứng dụng, vì với người dùng, ít bỏ sót quan trọng hơn biên chặt. Chạy trên CPU, trung vị **3,89 giây** cho một lần tải lên và phân tích một bản ghi (phân vị 95 là 11,96 giây), và **0,22 giây** cho một truy vấn.

**(có thể bỏ)** Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: **691 trên 692** sự kiện khớp khi chạy trên GPU. Mức khớp trên CPU thì chưa đo.

*(Sang slide 17)*

---

## Slide 17 · Báo cáo: bản gọn là bản chính (khoảng 1 phút 15 giây) ⇄ *Phát*

*Chỉ vào: hai hình ở trên, rồi hai ô 134 và 14.*

Về báo cáo, nhóm em làm **bản gọn** và dùng nó làm bản chính: **134 trang**, với **14 biểu đồ mới** vẽ từ kết quả đã khóa. Hai hình phía trên là Hình 1.1 tổng quan hệ thống, vẽ lại theo kiểu bài báo, và Hình 4.2 chuỗi phép tính, mới thêm.

*Chỉ vào: bốn nút bên phải, lần lượt.*

Bốn thay đổi chính, ứng với bốn nút bên phải:

- **Luận điểm** viết lại quanh độ phủ sự kiện, ở mục 2.2.3, kèm bảng nối câu hỏi nghiên cứu với chỉ số và bảng kết quả ở mục 4.8.
- **Thuật ngữ** được Việt hóa và thống nhất: mỗi khái niệm chỉ một tên.
- Sau khi tra lại văn liệu, đóng góp 2 và 3 được trình bày là áp dụng và mở rộng kỹ thuật đã có; nhóm **bỏ mọi khẳng định "lần đầu"**.
- Nhóm nối đề tài với **QCVN 26:2025** của Bộ Nông nghiệp và Môi trường về tiếng ồn, nhưng chỉ ở mức công cụ sàng lọc nguồn âm, không đo mức âm.

**(có thể bỏ)** Về tính minh bạch: sổ ghi 42 lượt đo SED trên tập kiểm tra, các hạn chế được gộp vào Chương 7, và phần khai báo dùng AI nằm ở Phụ lục D.

*(Sang slide 18)*

---

## Slide 18 · Giữa kỳ → hiện tại (khoảng 1 phút 15 giây)

Sang phần cuối, tổng kết.

*Chỉ vào: bốn biểu đồ, từ trái sang phải.*

Bốn biểu đồ tóm lại giữa kỳ so với hiện tại, đều trên tập kiểm tra:

- F1 micro gần **gấp đôi**, từ 0,164 lên 0,297 với LBR chính.
- Số sự kiện dự đoán (trên 740 sự kiện chuẩn) từ 295 lên **668** với LBR ứng dụng.
- nDCG@10 truy hồi kết hợp từ 0,415 lên **0,670**, và số câu trả lời được từ 65 lên **95** trên 97, cũng với LBR ứng dụng.

*Chỉ vào: hàng bảy mục tiêu.*

Hàng dưới là mức đạt bảy mục tiêu.

- **Đạt**: dữ liệu; phân loại 22 lớp với macro-F1 0,8466; mô tả. Riêng mục DataSEC đã đo được chuyển giao, kết quả là âm tính.
- **Một phần**: SED mới đạt khoảng 51% mức đồng thuận giữa hai lần gán nhãn; truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho.
- **Có giới hạn**: ứng dụng chạy được, nhưng chạy trên CPU và chưa thử với người dùng thật.

*Chỉ vào: dòng đỏ cuối.*

Dòng cuối là hai điều nhóm em phải nói thẳng: PSDS-2 giảm khi thêm LBR, từ 0,745 xuống 0,612; và kết quả về DataSEC vẫn là âm tính.

*(Sang slide 19)*

---

## Slide 19 · Giới hạn · Việc còn lại · Xin ý kiến (khoảng 1 phút 30 giây)

*Chỉ vào: cột "Giới hạn".*

Slide cuối gồm ba cột. Cột đầu là các giới hạn nhóm em sẽ nói thẳng trước hội đồng:

- LBR có đánh đổi: F1 theo đoạn và PSDS-2 đều giảm, như em đã trình bày.
- Hệ cơ sở hơn hệ mốc chưa có ý nghĩa thống kê, vì khoảng tin cậy chứa 0.
- Tập kiểm tra chỉ 139 bản ghi nên khoảng tin cậy rộng, và LBR chưa được kiểm trên bộ dữ liệu khác.
- Chưa có bản ghi thu tại Việt Nam; tập 19 lớp chỉ là lọc lớp trên DataSED.
- Bộ phân tích câu hỏi đúng hoàn toàn 0,855; bộ đo ảo giác chỉ bắt được 62% nguồn âm ngoài hệ lớp.

*Chỉ vào: cột "Việc còn lại".*

Cột giữa là phần hồ sơ nhóm em tự hoàn thiện: nhật ký tuần 5 đến 7 và tuần 9; nơi, ngày và chữ ký ở Lời cảm ơn; sửa phần khai báo AI cho đúng thực tế. Nhóm em sẽ không huấn luyện lại và không mở thêm tập kiểm tra.

*Chỉ vào: cột "Xin ý kiến thầy".*

Cuối cùng, nhóm em xin ý kiến thầy ba điểm ạ.

1. Trước hội đồng, nhóm em định nêu LBR chính là kết quả chính, còn LBR ứng dụng là cấu hình cho ứng dụng. Thầy thấy cách nêu này đã ổn chưa ạ?
2. Phần khai báo dùng AI ở Phụ lục D nên chi tiết đến mức nào ạ?
3. Thời lượng trình bày và số slide cho buổi bảo vệ là bao nhiêu thì phù hợp ạ?

Em xin cảm ơn thầy đã lắng nghe.

---

## Phụ: câu thầy có thể hỏi

Ý trả lời ngắn, số lấy từ bản gọn. Không cần đọc nguyên văn.

**1. LBR học trên chính dữ liệu đó, có bị quá khớp hay rò nhãn không?**
LBR được học bằng học chéo lồng nhau trên 564 bản ghi ngoài mẫu, nên không bản ghi nào được chấm bởi bộ học đã thấy nhãn của nó. Cấu hình được ghi trước rồi mới mở tập kiểm tra, và chỉ mở một lần. Hiệu trên tập kiểm tra (+0,1159) cùng hướng và cùng cỡ với hiệu ngoài mẫu (+0,0990). LBR tăng ở 15 trên 20 lớp, mạnh nhất ở đúng các lớp bị mở sớm như chẩn đoán.

**2. Độ phủ sự kiện tính thế nào?**
Một sự kiện chuẩn được tính là đã phát hiện khi các dự đoán cùng lớp phủ ít nhất 10% thời lượng của nó. Độ phủ là tỷ lệ sự kiện chuẩn đạt điều kiện đó. Đây là phần độ đầy đủ theo giao nhau của PSDS (mục 2.2.3), không đòi biên khớp chặt.

**3. Vì sao PSDS-2 giảm khi thêm LBR?**
PSDS-2 chỉ đòi chồng lấp ít, nên gần với câu hỏi "có phát hiện ra không". Trên cùng dải ngưỡng log, LBR chính tăng PSDS-1 (kịch bản đòi biên khớp) từ 0,3061 lên 0,3512, nhưng giảm PSDS-2 từ 0,7452 xuống 0,6116. Điều này khớp với việc LBR làm biên khớp hơn mà không tăng độ phủ. Mọi so sánh PSDS trong báo cáo đều dùng chung dải ngưỡng log, vì với dải ngưỡng ban đầu, PSDS-2 của LBR chính chỉ ra 0,2960 do nhiều hộp có điểm thấp hơn ngưỡng nhỏ nhất.

**4. DataSEC không giúp thì có nên bỏ không?**
Kết luận là không có bằng chứng DataSEC giúp: với SED v2, hiệu C − B là −0,0029, khoảng tin cậy từ −0,0254 đến +0,0199. Kết quả này không loại trừ một lợi ích nhỏ hơn +0,0199. Tiền huấn luyện nói chung vẫn giúp rõ: nhánh học từ đầu đạt 0,0360, nhánh tiền huấn luyện AudioSet đạt 0,0621. DataSEC chỉ có nhãn cho cả đoạn, không có thời điểm bắt đầu và kết thúc. Hướng tiếp theo ghi ở Chương 7 là huấn luyện chung nhãn mạnh của DataSED với nhãn yếu của DataSEC.

**5. Vì sao không thử thêm mô hình mạnh hơn?**
Nhóm đã thử bảy hướng huấn luyện thêm (slide 5), hiệu đều nằm trong khoảng −0,0290 đến +0,0002 so với hệ cơ sở. Chẩn đoán ở slide 7 cho thấy 53% số sự kiện bị mất dù mô hình cho xác suất từ 0,9 trở lên, tức lỗi nằm ở bước ghép hộp. Ngoài ra, mỗi lần mở thêm tập kiểm tra làm giảm giá trị của các số đã khóa.

**6. Hệ cơ sở không hơn hệ mốc có ý nghĩa, sao vẫn chọn nó?**
Hệ được chọn theo luật ghi trước, trên 564 bản ghi ngoài mẫu: hệ cơ sở đạt 0,2342 ở đó. Trên tập kiểm tra, nó hơn hệ mốc +0,0164 nhưng khoảng tin cậy chứa 0, nên báo cáo không gọi là tốt hơn. Hệ cơ sở gồm năm mô hình theo năm phần dữ liệu, nên có sẵn dự đoán ngoài mẫu cho cả 564 bản ghi, là dữ liệu LBR cần để học.

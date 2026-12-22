
# Phần A. Mười hai câu gần như chắc chắn bị hỏi

Mười hai câu này đụng vào tên đề tài, đóng góp chính và độ tin của số liệu. Hai bạn đều nên nói được cả mười hai câu, không chỉ câu thuộc mảng của mình.

### A1. Đề tài ghi "dựa trên RAG", vậy RAG nằm ở đâu?

*[T] · Slide 8, 11 · Mục 1.1, 2.6, 4.7; Bảng 2.1; Hình 4.9*

::: {custom-style="Trả lời"}
Dạ, RAG nằm ở chức năng thứ ba là truy vấn, và có đủ ba khâu. Khâu R, truy hồi: hệ thống lọc kho sự kiện bằng một câu SQL theo lớp, thời lượng và quan hệ thời gian, rồi xếp các bản ghi thỏa điều kiện theo vector BGE-M3. Khâu A, ghép bằng chứng: với mỗi bản ghi, hệ thống chọn đúng những sự kiện làm cho bộ lọc đúng. Khâu G, sinh: câu trả lời được viết chỉ từ các sự kiện đó, kèm mã bản ghi và khoảng thời gian để nghe lại.

Kho tri thức mà RAG truy hồi chính là kho sự kiện do hai chức năng trước tạo ra: phát hiện cho ra sự kiện, sinh mô tả cho ra mô tả và tài liệu có vector. Vì vậy cả hệ thống xoay quanh RAG.

Chỗ khác RAG kinh điển là khâu G: nhóm em dùng mẫu câu cố định thay cho mô hình sinh, để mọi khẳng định trong câu trả lời đều chỉ về một sự kiện có thật trong kho. Trên tập kiểm tra, tỷ lệ khẳng định thiếu bằng chứng là 0 ở mọi cấu hình. Mô hình ngôn ngữ Qwen3.5-9B chỉ dùng để đổi câu hỏi thành bộ lọc.
:::

**Hỏi tiếp:**

- *"Không dùng mô hình ngôn ngữ để sinh thì còn gọi là RAG được không?"* Theo Lewis và cộng sự (2020), RAG là truy hồi từ kho ngoài rồi sinh dựa trên phần truy hồi được. Nhóm giữ đủ ba khâu, chỉ thay bộ sinh nơ-ron bằng bộ sinh theo mẫu; Bảng 2.1 đặt hai cách cạnh nhau. Lý do có số đo: ở bài toán gần là sinh mô tả (Câu hỏi 2), mô hình ngôn ngữ viết tự do thêm bối cảnh vào 0,259 đến 0,403 số mô tả; khi ràng buộc đủ chặt để không sai thì câu gần như câu mẫu. Hướng phát triển ở mục 7.4 là đưa mô hình ngôn ngữ vào khâu G nhưng ràng buộc bằng ngữ pháp sinh từ bằng chứng.
- *"Vậy mô hình ngôn ngữ trong đề tài làm những gì?"* Hai việc: trong ứng dụng, đổi câu hỏi tiếng Việt hoặc tiếng Anh thành bộ lọc JSON (bước 3.2); trong thí nghiệm Câu hỏi 2, sinh mô tả tự do và có ràng buộc để so ảo giác.
- *"Cho ví dụ một câu trả lời thật."* Ví dụ ở mục 4.7: câu "Có tiếng người nói trước tiếng động cơ xe chạy không tải không?" được đổi thành điều kiện before; câu trả lời là "1 trong 1 kết quả đầu thoả bộ lọc. Trong upload:caf44de3…, tiếng người nói ở 18,2–19,4 giây, sau đó tiếng động cơ xe chạy không tải ở 119,5–130,7 giây."

::: {custom-style="Lưu ý"}
Không nói "hệ thống không dùng mô hình ngôn ngữ" và không nói "khâu G dùng mô hình ngôn ngữ". Câu đúng là: mô hình ngôn ngữ hiểu câu hỏi, mẫu câu viết câu trả lời.
:::

### A2. Đóng góp thật sự của nhóm là gì?

*[P] · Slide 39, 40 · Mục 1.5; Bảng 1.3; Mục 2.8*

::: {custom-style="Trả lời"}
Dạ, nhóm em tách làm ba mức. Phần nhóm em đề xuất là LBR, bước học cách dời biên và chấm lại hộp sự kiện sau mô hình SED. Ý tưởng đến từ việc đếm lỗi của chính hệ cơ sở: 789 sự kiện bị bỏ dù mô hình cho xác suất từ 0,9 trở lên. LBR nâng F1 theo sự kiện micro trên tập kiểm tra từ 0,1806 lên 0,2965, khoảng tin cậy của hiệu không chứa 0.

Đi kèm là hai kết quả: các con số SED trên DataSED, vì bài báo công bố bộ dữ liệu không báo mô hình cơ sở nào và trong phạm vi nhóm em tra cứu chưa thấy ai báo F1 theo sự kiện trên bộ này; và nhận xét rằng mô tả và câu trả lời đúng đến đâu phụ thuộc vào độ phủ sự kiện chứ không chỉ F1.

Bốn đóng góp còn lại (sinh mô tả có ràng buộc, bộ chỉ số bám sát, kiểm trùng giữa hai bộ dữ liệu, RAG có quan hệ thời gian giữa hai sự kiện) là áp dụng và mở rộng kỹ thuật đã có; báo cáo ghi đúng như vậy ở Bảng 1.3. Mô hình và thư viện như Frame-MobileNet, cSEBB, BGE-M3, Qwen, pgvector, sed_eval là của người khác, nhóm em chọn và cấu hình.
:::

**Hỏi tiếp:**

- *"Nếu chỉ chọn một?"* Về số liệu là LBR; về hiểu biết là nhận xét độ phủ, vì nó chỉ ra nên cải thiện ở đâu.
- *"Cây tăng cường gradient trong LBR đâu phải của các em?"* Dạ đúng, đó là HistGradientBoosting của scikit-learn. Phần của nhóm là tìm ra chỗ hỏng nằm ở biên hộp, đặt việc sửa biên thành bài toán học trên đường xác suất quanh biên, và cách học chéo lồng nhau để nhãn không lọt vào bước đo.
- *"Đóng góp 6 (giao thức đánh giá) có gì mới?"* Báo cáo ghi rõ đó là quy trình, không phải phương pháp mới; nêu ra để hội đồng tin số liệu.

### A3. Giải thích LBR trên slide 10

*[P] · Slide 10, 27, 28 · Mục 4.5; Bảng 4.5; Hình 4.4, 4.5, 4.6*

::: {custom-style="Trả lời"}
Dạ, LBR có bốn bước như trên slide. Bước 1: lấy các hộp ứng viên do cSEBB tạo ra, giữ những hộp có điểm từ 0,5 trở lên. Ngưỡng này thấp hơn 0,9 của hệ cơ sở, để LBR xét lại cả những hộp hệ cơ sở đã bỏ. Bước 2: với mỗi biên của hộp, đọc đường xác suất của chính lớp đó trong cửa sổ ±4 giây, mỗi 0,08 giây, được 101 giá trị; cộng thêm thông tin hộp, lớp của hộp và xác suất lớn nhất của các lớp khác, tổng là 147 đặc trưng. Bước 3: bộ tinh chỉnh, gồm hai mô hình hồi quy, dự đoán biên đầu và biên cuối cần dời bao nhiêu giây. Bước 4: bộ chấm lại, một mô hình phân loại, cho điểm mới xem hộp sau khi dời có đúng không; hộp vượt ngưỡng thì giữ.

Cả ba mô hình là cây tăng cường gradient, học trên dự đoán ngoài mẫu của 564 bản ghi. Mô hình SED không bị huấn luyện lại; LBR chỉ đọc xác suất mà mô hình đã cho.

Ví dụ trên slide là bản ghi S-0156, lớp chuông. Ba số 0,88, 0,92 và 0,51 là điểm cSEBB của ba hộp ứng viên. Hệ cơ sở chỉ giữ hộp từ 0,9 nên bỏ hộp 0,88; LBR dời biên rồi chấm lại, giữ hai hộp và bỏ hộp 0,51.
:::

**Hỏi tiếp:**

- *"Đích học của bộ tinh chỉnh là gì?"* Độ dời có dấu từ biên của hộp tới biên gần nhất của một sự kiện thật cùng lớp có chồng lên hộp: $\Delta_{on} = s^* - s$, $\Delta_{off} = e^* - e$. Hộp không chồng sự kiện thật nào, hoặc cần dời quá 4 giây, thì không dùng để học.
- *"Bộ chấm lại học nhãn gì?"* Ở LBR chính, nhãn là hộp đã dời có khớp theo tiêu chí của F1 theo sự kiện không (biên đầu lệch không quá 0,2 s). Đầu vào 271 chiều: 147 đặc trưng biên đầu, 122 giá trị đường xác suất quanh biên cuối, và hai độ dời vừa dự đoán.
- *"Sau khi dời, hai hộp chồng nhau thì sao?"* Hộp cùng lớp chồng hoặc chạm nhau được gộp làm một; biên được kẹp trong độ dài bản ghi; hộp ngắn nhất 0,04 s để không bị đảo ngược.
- *"Siêu tham số chọn thế nào?"* Không dò: 300 cây, hệ số học 0,05, tối đa 31 lá, ít nhất 20 mẫu mỗi lá, ghi trước khi chạy, dùng chung cho cả ba mô hình.

::: {custom-style="Lưu ý"}
Nói rõ LBR nối tiếp cSEBB, không thay cSEBB. Nói rõ ví dụ S-0156 và S-0443 là bản ghi nhóm chọn để minh họa (LBR làm tốt ở đó), không đại diện cho mọi bản ghi; số tổng hợp ở slide 14 và 15.
:::

### A4. F1 khoảng 0,30 có thấp quá không? Hệ thống có dùng được không?

*[P] · Slide 15, 16, 24, 25 · Mục 6.5; Bảng 6.7, 6.8*

::: {custom-style="Trả lời"}
Dạ, nhìn riêng thì 0,30 thấp, nhưng có ba điều cần đặt cạnh. Thứ nhất, chỉ số này rất chặt: biên đầu lệch quá 0,2 giây là tính sai, kể cả với một lượt máy bay dài 38 giây. DataSED có 8 cặp bản ghi giống hệt được gán nhãn hai lần; hai lần gán nhãn đó so với nhau chỉ đạt F1 theo sự kiện 0,5785. LBR chính đạt khoảng 51% mức đó. Khi chấm theo đoạn 1 giây, hệ cơ sở đạt 0,7260, khoảng 98% mức đồng thuận 0,7425. Nghĩa là nhận ra có âm hay không trong từng giây đã gần mức nhất quán của nhãn; định vị biên mới là nút thắt.

Thứ hai, chưa có ai báo số trên DataSED để so. Các mốc DCASE dùng dữ liệu khác: ví dụ DCASE 2016 nhiệm vụ 3 trên ghi âm đời thực có F1 theo sự kiện từ 0,015 đến 0,081 trên 16 hệ. Nhóm em chỉ đặt cạnh để hình dung độ khó, không so trực tiếp.

Thứ ba, ứng dụng không dùng cấu hình tối đa F1 mà dùng LBR ứng dụng: độ phủ sự kiện 0,8203, tức khoảng 82% sự kiện thật có hộp cùng lớp chồng lên, với độ chính xác theo giao nhau 0,7812. Hệ thống là công cụ sàng lọc: chỉ ra đoạn đáng nghe lại, người dùng bấm vào là nghe được.
:::

::: {custom-style="Lưu ý"}
Không nói "gần bằng người" hay "đạt 51% so với con người": mẫu đồng thuận chỉ có 8 cặp, báo cáo gọi 0,5785 là mức đồng thuận quan sát, không phải trần tuyệt đối. Không nói "tương đương DCASE".
:::

### A5. Làm sao chắc là không rò dữ liệu và không chỉnh theo tập kiểm tra?

*[P] · Slide 15, 31 · Mục 3.3, 4.5, 4.8, 6.8; Bảng 3.1*

::: {custom-style="Trả lời"}
Dạ, nhóm em có bốn lớp bảo vệ. Một, về dữ liệu: kiểm trùng ba tầng trước khi chia tập, gồm cả giữa DataSEC và DataSED; chia tập theo nhóm trùng nên tệp giống nhau luôn cùng một tập; cổng kiểm D4 đạt 5/5 và tập chia khóa bằng mã băm SHA-256. Hai, về chọn cấu hình: mọi lựa chọn làm trên tập phát triển hoặc trên dự đoán ngoài mẫu, luật chọn ghi trước và lưu vào git trước khi sinh dự đoán cho tập kiểm tra. Ba, với LBR: học chéo lồng nhau, nhãn của phần dữ liệu nào thì không được dùng ở bất kỳ bước nào áp lên chính phần đó; có kiểm thử tự động cho điều này. Bốn, mọi lần dùng tập kiểm tra được ghi sổ.

Sổ có 42 lượt đánh giá SED trên tập kiểm tra, nên nhóm em không nói tập kiểm tra chỉ mở một lần. Điều nhóm em bảo đảm là mỗi cấu hình đã khóa chỉ đo một lần và không cấu hình nào được chọn lại sau khi xem kết quả. Ví dụ: tổ hợp BEATs đóng băng có F1 micro trên tập kiểm tra 0,1817, cao hơn hệ mốc 0,1643, nhưng nhóm em vẫn giữ hệ mốc vì đó là lựa chọn đã khóa.
:::

**Hỏi tiếp:**

- *"Chế độ truy hồi bổ sung chẳng phải nghĩ ra sau khi xem lỗi trên tập kiểm tra?"* Dạ đúng, báo cáo ghi rõ ở mục 4.7 và 6.8. Nhóm ghi lại cách làm trước, kiểm trên tập phát triển, rồi mới đo trên tập kiểm tra một lần; chế độ này không có tham số để chỉnh. Dù vậy hướng thử vẫn do kết quả trước gợi ý, nên đó là điểm yếu nhóm tự nêu.
- *"Không hiệu chỉnh cho việc so nhiều lần à?"* Dạ, khoảng tin cậy không hiệu chỉnh; báo cáo ghi ở mục 6.8. Chỉ phép so LBR chính với hệ cơ sở được định trước.

### A6. Vì sao có hai cấu hình LBR? Số nào là số chính?

*[P] · Slide 16, 23, 24 · Mục 4.5, 6.4; Bảng 6.6, 6.7*

::: {custom-style="Trả lời"}
Dạ, số chính là của LBR chính: F1 theo sự kiện micro 0,2965 trên tập kiểm tra. LBR ứng dụng dùng chung bộ tinh chỉnh biên, chỉ khác hai chỗ: bộ chấm lại học nhãn "giao nhau", tức hộp chồng lên một sự kiện cùng lớp ít nhất 10% thời lượng, thay vì nhãn khớp biên 0,2 giây; và ngưỡng chọn cho độ phủ sự kiện cao nhất, với điều kiện độ chính xác theo giao nhau không dưới 0,6.

LBR ứng dụng được đề ra sau khi nhóm em thấy LBR chính làm giảm độ phủ trên dự đoán ngoài mẫu, nên báo cáo không dùng nó làm số chính. Nó được khóa trước khi đo trên tập kiểm tra. Ứng dụng cần ít bỏ sót nên dùng cấu hình này: độ phủ 0,8203 so với 0,5108 của LBR chính, đổi lại F1 micro chỉ 0,2287.
:::

::: {custom-style="Lưu ý"}
Không nói "hai cấu hình dùng chung bộ học, chỉ khác ngưỡng": sai, vì bộ chấm lại của LBR ứng dụng học nhãn khác. Đây là lỗi từng có trong một bản kịch bản cũ.
:::

### A7. LBR tăng F1 nhưng độ phủ, F1 theo đoạn và PSDS-2 lại giảm. Vậy LBR có thật sự tốt hơn?

*[P] · Slide 29, 24 · Mục 4.5, 6.4; Bảng 6.6, 6.7*

::: {custom-style="Trả lời"}
Dạ, LBR chính tốt hơn ở đúng việc nó được thiết kế để làm là đặt biên, chứ không tốt hơn mọi mặt, và nhóm em ghi rõ cái giá đó. Trên tập kiểm tra, so với hệ cơ sở: F1 theo sự kiện micro tăng 0,1806 lên 0,2965 và PSDS-1 tăng 0,3061 lên 0,3512, vì hai chỉ số này đòi biên khớp. Ngược lại, độ phủ sự kiện giảm 0,5351 xuống 0,5108, F1 theo đoạn giảm 0,7260 xuống 0,5965 và PSDS-2 giảm 0,7452 xuống 0,6116, vì ba chỉ số này chỉ đòi chồng lấp.

Lý do: bộ chấm lại của LBR chính học "hộp có biên khớp 0,2 giây", nên nó bỏ cả những hộp đúng lớp mà biên chưa đủ khớp. Vì thế ứng dụng dùng LBR ứng dụng. Riêng LBR ứng dụng ở điểm F1 thì cao hơn hệ cơ sở ở cả năm cột của Bảng 6.7, chỉ PSDS-2 vẫn thấp hơn.
:::

**Hỏi tiếp:**

- *"F1 tăng mà độ phủ giảm, có mâu thuẫn không?"* Không. F1 theo sự kiện đòi biên khớp; độ phủ chỉ đòi chồng ít nhất 10%. LBR chính biến nhiều hộp lệch biên thành hộp khớp (tăng F1) nhưng bỏ bớt hộp chồng đúng mà lệch biên (giảm độ phủ).

### A8. Câu hỏi 1 cho kết quả âm tính. Vậy DataSEC dùng để làm gì?

*[P] · Slide 6, 33 · Mục 6.2; Bảng 6.4*

::: {custom-style="Trả lời"}
Dạ, kết quả âm tính vẫn là câu trả lời cho câu hỏi nghiên cứu. Với cả hai thế hệ SED và nhiều lần huấn luyện mỗi nhánh, hiệu giữa nhánh C (học thêm DataSEC) và nhánh B (chỉ AudioSet) có khoảng tin cậy chứa 0: −0,0071 với SED v1 và −0,0029 với SED v2. Dao động giữa các lần huấn luyện lớn ngang hiệu giữa hai nhánh. Nhóm em không loại trừ một lợi ích nhỏ hơn cận trên của khoảng tin cậy, nhưng không có bằng chứng nó tồn tại.

Tiền huấn luyện nói chung thì giúp rõ: nhánh A học từ đầu chỉ đạt 0,0360, nhánh B 0,0621. Ngoài ra DataSEC còn cho mô hình phân loại 22 lớp với macro-F1 0,8466, và việc kiểm trùng giữa hai bộ tìm ra bản trùng thật, có cặp nằm ngay trong tập phát triển.
:::

**Hỏi tiếp:**

- *"Vì sao các em nghĩ DataSEC không giúp?"* Đây là giả thuyết của nhóm, chưa kiểm riêng: AudioSet đã rất lớn (hơn 5.000 giờ) so với DataSEC (23,71 giờ), và nhãn theo đoạn của DataSEC không dạy mô hình đặt biên, trong khi lỗi chính của SED nằm ở biên.
- *"Sao không chạy lại với DataSEC bản 4?"* Bản 4 ra khi tập chia đã khóa; nhóm ghi vào hạn chế và hướng phát triển.

### A9. Đề tài ứng dụng thực tế ở Việt Nam như thế nào?

*[P] · Slide 18 · Mục 1.3, 5.1; Bảng 1.1*

::: {custom-style="Trả lời"}
Dạ, ở Việt Nam tiếng ồn được quản lý theo QCVN 26:2025/BNNMT, thay quy chuẩn năm 2010. Giới hạn phụ thuộc loại nguồn (công trường, loa, giao thông đường bộ, đường sắt), khung giờ (ngày, tối, đêm) và thời gian phát ra tiếng ồn. Máy đo thông thường chỉ cho một con số mức ồn; hệ thống của nhóm em trả lời nguồn nào, lúc nào, kéo dài bao lâu. Bảng 1.1 là cách nhóm em ghép lớp âm thanh với loại nguồn của quy chuẩn, ví dụ `workshop` với công trường, `vehicle_pass_by` với giao thông đường bộ.

Nhưng nhóm em nói rõ giới hạn: quy chuẩn đòi máy đo mức âm loại 1 đã kiểm định, còn hệ thống không đo dBA. Vì vậy nó là công cụ sàng lọc, giúp chọn đoạn cần nghe lại hoặc cần đo, không phải bằng chứng vi phạm. Nhóm em cũng chưa thử trên bản ghi thu tại Việt Nam.
:::

**Hỏi tiếp:**

- *"Kết quả 19 lớp là gì?"* Bỏ hai lớp ít gặp ở đô thị Việt Nam (`propeller_aircrafts`, `crows_seagulls_magpies`) rồi chấm lại: LBR chính 0,3120 micro, hệ cơ sở 0,1892. Đây chỉ là lọc lớp trên DataSED, không phải dữ liệu Việt Nam.
- *"Ai sẽ dùng?"* Mục 5.1 giả định ba kiểu người dùng: cán bộ quan trắc nhận phản ánh tiếng ồn, ban quản lý tòa nhà, nhóm nghiên cứu cảnh âm. Đây là giả định, chưa phỏng vấn người dùng thật.

::: {custom-style="Lưu ý"}
Không nói hệ thống "phát hiện vi phạm" hay "phát hiện karaoke". Hệ thống chỉ gọi tên nguồn nghe được ("có nhạc"), không kết luận loại cơ sở.
:::

### A10. Hạn chế lớn nhất là gì? Hướng phát triển?

*[P] · Slide 18 · Mục 7.3, 7.4*

::: {custom-style="Trả lời"}
Dạ, hạn chế lớn nhất là hệ thống chưa được thử trên bản ghi thu tại Việt Nam hay bất kỳ dữ liệu nào ngoài DataSEC và DataSED. Thứ hai, tập kiểm tra chỉ có 139 bản ghi có nhãn, nên nửa độ rộng khoảng tin cậy của hiệu micro khoảng 0,022 đến 0,043; cải tiến nhỏ hơn cỡ đó không phân biệt được với nhiễu. Thứ ba, LBR chưa được kiểm trên bộ dữ liệu khác, và đánh đổi PSDS-2 cùng độ phủ. Thứ tư, bộ đo mô tả dựa trên từ điển, mới đối chiếu với một người đọc trên 60 mô tả. Thứ năm, truy vấn chỉ hiểu ba loại điều kiện, và ứng dụng chưa có đăng nhập, chưa xử lý luồng liên tục.

Hướng ưu tiên là thu bản ghi tại Việt Nam, kiểm định tính trước rồi gán nhãn một tập nhỏ. Sau đó là chạy lại Câu hỏi 1 với DataSEC bản 4, kiểm LBR trên bộ dữ liệu khác, và thử mô hình ngôn ngữ ở khâu sinh câu trả lời nhưng ràng buộc bằng ngữ pháp sinh từ bằng chứng.
:::

### A11. Vì sao chọn Frame-MobileNet mà không phải mô hình lớn hơn?

*[T] · Slide 21, 22 · Mục 4.3; Bảng 4.3, 4.4*

::: {custom-style="Trả lời"}
Dạ, Frame-MobileNet không được chọn trước mà qua hai vòng chọn có luật ghi trước. Vòng thứ nhất so 11 ứng viên của bốn họ bộ mã hóa bằng kiểm chứng chéo 5 phần trên 134 bản ghi có nhãn của tập phát triển; tổ hợp 3 mô hình Frame-MobileNet đứng đầu với F1 micro 0,2383. Nhưng nó chỉ hơn ứng viên thứ hai 0,0029, nhỏ hơn độ lệch chuẩn giữa các phần 0,0562, nên vòng này không chứng minh nó tốt hơn.

Vòng thứ hai sàng lọc các phương án thay bộ mã hóa trên tập phát triển, rồi so ngoài mẫu trên 564 bản ghi. Ba ứng viên qua sàng lọc (thêm transformer, transformer có chưng cất tri thức, BEATs huấn luyện tiếp) đều thấp hơn hệ cơ sở khi đo ngoài mẫu. Nhóm em giữ Frame-MobileNet vì nó đứng đầu theo luật ở cả hai vòng, không phương án nào vượt nó với khoảng tin cậy nằm trên 0, nó nhỏ (3,0 triệu tham số so với 75,5 triệu của CNN14 và 90,4 triệu của BEATs) nên chạy được trên CPU, và cho đầu ra mỗi 40 mili giây.
:::

::: {custom-style="Lưu ý"}
Không nói "Frame-MobileNet tốt nhất". Báo cáo viết: không khẳng định nó tốt hơn mọi bộ mã hóa khác, vì chênh lệch ở vòng thứ nhất nằm trong nhiễu.
:::

### A12. Hai bạn chia việc thế nào?

*[P, T] · Phụ lục D của báo cáo*

::: {custom-style="Trả lời"}
Dạ, nhóm em chia theo nhóm lĩnh vực, khối lượng tương đương. Em, Phát, phụ trách dữ liệu (thu thập, tiền xử lý, kiểm trùng và chia tập), phương pháp (phân tích lỗi để xây dựng LBR, sinh mô tả có ràng buộc bằng ngữ pháp GBNF), phần đánh giá và phân tích kết quả, cùng thực nghiệm Câu hỏi 1 và 2. Bạn Tính phụ trách mô hình (xây dựng, huấn luyện mô hình phân loại và SED, cải thiện các phiên bản SED), kho sự kiện PostgreSQL và pgvector, hệ thống RAG và chế độ truy hồi bổ sung, giao diện và tích hợp hệ thống, cùng thực nghiệm Câu hỏi 3.

Các quyết định thiết kế, mọi lần dùng tập kiểm tra và mọi kết luận do cả hai cùng duyệt; báo cáo và slide hai bạn cùng viết. Mỗi bạn đều chạy lại và trình bày được mọi phần.
:::

**Hỏi tiếp:**

- *"Lịch sử git cho thấy một người commit hết?"* Dạ, mã được lưu từ một tài khoản chung nên lịch sử git không phản ánh phân công; báo cáo đã ghi rõ ở Phụ lục D.
- Thầy hay hỏi chéo để kiểm: người không phụ trách vẫn phải giải thích được LBR, ràng buộc ngữ pháp và truy vấn "A trước B".

::: {custom-style="Lưu ý"}
Tài liệu chuẩn bị hỏi đáp cũ (15/12) dùng một bảng phân công tám mảng khác bảng này. Bản nộp là báo cáo v3, nên trả lời đúng theo Phụ lục D của v3 như trên.
:::

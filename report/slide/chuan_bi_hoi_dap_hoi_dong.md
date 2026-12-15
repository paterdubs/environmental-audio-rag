# Chuẩn bị hỏi đáp trước hội đồng

Tệp này chuẩn bị cho năm ý thầy dặn (theo ghi chép của nhóm): (1) đóng góp nào thật sự mới, cái nào cải biên, cái nào tham khảo; (2) so sánh với tài liệu của người khác để trả lời "vì sao dùng cái này mà không dùng cái khác"; (3) nhóm chia việc thế nào, mỗi người làm phần gì; (4) hạn chế và khó khăn khi làm đề tài; (5) nhóm có câu hỏi gì thêm không.

Mọi số dưới đây lấy từ bản gọn v2 hoặc nhật ký dự án; không có số mới. Tên và năm tài liệu tham khảo đúng như danh mục của bản gọn v2. Câu trả lời mẫu viết theo giọng nói, mỗi câu khoảng 30–60 giây; không cần học thuộc, chỉ cần nắm ý.

**Nguyên tắc chung khi trả lời**

- Không nói "lần đầu", "chưa ai làm". Nói "trong phạm vi nhóm em tra cứu, nhóm em chưa thấy…".
- Nói đúng mức: phần lớn đóng góp là áp dụng và mở rộng kỹ thuật đã có; báo cáo (mục Đóng góp ở Chương 1 và Chương 7) cũng viết như vậy. Thầy đánh giá cao sự trung thực hơn là khẳng định to.
- Thầy hỏi về mảng nào thì người phụ trách chính mảng đó trả lời trước (bảng ở Phần 3), người kia bổ sung.

---

## Phần 1 · Đóng góp: cái nào mới, cái nào cải biên, cái nào tham khảo

Thầy dặn hai ý gắn với nhau: (a) tách rõ cái thật sự của nhóm, cái cải biên, cái tham khảo; (b) đặt cạnh tài liệu của người khác, để khi bị hỏi "sao dùng cái này mà không dùng cái khác" thì đã có câu trả lời. Phần này làm cả hai: mỗi đóng góp có một khối gồm người khác đã làm gì, nhóm làm khác ở đâu, kết quả của nhóm, và kết quả đó so với người khác thế nào.

### 1.1 Bốn mức, định nghĩa trước để nói cho thống nhất

| Mức | Nghĩa là | Thuộc mức này |
|---|---|---|
| **Mới (nhóm đề xuất)** | Ý tưởng và cách đặt bài toán xuất phát từ nhóm; các viên gạch bên trong có thể là kỹ thuật có sẵn | LBR (Đóng góp 5) |
| **Kết quả mới** | Số đo hoặc nhận xét mà trong phạm vi tra cứu nhóm chưa thấy ai báo; không phải phương pháp mới | Kết quả SED theo sự kiện trên DataSED; nhận xét về độ phủ sự kiện |
| **Cải biên (áp dụng và mở rộng)** | Ý gốc đã có công trình; nhóm đổi phạm vi, thêm thành phần, hoặc áp vào dữ liệu và bài toán mới | Đóng góp 1, 2, 3, 4 |
| **Tham khảo (dùng nguyên)** | Mô hình, thuật toán, thư viện của người khác; nhóm chỉ chọn, cấu hình, so sánh | PANNs, BEATs, Frame-MobileNet, cSEBB, BGE-M3, Qwen, llama.cpp, pgvector, sed_eval, psds_eval… |

Đóng góp 6 (giao thức đánh giá) là quy trình làm việc, báo cáo đã ghi rõ không phải phương pháp mới.

### 1.2 Lời nói trực tiếp với thầy

Phần này viết để nói thành lời. Số được làm tròn cho dễ nói (ví dụ 0,2965 nói là "khoảng 0,30"); số đầy đủ nằm ở mục 1.3, nếu thầy hỏi lại số chính xác thì đọc từ đó. Không cần thuộc từng chữ, chỉ cần giữ thứ tự ý.

#### Khi thầy hỏi: "Đóng góp thật sự của các em là gì?" (khoảng 2,5 phút)

Dạ thưa thầy, để trả lời cho rõ, nhóm em xin tách đóng góp ra làm ba phần: phần nhóm em tự làm ra, phần nhóm em lấy ý của người khác rồi phát triển thêm, và phần nhóm em dùng nguyên của người khác.

Phần nhóm em tự làm ra là bước LBR, tức là học cách chỉnh lại thời điểm bắt đầu và kết thúc của từng sự kiện, sau khi mô hình đã dự đoán xong. Ý tưởng này không lấy từ bài báo nào, mà đến từ lúc nhóm em ngồi đếm lỗi của chính hệ thống. Nhóm em thấy có 789 sự kiện mà mô hình đã nghe ra rất chắc, xác suất trên 0,9, vậy mà vẫn bị loại ở bước cuối, chỉ vì biên bị đặt lệch. Tức là mô hình không nghe sai, mà khâu cắt ra từng sự kiện mới sai.

Chuyện biên này thì người khác cũng đã thấy. Ebbers và cộng sự năm 2024 sửa bằng một luật cố định gọi là cSEBB, và nhóm em cũng dùng luật đó. Schmid và cộng sự năm 2026 thì đưa phần học biên vào ngay trong mô hình, nên muốn dùng phải huấn luyện lại. Cách của nhóm em khác ở chỗ: học sau mô hình, nối tiếp sau cSEBB, không phải huấn luyện lại, nên gắn được vào hệ thống đang chạy. Trên tập kiểm tra, F1 theo sự kiện tăng từ khoảng 0,18 lên khoảng 0,30, và khoảng tin cậy không chứa 0. Nhóm em cũng xin nói rõ: bên trong LBR là cây tăng cường gradient của thư viện scikit-learn, phần đó không phải của nhóm em. Phần của nhóm em là tìm ra chỗ hỏng và đặt bài toán để sửa đúng chỗ đó.

Đi kèm là hai kết quả mà nhóm em nghĩ có giá trị. Thứ nhất là các con số trên DataSED: bài báo công bố bộ dữ liệu không đưa ra mô hình cơ sở nào, và trong phạm vi nhóm em tra cứu thì chưa thấy ai báo kết quả phát hiện sự kiện trên bộ này, nên số của nhóm em có thể làm mốc cho người làm sau. Thứ hai là một nhận xét rút ra từ thực nghiệm: mô tả và câu trả lời đúng đến đâu không phụ thuộc vào F1, mà phụ thuộc vào việc hệ thống bắt được bao nhiêu sự kiện thật, nhóm em gọi là độ phủ sự kiện.

Phần phát triển từ ý của người khác có bốn cái, và trong báo cáo nhóm em ghi rõ là "áp dụng và mở rộng". Một là sinh mô tả có ràng buộc: cơ chế ép ngữ pháp là của llama.cpp, nhóm em viết ngữ pháp riêng cho từng bản ghi, nên mô hình không thể nhắc tới âm thanh không có trong danh sách sự kiện. Hai là bộ đo ảo giác: ECHO chỉ đếm vật bị bịa ra, không xét thời gian, nhóm em thêm thời gian và thứ tự. Ba là kiểm trùng dữ liệu: ý của Weck và Serra, nhóm em áp vào hai bộ DataSEC và DataSED, và tìm ra bản trùng thật, có cặp nằm ngay trong tập phát triển. Bốn là truy hồi: LA-RAG đã lưu sự kiện trong cơ sở dữ liệu và lọc theo khung giờ, nhóm em thêm quan hệ giữa hai sự kiện, để hỏi được những câu như "tiếng còi xe xuất hiện sau tiếng chó sủa".

Còn lại, các mô hình PANNs, Frame-MobileNet, BEATs, mô hình nhúng BGE-M3, mô hình ngôn ngữ Qwen và các thư viện tính chỉ số là nhóm em dùng nguyên của người khác, chỉ chọn và cấu hình.

Nếu phải chọn một điều quan trọng nhất, thì về con số là LBR, còn về hiểu biết là nhận xét độ phủ, vì nó cho biết muốn hệ thống tốt hơn thì phải cải thiện ở đâu ạ.

#### Khi thầy hỏi: "So với kết quả của người ta thì sao?" (khoảng 1,5 phút)

Dạ, chỗ này nhóm em xin nói thật là phải chia ra ba trường hợp, vì không phải chỗ nào cũng so được.

Chỗ so được gần nhất là phần phân loại trên DataSEC. Nhóm em đạt tỷ lệ đúng khoảng 0,91, cùng cỡ với bài của Artuso và cộng sự năm 2025, khoảng 0,92. Có một dự án trên GitHub đạt cao hơn, khoảng 0,96, nhưng họ dùng phiên bản dữ liệu mới hơn và tự ghi là không chia tập theo nguồn được, còn nhóm em chia theo nhóm bản trùng. Nhóm em chưa kiểm phần chênh lệch đó đến từ đâu, nên không dám khẳng định lý do.

Phần phát hiện sự kiện trên DataSED thì chưa có ai để so trực tiếp. Nhóm em đặt cạnh hai mốc để thầy dễ hình dung. Mốc thứ nhất là chính người gán nhãn: có tám bản ghi được gán nhãn hai lần, và hai lần đó chỉ khớp nhau khoảng 0,58; hệ thống của nhóm em đạt khoảng một nửa mức đó. Mốc thứ hai là các cuộc thi DCASE, nhưng dữ liệu bên đó khác hẳn, nên nhóm em chỉ đặt cạnh, không gọi là tương đương.

Còn với LBR, các bài gần nhất của Ebbers và Schmid đo trên dữ liệu khác và bằng chỉ số khác, nên nhóm em không so số. Thay vào đó, nhóm em so với các cách đơn giản hơn trên cùng dữ liệu, như đặt ngưỡng riêng cho từng lớp hay dời đồng loạt thời điểm bắt đầu, và LBR cao hơn hẳn các cách đó. Chạy lại cách của Schmid trên DataSED để so cùng điều kiện là việc nhóm em chưa làm, và nhóm em đã ghi vào hạn chế ạ.

#### Khi thầy hỏi: "Sao dùng cái này mà không dùng cái khác?" (mỗi ý khoảng 30 giây)

Câu mở chung: "Dạ, nhóm em chọn dựa trên ba điều: bài toán đòi hỏi gì, nhóm em đã thử những phương án nào, và kết quả đo ra sao." Sau đó nói ý cụ thể thầy hỏi:

- **Sao sửa ở bước sau mà không đổi mô hình mạnh hơn?** Dạ, nhóm em có thử đổi mô hình theo nhiều hướng, như thêm GRU, huấn luyện tiếp BEATs, chưng cất tri thức, dùng cửa sổ 20 giây, nhưng không hướng nào vượt được hệ cơ sở trên dữ liệu ngoài mẫu. Khi đếm lỗi thì thấy chỗ hỏng nằm ở khâu cắt sự kiện, nên nhóm em sửa đúng chỗ đó.
- **Sao dùng Qwen chạy trên máy mà không dùng GPT?** Dạ, muốn ép ngữ pháp thì phải can thiệp vào từng chữ mô hình sinh ra, mà API đóng không cho làm việc đó. Chạy trên máy thì còn chạy được khi không có mạng, kết quả lặp lại được, và vừa với GPU 8 GB của nhóm em.
- **Sao dùng PostgreSQL mà không dùng kho vector riêng?** Dạ, câu hỏi kiểu "tiếng A trước tiếng B" là một phép nối trong SQL. Dùng PostgreSQL với pgvector thì lọc điều kiện và tìm theo nghĩa nằm trong cùng một câu truy vấn, và dữ liệu cũng chỉ 717 bản ghi nên không cần hệ riêng.
- **Sao dùng BGE-M3 mà không dịch câu hỏi sang tiếng Anh?** Dạ, nhóm em có xem cách dịch, nhưng dịch máy hay sai thuật ngữ âm thanh, ví dụ "horn" là còi xe lại bị dịch thành "sừng". BGE-M3 hiểu được cả tiếng Việt lẫn tiếng Anh trên cùng một kho.

#### Mẹo khi nói

- Câu đầu tiên luôn là ý chính, rồi mới giải thích. Thầy ngắt giữa chừng thì ý chính vẫn đã được nói.
- Gọi tên người khác cụ thể ("Schmid và cộng sự năm 2026") thay vì "có nghiên cứu cho thấy". Nói vậy cho thầy thấy nhóm có đọc thật.
- Bị bắt bẻ thì nhận ngay ("Dạ đúng ạ"), rồi nói nhóm em đã làm gì hoặc đã ghi vào hạn chế. Không cãi, không né.
- Tránh các từ "lần đầu", "vượt trội", "đột phá". Dùng "trong phạm vi nhóm em tra cứu", "cao hơn rõ", "có khoảng tin cậy không chứa 0".
- Thầy hỏi mảng nào thì người phụ trách chính mảng đó trả lời trước (Phần 3).

### 1.3 Từng đóng góp, đặt cạnh tài liệu của người khác

#### A. LBR: học sửa biên và chấm lại hộp (Đóng góp 5) · MỚI

- **Người khác đã làm gì**
  - Ebbers và cs. (Interspeech 2024), cSEBB: luật cố định, đặt biên tại điểm xác suất đổi hướng, ngưỡng chỉ quyết định giữ hay bỏ. Trên 13 hệ của DCASE 2023, tăng trung bình 4,1 điểm PSDS-1 và 3,4 điểm F1 so với lọc trung vị.
  - Schmid và cs. (IEEE Signal Processing Letters 2026): thêm vào mô hình các bộ phận học riêng lúc bắt đầu và lúc kết thúc; PSDS-1 của một mô hình CRNN trên AudioSet Strong tăng từ 41,1 lên 48,0. Phải huấn luyện lại mô hình.
- **Nhóm làm khác ở đâu**
  - Xuất phát từ chẩn đoán lỗi trên dự đoán ngoài mẫu của chính hệ cơ sở, không từ bài báo: 789 sự kiện bị bỏ dù xác suất ≥ 0,9.
  - Học *sau* mô hình, nối tiếp cSEBB chứ không thay nó: bước 1 dời biên từng hộp theo đường xác suất quanh biên; bước 2 chấm lại hộp để quyết định giữ hay bỏ.
  - Không huấn luyện lại mô hình SED, nên gắn được vào hệ đang chạy.
  - Học trên 564 bản ghi ngoài mẫu, học chéo lồng nhau theo nhóm bản ghi trùng để chống rò nhãn; tập kiểm tra mở một lần sau khi khóa cấu hình.
- **Viên gạch tham khảo bên trong**: cây tăng cường gradient (`HistGradientBoosting` của scikit-learn), học chéo, bootstrap ghép cặp.
- **Kết quả của nhóm**

| Đo trên | Hệ cơ sở | LBR chính | Hiệu [KTC 95%] |
|---|---:|---:|---|
| Dự đoán ngoài mẫu (564 bản ghi), F1 micro | 0,2342 | 0,3332 | +0,0990 [+0,0761; +0,1200] |
| Tập kiểm tra (139 bản ghi), F1 micro | 0,1806 | 0,2965 | +0,1159 [+0,0741; +0,1593] |
| Tập kiểm tra, F1 macro | — | 0,2356 | — |

- **So với cách đơn giản hơn (cùng dữ liệu ngoài mẫu)**: ngưỡng riêng từng lớp 0,2335; dịch thời điểm bắt đầu đồng loạt 0,2469; LBR 0,3332. Trần nếu sửa đúng biên mọi hộp trong ±1 s là 0,4641, nên LBR đi được khoảng 43% quãng đường. Học trên một mô hình rồi áp lên tổ hợp 3 hạt giống vẫn tăng +0,1160.
- **So với kết quả của người khác**: không so số trực tiếp được, vì Ebbers đo trên DCASE 2023, Schmid đo trên AudioSet Strong, cả hai dùng PSDS-1. Điểm chung: cả ba công trình đều cho thấy biên là nút thắt. Điểm khác về cách làm: LBR không đụng tới mô hình. Nhóm chưa chạy cách của Schmid trên DataSED để so cùng điều kiện; đó là hạn chế.
- **Cái giá (phải tự nói ra)**: PSDS-2 giảm 0,7452 → 0,6116; độ phủ sự kiện 0,5351 → 0,5108; F1 theo đoạn 0,7260 → 0,5965. Chưa thử trên bộ dữ liệu khác.

#### B. Kết quả SED trên DataSED · KẾT QUẢ MỚI (không phải phương pháp mới)

- **Người khác đã làm gì**: Fredianelli và cs. (Scientific Data 2025) công bố DataSEC và DataSED nhưng không báo mô hình cơ sở nào cho DataSED. Trong phạm vi nhóm tra cứu, chưa thấy công trình nào báo F1 theo sự kiện trên DataSED.
- **Nhóm làm gì**: năm thế hệ hệ thống, chọn bằng luật ghi trước, tập kiểm tra chỉ mở cho cấu hình đã khóa.

| Thế hệ | F1 theo sự kiện micro, tập kiểm tra |
|---|---:|
| SED v1 (CNN14) | 0,0941 |
| SED v2 (CNN14 giảm nén thời gian, BiGRU) | 0,1476 |
| Hệ mốc (3 mô hình Frame-MobileNet, cSEBB) | 0,1643 |
| Hệ cơ sở (5 mô hình, cửa sổ chồng nhau, cSEBB) | 0,1806 |
| Hệ cơ sở + LBR chính | 0,2965 |

- **So với người khác**: không có số của ai trên cùng dữ liệu, nên nhóm đặt cạnh hai mốc *chỉ để hình dung độ khó*, ghi rõ không so trực tiếp:
  - Đồng thuận giữa hai lần gán nhãn trên chính DataSED (8 cặp bản ghi gán nhãn hai lần): F1 theo sự kiện 0,5785. LBR chính đạt khoảng 51% mức này; theo đoạn 1 s, hệ cơ sở đạt 0,7260, khoảng 98% mức đồng thuận 0,7425.
  - DCASE: năm 2016 nhiệm vụ 3 (ghi âm đời thực), F1 theo sự kiện chỉ xét lúc bắt đầu 0,015 đến 0,081 trên 16 hệ; DCASE 2023 nhiệm vụ 4A trên DESED, PSDS-1 hệ cơ sở 0,327, có BEATs 0,510. PSDS-1 của đề tài 0,3061 đến 0,3512. DESED là đoạn 10 s, 10 lớp, phần lớn tổng hợp; DataSED trung bình 94 s, 21 lớp, nên không viết "tương đương DESED".

#### C. Nhận xét về độ phủ sự kiện · KẾT QUẢ MỚI về hiểu biết

- **Nguồn gốc**: rút từ chính thực nghiệm của đề tài, không cải biên từ ai.
- **Nội dung**: bộ sinh có ràng buộc không tự thêm nguồn âm, bộ lọc chỉ trả bản ghi có sự kiện đã lưu, nên cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót.
- **Bằng chứng**: LBR chính có F1 gấp khoảng 1,6 lần hệ cơ sở mà nDCG@10 kết hợp gần như không đổi (0,383 so với 0,404), vì độ phủ không tăng (0,5351 → 0,5108). LBR ứng dụng có độ phủ 0,8203 thì nDCG@10 lên 0,670, trả lời được 95/97 câu truy vấn, và mô tả bỏ sót so với nhãn gốc chỉ 0,107; đổi lại ảo giác so với nhãn gốc tăng (0,022 → 0,178).
- **Vì sao đáng nói**: nó chỉ ra hướng cải tiến là tăng độ phủ, không chỉ tăng F1.

#### D. Sinh mô tả bám sát sự kiện (Đóng góp 1) · CẢI BIÊN

- **Người khác đã làm gì**: giải mã có ràng buộc bằng ngữ pháp GBNF là tính năng có sẵn của llama.cpp. TAC (Kumar và cs., 2026) sinh mô tả kèm mốc thời gian trực tiếp từ âm thanh bằng mô hình âm thanh–ngôn ngữ lớn.
- **Nhóm làm khác ở đâu**: không sinh từ âm thanh mà từ danh sách sự kiện đã phát hiện. Ngữ pháp được sinh lại cho *từng bản ghi*: chỉ một câu, tên nguồn âm lấy từ từ điển, thời điểm lấy đúng từ sự kiện, theo thứ tự thời gian. Mô hình chỉ còn chọn nhắc sự kiện nào và dừng ở đâu. Thêm biến thể "ràng buộc + phủ" buộc nhắc đủ mọi sự kiện.
- **Kết quả (tập kiểm tra, 139 bản ghi, bốn hệ SED)**

| Cách sinh | Ảo giác nguồn âm | Thêm bối cảnh | Gọi tên quá cụ thể | Bỏ sót |
|---|---|---|---|---|
| Viết tự do (Qwen3.5-9B) | 0,005 đến 0,022 | 0,259 đến 0,403 | 0,126 đến 0,140 | 0,000 đến 0,023 |
| Có ràng buộc | 0 | 0 | 0 | 0,007 đến 0,081 |
| Ràng buộc + phủ | 0 | 0 | 0 | 0 |

- **So với người khác**: không so số với TAC, vì đầu vào khác (âm thanh so với danh sách sự kiện) và TAC chấm ảo giác bằng một mô hình. Phải nói thẳng: "0 ảo giác" có được nhờ cấu tạo của ngữ pháp; nhóm đo để xác nhận và để đo cái giá là bỏ sót. So với nhãn gốc (tập phát triển), mọi cách sinh vẫn bỏ sót khoảng 34% đến 42% số lớp có thật, vì lỗi nằm ở SED.

#### E. Bộ chỉ số đo mức bám sát của mô tả (Đóng góp 2) · CẢI BIÊN

- **Người khác đã làm gì**
  - ECHO (Kuan và cs., Interspeech 2024): đếm đối tượng được nhắc mà không có trong nhãn; không xét thời gian hay thứ tự.
  - TAC (Kumar và cs., 2026): đo ảo giác bằng mô hình chấm độ khớp âm thanh–văn bản.
  - BRACE (Guo và cs., 2025): kiểm độ bền của bộ chấm mô tả bằng cách cố tình chèn lỗi.
- **Nhóm làm khác ở đâu**: so mô tả với dòng thời gian bằng luật, không cần mô hình chấm. Mỗi lần nhắc phải có sự kiện làm bằng chứng. Đo ảo giác, bỏ sót, độ đúng thứ tự, thêm bối cảnh, gọi tên quá cụ thể, từ cấm (như "nguy hiểm"); mọi chỉ số có khoảng tin cậy bootstrap. Ưu điểm: tất định, giải thích được từng lỗi.
- **Kiểm chính bộ đo**: đối chiếu với một người đọc trên 60 mô tả, từ điển đạt độ chính xác 0,896, độ đầy đủ 0,936. Mượn ý BRACE chèn nguồn âm sai: bắt 1859/1860 ca nếu nguồn âm sai thuộc 21 lớp, chỉ 62% nếu nằm ngoài hệ lớp. Vì vậy tỷ lệ ảo giác của cách tự do là cận dưới.
- **Giới hạn**: dựa từ điển; mẫu đối chiếu với người còn nhỏ.

#### F. Kiểm trùng giữa hai bộ dữ liệu khi đo chuyển giao (Đóng góp 3) · CẢI BIÊN (áp dụng)

- **Người khác đã làm gì**
  - Weck và Serra (ICASSP 2023): dùng dấu vân âm thanh tìm bản trùng giữa tập huấn luyện và tập đánh giá trong *một* bộ dữ liệu truy hồi, chỉ ra điểm bị thổi phồng.
  - Wijngaard và cs. (IEEE Access 2025): đo chồng lấn giữa nhiều bộ dữ liệu âm thanh–ngôn ngữ bằng mô hình nhúng.
- **Nhóm làm khác ở đâu**: áp cho cặp DataSEC–DataSED, hai bộ cùng nhóm tác giả, *trước khi* đo chuyển giao.
  - Ba tầng: mã băm tệp; mã băm tín hiệu sau khi đưa về 16 kHz đơn kênh; dấu vân MFCC theo từng giây, so cả giữa hai bộ nên bắt được đoạn DataSEC cắt ra từ bản ghi DataSED dài hơn.
  - Ngưỡng chọn bằng dữ liệu: cặp giống hệt thấp nhất 1,0000, cặp ngẫu nhiên khác lớp cao nhất 0,9205.
  - Nghe duyệt tay 35 cặp nghi ngờ (10 trùng, 1 không chắc, 24 khác).
  - Chia tập theo nhóm trùng; cổng kiểm tự động chặn mọi bước sau nếu tập chia bị đổi.
- **Kết quả**: 3 nhóm trùng giữa hai bộ, hai cặp tương đồng 1,000000 trên đoạn chồng 35 s và 13 s; S-0233 nằm ở tập phát triển. Loại 11 đoạn DataSEC (0,2179%). Trên dữ liệu đã sạch, Câu hỏi 1 âm tính: C − B = −0,0029 [−0,0254; +0,0199].
- **So với người khác**: Weck và Serra thấy rò rỉ làm điểm cao giả; ở đây tỷ lệ rò rỉ nhỏ, nên kết luận Câu hỏi 1 vẫn hợp lệ. Phần của nhóm là đo được và chứng minh được điều đó trên cặp dữ liệu này, không phải phát minh ra cách kiểm trùng.

#### G. RAG trên dòng thời gian sự kiện (Đóng góp 4) · CẢI BIÊN

- **Người khác đã làm gì**
  - Lewis và cs. (NeurIPS 2020): khung RAG gốc, truy hồi tài liệu rồi sinh câu trả lời.
  - LA-RAG (Hegde và cs., 2026): lưu sự kiện có mốc thời gian của âm thanh dài trong SQL, đổi "trước buổi trưa" thành cửa sổ thời gian tuyệt đối rồi lọc. Nhóm không thấy trong đó điều kiện quan hệ *giữa hai sự kiện*.
  - Bruch và cs. (ACM TOIS 2023): cách trộn hai nguồn xếp hạng tốt nhất phụ thuộc vào dữ liệu.
- **Nhóm làm khác ở đâu**
  - Bốn quan hệ giữa hai sự kiện (trước, sau, chồng nhau, nằm trong), viết bằng SQL.
  - Lọc cứng và xếp hạng BGE-M3 trong cùng một câu truy vấn PostgreSQL + pgvector.
  - Mô hình ngôn ngữ đổi câu hỏi Việt/Anh thành bộ lọc theo schema.
  - Câu trả lời trích bản ghi và khoảng thời gian.
  - Chế độ bổ sung: giữ danh sách kết hợp, lấp chỗ trống bằng kết quả chỉ ngữ nghĩa, không có tham số để chỉnh.
- **Kết quả (tập kiểm tra, 97 câu truy vấn, bốn kho)**
  - Chế độ kết hợp *thua* chỉ ngữ nghĩa ở 3/4 kho (−0,111, −0,075, −0,087). Báo nguyên văn, vì bộ lọc chạy trên sự kiện dự đoán nên loại cả bản ghi liên quan mà SED bỏ sót.
  - Chế độ kết hợp có 100% kết quả thỏa bộ lọc, chỉ ngữ nghĩa chỉ khoảng 27%.
  - Chế độ bổ sung thắng cả hai ở cả bốn kho: +0,041 đến +0,097 so với chỉ ngữ nghĩa, +0,057 đến +0,160 so với kết hợp.
- **So với người khác**: không so số với LA-RAG vì khác dữ liệu và khác chỉ số (LA-RAG chấm độ đúng câu trả lời trên bộ câu hỏi riêng). Khác về khả năng: hệ của nhóm trả lời được câu kiểu "tiếng còi xe *sau* tiếng chó sủa", có trích dẫn.

#### H. Giao thức đánh giá (Đóng góp 6) · QUY TRÌNH, không phải phương pháp mới

Ghi trước luật chọn; chọn trên dự đoán ngoài mẫu; sổ ghi 42 lượt đánh giá SED trên tập kiểm tra; khóa dữ liệu bằng mã băm. Nêu ra để hội đồng tin số liệu, không nhận là đóng góp khoa học.

#### I. Mô hình phân loại DataSEC · THAM KHẢO mô hình, có so kết quả với người khác

Đây là chỗ duy nhất có kết quả của người khác trên gần cùng dữ liệu, nên thầy dễ hỏi.

| Nguồn | Dữ liệu | Cách chia | Mô hình | Tỷ lệ đúng | Macro-F1 |
|---|---|---|---|---:|---:|
| Artuso và cs., Forum Acusticum 2025 | Tiền thân của DataSEC, 21 lớp | Tập kiểm định | CLAP + lớp tuyến tính | 0,9183 | — |
| Khóa luận | DataSEC bản 3, 22 lớp | Tập kiểm tra 740 đoạn, chia theo nhóm trùng | PANNs CNN14 | 0,9135 | 0,8466 |
| Dự án GitHub, 11/2026 (không bình duyệt) | DataSEC bản 4, 22 lớp | 654 đoạn, không chia theo nguồn | PANNs CNN14 | 0,9572 | 0,9203 |
| | | | CLAP + lớp tuyến tính | 0,9709 | 0,9534 |

- **Đọc bảng thế nào**: phiên bản dữ liệu, tập đo và cách chia đều khác nhau, nên chỉ để thấy bối cảnh. Cùng CNN14, dự án trên bản 4 cao hơn khoảng 0,044; dự án đó tự ghi là không chia được theo nguồn, còn nhóm chia theo nhóm trùng. Nhóm *chưa kiểm* phần chênh đến từ đâu, nên không khẳng định đó là nguyên nhân.
- **Vì sao không dùng CLAP**: mô hình phân loại ở đây là bước giữa của nhánh C trong Câu hỏi 1 (CNN14 học trên DataSEC rồi học tiếp SED trên DataSED). Phép so C − B đòi hai nhánh dùng cùng bộ mã hóa CNN14, nên không thay bằng CLAP.

#### J. Thành phần tham khảo, dùng nguyên

| Thành phần | Tác giả | Nhóm dùng vào đâu | Nhóm có thay đổi gì |
|---|---|---|---|
| PANNs CNN14 | Kong và cs., 2020 | Bộ mã hóa SED v1, v2 và mô hình phân loại | Chỉ nạp phần khối tích chập; SED v2 giảm mức nén thời gian |
| BEATs | Chen và cs., 2022 | Thử đóng băng làm bộ mã hóa | Không; trọng số từ kho mã của Schmid và cs., 2025 |
| Frame-MobileNet | Morocutti và cs., 2025 | Bộ mã hóa của hệ mốc và hệ cơ sở | Không; huấn luyện tiếp toàn bộ trên DataSED |
| cSEBB | Ebbers và cs., 2024 | Ghép xác suất thành hộp sự kiện | Nhóm tự cài đặt lại theo bài báo |
| Mixup, FilterAugment | Zhang và cs., 2018; Nam và cs., 2022 | Tăng cường dữ liệu khi huấn luyện | Không |
| BGE-M3 | Chen và cs., 2024 | Nhúng mô tả và câu hỏi Việt/Anh | Không |
| Qwen3.5-9B, llama.cpp | Nhóm Qwen; dự án llama.cpp | Sinh mô tả (thí nghiệm), phân tích câu hỏi | Không; chỉ viết ngữ pháp và lời nhắc |
| PostgreSQL + pgvector | Mã nguồn mở | Kho sự kiện | Không; nhóm viết lược đồ và truy vấn |
| sed_eval, psds_eval | Mesaros và cs., 2016; Bilen và cs., 2020 | Tính F1 theo sự kiện, PSDS | Không tự viết lại chỉ số |

### 1.4 Bảng tổng hợp (nhìn một lần khi ôn)

| Đóng góp | Mức | Gần nhất trong văn liệu | Khác biệt chính | Số chính |
|---|---|---|---|---|
| LBR (5) | Mới | cSEBB (Ebbers 2024); học biên trong mô hình (Schmid 2026) | Học sau mô hình, không huấn luyện lại; đi từ chẩn đoán lỗi | Kiểm tra 0,1806 → 0,2965 |
| Kết quả SED trên DataSED | Kết quả mới | Không có (bài công bố không báo mô hình cơ sở) | Năm thế hệ, giao thức ghi trước | 0,0941 → 0,2965 |
| Nhận xét độ phủ | Kết quả mới | Không cải biên từ ai | Chỉ ra nên cải thiện độ phủ | Độ phủ 0,8203 → nDCG 0,670 |
| Mô tả có ràng buộc (1) | Cải biên | GBNF của llama.cpp; TAC (2026) | Ngữ pháp riêng cho từng bản ghi, sinh từ danh sách sự kiện | Ảo giác 0; bỏ sót 0,007–0,081 |
| Chỉ số bám sát (2) | Cải biên | ECHO (2024), TAC (2026), BRACE (2025) | Luật, có thời gian và thứ tự, có KTC | Từ điển 0,896 / 0,936 |
| Kiểm trùng (3) | Cải biên | Weck & Serra (2023), Wijngaard (2025) | Xuyên hai bộ cùng tác giả, nghe tay | 3 nhóm trùng, loại 11 đoạn |
| RAG thời gian (4) | Cải biên | LA-RAG (2026), RAG (Lewis 2020) | Bốn quan hệ giữa hai sự kiện; chế độ bổ sung | Bổ sung +0,041 đến +0,160 |
| Giao thức (6) | Quy trình | Thực hành chuẩn | — | 42 lượt đánh giá có sổ |

### 1.5 So sánh kết quả với người khác: ba trường hợp

Khi thầy hỏi "kết quả của các em so với người ta thế nào", trả lời theo ba trường hợp, đừng gộp:

1. **So gần trực tiếp được**: phân loại DataSEC (mục I). Kết quả cùng cỡ với các công bố (tỷ lệ đúng 0,9135 so với 0,9183 của Artuso), nhưng khác phiên bản dữ liệu và cách chia.
2. **Chỉ đặt cạnh để hình dung**: DCASE và mức đồng thuận giữa người gán nhãn (mục B). Nói rõ là không so trực tiếp được.
3. **Không có ai để so**: SED theo sự kiện trên DataSED. Khi đó nhóm so với chính các mốc trong đề tài: hệ mốc, hệ cơ sở, các cách đơn giản hơn (ngưỡng riêng từng lớp, dịch thời điểm bắt đầu), và mức trần khi sửa biên hoàn hảo.

Bản nói thành lời của mục này nằm ở mục 1.2.

### 1.6 Nếu thầy hỏi vặn

- **"Vậy cái nào thật sự của các em?"** Dạ, phương pháp thì là LBR. Ngoài ra là các con số trên DataSED và nhận xét về độ phủ. Bốn đóng góp còn lại là mở rộng hoặc áp dụng công trình đã có, báo cáo ghi đúng như vậy.
- **"LBR có khác gì Schmid và cộng sự (2026) không?"** Dạ, Schmid học biên ngay trong mô hình nên phải huấn luyện lại; LBR học sau mô hình, trên xác suất đã có, nên gắn được vào hệ đang chạy. Nhóm em chưa so trực tiếp hai cách trên cùng dữ liệu; đó là một hạn chế.
- **"LBR có thay cSEBB không?"** Dạ không. LBR nhận các hộp do cSEBB tạo ra rồi dời biên và chấm lại, nên là bước nối tiếp.
- **"Cây tăng cường gradient đâu phải của các em?"** Dạ đúng, đó là thư viện scikit-learn. Phần của nhóm em là phát hiện ra lỗi nằm ở bước ghép, đặt việc sửa biên thành bài toán học trên đường xác suất, và cách học chéo để không rò nhãn.
- **"Không ảo giác là do cấu tạo, vậy đo làm gì?"** Dạ, đúng là do cấu tạo, báo cáo cũng ghi vậy. Nhóm em đo để xác nhận bộ đo không báo lỗi giả, và để đo cái giá là bỏ sót, tăng lên 0,081 khi danh sách sự kiện dày.
- **"Sao không chạy ECHO hay TAC trên dữ liệu của các em để so?"** Dạ, ECHO cần nhãn đối tượng chứ không xét thời gian, còn TAC cần một mô hình chấm âm thanh–văn bản riêng. Nhóm em chưa chạy, đây là hạn chế. Nhóm em kiểm bộ đo của mình bằng hai cách khác: đối chiếu với người đọc, và chèn lỗi theo ý của BRACE.
- **"Kiểm trùng thì Weck và Serra làm rồi, có gì mới?"** Dạ, cách kiểm không mới, nhóm em ghi là áp dụng. Phần của nhóm em là làm việc đó cho hai bộ cùng tác giả trước khi đo chuyển giao, và thực sự tìm ra bản trùng, có cặp nằm ngay trong tập phát triển.
- **"LA-RAG đã làm RAG trên sự kiện rồi?"** Dạ, LA-RAG lọc theo cửa sổ thời gian tuyệt đối; nhóm em thêm điều kiện quan hệ giữa hai sự kiện và chế độ bổ sung. Nhóm em chưa so số với LA-RAG vì khác dữ liệu và cách chấm.
- **"Sao phân loại của các em thấp hơn dự án trên GitHub?"** Dạ, hai bên dùng phiên bản dữ liệu và cách chia khác nhau: nhóm em chia theo nhóm trùng, dự án đó tự ghi không chia được theo nguồn. Nhóm em chưa kiểm phần chênh đến từ đâu nên không khẳng định nguyên nhân.
- **"LBR có bị rò dữ liệu không?"** Dạ, LBR học trên dự đoán ngoài mẫu, chia theo nhóm bản ghi trùng, dùng học chéo lồng nhau, nên phần nào được chấm thì không nằm trong dữ liệu học của mô hình chấm nó. Tập kiểm tra chỉ mở một lần, sau khi cấu hình đã khóa.
- **"Đóng góp nào quan trọng nhất?"** Dạ, về số liệu là LBR; về hiểu biết là nhận xét độ phủ, vì nó chỉ ra nên cải thiện ở đâu.

---

## Phần 2 · Vì sao dùng cái này mà không dùng cái khác

Nguyên tắc trả lời: nói ràng buộc của bài toán trước, rồi phương án đã cân nhắc, rồi bằng chứng. Phần lớn lựa chọn mô hình được quyết bằng luật chọn ghi trước trên tập phát triển hoặc dự đoán ngoài mẫu, không chọn theo cảm tính.

| Thành phần | Đã chọn | Phương án khác | Lý do | Bằng chứng / tài liệu |
|---|---|---|---|---|
| Bộ dữ liệu | DataSEC + DataSED | DESED, AudioSet Strong | Âm thanh môi trường ngoài trời, có nhãn mạnh công bố, cùng hệ lớp nên đo được chuyển giao | Fredianelli và cs., 2025; ADR-0001 |
| Bộ mã hóa SED | Frame-MobileNet (từ hệ mốc) | PANNs CNN14 (v1, v2), BEATs đóng băng | CNN14 gộp mạnh theo thời gian nên giới hạn độ chính xác biên; Frame-MobileNet học trước theo từng khung 40 ms | Chọn theo luật ghi trước trên tập phát triển; Schmid và cs., 2025; Morocutti và cs., 2025 |
| Hậu xử lý | cSEBB | Lọc trung vị + ngưỡng | Ngưỡng không còn quyết định luôn biên; đặt biên nơi xác suất đổi hướng | Ebbers và cs., 2024; thử lại trên tập phát triển trước khi dùng |
| Cải thiện SED | LBR sau mô hình | Thay mô hình (GRU, transformer, BEATs huấn luyện tiếp, chưng cất tri thức, thêm seed, cửa sổ 20 s, tăng cường âm lượng) | Các hướng thay mô hình không vượt hệ cơ sở trên dự đoán ngoài mẫu; chẩn đoán cho thấy lỗi nằm ở bước ghép | 789 sự kiện bị bỏ dù xác suất ≥ 0,9; mức trần nếu sửa biên hoàn hảo 0,4641 |
| Mô hình trong LBR | Cây tăng cường gradient | Mạng nơ-ron | Dữ liệu dạng bảng, nhỏ (564 bản ghi ngoài mẫu), học nhanh trên CPU, dễ học chéo | Tài liệu scikit-learn; ADR-0045 |
| Mô hình ngôn ngữ | Qwen3.5-9B chạy cục bộ bằng llama.cpp | API đóng (GPT, Gemini) | Ép ngữ pháp cần can thiệp vào xác suất từng token, API đóng không cho; chạy offline, tất định, vừa GPU 8 GB, giấy phép Apache 2.0 | ADR-0022 |
| Chặn ảo giác | Giải mã có ràng buộc | Sinh tự do rồi lọc lại | Đúng ngay từ cấu tạo, không cần sinh lại nhiều lần | Ảo giác và suy diễn bối cảnh về 0 trên tập kiểm tra |
| Mô hình nhúng | BGE-M3 | Dịch câu hỏi sang tiếng Anh rồi dùng mô hình tiếng Anh | Hỏi tiếng Việt và tiếng Anh trên cùng kho; dịch máy sai thuật ngữ âm học ("horn" thành "sừng", "train" thành "huấn luyện") | Chen và cs., 2024; ADR-0004 |
| Kho dữ liệu | PostgreSQL + pgvector | Kho vector riêng (FAISS, Milvus, Chroma) | Quan hệ "A trước B" là phép nối SQL; lọc cứng và xếp hạng vector nằm trong một câu truy vấn; quy mô nhỏ (717 bản ghi) | ADR-0005 |
| Chỉ số chính | F1 theo sự kiện, dung sai 0,2 s, kèm độ phủ | Chỉ F1 theo đoạn | F1 theo sự kiện là chuẩn của DCASE; độ phủ bù chỗ F1 theo sự kiện quá chặt | Mesaros và cs., 2016; sed_eval |

### Nếu thầy hỏi vặn

- **"Sao không dùng mô hình lớn hơn để mô tả?"** Dạ, câu hỏi 2 cần hai cách sinh chỉ khác nhau ở ràng buộc, nên phải dùng cùng một mô hình mở, can thiệp được vào bước sinh. Mô hình 9B vừa GPU 8 GB của nhóm. Ứng dụng thì dùng mô tả theo mẫu vì nhanh và chạy được trên CPU.
- **"Sao F1 thấp vậy?"** Dạ, dung sai 0,2 giây rất chặt: khi đối chiếu 8 cặp bản ghi được gán nhãn hai lần, mức đồng thuận giữa chính người gán nhãn chỉ khoảng 0,58. LBR chính đạt khoảng 51% mức đó. Ngoài ra đây là bộ dữ liệu chưa có ai báo số trước, nên nhóm em không có mốc để so.
- **"Dùng DataSEC để làm gì khi kết quả âm tính?"** Dạ, câu hỏi 1 có câu trả lời âm tính: học thêm DataSEC không tạo khác biệt đo được. Nhóm em vẫn báo kết quả này vì nó có giá trị, và mô hình phân loại DataSEC đạt macro-F1 0,8466.

---

## Phần 3 · Phân công: mỗi người làm phần gì

### Câu trả lời mẫu (khoảng 40 giây)

Dạ, nhóm em chia đề tài thành tám mảng có khối lượng tương đương, mỗi mảng có một người phụ trách chính và một người kiểm chéo, nên cả hai đều chạy lại và giải thích được mọi phần. Em, Phát, phụ trách chính dữ liệu và kiểm trùng, mô hình phát hiện sự kiện, phần truy hồi và câu hỏi 3, và tra cứu tài liệu. Bạn Tính phụ trách chính mô hình phân loại DataSEC và câu hỏi 1, bước LBR, phần sinh mô tả và câu hỏi 2, và phần ứng dụng: dịch vụ, giao diện, Docker. Báo cáo và slide hai bạn cùng làm. Các quyết định thiết kế và mỗi lần dùng tập kiểm tra đều do cả hai cùng duyệt.

### Bảng phân công (Phụ lục D của báo cáo)

| TT | Mảng công việc | Phụ trách chính | Kiểm chéo |
|---:|---|---|---|
| 1 | Dữ liệu: kiểm tệp nén, kiểm kê, tìm bản trùng, chia tập | Phạm Hoàng Phát | Thân Trọng Tính |
| 2 | Mô hình phân loại DataSEC và Câu hỏi nghiên cứu 1 | Thân Trọng Tính | Phạm Hoàng Phát |
| 3 | Mô hình SED, hậu xử lý, cách chọn trên dự đoán ngoài mẫu | Phạm Hoàng Phát | Thân Trọng Tính |
| 4 | Tinh chỉnh biên học được (LBR) và chỉ số ứng dụng | Thân Trọng Tính | Phạm Hoàng Phát |
| 5 | Mô tả bám sát sự kiện, bộ đo và Câu hỏi nghiên cứu 2 | Thân Trọng Tính | Phạm Hoàng Phát |
| 6 | Kho sự kiện, truy hồi, câu trả lời có bằng chứng và Câu hỏi nghiên cứu 3 | Phạm Hoàng Phát | Thân Trọng Tính |
| 7 | Dịch vụ suy luận và API, giao diện web, Docker Compose | Thân Trọng Tính | Phạm Hoàng Phát |
| 8 | Tra cứu văn liệu và bối cảnh quy chuẩn | Phạm Hoàng Phát | Thân Trọng Tính |
| 9 | Báo cáo, slide và tài liệu tái lập | Cả hai | Cả hai |

### Lưu ý

- Thầy hỏi để chấm điểm từng người, nên câu trả lời phải khớp đúng bảng này trong báo cáo. Không nói "chia đều mọi thứ" chung chung.
- Khi thuyết trình, Phát nói slide 1–11, Tính nói slide 12–23. Slide 5.1 (các phiên bản SED) và 5.2 (tìm chỗ cần cải thiện) thuộc mảng của Phát nhưng do Tính trình bày; nếu thầy hỏi sâu phần này thì Phát trả lời.
- Thầy có thể hỏi chéo để kiểm người kiểm chéo có hiểu không: mỗi người nên tự giải thích được LBR, ràng buộc ngữ pháp và truy vấn "A trước B".
- Lịch sử git dùng một tài khoản chung nên không phản ánh phân công; báo cáo đã ghi rõ điều này. Nếu thầy hỏi thì nói thẳng như vậy.

---

## Phần 4 · Hạn chế và khó khăn

Hai ý khác nhau: hạn chế là điều kết quả chưa chứng minh được; khó khăn là trở ngại gặp phải và cách nhóm vượt qua. Khi nói khó khăn, luôn kèm "nhóm em xử lý bằng cách…".

### Câu trả lời mẫu về hạn chế (khoảng 40 giây)

Dạ, hạn chế lớn nhất là hệ thống chưa được thử với bản ghi thu tại Việt Nam, mới chỉ đo trên DataSEC và DataSED. Thứ hai, tập kiểm tra nhỏ, 139 bản ghi, nên những cải tiến nhỏ không phân biệt được với nhiễu. Thứ ba, LBR chưa được kiểm trên bộ dữ liệu khác, và nó đánh đổi PSDS-2 cùng độ phủ để lấy F1. Thứ tư, bộ đo mô tả dựa trên từ điển, mới được đối chiếu với một người đọc trên 60 mô tả. Cuối cùng, ứng dụng chưa có đăng nhập và chưa xử lý luồng âm thanh liên tục.

### Câu trả lời mẫu về khó khăn (khoảng 1 phút)

Dạ, khó khăn đầu tiên là dữ liệu: hai bộ dữ liệu cùng nhóm tác giả và có trùng bản ghi gốc. Cách tìm trùng ban đầu không phân biệt được bản trùng với bản khác nhau, nên nhóm em phải chuẩn hóa lại dấu vân âm thanh, rồi nghe duyệt tay 35 cặp nghi ngờ.

Khó khăn thứ hai là F1 theo sự kiện rất khó tăng. Nhóm em thử nhiều hướng thay mô hình nhưng không hướng nào vượt hệ cơ sở. Từ đó nhóm em chuyển sang đếm lỗi để tìm nguyên nhân, và chính bước này dẫn tới LBR.

Thứ ba là phần cứng: nhóm em huấn luyện trên laptop GPU 8 GB, máy bị hạ xung khi nóng, mỗi lần huấn luyện mất vài giờ. Huấn luyện lại không cho kết quả giống hệt nhau giữa các lần, nên mỗi so sánh phải chạy nhiều lần.

Thứ tư là giữ kỷ luật tập kiểm tra: không được chỉnh gì theo tập kiểm tra, nên mọi lựa chọn phải làm trên tập phát triển và ghi trước luật chọn. Cách này chậm hơn nhưng số liệu đáng tin hơn.

### Danh sách khó khăn cụ thể (chọn kể nếu thầy hỏi thêm)

| Khó khăn | Cách xử lý |
|---|---|
| Hai bộ dữ liệu trùng bản ghi gốc; cách tìm trùng ban đầu cho tới 52,6% cặp ngẫu nhiên vượt ngưỡng nghi trùng | Chuẩn hóa dấu vân âm thanh theo thống kê toàn bộ dữ liệu; ngưỡng theo độ dài đoạn chồng; nghe duyệt tay 35 cặp; loại 11 đoạn |
| Nhãn không nhất quán: 8 cặp bản ghi giống hệt được gán nhãn hai lần, chỉ 67/94 biên nằm trong dung sai 0,2 s | Báo cáo trần đồng thuận, thêm chỉ số độ phủ, không tuyên bố cải tiến nhỏ hơn mức nhiễu nhãn |
| Nhiều hướng thay mô hình không vượt hệ cơ sở | Chuyển sang chẩn đoán lỗi trên dự đoán ngoài mẫu → đề xuất LBR |
| Huấn luyện không tất định, GPU laptop 8 GB hạ xung nhiệt | Chạy nhiều lần, báo trung bình và khoảng tin cậy; xếp hàng đợi chạy qua đêm |
| Lỗi ẩn trong mã: ghép cửa sổ dự đoán sai làm lệch khoảng 10 giây cuối mỗi bản ghi | Phát hiện khi chạy thử, sửa, rồi tính lại toàn bộ số đã có |
| Mô hình ngôn ngữ 9B viết tự do hay thêm bối cảnh; ngữ pháp đầu tiên làm mô hình lặp câu | Thiết kế lại ngữ pháp thành một câu liệt kê sự kiện theo thời gian, mỗi sự kiện tối đa một lần |
| Không được dùng tập kiểm tra để chọn | Chọn trên dự đoán ngoài mẫu; ghi trước luật chọn; sổ ghi mọi lượt mở tập kiểm tra |
| DataSEC ra bản 4 khi đề tài đã chạy | Ghi vào hạn chế; đưa vào hướng phát triển |

---

## Phần 5 · "Các em có câu hỏi gì thêm không?"

Nên hỏi lại một câu ngắn, cho thấy nhóm muốn phát triển đề tài tiếp. Không hỏi về điểm. Chọn một trong các câu sau:

1. Dạ, nhóm em muốn phát triển tiếp bằng cách thu bản ghi thực tế tại Việt Nam. Thầy có thể gợi ý cho nhóm em nguồn dữ liệu hoặc đơn vị quan trắc tiếng ồn nào phù hợp không ạ?
2. Dạ, theo thầy, kết quả LBR trên DataSED có đủ để nhóm em viết thành một bài báo hội nghị không, và nhóm em nên bổ sung thí nghiệm gì trước ạ?
3. Dạ, trong các đóng góp nhóm em vừa trình bày, theo thầy phần nào nên nhấn mạnh hơn khi viết bản cuối ạ?

Nếu thời gian đã hết, có thể trả lời: "Dạ, nhóm em không có câu hỏi thêm ạ. Nhóm em cảm ơn thầy đã góp ý."

---

## Phụ lục · Câu hỏi khác có thể gặp

| Câu hỏi | Ý trả lời |
|---|---|
| RAG nằm ở đâu, mô hình ngôn ngữ dùng ở đâu? | Truy hồi: câu hỏi → bộ lọc SQL (mô hình ngôn ngữ chạy trên máy phân tích câu hỏi) → xếp hạng BGE-M3 → câu trả lời kèm bằng chứng. Mô tả: mô hình ngôn ngữ chỉ dùng trong thí nghiệm câu hỏi 2; ứng dụng dùng mô tả theo mẫu |
| Ứng dụng thực tế ở đâu? | Quan trắc tiếng ồn môi trường: máy đo chỉ cho mức ồn, hệ thống cho biết nguồn âm nào, lúc nào, và hỏi lại được. Báo cáo có nhắc QCVN 26:2025/BNNMT về tiếng ồn |
| Hệ thống chạy nhanh không? | Chạy trên CPU: trung vị 3,89 giây cho một bản ghi, một truy vấn khoảng 0,221 giây |
| Vì sao có hai cấu hình LBR? | LBR chính là số chính, chọn theo F1; LBR ứng dụng có bộ chấm lại học theo nhãn giao nhau, ưu tiên tìm đủ sự kiện, dùng trong ứng dụng. LBR ứng dụng được đề ra sau khi xem kết quả ngoài mẫu nên không dùng làm số chính |
| Có dùng AI để làm đề tài không? | Có, đã khai báo ở Phụ lục D: trợ lý lập trình hỗ trợ viết và kiểm thử mã, tra cứu, biên tập câu chữ. Quyết định thiết kế, việc dùng tập kiểm tra và kết luận do nhóm quyết định; mọi số do script sinh ra và chạy lại được |

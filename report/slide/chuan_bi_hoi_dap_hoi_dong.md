# Chuẩn bị hỏi đáp trước hội đồng

Tệp này chuẩn bị cho năm ý thầy dặn (theo ghi chép của nhóm): (1) đóng góp nào thật sự mới, cái nào cải biên, cái nào tham khảo; (2) so sánh với tài liệu của người khác để trả lời "vì sao dùng cái này mà không dùng cái khác"; (3) nhóm chia việc thế nào, mỗi người làm phần gì; (4) hạn chế và khó khăn khi làm đề tài; (5) nhóm có câu hỏi gì thêm không.

Mọi số dưới đây lấy từ bản gọn v2 hoặc nhật ký dự án; không có số mới. Câu trả lời mẫu viết theo giọng nói, mỗi câu khoảng 30–60 giây; không cần học thuộc, chỉ cần nắm ý.

**Nguyên tắc chung khi trả lời**

- Không nói "lần đầu", "chưa ai làm". Nói "trong phạm vi nhóm em tra cứu, nhóm em chưa thấy…".
- Nói đúng mức: phần lớn đóng góp là áp dụng và mở rộng kỹ thuật đã có; báo cáo (mục Đóng góp ở Chương 1 và Chương 7) cũng viết như vậy. Thầy đánh giá cao sự trung thực hơn là khẳng định to.
- Thầy hỏi về mảng nào thì người phụ trách chính mảng đó trả lời trước (bảng ở Phần 3), người kia bổ sung.

---

## Phần 1 · Đóng góp: cái nào mới, cái nào cải biên, cái nào tham khảo

### Câu trả lời mẫu (khoảng 1 phút)

Dạ thưa thầy, nhóm em chia đóng góp làm ba mức.

Phần nhóm em tự đề xuất là bước LBR, tức học sửa biên và chấm lại hộp sự kiện sau mô hình. Ý tưởng đến từ việc nhóm em đếm lỗi: có 789 sự kiện mô hình đã cho xác suất từ 0,9 trở lên nhưng hộp vẫn bị loại ở bước ghép. LBR nâng F1 theo sự kiện trên tập kiểm tra từ 0,1806 lên 0,2965, khoảng tin cậy không chứa 0. Các viên gạch bên trong LBR, như cây tăng cường gradient và học chéo, là kỹ thuật có sẵn; phần của nhóm em là cách ghép và cách đặt bài toán. Ngoài ra, trong phạm vi nhóm em tra cứu, nhóm em chưa thấy công trình nào báo kết quả phát hiện sự kiện theo sự kiện trên DataSED, nên các con số này có thể làm mốc so sánh. Và nhóm em rút ra một nhận xét từ thực nghiệm: độ đúng của mô tả và câu trả lời phụ thuộc vào độ phủ sự kiện chứ không phải F1.

Phần cải biên là ba thứ: bộ chỉ số đo ảo giác của mô tả, mở rộng từ ECHO và TAC thêm thời gian và thứ tự; truy hồi trên kho sự kiện, mở rộng từ LA-RAG thêm bốn điều kiện quan hệ giữa hai sự kiện; và kiểm trùng giữa hai bộ dữ liệu, áp dụng ý của Weck và Serra cho cặp DataSEC và DataSED.

Phần tham khảo, dùng nguyên của người khác: các bộ mã hóa PANNs, Frame-MobileNet, BEATs; hậu xử lý cSEBB; mô hình nhúng BGE-M3; mô hình ngôn ngữ Qwen chạy bằng llama.cpp; và thư viện tính chỉ số sed_eval, psds_eval.

### Bảng phân loại (để nhìn khi ôn)

| Mức | Thành phần | Nguồn gốc | Phần nhóm làm thêm |
|---|---|---|---|
| Nhóm đề xuất | LBR: học sửa biên và chấm lại hộp sau mô hình (Đóng góp 5) | Đi từ chẩn đoán lỗi của chính hệ cơ sở; kỹ thuật thành phần (cây tăng cường gradient của scikit-learn, học chéo) có sẵn | Đặt bài toán sửa biên thành hồi quy trên đường xác suất quanh biên; chấm lại hộp; học chéo lồng nhau chống rò nhãn; F1 micro trên tập kiểm tra 0,1806 → 0,2965 |
| Kết quả mới (không phải phương pháp mới) | Kết quả SED theo sự kiện trên DataSED | Bài công bố DataSED không báo mô hình cơ sở [Fredianelli và cs., 2025] | Năm thế hệ hệ thống, đo bằng giao thức ghi trước; trong phạm vi tra cứu, chưa thấy ai báo số này |
| Kết quả mới | Nhận xét: độ đúng của mô tả và truy hồi phụ thuộc độ phủ sự kiện | Rút ra từ thực nghiệm của đề tài | LBR chính tăng F1 nhưng độ phủ 0,5351 xuống 0,5108; LBR ứng dụng độ phủ 0,8203 thì truy hồi và câu trả lời tốt lên |
| Cải biên | Chỉ số bám sát của mô tả (Đóng góp 2) | ECHO [Kuan và cs., 2024] đếm vật bị bịa, không xét thời gian; TAC [Kumar và cs., 2026] chấm bằng mô hình | Kiểm bằng luật: lớp, thời gian, thứ tự, bằng chứng cho từng lần nhắc (G1–G3), có khoảng tin cậy |
| Cải biên | RAG trên dòng thời gian sự kiện (Đóng góp 4) | LA-RAG [Hegde và cs., 2026] lưu sự kiện trong SQL, lọc theo cửa sổ thời gian | Thêm bốn quan hệ giữa hai sự kiện (trước, sau, chồng nhau, nằm trong); chế độ bổ sung |
| Cải biên | Kiểm trùng giữa hai bộ dữ liệu (Đóng góp 3) | Weck và Serra (2023) dùng dấu vân âm thanh tìm bản trùng; Wijngaard và cs. (2025) đo chồng lấn | Áp cho DataSEC–DataSED: ba tầng, nghe duyệt tay 35 cặp, loại 11 đoạn, chia tập theo nhóm trùng |
| Cải biên | Mô tả có ràng buộc (Đóng góp 1) | Giải mã theo ngữ pháp GBNF có sẵn trong llama.cpp | Sinh ngữ pháp riêng cho từng bản ghi từ dòng thời gian, nên ảo giác bằng 0 theo cấu tạo |
| Quy trình | Giao thức đánh giá chống chọn theo tập kiểm tra (Đóng góp 6) | Thực hành chuẩn | Ghi trước luật chọn, sổ 42 lượt đánh giá SED trên tập kiểm tra, khóa dữ liệu bằng mã băm. Báo cáo ghi rõ đây không phải phương pháp mới |
| Tham khảo | PANNs CNN14, Frame-MobileNet, BEATs, cSEBB, BGE-M3, Qwen3.5-9B, PostgreSQL + pgvector, sed_eval, psds_eval, Mixup, FilterAugment | Kong 2020; Morocutti 2025; Chen 2022; Ebbers 2024; Chen 2024 | Dùng nguyên, chỉ chọn và cấu hình |

### Nếu thầy hỏi vặn

- **"Vậy LBR có khác gì Schmid và cộng sự (2026) không?"** Dạ, Schmid học biên ngay trong mô hình nên phải huấn luyện lại; LBR học sau mô hình, trên xác suất đã có, nên không phải huấn luyện lại và gắn được vào hệ đang chạy. Nhóm em chưa so trực tiếp hai cách trên cùng dữ liệu; đó là một hạn chế.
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

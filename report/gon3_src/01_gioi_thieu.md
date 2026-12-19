# GIỚI THIỆU

## Vì sao chọn đề tài

⟪fig:problem⟫ là một bản ghi ngoài trời dài khoảng hai phút, bản S-0009 trong bộ dữ liệu nhóm dùng. Trong hai phút đó có tiếng chim kéo dài suốt bản ghi, ba đoạn (dài 10 đến 26 s) thuộc lớp "sấm, pháo hoa hoặc súng", một lượt máy bay phản lực và một lượt xe chạy qua. Cách giám sát tiếng ồn thông thường chỉ đo mức ồn trung bình. Con số đó cho biết nơi này ồn đến đâu, nhưng không cho biết tiếng ồn đến từ nguồn nào, lúc nào và kéo dài bao lâu. Hai đêm có cùng mức ồn có thể do xe cộ hoặc do công trường, và mỗi trường hợp cần một cách xử lý khác.

![](report/gon2_figures/n01_s0009_problem.png){width=15.5cm}

@@CAP:fig:problem|Bản ghi S-0009 của DataSED: sóng âm, phổ log-mel và các sự kiện theo nhãn gốc@@

@@NOTE:Nguồn: tệp âm thanh và nhãn gốc của DataSED (bản ghi thuộc tập phát triển). Tên lớp ghi bằng tiếng Việt cho dễ đọc.@@

Việc nhóm muốn máy làm được là đọc một bản ghi như vậy rồi liệt kê từng nguồn âm cùng thời điểm bắt đầu và kết thúc, giống hàng dưới cùng của hình. Bài toán này gọi là phát hiện sự kiện âm thanh (Sound Event Detection – SED) [@mesaros2021tutorial]. Nó khó hơn phân loại một đoạn âm thanh đã cắt sẵn ở ba điểm. Các nguồn có thể vang lên cùng lúc: trong ví dụ, tiếng chim chồng lên mọi âm thanh khác. Nhãn có thời điểm chính xác tốn nhiều công làm nên dữ liệu thường ít [@mesaros2021tutorial]. Khi kết quả được viết thành câu văn bằng mô hình ngôn ngữ, mô hình có thể nhắc tới nguồn âm không hề có trong bản ghi; hiện tượng này gọi là ảo giác [@ji2023hallucination].

Nhóm dùng hai bộ dữ liệu công bố năm 2025 của cùng một nhóm tác giả [@fredianelli2025environmental]. DataSEC (Dataset for Sound Event Classification of environmental noise) gồm các đoạn âm thanh rời, mỗi đoạn một nhãn, dùng cho bài toán phân loại. DataSED (Dataset for Sound Event Detection of environmental noise) gồm các bản ghi dài có nhãn thời gian như S-0009. Hai bộ cùng lĩnh vực nên có thể hỗ trợ nhau: mô hình học phân loại trên DataSEC rồi học tiếp bài toán phát hiện trên DataSED, gọi là học chuyển giao. Nhưng cũng vì cùng nguồn, hai bộ có thể chứa cùng một bản ghi gốc. Nếu không kiểm tra, mô hình có thể đã nghe trước chính bản ghi dùng để chấm điểm.

Từ đó đề tài xây dựng một hệ thống có ba chức năng, đúng như tên đề tài: phát hiện sự kiện trong bản ghi; sinh mô tả chỉ từ các sự kiện đã phát hiện, rồi lưu sự kiện và mô tả vào một kho có cấu trúc; và truy vấn các bản ghi đã lưu bằng sinh tăng cường truy hồi (Retrieval-Augmented Generation – RAG), tức là tra kho dữ liệu trước rồi mới trả lời [@lewis2020rag]. RAG nằm ở chức năng thứ ba: hệ thống truy hồi các bản ghi thỏa câu hỏi từ kho sự kiện, ghép các sự kiện làm bằng chứng, rồi viết câu trả lời chỉ từ các sự kiện đó. Khác RAG kinh điển, câu trả lời được viết bằng mẫu câu cố định chứ không bằng mô hình ngôn ngữ, để mọi khẳng định đều truy được về một sự kiện; mô hình ngôn ngữ chỉ dùng để hiểu câu hỏi (mục 4.7). Với câu hỏi như "bản ghi nào có tiếng kính vỡ trước tiếng còi?", hệ thống trả về tên bản ghi và khoảng thời gian làm bằng chứng cho từng ý.

## Bài toán đặt ra

Đầu vào là một bản ghi âm $x(t)$. Hệ thống cho ra ba thứ. Thứ nhất là danh sách sự kiện, còn gọi là dòng thời gian:

$$E = \{(c_i,\ t^{on}_i,\ t^{off}_i,\ s_i)\}_{i=1}^{N}$$

⟪eqno:timeline⟫

trong đó $c_i$ là lớp nguồn âm (ví dụ `birds`), $t^{on}_i < t^{off}_i$ là thời điểm bắt đầu (onset) và kết thúc (offset) tính bằng giây, $s_i \in [0, 1]$ là độ tin cậy. Các sự kiện được phép chồng nhau. Thứ hai là một câu mô tả $y$, chỉ được nhắc tới nguồn âm có trong $E$:

$$\operatorname{mention}(y) \subseteq \{\, c_i : (c_i, t^{on}_i, t^{off}_i, s_i) \in E \,\}$$

⟪eqno:grounding⟫

Thứ ba là câu trả lời cho một câu hỏi về các bản ghi đã lưu, kèm bằng chứng dạng (mã bản ghi, khoảng thời gian).

Điều kiện ⟪eq:grounding⟫ kiểm được bằng máy. Nhưng nó chỉ bảo đảm mô tả khớp với danh sách sự kiện mà hệ thống dự đoán. Nếu bước phát hiện bỏ sót hay nhận nhầm thì mô tả sai theo. Vì vậy khóa luận luôn đo hai mức: mô tả so với danh sách dự đoán, và mô tả so với nhãn gốc.

## Bối cảnh ứng dụng tại Việt Nam

Tiếng ồn ở Việt Nam được quản lý theo Quy chuẩn kỹ thuật quốc gia (QCVN) 26:2025/BNNMT, thay cho QCVN 26:2010/BTNMT [@qcvn262025]. Quy chuẩn đặt giới hạn mức ồn theo ba yếu tố: loại nguồn (cơ sở có thiết bị, loa, công trường đang thi công, giao thông đường bộ và đường sắt), khung giờ (ban ngày 06:00 đến 18:00, buổi tối 18:00 đến 22:00, ban đêm 22:00 đến 06:00) và thời gian phát ra tiếng ồn. Nguồn nào, lúc nào, kéo dài bao lâu cũng chính là những gì dòng thời gian sự kiện ghi lại.

Quy chuẩn cũng cho thấy giới hạn của đề tài: việc đo phải dùng máy đo mức âm loại 1 đã kiểm định [@qcvn262025], còn hệ thống của nhóm xử lý tệp âm thanh thông thường và không đo mức ồn theo đề-xi-ben (dBA). Vì vậy nó chỉ là công cụ sàng lọc, giúp chọn bản ghi và khoảng thời gian đáng nghe lại hoặc đo, không phải bằng chứng vi phạm. Hệ thống chỉ gọi tên nguồn âm nghe được (ví dụ "có nhạc"), không kết luận loại cơ sở (ví dụ "có karaoke"). ⟪tbl:qcvnmap⟫ là cách nhóm đề xuất ghép lớp âm thanh với hạng mục nguồn của quy chuẩn.

@@CAP:tbl:qcvnmap|Ánh xạ đề xuất từ lớp âm thanh sang hạng mục nguồn của QCVN 26:2025/BNNMT@@

@@COLWIDTHS:34,40,26@@

| Lớp của hệ thống | Hạng mục nguồn trong quy chuẩn | Vai trò |
|---|---|---|
| `workshop` | Công trường xây dựng, thiết bị máy móc | Nguồn có thể bị quản lý |
| `music` | Loa; cơ sở trong cùng tòa nhà | Nguồn có thể bị quản lý; chỉ nói "có nhạc" |
| `vehicle_pass_by`, `vehicle_idling`, `horn` | Phương tiện giao thông đường bộ | Nguồn có thể bị quản lý |
| `train` | Đường sắt | Nguồn có thể bị quản lý |
| Các lớp sinh vật (`birds`, `dog_barkings_and_howlings`, …) | Không phải nguồn bị quản lý | Tiếng ồn nền, cần loại khi chọn thời điểm đo |

@@NOTE:Nguồn: QCVN 26:2025/BNNMT, đọc trực tiếp bản gốc. Ánh xạ là đề xuất của nhóm, không phải phân loại của quy chuẩn.@@

Nhóm chưa đo hệ thống trên bản ghi thu tại Việt Nam. Hai bộ dữ liệu là dữ liệu công bố sẵn, nên nhóm không khẳng định chúng đại diện cho âm thanh đô thị Việt Nam. Để gần với bối cảnh này hơn, Chương 6 báo thêm kết quả trên 19 lớp, bỏ hai lớp ít gặp ở đô thị Việt Nam là `propeller_aircrafts` và `crows_seagulls_magpies`.

## Mục tiêu, câu hỏi nghiên cứu và phạm vi

Mục tiêu chung là dựng một quy trình tái lập được, đi từ dữ liệu công bố đến câu trả lời có bằng chứng. Cụ thể có bảy mục tiêu:

- \(1) chuẩn bị dữ liệu có nguồn gốc rõ và tập chia cố định;
- \(2) huấn luyện mô hình phân loại 22 lớp trên DataSEC;
- \(3) huấn luyện mô hình SED 21 lớp trên DataSED và chỉnh lại biên sự kiện sau bước phát hiện;
- \(4) đo xem việc học trước trên DataSEC có giúp SED hay không;
- \(5) sinh mô tả bám sát sự kiện và đo ảo giác;
- \(6) truy hồi bằng cách kết hợp lọc điều kiện với tìm theo nghĩa;
- \(7) làm ứng dụng web minh họa từ đầu đến cuối.

Ba câu hỏi nghiên cứu ở ⟪tbl:rq⟫ gắn với mục tiêu (4), (5) và (6). Mục tiêu (3) không có câu hỏi riêng; kết quả của nó được đo bằng F1 theo sự kiện ở Chương 6. Cuối Chương 4 có bảng nối mỗi câu hỏi với chỉ số và bảng kết quả (⟪tbl:evalmap⟫).

@@CAP:tbl:rq|Ba câu hỏi nghiên cứu@@

| Câu hỏi | Nội dung | Cách trả lời |
|---|---|---|
| 1 | Học thêm trên DataSEC có giúp SED tốt hơn so với chỉ dùng mô hình đã học trước trên bộ dữ liệu AudioSet không? | So nhánh C (AudioSet rồi DataSEC) với nhánh B (chỉ AudioSet), nhiều lần huấn luyện, có khoảng tin cậy |
| 2 | Buộc mô tả bám sát danh sách sự kiện thì giảm ảo giác bao nhiêu so với viết tự do? | So tỷ lệ ảo giác và bỏ sót giữa các cách sinh, trên cùng một kết quả SED |
| 3 | Truy hồi kết hợp (lọc điều kiện rồi xếp theo nghĩa) so với chỉ lọc hoặc chỉ theo nghĩa thì thế nào? | So chỉ số xếp hạng nDCG@10 (normalized Discounted Cumulative Gain, mục 2.2.6) và độ đúng bộ lọc; mức liên quan tính từ nhãn gốc |

Câu hỏi 1 cần ba nhánh mô hình. Nhánh A học từ đầu. Nhánh B bắt đầu từ trọng số đã học trên AudioSet, một bộ dữ liệu âm thanh rất lớn [@kong2020panns]. Nhánh C cũng khởi tạo từ trọng số AudioSet, nhưng học phân loại trên DataSEC trước khi học SED. Phép so đúng là C với B, vì so C với A sẽ trộn tác dụng của việc học trước nói chung với tác dụng riêng của DataSEC.

Về phạm vi, đề tài xử lý âm thanh môi trường ngoài trời theo lô, không theo thời gian thực. Phạm vi gồm SED 21 lớp trên DataSED, phân loại 22 lớp trên DataSEC, mô tả bằng tiếng Anh (để đánh giá) và tiếng Việt (cho giao diện), cùng truy vấn theo ba loại điều kiện: các lớp phải có mặt, thời lượng tối thiểu của một lớp, và quan hệ thời gian giữa hai lớp (trước, sau, chồng nhau, nằm trong).

Nhóm cố ý không làm những việc mà dữ liệu không đủ cơ sở: nhận dạng lời nói hay người nói; suy ra tội phạm, ý định, tai nạn hay tình huống khẩn cấp; chấm điểm mức nguy hiểm. Mô tả chỉ nói về nguồn âm nghe được. "Phát hiện tiếng kính vỡ lúc 5,4 s" là câu hợp lệ; "phát hiện đột nhập" thì không.

## Đóng góp

⟪tbl:contrib⟫ liệt kê sáu đóng góp. Khi tra văn liệu (Chương 2), nhóm thấy đã có công trình gần với Đóng góp 2, 3 và 4, nên báo cáo gọi ba đóng góp này là áp dụng và mở rộng kỹ thuật đã có.

@@CAP:tbl:contrib|Sáu đóng góp, bằng chứng và giới hạn@@

@@COLWIDTHS:10,26,35,29@@

| Số | Đóng góp | Bằng chứng | Giới hạn |
|---|---|---|---|
| 1 | Bộ sinh mô tả bám sát sự kiện, kiểm tra được bằng máy | Trên tập kiểm tra, cách sinh có ràng buộc không tạo ảo giác nguồn âm ở cả bốn hệ SED | Kết quả có được nhờ cấu tạo của ngữ pháp; giao diện dùng mô tả theo mẫu |
| 2 | Bộ chỉ số đo mức bám sát của mô tả | Đo ảo giác, bỏ sót, thứ tự, từ cấm, có khoảng tin cậy | Đã có chỉ số gần [@kuan2024echo; @kumar2026tac]; mẫu đối chiếu với người đọc nhỏ |
| 3 | Đo chuyển giao có kiểm soát trùng lặp giữa hai bộ dữ liệu | Tìm ra ba nhóm trùng, loại 11 đoạn; Câu hỏi nghiên cứu 1 cho kết quả âm tính | Kiểm tra trùng giữa các bộ dữ liệu đã có; ở đây là áp dụng cho cặp DataSEC–DataSED |
| 4 | RAG trên dòng thời gian sự kiện, có điều kiện quan hệ giữa hai sự kiện | Bốn điều kiện thời gian viết bằng ngôn ngữ truy vấn SQL (Structured Query Language); chế độ bổ sung cao hơn cả hai chế độ gốc ở bốn kho | Đã có hệ lưu sự kiện kết hợp RAG [@hegde2026larag]; truy hồi kết hợp vẫn thấp hơn chỉ theo nghĩa ở câu truy vấn về quan hệ thời gian trên ba trong bốn kho |
| 5 | Chỉnh biên và chấm lại hộp bằng mô hình học được sau bước phát hiện (Learned Boundary Refinement – LBR) | F1 theo sự kiện micro trên tập kiểm tra tăng từ 0,1806 lên 0,2965, hiệu +0,1159 [+0,0741; +0,1593] | F1 theo đoạn, độ phủ sự kiện và điểm PSDS-2 (mục 2.2.3) thấp hơn; chưa thử trên bộ dữ liệu khác |
| 6 | Giao thức đánh giá chống chọn theo tập kiểm tra | Chọn trên dự đoán ngoài mẫu; sổ ghi 42 lượt đánh giá SED trên tập kiểm tra; khóa dữ liệu bằng mã băm | Là quy trình của dự án, không phải phương pháp mới |

Công việc được chia cho hai thành viên theo nhóm lĩnh vực (dữ liệu, phương pháp và đánh giá; mô hình, truy hồi và ứng dụng); bảng phân công nằm ở Phụ lục D.

## Kết quả chính

Câu hỏi 1 có câu trả lời âm tính: học thêm trên DataSEC không tạo khác biệt đo được. Bước LBR nâng F1 theo sự kiện micro trên tập kiểm tra từ 0,1806 lên 0,2965. Với câu hỏi 2, cách sinh có ràng buộc không tạo ảo giác nguồn âm so với danh sách sự kiện, nhưng so với nhãn gốc thì lỗi do SED vẫn còn. Với câu hỏi 3, truy hồi kết hợp thấp hơn truy hồi chỉ theo nghĩa ở ba trên bốn kho; chế độ bổ sung thêm sau đó cao hơn cả hai ở cả bốn kho. Ứng dụng web chạy trên bộ xử lý trung tâm (Central Processing Unit – CPU), trung vị 3,89 giây cho mỗi bản ghi.

Ghép các kết quả lại, nhóm rút ra một luận điểm: **trong hệ thống này, mô tả và câu trả lời đúng đến đâu phụ thuộc chủ yếu vào độ phủ sự kiện của bước phát hiện, tức tỷ lệ sự kiện thật được tìm thấy.** Bộ sinh có ràng buộc không tự thêm nguồn âm, và bộ lọc chỉ trả bản ghi có sự kiện đã lưu thỏa điều kiện, nên cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Điều này giải thích vì sao LBR chính nâng F1 theo sự kiện mà truy hồi và mô tả không tốt lên (mô tả còn bỏ sót nhiều hơn so với nhãn gốc): nó không tăng độ phủ sự kiện (0,5351 xuống 0,5108). Hai bước sau chỉ tốt lên khi độ phủ tăng, như ở LBR ứng dụng (cấu hình ưu tiên tìm đủ) và ở chế độ bổ sung khi truy hồi.

## Bố cục báo cáo

Chương 2 trình bày kiến thức nền và cách đo, Chương 3 dữ liệu, Chương 4 phương pháp, Chương 5 hệ thống đã xây dựng. Chương 6 báo cáo kết quả theo thứ tự nhóm đã làm, kể cả kết quả âm tính. Chương 7 nêu kết luận, hạn chế và hướng phát triển. Chi tiết tái lập nằm ở Phụ lục B.

⟪fig:overview⟫ tóm tắt cả hệ thống, mỗi bước một hộp. Phần trên là bảy bước huấn luyện và đánh giá (N1 đến N7), chạy một lần trên máy có bộ xử lý đồ họa (Graphics Processing Unit – GPU); trọng số và tham số chọn ở đây được khóa lại rồi nạp vào phần phục vụ ở dưới. Ở phần phục vụ, người dùng làm việc với giao diện web, mọi yêu cầu đi qua dịch vụ giao diện lập trình ứng dụng (Application Programming Interface – API). Ba khung giữa là ba chức năng: phát hiện sự kiện (bước 1.1 đến 1.10), sinh mô tả (2.1 đến 2.5) và hỏi đáp bằng RAG (3.1 đến 3.8); bên phải là kho sự kiện. Hộp nền vàng nhạt là bước có tham số học được hoặc đã chọn rồi khóa, hộp nền xám là phép tính cố định. Hai hộp viền đậm là LBR, phần nhóm đề xuất (N6 khi học, 1.9 khi chạy). Chữ R, A, G ở góc hộp chỉ ba khâu của RAG: truy hồi, ghép bằng chứng và sinh câu trả lời. Chương 4 trình bày từng bước theo đúng số hiệu này.

![](report/gon3_figures/o01v2_system_overview.png){width=15.5cm}

@@CAP:fig:overview|Tổng quan hệ thống: huấn luyện ngoại tuyến và ba chức năng, từng bước@@

@@NOTE:Nguồn: sinh từ mã nguồn, cấu hình và manifest của dự án. Tên và logo sản phẩm là nhãn hiệu của chủ sở hữu tương ứng (xem ghi chú dưới Hình 5.1).@@

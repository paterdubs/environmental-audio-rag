# GIỚI THIỆU

## Vì sao chọn đề tài

⟪fig:problem⟫ là bản ghi S-0009, dài khoảng hai phút, thu ngoài trời. Trong đó có tiếng chim suốt bản ghi, ba đoạn sấm hoặc pháo hoa (dài 10 đến 26 s), một lượt máy bay phản lực và một lượt xe chạy qua. Máy đo tiếng ồn thông thường chỉ cho một con số mức ồn trung bình: biết nơi này ồn đến đâu, nhưng không biết ồn do nguồn nào, lúc nào và kéo dài bao lâu.

![](report/gon2_figures/n01_s0009_problem.png){width=15.5cm}

@@CAP:fig:problem|Bản ghi S-0009: sóng âm, phổ và sự kiện@@

@@NOTE:Nguồn: tệp âm thanh và nhãn gốc của DataSED (bản ghi thuộc tập phát triển). Tên lớp ghi bằng tiếng Việt cho dễ đọc.@@

Nhóm muốn máy tự làm việc đó: nghe bản ghi rồi liệt kê từng nguồn âm kèm thời điểm bắt đầu và kết thúc, như hàng dưới cùng của hình. Bài toán này gọi là phát hiện sự kiện âm thanh (Sound Event Detection – SED) [@mesaros2021tutorial]. Nó khó vì ba lẽ: nhiều nguồn có thể kêu cùng lúc; nhãn có thời điểm chính xác rất tốn công làm nên dữ liệu ít [@mesaros2021tutorial]; và khi viết kết quả thành câu bằng mô hình ngôn ngữ, mô hình có thể nhắc tới nguồn âm không có thật, gọi là ảo giác [@ji2023hallucination].

Dữ liệu là hai bộ công bố năm 2025 của cùng một nhóm tác giả [@fredianelli2025environmental]. DataSEC (Dataset for Sound Event Classification of environmental noise) gồm các đoạn ngắn, mỗi đoạn một nhãn. DataSED (Dataset for Sound Event Detection of environmental noise) gồm các bản ghi dài có nhãn thời gian như S-0009. Vì cùng lĩnh vực, mô hình có thể học phân loại trên DataSEC trước rồi học phát hiện trên DataSED, gọi là học chuyển giao. Nhưng cũng vì cùng nguồn, hai bộ có thể chứa chung một bản ghi gốc, nên phải kiểm tra trùng trước khi huấn luyện.

Đề tài xây dựng hệ thống có ba chức năng, đúng như tên đề tài:

- phát hiện: tìm các sự kiện âm thanh trong bản ghi;
- sinh mô tả: viết câu mô tả chỉ từ các sự kiện đã phát hiện, rồi lưu sự kiện và mô tả vào kho;
- truy vấn: trả lời câu hỏi về các bản ghi đã lưu bằng sinh tăng cường truy hồi (Retrieval-Augmented Generation – RAG), nghĩa là tra kho trước rồi mới trả lời [@lewis2020rag].

RAG nằm ở chức năng thứ ba. Hệ thống tìm trong kho các bản ghi thỏa câu hỏi (truy hồi), lấy các sự kiện liên quan làm bằng chứng (ghép bằng chứng), rồi viết câu trả lời chỉ từ các sự kiện đó (sinh). Khác RAG thông thường, câu trả lời được viết bằng mẫu câu cố định chứ không bằng mô hình ngôn ngữ, để mọi ý trong câu trả lời đều chỉ về một sự kiện có thật trong kho; mô hình ngôn ngữ chỉ dùng để hiểu câu hỏi (mục 4.7). Với câu hỏi "bản ghi nào có tiếng kính vỡ trước tiếng còi?", hệ thống trả về tên bản ghi và khoảng thời gian của từng sự kiện.

## Bài toán đặt ra

Đầu vào là một bản ghi âm $x(t)$. Đầu ra gồm ba phần. Thứ nhất là danh sách sự kiện, còn gọi là dòng thời gian:

$$E = \{(c_i,\ t^{on}_i,\ t^{off}_i,\ s_i)\}_{i=1}^{N}$$

⟪eqno:timeline⟫

trong đó $c_i$ là lớp nguồn âm (ví dụ `birds`), $t^{on}_i < t^{off}_i$ là thời điểm bắt đầu và kết thúc tính bằng giây, $s_i \in [0, 1]$ là độ tin cậy; các sự kiện được phép chồng nhau. Thứ hai là câu mô tả $y$, chỉ được nhắc nguồn âm có trong $E$:

$$\operatorname{mention}(y) \subseteq \{\, c_i : (c_i, t^{on}_i, t^{off}_i, s_i) \in E \,\}$$

⟪eqno:grounding⟫

Thứ ba là câu trả lời cho một câu hỏi, kèm bằng chứng dạng (mã bản ghi, khoảng thời gian).

Điều kiện ⟪eq:grounding⟫ kiểm được bằng máy, nhưng chỉ bảo đảm mô tả khớp với danh sách sự kiện mà hệ thống dự đoán. Nếu bước phát hiện bỏ sót hay nhận nhầm thì mô tả sai theo. Vì vậy báo cáo luôn chấm mô tả hai lần: so với danh sách dự đoán và so với nhãn gốc.

## Bối cảnh ứng dụng tại Việt Nam

Tiếng ồn ở Việt Nam được quản lý theo Quy chuẩn kỹ thuật quốc gia (QCVN) 26:2025/BNNMT, thay QCVN 26:2010/BTNMT [@qcvn262025]. Giới hạn mức ồn phụ thuộc loại nguồn (cơ sở có thiết bị, loa, công trường, giao thông đường bộ và đường sắt), khung giờ (ngày 06:00 đến 18:00, tối 18:00 đến 22:00, đêm 22:00 đến 06:00) và thời gian phát ra tiếng ồn. Nguồn nào, lúc nào, kéo dài bao lâu cũng chính là những gì dòng thời gian sự kiện ghi lại. ⟪tbl:qcvnmap⟫ là cách nhóm đề xuất ghép lớp âm thanh với loại nguồn của quy chuẩn.

@@CAP:tbl:qcvnmap|Lớp âm thanh và loại nguồn theo QCVN 26:2025@@

@@COLWIDTHS:34,40,26@@

| Lớp của hệ thống | Loại nguồn trong quy chuẩn | Vai trò |
|---|---|---|
| `workshop` | Công trường, thiết bị máy móc | Nguồn bị quản lý |
| `music` | Loa; cơ sở trong cùng tòa nhà | Nguồn bị quản lý; chỉ nói "có nhạc" |
| `vehicle_pass_by`, `vehicle_idling`, `horn` | Giao thông đường bộ | Nguồn bị quản lý |
| `train` | Đường sắt | Nguồn bị quản lý |
| Các lớp sinh vật (`birds`, `dog_barkings_and_howlings`, …) | Không phải nguồn bị quản lý | Tiếng nền, cần loại khi chọn lúc đo |

@@NOTE:Nguồn: QCVN 26:2025/BNNMT, đọc trực tiếp bản gốc. Ánh xạ là đề xuất của nhóm, không phải phân loại của quy chuẩn.@@

Quy chuẩn đòi đo bằng máy đo mức âm loại 1 đã kiểm định [@qcvn262025], còn hệ thống của nhóm chỉ xử lý tệp âm thanh thường và không đo mức ồn theo đề-xi-ben (dBA). Vì vậy hệ thống là công cụ sàng lọc, giúp chọn đoạn cần nghe lại hoặc đo, không phải bằng chứng vi phạm. Nó chỉ gọi tên nguồn âm nghe được ("có nhạc"), không kết luận loại cơ sở ("có karaoke"). Nhóm chưa thử trên bản ghi thu tại Việt Nam; để gần bối cảnh này hơn, Chương 6 báo thêm kết quả trên 19 lớp, bỏ hai lớp ít gặp ở đô thị Việt Nam là `propeller_aircrafts` và `crows_seagulls_magpies`.

## Mục tiêu, câu hỏi nghiên cứu và phạm vi

Mục tiêu chung là một quy trình tái lập được, đi từ dữ liệu công bố đến câu trả lời có bằng chứng, gồm bảy mục tiêu:

- \(1) chuẩn bị dữ liệu có nguồn gốc rõ và tập chia cố định;
- \(2) huấn luyện mô hình phân loại 22 lớp trên DataSEC;
- \(3) huấn luyện mô hình SED 21 lớp trên DataSED và chỉnh lại biên sự kiện sau bước phát hiện;
- \(4) đo xem học trước trên DataSEC có giúp SED không;
- \(5) sinh mô tả bám sát sự kiện và đo ảo giác;
- \(6) truy hồi kết hợp lọc điều kiện với tìm theo nghĩa;
- \(7) làm ứng dụng web minh họa.

Ba câu hỏi nghiên cứu ở ⟪tbl:rq⟫ gắn với mục tiêu (4), (5) và (6).

@@CAP:tbl:rq|Ba câu hỏi nghiên cứu@@

| Câu hỏi | Nội dung | Cách trả lời |
|---|---|---|
| 1 | Học thêm trên DataSEC có giúp SED hơn so với chỉ dùng mô hình đã học trên AudioSet không? | So nhánh C (AudioSet rồi DataSEC) với nhánh B (chỉ AudioSet), nhiều lần huấn luyện |
| 2 | Buộc mô tả bám sát danh sách sự kiện thì giảm ảo giác bao nhiêu so với viết tự do? | So ảo giác và bỏ sót giữa các cách sinh, trên cùng một kết quả SED |
| 3 | Truy hồi kết hợp (lọc điều kiện rồi xếp theo nghĩa) có tốt hơn chỉ lọc hoặc chỉ theo nghĩa không? | So chỉ số xếp hạng nDCG@10 (normalized Discounted Cumulative Gain, mục 2.2.6) và độ đúng bộ lọc |

Câu hỏi 1 cần ba nhánh mô hình. Nhánh A học từ đầu. Nhánh B bắt đầu từ trọng số đã học trên AudioSet, một bộ dữ liệu âm thanh rất lớn [@kong2020panns]. Nhánh C cũng bắt đầu từ AudioSet nhưng học phân loại trên DataSEC trước. So C với B mới tách được tác dụng riêng của DataSEC.

Về phạm vi, đề tài xử lý âm thanh môi trường ngoài trời theo lô, không theo thời gian thực; mô tả viết bằng tiếng Anh (để đánh giá) và tiếng Việt (cho giao diện); truy vấn theo ba loại điều kiện: lớp phải có mặt, thời lượng tối thiểu của một lớp, và quan hệ thời gian giữa hai lớp (trước, sau, chồng nhau, nằm trong). Nhóm không nhận dạng lời nói, không suy ra tội phạm, ý định hay tình huống khẩn cấp, không chấm mức nguy hiểm. "Phát hiện tiếng kính vỡ lúc 5,4 s" là câu hợp lệ; "phát hiện đột nhập" thì không.

## Đóng góp

⟪tbl:contrib⟫ liệt kê sáu đóng góp. Đóng góp 2, 3 và 4 đã có công trình gần (Chương 2), nên báo cáo gọi chúng là áp dụng và mở rộng kỹ thuật đã có. Bảng phân công công việc nằm ở Phụ lục D.

@@CAP:tbl:contrib|Sáu đóng góp của đề tài@@

@@COLWIDTHS:10,30,34,26@@

| Số | Đóng góp | Bằng chứng | Giới hạn |
|---|---|---|---|
| 1 | Bộ sinh mô tả bám sát sự kiện, kiểm tra được bằng máy | Cách sinh có ràng buộc không tạo ảo giác nguồn âm ở cả bốn hệ SED (tập kiểm tra) | Có được nhờ cấu tạo của ngữ pháp |
| 2 | Bộ chỉ số đo mức bám sát của mô tả | Ảo giác, bỏ sót, thứ tự, từ cấm, có khoảng tin cậy | Đã có chỉ số gần [@kuan2024echo; @kumar2026tac] |
| 3 | Kiểm tra trùng giữa hai bộ dữ liệu trước khi đo chuyển giao | Tìm ra ba nhóm trùng, loại 11 đoạn; Câu hỏi 1 cho kết quả âm tính | Áp dụng cách kiểm đã có cho cặp DataSEC–DataSED |
| 4 | RAG trên dòng thời gian sự kiện, có điều kiện thời gian giữa hai sự kiện | Bốn điều kiện thời gian viết bằng ngôn ngữ truy vấn SQL (Structured Query Language); chế độ bổ sung tốt nhất ở cả bốn kho | Đã có hệ lưu sự kiện kết hợp RAG [@hegde2026larag] |
| 5 | Tinh chỉnh biên và chấm lại hộp sự kiện bằng mô hình học được (Learned Boundary Refinement – LBR) | F1 theo sự kiện micro trên tập kiểm tra tăng từ 0,1806 lên 0,2965, hiệu +0,1159 [+0,0741; +0,1593] | Độ phủ sự kiện và điểm phát hiện âm thanh đa âm (Polyphonic Sound Detection Score – PSDS) kịch bản 2 thấp hơn; chưa thử trên bộ dữ liệu khác |
| 6 | Giao thức đánh giá chống chọn theo tập kiểm tra | Chọn cấu hình mà không nhìn tập kiểm tra; sổ ghi 42 lượt đánh giá SED trên tập kiểm tra; khóa dữ liệu bằng mã băm | Là quy trình, không phải phương pháp mới |

## Kết quả chính

Câu hỏi 1 cho kết quả âm tính: học thêm trên DataSEC không tạo khác biệt đo được. LBR nâng F1 theo sự kiện micro trên tập kiểm tra từ 0,1806 lên 0,2965. Ở câu hỏi 2, cách sinh có ràng buộc không tạo ảo giác so với danh sách sự kiện, nhưng so với nhãn gốc thì lỗi của SED vẫn còn. Ở câu hỏi 3, truy hồi kết hợp thấp hơn truy hồi chỉ theo nghĩa ở ba trên bốn kho; chế độ bổ sung cao hơn cả hai ở cả bốn kho. Ứng dụng web chạy trên bộ xử lý trung tâm (Central Processing Unit – CPU), trung vị 3,89 giây mỗi bản ghi.

Từ đó nhóm rút ra một luận điểm: **mô tả và câu trả lời đúng đến đâu phụ thuộc chủ yếu vào độ phủ sự kiện của bước phát hiện, tức tỷ lệ sự kiện thật được tìm thấy.** Bộ sinh không tự thêm nguồn âm và bộ lọc chỉ trả bản ghi có sự kiện thỏa điều kiện, nên cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Vì vậy LBR chính nâng F1 theo sự kiện mà truy hồi và mô tả không tốt lên: độ phủ sự kiện giảm từ 0,5351 xuống 0,5108. Hai chức năng sau chỉ tốt lên khi độ phủ tăng, như ở LBR ứng dụng (ưu tiên tìm đủ) và ở chế độ truy hồi bổ sung.

## Bố cục báo cáo

Chương 2 trình bày kiến thức nền và cách đo, Chương 3 dữ liệu, Chương 4 phương pháp, Chương 5 hệ thống đã xây dựng, Chương 6 kết quả (kể cả kết quả âm tính), Chương 7 kết luận. Chi tiết tái lập nằm ở Phụ lục B.

⟪fig:overview⟫ tóm tắt cả hệ thống. Khung trên cùng là chu trình huấn luyện và đánh giá, gồm bảy bước chạy một lần trên bộ xử lý đồ họa (Graphics Processing Unit – GPU). Tập kiểm tra được giữ riêng đến bước đánh giá cuối; các tham số đã khóa (mũi tên nét đứt) được nạp vào phần phục vụ ở dưới. Phần dưới là ba chức năng. Người dùng làm việc qua giao diện web và dịch vụ giao diện lập trình ứng dụng (Application Programming Interface – API). Phát hiện sự kiện và sinh mô tả nằm chung một khối, vì dòng thời gian của bước phát hiện là đầu vào của bước sinh mô tả; hỏi đáp bằng RAG là khối riêng; bên phải là kho sự kiện. Chấm tròn đặc là chỗ một đầu ra rẽ thành hai nhánh. Hộp vàng nhạt có tham số học được hoặc đã chọn rồi khóa; hộp xám là phép tính cố định. Hộp viền đậm là LBR, phần nhóm đề xuất. Chữ R, A, G ở góc hộp chỉ ba khâu của RAG: truy hồi, ghép bằng chứng và sinh câu trả lời. Hình gộp các bước phụ vào một hộp; Chương 4 đánh số đầy đủ từng bước (N1 đến N7 khi huấn luyện, 1.1 đến 1.10 khi phát hiện, 2.1 đến 2.5 khi sinh mô tả, 3.1 đến 3.8 khi hỏi đáp).

![](report/gon4_figures/o01v4d_system_overview.png){width=15.5cm}

@@CAP:fig:overview|Tổng quan hệ thống@@

@@NOTE:Nguồn: sinh từ mã nguồn, cấu hình và manifest của dự án. Tên và logo sản phẩm là nhãn hiệu của chủ sở hữu tương ứng (xem ghi chú dưới Hình 5.1).@@

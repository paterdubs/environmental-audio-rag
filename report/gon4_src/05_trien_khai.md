# TRIỂN KHAI HỆ THỐNG

Nhóm đóng gói các mô hình đã khóa thành một ứng dụng web chạy trên máy cá nhân: tải bản ghi lên thì nhận dòng thời gian và mô tả; hỏi bằng câu tự nhiên thì nhận các bản ghi thỏa điều kiện, kèm đoạn âm thanh làm bằng chứng.

## Tình huống sử dụng và yêu cầu

Nhóm hình dung ba kiểu người dùng (giả định của nhóm, chưa qua phỏng vấn người dùng thật):

- cán bộ quan trắc nhận phản ánh tiếng ồn, cần biết bản ghi vài phút có những nguồn nào, lúc nào, kéo dài bao lâu, mà không phải nghe hết;
- ban quản lý tòa nhà cần tìm khoảng giờ có tiếng nhạc hay tiếng máy trong lịch sử bản ghi;
- nhóm nghiên cứu cảnh âm cần lọc nhiều bản ghi theo lớp, theo thời gian và theo quan hệ trước–sau giữa các sự kiện.

Từ đó có ba tác vụ: tải bản ghi lên rồi đọc dòng thời gian và mô tả; hỏi bằng câu tự nhiên và sửa bộ lọc nếu hệ thống hiểu sai; bấm vào trích dẫn để nghe lại đúng đoạn âm thanh, nhờ đó người dùng không phải tin suông vào mô tả. ⟪tbl:requirements⟫ nối các yêu cầu với tính năng đáp ứng và bằng chứng đo được.

@@SPLITTABLE@@

@@CAP:tbl:requirements|Yêu cầu và cách đáp ứng@@

@@COLWIDTHS:15,27,30,28@@

| Loại | Yêu cầu | Tính năng | Bằng chứng |
|---|---|---|---|
| Chức năng 1 | Nhận bản ghi, từ chối đầu vào sai | Nhận WAV, FLAC, OGG, MP3; từ chối tệp trên 50 MB hoặc dài hơn 600 s; tệp đã có thì trả mã cũ | Luồng tải lên (⟪fig:uploadflow⟫) |
| Chức năng 2 | Cho biết nguồn nào, lúc nào, bao lâu | SED 21 lớp, có thời điểm bắt đầu và kết thúc | F1 theo sự kiện micro 0,2965 (LBR chính); độ phủ sự kiện 0,82, độ chính xác theo giao nhau 0,78 (LBR ứng dụng) |
| Chức năng 3 | Mô tả hai ngôn ngữ, bám sát sự kiện | Mô tả theo lớp, có rào đón khi điểm thấp | Ảo giác và bỏ sót bằng 0 so với danh sách sự kiện (Chương 6) |
| Chức năng 4 | Hỏi bằng tiếng Việt hoặc tiếng Anh | Bộ phân tích câu hỏi thành bộ lọc, thẻ sửa được | Đúng hoàn toàn 0,855 (câu theo mẫu) và 0,925 (câu diễn đạt lại) |
| Chức năng 5 | Kết quả đúng điều kiện, có bằng chứng | Bộ lọc cứng; chế độ bổ sung có nhãn "gần khớp" | Khẳng định thiếu bằng chứng 0,000 (Chương 6) |
| Phi chức năng 1 | Chạy trên máy cá nhân, dữ liệu không rời máy | Docker Compose, chạy không cần mạng, mô hình chạy trên máy | Mục 5.3 |
| Phi chức năng 2 | Thời gian xử lý chấp nhận được | Suy luận một lần, cơ sở dữ liệu có chỉ mục | Trung vị 3,89 s mỗi bản ghi; truy vấn 0,22 s (⟪tbl:latency⟫) |
| Phi chức năng 3 | Không kết luận ngoài bằng chứng | Danh sách từ cấm G3; không suy ra tội phạm hay tình huống khẩn cấp | Từ cấm bằng 0 với mô tả có ràng buộc |

@@NOTE:Nguồn: số liệu lấy từ Chương 6 và phép đo độ trễ; yêu cầu do nhóm đặt ra từ tình huống giả định.@@

Sản phẩm không đo mức ồn theo dBA, không cảnh báo theo thời gian thực, chưa xử lý âm thanh dạng luồng liên tục, chưa có đăng nhập người dùng nên chưa sẵn sàng đưa lên mạng công khai, và chưa được thử trên bản ghi ngoài hai bộ dữ liệu.

## Công nghệ sử dụng

⟪fig:techstack⟫ xếp các công nghệ theo tầng, từ hạ tầng ở dưới lên giao diện ở trên; các thành phần nói chuyện với nhau qua giao thức HTTP (Hypertext Transfer Protocol).

![](report/gon_figures/t01_tech_stack.png){width=15.5cm}

@@CAP:fig:techstack|Công nghệ của hệ thống theo tầng@@

@@NOTE:Tên và logo sản phẩm là nhãn hiệu của chủ sở hữu tương ứng; nhóm dùng chúng chỉ để nhận diện công nghệ, không hàm ý liên kết hay được xác nhận. Biểu tượng lấy từ Simple Icons 16.38.1 (CC0 1.0), giữ nguyên hình và màu. Python, PostgreSQL và Playwright chỉ ghi tên, theo chính sách nhãn hiệu của chủ sở hữu.@@

Ba lựa chọn cần nói lý do:

- **PostgreSQL với pgvector** thay cho một cơ sở dữ liệu vector riêng, để bộ lọc theo lớp, điều kiện thời gian và xếp hạng vector nằm trong cùng một câu SQL; bộ lọc là ràng buộc cứng mà điểm gần nghĩa không ghi đè được.
- **llama.cpp chạy trên máy** thay cho dịch vụ trên mạng, để âm thanh và câu hỏi không rời máy; llama.cpp còn ép được đầu ra theo ngữ pháp, nhờ vậy bộ phân tích câu hỏi luôn trả JSON đúng lược đồ.
- **Tách hai dịch vụ**: dịch vụ suy luận nạp PyTorch và các mô hình; dịch vụ API không nạp PyTorch, nên khởi động nhanh, kiểm thử được trên máy không có GPU, và lỗi ở mô hình không làm hỏng phần lưu trữ. Một kiểm thử tự động chặn việc API dùng PyTorch.

## Kiến trúc triển khai

Docker Compose chạy ba dịch vụ (cơ sở dữ liệu, suy luận, API kèm giao diện), còn llama.cpp chạy riêng để dùng GPU (⟪fig:architecture⟫). Giao diện chỉ gọi API, và API là điểm điều phối duy nhất: nó gọi dịch vụ suy luận để phân tích âm thanh và nhúng câu hỏi, gọi llama.cpp để phân tích câu hỏi, và đọc ghi kho sự kiện. Quy trình nghiên cứu không chạy khi phục vụ; nó chỉ để lại trọng số và tham số đã khóa.

@@DIAGRAM:architecture@@

@@CAP:fig:architecture|Kiến trúc triển khai@@

@@NOTE:Nguồn: cấu hình Docker Compose, mã các dịch vụ và cấu hình mô hình ngôn ngữ.@@

Dịch vụ suy luận nạp mô hình SED, LBR, bộ sinh mô tả và BGE-M3 một lần khi khởi động; ứng dụng minh họa chạy hệ cơ sở cộng LBR ứng dụng. So với kết quả đã khóa, đầu ra của dịch vụ trên GPU khớp 691 trên 692 sự kiện (lệch không quá 0,2 s). Khi một dịch vụ phụ thuộc chưa sẵn sàng, API trả mã 503 thay vì làm hỏng cả yêu cầu. Danh sách điểm truy cập (*endpoint*) ở Phụ lục B (⟪tbl:api⟫).

## Hai luồng xử lý chính

**Tải lên và phân tích** (⟪fig:uploadflow⟫). API kiểm định dạng, dung lượng và độ dài, rồi tính mã băm SHA-256; tệp đã có trong kho thì trả lại mã bản ghi cũ. Nếu chưa có, dịch vụ suy luận chạy chuỗi xử lý ở ⟪fig:opchain⟫ và trả về dòng thời gian, mô tả, tài liệu truy hồi cùng vector. API ghi năm bảng trong một giao dịch. Nếu bước phân tích hay bước ghi lỗi, API hoàn tác và xóa tệp vừa lưu, nên kho không bao giờ giữ tệp âm thanh thiếu bản ghi.

@@DIAGRAM:uploadflow@@

@@CAP:fig:uploadflow|Luồng tải lên và phân tích@@

@@NOTE:Nguồn: mã dịch vụ API và dịch vụ suy luận.@@

**Hỏi đáp** (theo ba khâu ở ⟪fig:ragflow⟫). API gửi câu hỏi cho llama.cpp kèm lược đồ JSON, nhận về bộ lọc và trả cho giao diện dưới dạng thẻ để người dùng sửa. Khi người dùng bấm tìm, API nhúng câu hỏi bằng BGE-M3 và chạy một câu SQL vừa lọc theo điều kiện vừa xếp hạng theo khoảng cách cosine; ở chế độ bổ sung, chỗ trống được lấp bằng kết quả gần nghĩa. Câu trả lời được ghép tự động từ sự kiện của các bản ghi thỏa bộ lọc, không do mô hình ngôn ngữ viết. Nếu llama.cpp không chạy, người dùng vẫn tự đặt bộ lọc và truy vấn được.

## Kho sự kiện

⟪fig:erd⟫ là sơ đồ thực thể – liên kết của kho, vẽ từ tệp tạo cơ sở dữ liệu theo ký hiệu chân quạ. Kho có bảy bảng; sáu bảng nối về `recordings`, riêng `runs` chỉ lưu hồ sơ các lần chạy. Xóa một bản ghi thì sự kiện, mô tả và tài liệu của nó bị xóa theo. Ba quyết định thiết kế đáng nói:

- bảng `caption_evidence` nối mỗi mô tả với các sự kiện làm căn cứ, nên yêu cầu "bám sát sự kiện" được thể hiện ngay ở tầng lưu trữ;
- bảng tài liệu truy hồi tách khỏi bảng mô tả và mỗi vector ghi phiên bản mô hình nhúng, nên đổi mô hình nhúng không cần sinh lại mô tả;
- bảng sự kiện có một cột cho biết sự kiện đến từ nhãn gốc hay từ dự đoán, nên cùng một kho phục vụ cả đánh giá lẫn ứng dụng.

![](report/gon2_figures/n08_erd.png){width=15.5cm}

@@CAP:fig:erd|Sơ đồ thực thể – liên kết của kho sự kiện@@

@@NOTE:Nguồn: tệp tạo cơ sở dữ liệu db/migrations/001_event_store.sql (PostgreSQL 16 và pgvector; đủ bảy bảng, mọi cột và kiểu dữ liệu).@@

## Giao diện người dùng

Giao diện web có bốn vùng (⟪fig:demo1⟫): thanh trên cùng báo cấu hình mô hình đang phục vụ, cột trái để tải lên và chọn bản ghi, khung giữa hiện bản ghi đang mở, và khung hỏi đáp. Khung bản ghi có thanh phát, sóng âm và dòng thời gian, mỗi lớp một làn, màu theo năm họ lớp; bấm vào một sự kiện, một dòng mô tả hay một trích dẫn đều phát đúng đoạn đó. Dưới mô tả gộp theo lớp là bảng sự kiện với thời điểm và điểm của từng sự kiện. Lịch sử của ứng dụng được gieo sẵn 20 bản ghi chỉ lấy từ tập huấn luyện, phủ đủ 21 lớp; giao diện không hiển thị dữ liệu kiểm tra.

![](report/gon_figures/f03a_demo_upload_timeline.png){width=15.5cm}

@@CAP:fig:demo1|Giao diện: dòng thời gian và mô tả@@

@@NOTE:Nguồn: ảnh chụp giao diện ngày 02/12/2026 ở chế độ chụp (khung 1120 px); bản ghi trong ảnh lấy từ tập huấn luyện.@@

Khung hỏi đáp tách làm hai bước: bấm "Phân tích câu hỏi" để xem bộ lọc hệ thống hiểu được, sửa thẻ nếu cần (đổi lớp, đổi quan hệ thời gian, đổi chỗ hai lớp, thêm điều kiện), rồi mới bấm "Tìm". Lỗi của bộ phân tích vì vậy hiện ra trước mắt người dùng thay vì âm thầm làm sai kết quả.

Câu trả lời hiện thành thẻ theo từng bản ghi (⟪fig:demo2⟫), mỗi thẻ có dòng thời gian thu nhỏ cho thấy điều kiện được thỏa ra sao: ở thẻ đầu, tiếng chim kết thúc 40,3 giây trước khi tiếng còi xe bắt đầu. Bấm vào một khoảng thời gian sẽ phát đúng đoạn đó. Bản ghi gần nghĩa nhưng không thỏa bộ lọc nằm riêng ở cuối.

![](report/gon_figures/f03b_demo_query_evidence.png){width=15cm}

@@CAP:fig:demo2|Giao diện: câu trả lời kèm bằng chứng@@

@@NOTE:Nguồn: ảnh chụp giao diện; câu hỏi "Có tiếng chim trước tiếng còi xe không?" được hiểu thành điều kiện before. Kết quả khớp và gần khớp được tách riêng.@@

## Độ trễ

Độ trễ là thời gian từ lúc tải tệp lên đến lúc có kết quả; hệ số thời gian thực là thời gian xử lý chia cho độ dài âm thanh. Nhóm đo trên CPU với LBR ứng dụng, dùng bản ghi của tập huấn luyện (⟪tbl:latency⟫); với 10 lần đo, phân vị 95% (p95) gần như là giá trị lớn nhất.

@@CAP:tbl:latency|Độ trễ trên CPU@@

@@COLWIDTHS:46,10,22,22@@

@@INCLUDE:report/final_tables/f13_latency.md@@

Phân tích một bản ghi nhanh hơn thời gian thật khoảng 14 lần; đây là số đo trên một máy.

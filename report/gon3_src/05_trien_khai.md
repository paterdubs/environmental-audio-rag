# TRIỂN KHAI HỆ THỐNG

Phương pháp ở Chương 4 chỉ có ích khi người dùng chạy được nó trên bản ghi của mình. Nhóm đóng gói các mô hình đã khóa thành một ứng dụng web chạy trên máy cá nhân: tải bản ghi lên thì nhận dòng thời gian và mô tả; hỏi bằng câu tự nhiên thì nhận các bản ghi thỏa điều kiện, kèm đoạn âm thanh làm bằng chứng. Các sơ đồ trong chương được vẽ từ mã nguồn và tệp cấu hình.

## Tình huống sử dụng và yêu cầu

Nhóm hình dung ba kiểu người dùng; đây là giả định của nhóm, chưa qua phỏng vấn người dùng thật. Một cán bộ quan trắc nhận phản ánh tiếng ồn và cần biết bản ghi vài phút có những nguồn nào, lúc nào, kéo dài bao lâu, mà không phải nghe hết. Một ban quản lý tòa nhà cần tìm khoảng giờ có tiếng nhạc hay tiếng máy trong lịch sử bản ghi. Một nhóm nghiên cứu cảnh âm cần lọc nhiều bản ghi theo lớp, theo thời gian và theo quan hệ trước–sau giữa các sự kiện.

Từ đó có ba tác vụ: tải bản ghi lên rồi đọc dòng thời gian và mô tả; hỏi về lịch sử bằng câu tự nhiên và sửa bộ lọc nếu hệ thống hiểu sai; bấm vào trích dẫn để nghe lại đúng đoạn âm thanh, tác vụ nhóm coi trọng nhất vì người dùng không phải tin vào mô tả. ⟪tbl:requirements⟫ nối năm yêu cầu chức năng và ba yêu cầu phi chức năng với tính năng đáp ứng và bằng chứng đo được.

@@CAP:tbl:requirements|Yêu cầu, tính năng đáp ứng và bằng chứng@@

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

Có những việc sản phẩm không làm: không đo mức ồn theo dBA, không cảnh báo theo thời gian thực, chưa xử lý âm thanh dạng luồng liên tục, chưa có đăng nhập người dùng nên chưa sẵn sàng đưa lên mạng công khai, và chưa được thử trên bản ghi ngoài hai bộ dữ liệu.

## Công nghệ sử dụng

⟪fig:techstack⟫ xếp các công nghệ của hệ thống theo tầng, từ hạ tầng ở dưới lên giao diện ở trên. Các thành phần nói chuyện với nhau qua giao thức HTTP (Hypertext Transfer Protocol). Phiên bản và vai trò của từng công nghệ được liệt kê ở Phụ lục B (⟪tbl:techstack⟫); hình được sinh từ chính bảng đó, nên hai bên luôn cùng một danh sách.

![](report/gon_figures/t01_tech_stack.png){width=15.5cm}

@@CAP:fig:techstack|Công nghệ của hệ thống theo tầng@@

@@NOTE:Tên và logo sản phẩm là nhãn hiệu của chủ sở hữu tương ứng; nhóm dùng chúng chỉ để nhận diện công nghệ, không hàm ý liên kết hay được xác nhận. Biểu tượng lấy từ Simple Icons 16.38.1 (CC0 1.0), giữ nguyên hình và màu. Python, PostgreSQL và Playwright chỉ ghi tên, theo chính sách nhãn hiệu của chủ sở hữu.@@

Ba lựa chọn cần nói lý do. Thứ nhất, nhóm dùng PostgreSQL với tiện ích pgvector thay cho một cơ sở dữ liệu vector riêng. Bộ lọc theo lớp, điều kiện thời gian giữa hai sự kiện và xếp hạng theo vector vì vậy nằm trong cùng một câu SQL, và bộ lọc là ràng buộc cứng mà điểm gần nghĩa không ghi đè được. Thứ hai, mô hình ngôn ngữ chạy trên máy bằng llama.cpp thay cho dịch vụ trên mạng, để âm thanh và câu hỏi không rời máy; llama.cpp còn ép được đầu ra theo một ngữ pháp, nhờ vậy bộ phân tích câu hỏi luôn trả JSON đúng lược đồ. Thứ ba, hệ thống tách hai dịch vụ. Dịch vụ suy luận nạp PyTorch và các mô hình; dịch vụ API không nạp PyTorch, nên khởi động nhanh, kiểm thử được trên máy không có GPU, và lỗi ở mô hình không làm hỏng phần lưu trữ. Một kiểm thử tự động chặn việc dịch vụ API dùng PyTorch.

## Kiến trúc triển khai

⟪fig:architecture⟫ là kiến trúc triển khai: Docker Compose chạy ba dịch vụ (cơ sở dữ liệu, suy luận, API kèm giao diện), còn llama.cpp chạy riêng để dùng GPU. Giao diện chỉ gọi dịch vụ API, và API là điểm điều phối duy nhất: nó gọi dịch vụ suy luận để phân tích âm thanh và nhúng câu hỏi, gọi llama.cpp để phân tích câu hỏi, và đọc ghi kho sự kiện. Quy trình nghiên cứu không chạy khi phục vụ; nó chỉ để lại trọng số và tham số đã khóa.

@@DIAGRAM:architecture@@

@@CAP:fig:architecture|Kiến trúc triển khai của hệ thống@@

@@NOTE:Nguồn: cấu hình Docker Compose, mã các dịch vụ và cấu hình mô hình ngôn ngữ.@@

Dịch vụ suy luận nạp mọi thứ một lần khi khởi động: mô hình SED, tham số ghép sự kiện, LBR, bộ sinh mô tả và BGE-M3. Mặc định dịch vụ chạy hệ cơ sở; ứng dụng minh họa bật thêm LBR ứng dụng, và thanh trên cùng của giao diện cho biết hệ đang chạy có đúng là hệ đã khóa không. Để chắc hệ đang phục vụ đúng là hệ đã đo, nhóm so đầu ra của dịch vụ trên GPU với kết quả đã khóa: với LBR ứng dụng, 691 trên 692 sự kiện lệch không quá 0,2 s; mức khớp trên CPU chưa được đo. Mọi phản hồi của API dùng chung một khuôn gồm `success`, `data`, `error` và `meta`; khi một dịch vụ phụ thuộc chưa sẵn sàng, API trả mã 503 thay vì làm hỏng cả yêu cầu. Danh sách các điểm truy cập (*endpoint*) nằm ở Phụ lục B (⟪tbl:api⟫).

## Hai luồng xử lý chính

Luồng thứ nhất là tải lên và phân tích (⟪fig:uploadflow⟫). API kiểm định dạng, dung lượng và độ dài, rồi tính mã băm SHA-256 của tệp; tệp đã có trong kho thì trả lại mã bản ghi cũ. Nếu chưa có, dịch vụ suy luận chạy chuỗi xử lý ở ⟪fig:opchain⟫ và trả về dòng thời gian, mô tả, tài liệu truy hồi cùng vector của nó. API ghi năm bảng (bản ghi, sự kiện, mô tả, bằng chứng của mô tả, tài liệu truy hồi) trong một giao dịch. Nếu bước phân tích hay bước ghi cơ sở dữ liệu lỗi, API hoàn tác và xóa tệp vừa lưu, nên kho không bao giờ giữ tệp âm thanh thiếu bản ghi.

@@DIAGRAM:uploadflow@@

@@CAP:fig:uploadflow|Luồng tải lên và phân tích một bản ghi@@

@@NOTE:Nguồn: mã dịch vụ API và dịch vụ suy luận.@@

Luồng thứ hai là hỏi đáp (⟪fig:queryflow⟫). API gửi câu hỏi cho llama.cpp kèm lược đồ JSON, nhận về bộ lọc, rồi trả bộ lọc cho giao diện dưới dạng thẻ để người dùng sửa. Khi người dùng bấm tìm, API nhúng câu hỏi bằng BGE-M3 và chạy một câu SQL vừa lọc theo điều kiện vừa xếp hạng theo khoảng cách cosine. Ở chế độ bổ sung, các chỗ còn trống trong danh sách được lấp bằng kết quả gần nghĩa. Câu trả lời được ghép tự động từ sự kiện của các bản ghi thỏa bộ lọc, không do mô hình ngôn ngữ viết; kết quả gần nghĩa chỉ được nêu tên. Nếu llama.cpp không chạy, người dùng vẫn tự đặt bộ lọc và truy vấn được.

@@DIAGRAM:queryflow@@

@@CAP:fig:queryflow|Luồng hỏi đáp: phân tích câu hỏi, truy hồi và trả lời có bằng chứng@@

@@NOTE:Nguồn: mã dịch vụ API, bộ phân tích câu hỏi và kho sự kiện.@@

## Kho sự kiện

⟪fig:erd⟫ là sơ đồ thực thể – liên kết của kho, vẽ trực tiếp từ tệp tạo cơ sở dữ liệu theo ký hiệu chân quạ: đầu có hai vạch nằm ở bảng cha (mỗi dòng con thuộc đúng một dòng cha), đầu chân quạ có vòng tròn nằm ở bảng con (một dòng cha có thể không có hoặc có nhiều dòng con). Kho có bảy bảng; sáu bảng nối về `recordings`, riêng `runs` đứng độc lập vì chỉ lưu hồ sơ các lần chạy. Xóa một bản ghi thì sự kiện, mô tả và tài liệu của nó bị xóa theo. Có ba quyết định thiết kế đáng nói. Bảng `caption_evidence` nối mỗi mô tả với các sự kiện làm căn cứ cho nó, nên yêu cầu "bám sát sự kiện" được thể hiện ngay ở tầng lưu trữ: một mô tả không có dòng bằng chứng nào bị coi là vi phạm. Bảng tài liệu truy hồi tách khỏi bảng mô tả, và mỗi vector ghi phiên bản mô hình nhúng, nên đổi mô hình nhúng không cần sinh lại mô tả. Bảng sự kiện có một cột cho biết sự kiện đến từ nhãn gốc hay từ dự đoán, nên cùng một kho phục vụ được cả đánh giá lẫn ứng dụng minh họa.

![](report/gon2_figures/n08_erd.png){width=15.5cm}

@@CAP:fig:erd|Sơ đồ thực thể – liên kết của kho sự kiện (PostgreSQL 16 và pgvector)@@

@@NOTE:Nguồn: tệp tạo cơ sở dữ liệu db/migrations/001_event_store.sql (đủ bảy bảng, mọi cột và kiểu dữ liệu).@@

## Giao diện người dùng

Giao diện web có bốn vùng (⟪fig:demo1⟫): thanh trên cùng báo cấu hình mô hình đang phục vụ, cột trái để tải lên và chọn bản ghi, khung giữa hiện bản ghi đang mở, và khung hỏi đáp. Khung bản ghi có thanh phát, sóng âm và dòng thời gian, mỗi lớp một làn, màu theo năm họ lớp; bấm vào một sự kiện, một dòng mô tả hay một trích dẫn đều phát đúng đoạn đó. Dưới mô tả gộp theo lớp (mục 4.6) là bảng sự kiện với thời điểm và điểm của từng sự kiện. Lịch sử của ứng dụng minh họa được gieo sẵn 20 bản ghi chỉ lấy từ tập huấn luyện, phủ đủ 21 lớp; giao diện không hiển thị dữ liệu kiểm tra.

![](report/gon_figures/f03a_demo_upload_timeline.png){width=15.5cm}

@@CAP:fig:demo1|Giao diện: thanh trạng thái, danh sách bản ghi, dòng thời gian và mô tả@@

@@NOTE:Nguồn: ảnh chụp giao diện ngày 02/12/2026 ở chế độ chụp (khung 1120 px); bản ghi trong ảnh lấy từ tập huấn luyện.@@

Khung hỏi đáp tách làm hai bước (⟪fig:demochip⟫): bấm "Phân tích câu hỏi" để xem bộ lọc hệ thống hiểu được, sửa thẻ nếu cần (đổi lớp, đổi quan hệ thời gian, đổi chỗ hai lớp, thêm điều kiện), rồi mới bấm "Tìm". Lỗi của bộ phân tích vì vậy hiện ra trước mắt người dùng thay vì âm thầm làm sai kết quả.

![](docs/demo_screenshots/03-filter-chip.png){width=14cm}

@@CAP:fig:demochip|Giao diện: bộ lọc hiện thành thẻ sửa được trước khi truy vấn@@

@@NOTE:Nguồn: ảnh chụp giao diện ngày 02/12/2026.@@

Câu trả lời hiện thành thẻ theo từng bản ghi (⟪fig:demo2⟫), mỗi thẻ có dòng thời gian thu nhỏ cho thấy điều kiện được thỏa ra sao: ở thẻ đầu, tiếng chim kết thúc 40,3 giây trước khi tiếng còi xe bắt đầu. Bấm vào một khoảng thời gian sẽ phát đúng đoạn đó. Bản ghi gần nghĩa nhưng không thỏa bộ lọc nằm riêng ở cuối, không được tính là câu trả lời.

![](report/gon_figures/f03b_demo_query_evidence.png){width=15cm}

@@CAP:fig:demo2|Giao diện: câu trả lời kèm bằng chứng, kết quả khớp và gần khớp tách riêng@@

@@NOTE:Nguồn: ảnh chụp giao diện; câu hỏi "Có tiếng chim trước tiếng còi xe không?" được hiểu thành điều kiện before.@@

## Độ trễ

Nhóm đo độ trễ của ứng dụng minh họa trên CPU với LBR ứng dụng, dùng bản ghi của tập huấn luyện và không tính thời gian khởi động (⟪tbl:latency⟫).

@@CAP:tbl:latency|Độ trễ của ứng dụng minh họa trên CPU@@

@@COLWIDTHS:46,10,22,22@@

@@INCLUDE:report/final_tables/f13_latency.md@@

Phân tích một bản ghi nhanh hơn thời gian thật khoảng 14 lần; p95 của hệ số thời gian thực rơi vào bản ghi ngắn nhất, nơi chi phí cố định chiếm phần lớn. Đây là số đo trên một máy.



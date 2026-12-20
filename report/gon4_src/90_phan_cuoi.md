@@SECTION:body@@

@@HEADING1N:TÀI LIỆU THAM KHẢO@@

@@BIB@@

@@SECTION:refs@@

@@HEADING1N:PHỤ LỤC@@

@@APPENDIX@@

@@HEADING2N:Phụ lục A. Hệ lớp và số sự kiện đa âm@@

Bảng dưới liệt kê 22 lớp, nhãn gốc tương ứng, các lớp con (chỉ có trên DataSEC) và số sự kiện trong bản nhãn đa âm của DataSED. Lớp `wind_turbine` không thuộc 21 lớp của mô hình SED.

@@SPLITTABLE@@

@@CAP:tbl:taxonomy|Hệ lớp âm thanh@@

@@COLWIDTHS:29,21,25,11,14@@

@@INCLUDE:report/tables/m08_taxonomy.md@@

@@HEADING2N:Phụ lục B. Tái lập và nhật ký thí nghiệm@@

Phụ lục này gom các chi tiết mà thân bài chỉ nhắc tới. Thân bài dùng tên có nghĩa cho các hệ; ⟪tbl:codes⟫ cho biết mã tương ứng trong kho mã và tệp kết quả.

@@SPLITTABLE@@

@@CAP:tbl:codes|Tên trong báo cáo và mã nội bộ@@

@@COLWIDTHS:24,14,62@@

| Tên trong báo cáo | Mã | Ghi chú |
|---|---|---|
| Nhánh A, B, C | A, B, C | Ba nhánh của Câu hỏi nghiên cứu 1: học từ đầu; khởi tạo AudioSet; AudioSet rồi DataSEC |
| SED v1, SED v2 | v1, v2 | Hai thế hệ dùng CNN14: v1 nén thời gian 64 lần; v2 nén 8 lần, thêm BiGRU và tăng cường dữ liệu |
| BEATs đóng băng; Frame-MobileNet | T2a; T2b | Hai bộ mã hóa tiền huấn luyện theo khung |
| Ứng viên vòng chọn trước | a–e, f1–f4, g1–g2 | 11 ứng viên của vòng chọn hệ mốc (⟪tbl:s13⟫) |
| Hệ mốc | f2 | Tổ hợp 3 mô hình Frame-MobileNet, cSEBB; khóa ở vòng chọn S13 |
| Hệ cơ sở | B0 | 5 mô hình Frame-MobileNet theo phần dữ liệu, suy luận chồng lấn, cSEBB; hệ cuối của giai đoạn tối ưu |
| LBR chính | LBR V2 | Bộ tinh chỉnh và bộ chấm lại, điểm tối đa F1 theo sự kiện |
| LBR ứng dụng | LBR V3 | Bộ chấm lại dùng nhãn theo giao nhau, điểm "ưu tiên phát hiện" (`recall_first`) |

Về tái lập, mỗi lần chạy ghi một tệp mô tả (manifest) gồm cấu hình, hạt giống ngẫu nhiên, phiên bản mã, mã băm của tập chia, hệ lớp, đặc trưng và tham số ghép sự kiện. Dự đoán thô được lưu thành tệp có mã băm, tách khỏi bước tính chỉ số, nên chọn lại ngưỡng không cần chạy lại mô hình. Mỗi quyết định thiết kế được ghi thành một bản ghi quyết định kiến trúc (Architectural Decision Record – ADR); dự án có 51 ADR. Trước khi viết báo cáo, mọi lần chạy, mô hình gộp và bản lưu trọng số được trích dẫn đã được kiểm sự tồn tại và ghi mã băm SHA-256; không thiếu tệp nào. Mọi lần dùng tập kiểm tra được ghi vào một sổ (⟪tbl:ledger⟫). Một số lượt đánh giá trên tập kiểm tra chạy khi kho mã có tệp chưa lưu vào git, do chính script đánh giá sinh ra; mã và cấu hình không đổi, và các lượt này không được chạy lại.

@@CAP:tbl:ledger|Sổ ghi các lần dùng tập kiểm tra@@

@@INCLUDE:report/final_tables/f07_ledger.md@@

Vì mọi lần chạy đều có manifest, nhóm dựng lại được toàn bộ sổ thí nghiệm mà không cần công cụ theo dõi riêng. Sổ có 218 lần chạy, chia theo giai đoạn ở ⟪fig:history⟫ (Chương 6). Trong 103 lần huấn luyện SED, 99 lần hoàn tất; 4 lần không hoàn tất đều có lý do đã ghi. Khối lượng thực hiện được đếm từ chính kho mã (⟪tbl:workload⟫).

@@CAP:tbl:workload|Khối lượng thực hiện@@

@@COLWIDTHS:34,66@@

@@INCLUDE:report/gon2_tables/f12_workload.md@@

⟪fig:training⟫ là nhật ký huấn luyện năm mô hình của hệ cơ sở, mỗi mô hình ứng với một phần dữ liệu. Hàm mất mát trên phần giữ lại để kiểm ổn định sau khoảng 10 vòng huấn luyện và không tăng trở lại. Bản lưu trọng số được chọn theo độ chính xác trung bình (Average Precision – AP) theo khung, lấy trung bình macro, và rơi vào vòng 15, 23, 25, 26 và 28 trên 30.

![](report/gon_figures/r03_training_curves.png){width=15cm}

@@CAP:fig:training|Nhật ký huấn luyện của hệ cơ sở@@

@@NOTE:Nguồn: nhật ký huấn luyện của năm lần chạy thành viên (mỗi mô hình một phần dữ liệu).@@

⟪tbl:s13⟫ là xếp hạng 11 ứng viên của vòng chọn hệ mốc bằng kiểm chứng chéo trên tập phát triển, cùng kết quả đo một lần trên tập kiểm tra. Thứ hạng trên hai tập không trùng nhau (tương quan hạng Spearman ρ = 0,62, Chương 6).

@@SPLITTABLE@@

@@CAP:tbl:s13|Vòng chọn hệ mốc: tập phát triển và tập kiểm tra@@

@@INCLUDE:docs/thesis/tables/06_s13_ranking_test.md|cols=1,2,4,5,6,7,8,9|best=5+,7+,8+|used=2:^f2$@@

⟪tbl:api⟫ liệt kê các điểm truy cập của hai dịch vụ, sinh bằng cách đọc mã nguồn; nếu mã thêm hoặc bỏ một điểm truy cập mà bảng chưa cập nhật, script báo lỗi.

@@SPLITTABLE@@

@@CAP:tbl:api|Các điểm truy cập HTTP@@

@@COLWIDTHS:11,10,47,32@@

@@INCLUDE:report/final_tables/f16_api.md@@

@@HEADING2N:Phụ lục C. Kết quả theo lớp@@

Bảng dưới là F1 theo lớp của mô hình phân loại DataSEC trên tập kiểm tra; lớp có dưới 10 mẫu kiểm tra chỉ được báo bằng số tuyệt đối. F1 theo lớp của hệ cơ sở và LBR chính ở ⟪fig:perclass⟫ (Chương 6).

@@SPLITTABLE@@

@@CAP:tbl:classperclass|Phân loại DataSEC theo lớp@@

@@INCLUDE:report/tables/m02_classifier_per_class.md@@

@@HEADING2N:Phụ lục D. Phân công công việc và khai báo sử dụng trí tuệ nhân tạo@@

Hai thành viên chia công việc theo nhóm lĩnh vực, khối lượng tương đương. Phạm Hoàng Phát phụ trách dữ liệu, phương pháp (tinh chỉnh biên học được và sinh mô tả có ràng buộc) và đánh giá; Thân Trọng Tính phụ trách mô hình, kho sự kiện, truy hồi và ứng dụng. Cả hai đều đọc, chạy lại và trình bày được mọi phần của đề tài. Các quyết định thiết kế, mọi lần dùng tập kiểm tra và mọi kết luận đều do cả hai cùng duyệt; báo cáo, slide và tài liệu tái lập do cả hai cùng viết. Mã nguồn được lưu từ một tài khoản chung, nên lịch sử git không phản ánh việc phân công này.

@@CAP:tbl:division|Phân công công việc@@

@@COLWIDTHS:50,50@@

| Phạm Hoàng Phát | Thân Trọng Tính |
|---|---|
| Dữ liệu: thu thập, tiền xử lý và chuẩn hóa | Mô hình: xây dựng và huấn luyện mô hình phân loại và SED |
| Dữ liệu: kiểm tra trùng lặp và chia tập | Mô hình: cải thiện các phiên bản SED |
| Phương pháp: phân tích lỗi và xây dựng LBR | Kho sự kiện: PostgreSQL và pgvector |
| Phương pháp: sinh mô tả có ràng buộc bằng ngữ pháp GBNF | Truy hồi: hệ thống RAG và chế độ truy hồi bổ sung |
| Đánh giá: đo mô hình và phân tích kết quả thực nghiệm | Ứng dụng: giao diện và tích hợp hệ thống |
| Thực nghiệm: Câu hỏi nghiên cứu 1 và 2 | Thực nghiệm: Câu hỏi nghiên cứu 3 |

**Khai báo sử dụng trí tuệ nhân tạo.** Nhóm dùng trợ lý lập trình dựa trên mô hình ngôn ngữ lớn (Claude của Anthropic và Codex của OpenAI) để hỗ trợ viết, rà soát và kiểm thử mã nguồn, tra cứu và tóm tắt tài liệu, soạn bản nháp và biên tập câu chữ của báo cáo. Các quyết định thiết kế, việc dùng tập kiểm tra và các kết luận do nhóm quyết định; mọi số liệu do script trong kho mã sinh ra từ kết quả đã lưu và chạy lại được; mọi trích dẫn được nhóm đối chiếu với nguồn gốc. Nhóm chịu trách nhiệm toàn bộ nội dung khóa luận. Mô hình Qwen3.5-9B ở Chương 4 là một thành phần của hệ thống được nghiên cứu, không phải công cụ dùng để viết báo cáo.

@@PAGEBREAK@@

@@HEADING1N:NHẬT KÍ LÀM VIỆC@@

**Đề tài:** Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG

**Giảng viên hướng dẫn (GVHD):** TS. Huỳnh Công Bằng, TS. Nguyễn Minh Hạnh

**Ngày bắt đầu:** 22/09/2026

@@SPLITTABLE@@

@@COLWIDTHS:9,11,11,13,40,16@@

| Tuần | Từ ngày | Đến ngày | Ngày báo cáo GVHD | Tóm tắt công việc đã thực hiện | Nhận xét của GVHD |
|---|---|---|---|---|---|
| 1 | 22/09 | 28/09 | 26/09 | Tải và kiểm tệp nén DataSEC, DataSED; kiểm kê và đối chiếu hệ lớp; tìm bản trùng ba tầng, nghe duyệt 35 cặp nghi trùng giữa hai bộ, khóa tập chia; huấn luyện mô hình phân loại DataSEC; SED v1 ba nhánh A, B, C cho Câu hỏi nghiên cứu 1 | |
| 2 | 29/09 | 03/10 | 04/10 | Cài F1 theo sự kiện, PSDS và bootstrap; mô tả bám sát sự kiện và bộ đo (Câu hỏi nghiên cứu 2); kho sự kiện và truy hồi (Câu hỏi nghiên cứu 3); SED v2; chọn hệ mốc trên tập phát triển, đo một lần trên tập kiểm tra (29/09); dịch vụ suy luận, API, giao diện; báo cáo giữa kỳ | |
| 3 | 04/10 | 10/10 | 10/10 | Sửa báo cáo giữa kỳ theo góp ý; phân tích lỗi của hệ mốc (bỏ sót, lệch biên, lỗi dữ liệu huấn luyện); lập kế hoạch tối ưu SED; sàng lọc trên tập phát triển: suy luận chồng lấn, sửa dữ liệu huấn luyện, mô hình mới; chọn trên dự đoán ngoài mẫu vòng 1 | |
| 4 | 11/10 | 17/10 | 17/10 | Chọn trên dự đoán ngoài mẫu vòng 2; chốt hệ cơ sở theo luật ghi trước, đo một lần trên tập kiểm tra (14/10); thử gán nhãn theo thời gian cho DataSEC bằng mô hình (không qua sàng lọc) | |
| 5 | 18/10 | 24/10 | 24/10 | Phân tích kết quả hệ cơ sở theo lớp và theo loại lỗi; so với hệ mốc bằng bootstrap ghép cặp; tra văn liệu về SED nhiều nguồn và cách chấm theo sự kiện; viết Chương 2 và Chương 3 của báo cáo | |
| 6 | 25/10 | 31/10 | 31/10 | Chuyển dịch vụ suy luận sang hệ cơ sở (suy luận chồng lấn, gộp năm mô hình); kiểm kết quả phục vụ khớp kết quả đã đo; thêm kiểm thử cho API và kho sự kiện; viết phần SED và hậu xử lý của Chương 4 | |
| 7 | 01/11 | 07/11 | 07/11 | Thiết kế bốn hướng thử thêm (thêm lần huấn luyện, chưng cất tri thức, cửa sổ 20 s, tăng cường âm lượng và dải tần) và ghi trước luật chọn; chạy sàng lọc trên tập phát triển; viết Chương 5 | |
| 8 | 08/11 | 14/11 | 14/11 | Đánh giá bốn hướng thử thêm (không hướng nào vượt hệ cơ sở); chẩn đoán lỗi ngoài mẫu, đề xuất LBR, ghi trước và đo một lần trên tập kiểm tra (10/11); chạy lại Câu hỏi nghiên cứu 2, 3 trên LBR; đo lại PSDS; tra văn liệu cho các đóng góp | |
| 9 | 15/11 | 21/11 | 21/11 | Viết Chương 6 và Chương 7 từ số đã khóa; dựng bảng và hình bằng script; làm slide bảo vệ; đóng băng mô hình và kết quả (18/11); đọc chéo toàn bộ báo cáo | |
| 10 | 22/11 | 28/11 | 28/11 | Rà soát trước khi nộp; thêm chế độ truy hồi bổ sung và mô tả gộp vào ứng dụng; đo độ trễ ứng dụng minh họa, chụp lại ảnh giao diện; viết bản báo cáo tinh gọn; hoàn thiện bản nộp | |

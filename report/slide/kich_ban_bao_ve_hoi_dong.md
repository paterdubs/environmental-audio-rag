# Kịch bản bảo vệ khóa luận trước hội đồng

> Sinh tự động bởi `scripts.build_defense_slides` từ `report/slide_bao_ve_hoi_dong.pptx`; sửa nội dung trong mã dựng, không sửa tay tệp này.

## Slide 1

Mở đầu (30 giây, Phát). Kính chào thầy cô trong hội đồng. Nhóm em gồm Phạm Hoàng Phát và Thân Trọng Tính, dưới sự hướng dẫn của thầy Huỳnh Công Bằng, xin trình bày khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".
Bài trình bày khoảng 25 phút, gồm sáu phần. Em (Phát) trình bày giới thiệu, dữ liệu và phương pháp; bạn Tính trình bày kết quả, hệ thống và kết luận.

## Slide 2. Nội dung trình bày và kết quả chính

(45 giây, Phát) Bài trình bày gồm sáu phần như bên trái. Trước khi vào chi tiết, nhóm nêu kết quả chính ngay từ đầu.
Bên phải là luận điểm của khóa luận: trong hệ thống này, độ đúng của mô tả và câu trả lời phụ thuộc chủ yếu vào bước phát hiện sự kiện, cụ thể là độ phủ sự kiện. Sáu con số dưới là bằng chứng chính: LBR nâng F1 theo sự kiện từ 0,1806 lên 0,2965; cấu hình ứng dụng đạt độ phủ 0,8203; mô tả có ràng buộc không ảo giác so với danh sách sự kiện; chế độ truy hồi bổ sung cao hơn ở cả bốn kho; thêm DataSEC không giúp SED; và ứng dụng chạy được trên CPU.

## Slide 3. Vì sao: mức ồn trung bình không cho biết nguồn, lúc nào, bao lâu

(1 phút, Phát) Giám sát tiếng ồn ngoài trời thường chỉ có mức ồn trung bình. Con số đó cho biết ồn đến đâu, nhưng không cho biết ồn từ đâu: hai đêm cùng mức ồn có thể do xe cộ hoặc công trường.
Ở Việt Nam, QCVN 26:2025/BNNMT, có hiệu lực từ 14/11/2025, đặt giới hạn theo loại nguồn, khung giờ và thời gian phát ra tiếng ồn; ví dụ công trường ở khu vực A, B, C là 65, 60, 50 dBA. Ba yếu tố đó chính là "nguồn nào, lúc nào, bao lâu", tức đầu ra của hệ thống. Bảng dưới là ánh xạ nhóm đề xuất từ lớp âm thanh sang hạng mục nguồn.
Nhóm nói rõ giới hạn ngay từ đầu: hệ thống không đo dBA, nên chỉ là công cụ sàng lọc, không phải bằng chứng vi phạm.

## Slide 4. Bài toán: một bản ghi dài cho ba đầu ra kiểm chứng được

(1 phút, Phát) Đầu vào là một bản ghi âm dài, như bản ghi S-0009 của tập phát triển ở bên trái: sóng âm, phổ log-mel và nhãn gốc với tiếng chim, sấm, máy bay, xe chạy qua, có lúc chồng nhau.
Hệ thống cho ba đầu ra. Thứ nhất là dòng thời gian sự kiện: lớp, thời điểm bắt đầu, kết thúc và độ tin cậy. Thứ hai là câu mô tả chỉ được viết từ dòng thời gian, nên máy kiểm tra được. Thứ ba là câu trả lời cho câu hỏi về lịch sử bản ghi, kèm bằng chứng là mã bản ghi và khoảng thời gian.
Bài toán khó vì bốn lý do ở hàng dưới. Và một điểm nhóm giữ suốt khóa luận: mô tả khớp với dự đoán chưa có nghĩa là đúng với âm thanh, nếu bước phát hiện sai thì mô tả sai theo.

## Slide 5. Bảy mục tiêu, ba câu hỏi nghiên cứu và phạm vi

(1 phút, Phát) Từ bài toán, nhóm đặt bảy mục tiêu ở bên trái, từ chuẩn bị dữ liệu đến ứng dụng web.
Ba câu hỏi nghiên cứu ở bên phải. Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp SED không; phép so đúng là nhánh C với nhánh B, vì cả hai đều dùng AudioSet, so với nhánh A học từ đầu sẽ trộn tác dụng của tiền huấn luyện nói chung. Câu hỏi 2: ràng buộc mô tả giảm ảo giác bao nhiêu. Câu hỏi 3: truy hồi kết hợp lọc và ngữ nghĩa so với từng thành phần.
Phạm vi: xử lý theo lô; mô tả chỉ nói về nguồn âm, không suy ra tình huống như tội phạm hay khẩn cấp, vì dữ liệu không có cơ sở cho các kết luận đó.

## Slide 6. Văn liệu: phần đã có và phần đề tài làm thêm

(1 phút, Phát) Nhóm đã tra văn liệu cho từng phần và đọc toàn văn các nguồn trích. Cột giữa là công trình gần nhất, cột phải là phần nhóm dùng hoặc làm thêm.
Ba điểm đáng chú ý. Về ghép biên, cSEBB của Ebbers đã có, và Schmid 2026 sửa biên ngay khi huấn luyện; LBR của nhóm sửa biên sau mô hình nên không cần huấn luyện lại. Về ảo giác, đã có ECHO và TAC, nên chỉ số của nhóm là mở rộng. Về RAG, LA-RAG đã lưu sự kiện trong SQL; nhóm không thấy điều kiện quan hệ giữa hai sự kiện trong công trình đó, nên bổ sung bốn điều kiện.
Vì vậy nhóm không khẳng định "lần đầu"; trong phạm vi tra cứu, chưa có công trình nào báo kết quả SED theo sự kiện trên DataSED.

## Slide 7. Chỉ số: F1 theo sự kiện đòi biên khớp, độ phủ chỉ hỏi có phát hiện

(1 phút 15 giây, Phát) Vì kết quả phụ thuộc nhiều vào cách đo, nhóm giải thích chỉ số trước. Hình trái là ví dụ dựng tay: một sự kiện tham chiếu từ 2 đến 8 giây và bốn dự đoán. Dự đoán A khớp cả hai cách đo. Dự đoán B có điểm bắt đầu lệch quá dung sai 0,2 giây: F1 theo sự kiện tính là sai hoàn toàn, nhưng độ phủ vẫn tính là đã phát hiện. Dự đoán C bị cắt đôi, cũng vậy. D bỏ sót thì sai ở cả hai.
Chỉ số chính là F1 theo sự kiện với dung sai 0,2 giây, báo cả micro và macro; nhóm chọn hệ bằng micro vì luật chọn đã ghi trước bằng micro. Bên cạnh là F1 theo đoạn 1 giây, độ phủ sự kiện và PSDS. Mọi so sánh có khoảng tin cậy bootstrap ghép cặp; khoảng chứa 0 thì nhóm không gọi là cải thiện.

## Slide 8. Hai bộ dữ liệu: lớp lệch mạnh, độ dài sự kiện trải ba bậc

(1 phút, Phát) Nhóm dùng hai bộ dữ liệu công bố năm 2025 của cùng một nhóm tác giả, giấy phép CC BY-NC-SA 4.0 nên nhóm không phát hành trọng số. Mọi thống kê đo trực tiếp từ tệp tải về: bản DataSEC nhóm dùng có 5.048 tệp, khác 4.292 tệp trong bài báo vì lỗi thừa tệp ở lớp Music, được sửa ở bản 4 sau khi dữ liệu đã khóa.
DataSEC gồm các đoạn rời để phân loại, rất lệch: voices và music chiếm 57,5%, nên khi huấn luyện nhóm lấy mẫu cân bằng lớp. DataSED gồm 717 bản ghi dài có nhãn mạnh, 4.034 sự kiện đa âm thuộc 21 lớp. Hình phải cho thấy độ dài sự kiện trải từ dưới 1 giây đến vài trăm giây. Điều này giải thích một phần vì sao F1 theo sự kiện thấp: lệch 0,2 giây ở một sự kiện dài vẫn bị tính sai hoàn toàn.

## Slide 9. Hai bộ chung tác giả: kiểm trùng ba tầng trước khi huấn luyện

(1 phút 15 giây, Phát) Hai bộ dữ liệu cùng tác giả và cùng lĩnh vực, nên nhóm giả định chúng có thể chung bản ghi gốc cho tới khi đo được điều ngược lại. Dữ liệu đi qua năm cổng D0 đến D4; cổng sau chỉ chạy khi cổng trước đạt.
Cổng quan trọng nhất là D3, tìm trùng ở ba tầng. Tầng 3 so dấu vân MFCC theo từng giây; ngưỡng được chọn bằng dữ liệu: cặp dương thấp nhất 1,0000, cặp âm cao nhất 0,9205, nên ngưỡng trùng đặt ở 0,95 và vùng 0,85 đến 0,95 được nghe lại bằng tai.
Kết quả xác nhận rủi ro: ba nhóm trùng giữa hai bộ, ví dụ Sirens-0046 và S-0233 giống nhau tuyệt đối trên 35 giây. Nhóm nghe tay 35 cặp, cuối cùng loại 11 đoạn DataSEC khỏi dữ liệu tiền huấn luyện.

## Slide 10. Tập chia khóa bằng mã băm; nhãn thiếu và độ nhất quán của nhãn

(1 phút, Phát) Đơn vị chia là nhóm trùng, không phải từng tệp, nên các tệp giống nhau luôn nằm cùng một tập. Cổng D4 kiểm năm điều kiện; nhóm còn thử ngược để chắc cổng không đạt một cách rỗng: bỏ danh sách loại trừ thì điều kiện thứ năm thất bại đúng ở tệp Sirens-0046. Sau đó hai tập chia được khóa bằng SHA-256.
Hai phát hiện về nhãn. Một, 14 bản ghi wind_turbine không có nhãn đa âm; nhóm không chia lại mà chỉ chấm trên bản ghi có nhãn, nên tập kiểm tra còn 139 bản ghi. Hai, DataSED có 8 cặp bản ghi giống hệt được gán nhãn hai lần. Coi một lần gán là dự đoán của lần kia thì F1 theo sự kiện chỉ 0,5785. Nhóm dùng con số này làm mức tham chiếu khi đọc kết quả SED.

## Slide 11. Quy tắc đánh giá: chọn ngoài mẫu, khóa bằng git, đo kiểm tra một lần

(1 phút, Phát) Quy tắc đánh giá là phần nhóm giữ chặt nhất. Tập kiểm tra chỉ dùng để đo cấu hình đã khóa: lựa chọn được lưu vào git trước khi sinh dự đoán kiểm tra, mỗi cấu hình chỉ đo một lần, và mọi lượt dùng tập kiểm tra được ghi sổ, tổng 42 lượt cho SED.
Trong quá trình làm, nhóm thấy chọn trên tập phát triển 134 bản ghi quá nhiễu: tương quan hạng giữa tập phát triển và tập kiểm tra chỉ 0,62, và ngưỡng riêng từng lớp giảm 39 đến 48% khi sang tập kiểm tra. Vì vậy nhóm gộp tập huấn luyện và tập phát triển có nhãn thành 564 bản ghi, chia 5 phần như lưới bên trái; mỗi bản ghi được dự đoán bởi mô hình chưa học nó. Mọi ứng viên sau đó được so trên cùng các dự đoán ngoài mẫu này.

## Slide 12. Tổng quan hệ thống: huấn luyện ngoại tuyến và hai luồng phục vụ

(1 phút, Phát) Đây là toàn bộ hệ thống trên một hình. Phần trên là quy trình huấn luyện và đánh giá, chạy một lần trên máy có GPU: chuẩn bị dữ liệu, tìm trùng và chia tập, huấn luyện Frame-MobileNet, chọn tham số cSEBB và học LBR trên dự đoán ngoài mẫu, rồi đo trên tập kiểm tra đúng một lần.
Phần dưới là phục vụ. Người dùng chỉ làm việc với giao diện web, mọi yêu cầu đi qua dịch vụ API. Có hai luồng: phân tích một bản ghi tải lên, từ log-mel đến vector BGE-M3 lưu vào kho sự kiện; và hỏi đáp, trong đó câu hỏi được llama.cpp chuyển thành bộ lọc, kho truy hồi theo bộ lọc và độ gần nghĩa, rồi trả lời kèm bằng chứng.
Nguyên tắc xuyên suốt: tham số được chọn ngoại tuyến rồi khóa, nên đổi điểm vận hành không cần huấn luyện lại.

## Slide 13. Chuỗi phép tính: từ tín hiệu âm thanh đến câu trả lời

(1 phút, Phát) Hình này viết lại luồng xử lý thành chuỗi phép tính, kèm kích thước dữ liệu ở mỗi bước. Mỗi cửa sổ 10 giây gồm 160.000 mẫu được đổi thành log-mel 128 dải và 1.000 khung 10 mili giây. Năm mô hình Frame-MobileNet cho đặc trưng bước 40 mili giây, đưa về 21 lớp; xác suất của năm mô hình được lấy trung bình, rồi các cửa sổ được ghép theo trọng số tam giác thành ma trận xác suất của cả bản ghi.
cSEBB tách ma trận thành các hộp sự kiện; LBR đọc xác suất quanh mỗi biên để dời biên và chấm lại điểm. Dòng thời gian được viết thành mô tả theo mẫu bằng hai ngôn ngữ, nhúng bằng BGE-M3. Khi hỏi, câu hỏi thành bộ lọc, kho trả 10 bản ghi thỏa bộ lọc gần nghĩa nhất; nếu chưa đủ 10 thì chế độ bổ sung lấp chỗ trống.

## Slide 14. Năm thế hệ SED: mỗi bước sửa một nguyên nhân đã đo được

(1 phút, Phát) SED đi qua năm thế hệ, mỗi thế hệ sửa một nguyên nhân đã đo. SED v1 dùng CNN14, nhưng mạng này nén trục thời gian 64 lần, mỗi quyết định ứng với khoảng 0,64 giây. SED v2 chỉ nén 8 lần, thêm BiGRU và tăng cường dữ liệu. Sau đó nhóm thử hai bộ mã hóa tiền huấn luyện theo khung, BEATs và Frame-MobileNet; Frame-MobileNet thắng và trở thành bộ mã hóa của hệ mốc.
Hệ cơ sở dùng năm mô hình theo năm phần dữ liệu, suy luận cửa sổ chồng nhau, chọn trên dự đoán ngoài mẫu. Bốn hướng thử thêm sau đó đều không vượt hệ cơ sở. Bước tăng lớn nhất đến từ LBR, là bước hậu xử lý, không phải mô hình mới.

## Slide 15. Chẩn đoán lỗi: mô hình đã nghe thấy, hộp bị mất ở bước ghép

(1 phút 15 giây, Phát) Trước khi thử thêm mô hình, nhóm đếm lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu, không dùng tập kiểm tra. Hệ chỉ khớp đúng 592 trên 3.294 sự kiện tham chiếu. Trong 2.702 sự kiện bị bỏ sót, 1.477 sự kiện không có hộp cùng lớp nào chồng lên; nhưng 789 trong số đó, tức 53%, mô hình vẫn cho xác suất từ 0,9 trở lên. Nghĩa là mô hình đã nghe thấy, chỉ là hộp bị loại ở bước ghép.
Thêm 872 sự kiện có hộp nhưng lệch biên, phần lớn ở biên đầu. Hình phải cho thấy lệch có hướng: lớp kéo dài như tàu hỏa, máy bay phản lực bị mở sớm khoảng 1,5 giây, còn lớp ngắn như kính vỡ nằm trong dung sai. Một lỗi có hệ thống như vậy có thể học để sửa, và đó là ý tưởng của LBR.

## Slide 16. LBR: hai bộ học nhỏ sửa biên và chấm lại từng hộp

(1 phút 15 giây, Phát) LBR là bước hậu xử lý gồm hai mô hình cây tăng cường gradient nhỏ của scikit-learn. Bộ tinh chỉnh nhận đặc trưng của từng hộp, như điểm, độ dài, lớp và đường xác suất quanh biên, rồi dự đoán nên dời biên bao nhiêu. Bộ chấm lại nhận đặc trưng cùng độ dời đó và ước lượng xác suất hộp đúng; hộp được giữ nếu vượt ngưỡng.
Vì học và chấm trên cùng dữ liệu, nhóm dùng học chéo lồng nhau: mô hình áp lên phần k chỉ học trên bốn phần còn lại. Từ cùng bộ học có hai cấu hình ngưỡng: LBR chính tối đa F1 theo sự kiện, là kết quả chính; LBR ứng dụng tối đa độ phủ với độ chính xác theo giao nhau ít nhất 0,6.
Bảng phải: trên dự đoán ngoài mẫu, cách đơn giản như ngưỡng riêng từng lớp hay dịch biên đồng loạt gần như không giúp; LBR chính đạt 0,3332, và vẫn tăng khi áp lên tổ hợp ba lần huấn luyện khác.

## Slide 17. Mô tả bám sát: ba ràng buộc kiểm được bằng máy, bốn cách sinh

(1 phút 15 giây, Phát) Bộ sinh mô tả chỉ nhận danh sách sự kiện, không nhận âm thanh. Mỗi mô tả phải thỏa ba ràng buộc G1 đến G3, đều có kiểm thử tự động: chỉ nhắc lớp có trong danh sách, mỗi lần nhắc có bằng chứng, và không có từ về nguyên nhân hay mức nguy hiểm.
Câu hỏi 2 so bốn cách sinh. Cách ràng buộc dùng ngữ pháp GBNF sinh lại cho từng bản ghi, nên mô hình chỉ có thể nhắc lớp có trong danh sách theo đúng thứ tự thời gian. Vì vậy "không ảo giác" của cách này là do cấu tạo; điều cần đo là cái giá, tức bỏ sót.
Ví dụ bên phải là mô tả theo mẫu của hệ mốc trên S-0009: hợp lệ theo G1 đến G3, nhưng so với nhãn gốc thì đặt máy bay sai chỗ và bỏ qua bốn sự kiện. Đây là khoảng cách giữa bám sát dự đoán và đúng với âm thanh. Ứng dụng dùng mô tả theo lớp, mỗi lớp một dòng, có nhãn rào đón khi điểm thấp.

## Slide 18. Truy hồi: kho sự kiện SQL, bốn điều kiện thời gian, bốn chế độ

(1 phút 15 giây, Phát) Phần cuối của phương pháp là truy hồi. Sự kiện được lưu có cấu trúc trong PostgreSQL với pgvector, để bộ lọc, điều kiện thời gian và xếp hạng vector nằm trong một câu SQL. Hàng trên là bốn điều kiện quan hệ giữa hai sự kiện a và b: trước, sau, chồng nhau và nằm trong. Mỗi điều kiện được viết một lần bằng SQL và một lần bằng Python để tính mức liên quan từ nhãn gốc, có kiểm thử bảo đảm hai cách cho cùng kết quả.
Có bốn chế độ, minh họa ở bên trái: chỉ lọc, chỉ ngữ nghĩa, kết hợp, và bổ sung. Chế độ bổ sung xuất phát từ phân tích lỗi trên tập kiểm tra, nên định nghĩa được ghi trước, kiểm trên tập phát triển rồi mới đo kiểm tra một lần.
Câu hỏi tự nhiên được mô hình ngôn ngữ chuyển thành bộ lọc JSON, hiện thành thẻ để người dùng sửa. Đánh giá dùng bộ 100 câu truy vấn chọn theo nhãn tập huấn luyện. Em xin chuyển lời cho bạn Tính trình bày kết quả.

## Slide 19. Phân loại DataSEC: macro-F1 0,8466 trên 22 lớp cấp trên

(45 giây, Tính) Em xin trình bày kết quả. Trước hết là mô hình phân loại trên DataSEC: macro-F1 0,8466 trên 22 lớp cấp trên của tập kiểm tra, tỷ lệ đúng 0,9135. Ở lớp con, nếu chỉ tính các lớp có ít nhất 10 mẫu kiểm tra thì macro-F1 là 0,8453. Nhóm cũng báo nguyên văn một kết quả âm tính: hiệu chuẩn nhiệt độ làm ECE tăng chứ không giảm.
Bảng phải đặt kết quả cạnh các kết quả đã công bố, chỉ để thấy bối cảnh, không xếp hạng, vì phiên bản dữ liệu, tập đo và cách chia khác nhau; đặc biệt nhóm chia theo nhóm trùng sau khi kiểm rò rỉ.

## Slide 20. Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được

(1 phút, Tính) Câu hỏi 1: huấn luyện thêm trên DataSEC có giúp SED không. Vì huấn luyện SED không cho kết quả giống hệt nhau giữa các lần chạy, nhóm trả lời bằng nhiều lần chạy cho mỗi nhánh, với cả hai thế hệ SED. Ở cả hai, hiệu C trừ B âm nhẹ và khoảng tin cậy chứa 0; p của kiểm định Welch là 0,2336 và 0,6965.
Hình trái cho thấy dao động giữa các lần huấn luyện lớn ngang hoặc lớn hơn hiệu giữa hai nhánh. Ngược lại, tiền huấn luyện nói chung giúp rõ: nhánh A học từ đầu chỉ đạt 0,0360.
Kết luận: không có bằng chứng DataSEC cải thiện F1 theo sự kiện. Đây là kết quả âm tính, và nhóm nói rõ nó không loại trừ một lợi ích nhỏ hơn cận trên khoảng tin cậy.

## Slide 21. SED v1 → v2: độ phân giải thời gian là nút thắt đầu tiên

(1 phút, Tính) Vì sao F1 theo sự kiện của thế hệ đầu thấp? Chẩn đoán trên tập phát triển cho hai nguyên nhân. Thứ nhất, CNN14 ra quyết định theo khối khoảng 0,64 giây, nên kể cả nhận dạng hoàn hảo thì F1 tối đa chỉ 0,6294, đường xanh bên trái. Thứ hai, trong 886 sự kiện, chỉ 112 khớp, 417 đúng lớp nhưng lệch biên, 357 bị bỏ sót.
SED v2 sửa độ phân giải. Hình phải là thí nghiệm bỏ từng thay đổi: quay về nén 64 lần làm F1 giảm 0,0840, còn bỏ tăng cường dữ liệu hay đổi trọng số không tách được khỏi dao động. Trên tập kiểm tra, v2 hơn v1 +0,0536, khoảng tin cậy không chứa 0.

## Slide 22. Chọn hệ: tập phát triển xếp hạng kém → chọn trên dự đoán ngoài mẫu

(1 phút, Tính) Đây là lý do nhóm đổi cách chọn hệ. Hình trái: 11 ứng viên của vòng chọn hệ mốc; trục ngang là tập phát triển, trục dọc là tập kiểm tra; tương quan hạng chỉ 0,62. Ứng viên hạng tư trên tập phát triển lại cao nhất trên tập kiểm tra, 0,1817, nhưng nhóm không chọn lại, vì chọn lại theo tập kiểm tra chính là tinh chỉnh trên tập kiểm tra.
Từ đó nhóm chọn trên dự đoán ngoài mẫu của 564 bản ghi. Hệ cơ sở được chọn theo cách này. Hình phải đặt mọi ứng viên khác cạnh hệ cơ sở: bảy hướng thay hoặc tổ hợp mô hình đều nằm trong nhiễu; chỉ các biến thể LBR ở dưới cùng vượt rõ.

## Slide 23. LBR trên tập kiểm tra: +0,1159, khoảng tin cậy không chứa 0

(1 phút, Tính) Tập kiểm tra được mở một lần cho các cấu hình đã khóa. LBR chính đạt F1 theo sự kiện micro 0,2965 và macro 0,2356, so với 0,1806 và 0,1366 của hệ cơ sở. Hiệu micro là +0,1159, khoảng tin cậy không chứa 0, và cùng hướng với kết quả ngoài mẫu +0,0990. Sự nhất quán giữa hai lần đo độc lập này là bằng chứng chống quá khớp mạnh hơn bất kỳ lượt đo đơn lẻ nào.
Theo lớp, LBR tăng ở 15 trong 20 lớp, mạnh nhất ở các lớp kéo dài bị mở sớm, đúng như chẩn đoán. Ba lớp đứng ở 0 cho thấy giới hạn: mô hình gốc không sinh hộp đúng lớp thì LBR không sửa được. Trên 19 lớp của bối cảnh đô thị Việt Nam, LBR chính đạt 0,3120.

## Slide 24. Đánh đổi: LBR chính khớp biên hơn nhưng không bắt thêm sự kiện

(1 phút 15 giây, Tính) LBR có đánh đổi. Bảng phải: LBR chính có F1 theo sự kiện cao nhất ở cả dung sai 0,2 giây và 1 giây, và PSDS-1 tăng. Nhưng F1 theo đoạn giảm từ 0,7260 xuống 0,5965, PSDS-2 giảm, và độ phủ sự kiện còn giảm nhẹ. Tức là LBR chính đặt biên khớp hơn và bỏ hộp yếu, chứ không phát hiện thêm sự kiện thật.
LBR ứng dụng đi hướng ngược lại: 668 hộp cho 740 sự kiện chuẩn, độ phủ 0,8203, đổi lại độ chính xác theo giao nhau thấp hơn. Hình trái là S-0009: LBR ứng dụng bắt được tiếng chim và sấm, nhưng cũng thêm quạ không có trong nhãn và vẫn sót xe chạy qua.
Một lưu ý về PSDS: chỉ số này phụ thuộc lưới ngưỡng; với lưới ban đầu, 542 hộp của LBR không bao giờ được tính, nên mọi so sánh PSDS dùng chung lưới log.

## Slide 25. F1 theo sự kiện khoảng 0,30 là cao hay thấp?

(1 phút, Tính) Một con số F1 khoảng 0,30 đứng riêng thì khó đọc, nên nhóm đặt cạnh hai mốc. Mốc thứ nhất là độ đồng thuận giữa hai lần gán nhãn trên 8 cặp bản ghi của chính DataSED: 0,5785 với dung sai 0,2 giây. LBR chính đạt khoảng 51% mức đó; nhưng theo đoạn 1 giây, hệ cơ sở đạt khoảng 98%. Nghĩa là nhận dạng có hay không trong từng giây đã gần mức đồng thuận, còn định vị biên là nút thắt. Đây không phải khẳng định ngang người, vì mẫu chỉ 8 cặp và đo trên các bản ghi khác nhau.
Mốc thứ hai là DCASE. PSDS của đề tài cùng cỡ các hệ cơ sở DCASE trên DESED, nhưng DESED là đoạn 10 giây, phần lớn tổng hợp, nên nhóm không viết là tương đương.

## Slide 26. Câu hỏi 2: ràng buộc loại lỗi của bộ sinh, cái giá là bỏ sót

(1 phút, Tính) Câu hỏi 2 so bốn cách sinh trên cùng danh sách sự kiện của bốn hệ SED, trên tập kiểm tra. Ba kết quả. Một, cách theo mẫu cho 0 ở mọi chỉ số, chứng tỏ bộ đo không báo lỗi giả trên mô tả đúng. Hai, viết tự do hiếm khi bịa nguồn âm, chỉ 0,005 đến 0,022, nhưng hay thêm bối cảnh, tỷ lệ 0,259 đến 0,403, và gọi tên quá cụ thể. Hai cách có ràng buộc đưa các lỗi này về 0.
Ba, cái giá của ràng buộc là bỏ sót, tăng khi danh sách dày: 0,081 với LBR ứng dụng. Cách ràng buộc cộng phủ giữ bỏ sót bằng 0. Vì câu ràng buộc gần như câu theo mẫu, ứng dụng dùng luôn mô tả theo mẫu.

## Slide 27. So với nhãn gốc, mô tả vẫn bỏ sót 34–42% lớp có thật: lỗi do SED

(1 phút, Tính) "Không ảo giác so với dự đoán" chưa có nghĩa là đúng với âm thanh. Nhóm chấm lại chính các mô tả đã sinh trên tập phát triển, lần này so với nhãn gốc, không gọi lại mô hình ngôn ngữ. Hình trái: chấm rỗng là so với dự đoán, chấm đặc là so với nhãn gốc. Ở hệ mốc, hệ cơ sở và LBR chính, mọi cách sinh bỏ sót 34 đến 42% số lớp có thật. Chênh lệch giữa các cách sinh nhỏ hơn nhiều chênh lệch giữa các hệ SED. Vậy độ đúng của mô tả chủ yếu do SED quyết định.
Nhóm cũng đo chính bộ đo, hình phải: lỗi trong 21 lớp bị bắt gần hết, nhưng nguồn âm ngoài hệ lớp chỉ bắt 62%, nên ảo giác của cách tự do là cận dưới. Nhãn "độ tin cậy thấp" của mô tả theo lớp có mang thông tin: mệnh đề có nhãn này chỉ đúng 17 trên 98 lần.

## Slide 28. Câu hỏi 3: kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho độ phủ thấp

(1 phút 15 giây, Tính) Câu hỏi 3, trên tập kiểm tra với bộ lọc chuẩn, bốn kho dựng từ bốn hệ SED. Với ba kho đầu, chế độ kết hợp thấp hơn chế độ chỉ ngữ nghĩa từ 0,075 đến 0,111, khoảng tin cậy không chứa 0; hình phải cho thấy hiệu âm không do vài câu ngoại lai: ở kho hệ mốc, kết hợp thua 49 câu, thắng 15 câu. Riêng kho LBR ứng dụng thì đảo lại, và trả lời được 95 trên 97 câu.
Nhưng chế độ chỉ ngữ nghĩa không tôn trọng điều kiện: chỉ khoảng 27% kết quả của nó thỏa bộ lọc, so với 1,000 của kết hợp. Câu trả lời không bao giờ khẳng định thiếu bằng chứng. Điểm đáng chú ý nhất: LBR chính tăng F1 khoảng 1,6 lần mà truy hồi gần như không đổi. Truy hồi phụ thuộc vào việc sự kiện nào được phát hiện, không vào độ khớp biên.

## Slide 29. Vì sao: bộ lọc loại nửa số cặp liên quan; chế độ bổ sung bù lại

(1 phút, Tính) Vì sao kết hợp thua? Không phải xếp sai, mà trả quá ít kết quả. Hình trái đếm 705 cặp câu truy vấn và bản ghi liên quan: ở kho hệ cơ sở, 349 cặp bị bộ lọc loại vì SED không dự đoán đủ lớp và quan hệ trong câu truy vấn; ở kho LBR ứng dụng còn 127, đúng như dự đoán từ độ phủ cao hơn. Bộ phân tích câu hỏi chỉ đổi kết quả ở 4 đến 12 câu, nhỏ hơn nhiều phần do SED.
Từ đó nhóm thêm chế độ bổ sung: giữ danh sách kết hợp, lấp chỗ trống bằng kết quả gần nghĩa. Định nghĩa được ghi trước, không có tham số. Hình phải: cao hơn cả hai chế độ gốc ở cả bốn kho, mọi khoảng tin cậy dương. Cái giá là chỉ 29 đến 57% kết quả thỏa bộ lọc, nên giao diện tách riêng phần gần khớp và câu trả lời chỉ khẳng định trên phần thỏa bộ lọc.

## Slide 30. Luận điểm: mô tả và truy hồi đi theo độ phủ sự kiện, không theo F1

(1 phút, Tính) Các kết quả ghép thành một luận điểm. Biểu đồ có bốn cột cho ba hệ. Cột đầu là F1 theo sự kiện: LBR chính cao nhất. Nhưng ba cột sau, độ phủ sự kiện, nDCG của truy hồi kết hợp và số câu trả lời được, đều xếp cùng thứ tự: LBR ứng dụng cao nhất, còn LBR chính gần như bằng hệ cơ sở.
Lý do ở hàng dưới: bộ sinh có ràng buộc và bộ lọc cứng chỉ làm việc trên sự kiện đã lưu. Cái gì SED bỏ sót thì mô tả và câu trả lời cũng bỏ sót. Điều này giải thích kết quả thoạt nhìn trái chiều: chỉ số chính tăng mà truy hồi không tăng. Hướng cải tiến có tác dụng là tăng độ phủ, ở SED hoặc ở bước truy hồi.

## Slide 31. Hệ thống: ba dịch vụ chạy cục bộ, API không nạp PyTorch

(1 phút, Tính) Phần 5 là hệ thống. Yêu cầu gồm năm chức năng và ba phi chức năng, trong đó quan trọng nhất là chạy trên máy cá nhân và không kết luận ngoài bằng chứng. Hình trái là công nghệ theo tầng; ba lựa chọn chính: PostgreSQL với pgvector để lọc, điều kiện thời gian và xếp hạng vector nằm trong một câu SQL; llama.cpp chạy mô hình ngôn ngữ trên máy; và API không nạp PyTorch, suy luận tách thành dịch vụ riêng.
Hai luồng ở bên phải. Luồng tải lên kiểm định dạng, kích thước, độ dài; tệp đã có thì trả lại mã cũ; năm bảng được ghi trong một giao dịch, lỗi thì hoàn tác. Luồng hỏi đáp phân tích câu hỏi thành bộ lọc mà người dùng sửa được; nếu không có llama.cpp, vẫn dùng bộ lọc thủ công được.

## Slide 32. Giao diện và thời gian xử lý trên CPU

(1 phút, Tính) Đây là giao diện. Màn hình chính có dòng thời gian với sóng âm và các làn gom theo họ lớp, mô tả mỗi câu một dòng, và bảng sự kiện. Khi hỏi, câu hỏi được tách thành các thẻ bộ lọc mà người dùng sửa được trước khi tìm; câu trả lời có chip thời gian, bấm là nghe đúng đoạn đó, và phần gần khớp để riêng.
Thời gian đo trên CPU với 10 bản ghi của tập huấn luyện dài từ 3,4 đến 179,6 giây: trung vị 3,89 giây cho một lần tải lên và phân tích, hệ số thời gian thực 0,072; truy vấn 0,221 giây. Nhóm cũng kiểm hệ đang phục vụ đúng là hệ đã đo: 691 trên 692 sự kiện trùng trên GPU.

## Slide 33. Trả lời ba câu hỏi nghiên cứu và mức đạt bảy mục tiêu

(1 phút 15 giây, Tính) Phần 6, kết luận. Câu hỏi 1: thêm DataSEC không tạo khác biệt đo được. Câu hỏi 2: ràng buộc loại các lỗi của bộ sinh, cái giá là bỏ sót, và so với nhãn gốc thì lỗi còn lại do SED. Câu hỏi 3: lọc cứng luôn đúng điều kiện nhưng xếp hạng bị chặn bởi độ phủ sự kiện; chế độ bổ sung khắc phục được. Về SED, LBR chính là cải thiện lớn nhất, có đánh đổi.
Bên phải là mức đạt bảy mục tiêu. Hai mục chỉ đạt một phần: SED mới khoảng 51% mức đồng thuận giữa hai lần gán nhãn, và truy hồi kết hợp chưa thắng chỉ ngữ nghĩa ở ba kho. Ứng dụng đạt nhưng chưa có đăng nhập và chưa thử với người dùng thật.

## Slide 34. Đóng góp, hạn chế và hướng phát triển

(1 phút, Tính) Sáu đóng góp, mỗi đóng góp đi kèm giới hạn của nó. Nhóm nói rõ: đóng góp 1 có được nhờ cấu tạo ngữ pháp; đóng góp 2 và 3 là áp dụng và mở rộng các công trình đã có; đóng góp 6 là quy trình của dự án chứ không phải phương pháp mới. Đóng góp có số đo rõ nhất là LBR.
Hạn chế lớn nhất là tập kiểm tra nhỏ và chưa có dữ liệu thu tại Việt Nam. Vì vậy hướng phát triển đầu tiên là thử thực địa; sau đó kiểm LBR trên bộ dữ liệu khác, và nếu muốn đi tới bài toán quy chuẩn tiếng ồn thì phải ghép với máy đo mức âm, vì hệ thống hiện chỉ trả lời nguồn âm nào, lúc nào.

## Slide 35

(15 giây, Tính) Tóm lại một câu: mô tả và câu trả lời đúng đến đâu là do SED phát hiện được bao nhiêu sự kiện. Nhóm em xin cảm ơn thầy cô trong hội đồng đã lắng nghe, và xin được nghe câu hỏi cùng góp ý.

## Slide 36. F1 theo lớp: hệ cơ sở và LBR chính, tập kiểm tra

Phụ lục: dùng khi được hỏi lớp nào được lợi từ LBR. Tăng mạnh nhất ở lớp kéo dài bị mở sớm; hai lớp giảm là music và propeller_aircrafts; ba lớp đứng ở 0.

## Slide 37. PSDS phụ thuộc lưới ngưỡng; vì sao PSDS-2 giảm

Phụ lục: dùng khi được hỏi vì sao PSDS-2 giảm khi F1 theo sự kiện tăng. PSDS tính trên cả dải ngưỡng; lưới ngưỡng và tham số alpha_st đều ảnh hưởng.

## Slide 38. Bộ phân tích câu hỏi và nDCG@10 theo nhóm câu truy vấn

Phụ lục: dùng khi được hỏi về bộ phân tích câu hỏi. Lỗi của nó ảnh hưởng ít hơn nhiều so với lỗi của SED; giao diện cho người dùng sửa thẻ bộ lọc.

## Slide 39. 11 ứng viên vòng chọn hệ mốc: tập phát triển và tập kiểm tra

Phụ lục: dùng khi được hỏi về vòng chọn hệ mốc. Lựa chọn được commit trước khi mở tập kiểm tra.

## Slide 40. Mô hình dữ liệu và các điểm cuối API

Phụ lục: dùng khi được hỏi về cơ sở dữ liệu và API. Mỗi bản ghi có sự kiện, mô tả, tài liệu và vector; truy vấn ghép lọc, điều kiện thời gian và vector trong một câu SQL.

## Slide 41. Sổ ghi các lượt mở tập kiểm tra và sổ đăng ký lần chạy

Phụ lục: dùng khi được hỏi nhóm có tinh chỉnh trên tập kiểm tra không. Sổ ghi đủ từng lượt; lựa chọn được commit trước khi mở.

## Slide 42. Khối lượng công việc và đường huấn luyện

Phụ lục: dùng khi được hỏi về khối lượng. Số đếm từ lịch sử git và cây mã nguồn, không chép tay.

## Slide 43. Hệ 22 lớp và số sự kiện đa âm trong DataSED

Phụ lục: dùng khi được hỏi về hệ lớp. 22 lớp cấp trên; DataSEC có thêm 28 lớp con.

## Slide 44. Phân công công việc

Phụ lục: dùng khi được hỏi về phân công. Mỗi mảng có một người phụ trách chính và một người kiểm chéo.

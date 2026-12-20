# DỮ LIỆU

Kết quả trên tập kiểm tra chỉ có nghĩa khi dữ liệu kiểm tra chưa từng lọt vào lúc huấn luyện. Vì hai bộ dữ liệu cùng một nhóm tác giả, phần lớn chương này nói về cách nhóm kiểm và khóa dữ liệu.

## Hai bộ dữ liệu

DataSEC và DataSED được công bố trên Zenodo theo giấy phép Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA 4.0) và được mô tả trong một bài báo trên *Scientific Data* [@fredianelli2025environmental]. Giấy phép cấm dùng thương mại, nên dự án không phát hành trọng số mô hình.

Nhóm đo mọi thống kê trực tiếp từ tệp tải về, vì bài báo và dữ liệu không khớp: bản DataSEC nhóm dùng (bản 3) có 5.048 tệp, bài báo mô tả 4.292 tệp, do lỗi thừa tệp ở lớp Music được sửa ở bản 4.

- **DataSEC**: 5.048 tệp WAV đơn kênh 44,1 kHz, tổng 23,71 giờ. Mỗi tệp là một đoạn ngắn mang một nhãn lấy từ cây thư mục: 22 lớp cấp trên, và 28 lớp con thuộc 10 trong số đó. Phân bố rất lệch: `voices` (1.900 tệp, 37,6%) và `music` (1.001 tệp, 19,8%) chiếm 57,5%, lớp nhỏ nhất chỉ có 50 tệp. Vì vậy khi huấn luyện, nhóm lấy mẫu cân bằng giữa các lớp.
- **DataSED**: 717 bản ghi WAV 44,1 kHz, tổng 18,68 giờ, trung bình khoảng 94 s mỗi bản ghi. Bản nhãn đa âm có 4.034 sự kiện thuộc 21 lớp, dài từ 0,41 s đến 296,5 s, trung vị 5,8 s. Đây là chuẩn đánh giá chính, vì môi trường thật thường có nhiều nguồn cùng lúc.

## Các lớp âm thanh

Hệ lớp có 22 lớp, đặt tên tiếng Anh dạng `snake_case` và ánh xạ một–một từ nhãn gốc (Phụ lục A, ⟪tbl:taxonomy⟫). Phân loại trên DataSEC dùng cả 22 lớp; SED trên DataSED dùng 21 lớp, vì `wind_turbine` không có trong bản nhãn đa âm.

Hai lớp gộp `sirens_and_alarms` và `thunder_fireworks_gunshot` chứa nhiều nguồn khác nhau, mà DataSED chỉ có nhãn ở cấp gộp, nên mô tả phải giữ đúng mức mơ hồ: viết "âm thanh giống sấm, pháo hoa hoặc tiếng súng", không viết "một tiếng súng".

⟪fig:dataprofile⟫ cho thấy mất cân bằng lớp ở cả hai bộ: ở DataSEC, số tệp theo lớp trải từ 50 (`cat_fights_and_moans`) đến 1.900 (`voices`).

![](report/gon_figures/r01_data_profile.png){width=15cm}

@@CAP:fig:dataprofile|Phân bố lớp của hai bộ dữ liệu@@

@@NOTE:Nguồn: data_profile_20261008_lf.json.@@

Độ dài sự kiện cũng chênh lệch mạnh (⟪fig:duration⟫): trung vị theo lớp từ 1,5 s (`horn`) đến 38,0 s (`propeller_aircrafts`). Với một lượt máy bay dài 38 s, lúc bắt đầu chỉ cần lệch quá 0,2 s là F1 theo sự kiện tính là sai.

![](report/gon_figures/r02_event_duration.png){width=14cm}

@@CAP:fig:duration|Độ dài sự kiện theo lớp@@

@@NOTE:Nguồn: data_profile_20261008_lf.json; tập huấn luyện, thang log; đường đứt nét là dung sai 0,2 s của F1 theo sự kiện.@@

## Quy trình chuẩn bị dữ liệu

Quy trình gồm năm cổng kiểm tra nối tiếp, D0 đến D4; cổng sau chỉ chạy khi cổng trước đạt (⟪fig:pipeline⟫).

@@DIAGRAM:pipeline@@

@@CAP:fig:pipeline|Quy trình chuẩn bị dữ liệu D0–D4@@

@@NOTE:Nguồn: tệp kiểm kê, báo cáo kiểm trùng và hai tập chia đã khóa (đọc khi dựng báo cáo).@@

- **D0** kiểm mã băm MD5 (MD5 Message-Digest Algorithm) của tệp nén và đối chiếu cây nhãn với hệ lớp; cả hai bộ đều khớp.
- **D1** ghi thông tin và mã băm SHA-256 (Secure Hash Algorithm, 256 bit) của từng tệp, rồi trích sẵn phổ log-mel.
- **D2** chuyển nhãn DataSED thành bảng sự kiện; nhãn gốc không bao giờ bị sửa.
- **D3** tìm bản trùng (trình bày dưới đây).
- **D4** chia tập và kiểm tập chia.

D3 là cổng quan trọng nhất cho Câu hỏi nghiên cứu 1, vì hai bộ cùng tác giả có thể chung bản ghi gốc. D3 có ba tầng: tầng 1 so mã băm của tệp; tầng 2 so mã băm của tín hiệu sau khi đưa về cùng định dạng; tầng 3, chạy cả giữa hai bộ, so "dấu vân tay" âm học (chuỗi hệ số cepstral thang mel, Mel-Frequency Cepstral Coefficients – MFCC, theo từng giây) bằng độ tương đồng cosine trên đoạn chồng nhau dài nhất. Nhờ vậy tầng 3 bắt được cả một đoạn DataSEC cắt ra từ một bản ghi DataSED dài hơn.

Ngưỡng của tầng 3 chọn trên 24 cặp giống hệt nhau và 5.000 cặp ngẫu nhiên khác lớp: cặp giống thấp nhất đạt 1,0000, cặp ngẫu nhiên cao nhất chỉ 0,9205. Từ đó, cặp chồng nhau từ 3 s trở lên được coi là trùng khi độ tương đồng từ 0,95, và được đưa vào danh sách nghe lại khi nằm trong khoảng 0,85 đến 0,95 (⟪tbl:leakage⟫).

@@CAP:tbl:leakage|Kết quả kiểm trùng (D3) và kiểm tập chia (D4)@@

@@INCLUDE:docs/thesis/tables/02_leakage_d3_d4.md@@

Rủi ro hóa ra có thật. Có ba nhóm trùng giữa hai bộ, trong đó hai cặp có độ tương đồng 1,000000 trên đoạn chồng nhau dài 35 s và 13 s, như `Sirens-0046` của DataSEC với `S-0233` của DataSED (⟪fig:duppair⟫). Nếu không có D3, nhánh C có thể đã được tiền huấn luyện trên chính bản ghi S-0233 của tập phát triển.

![](report/gon2_figures/n03_duplicate_pair.png){width=15.5cm}

@@CAP:fig:duppair|Cặp trùng S-0233 và Sirens-0046@@

@@NOTE:Nguồn: hai tệp WAV gốc, tập chia DataSED và danh sách loại trừ đã khóa (đọc khi dựng hình).@@

Ngoài ra, 35 cặp giữa hai bộ rơi vào vùng nghe lại và được nhóm duyệt tay (10 trùng, 1 không chắc, 24 khác nhau). Kết quả là 11 đoạn DataSEC (0,2179%) bị loại khỏi dữ liệu tiền huấn luyện; cộng với 119 đoạn trùng ngay trong DataSEC, tổng số đoạn bị loại là 130.

D4 chia tập theo nhóm trùng, nên các tệp giống nhau luôn nằm cùng một tập: DataSED chia 60/20/20 theo bản ghi, DataSEC chia 70/15/15 theo lớp (⟪tbl:split⟫).

@@CAP:tbl:split|Tập chia đã khóa của hai bộ dữ liệu@@

@@INCLUDE:docs/thesis/tables/01_data_split.md@@

Trước khi khóa, D4 kiểm năm điều kiện (không nhóm trùng nào nằm ở hai tập, lớp nào cũng có mẫu ở mỗi tập…); cả hai bộ đạt 5/5, và khi thử bỏ danh sách loại trừ thì cổng thất bại đúng ở tệp `Sirens-0046.wav`. Tập chia được khóa bằng SHA-256.

## Nhãn thiếu và độ nhất quán của nhãn

Bản nhãn đa âm chỉ phủ 703/717 bản ghi; 14 bản ghi lớp `wind_turbine` không có nhãn đa âm nhưng vẫn nằm trong tập chia. Vì tập chia đã khóa, nhóm chỉ chấm trên bản ghi có nhãn: tập phát triển còn 134 và tập kiểm tra còn 139 bản ghi. Một số kết quả cũ của SED v1 và SED v2 chấm trên cả 142 bản ghi kiểm tra; báo cáo ghi rõ khi trích.

DataSED còn có 8 cặp bản ghi giống hệt nhau được gán nhãn hai lần, nhờ đó đo được độ nhất quán của chính nhãn: chỉ 67/94 biên lệch không quá 0,2 s, và F1 theo sự kiện giữa hai lần gán là 0,5785. Như vậy dung sai 0,2 s của chỉ số chặt hơn độ nhất quán của chính người gán nhãn; báo cáo gọi 0,5785 là mức đồng thuận quan sát, không coi đó là trần tuyệt đối.

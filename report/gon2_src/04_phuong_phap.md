# PHƯƠNG PHÁP

Dữ liệu đi qua hệ thống theo một đường cố định: tệp âm thanh thành sự kiện, sự kiện thành mô tả, rồi sự kiện và mô tả vào kho để trả lời câu hỏi. Các mục dưới đây đi theo đúng đường đó; mục cuối nói cách đánh giá từng phần.

## Luồng xử lý tổng thể

⟪fig:opchain⟫ là chuỗi phép tính của hệ đang phục vụ, kèm kích thước dữ liệu ở mỗi bước. Tệp âm thanh được đổi về đơn kênh 16 kHz và cắt thành các cửa sổ 10 s, trượt mỗi bước 5 s. Mỗi cửa sổ gồm 160.000 mẫu $x$, được đổi thành phổ log-mel $X$ gồm 128 dải và 1.000 khung 10 ms. Mô hình Frame-MobileNet thứ $k$, ký hiệu $f_k$, cho chuỗi đặc trưng $H_k$ với bước 40 ms; một lớp tuyến tính đưa về 21 lớp, và mỗi bước được lặp bốn lần để trở lại khung 10 ms. Xác suất của năm mô hình được lấy trung bình, rồi các cửa sổ chồng nhau được ghép theo trọng số tam giác thành ma trận xác suất $P$ của cả bản ghi.

cSEBB tách $P$ thành các hộp sự kiện (lớp, lúc bắt đầu, lúc kết thúc, điểm); LBR dời biên và chấm lại điểm của từng hộp. Kết quả là dòng thời gian sự kiện, được viết thành mô tả song ngữ và ghép thành tài liệu $d$ của bản ghi. Khi hỏi, câu hỏi $q$ được đổi thành bộ lọc $F$, và kho trả về 10 bản ghi thỏa $F$ gần nghĩa nhất với $q$. Như ở ⟪fig:overview⟫, hộp vàng nhạt là bước có tham số học được, hộp xám là phép tính cố định.

![](report/gon_figures/o02_operation_chain.png){width=15.5cm}

@@CAP:fig:opchain|Chuỗi phép tính của hệ đang phục vụ, từ tín hiệu âm thanh đến câu trả lời, kèm kích thước dữ liệu ở mỗi bước@@

@@NOTE:Nguồn: thông số đọc từ mã, cấu hình và manifest của hệ đang phục vụ (hệ cơ sở cộng LBR ứng dụng). k: mô hình thứ k trong tổ hợp; T: số khung 10 ms của bản ghi; ε: dung sai thời gian của điều kiện.@@

Mọi tham số của bước ghép sự kiện (ngưỡng, cSEBB, LBR) được chọn ngoại tuyến rồi khóa lại, nên có thể đổi điểm vận hành mà không huấn luyện lại mô hình. Báo cáo dùng bốn tên cho các hệ SED chính (⟪tbl:systems⟫); mã nội bộ tương ứng nằm ở Phụ lục B.

@@CAP:tbl:systems|Bốn hệ SED chính được so sánh trong báo cáo@@

@@COLWIDTHS:22,78@@

| Tên | Là gì |
|---|---|
| Hệ mốc | Tổ hợp 3 mô hình Frame-MobileNet, ghép sự kiện bằng cSEBB; được khóa ở vòng chọn trước, giữ làm mốc so sánh |
| Hệ cơ sở | Tổ hợp 5 mô hình Frame-MobileNet (mỗi phần dữ liệu một mô hình), suy luận cửa sổ chồng nhau, cSEBB; là hệ SED cuối cùng trước LBR |
| LBR chính | Hệ cơ sở cộng LBR, cấu hình cho F1 theo sự kiện cao nhất; là kết quả chính của báo cáo |
| LBR ứng dụng | Hệ cơ sở cộng LBR, cấu hình ưu tiên độ phủ sự kiện (ít bỏ sót); dùng trong ứng dụng minh họa |

## Mô hình phân loại trên DataSEC

Mô hình phân loại vừa là bước giữa của nhánh C trong Câu hỏi nghiên cứu 1, vừa đáp ứng mục tiêu (2). Mô hình gồm bộ mã hóa CNN14 khởi tạo từ trọng số AudioSet [@kong2020panns] và hai đầu ra, một cho 22 lớp cấp trên và một cho 28 lớp con. Hàm mất mát có thêm một số hạng phạt việc đoán lớp con không thuộc lớp cấp trên đã đoán; hệ số của số hạng này (0,5) được chọn trên tập phát triển theo luật đặt trước. Vì `voices` và `music` chiếm 57,5% dữ liệu, huấn luyện dùng lấy mẫu cân bằng lớp.

## Mô hình phát hiện sự kiện (SED)

Mô hình SED dự đoán xác suất của 21 lớp tại từng khung trên cửa sổ 10 s. Hàm mất mát là entropy chéo nhị phân (*binary cross-entropy*), có trọng số cho khung có sự kiện vì khung có sự kiện ít hơn nhiều. Mô hình được làm lại qua nhiều thế hệ; mỗi thế hệ sửa một nguyên nhân lỗi đã đo được ở thế hệ trước.

SED v1 phục vụ Câu hỏi nghiên cứu 1 với ba nhánh dùng cùng tập chia, cùng số vòng huấn luyện (*epoch*) và cùng cách cắt cửa sổ. Nhánh A là một mạng CRNN nhỏ học từ đầu; nhánh B và C dùng CNN14, B khởi tạo từ AudioSet, C từ bộ mã hóa của mô hình phân loại DataSEC. Về sau nhóm phát hiện bản CNN14 trong mã của nhóm (gộp thời gian ở cả sáu khối) nén trục thời gian 64 lần, mỗi quyết định ứng với khoảng 0,64 s; riêng điều này đã chặn F1 theo sự kiện ở 0,6294 kể cả khi nhận dạng hoàn hảo (Chương 6). SED v2 sửa đúng nguyên nhân đó thay vì dò siêu tham số: chỉ nén thời gian 8 lần (80 ms mỗi khung), thêm BiGRU hai lớp, huấn luyện 30 vòng, tăng cường dữ liệu bằng cắt cửa sổ ngẫu nhiên, mixup và FilterAugment.

Thế hệ tiếp theo dùng bộ mã hóa tiền huấn luyện theo khung, độ phân giải 40 ms, với trọng số lấy từ kho mã kèm bài của Schmid và cộng sự [@schmid2025effective]: BEATs [@chen2022beats] đóng băng, chỉ học phần đầu ra, và Frame-MobileNet [@morocutti2025tradeoffs] khoảng 3 triệu tham số, huấn luyện tiếp toàn bộ. Frame-MobileNet nhận sóng âm 16 kHz và tự tính phổ log-mel 128 dải bên trong mô hình; đặc trưng 64 dải mel trích sẵn ở Chương 3 chỉ dùng cho SED v1 và v2. Frame-MobileNet là bộ mã hóa của hệ mốc và hệ cơ sở.

Huấn luyện SED không cho kết quả giống hệt nhau giữa các lần chạy, kể cả cùng hạt giống ngẫu nhiên (*seed*). Vì vậy mỗi cấu hình được huấn luyện nhiều lần, và ứng viên là trung bình xác suất của các mô hình (tổ hợp mô hình, *ensemble*).

Cách chọn hệ thống cũng thay đổi giữa chừng. Ban đầu nhóm chọn bằng kiểm chứng chéo 5 phần trên tập phát triển (134 bản ghi), và vòng chọn này khóa hệ mốc. Cách này hóa ra quá nhiễu: ba ứng viên vượt vòng sàng lọc trên tập phát triển đều thua khi đo lại trên dữ liệu lớn hơn. Nhóm chuyển sang chọn trên dự đoán ngoài mẫu của 564 bản ghi có nhãn thuộc tập huấn luyện và tập phát triển: dữ liệu chia 5 phần, mỗi bản ghi được dự đoán bởi mô hình không học trên nó, và hai ứng viên được so bằng bootstrap ghép cặp. Hệ được chọn theo cách này là hệ cơ sở: 5 mô hình Frame-MobileNet (mỗi phần một mô hình), bỏ khỏi tập huấn luyện các bản ghi thiếu nhãn, suy luận cửa sổ chồng nhau và ghép bằng cSEBB. Bốn hướng thử thêm sau đó (thêm lần huấn luyện, chưng cất tri thức, cửa sổ 20 s, tăng cường âm lượng và dải tần) đều không vượt nó.

## Tinh chỉnh biên học được (LBR)

Phân tích lỗi trên dự đoán ngoài mẫu của hệ cơ sở (⟪fig:fnbreakdown⟫) cho thấy hệ chỉ khớp đúng 592 trong 3.294 sự kiện tham chiếu. Trong 2.702 sự kiện bị bỏ sót, 1.477 không có hộp dự đoán cùng lớp nào chồng lên. Nhưng 789 trong số đó (53%) có xác suất lớn nhất từ 0,9 trở lên: mô hình đã nghe thấy, chỉ là hộp bị loại ở bước ghép. Thêm 872 sự kiện có hộp cùng lớp nhưng lệch biên, phần lớn ở biên đầu (656). Như vậy mô hình nhận ra khá nhiều sự kiện; chỗ hỏng nằm ở biên hộp sau bước ghép.

![](report/gon_figures/r05_fn_breakdown.png){width=15cm}

@@CAP:fig:fnbreakdown|Phân loại 2.702 sự kiện bị hệ cơ sở bỏ sót trên dự đoán ngoài mẫu, và xác suất lớn nhất của mô hình trong các sự kiện không có hộp cùng lớp@@

@@NOTE:Nguồn: lbr_diagnosis_20261109.json (564 bản ghi của tập huấn luyện và tập phát triển; không dùng tập kiểm tra).@@

Độ lệch biên đầu có hướng và khác nhau theo lớp (⟪fig:onsetbias⟫): lớp ngắn như `glass_breaking` hay `horn` nằm trong dung sai, còn lớp kéo dài như `train` và `jet_aircrafts` bị đoán sớm, trung vị khoảng −1,5 s. Độ lệch có hệ thống như vậy có thể học để sửa mà không huấn luyện lại mô hình SED; đó là ý tưởng của LBR.

![](report/gon_figures/c11_onset_bias.png){width=15.5cm}

@@CAP:fig:onsetbias|Trung vị độ lệch thời điểm bắt đầu theo lớp của hệ cơ sở trên dự đoán ngoài mẫu; cột đỏ là lớp lệch ra ngoài dung sai 0,2 s@@

@@NOTE:Nguồn: lbr_diagnosis_20261109.json; tính trên các sự kiện khớp 1–1 cùng lớp.@@

LBR là bước hậu xử lý gồm hai mô hình cây tăng cường gradient, học trên dự đoán ngoài mẫu (⟪fig:lbr⟫). Bộ tinh chỉnh dự đoán độ dời của lúc bắt đầu và lúc kết thúc cho từng hộp. Bộ chấm lại nhận đặc trưng của hộp cùng độ dời vừa dự đoán, rồi ước lượng xác suất hộp đó đúng; hộp được giữ nếu điểm vượt ngưỡng. Cả hai được học bằng học chéo lồng nhau, nên không mô hình nào được áp lên phần dữ liệu nó đã học.

@@DIAGRAM:lbr@@

@@CAP:fig:lbr|Hai bộ học của LBR và cách học chéo lồng nhau@@

@@NOTE:Nguồn: mã bước LBR trong ml/postprocessing.@@

LBR có hai cấu hình dùng chung bộ tinh chỉnh. Ở LBR chính, bộ chấm lại học theo tiêu chí khớp của F1 theo sự kiện, và ngưỡng được chọn cho F1 theo sự kiện cao nhất; đây là kết quả chính của báo cáo. Ở LBR ứng dụng, bộ chấm lại học theo tiêu chí giao nhau: hộp được coi là đúng khi chồng lên một sự kiện thật cùng lớp ít nhất 10% thời lượng của cả hộp lẫn sự kiện. Ngưỡng của nó được chọn cho độ phủ sự kiện cao nhất với độ chính xác theo giao nhau không dưới 0,6 (mục 2.2.3), tức ưu tiên không bỏ sót. LBR ứng dụng được đề ra sau khi xem kết quả chọn trên dự đoán ngoài mẫu, nên không dùng làm số chính; nó được khóa trước khi đo trên tập kiểm tra, là cấu hình của ứng dụng minh họa và được báo cạnh các hệ khác ở Câu hỏi nghiên cứu 2 và 3.

## Từ xác suất đến sự kiện trong hệ thống

Từ sau Câu hỏi nghiên cứu 1, bước ghép cơ bản (mục 2.3) dùng một ngưỡng chung cho mọi lớp, chọn bằng kiểm chứng chéo, vì ngưỡng riêng từng lớp bị quá khớp tập phát triển (Chương 6); số của Câu hỏi nghiên cứu 1 với SED v1 vẫn dùng ngưỡng riêng từng lớp chọn trên tập phát triển. Hai giới hạn độ dài luôn suy từ tập huấn luyện. Hệ mốc và hệ cơ sở thay bước này bằng cSEBB, do nhóm tự cài đặt theo bài báo [@ebbers2024sound]: ở mỗi thời điểm, thuật toán so xác suất trung bình ngay trước và ngay sau; chỗ tăng mạnh nhất mở sự kiện, chỗ giảm mạnh nhất đóng sự kiện, còn ngưỡng chỉ quyết định giữ hay bỏ. Cửa sổ 10 s không chồng nhau làm sự kiện ở mép cửa sổ bị cắt đôi, nên hệ cơ sở trượt cửa sổ mỗi 5 s và lấy trung bình xác suất theo trọng số tam giác, để khung gần mép có trọng số thấp hơn.

## Sinh mô tả bám sát sự kiện

Bộ sinh mô tả chỉ nhận danh sách sự kiện, không nhận âm thanh hay thông tin bối cảnh. Mỗi mô tả phải thỏa ba ràng buộc, đều có kiểm thử tự động:

- G1: mọi nguồn âm được nhắc đều thuộc danh sách sự kiện.
- G2: mỗi lần nhắc đều gắn với một sự kiện làm bằng chứng.
- G3: không có từ về nguyên nhân, ý định, bối cảnh hay mức nguy hiểm, như *emergency*, *crime*, *intruder*.

Danh sách rỗng được mô tả là "không phát hiện sự kiện thuộc các lớp mục tiêu", không phải "bản ghi im lặng".

Câu hỏi nghiên cứu 2 so bốn cách sinh trên cùng một danh sách sự kiện, lặp lại cho cả bốn hệ SED:

- Theo mẫu: câu cố định điền từ danh sách sự kiện; bám sát theo thiết kế, dùng để kiểm tra bộ đo.
- Tự do: mô hình ngôn ngữ Qwen3.5-9B chạy trên máy bằng llama.cpp, viết không ràng buộc.
- Ràng buộc: cùng mô hình và lời nhắc, nhưng bị giới hạn bằng ngữ pháp (mục 2.7). Ngữ pháp chỉ cho phép một câu liệt kê một phần các sự kiện theo thứ tự thời gian, với tên nguồn âm lấy từ từ điển và thời điểm lấy đúng từ sự kiện; mô hình chỉ còn chọn nhắc sự kiện nào và dừng ở đâu.
- Ràng buộc + phủ: như trên, nhưng bắt buộc nhắc sự kiện đầu tiên của mỗi lớp, nên không bỏ sót lớp.

Với ngữ pháp như trên, hai cách có ràng buộc không thể nhắc nguồn âm ngoài danh sách; điều đó đến từ cách xây dựng nên không cần đo. Điều đáng đo ở Câu hỏi nghiên cứu 2 là cái giá của ràng buộc (bỏ sót) và mức lệch của cách viết tự do. Câu của cách ràng buộc cũng gần như câu theo mẫu, nên ứng dụng dùng mô tả theo mẫu, vốn không có lỗi đo được và không tốn tính toán; trong hệ thống chạy thật, mô hình ngôn ngữ chỉ dùng để phân tích câu hỏi.

Mô tả theo mẫu viết một mệnh đề cho mỗi sự kiện, nên với danh sách dày của LBR ứng dụng, câu rất dài. Ứng dụng dùng biến thể gộp theo lớp: mỗi lớp một dòng, lớp lặp lại được đếm số lần, ví dụ "Phát hiện: tiếng chim, 2 lần, 0,0–20,0 giây.", và lớp có điểm cao nhất vẫn dưới ngưỡng được ghi "Có thể có (độ tin cậy thấp)". Biến thể này vẫn thỏa G1–G3. Mô tả tiếng Việt dùng từ điển riêng và giữ nguyên dấu khi so khớp, vì bỏ dấu có thể khiến bộ kiểm G3 khớp nhầm, chẳng hạn "tới phạm vi" thành "tội phạm".

⟪fig:timeline⟫ quay lại bản ghi S-0009, đặt sự kiện theo nhãn gốc cạnh sự kiện do hệ mốc dự đoán. Mô tả sinh từ dự đoán là: *"The sound of jet aircrafts can be heard from 0.3 to 10.0 seconds, followed by the sound of birds from 10.0 to 29.2 seconds and the sound of birds from 90.0 to 108.8 seconds."* Câu hợp lệ theo G1–G3 vì mọi nguồn âm và mốc thời gian đều có sự kiện dự đoán tương ứng, nhưng so với nhãn gốc, nó đặt tiếng máy bay phản lực sai chỗ và bỏ qua bốn sự kiện.

![](report/figures/m05_dev_timeline.png){width=13cm}

@@CAP:fig:timeline|Sự kiện theo nhãn gốc và theo dự đoán của hệ mốc trên bản ghi S-0009 (tập phát triển)@@

@@NOTE:Nguồn: tệp mô tả của hệ mốc trên tập phát triển.@@

## Truy hồi và trả lời có bằng chứng

Nhóm dùng PostgreSQL 16 với phần mở rộng pgvector, để bộ lọc, điều kiện thời gian và xếp hạng vector nằm trong một câu truy vấn SQL. Mỗi bản ghi có một tài liệu truy hồi ghép mô tả tiếng Anh, tiếng Việt và một bản tóm tắt sự kiện (lớp, thời điểm, số sự kiện). Tài liệu được nhúng bằng BGE-M3 thành vector 1024 chiều [@chen2024m3]. Mỗi hệ SED có một kho riêng nhưng dùng chung bộ 100 câu truy vấn, nên so được giữa các hệ.

Bộ lọc gồm tập lớp phải có mặt, ràng buộc thời lượng và một điều kiện thời gian giữa hai lớp $a$, $b$ trong cùng bản ghi (⟪fig:predicates⟫); một cặp thỏa within thì cũng thỏa overlaps. Mỗi điều kiện được viết một lần bằng SQL để truy hồi và một lần bằng Python để tính mức liên quan từ nhãn gốc; một kiểm thử bảo đảm hai cách viết cho cùng kết quả.

![](report/gon2_figures/n04_temporal_predicates.png){width=15.5cm}

@@CAP:fig:predicates|Bốn điều kiện thời gian giữa sự kiện a và sự kiện b, kèm công thức và ví dụ câu hỏi@@

@@NOTE:Nguồn: mã điều kiện thời gian của bộ truy hồi (dung sai mặc định 0). Mỗi cặp hộp trong hình được kiểm bằng chính hàm điều kiện đó.@@

Hệ thống có bốn chế độ truy hồi. Chế độ chỉ lọc trả các bản ghi thỏa mọi điều kiện của câu truy vấn. Chế độ chỉ ngữ nghĩa xếp hạng theo độ tương đồng vector, không lọc. Chế độ kết hợp lọc trước, rồi xếp hạng theo vector trong tập đã lọc. Chế độ bổ sung giữ nguyên danh sách của chế độ kết hợp, rồi lấp các chỗ còn trống cho đủ 10 kết quả bằng kết quả của chế độ chỉ ngữ nghĩa (⟪fig:backfill⟫). Kết quả lấp thêm được gắn nhãn "gần khớp, không thỏa bộ lọc" và không được dùng làm bằng chứng.

![](report/gon2_figures/n05_backfill_slots.png){width=15.5cm}

@@CAP:fig:backfill|Danh sách 10 kết quả của ba chế độ truy hồi khi chỉ có bốn bản ghi thỏa bộ lọc@@

@@NOTE:Ví dụ do nhóm dựng; hàng "Bổ sung" được tính bằng chính hàm bổ sung của bộ truy hồi.@@

Chế độ bổ sung xuất phát từ phân tích lỗi của ba chế độ đầu trên tập kiểm tra (Chương 6), nên định nghĩa của nó được ghi lại trước, kiểm trên tập phát triển, rồi mới đo trên tập kiểm tra đúng một lần.

Bộ phân tích câu hỏi chuyển câu tiếng Việt hoặc tiếng Anh thành bộ lọc dạng JSON (JavaScript Object Notation) bằng mô hình ngôn ngữ chạy trên máy, bị ràng buộc bởi một lược đồ sinh từ 21 lớp và bốn điều kiện. Lược đồ bảo đảm hình thức (không thể tạo lớp hay điều kiện không tồn tại) nhưng không bảo đảm nghĩa: mô hình vẫn có thể đảo vai trò của $a$ và $b$. Vì vậy độ đúng của bộ phân tích được đo riêng, và trên giao diện bộ lọc hiện thành thẻ để người dùng sửa trước khi truy vấn. Câu trả lời được sinh theo mẫu cố định, mỗi câu nhắc lại một sự kiện bằng chứng (lớp, khoảng thời gian); khi không có kết quả, hệ thống trả danh sách rỗng kèm bộ lọc đã áp.

## Cách đánh giá

Tập huấn luyện dùng để học mô hình. Tập phát triển và dự đoán ngoài mẫu dùng để chọn ngưỡng, bản lưu trọng số (*checkpoint*) và cấu hình. Tập kiểm tra chỉ dùng để đo cấu hình đã khóa, và mỗi cấu hình chỉ được đo trên tập kiểm tra một lần. Lựa chọn được lưu vào git trước khi sinh dự đoán cho tập kiểm tra, mọi lần dùng tập kiểm tra được ghi vào một sổ, và không cấu hình nào được chọn lại sau khi xem kết quả kiểm tra.

Bộ 100 câu truy vấn gồm bốn nhóm (21 câu một lớp, 27 câu nhiều lớp, 30 câu quan hệ thời gian, 22 câu thời lượng), được chọn theo nhãn của tập huấn luyện trước khi xem kết quả. Mỗi câu có bộ lọc chuẩn viết tay và câu hỏi tương ứng bằng tiếng Anh và tiếng Việt. Trên tập kiểm tra, 97/100 câu có ít nhất một bản ghi liên quan.

Mọi chỉ số đã được định nghĩa ở mục 2.2. ⟪tbl:evalmap⟫ nối mỗi câu hỏi nghiên cứu và mục tiêu với chỉ số chính và bảng kết quả.

@@CAP:tbl:evalmap|Câu hỏi nghiên cứu, mục tiêu, chỉ số chính và nơi báo kết quả@@

@@COLWIDTHS:30,44,26@@

| Câu hỏi hoặc mục tiêu | Chỉ số chính (mục định nghĩa) | Kết quả |
|---|---|---|
| Mục tiêu (2): phân loại trên DataSEC | F1 macro, tỷ lệ phân loại đúng, tỷ lệ nhất quán, ECE (2.2.4) | ⟪tbl:classifier⟫ |
| Câu hỏi nghiên cứu 1: chuyển giao từ DataSEC | F1 theo sự kiện micro; khoảng tin cậy bootstrap; kiểm định t Welch (2.2.2, 2.2.8) | ⟪tbl:rq1⟫ |
| Mục tiêu (3): SED và LBR | F1 theo sự kiện micro và macro; F1 theo đoạn; độ phủ sự kiện; PSDS-1 và PSDS-2 (2.2.1 đến 2.2.3) | ⟪tbl:sedfinal⟫, ⟪tbl:calibration⟫ |
| Câu hỏi nghiên cứu 2: mô tả bám sát sự kiện | Ảo giác, bỏ sót, thêm bối cảnh, gọi tên quá cụ thể, từ cấm (2.2.5) | ⟪tbl:rq2final⟫ |
| Câu hỏi nghiên cứu 3: truy hồi | nDCG@10, độ đúng bộ lọc, khẳng định thiếu bằng chứng (2.2.6) | ⟪tbl:rq3final⟫ |
| Bộ phân tích câu hỏi | Hợp lược đồ, đúng hoàn toàn, đúng điều kiện thời gian (2.2.7) | ⟪tbl:parser⟫ |
| Mục tiêu (7): ứng dụng | Độ trễ, hệ số thời gian thực (2.2.9) | ⟪tbl:latency⟫ |

@@NOTE:Nguồn: định nghĩa chỉ số ở mục 2.2; bảng kết quả ở Chương 5 và Chương 6.@@

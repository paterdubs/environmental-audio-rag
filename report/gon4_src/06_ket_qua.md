# KẾT QUẢ VÀ THẢO LUẬN

Các bảng trong chương do script sinh từ tệp kết quả đã khóa, kể cả kết quả âm tính. Quy ước chung:

- F1 theo sự kiện tính bằng `sed_eval` [@mesaros2016metrics] với dung sai 0,2 s, luôn ghi rõ micro hay macro;
- tập kiểm tra gồm 139 bản ghi có nhãn, trừ khi ghi khác;
- KTC 95% là khoảng tin cậy 95% bootstrap ghép cặp theo bản ghi (mục 2.2.7);
- trong bảng, số in đậm là giá trị tốt nhất của cột, hàng nền xám là cấu hình đang dùng; in đậm không có nghĩa là khác biệt có ý nghĩa thống kê.

⟪tbl:keyresults⟫ gom kết quả chính; các mục sau kể lại từng kết quả theo thứ tự nhóm đã làm.

@@SPLITTABLE@@

@@CAP:tbl:keyresults|Kết quả chính@@

@@COLWIDTHS:18,18,40,24@@

@@INCLUDE:report/final_tables/f00_key_results.md@@

## Mô hình phân loại DataSEC

Trên tập kiểm tra DataSEC, mô hình đạt macro-F1 0,8466 trên 22 lớp cấp trên, phân loại đúng 676 trên 740 đoạn (⟪tbl:classifier⟫; F1 từng lớp ở ⟪tbl:classperclass⟫, Phụ lục C). Ở cấp lớp con, macro-F1 chỉ là 0,6266 vì nhiều lớp con có rất ít mẫu. Hai lớp yếu nhất là `vehicle_idling` (F1 0,6154) và `vehicle_pass_by` (0,6538), hai loại tiếng xe rất giống nhau. Hiệu chuẩn nhiệt độ cho kết quả âm tính: ECE tăng từ 0,0332 lên 0,0564.

@@CAP:tbl:classifier|Mô hình phân loại DataSEC trên tập kiểm tra@@

@@INCLUDE:report/tables/m01_classifier.md@@

⟪tbl:clshistory⟫ đặt kết quả này cạnh các kết quả đã công bố, chỉ để thấy bối cảnh, vì phiên bản dữ liệu và cách chia khác nhau. CLAP là mô hình tiền huấn luyện đối sánh âm thanh–văn bản (Contrastive Language-Audio Pretraining). Đề tài chia theo nhóm trùng sau khi kiểm rò rỉ, còn dự án trên bản 4 tự ghi rằng không chia được theo nguồn; với cùng CNN14, tỷ lệ đúng của dự án đó cao hơn khoảng 0,044, và nhóm chưa kiểm phần chênh này đến từ đâu.

@@CAP:tbl:clshistory|Kết quả phân loại đã công bố trên DataSEC@@

@@COLWIDTHS:20,22,22,14,11,11@@

| Nguồn | Dữ liệu | Tập đo, cách chia | Mô hình | Tỷ lệ đúng | Macro-F1 |
|---|---|---|---|---:|---:|
| Artuso và cs., 2025 [@artuso2025clap] | Tiền thân của DataSEC, 21 lớp | Tập kiểm định | CLAP + lớp tuyến tính | 0,9183 | — |
| Khóa luận | DataSEC bản 3, 5.048 tệp, 22 lớp | Tập kiểm tra 740 đoạn; chia theo nhóm trùng | PANNs CNN14 | 0,9135 | 0,8466 |
| Dự án GitHub, 11/2026 [@goyumsamuditha2026datasec] | DataSEC bản 4, 4.292 tệp, 22 lớp | Tập kiểm tra 654 đoạn; không chia theo nguồn | PANNs CNN14 | 0,9572 | 0,9203 |
| | | | CLAP + lớp tuyến tính | 0,9709 | 0,9534 |

@@NOTE:Nguồn: Artuso và cs. (2025), đọc trực tiếp; README của dự án GitHub, đọc trực tiếp ngày 23/11/2026; số của khóa luận từ per_class_metrics_datasec_20260923. Dự án GitHub không qua bình duyệt. Phiên bản dữ liệu và cách chia khác nhau nên không so trực tiếp được.@@

## Câu hỏi nghiên cứu 1: huấn luyện thêm trên DataSEC có giúp không?

Vì hai lần huấn luyện cùng cấu hình vẫn cho kết quả khác nhau, nhóm so nhiều lần chạy cho mỗi nhánh (⟪tbl:rq1⟫). Với SED v1 (3 lần chạy nhánh B, 4 lần nhánh C, 142 bản ghi), hiệu C − B về F1 theo sự kiện micro là −0,0071 [−0,0164; +0,0021]; với SED v2 là −0,0029 [−0,0254; +0,0199]. Cả hai khoảng tin cậy đều chứa 0, vì dao động giữa các lần huấn luyện lớn ngang hiệu giữa hai nhánh: ở SED v1, nhánh C trải từ 0,0472 đến 0,0660, phủ trọn khoảng của nhánh B (0,0557 đến 0,0651).

@@CAP:tbl:rq1|Câu hỏi nghiên cứu 1 trên tập kiểm tra@@

@@INCLUDE:docs/thesis/tables/03_rq1.md@@

Tiền huấn luyện nói chung thì giúp rõ: nhánh A học từ đầu chỉ đạt 0,0360, so với 0,0621 của nhánh B. Câu trả lời cho Câu hỏi nghiên cứu 1 vì vậy là âm tính: **nhóm không có bằng chứng rằng huấn luyện thêm trên DataSEC cải thiện F1 theo sự kiện so với chỉ dùng AudioSet**, dù không loại trừ một lợi ích nhỏ hơn cận trên của khoảng tin cậy.

## Các thế hệ SED

Sau Câu hỏi nghiên cứu 1, việc chính của nhóm là nâng chất lượng SED (⟪fig:history⟫). Trên cùng 139 bản ghi kiểm tra, F1 theo sự kiện micro tăng từ 0,0945 ở SED v1 lên 0,2965 ở LBR chính, vẫn dưới mức đồng thuận 0,5785 giữa hai lần gán nhãn.

![](report/gon2_figures/n06_project_history.png){width=15.5cm}

@@CAP:fig:history|Năm thế hệ SED và số lần chạy theo giai đoạn@@

@@NOTE:Nguồn: s13_test_20261018.json, final_numbers_20261110.json, calibration_20261123.json, run_registry_20261123.json. F1 theo sự kiện trên cùng tập kiểm tra 139 bản ghi. Số của SED v1 và SED v2 ở đây chấm lại trên 139 bản ghi có nhãn, nên lệch chút ít so với số trên 142 bản ghi trích trong văn bản.@@

**SED v1** có F1 thấp vì hai lý do, chẩn đoán trên tập phát triển. Thứ nhất là độ phân giải: CNN14 trong mã của nhóm ra quyết định theo khối 0,64 s, nên dù nhận dạng hoàn hảo, F1 theo sự kiện tối đa cũng chỉ là 0,6294. Thứ hai là lỗi dồn vào biên: trong 886 sự kiện tham chiếu, chỉ 112 khớp dung sai, 417 đúng lớp nhưng lệch biên, 357 bị bỏ sót; nới dung sai từ 0,2 s lên 1 s làm F1 của nhánh B tăng khoảng ba lần (0,062 lên 0,185). Ngưỡng riêng từng lớp còn bị quá khớp: từ tập phát triển sang tập kiểm tra, F1 với ngưỡng riêng giảm 39% đến 48%, với ngưỡng chung chỉ giảm 2% đến 15%.

**SED v2**: độ phân giải thời gian có tác dụng rõ nhất; quay về nén 64 lần làm F1 kiểm chứng chéo giảm 0,0840. Trên 142 bản ghi kiểm tra, tổ hợp 3 lần huấn luyện SED v2 đạt F1 micro 0,1476, so với 0,0941 của SED v1; hiệu +0,0536 [+0,0261; +0,0853].

**Hệ mốc** được khóa sau vòng chọn 11 ứng viên (mục 4.3) và đạt micro 0,1643 [0,1103; 0,2242] trên tập kiểm tra. Ứng viên đứng thứ tư trên tập phát triển lại có micro kiểm tra cao nhất (0,1817); nhóm không chọn lại (⟪tbl:s13⟫, Phụ lục B). Ở hệ mốc, cSEBB tốt hơn ngưỡng chung (0,2383 so với 0,2107), còn ở các thế hệ trước thì thua, nên tác dụng của cSEBB phụ thuộc vào mô hình.

**Hệ cơ sở** được chọn trên dự đoán ngoài mẫu của 564 bản ghi (micro 0,2342); trên tập kiểm tra nó đạt 0,1806 [0,1261; 0,2384]. Hiệu so với hệ mốc +0,0164 [−0,0128; +0,0495] chứa 0, nên báo cáo không gọi hệ cơ sở tốt hơn hệ mốc.

## LBR và hệ thống cuối

Trên cùng 564 bản ghi ngoài mẫu, bảy hướng thay hoặc tổ hợp mô hình, thêm lần huấn luyện và tăng cường dữ liệu cho hiệu so với hệ cơ sở từ −0,0290 đến +0,0002 (⟪fig:oofcands⟫). Chỉ các biến thể LBR có khoảng tin cậy nằm hẳn bên phải 0: phần còn cải thiện được nằm ở biên hộp, không ở mô hình.

![](report/gon_figures/c02_oof_candidates.png){width=15.5cm}

@@CAP:fig:oofcands|Mọi ứng viên so với hệ cơ sở trên dự đoán ngoài mẫu@@

@@NOTE:Nguồn: oof_selection_20261009.json, oof_selection_20261014.json, oof_selection_20261108.json, oof_selection_20261108_P4.json, lbr_selection_annotated.json, lbr_application_annotated.json. Hiệu F1 theo sự kiện micro trên 564 bản ghi, kèm KTC 95%.@@

Trên dự đoán ngoài mẫu, LBR chính nâng F1 micro từ 0,2342 lên 0,3332, hiệu +0,0990 [+0,0761; +0,1200]. Các cách đơn giản hơn đều thấp hơn hẳn (⟪tbl:lbrcontext⟫): ngưỡng riêng từng lớp cho 0,2335, dịch thời điểm bắt đầu đồng loạt cho 0,2469. LBR chính đi được khoảng 43% quãng đường từ hệ cơ sở tới trần 0,4641 (sửa biên ±1 s khi biết trước biên đúng). Áp lên tổ hợp 3 hạt giống, LBR vẫn tăng +0,1160, nên mức tăng không chỉ đúng với riêng mô hình dùng để học.

@@CAP:tbl:lbrcontext|LBR so với các cách đơn giản hơn@@

@@COLWIDTHS:38,12,12,38@@

@@INCLUDE:report/final_tables/f10_lbr_context.md@@

Trên tập kiểm tra (⟪tbl:sedfinal⟫), LBR chính đạt F1 theo sự kiện macro 0,2356 và micro 0,2965 [0,2293; 0,3603]. Hiệu micro so với hệ cơ sở là +0,1159 [+0,0741; +0,1593], không chứa 0 và cùng hướng với kết quả ngoài mẫu. **Hệ thống cuối của đề tài là hệ cơ sở cộng LBR, và số chính là của LBR chính.**

@@CAP:tbl:sedfinal|SED trên tập kiểm tra@@

@@COLWIDTHS:22,11,22,20,12,13@@

@@INCLUDE:report/final_tables/f01_sed.md|cols=1,2,3,4,5,7|used=1:^LBR V2@@

LBR có cái giá của nó:

- **LBR chính** có độ phủ sự kiện 0,5108 so với 0,5351 của hệ cơ sở, và F1 theo đoạn giảm từ 0,7260 xuống 0,5965: nó đặt biên khớp hơn nhưng không phát hiện thêm sự kiện thật.
- **LBR ứng dụng** đi theo hướng ngược lại: độ phủ sự kiện 0,8203, độ chính xác theo giao nhau 0,7812, nhưng F1 micro chỉ 0,2287. Ứng dụng dùng cấu hình này vì cần ít bỏ sót; nó được đề ra sau khi xem kết quả ngoài mẫu (mục 4.5), nên không thay LBR chính làm số chính.

Theo lớp (⟪fig:perclass⟫, 20 lớp có ít nhất 10 sự kiện), LBR tăng ở 15 lớp, giảm ở 2 lớp (`music` và `propeller_aircrafts`) và 3 lớp đứng yên ở 0. Mức tăng lớn nhất nằm ở các lớp kéo dài có biên đầu bị đoán sớm, như `vacuum_cleaner_fan_hairdryer` và `workshop` (tăng 0,24 đến 0,26). Ba lớp đứng ở 0 cho thấy giới hạn của LBR: nếu mô hình gốc không sinh hộp đúng lớp thì không có gì để tinh chỉnh.

![](report/gon_figures/r07_per_class.png){width=13.5cm}

@@CAP:fig:perclass|F1 theo lớp: hệ cơ sở và LBR chính@@

@@NOTE:Nguồn: tệp đánh giá đã lưu của hệ cơ sở và của LBR (đọc lại, không tính lại); tập kiểm tra, lớp có ít nhất 10 sự kiện.@@

Trên 19 lớp của bối cảnh đô thị Việt Nam (Chương 1), F1 micro của hệ cơ sở là 0,1892 và của LBR chính là 0,3120; LBR ứng dụng có độ phủ sự kiện 0,8319 với độ chính xác theo giao nhau 0,7810. Đây chỉ là phép lọc lớp trên DataSED, không phải dữ liệu thu tại Việt Nam.

Về PSDS (cùng dải ngưỡng log), LBR chính đạt 0,3512 / 0,6116 so với 0,3061 / 0,7452 của hệ cơ sở: tăng PSDS-1 (đòi biên khớp) nhưng giảm PSDS-2 (chỉ đòi chồng lấp ít), nhất quán với việc nó làm biên khớp hơn mà không tăng độ phủ.

## F1 theo sự kiện khoảng 0,30 là cao hay thấp?

Một con số F1 đứng riêng thì khó đọc, nên nhóm đặt nó cạnh hai mốc. Mốc thứ nhất là độ đồng thuận giữa hai lần gán nhãn trên 8 cặp bản ghi của DataSED (⟪tbl:calibration⟫): 0,5785 theo sự kiện và 0,7425 theo đoạn 1 s. LBR chính đạt khoảng 51% mức đồng thuận theo sự kiện, còn hệ cơ sở đạt khoảng 98% theo đoạn (0,7260). Nhận ra *có hay không trong từng giây* đã gần mức đồng thuận; định vị biên chính xác vẫn là nút thắt. Đây không phải khẳng định "ngang người", vì mẫu chỉ có 8 cặp.

@@CAP:tbl:calibration|F1 theo bốn cách đo và độ đồng thuận nhãn@@

@@COLWIDTHS:34,16,16,16,18@@

@@INCLUDE:report/final_tables/f11_calibration.md@@

Mốc thứ hai là các thử thách DCASE (⟪tbl:dcase⟫). PSDS của các hệ cơ sở DCASE trên DESED cùng cỡ với của đề tài, nhưng DESED là đoạn 10 s, 10 lớp, phần lớn tổng hợp, nên nhóm không viết "tương đương DESED".

@@CAP:tbl:dcase|Các mốc công bố của DCASE@@

@@COLWIDTHS:30,22,48@@

| Bối cảnh | Chỉ số | Mốc công bố |
|---|---|---|
| DCASE 2016 nhiệm vụ 3, ghi âm đời thực [@dcase2016task3] | F1 theo sự kiện, chỉ xét thời điểm bắt đầu | 0,015 đến 0,081 trên 16 hệ; hệ cơ sở 0,063 |
| DCASE 2022 nhiệm vụ 4, DESED [@dcase2022task4] | PSDS-1 / PSDS-2 | Hệ cơ sở 0,315 / 0,543 |
| DCASE 2023 nhiệm vụ 4A, DESED [@dcase2023task4a] | PSDS-1 / PSDS-2 | Hệ cơ sở 0,327 / 0,538; hệ cơ sở có BEATs 0,510 / 0,798 |
| DCASE 2023 nhiệm vụ 4B, MAESTRO Real [@dcase2023task4b] | F1 micro / macro | Hệ cơ sở 0,7413 / 0,3528 |
| Khóa luận (tập kiểm tra, 21 lớp) | F1 theo sự kiện micro / macro; PSDS-1 / PSDS-2 | 0,2965 / 0,2356 (LBR chính); 0,3061 đến 0,3512 / 0,6116 đến 0,7452 |

@@NOTE:Nguồn: trang kết quả DCASE 2016, 2022 và 2023, đọc trực tiếp ngày 23/11/2026; số của khóa luận từ final_numbers_20261110.json. Dữ liệu và chỉ số khác nhau nên không so trực tiếp được.@@

## Câu hỏi nghiên cứu 2: mô tả có bám sát sự kiện không?

Bốn cách sinh được so trên cùng danh sách sự kiện của từng hệ SED (⟪tbl:rq2final⟫).

@@CAP:tbl:rq2final|Bỏ sót và ảo giác của mô tả@@

@@COLWIDTHS:28,18,18,18,18@@

@@INCLUDE:report/final_tables/f04_rq2.md@@

- **Theo mẫu**: 0 ở mọi chỉ số, cả tiếng Anh lẫn tiếng Việt, với cả bốn hệ SED; tức bộ đo không báo lỗi giả trên mô tả đúng.
- **Tự do**: hiếm khi bịa nguồn âm (0,005 đến 0,022) nhưng hay thêm bối cảnh (0,259 đến 0,403 số mô tả) và gọi tên quá cụ thể (0,126 đến 0,140).
- **Hai cách có ràng buộc**: đưa ảo giác, bối cảnh, gọi tên quá cụ thể và từ cấm về 0 với cả bốn hệ SED.

Cái giá của ràng buộc là bỏ sót, tăng khi danh sách sự kiện dày: cách ràng buộc bỏ sót 0,007 đến 0,013 ở ba hệ đầu nhưng 0,081 với LBR ứng dụng. Cách ràng buộc + phủ giữ bỏ sót bằng 0 với mọi hệ. Câu của cách ràng buộc gần như câu theo mẫu (BLEU-4 0,358, CIDEr 3,60 so với câu theo mẫu; cách tự do chỉ 0,015 và 0,116), nên giao diện dùng mô tả theo mẫu.

Tuy vậy, "không ảo giác so với danh sách dự đoán" chưa có nghĩa là mô tả đúng với âm thanh. Nhóm chấm lại chính các mô tả đã sinh trên tập phát triển, lần này so với nhãn gốc (⟪fig:captiongt⟫). Mọi cách sinh đều bỏ sót khoảng 34% đến 42% số lớp có thật ở hệ mốc, hệ cơ sở và LBR chính. Trong cùng một hệ, ảo giác so với nhãn gốc của bốn cách sinh lệch nhau nhiều nhất 0,056, còn cùng một cách sinh lệch 0,16 đến 0,20 khi đổi hệ SED. Độ đúng của mô tả vì vậy chủ yếu do SED quyết định; phần của bộ sinh là không tự thêm nguồn âm ngoài danh sách.

![](report/gon_figures/c07_caption_vs_gt.png){width=15.5cm}

@@CAP:fig:captiongt|Mô tả so với dự đoán và so với nhãn gốc@@

@@NOTE:Nguồn: caption_vs_gt_dev_20261124.json (tập phát triển, 134 bản ghi; chấm lại mô tả đã sinh, không gọi lại mô hình ngôn ngữ). Điểm rỗng: so với danh sách dự đoán; điểm đặc: so với nhãn gốc.@@

Với LBR ứng dụng, mô tả gộp theo lớp mà giao diện dùng chỉ dài 119 ký tự so với 400 của mô tả theo mẫu, vẫn không ảo giác hay bỏ sót. Nhãn "độ tin cậy thấp" mang thông tin thật: mệnh đề có nhãn này chỉ đúng với nhãn gốc 17/98 lần, còn mệnh đề không có nhãn đúng 202/228 lần (đo trong mẫu, trên tập phát triển dùng để chọn ngưỡng).

Bộ đo ảo giác cũng có giới hạn: trên 60 mô tả được một người đọc đối chiếu, từ điển cụm từ đạt độ chính xác 0,896 và độ đầy đủ 0,936; khi cố tình chèn nguồn âm sai, theo ý tưởng của BRACE [@guo2025brace], bộ đo bắt được 1859/1860 ca nếu nguồn âm thuộc 21 lớp nhưng chỉ 62% nếu nằm ngoài hệ lớp. Tỷ lệ ảo giác của cách viết tự do vì vậy là cận dưới.

## Câu hỏi nghiên cứu 3: truy hồi và câu trả lời có bằng chứng

⟪tbl:rq3final⟫ báo kết quả truy hồi với bộ lọc chuẩn cho bốn kho sự kiện, dựng từ dự đoán của bốn hệ SED.

@@CAP:tbl:rq3final|Truy hồi và câu trả lời trên tập kiểm tra@@

@@COLWIDTHS:14,16,16,16,11,14,13@@

@@INCLUDE:report/final_tables/f05_rq3.md@@

Với hệ mốc, hệ cơ sở và LBR chính, nDCG@10 của chế độ kết hợp là 0,415, 0,383 và 0,404, khoảng tin cậy chồng nhau nhiều: LBR chính có F1 micro gấp khoảng 1,6 lần hệ cơ sở mà truy hồi gần như không đổi. Kho của LBR ứng dụng cao hơn hẳn (0,670) và trả lời được 95/97 câu, so với 58 đến 65 của ba kho kia. ⟪fig:coverage⟫ cho thấy lý do: LBR ứng dụng có độ phủ sự kiện cao hơn hẳn (0,8203 so với 0,5108 đến 0,5351), nên bộ lọc ít loại nhầm bản ghi liên quan. Cái giá là tỷ lệ trích đúng nhãn gốc thấp hơn (0,712 so với 0,915 của hệ cơ sở).

![](report/gon2_figures/n07_coverage_chain.png){width=15.5cm}

@@CAP:fig:coverage|Độ phủ sự kiện và chất lượng truy hồi@@

@@NOTE:Nguồn: final_numbers_20261110.json; F1 theo sự kiện, độ phủ, nDCG@10 và số câu trả lời được của ba hệ trên tập kiểm tra (chế độ kết hợp, tiếng Anh, bộ lọc chuẩn).@@

Câu hỏi gốc là kết hợp có tốt hơn từng thành phần không; xét theo nDCG@10, trên dữ liệu này là không. Ở ba kho đầu, chế độ kết hợp thấp hơn chế độ chỉ ngữ nghĩa −0,111, −0,075 và −0,087, khoảng tin cậy không chứa 0; riêng kho LBR ứng dụng, chiều này đảo lại (+0,040). Hiệu âm không do vài câu ngoại lai: ở kho hệ mốc, chế độ kết hợp thua 49 câu, hòa 33 câu và thắng 15 câu.

Có ba điều cần lưu ý:

- Chế độ chỉ ngữ nghĩa không tôn trọng điều kiện: chỉ khoảng 27% kết quả của nó thỏa bộ lọc ở ba kho này, so với 1,000 của chế độ kết hợp.
- Chế độ kết hợp thua vì bộ lọc chạy trên sự kiện dự đoán: chỉ bản ghi mà SED đã dự đoán đủ mọi lớp và quan hệ mới qua được. Ở kho hệ cơ sở, trong 705 cặp (câu truy vấn, bản ghi liên quan) có 349 cặp bị loại vì sự kiện dự đoán không thỏa bộ lọc (⟪fig:rq3failures⟫); ở kho LBR ứng dụng chỉ còn 127, nhờ độ phủ cao hơn.
- Bộ phân tích câu hỏi chỉ làm đổi kết quả ở 4 đến 12 trên 97 câu, nhỏ hơn nhiều so với phần do SED.

![](report/gon_figures/c09_retrieval_failures.png){width=15.5cm}

@@CAP:fig:rq3failures|Số phận của 705 cặp câu truy vấn – bản ghi liên quan@@

@@NOTE:Nguồn: retrieval_failures_test_20261124.json (chế độ kết hợp, tập kiểm tra, bộ lọc chuẩn). Phân tích làm sau khi đã thấy kết quả trên tập kiểm tra, chỉ đọc lại danh sách đã lưu.@@

Như vậy chế độ kết hợp thua vì trả quá ít kết quả (ở kho hệ mốc, 32/97 câu có danh sách rỗng). Từ quan sát này, nhóm thử chế độ bổ sung (mục 4.7): giữ danh sách kết hợp, rồi lấp chỗ trống bằng kết quả chỉ ngữ nghĩa. Chế độ này không có tham số để chỉnh; văn liệu cũng cho thấy cách trộn hai nguồn xếp hạng tốt nhất phụ thuộc vào dữ liệu [@bruch2023fusion].

![](report/gon_figures/r13_rq3_backfill.png){width=14cm}

@@CAP:fig:rq3backfill|nDCG@10 của ba chế độ truy hồi@@

@@NOTE:Nguồn: retrieval_backfill_test_20261124.json (tập kiểm tra, bộ lọc chuẩn, tiếng Anh). Số trên cột cam là tỷ lệ kết quả của chế độ bổ sung thỏa bộ lọc.@@

Chế độ bổ sung cao hơn cả hai chế độ gốc ở cả bốn kho (⟪fig:rq3backfill⟫), mọi khoảng tin cậy ghép cặp đều không chứa 0: +0,041 đến +0,097 so với chỉ ngữ nghĩa, +0,057 đến +0,160 so với kết hợp. Cái giá là chỉ 29% đến 31% kết quả thỏa bộ lọc ở ba kho đầu; phần còn lại là gợi ý gần nghĩa. Vì vậy ứng dụng tách hai phần: câu trả lời chỉ khẳng định trên phần thỏa bộ lọc, phần gần nghĩa chỉ hiện như gợi ý.

Ở mọi cấu hình, tỷ lệ khẳng định thiếu bằng chứng là 0,000: câu trả lời không vượt ra ngoài những gì kho chứa, và kho thiếu thì câu trả lời cũng thiếu.

Bộ phân tích câu hỏi cho đầu ra đúng lược đồ ở 240/240 câu (⟪tbl:parser⟫), đúng hoàn toàn 0,855 trên 200 câu theo mẫu và 0,925 trên 40 câu diễn đạt lại. Lỗi chủ yếu nằm ở điều kiện thời gian (độ đúng 0,767), như đảo vai trò a và b; đây là lý do giao diện cho người dùng sửa thẻ bộ lọc.

@@CAP:tbl:parser|Bộ phân tích câu hỏi@@

@@COLWIDTHS:20,8,14,14,15,14,15@@

@@INCLUDE:docs/thesis/tables/10_parser_l2.md|cols=1,2,3,4,5,6,7@@

## Mức tin cậy và thảo luận

Trong các hiệu chính của phần SED, hai hiệu của Câu hỏi nghiên cứu 1 và hiệu giữa hệ cơ sở với hệ mốc có khoảng tin cậy chứa 0; hiệu SED v2 so với SED v1 và hai hiệu của LBR chính thì không.

Tập kiểm tra không được dùng "một lần" theo nghĩa đen: sổ ghi có 42 lượt đánh giá SED trên tập kiểm tra. Điều nhóm bảo đảm hẹp hơn: mỗi cấu hình đã khóa chỉ được đo một lần, và không cấu hình nào được chọn lại sau khi xem kết quả. Ngoài ra còn ba điểm cần nói thẳng:

- Thứ hạng trên tập phát triển dự báo kém thứ hạng trên tập kiểm tra (tương quan hạng Spearman ρ = 0,62 ở vòng chọn hệ mốc). Với LBR chính, hiệu ngoài mẫu (+0,0990) và hiệu trên tập kiểm tra (+0,1159) cùng hướng, nên ít khả năng là quá khớp.
- LBR được thăm dò trên chính dữ liệu ngoài mẫu dùng để chọn, và chế độ bổ sung đến từ phân tích lỗi trên tập kiểm tra; cấu hình được khóa trước khi đo, nhưng hướng thử vẫn do kết quả trước gợi ý.
- Khoảng tin cậy không hiệu chỉnh cho việc so nhiều lần; chỉ so sánh LBR chính với hệ cơ sở được định trước.

Nhìn chung, các kết quả quy về luận điểm ở Chương 1: bộ sinh có ràng buộc không tự thêm nguồn âm và bộ lọc cứng chỉ trả bản ghi thỏa điều kiện, nên lỗi còn lại chủ yếu đến từ SED. LBR chính tăng rõ F1 theo sự kiện nhưng không tăng độ phủ (0,5351 xuống 0,5108), nên truy hồi không đổi và mô tả bỏ sót nhiều hơn so với nhãn gốc (0,342 lên 0,415, tập phát triển); khi độ phủ tăng như ở LBR ứng dụng, cả hai bước sau đều tốt lên (mô tả bỏ sót 0,107 so với nhãn gốc), đổi lại ảo giác so với nhãn gốc tăng (0,022 lên 0,178). Hướng cải tiến có tác dụng vì vậy là tăng độ phủ sự kiện, chứ không chỉ tăng F1 theo sự kiện.

# KẾT QUẢ VÀ THẢO LUẬN

Các bảng trong chương do script sinh từ tệp kết quả đã khóa, kể cả kết quả âm tính. F1 theo sự kiện tính bằng `sed_eval` [@mesaros2016metrics] với dung sai 0,2 s, luôn ghi rõ micro hay macro. Tập kiểm tra gồm 139 bản ghi có nhãn, trừ khi ghi khác. KTC 95% là khoảng tin cậy 95% bootstrap ghép cặp theo bản ghi (mục 2.2.8). Trong bảng, số in đậm là giá trị tốt nhất của cột và hàng nền xám là cấu hình đang dùng; in đậm không có nghĩa là khác biệt có ý nghĩa thống kê. ⟪tbl:keyresults⟫ gom kết quả chính, mỗi câu hỏi một dòng; các mục sau kể lại từng kết quả theo thứ tự nhóm đã làm.

@@CAP:tbl:keyresults|Kết quả chính theo câu hỏi nghiên cứu@@

@@COLWIDTHS:18,18,40,24@@

@@INCLUDE:report/final_tables/f00_key_results.md@@

## Mô hình phân loại DataSEC

Trên tập kiểm tra DataSEC, mô hình đạt macro-F1 0,8466 trên 22 lớp cấp trên và phân loại đúng 676 trên 740 đoạn, tức tỷ lệ 0,9135 (⟪tbl:classifier⟫; F1 từng lớp ở ⟪tbl:classperclass⟫, Phụ lục C). Ở cấp lớp con, macro-F1 trên 28 lớp chỉ là 0,6266, vì nhiều lớp con có rất ít mẫu; chỉ tính 5 lớp con có ít nhất 10 mẫu kiểm tra thì được 0,8453. Tỷ lệ nhất quán là 0,9526. Hai lớp yếu nhất là `vehicle_idling` (F1 0,6154) và `vehicle_pass_by` (0,6538), hai loại tiếng xe rất giống nhau. Hiệu chuẩn nhiệt độ (mục 2.2.4) cho kết quả âm tính: ECE trên tập kiểm tra tăng từ 0,0332 lên 0,0564.

@@CAP:tbl:classifier|Kết quả mô hình phân loại DataSEC trên tập kiểm tra@@

@@INCLUDE:report/tables/m01_classifier.md@@

⟪tbl:clshistory⟫ đặt kết quả này cạnh các kết quả đã công bố trên những phiên bản dữ liệu khác, chỉ để thấy bối cảnh: phiên bản dữ liệu, tập đo và cách chia đều khác nhau. Hai trong số đó dùng mô hình tiền huấn luyện đối sánh âm thanh–văn bản (Contrastive Language-Audio Pretraining – CLAP) cộng một lớp tuyến tính. Đề tài chia theo nhóm trùng sau khi kiểm rò rỉ, còn dự án trên bản 4 tự ghi rằng không chia được theo nguồn; với cùng CNN14, tỷ lệ đúng của dự án đó cao hơn khoảng 0,044, và nhóm chưa kiểm phần chênh này đến từ đâu.

@@CAP:tbl:clshistory|Kết quả phân loại đã công bố theo phiên bản dữ liệu (không so trực tiếp được)@@

@@COLWIDTHS:20,22,22,14,11,11@@

| Nguồn | Dữ liệu | Tập đo, cách chia | Mô hình | Tỷ lệ đúng | Macro-F1 |
|---|---|---|---|---:|---:|
| Artuso và cs., 2025 [@artuso2025clap] | Tiền thân của DataSEC, 21 lớp | Tập kiểm định | CLAP + lớp tuyến tính | 0,9183 | — |
| Khóa luận | DataSEC bản 3, 5.048 tệp, 22 lớp | Tập kiểm tra 740 đoạn; chia theo nhóm trùng | PANNs CNN14 | 0,9135 | 0,8466 |
| Dự án GitHub, 11/2026 [@goyumsamuditha2026datasec] | DataSEC bản 4, 4.292 tệp, 22 lớp | Tập kiểm tra 654 đoạn; không chia theo nguồn | PANNs CNN14 | 0,9572 | 0,9203 |
| | | | CLAP + lớp tuyến tính | 0,9709 | 0,9534 |

@@NOTE:Nguồn: Artuso và cs. (2025), đọc trực tiếp; README của dự án GitHub, đọc trực tiếp ngày 23/11/2026; số của khóa luận từ per_class_metrics_datasec_20260923. Dự án GitHub không qua bình duyệt.@@

## Câu hỏi nghiên cứu 1: huấn luyện thêm trên DataSEC có giúp không?

Vì hai lần huấn luyện cùng cấu hình vẫn cho kết quả khác nhau, nhóm so nhiều lần chạy cho mỗi nhánh (⟪tbl:rq1⟫). Với SED v1 (3 lần chạy nhánh B, 4 lần chạy nhánh C, chấm trên 142 bản ghi), F1 theo sự kiện micro trung bình của B là 0,0610 và của C là 0,0539; hiệu C − B là −0,0071 [−0,0164; +0,0021]. Với SED v2 (3 lần chạy mỗi nhánh), hiệu là −0,0029 [−0,0254; +0,0199]. Cả hai khoảng tin cậy đều chứa 0. ⟪fig:rq1seeds⟫ cho thấy vì sao: dao động giữa các lần huấn luyện lớn ngang hoặc lớn hơn hiệu giữa hai nhánh. Ở SED v1, nhánh C trải từ 0,0472 đến 0,0660 qua 4 lần huấn luyện, phủ trọn khoảng của nhánh B (0,0557 đến 0,0651).

@@CAP:tbl:rq1|Kết quả Câu hỏi nghiên cứu 1 trên tập kiểm tra@@

@@INCLUDE:docs/thesis/tables/03_rq1.md@@

![](report/gon_figures/c12_rq1_seeds.png){width=15.5cm}

@@CAP:fig:rq1seeds|F1 theo sự kiện micro của nhánh B và nhánh C qua nhiều lần huấn luyện (điểm: trung bình; vạch màu: ±1 độ lệch chuẩn; dải xám: từ nhỏ nhất đến lớn nhất)@@

@@NOTE:Nguồn: rq1_multiseed_clean_20260924.json, rq1_v2_multiseed_20260929.json (đọc lại thống kê đã lưu).@@

Tiền huấn luyện nói chung thì giúp rõ: nhánh A học từ đầu chỉ đạt 0,0360, so với 0,0621 của nhánh B. Riêng PSDS-2 của SED v2 tăng +0,0279 (p = 0,0193), nhưng đó là một trong nhiều chỉ số được so, chưa hiệu chỉnh cho so nhiều lần.

Câu trả lời cho Câu hỏi nghiên cứu 1 vì vậy là âm tính: **nhóm không có bằng chứng rằng huấn luyện thêm trên DataSEC cải thiện F1 theo sự kiện so với chỉ dùng AudioSet.** Kết quả này không loại trừ một lợi ích nhỏ hơn cận trên của khoảng tin cậy (+0,0021 với SED v1, +0,0199 với SED v2).

## Các thế hệ SED

Sau Câu hỏi nghiên cứu 1, việc chính của nhóm là nâng chất lượng SED (⟪fig:history⟫). Trên cùng 139 bản ghi kiểm tra có nhãn, F1 theo sự kiện micro tăng từ 0,0945 ở SED v1 lên 0,2965 ở LBR chính, vẫn dưới mức đồng thuận 0,5785 giữa hai lần gán nhãn. Phần dưới của hình đếm 218 lần chạy trong sổ ghi theo giai đoạn.

![](report/gon2_figures/n06_project_history.png){width=15.5cm}

@@CAP:fig:history|F1 theo sự kiện của năm thế hệ SED trên cùng tập kiểm tra 139 bản ghi (trên) và số lần chạy theo giai đoạn (dưới)@@

@@NOTE:Nguồn: s13_test_20261018.json, final_numbers_20261110.json, calibration_20261123.json, run_registry_20261123.json. Số của SED v1 và SED v2 ở đây chấm lại trên 139 bản ghi có nhãn, nên lệch chút ít so với số trên 142 bản ghi trích trong văn bản.@@

SED v1 có F1 theo sự kiện thấp vì hai lý do, đều được chẩn đoán trên tập phát triển. Lý do thứ nhất là độ phân giải: bản CNN14 trong mã của nhóm ra quyết định theo khối 0,64 s, nên dù nhận dạng hoàn hảo, F1 theo sự kiện tối đa cũng chỉ là 0,6294 (⟪fig:ceiling⟫, trái). Lý do thứ hai là lỗi dồn vào biên và bỏ sót: trong 886 sự kiện tham chiếu, chỉ 112 khớp dung sai, 417 đúng lớp nhưng lệch biên, 357 bị bỏ sót. Trên tập kiểm tra, nới dung sai từ 0,2 s lên 1 s làm F1 của nhánh B tăng khoảng ba lần (0,062 lên 0,185), phù hợp với chẩn đoán này. Cũng ở SED v1, ngưỡng riêng cho từng lớp bị quá khớp tập phát triển: qua ba nhánh, từ tập phát triển sang tập kiểm tra, F1 với ngưỡng riêng giảm 39% đến 48%, với ngưỡng chung chỉ giảm 2% đến 15%.

![](report/gon_figures/c04_resolution_ceiling.png){width=15.5cm}

@@CAP:fig:ceiling|Trần F1 theo sự kiện khi nhận dạng đúng nhưng ra quyết định theo khối (trái), và phân rã 886 sự kiện tham chiếu của tập phát triển theo kiểu lỗi (phải)@@

@@NOTE:Nguồn: sed_ceilings_20260926.json, sed_ceilings_v2_20260926.json (tập phát triển; trần tính từ nhãn, không cần mô hình).@@

Trong các thay đổi của SED v2, độ phân giải thời gian có tác dụng rõ nhất: quay về nén 64 lần làm F1 kiểm chứng chéo giảm 0,0840, còn bỏ tăng cường dữ liệu hay nới trần trọng số mẫu dương không tách được khỏi dao động. Trên tập phát triển, số sự kiện khớp dung sai tăng từ 112 lên 148 (⟪fig:ceiling⟫, phải). Trên 142 bản ghi kiểm tra, tổ hợp 3 lần huấn luyện SED v2 đạt F1 theo sự kiện micro 0,1476, so với 0,0941 của SED v1; hiệu +0,0536 [+0,0261; +0,0853].

Vòng chọn tiếp theo so 11 ứng viên bằng kiểm chứng chéo trên tập phát triển và khóa hệ mốc (F1 theo sự kiện micro kiểm chứng chéo 0,2383 ± 0,0562). Trên tập kiểm tra, hệ mốc đạt micro 0,1643 [0,1103; 0,2242]. Ứng viên đứng thứ tư trên tập phát triển lại có micro kiểm tra cao nhất (0,1817); nhóm không chọn lại, vì như vậy là tinh chỉnh trên tập kiểm tra (bảng đầy đủ ở ⟪tbl:s13⟫, Phụ lục B). Ở hệ mốc, cSEBB tốt hơn ngưỡng chung (0,2383 so với 0,2107), trong khi ở các thế hệ trước nó thua, nên kết luận về cSEBB phụ thuộc vào mô hình.

Vì thứ hạng trên tập phát triển không đáng tin, nhóm chuyển sang chọn trên dự đoán ngoài mẫu của 564 bản ghi (Chương 4). Hệ cơ sở đạt F1 theo sự kiện micro ngoài mẫu 0,2342. Trên tập kiểm tra, hệ cơ sở đạt micro 0,1806 [0,1261; 0,2384], so với 0,1643 của hệ mốc; hiệu +0,0164 [−0,0128; +0,0495] chứa 0, nên báo cáo không gọi hệ cơ sở tốt hơn hệ mốc.

## LBR và hệ thống cuối

Không ứng viên thay hoặc tổ hợp mô hình nào vượt được hệ cơ sở (⟪fig:oofcands⟫): trên cùng 564 bản ghi ngoài mẫu, bảy hướng thay hoặc tổ hợp mô hình, thêm lần huấn luyện và tăng cường dữ liệu cho hiệu từ −0,0290 đến +0,0002. Chỉ các biến thể LBR có khoảng tin cậy nằm hẳn bên phải 0: phần còn cải thiện được nằm ở biên hộp, không ở mô hình.

![](report/gon_figures/c02_oof_candidates.png){width=15.5cm}

@@CAP:fig:oofcands|Hiệu F1 theo sự kiện micro so với hệ cơ sở của mọi ứng viên đã so trên dự đoán ngoài mẫu (564 bản ghi), kèm KTC 95%@@

@@NOTE:Nguồn: oof_selection_20261009.json, oof_selection_20261014.json, oof_selection_20261108.json, oof_selection_20261108_P4.json, lbr_selection_annotated.json, lbr_application_annotated.json.@@

Trên dự đoán ngoài mẫu, LBR chính nâng F1 theo sự kiện micro từ 0,2342 lên 0,3332, hiệu +0,0990 [+0,0761; +0,1200]. ⟪tbl:lbrcontext⟫ so LBR với các cách đơn giản hơn: ngưỡng riêng từng lớp cho 0,2335 và dịch thời điểm bắt đầu đồng loạt cho 0,2469, đều thấp hơn hẳn. Nếu sửa được biên của mọi hộp khớp trong phạm vi ±1 s thì micro đạt 0,4641; LBR chính đi được khoảng 43% quãng đường từ hệ cơ sở tới mức đó. Khi áp lên tổ hợp 3 hạt giống (gồm chính hệ cơ sở và hai lần huấn luyện mới), LBR vẫn tăng +0,1160, nên mức tăng không chỉ đúng với riêng mô hình dùng để học.

@@CAP:tbl:lbrcontext|LBR so với các cách đơn giản hơn, trên dự đoán ngoài mẫu (564 bản ghi)@@

@@COLWIDTHS:38,12,12,38@@

@@INCLUDE:report/final_tables/f10_lbr_context.md@@

Tập kiểm tra được mở một lần cho các cấu hình đã khóa (⟪tbl:sedfinal⟫). LBR chính đạt F1 theo sự kiện macro 0,2356 và micro 0,2965 [0,2293; 0,3603]. Hiệu micro so với hệ cơ sở là +0,1159 [+0,0741; +0,1593]; khoảng tin cậy không chứa 0 và cùng hướng với kết quả ngoài mẫu. **Hệ thống cuối của đề tài là hệ cơ sở cộng LBR, và số chính là của LBR chính.**

@@CAP:tbl:sedfinal|SED trên tập kiểm tra: từ hệ mốc đến LBR@@

@@COLWIDTHS:22,11,22,20,12,13@@

@@INCLUDE:report/final_tables/f01_sed.md|cols=1,2,3,4,5,7|used=1:^LBR V2@@

LBR có cái giá của nó. LBR chính có độ phủ sự kiện 0,5108 so với 0,5351 của hệ cơ sở, độ chính xác theo giao nhau 0,9545 so với 0,9706, và F1 theo đoạn giảm từ 0,7260 xuống 0,5965: nó dự đoán nhiều hộp hơn (373 so với 345) và đặt biên khớp hơn, nhưng không phát hiện thêm sự kiện thật. LBR ứng dụng đi theo hướng ngược lại: dự đoán 668 sự kiện cho 740 sự kiện tham chiếu, độ phủ sự kiện 0,8203, độ chính xác theo giao nhau 0,7812, nhưng F1 theo sự kiện micro chỉ 0,2287. Ứng dụng minh họa dùng LBR ứng dụng vì cần ít bỏ sót; cấu hình này được đề ra sau khi xem kết quả chọn ngoài mẫu (mục 4.4), nên không thay LBR chính làm số chính.

⟪fig:perclass⟫ so F1 theo sự kiện theo lớp của hệ cơ sở và LBR chính cho 20 lớp có ít nhất 10 sự kiện tham chiếu (số đầy đủ ở ⟪tbl:b0perclass⟫, Phụ lục C). LBR tăng ở 15 lớp, giảm ở 2 lớp (`music` và `propeller_aircrafts`), và 3 lớp đứng yên ở 0. Mức tăng lớn nhất nằm ở các lớp kéo dài có biên đầu bị đoán sớm: `vacuum_cleaner_fan_hairdryer`, `cicadas_and_crickets` và `workshop` tăng 0,24 đến 0,26. Ba lớp đứng ở 0 cho thấy giới hạn của LBR: nếu mô hình gốc không sinh hộp đúng lớp thì không có gì để tinh chỉnh.

![](report/gon_figures/r07_per_class.png){width=13.5cm}

@@CAP:fig:perclass|F1 theo sự kiện theo lớp của hệ cơ sở và LBR chính trên tập kiểm tra (lớp có ít nhất 10 sự kiện)@@

@@NOTE:Nguồn: tệp đánh giá đã lưu của hệ cơ sở và của LBR (đọc lại, không tính lại).@@

Trên 19 lớp của bối cảnh đô thị Việt Nam (Chương 1), F1 theo sự kiện micro của hệ cơ sở là 0,1892 và của LBR chính là 0,3120; LBR ứng dụng có độ phủ sự kiện 0,8319 với độ chính xác theo giao nhau 0,7810. Đây chỉ là phép lọc lớp trên DataSED, không phải dữ liệu thu tại Việt Nam.

Trên cùng dải ngưỡng log, LBR chính đạt PSDS-1 0,3512 và PSDS-2 0,6116, còn hệ cơ sở đạt 0,3061 và 0,7452. LBR tăng PSDS-1, kịch bản đòi biên khớp, nhưng giảm rõ PSDS-2, kịch bản chỉ đòi chồng lấp ít, nhất quán với việc nó làm biên khớp hơn mà không tăng độ phủ. Dải ngưỡng ảnh hưởng lớn: với dải ban đầu của bước LBR, PSDS-2 của LBR chính chỉ là 0,2960, vì 542 hộp có điểm thấp hơn ngưỡng nhỏ nhất của dải; vì vậy mọi so sánh PSDS trong báo cáo dùng chung dải ngưỡng log.

## F1 theo sự kiện khoảng 0,30 là cao hay thấp?

Một con số F1 theo sự kiện đứng riêng thì khó đọc, nên nhóm đặt nó cạnh hai mốc, chỉ để hình dung độ lớn. Mốc thứ nhất là độ đồng thuận giữa hai lần gán nhãn trên chính DataSED (⟪tbl:calibration⟫). Trên 8 cặp bản ghi được gán nhãn hai lần, F1 theo sự kiện giữa hai lần gán là 0,5785 với dung sai 0,2 s và 0,7425 với F1 theo đoạn 1 s. LBR chính đạt 0,2965, khoảng 51% mức đồng thuận; còn theo đoạn 1 s, hệ cơ sở đạt 0,7260, khoảng 98%. Nhận ra *có hay không trong từng giây* đã gần mức đồng thuận, còn định vị biên chính xác vẫn là nút thắt. Đây không phải khẳng định "ngang người": mẫu chỉ có 8 cặp, đo trên bản ghi khác.

@@CAP:tbl:calibration|F1 theo sự kiện theo bốn cách đo, cạnh độ đồng thuận giữa hai lần gán nhãn@@

@@COLWIDTHS:34,16,16,16,18@@

@@INCLUDE:report/final_tables/f11_calibration.md@@

Mốc thứ hai là các thử thách DCASE (⟪tbl:dcase⟫). PSDS của các hệ cơ sở DCASE trên DESED cùng cỡ với của đề tài, nhưng DESED là đoạn 10 s, 10 lớp, phần lớn tổng hợp, còn DataSED là bản ghi trung bình 94 s, 21 lớp, chỉ 564 bản ghi có nhãn để huấn luyện; nhóm vì vậy không viết "tương đương DESED".

@@CAP:tbl:dcase|Các mốc công bố dùng để hình dung độ khó (không so trực tiếp được)@@

@@COLWIDTHS:30,22,48@@

| Bối cảnh | Chỉ số | Mốc công bố |
|---|---|---|
| DCASE 2016 nhiệm vụ 3, ghi âm đời thực [@dcase2016task3] | F1 theo sự kiện, chỉ xét thời điểm bắt đầu | 0,015 đến 0,081 trên 16 hệ; hệ cơ sở 0,063 |
| DCASE 2022 nhiệm vụ 4, DESED [@dcase2022task4] | PSDS-1 / PSDS-2 | Hệ cơ sở 0,315 / 0,543 |
| DCASE 2023 nhiệm vụ 4A, DESED [@dcase2023task4a] | PSDS-1 / PSDS-2 | Hệ cơ sở 0,327 / 0,538; hệ cơ sở có BEATs 0,510 / 0,798 |
| DCASE 2023 nhiệm vụ 4B, MAESTRO Real [@dcase2023task4b] | F1 micro / macro | Hệ cơ sở 0,7413 / 0,3528 |
| Khóa luận (tập kiểm tra, 21 lớp) | F1 theo sự kiện micro / macro; PSDS-1 / PSDS-2 | 0,2965 / 0,2356 (LBR chính); 0,3061 đến 0,3512 / 0,6116 đến 0,7452 |

@@NOTE:Nguồn: trang kết quả DCASE 2016, 2022 và 2023, đọc trực tiếp ngày 23/11/2026; số của khóa luận từ final_numbers_20261110.json.@@

## Câu hỏi nghiên cứu 2: mô tả có bám sát sự kiện không?

Bốn cách sinh mô tả được so trên cùng danh sách sự kiện của từng hệ SED, trên 139 bản ghi kiểm tra (⟪tbl:rq2final⟫).

@@CAP:tbl:rq2final|Bỏ sót và ảo giác theo cách sinh và hệ SED (tập kiểm tra, so với danh sách sự kiện dự đoán)@@

@@COLWIDTHS:28,18,18,18,18@@

@@INCLUDE:report/final_tables/f04_rq2.md@@

Cách theo mẫu cho 0 ở mọi chỉ số, cả tiếng Anh lẫn tiếng Việt, với cả bốn hệ SED, tức bộ đo không báo lỗi giả trên mô tả đúng. Viết tự do hiếm khi bịa nguồn âm (0,005 đến 0,022) nhưng hay thêm bối cảnh (0,259 đến 0,403 số mô tả) và gọi tên quá cụ thể (0,126 đến 0,140). Hai cách có ràng buộc đưa ảo giác, bối cảnh, gọi tên quá cụ thể và từ cấm về 0 với cả bốn hệ SED.

Cái giá của ràng buộc là bỏ sót, và nó tăng khi danh sách sự kiện dày. Cách ràng buộc bỏ sót 0,012 (hệ mốc), 0,013 (hệ cơ sở), 0,007 (LBR chính) nhưng 0,081 với LBR ứng dụng; hiệu so với hệ mốc là +0,069 [+0,041; +0,097]. Danh sách của LBR ứng dụng dày (668 sự kiện trên 139 bản ghi), mà cách ràng buộc chỉ nhắc một phần trong đó. Cách ràng buộc + phủ giữ bỏ sót bằng 0 với mọi hệ, và không chỉ số nào kém hơn cách tự do.

Câu của cách ràng buộc cũng gần như câu theo mẫu: so với câu theo mẫu, nó đạt BLEU-4 0,358 và CIDEr 3,60, còn cách tự do chỉ 0,015 và 0,116. Đây là lý do giao diện dùng mô tả theo mẫu (mục 4.6).

Tuy vậy, "không ảo giác so với danh sách dự đoán" chưa có nghĩa là mô tả đúng với âm thanh. Nhóm chấm lại chính các mô tả đã sinh trên tập phát triển, lần này so với nhãn gốc (⟪fig:captiongt⟫), không gọi lại mô hình ngôn ngữ và không dùng tập kiểm tra. So với nhãn gốc, mọi cách sinh đều bỏ sót khoảng 34% đến 42% số lớp có thật ở hệ mốc, hệ cơ sở và LBR chính, kể cả hai cách vốn bằng 0 khi so với dự đoán. Chênh lệch giữa các cách sinh nhỏ hơn nhiều so với chênh lệch giữa các hệ SED: trong cùng một hệ, ảo giác so với nhãn gốc của bốn cách sinh lệch nhau nhiều nhất 0,056, còn cùng một cách sinh lệch 0,16 đến 0,20 khi đổi từ LBR chính sang LBR ứng dụng. Độ đúng của mô tả với âm thanh vì vậy chủ yếu do SED quyết định; phần của bộ sinh là không tự thêm nguồn âm ngoài danh sách.

![](report/gon_figures/c07_caption_vs_gt.png){width=15.5cm}

@@CAP:fig:captiongt|Ảo giác và bỏ sót của mô tả khi so với danh sách dự đoán (điểm rỗng) và khi so với nhãn gốc (điểm đặc), theo hệ SED và cách sinh (tập phát triển)@@

@@NOTE:Nguồn: caption_vs_gt_dev_20261124.json (134 bản ghi; chấm lại mô tả đã sinh, không gọi lại mô hình ngôn ngữ).@@

Với LBR ứng dụng, mô tả theo mẫu dài trung bình 400 ký tự trên tập phát triển; biến thể gộp theo lớp mà giao diện dùng chỉ còn 119 ký tự, vẫn không có ảo giác hay bỏ sót so với danh sách sự kiện. Nhãn "độ tin cậy thấp" mang thông tin thật: ở LBR ứng dụng, mệnh đề có nhãn này chỉ đúng với nhãn gốc 17/98 lần, còn mệnh đề không có nhãn đúng 202/228 lần. Ngưỡng của nhãn được chọn trên chính tập phát triển này, nên đây là phép đo trong mẫu.

Bộ đo ảo giác cũng có giới hạn. Nó tìm nguồn âm bằng từ điển cụm từ; trên 60 mô tả được một người đọc đối chiếu, từ điển đạt độ chính xác 0,896 và độ đầy đủ 0,936. Khi nhóm cố tình chèn nguồn âm sai vào mô tả, theo ý tưởng của BRACE [@guo2025brace], bộ đo bắt được 1859/1860 ca nếu nguồn âm sai thuộc 21 lớp, nhưng chỉ 62% nếu nằm ngoài hệ lớp (như "a hammer striking"). Tỷ lệ ảo giác của cách viết tự do vì vậy là cận dưới.

## Câu hỏi nghiên cứu 3: truy hồi và câu trả lời có bằng chứng

⟪tbl:rq3final⟫ báo kết quả truy hồi trên tập kiểm tra với bộ lọc chuẩn (lấy đúng từ bộ câu truy vấn), cho bốn kho sự kiện dựng từ dự đoán của bốn hệ SED.

@@CAP:tbl:rq3final|Câu hỏi nghiên cứu 3 trên tập kiểm tra: nDCG@10 và chất lượng câu trả lời@@

@@COLWIDTHS:14,16,16,16,11,14,13@@

@@INCLUDE:report/final_tables/f05_rq3.md@@

Với hệ mốc, hệ cơ sở và LBR chính, nDCG@10 của chế độ kết hợp là 0,415, 0,383 và 0,404, khoảng tin cậy chồng nhau nhiều: LBR chính có F1 theo sự kiện micro gấp khoảng 1,6 lần hệ cơ sở mà truy hồi gần như không đổi. Riêng kho của LBR ứng dụng cao hơn hẳn (0,670) và trả lời được 95/97 câu truy vấn, so với 58 đến 65 của ba kho kia. ⟪fig:coverage⟫ đặt các con số cạnh nhau: LBR ứng dụng có độ phủ sự kiện cao hơn hẳn (0,8203 so với 0,5108 đến 0,5351) và đứng đầu cả nDCG@10 lẫn số câu trả lời được, dù F1 theo sự kiện thấp hơn LBR chính; hệ cơ sở và LBR chính có độ phủ gần nhau và truy hồi cũng gần nhau. Phát hiện được nhiều sự kiện thật hơn thì bộ lọc ít loại nhầm bản ghi liên quan. Cái giá là tỷ lệ trích đúng nhãn gốc thấp hơn (0,712 so với 0,915 của hệ cơ sở).

![](report/gon2_figures/n07_coverage_chain.png){width=15.5cm}

@@CAP:fig:coverage|F1 theo sự kiện, độ phủ sự kiện, nDCG@10 và số câu truy vấn trả lời được của ba hệ trên tập kiểm tra@@

@@NOTE:Nguồn: final_numbers_20261110.json (nDCG@10 và câu trả lời ở chế độ kết hợp, tiếng Anh, bộ lọc chuẩn).@@

Câu hỏi gốc là kết hợp có tốt hơn từng thành phần không; xét theo nDCG@10, trên dữ liệu này là không. Với ba kho của hệ mốc, hệ cơ sở và LBR chính, chế độ kết hợp thấp hơn chế độ chỉ ngữ nghĩa −0,111, −0,075 và −0,087, khoảng tin cậy không chứa 0; riêng kho LBR ứng dụng, chiều này đảo lại (+0,040). Chế độ kết hợp gần như trùng chế độ chỉ lọc (mọi hiệu không quá 0,013). Hiệu âm không do vài câu truy vấn ngoại lai: ở kho hệ mốc, trong 97 câu truy vấn có bản ghi liên quan, chế độ kết hợp thua ở 49 câu, hòa 33 câu và thắng 15 câu; ở kho LBR ứng dụng thì ngược lại, thua 18 và thắng 44.

Có ba điều cần lưu ý. Chế độ chỉ ngữ nghĩa không tôn trọng điều kiện: chỉ khoảng 27% kết quả của nó thỏa bộ lọc ở ba kho này (49% ở kho LBR ứng dụng), so với 1,000 của chế độ kết hợp, nên nDCG cao hơn của nó không có nghĩa là nó đáp ứng câu truy vấn có điều kiện tốt hơn. Chênh lệch tập trung ở câu truy vấn nhiều lớp và câu truy vấn quan hệ thời gian; ở kho hệ mốc, nhóm câu quan hệ thời gian đạt 0,126 với chế độ kết hợp so với 0,426 với chế độ chỉ ngữ nghĩa. Nguyên nhân là bộ lọc chạy trên sự kiện dự đoán: chỉ bản ghi mà SED đã dự đoán đủ mọi lớp và quan hệ trong câu truy vấn mới qua được. Đếm trực tiếp trên kho của hệ cơ sở, trong 705 cặp (câu truy vấn, bản ghi liên quan) có 349 cặp bị loại vì sự kiện dự đoán không thỏa bộ lọc (⟪fig:rq3failures⟫); ở kho LBR ứng dụng, số này giảm còn 127, đúng như dự đoán từ độ phủ cao hơn. Bộ phân tích câu hỏi chỉ làm đổi kết quả ở 4 đến 12 trên 97 câu truy vấn, nhỏ hơn nhiều so với phần do SED.

![](report/gon_figures/c09_retrieval_failures.png){width=15.5cm}

@@CAP:fig:rq3failures|Số phận của 705 cặp (câu truy vấn, bản ghi liên quan) ở chế độ kết hợp, theo kho sự kiện (tập kiểm tra, bộ lọc chuẩn)@@

@@NOTE:Nguồn: retrieval_failures_test_20261124.json. Phân tích làm sau khi đã thấy kết quả trên tập kiểm tra, chỉ đọc lại danh sách đã lưu.@@

Phân tích trên cũng cho thấy chế độ kết hợp thua không phải vì xếp sai mà vì trả quá ít kết quả: ở kho hệ mốc, 32/97 câu truy vấn có danh sách kết hợp rỗng. Đây là quan sát trên tập kiểm tra. Từ đó nhóm thử chế độ bổ sung (mục 4.7, ⟪fig:backfill⟫): giữ nguyên danh sách kết hợp, rồi lấp chỗ trống bằng kết quả chỉ ngữ nghĩa. Chế độ này không có tham số để chỉnh, và văn liệu về truy hồi lai cũng cho thấy cách trộn hai nguồn xếp hạng tốt nhất phụ thuộc vào dữ liệu [@bruch2023fusion].

![](report/gon_figures/r13_rq3_backfill.png){width=14cm}

@@CAP:fig:rq3backfill|nDCG@10 của ba chế độ trên tập kiểm tra; số trên cột cam là tỷ lệ kết quả của chế độ bổ sung thỏa bộ lọc@@

@@NOTE:Nguồn: retrieval_backfill_test_20261124.json (bộ lọc chuẩn, tiếng Anh).@@

Chế độ bổ sung cao hơn cả hai chế độ gốc ở cả bốn kho (⟪fig:rq3backfill⟫), mọi khoảng tin cậy ghép cặp đều không chứa 0: so với chỉ ngữ nghĩa, mức tăng là +0,041 đến +0,097; so với kết hợp là +0,057 đến +0,160. Ở ba kho này, phần lớn câu truy vấn hòa với chế độ chỉ ngữ nghĩa, và với bộ lọc chuẩn, số câu thua ở mọi so sánh không quá 5 trên 97; câu truy vấn tiếng Việt và bộ lọc do bộ phân tích sinh ra cho cùng chiều. Cái giá là chỉ 29% đến 31% kết quả thỏa bộ lọc ở ba kho này (57% ở kho LBR ứng dụng); phần còn lại là gợi ý gần nghĩa. Vì vậy ứng dụng tách hai phần: câu trả lời chỉ khẳng định trên phần thỏa bộ lọc, phần gần nghĩa chỉ hiện như gợi ý.

Ở mọi cấu hình, tỷ lệ khẳng định thiếu bằng chứng của câu trả lời là 0,000: câu trả lời không vượt ra ngoài những gì kho chứa, và kho thiếu thì câu trả lời cũng thiếu. Độ đúng bộ lọc 1,000 chỉ cho biết kết quả nhất quán với sự kiện dự đoán trong kho, không cho biết đúng với âm thanh.

Về bộ phân tích câu hỏi, nó cho đầu ra đúng lược đồ ở 240/240 câu (⟪tbl:parser⟫). Độ đúng hoàn toàn là 0,855 trên 200 câu theo mẫu và 0,925 trên 40 câu diễn đạt lại. Lỗi chủ yếu nằm ở điều kiện thời gian, độ đúng chỉ 0,767: đảo vai trò a và b, nhầm "within" thành "overlaps", hay bỏ ràng buộc thời lượng. Với bộ lọc do bộ phân tích sinh ra, nDCG@10 của chế độ kết hợp thấp hơn bộ lọc chuẩn từ 0,006 đến 0,015 trên tập kiểm tra; đây là lý do giao diện cho người dùng sửa thẻ bộ lọc.

@@CAP:tbl:parser|Đánh giá bộ phân tích câu hỏi@@

@@COLWIDTHS:20,8,14,14,15,14,15@@

@@INCLUDE:docs/thesis/tables/10_parser_l2.md|cols=1,2,3,4,5,6,7@@

## Mức tin cậy và thảo luận

⟪fig:maindiffs⟫ gom các hiệu chính của phần SED, mỗi hiệu kèm khoảng tin cậy, tập đo và cỡ mẫu. Hai hiệu của Câu hỏi nghiên cứu 1 và hiệu giữa hệ cơ sở với hệ mốc có khoảng tin cậy chứa 0; hiệu SED v2 so với SED v1 và hai hiệu của LBR chính thì không.

![](report/gon_figures/c01_main_differences.png){width=15.5cm}

@@CAP:fig:maindiffs|Các hiệu F1 theo sự kiện micro chính của báo cáo, kèm KTC 95% bootstrap ghép cặp (điểm rỗng: dự đoán ngoài mẫu; điểm đặc: tập kiểm tra)@@

@@NOTE:Nguồn: final_numbers_20261110.json, rq1_multirun_bootstrap_sedv2_vs_v1_20260926.json (đổi dấu thành SED v2 − SED v1), lbr_context_20261123.json.@@

Tập kiểm tra không được dùng "một lần" theo nghĩa đen: sổ ghi có 42 lượt đánh giá SED trên tập kiểm tra, cùng các lượt đo mô tả và truy hồi. Điều nhóm bảo đảm hẹp hơn: mỗi cấu hình đã khóa chỉ được đo một lần, và không cấu hình nào được chọn lại sau khi xem kết quả.

Còn ba điểm cần nói thẳng. Một là thứ hạng trên tập phát triển dự báo kém thứ hạng trên tập kiểm tra (ở vòng chọn hệ mốc, tương quan hạng Spearman chỉ là ρ = 0,62); với LBR chính, hiệu ngoài mẫu (+0,0990) và hiệu trên tập kiểm tra (+0,1159) cùng hướng, là bằng chứng chống quá khớp mạnh hơn mọi lượt đo đơn lẻ. Hai là thiết kế của LBR được thăm dò trên chính dữ liệu ngoài mẫu dùng để chọn, và ý tưởng chế độ bổ sung đến từ phân tích lỗi trên tập kiểm tra; cấu hình được khóa trước khi đo, nhưng hướng thử vẫn do kết quả trước gợi ý. Ba là khoảng tin cậy không hiệu chỉnh cho việc so nhiều lần: so sánh chính (LBR chính với hệ cơ sở) được định trước, các so sánh phụ không nên đọc như kết luận.

Nhìn chung, các kết quả quy về luận điểm ở Chương 1: độ đúng của mô tả và câu trả lời phụ thuộc chủ yếu vào độ phủ sự kiện của bước phát hiện. Bộ sinh có ràng buộc không tự thêm nguồn âm ngoài danh sách (Câu hỏi nghiên cứu 2), và bộ lọc cứng chỉ trả bản ghi thỏa điều kiện trên sự kiện đã lưu (Câu hỏi nghiên cứu 3), nên khi so với âm thanh thật, lỗi còn lại chủ yếu đến từ SED. Bộ phân tích câu hỏi và bộ đo ảo giác có lỗi riêng, đã đo ở trên.

LBR chính cải thiện rõ F1 theo sự kiện nhưng không cải thiện truy hồi (0,383 so với 0,404, khoảng tin cậy chồng nhau) và làm mô tả theo mẫu bỏ sót nhiều hơn so với nhãn gốc (0,342 lên 0,415, tập phát triển), vì nó không tăng độ phủ sự kiện (0,5351 xuống 0,5108). Khi độ phủ tăng thì cả hai bước sau đều tốt lên (⟪fig:coverage⟫): kho của LBR ứng dụng (độ phủ 0,8203) có nDCG@10 kết hợp 0,670 và mô tả bỏ sót 0,107 so với nhãn gốc, đổi lại ảo giác so với nhãn gốc tăng (0,022 lên 0,178) và tỷ lệ trích đúng nhãn gốc giảm (0,915 xuống 0,712); chế độ bổ sung, vốn tăng độ phủ ở bước truy hồi, cao hơn cả hai chế độ gốc ở cả bốn kho. Hướng cải tiến có tác dụng vì vậy là tăng độ phủ sự kiện, chứ không chỉ tăng F1 theo sự kiện.

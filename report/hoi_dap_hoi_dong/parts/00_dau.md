---
title: "Câu hỏi của hội đồng và cách trả lời"
subtitle: "Ôn bảo vệ theo slide v82 và báo cáo KHOA_LUAN_v3"
date: "22/12/2026"
toc-title: "Mục lục"
---

# Cách dùng tài liệu

Tài liệu gom các câu hội đồng có thể hỏi khi nghe trình bày slide `slide_bao_ve_hoi_dong_v82.pptx` (20 slide chính, 20 slide phụ lục) và đọc báo cáo `KHOA_LUAN_v3` (110 trang). Mỗi câu có câu trả lời mẫu viết theo giọng nói, chỗ để kiểm lại trong báo cáo, và các câu hỏi nối tiếp thường gặp.

Mọi con số trong câu trả lời đều có trong báo cáo v3 hoặc trên slide. Vài chi tiết chỉ có trong nhật ký dự án (các tệp ADR, không có trong báo cáo) được ghi rõ "nhật ký dự án" hoặc "(ADR)"; chỉ nói các chi tiết đó khi thầy hỏi sâu, vì hội đồng không tra lại được trong báo cáo.

Tài liệu có 141 câu hỏi kèm câu trả lời mẫu (phần A đến E), 10 tình huống (phần F), 21 khái niệm nền (phần G) và 3 câu hỏi lại hội đồng (phần H), chia làm tám phần:

| Phần | Nội dung | Khi nào dùng |
|---|---|---|
| A | Mười hai câu gần như chắc chắn bị hỏi | Học kỹ trước tiên |
| B | Câu hỏi theo từng slide chính (slide 3 đến 18) | Ôn theo thứ tự trình bày |
| C | Câu hỏi từ 20 slide phụ lục | Khi thầy hỏi sâu vào một bảng |
| D | Câu hỏi chung theo chủ đề: thống kê, mô hình, RAG, ứng dụng, đóng góp, phân công, hạn chế | Ôn lần hai |
| E | Câu hỏi bẫy và câu hỏi vặn | Ôn trước hôm bảo vệ |
| F | Tình huống trong buổi bảo vệ | Đọc một lần |
| G | Kiến thức nền, mỗi khái niệm vài câu | Khi bị hỏi định nghĩa |
| H | Câu hỏi nhóm hỏi lại hội đồng | Cuối buổi |

Cách đọc mỗi câu hỏi:

- dòng nghiêng dưới tiêu đề cho biết người trả lời chính, slide liên quan và chỗ trong báo cáo; **[P]** là Phạm Hoàng Phát, **[T]** là Thân Trọng Tính, chia theo bảng phân công ở Phụ lục D của báo cáo v3 (câu A12);
- khung nền xanh là câu trả lời mẫu, khoảng 30 đến 60 giây khi nói;
- khung nền vàng là chỗ dễ nói sai hoặc dễ bị bắt bẻ;
- "Hỏi tiếp" là câu thầy thường hỏi nối, kèm ý trả lời ngắn.

## Nguyên tắc khi trả lời

1. **Câu đầu tiên là ý chính**, sau đó mới lý do và số. Nếu thầy ngắt giữa chừng, ý chính đã được nói.
2. **Nhận chỗ yếu ngay** ("Dạ đúng ạ"), rồi nói nhóm đã làm gì hoặc đã ghi vào hạn chế ở mục nào. Không cãi, không né.
3. **Không nói "lần đầu", "vượt trội", "chứng minh", "đột phá".** Nói "trong phạm vi nhóm em tra cứu", "cao hơn rõ", "khoảng tin cậy không chứa 0".
4. **Luôn nói rõ số đo trên tập nào**: dự đoán ngoài mẫu (564 bản ghi) hay tập kiểm tra (139 bản ghi); LBR chính hay LBR ứng dụng; so với danh sách sự kiện dự đoán hay so với nhãn gốc; micro hay macro.
5. **Không biết thì nói không biết**: "Dạ phần này nhóm em chưa đo" hoặc "chưa thử", rồi nói nếu làm thì sẽ làm thế nào. Không đoán số.
6. **Chỉ vào slide phụ lục** khi câu hỏi cần bảng số. Bảng dưới cho biết slide nào chứa gì.

| Slide | Nội dung | Báo cáo |
|---|---|---|
| 21 | Vòng chọn thứ nhất: các bộ mã hóa | Bảng 4.3 |
| 22 | Vòng chọn thứ hai: thay bộ mã hóa | Bảng 4.4 |
| 23 | SED trên tập kiểm tra | Bảng 6.6 |
| 24 | F1 theo bốn cách đo | Bảng 6.7 |
| 25 | Mốc so sánh DCASE | Bảng 6.8 |
| 26 | LBR so với các cách đơn giản hơn | Bảng 6.5 |
| 27 | Ví dụ sửa biên S-0443 | |
| 28 | Ví dụ chấm lại S-0156 | |
| 29 | Cái giá của LBR chính | Bảng 6.7, mục 6.4 |
| 30 | F1 theo từng loại âm | Hình 6.3 |
| 31 | Kiểm trùng và tập chia | Bảng 3.1, 3.2 |
| 32 | Mô hình phân loại DataSEC | Bảng 6.2 |
| 33 | Câu hỏi 1 | Bảng 6.4 |
| 34 | Câu hỏi 2 | Bảng 6.9 |
| 35 | Câu hỏi 3 | Bảng 6.10 |
| 36 | Ba chế độ truy hồi | Hình 6.7 |
| 37 | Bộ phân tích câu hỏi | Bảng 6.11 |
| 38 | Bảy mục tiêu và mức đạt | Bảng 7.1 |
| 39 | Đóng góp | |
| 40 | So với nghiên cứu gần nhất | Chương 2 |

## Bảng số cần thuộc

Không cần thuộc mọi số trong báo cáo. Đây là các số hay bị hỏi lại; cột cuối là chỗ kiểm.

| Số | Nghĩa | Ở đâu |
|---|---|---|
| 5.048 đoạn, 23,71 giờ | DataSEC, nhãn theo đoạn, 22 lớp | Mục 3.1 |
| 717 bản ghi, 18,68 giờ, 4.034 sự kiện | DataSED, nhãn mạnh, 21 lớp đa âm | Mục 3.1 |
| 438 / 137 / 142 | Tập chia DataSED (huấn luyện, phát triển, kiểm tra) | Bảng 3.2 |
| 134 và 139 | Số bản ghi có nhãn đa âm ở tập phát triển và tập kiểm tra | Mục 3.4 |
| 564 | Bản ghi có nhãn của tập huấn luyện cộng tập phát triển; nơi tính dự đoán ngoài mẫu | Mục 4.3 |
| 3 nhóm, 11 đoạn (0,2179%) | Nhóm trùng giữa hai bộ; số đoạn DataSEC bị loại | Mục 3.3 |
| 35 cặp (10 / 1 / 24) | Cặp nghe duyệt tay: trùng, không chắc, khác | Mục 3.3 |
| 1,0000 và 0,9205 | Cặp giống thấp nhất và cặp ngẫu nhiên cao nhất khi chọn ngưỡng | Mục 3.3 |
| 0,8466 | Macro-F1 phân loại DataSEC, 22 lớp, 676 / 740 đoạn đúng | Bảng 6.2 |
| −0,0029 [−0,0254; +0,0199] | Câu hỏi 1, hiệu C − B, SED v2 | Bảng 6.4 |
| 0,2342 → 0,3332 | F1 micro ngoài mẫu: hệ cơ sở → LBR chính | Bảng 4.6, 6.5 |
| 0,1806 → 0,2965 | F1 micro tập kiểm tra: hệ cơ sở → LBR chính | Bảng 6.6 |
| 0,1366 → 0,2356 | F1 macro tập kiểm tra | Bảng 6.6 |
| +0,1159 [+0,0741; +0,1593] | Hiệu micro trên tập kiểm tra | Bảng 6.6 |
| 0,5785 | F1 theo sự kiện giữa hai lần gán nhãn (8 cặp); LBR chính đạt khoảng 51% | Bảng 6.7 |
| 0,5351 / 0,5108 / 0,8203 | Độ phủ sự kiện: hệ cơ sở / LBR chính / LBR ứng dụng | Bảng 6.7 |
| 592 / 3.294; 789 | Sự kiện hệ cơ sở khớp đúng (ngoài mẫu); sự kiện bị bỏ dù xác suất ≥ 0,9 | Hình 4.2 |
| 0,4641 | Trần nếu sửa đúng biên mọi hộp trong ±1 s | Bảng 6.5 |
| 147 / 271 | Số đặc trưng mỗi biên; số chiều đầu vào bộ chấm lại | Bảng 4.5, mục 4.5 |
| 0,005 đến 0,022 | Ảo giác của cách viết tự do (so với dự đoán) | Bảng 6.9 |
| 34% đến 42% | Số lớp có thật bị mô tả bỏ sót, so với nhãn gốc | Mục 6.6 |
| 0,415 / 0,383 / 0,404 / 0,670 | nDCG@10 chế độ kết hợp của bốn kho | Bảng 6.10 |
| +0,041 đến +0,097 | Chế độ bổ sung hơn chế độ chỉ ngữ nghĩa | Hình 6.7 |
| 0,000 | Tỷ lệ khẳng định thiếu bằng chứng, mọi cấu hình | Bảng 6.10 |
| 0,855 / 0,925 / 0,767 | Bộ phân tích câu hỏi: đúng hoàn toàn (câu mẫu, câu diễn đạt lại); đúng điều kiện thời gian | Bảng 6.11 |
| 3,89 s; 0,22 s | Trung vị phân tích một bản ghi trên CPU; một truy vấn | Bảng 5.2 |
| 42 | Số lượt đánh giá SED trên tập kiểm tra trong sổ ghi | Mục 6.8 |
| 3,0 / 75,5 / 90,4 triệu | Số tham số Frame-MobileNet / CNN14 / BEATs | Bảng 4.3 |

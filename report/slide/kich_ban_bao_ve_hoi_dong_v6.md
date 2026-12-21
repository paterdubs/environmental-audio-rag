# Kịch bản bảo vệ khóa luận trước hội đồng (bộ slide v6)

Dùng cùng `report/slide_bao_ve_hoi_dong_v6.pptx`: 19 slide chính (bìa, nội dung, 16 slide của năm phần, cảm ơn) và 10 slide phụ lục. Năm phần: giới thiệu bài toán, luồng bài toán, điểm mới LBR, kết quả và độ đo, kết luận. Tệp này là nguồn của ghi chú người nói trong PowerPoint: sửa lời ở đây rồi dựng lại slide (`scripts.build_defense_slides --style v6`), không sửa ghi chú trong PowerPoint. Bản Word để cầm đọc: `scripts.thesis_slides.script_docx --source report/slide/kich_ban_bao_ve_hoi_dong_v6.md`.

**Cách dùng**

- Chữ thường: đọc thành tiếng, giọng nói chuyện với hội đồng, không cần thuộc từng chữ. Dòng *Chỉ vào* (in nghiêng): lúc đó đưa chuột tới đâu, không đọc.
- Phần lớn slide là hình ví dụ thay cho chữ: nói theo hình, chỉ vào đúng chỗ đang nói.
- Thời lượng: khoảng 14–15 phút nếu đọc đủ. GVHD và giảng viên phản biện đã nghe báo cáo chi tiết, nên phần mở đầu chỉ cần để các thầy cô còn lại nắm được bài toán.
- Slide có thể bỏ khi thiếu giờ (ghi "có thể bỏ" ở tiêu đề mục): slide 2 (nội dung), slide 5 (ứng dụng), slide 10 (ví dụ chấm lại), slide 12 (độ đo), slide 14 (F1 theo lớp), slide 17 (sơ đồ đóng góp). Bỏ cả sáu còn khoảng 10–11 phút. Khi bỏ slide nào, chỉ cần nói một câu nối sang slide sau.
- Hai người trình bày: Phát đọc slide 1–7 (bài toán, luồng, và chỗ hỏng nhóm tìm ra), Tính đọc slide 8–19 (LBR, kết quả, kết luận). Chỗ đổi người có dấu ⇄.
- Mọi số hiện trên slide đều có trong lời đọc của slide đó (`check_sync` kiểm). Với câu có số, nói ý trước rồi mới đọc số, đọc chậm.
- Hai bản ghi ở slide 8–10 (S-0156, S-0443) là ví dụ nhóm em chọn vì LBR sửa được nhiều sự kiện, không phải bản ghi đại diện; nếu hội đồng hỏi thì nói rõ như vậy, kết quả chung nằm ở slide 11 và 13.
- Nhãn màu sau tên phần ở góc trên (nhóm tìm ra, nhóm đề xuất, phát triển thêm, dùng lại) cho biết phần đó thuộc mức đóng góp nào; giải thích ở slide 17.
- Phụ lục (sau slide cảm ơn) không trình bày; mở khi hội đồng hỏi. Mỗi slide phụ lục có lời gợi ý trả lời ở cuối tệp này.

---

## Slide 1 · Bìa (khoảng 20 giây, Phát)

Dạ, nhóm em xin kính chào quý thầy cô trong hội đồng. Nhóm em gồm em, Phạm Hoàng Phát, và bạn Thân Trọng Tính, dưới sự hướng dẫn của Tiến sĩ Huỳnh Công Bằng và Tiến sĩ Nguyễn Minh Hạnh. Hôm nay nhóm em xin trình bày khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".

---

## Slide 2 · Nội dung (khoảng 15 giây, Phát, có thể bỏ)

*Chỉ vào: năm chặng, từ trái sang phải.*

Bài trình bày đi qua năm chặng: bài toán, luồng xử lý, điểm mới của nhóm em là LBR, kết quả, và kết luận. Chặng thứ ba tô xanh là phần chính. Em trình bày hai chặng đầu và chỗ hỏng nhóm em tìm ra; bạn Tính trình bày từ LBR trở đi ạ.

---

## Slide 3 · 1.1 Bài toán (khoảng 1 phút, Phát)

Thưa quý thầy cô, một máy đo tiếng ồn hiện nay chỉ cho biết nơi đó ồn bao nhiêu. Nó không cho biết đó là tiếng gì, bắt đầu lúc nào, kéo dài bao lâu.

*Chỉ vào: sóng âm bên trái.*

Đầu vào là một bản ghi âm dài, ví dụ bản ghi S-0009 dài khoảng hai phút: có tiếng chim suốt bản ghi, tiếng sấm hoặc pháo, máy bay phản lực, xe chạy qua, và có lúc các âm chồng lên nhau.

*Chỉ vào: ô 1.*

Đầu ra thứ nhất là dòng thời gian sự kiện: mỗi loại âm một làn, mỗi thanh màu cho biết âm đó bắt đầu và kết thúc ở giây nào.

*Chỉ vào: ô 2.*

Thứ hai là câu mô tả. Câu này chỉ được viết từ dòng thời gian, nên máy kiểm tra được là có nói sai hay không.

*Chỉ vào: ô 3.*

Thứ ba là hỏi đáp: hỏi "xe chạy qua lúc nào", hệ thống trả lời khoảng giây nào và bấm vào là nghe lại đúng đoạn đó. Câu mô tả và câu trả lời trên hình là minh họa nhóm em viết từ nhãn gốc.

Hệ thống chỉ nói về nguồn âm. Nói "có tiếng kính vỡ" là được; còn "có đột nhập" thì không, vì dữ liệu không đủ cơ sở cho kết luận đó.

---

## Slide 4 · 2.1 Luồng ba bước (khoảng 1 phút, Phát)

*Chỉ vào: hình, từ trái sang phải.*

Hệ thống chạy theo ba bước. Bước một là phát hiện sự kiện, gọi tắt là SED: mô hình nghe bản ghi và cho ra các hộp sự kiện có giây bắt đầu, giây kết thúc. Ô màu xanh lá ngay sau đó là LBR, điểm mới của nhóm em, sẽ trình bày ở phần 3. Kết quả là dòng thời gian sự kiện. Từ dòng thời gian này, bước hai sinh câu mô tả, bước ba trả lời câu hỏi theo kiểu RAG: lọc đúng điều kiện trước, rồi xếp theo nghĩa.

Mỗi bước gắn với một câu hỏi nghiên cứu, ghi cạnh từng bước: học thêm DataSEC có giúp phát hiện không, ràng buộc câu mô tả có giảm ảo giác không, và kết hợp lọc với tìm theo nghĩa có hơn không.

Điều quan trọng là: mô tả và hỏi đáp chỉ dùng những gì bước phát hiện tìm ra. Bước một bỏ sót thì hai bước sau cũng bỏ sót.

*Chỉ vào: ba số dưới hình.*

Dữ liệu chính là bộ DataSED: 717 bản ghi, 21 loại âm môi trường, có nhãn giây bắt đầu và kết thúc. Bộ DataSEC có 5.048 đoạn âm ngắn, chỉ có nhãn loại âm, dùng cho câu hỏi 1.

---

## Slide 5 · 2.2 Ứng dụng (khoảng 30 giây, Phát, có thể bỏ)

*Chỉ vào: ảnh màn hình.*

Đây là ứng dụng của nhóm em: dòng thời gian có sóng âm, các sự kiện xếp theo làn, mô tả bên dưới. Khi đặt câu hỏi, câu trả lời có các mốc thời gian, bấm vào là nghe đúng đoạn âm đó.

*Chỉ vào: ba số bên phải.*

Hệ thống chạy trên CPU. Phân tích một bản ghi mất trung vị 3,89 giây, hệ số thời gian thực 0,072, tức nhanh hơn thời gian thật nhiều lần. Một lần truy vấn mất khoảng 0,221 giây.

---

## Slide 6 · 3.1 Đổi mô hình: không vượt hệ cơ sở (khoảng 1 phút, Phát)

Sang phần 3, điểm mới. Em xin kể đúng quá trình nhóm em đi tới LBR.

Hệ cơ sở là hệ phát hiện tốt nhất nhóm em có trước LBR. Để so công bằng mà chưa đụng tới tập kiểm tra, nhóm em dùng dự đoán ngoài mẫu trên 564 bản ghi: mỗi bản ghi được dự đoán bởi một mô hình chưa từng học bản ghi đó.

*Chỉ vào: biểu đồ, từng dòng.*

Cách làm thông thường là đổi mô hình mạnh hơn. Nhóm em đã thử bảy hướng: thêm transformer, mô hình BEATs, tổ hợp nhiều mô hình, tăng cường dữ liệu. Kết quả nằm quanh vạch 0: hiệu so với hệ cơ sở chỉ từ −0,0290 đến +0,0002. Không hướng nào có khoảng tin cậy nằm hẳn bên phải 0. Tức là đổi mô hình không giải quyết được vấn đề, nên nhóm em quay lại tìm xem lỗi thật sự nằm ở đâu.

---

## Slide 7 · 3.2 Tìm ra chỗ hỏng: biên hộp (khoảng 1 phút, Phát ⇄)

Nhóm em đếm từng sự kiện mà hệ cơ sở bỏ sót, vẫn trên dự đoán ngoài mẫu.

*Chỉ vào: số đầu tiên.*

Hệ cơ sở chỉ khớp đúng 592 trên 3.294 sự kiện.

*Chỉ vào: biểu đồ trái, rồi cột đỏ bên phải.*

Trong số bị bỏ sót, phần lớn là không có hộp cùng lớp nào. Nhưng nhìn vào xác suất của mô hình ở những sự kiện đó, có tới 789 sự kiện mô hình cho xác suất từ 0,9 trở lên. Nghĩa là mô hình đã nghe thấy, chỉ là hộp sự kiện bị loại ở bước ghép hộp. Phần còn lại là có hộp nhưng lệch biên.

*Chỉ vào: số đỏ cuối.*

Độ lệch này có hướng: với các lớp kéo dài như tàu hỏa, máy bay phản lực, hộp thường mở sớm khoảng −1,5 giây. Lỗi có hệ thống như vậy thì có thể học để sửa. Đó là ý tưởng của LBR.

⇄ Phần phương pháp LBR và kết quả, em xin mời bạn Tính trình bày ạ.

---

## Slide 8 · 3.3 LBR: bốn bước trên một bản ghi (khoảng 1 phút 15 giây, Tính)

Dạ, em là Tính. Từ chẩn đoán đó, nhóm em đề xuất LBR, tức tinh chỉnh biên học được. Em xin đi qua bốn bước trên một đoạn của bản ghi S-0156, tiếng chuông.

*Chỉ vào: ô 1.*

Bước một: lấy các hộp ứng viên từ bước ghép hộp, kể cả hộp có điểm chỉ từ 0,5, trong khi hệ cơ sở chỉ giữ hộp từ 0,9.

*Chỉ vào: ô 2.*

Bước hai: quanh mỗi biên, đọc đường xác suất của mô hình trong cửa sổ bốn giây về mỗi phía, thành 147 đặc trưng.

*Chỉ vào: ô 3.*

Bước ba: bộ tinh chỉnh, là một mô hình cây tăng cường gradient, dự đoán biên nên dời bao nhiêu, rồi dời biên đầu và biên cuối.

*Chỉ vào: ô 4.*

Bước bốn: bộ chấm lại tính xác suất mỗi hộp là đúng, rồi quyết định giữ hay bỏ.

Cả hai bộ học trên dự đoán ngoài mẫu của hệ cơ sở, theo kiểu học chéo lồng nhau để nhãn không lọt vào bước đo. Khác Ebbers năm 2024 đặt biên bằng luật cố định, và Schmid năm 2026 học biên trong mô hình, LBR học sau mô hình nên không phải huấn luyện lại SED.

---

## Slide 9 · 3.4 Ví dụ: sửa biên (khoảng 45 giây, Tính)

*Chỉ vào: ba làn phía trên.*

Ví dụ thứ nhất là bản ghi S-0443, tiếng xưởng, có năm sự kiện. Hệ cơ sở có đủ năm hộp, nhưng chỉ một hộp khớp: các hộp còn lại lệch biên quá dung sai. Sau LBR, cả năm hộp đều khớp.

*Chỉ vào: hai ô phóng to.*

Phóng to biên đầu của hai sự kiện: vạch xanh của hệ cơ sở nằm sớm hơn nhãn, ra ngoài dải dung sai 0,2 giây; vạch xanh lá sau LBR nằm trong dải. Đây đúng là kiểu lỗi mở sớm nhóm em thấy ở phần chẩn đoán.

---

## Slide 10 · 3.5 Ví dụ: chấm lại hộp (khoảng 45 giây, Tính, có thể bỏ)

*Chỉ vào: đường xác suất và làn hộp ứng viên.*

Ví dụ thứ hai là bản ghi S-0156 lúc nãy. Mô hình nghe thấy cả năm tiếng chuông: đường xác suất lên cao ở cả năm chỗ, và chỗ nào cũng có hộp ứng viên.

*Chỉ vào: hộp viền đỏ đứt nét.*

Nhưng hệ cơ sở chỉ giữ hộp có điểm từ 0,9, nên một hộp có điểm sát ngưỡng bị bỏ; trong các hộp còn lại cũng chỉ hai hộp khớp.

*Chỉ vào: làn LBR chính.*

LBR chấm lại nên giữ hộp đó, đồng thời sửa biên các hộp khác: cả năm sự kiện đều khớp. Đây là cùng loại lỗi với 789 sự kiện bị bỏ dù xác suất cao ở phần chẩn đoán.

---

## Slide 11 · 3.6 Bước ngoặt: kết quả ngoài mẫu (khoảng 1 phút, Tính)

Hai ví dụ vừa rồi là chọn để minh họa. Còn đây là kết quả trên toàn bộ dữ liệu ngoài mẫu.

*Chỉ vào: ba dòng xanh lá dưới cùng.*

Cùng biểu đồ ở slide 3.1, thêm ba cấu hình LBR: bảy hướng đổi mô hình nằm quanh 0, còn LBR nằm hẳn bên phải. Đây là bước ngoặt của đề tài.

*Chỉ vào: các số bên phải.*

F1 theo sự kiện ngoài mẫu tăng từ 0,2342 của hệ cơ sở lên 0,3332 với LBR chính. Hiệu là +0,0990, khoảng tin cậy từ +0,0761 đến +0,1200, không chứa 0.

Nếu biết trước biên đúng và sửa hoàn hảo, mức trần là 0,4641. LBR chính đi được khoảng 43% quãng đường từ hệ cơ sở tới mức trần đó, nên vẫn còn chỗ cải thiện tiếp.

---

## Slide 12 · 4.1 Độ đo (khoảng 45 giây, Tính, có thể bỏ)

Sang phần 4, kết quả. Em xin nói nhanh cách đo trước.

*Chỉ vào: hình ví dụ.*

Chỉ số chính là F1 theo sự kiện: một dự đoán chỉ tính là đúng khi điểm bắt đầu lệch không quá 0,2 giây. Vì chỉ số này rất khắt khe, nhóm em đo thêm độ phủ sự kiện: sự kiện được xem là đã phát hiện nếu dự đoán phủ ít nhất 10% thời lượng của nó.

*Chỉ vào: hàng chữ dưới hình.*

Câu mô tả đo bằng tỷ lệ ảo giác và bỏ sót; truy hồi đo bằng nDCG@10. Mọi phép so sánh có khoảng tin cậy 95%, bootstrap ghép cặp 1.000 lần; khoảng nào chứa 0 thì nhóm em không gọi là cải thiện.

---

## Slide 13 · 4.2 LBR trên tập kiểm tra (khoảng 1 phút, Tính)

LBR được chọn hoàn toàn trên dữ liệu ngoài mẫu, khóa lại, rồi mới mở tập kiểm tra một lần.

*Chỉ vào: biểu đồ cột.*

Trên tập kiểm tra gồm 139 bản ghi, LBR chính đạt F1 theo sự kiện micro 0,2965 và macro 0,2356. Hệ cơ sở đạt 0,1806 và 0,1366; hệ mốc, tức hệ trước hệ cơ sở, đạt 0,1643 và 0,1206.

*Chỉ vào: hai số bên phải.*

Hiệu micro so với hệ cơ sở là +0,1159, khoảng tin cậy 95% từ +0,0741 đến +0,1593, không chứa 0. Đây là cải thiện rõ nhất của đề tài, và nó giữ đúng hướng như trên dữ liệu ngoài mẫu.

---

## Slide 14 · 4.3 F1 theo từng loại âm (khoảng 45 giây, Tính, có thể bỏ)

*Chỉ vào: hai cột lớp, chấm xám rồi chấm xanh lá.*

Nhìn theo từng loại âm, vẫn trên 139 bản ghi kiểm tra: chấm xám là hệ cơ sở, chấm xanh lá là LBR chính. 16 trên 21 lớp tăng, nên cải thiện không đến từ một vài lớp.

*Chỉ vào: hai chấm đỏ.*

Hai lớp giảm nhẹ là nhạc và máy bay cánh quạt.

*Chỉ vào: các lớp ở mức 0.*

Ba lớp vẫn bằng 0 ở cả hai hệ: chim, xe nổ máy và xe chạy qua. Đó là chỗ còn phải cải thiện.

---

## Slide 15 · 4.4 Ba câu hỏi nghiên cứu (khoảng 1 phút 15 giây, Tính)

Còn đây là câu trả lời cho ba câu hỏi nghiên cứu, cả những kết quả không như nhóm em mong đợi.

*Chỉ vào: biểu đồ trái.*

Câu hỏi 1: học thêm trên DataSEC chưa tạo ra khác biệt đo được: hai cột gần bằng nhau, hiệu là −0,0029, khoảng tin cậy chứa 0. Ngược lại, học trước trên AudioSet thì giúp rõ: từ 0,0360 khi học từ đầu lên 0,0621.

*Chỉ vào: biểu đồ giữa.*

Câu hỏi 2: khi viết tự do, mô hình ngôn ngữ hay thêm bối cảnh không có trong bằng chứng, từ 0,259 đến 0,403 số mô tả. Ràng buộc bằng ngữ pháp đưa lỗi này về 0 ở cả bốn hệ phát hiện.

*Chỉ vào: biểu đồ phải.*

Câu hỏi 3: ở ba trong bốn kho, kết hợp lọc rồi xếp theo nghĩa lại thấp hơn chỉ tìm theo nghĩa, từ −0,075 đến −0,111 nDCG@10, vì bộ lọc loại mất các bản ghi mà bước phát hiện đã bỏ sót sự kiện. Nhóm em thêm chế độ bổ sung, lấp chỗ trống bằng kết quả gần nghĩa; chế độ này cao nhất ở cả bốn kho, hơn chỉ ngữ nghĩa từ +0,041 đến +0,097.

---

## Slide 16 · 4.5 Vì sao: độ phủ sự kiện (khoảng 1 phút, Tính)

Từ ba câu hỏi, nhóm em rút ra một nhận xét chung.

*Chỉ vào: biểu đồ đầu tiên.*

Nếu chỉ nhìn F1 theo sự kiện, LBR chính cao nhất.

*Chỉ vào: ba biểu đồ còn lại.*

Nhưng ở độ phủ sự kiện, ở truy hồi và ở số câu trả lời được, LBR ứng dụng mới đứng đầu, còn LBR chính gần như ngang hệ cơ sở. LBR ứng dụng là cấu hình ưu tiên tìm đủ sự kiện, dùng trong ứng dụng.

*Chỉ vào: dòng dưới.*

Lý do là mô tả và bộ lọc chỉ làm việc trên những sự kiện đã được phát hiện: SED bỏ sót thì mô tả bỏ sót, truy hồi cũng bỏ sót. LBR chính đặt biên khớp hơn nhưng không tìm thêm sự kiện. Vì vậy muốn cả hệ thống tốt lên thì phải tăng độ phủ sự kiện, chứ không chỉ tăng F1.

---

## Slide 17 · 5.1 Dùng lại, phát triển thêm và đề xuất (khoảng 45 giây, Tính, có thể bỏ)

Sang phần kết luận. Nhóm em xin nói rõ đâu là phần của nhóm em.

*Chỉ vào: hàng xám dưới cùng.*

Hàng dưới cùng là phần dùng lại: bộ dữ liệu, các mô hình nghe âm thanh, mô hình ngôn ngữ, cơ sở dữ liệu và thư viện tính chỉ số. Nhóm em chỉ chọn, cấu hình và so sánh.

*Chỉ vào: hàng viền cam, rồi hàng viền đỏ.*

Hàng thứ hai là phần phát triển thêm từ ý đã có, như kiểm trùng giữa hai bộ dữ liệu, ngữ pháp riêng cho từng bản ghi, chế độ bổ sung khi truy hồi. Hàng thứ ba là những điều nhóm em tìm ra khi đo, như hai bộ dữ liệu chung bản ghi gốc, và độ phủ sự kiện quyết định mô tả và truy hồi.

*Chỉ vào: ô xanh lá.*

Ô duy nhất tô đặc là phần nhóm em đề xuất: LBR.

---

## Slide 18 · 5.2 Kết luận (khoảng 45 giây, Tính)

*Chỉ vào: hai cặp cột.*

Hai cặp cột này tóm tắt đề tài. Nhờ LBR, F1 theo sự kiện trên tập kiểm tra tăng từ 0,1806 lên 0,2965. Nhưng độ phủ sự kiện gần như không đổi, 0,5351 và 0,5108; vì vậy mô tả và truy hồi chưa tốt lên theo.

*Chỉ vào: hai dòng xám bên phải.*

Hạn chế: tập kiểm tra còn nhỏ, chỉ 139 bản ghi, và hệ thống chưa được thử với bản ghi thu tại Việt Nam. Hướng phát triển là thu bản ghi tại Việt Nam để thử thực tế, và thử LBR trên bộ dữ liệu khác.

---

## Slide 19 · Cảm ơn (khoảng 15 giây, Tính)

Tóm lại trong một câu: LBR sửa đúng chỗ hỏng ở biên hộp; còn mô tả và câu trả lời đúng đến đâu là do độ phủ sự kiện, tức bước phát hiện tìm ra được bao nhiêu sự kiện. Phần trình bày của nhóm em đến đây là kết thúc. Nhóm em xin cảm ơn quý thầy cô đã lắng nghe, và rất mong nhận được câu hỏi và góp ý của quý thầy cô ạ.

---

# Phụ lục: gợi ý trả lời khi hội đồng hỏi

Các mục dưới đây là ghi chú của 10 slide phụ lục (sau slide cảm ơn). Không trình bày; mở đúng slide khi được hỏi.

---

## Phụ lục 1 · Kiến trúc hệ thống

Khi hỏi: hệ thống gồm những khối nào, chạy ra sao.

Hệ thống có hai giai đoạn. Huấn luyện một lần rồi khóa: dữ liệu được kiểm trùng và chia tập, năm mô hình Frame-MobileNet học trên năm phần dữ liệu, rồi cSEBB đặt hộp và LBR sửa hộp. Khi phục vụ có hai luồng: luồng phân tích nhận bản ghi, chạy phát hiện, sinh mô tả, lưu sự kiện vào PostgreSQL; luồng hỏi đáp tách câu hỏi thành bộ lọc, lọc bằng SQL rồi xếp theo vector BGE-M3, và trả lời kèm bằng chứng.

---

## Phụ lục 2 · Hai bộ dữ liệu

Khi hỏi: dữ liệu lấy ở đâu, bao nhiêu.

DataSEC có 5.048 đoạn ngắn, 23,71 giờ, chỉ có nhãn loại âm. DataSED có 717 bản ghi dài, 18,68 giờ, có nhãn giây bắt đầu và kết thúc. Hai bộ cùng nhóm tác giả, cùng miền âm thanh môi trường. DataSED là dữ liệu chính để huấn luyện và chấm điểm; DataSEC chỉ dùng cho câu hỏi 1.

---

## Phụ lục 3 · Kiểm trùng và chia tập

Khi hỏi: làm sao chắc không rò dữ liệu giữa tập học và tập kiểm tra.

Nhóm em so dấu vân tay âm thanh giữa hai bộ dữ liệu. Ví dụ đoạn Sirens-0046 của DataSEC trùng bản ghi S-0233 của DataSED, độ giống 1,000000 trên 35 giây. Sau khi nghe lại các cặp nghi ngờ, nhóm em loại 11 đoạn DataSEC. DataSED chia theo nhóm bản ghi trùng: 438 bản ghi huấn luyện, 137 phát triển, 142 kiểm tra.

---

## Phụ lục 4 · Ví dụ LBR: bản ghi S-0446

Khi hỏi: LBR sửa một hộp cụ thể như thế nào.

Đây là một hộp thật ở tập phát triển, lớp workshop. cSEBB mở hộp sớm hơn nhãn 0,92 giây, dù đường xác suất chỉ tăng vọt ngay trước biên đúng. Bộ tinh chỉnh dời biên đầu thêm 0,81 giây; sai số còn −0,11 giây ở biên đầu và 0,04 giây ở biên cuối, nằm trong dung sai, nên hộp thành khớp đúng. Đây là ví dụ nhóm em chọn để minh họa, không đại diện cho mọi hộp.

---

## Phụ lục 5 · Cái giá của LBR chính

Khi hỏi: LBR có làm xấu chỉ số nào không; vì sao ứng dụng dùng cấu hình khác.

Có. LBR chính đặt biên khớp hơn nhưng không tìm thêm sự kiện thật: độ phủ sự kiện giảm nhẹ từ 0,5351 xuống 0,5108, F1 theo đoạn giảm từ 0,7260 xuống 0,5965. Trên cùng dải ngưỡng log, PSDS-1 (đòi biên khớp) tăng từ 0,3061 lên 0,3512, còn PSDS-2 (chỉ đòi chồng lấp ít) giảm từ 0,7452 xuống 0,6116. LBR ứng dụng ưu tiên tìm đủ sự kiện, nhưng được đề ra sau khi xem kết quả ngoài mẫu, nên chỉ là cấu hình cho ứng dụng, không thay LBR chính làm số chính.

Nếu hỏi thêm cách đơn giản hơn: ngưỡng riêng từng lớp chỉ cho 0,2335, dịch thời điểm bắt đầu đồng loạt cho 0,2469, đều thấp hơn hẳn LBR chính. Áp LBR lên tổ hợp 3 lần huấn luyện khác, mức tăng vẫn là +0,1160, nên LBR không chỉ khớp với một mô hình.

---

## Phụ lục 6 · Quá trình cải thiện qua các phiên bản

Khi hỏi: trước LBR nhóm đã làm những gì.

Từ v1 sang v2, nhóm em giảm mức nén theo thời gian để giữ độ phân giải. Hệ mốc dùng Frame-MobileNet, loại đã học trước theo từng khung. Hệ cơ sở dùng 5 mô hình, mỗi mô hình học trên một phần dữ liệu, và suy luận bằng cửa sổ chồng nhau. Bước cuối là LBR.

---

## Phụ lục 7 · Câu hỏi 1 chi tiết

Khi hỏi: vì sao DataSEC không giúp.

Huấn luyện nhiều lần không cho kết quả giống hệt nhau, nên nhóm em so bằng nhiều lần chạy. Hiệu nhánh C trừ nhánh B là −0,0029, khoảng tin cậy từ −0,0254 đến 0,0199, chứa 0. DataSEC chỉ có nhãn loại âm, không có giây, nên giúp mô hình nhận ra âm nhưng không giúp đặt biên, mà lỗi chính lại nằm ở biên.

---

## Phụ lục 8 · Câu hỏi 2 chi tiết

Khi hỏi: bốn cách sinh mô tả khác nhau thế nào.

Bốn cách: theo mẫu; viết tự do bằng mô hình ngôn ngữ chạy trên máy; ràng buộc bằng ngữ pháp sinh từ danh sách sự kiện; ràng buộc cộng phủ, bắt nhắc sự kiện đầu tiên của mỗi lớp. Viết tự do thêm bối cảnh từ 0,259 đến 0,403 số mô tả; hai cách ràng buộc đưa về 0. Bỏ sót của ràng buộc cao nhất 0,081 khi danh sách dày; ràng buộc cộng phủ giữ bỏ sót bằng 0.

---

## Phụ lục 9 · Câu hỏi 3 chi tiết

Khi hỏi: vì sao kết hợp lại thua chỉ ngữ nghĩa.

Trong 705 cặp câu hỏi và bản ghi liên quan, ở kho của hệ cơ sở có 349 cặp bị bộ lọc loại, vì sự kiện đã bị bỏ sót từ bước phát hiện. Chế độ bổ sung giữ danh sách kết hợp ở đầu, lấp phần trống bằng kết quả gần nghĩa: cao hơn chỉ ngữ nghĩa từ +0,041 đến +0,097. Đổi lại, chế độ chỉ ngữ nghĩa chỉ có khoảng 27% kết quả thỏa bộ lọc, còn chế độ kết hợp luôn thỏa; vì vậy giao diện tách riêng phần gần khớp.

---

## Phụ lục 10 · So với nghiên cứu gần nhất

Khi hỏi: khác gì so với các nghiên cứu khác.

Biên sự kiện: Ebbers năm 2024 dùng luật cố định, Schmid năm 2026 học trong mô hình; LBR học sau mô hình. Ảo giác mô tả: ECHO năm 2024 và TAC năm 2026 đo sau khi sinh; nhóm em chặn lúc sinh và kiểm cả thời gian, thứ tự. Kiểm trùng: Weck và Serra năm 2023 trong một bộ, Wijngaard năm 2025 giữa nhiều bộ; nhóm em áp cho DataSEC và DataSED, nghe lại 35 cặp. RAG: LA-RAG năm 2026 lọc theo cửa sổ thời gian; nhóm em thêm quan hệ trước, sau giữa hai sự kiện. DataSED: bài của Fredianelli năm 2025 chưa có mô hình cơ sở; trong phạm vi nhóm em tra cứu, chưa thấy ai báo kết quả SED trên bộ này.

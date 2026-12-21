# Kịch bản bảo vệ khóa luận trước hội đồng (bộ slide v6)

Dùng cùng `report/slide_bao_ve_hoi_dong_v6.pptx`: 13 slide chính (bìa, nội dung, 10 slide của năm phần, cảm ơn) và 15 slide phụ lục. Năm phần: bài toán, luồng xử lý, điểm mới LBR, kết quả, kết luận. Tệp này là nguồn của ghi chú người nói trong PowerPoint: sửa lời ở đây rồi dựng lại slide (`scripts.build_defense_slides --style v6`), không sửa ghi chú trong PowerPoint. Bản Word để cầm đọc: `scripts.thesis_slides.script_docx --source report/slide/kich_ban_bao_ve_hoi_dong_v6.md`.

**Cách dùng**

- Chữ thường: đọc thành tiếng, giọng nói chuyện với hội đồng, không cần thuộc từng chữ. Dòng *Chỉ vào* (in nghiêng): lúc đó đưa chuột tới đâu, không đọc.
- Bộ chính chỉ giữ điểm chính: bài toán, chỗ hỏng nhóm em tìm ra, ý tưởng LBR, và LBR cải thiện bao nhiêu phần trăm. Phần chi tiết nằm ở phụ lục.
- Thời lượng: khoảng 10 phút nếu đọc đủ. Khi thiếu giờ có thể bỏ slide 2 (nội dung), slide 10 (theo từng loại âm) và slide 11 (đóng góp); bỏ slide nào thì nói một câu nối sang slide sau.
- Hai người trình bày: Phát đọc slide 1–6 (bài toán, luồng, chỗ hỏng nhóm em tìm ra), Tính đọc slide 7–13 (LBR, kết quả, kết luận). Chỗ đổi người có dấu ⇄.
- Mọi số hiện trên slide đều có trong lời đọc của slide đó (`check_sync` kiểm). Phần trăm cải thiện tính từ hai số F1 trong báo cáo: ví dụ 0,1806 lên 0,2965 là tăng khoảng 64%. Với câu có số, nói ý trước rồi mới đọc số, đọc chậm.
- Nhãn màu ở cuối dòng dưới tiêu đề (nhóm tìm ra, nhóm đề xuất) cho biết phần đó thuộc mức đóng góp nào; giải thích ở slide 11.
- Phụ lục (sau slide cảm ơn) không trình bày; mở khi hội đồng hỏi. Mỗi slide phụ lục có lời gợi ý trả lời ở cuối tệp này.

---

## Slide 1 · Bìa (khoảng 20 giây, Phát)

Dạ, nhóm em xin kính chào quý thầy cô trong hội đồng. Nhóm em gồm em, Phạm Hoàng Phát, và bạn Thân Trọng Tính, dưới sự hướng dẫn của Tiến sĩ Huỳnh Công Bằng và Tiến sĩ Nguyễn Minh Hạnh. Hôm nay nhóm em xin trình bày khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".

---

## Slide 2 · Nội dung (khoảng 15 giây, Phát, có thể bỏ)

*Chỉ vào: năm chặng, từ trái sang phải.*

Bài trình bày có năm phần: bài toán, luồng xử lý, điểm mới của nhóm em là LBR, kết quả, và kết luận. Phần thứ ba tô vàng là phần chính. Em trình bày tới chỗ hỏng nhóm em tìm ra; bạn Tính trình bày từ LBR trở đi ạ.

---

## Slide 3 · 1.1 Bài toán (khoảng 1 phút, Phát)

Thưa quý thầy cô, một máy đo tiếng ồn hiện nay chỉ cho biết nơi đó ồn bao nhiêu, không cho biết đó là tiếng gì, bắt đầu lúc nào, kéo dài bao lâu.

*Chỉ vào: sóng âm bên trái.*

Đầu vào là một bản ghi âm dài, ví dụ bản ghi S-0009 dài khoảng hai phút, có tiếng chim, tiếng sấm hoặc pháo, máy bay, xe chạy qua, có lúc chồng lên nhau.

*Chỉ vào: ba ô bên phải.*

Hệ thống cho ra ba thứ. Một là dòng thời gian: mỗi loại âm một làn, thanh màu cho biết âm bắt đầu và kết thúc ở giây nào. Hai là câu mô tả, viết chỉ từ dòng thời gian nên máy kiểm tra được là có nói sai không. Ba là hỏi đáp: hỏi "xe chạy qua lúc nào", hệ thống trả lời khoảng giây nào, bấm vào là nghe lại. Câu mô tả và câu trả lời trên hình là minh họa nhóm em viết từ nhãn gốc.

---

## Slide 4 · 2.1 Luồng xử lý (khoảng 45 giây, Phát)

*Chỉ vào: hình, từ trái sang phải.*

Hệ thống chạy ba bước. Bước một là phát hiện sự kiện, gọi tắt là SED, cho ra các hộp sự kiện có giây bắt đầu và kết thúc. Ô xanh lá ngay sau đó là LBR, điểm mới của nhóm em. Từ dòng thời gian, bước hai sinh câu mô tả, bước ba trả lời câu hỏi theo kiểu RAG.

Điều quan trọng: mô tả và hỏi đáp chỉ dùng những gì bước phát hiện tìm ra. Bước một sai thì hai bước sau sai theo, nên nhóm em dồn sức vào bước một.

*Chỉ vào: ba số dưới hình.*

Dữ liệu chính là DataSED: 717 bản ghi, 21 loại âm môi trường, có nhãn giây bắt đầu và kết thúc. DataSEC có 5.048 đoạn âm ngắn, chỉ có nhãn loại âm.

---

## Slide 5 · 3.1 Thử đổi mô hình (khoảng 45 giây, Phát)

Sang phần chính. Em xin kể đúng quá trình nhóm em đi tới LBR.

*Chỉ vào: biểu đồ, từng dòng.*

Cách thông thường để phát hiện tốt hơn là đổi mô hình mạnh hơn. Nhóm em đã thử bảy hướng: thêm transformer, mô hình BEATs, tổ hợp nhiều mô hình, tăng cường dữ liệu. So trên dự đoán ngoài mẫu của 564 bản ghi, hiệu so với hệ cơ sở chỉ từ −0,0290 đến +0,0002. Không hướng nào có khoảng tin cậy nằm hẳn trên 0. Đổi mô hình không giải quyết được, nên nhóm em quay lại tìm lỗi thật sự nằm ở đâu.

---

## Slide 6 · 3.2 Tìm nguyên nhân (khoảng 1 phút, Phát ⇄)

*Chỉ vào: số đầu tiên.*

Nhóm em đếm từng sự kiện. Hệ cơ sở chỉ khớp đúng 592 trên 3.294 sự kiện.

*Chỉ vào: cột đỏ bên phải.*

Điều bất ngờ: có tới 789 sự kiện bị bỏ sót dù mô hình cho xác suất từ 0,9 trở lên. Nghĩa là mô hình đã nghe thấy, chỉ là hộp sự kiện bị loại khi ghép hộp. Số còn lại phần lớn là có hộp nhưng lệch biên.

*Chỉ vào: số đỏ cuối.*

Độ lệch có hướng: với các lớp kéo dài như tàu hỏa, hộp thường mở sớm khoảng −1,5 giây. Lỗi có hệ thống thì học để sửa được. Đó là ý tưởng của LBR.

⇄ Phần LBR và kết quả, em xin mời bạn Tính trình bày ạ.

---

## Slide 7 · 3.3 Ý tưởng LBR (khoảng 1 phút, Tính)

Dạ, em là Tính. Từ chẩn đoán đó, nhóm em đề xuất LBR, tức tinh chỉnh biên học được.

*Chỉ vào: hàng trên cùng.*

LBR đứng ngay sau mô hình phát hiện. Mô hình giữ nguyên, không phải huấn luyện lại; LBR chỉ sửa các hộp mô hình đưa ra.

*Chỉ vào: hình trái.*

Việc thứ nhất là sửa biên. Hộp của hệ cơ sở mở sớm, đóng muộn so với nhãn thật nên bị tính sai. LBR nhìn đường xác suất quanh mỗi biên và dời biên vào đúng chỗ.

*Chỉ vào: hình phải.*

Việc thứ hai là chấm lại. Hộp đúng nhưng điểm dưới ngưỡng 0,9 thì hệ cơ sở bỏ. LBR chấm lại từng hộp, nên giữ được những hộp đúng như vậy.

Cả hai bộ là mô hình cây nhỏ, học trên dự đoán ngoài mẫu của hệ cơ sở, nên nhãn không lọt vào bước đo.

---

## Slide 8 · 3.4 Kết quả ngoài mẫu (khoảng 45 giây, Tính)

*Chỉ vào: ba dòng xanh lá dưới cùng.*

Đây là cùng biểu đồ lúc nãy, thêm ba cấu hình LBR. Bảy hướng đổi mô hình nằm quanh 0, còn LBR nằm hẳn bên phải. Đây là bước ngoặt của đề tài.

*Chỉ vào: số lớn bên phải.*

F1 theo sự kiện ngoài mẫu tăng từ 0,2342 lên 0,3332, tức tăng khoảng 42%. Hiệu là +0,0990, khoảng tin cậy từ +0,0761 đến +0,1200, không chứa 0.

---

## Slide 9 · 4.1 Kết quả trên tập kiểm tra (khoảng 1 phút, Tính)

LBR được chọn hoàn toàn trên dữ liệu ngoài mẫu, khóa lại, rồi mới mở tập kiểm tra một lần.

*Chỉ vào: cặp cột bên trái.*

Trên tập kiểm tra gồm 139 bản ghi, F1 micro tăng từ 0,1806 lên 0,2965, tức tăng khoảng 64%.

*Chỉ vào: cặp cột bên phải.*

F1 macro, tức trung bình đều các loại âm, tăng từ 0,1366 lên 0,2356, khoảng 72%.

*Chỉ vào: số cuối bên phải.*

Khoảng tin cậy 95% của hiệu micro từ +0,0741 đến +0,1593, không chứa 0. Đây là cải thiện rõ nhất của đề tài, và cùng hướng với kết quả ngoài mẫu.

---

## Slide 10 · 4.2 Theo từng loại âm (khoảng 30 giây, Tính, có thể bỏ)

*Chỉ vào: chấm xám rồi chấm xanh lá.*

Nhìn theo từng loại âm, vẫn trên 139 bản ghi kiểm tra: chấm xám là hệ cơ sở, chấm xanh lá là LBR. 16 trên 21 lớp tăng, nên cải thiện không đến từ một vài lớp. Hai lớp giảm nhẹ là nhạc và máy bay cánh quạt; ba lớp vẫn bằng 0 là chỗ còn phải làm tiếp.

---

## Slide 11 · 5.1 Đóng góp (khoảng 30 giây, Tính, có thể bỏ)

Sang phần kết luận. Nhóm em xin nói rõ đâu là phần của nhóm em.

*Chỉ vào: hàng xám dưới cùng, rồi các hàng có màu.*

Hàng xám là phần dùng lại: bộ dữ liệu, mô hình nghe âm thanh, mô hình ngôn ngữ, cơ sở dữ liệu. Hàng viền cam là phần phát triển thêm từ ý đã có; hàng viền đỏ là những điều nhóm em tìm ra khi đo. Ô duy nhất tô đặc là phần nhóm em đề xuất: LBR.

---

## Slide 12 · 5.2 Kết luận (khoảng 45 giây, Tính)

*Chỉ vào: hai cặp cột.*

Nhờ LBR, F1 theo sự kiện trên tập kiểm tra tăng rõ. Nhưng độ phủ sự kiện, tức tìm thấy được bao nhiêu sự kiện, gần như không đổi; vì vậy mô tả và hỏi đáp chưa tốt lên theo. Muốn cả hệ thống tốt hơn thì phải tìm thấy nhiều sự kiện hơn.

*Chỉ vào: hai dòng xám bên phải.*

Hạn chế: tập kiểm tra chỉ có 139 bản ghi, và chưa thử với bản ghi thu tại Việt Nam. Hướng phát triển là thu bản ghi tại Việt Nam, và thử LBR trên bộ dữ liệu khác.

---

## Slide 13 · Cảm ơn (khoảng 15 giây, Tính)

Tóm lại: LBR sửa đúng chỗ hỏng ở biên hộp, tăng F1 trên tập kiểm tra khoảng 64%. Phần trình bày của nhóm em đến đây là kết thúc. Nhóm em xin cảm ơn quý thầy cô đã lắng nghe, và rất mong nhận được câu hỏi và góp ý của quý thầy cô ạ.

---

# Phụ lục: gợi ý trả lời khi hội đồng hỏi

Các mục dưới đây là ghi chú của 15 slide phụ lục (sau slide cảm ơn). Không trình bày; mở đúng slide khi được hỏi.

---

## Phụ lục 1 · Ví dụ sửa biên: S-0443

Khi hỏi: LBR sửa biên trên một bản ghi thật ra sao.

*Chỉ vào: ba làn phía trên.*

Ví dụ thứ nhất là bản ghi S-0443, tiếng xưởng, có năm sự kiện. Hệ cơ sở có đủ năm hộp, nhưng chỉ một hộp khớp: các hộp còn lại lệch biên quá dung sai. Sau LBR, cả năm hộp đều khớp.

*Chỉ vào: hai ô phóng to.*

Phóng to biên đầu của hai sự kiện: vạch xanh của hệ cơ sở nằm sớm hơn nhãn, ra ngoài dải dung sai 0,2 giây; vạch xanh lá sau LBR nằm trong dải. Đây đúng là kiểu lỗi mở sớm nhóm em thấy ở phần chẩn đoán.

Đây là ví dụ nhóm em chọn vì LBR sửa được nhiều sự kiện, không phải bản ghi đại diện; kết quả chung ở slide 8 và 9.

---

## Phụ lục 2 · Ví dụ chấm lại: S-0156

Khi hỏi: LBR chấm lại hộp trên một bản ghi thật ra sao.

*Chỉ vào: đường xác suất và làn hộp ứng viên.*

Bản ghi S-0156, tiếng chuông. Mô hình nghe thấy cả năm tiếng chuông: đường xác suất lên cao ở cả năm chỗ, và chỗ nào cũng có hộp ứng viên.

*Chỉ vào: hộp viền đỏ đứt nét.*

Nhưng hệ cơ sở chỉ giữ hộp có điểm từ 0,9, nên một hộp có điểm sát ngưỡng bị bỏ; trong các hộp còn lại cũng chỉ hai hộp khớp.

*Chỉ vào: làn LBR chính.*

LBR chấm lại nên giữ hộp đó, đồng thời sửa biên các hộp khác: cả năm sự kiện đều khớp. Đây là cùng loại lỗi với 789 sự kiện bị bỏ dù xác suất cao ở phần chẩn đoán.

Đây cũng là ví dụ chọn để minh họa, không phải bản ghi đại diện.

---

## Phụ lục 3 · Ví dụ LBR: bản ghi S-0446

Khi hỏi: LBR sửa một hộp cụ thể như thế nào.

Đây là một hộp thật ở tập phát triển, lớp workshop. cSEBB mở hộp sớm hơn nhãn 0,92 giây, dù đường xác suất chỉ tăng vọt ngay trước biên đúng. Bộ tinh chỉnh dời biên đầu thêm 0,81 giây; sai số còn −0,11 giây ở biên đầu và 0,04 giây ở biên cuối, nằm trong dung sai, nên hộp thành khớp đúng. Đây là ví dụ nhóm em chọn để minh họa, không đại diện cho mọi hộp.

Nếu hỏi LBR làm cụ thể thế nào: lấy các hộp ứng viên từ bước ghép hộp, kể cả hộp có điểm chỉ từ 0,5; quanh mỗi biên đọc đường xác suất trong cửa sổ bốn giây về mỗi phía, thành 147 đặc trưng; bộ tinh chỉnh (cây tăng cường gradient) dự đoán biên nên dời bao nhiêu; bộ chấm lại tính xác suất hộp là đúng rồi giữ hay bỏ. Hai bộ học trên dự đoán ngoài mẫu theo kiểu học chéo lồng nhau. Khác Ebbers năm 2024 đặt biên bằng luật cố định, và Schmid năm 2026 học biên trong mô hình, LBR học sau mô hình.

---

## Phụ lục 4 · Cái giá của LBR chính

Khi hỏi: LBR có làm xấu chỉ số nào không; vì sao ứng dụng dùng cấu hình khác.

Có. LBR chính đặt biên khớp hơn nhưng không tìm thêm sự kiện thật: độ phủ sự kiện giảm nhẹ từ 0,5351 xuống 0,5108, F1 theo đoạn giảm từ 0,7260 xuống 0,5965. Trên cùng dải ngưỡng log, PSDS-1 (đòi biên khớp) tăng từ 0,3061 lên 0,3512, còn PSDS-2 (chỉ đòi chồng lấp ít) giảm từ 0,7452 xuống 0,6116. LBR ứng dụng ưu tiên tìm đủ sự kiện, nhưng được đề ra sau khi xem kết quả ngoài mẫu, nên chỉ là cấu hình cho ứng dụng, không thay LBR chính làm số chính.

Nếu hỏi thêm cách đơn giản hơn: ngưỡng riêng từng lớp chỉ cho 0,2335, dịch thời điểm bắt đầu đồng loạt cho 0,2469, đều thấp hơn hẳn LBR chính. Áp LBR lên tổ hợp 3 lần huấn luyện khác, mức tăng vẫn là +0,1160, nên LBR không chỉ khớp với một mô hình.

Nếu hỏi còn cải thiện được bao nhiêu: nếu biết trước biên đúng và sửa hoàn hảo, mức trần ngoài mẫu là 0,4641; LBR chính đi được khoảng 43% quãng đường từ hệ cơ sở tới mức trần đó.

---

## Phụ lục 5 · Độ phủ sự kiện

Khi hỏi: LBR tăng F1 vậy mô tả và hỏi đáp có tốt lên không.

*Chỉ vào: biểu đồ đầu tiên.*

Nếu chỉ nhìn F1 theo sự kiện, LBR chính cao nhất.

*Chỉ vào: ba biểu đồ còn lại.*

Nhưng ở độ phủ sự kiện, ở truy hồi và ở số câu trả lời được, LBR ứng dụng mới đứng đầu, còn LBR chính gần như ngang hệ cơ sở. LBR ứng dụng là cấu hình ưu tiên tìm đủ sự kiện, dùng trong ứng dụng.

*Chỉ vào: dòng dưới.*

Lý do là mô tả và bộ lọc chỉ làm việc trên những sự kiện đã được phát hiện: SED bỏ sót thì mô tả bỏ sót, truy hồi cũng bỏ sót. LBR chính đặt biên khớp hơn nhưng không tìm thêm sự kiện. Vì vậy muốn cả hệ thống tốt lên thì phải tăng độ phủ sự kiện, chứ không chỉ tăng F1.

---

## Phụ lục 6 · Độ đo

Khi hỏi: đo bằng gì, vì sao F1 thấp.

*Chỉ vào: hình ví dụ.*

Chỉ số chính là F1 theo sự kiện: một dự đoán chỉ tính là đúng khi điểm bắt đầu lệch không quá 0,2 giây. Vì chỉ số này rất khắt khe, nhóm em đo thêm độ phủ sự kiện: sự kiện được xem là đã phát hiện nếu dự đoán phủ ít nhất 10% thời lượng của nó.

*Chỉ vào: hàng chữ dưới hình.*

Câu mô tả đo bằng tỷ lệ ảo giác và bỏ sót; truy hồi đo bằng nDCG@10. Mọi phép so sánh có khoảng tin cậy 95%, bootstrap ghép cặp 1.000 lần; khoảng nào chứa 0 thì nhóm em không gọi là cải thiện.

---

## Phụ lục 7 · Ba câu hỏi nghiên cứu

Khi hỏi: ba câu hỏi nghiên cứu trả lời ra sao.

Còn đây là câu trả lời cho ba câu hỏi nghiên cứu, cả những kết quả không như nhóm em mong đợi.

*Chỉ vào: biểu đồ trái.*

Câu hỏi 1: học thêm trên DataSEC chưa tạo ra khác biệt đo được: hai cột gần bằng nhau, hiệu là −0,0029, khoảng tin cậy chứa 0. Ngược lại, học trước trên AudioSet thì giúp rõ: từ 0,0360 khi học từ đầu lên 0,0621.

*Chỉ vào: biểu đồ giữa.*

Câu hỏi 2: khi viết tự do, mô hình ngôn ngữ hay thêm bối cảnh không có trong bằng chứng, từ 0,259 đến 0,403 số mô tả. Ràng buộc bằng ngữ pháp đưa lỗi này về 0 ở cả bốn hệ phát hiện.

*Chỉ vào: biểu đồ phải.*

Câu hỏi 3: ở ba trong bốn kho, kết hợp lọc rồi xếp theo nghĩa lại thấp hơn chỉ tìm theo nghĩa, từ −0,075 đến −0,111 nDCG@10, vì bộ lọc loại mất các bản ghi mà bước phát hiện đã bỏ sót sự kiện. Nhóm em thêm chế độ bổ sung, lấp chỗ trống bằng kết quả gần nghĩa; chế độ này cao nhất ở cả bốn kho, hơn chỉ ngữ nghĩa từ +0,041 đến +0,097.

---

## Phụ lục 8 · Câu hỏi 1 chi tiết

Khi hỏi: vì sao DataSEC không giúp.

Huấn luyện nhiều lần không cho kết quả giống hệt nhau, nên nhóm em so bằng nhiều lần chạy. Hiệu nhánh C trừ nhánh B là −0,0029, khoảng tin cậy từ −0,0254 đến 0,0199, chứa 0. DataSEC chỉ có nhãn loại âm, không có giây, nên giúp mô hình nhận ra âm nhưng không giúp đặt biên, mà lỗi chính lại nằm ở biên.

---

## Phụ lục 9 · Câu hỏi 2 chi tiết

Khi hỏi: bốn cách sinh mô tả khác nhau thế nào.

Bốn cách: theo mẫu; viết tự do bằng mô hình ngôn ngữ chạy trên máy; ràng buộc bằng ngữ pháp sinh từ danh sách sự kiện; ràng buộc cộng phủ, bắt nhắc sự kiện đầu tiên của mỗi lớp. Viết tự do thêm bối cảnh từ 0,259 đến 0,403 số mô tả; hai cách ràng buộc đưa về 0. Bỏ sót của ràng buộc cao nhất 0,081 khi danh sách dày; ràng buộc cộng phủ giữ bỏ sót bằng 0.

---

## Phụ lục 10 · Câu hỏi 3 chi tiết

Khi hỏi: vì sao kết hợp lại thua chỉ ngữ nghĩa.

Trong 705 cặp câu hỏi và bản ghi liên quan, ở kho của hệ cơ sở có 349 cặp bị bộ lọc loại, vì sự kiện đã bị bỏ sót từ bước phát hiện. Chế độ bổ sung giữ danh sách kết hợp ở đầu, lấp phần trống bằng kết quả gần nghĩa: cao hơn chỉ ngữ nghĩa từ +0,041 đến +0,097. Đổi lại, chế độ chỉ ngữ nghĩa chỉ có khoảng 27% kết quả thỏa bộ lọc, còn chế độ kết hợp luôn thỏa; vì vậy giao diện tách riêng phần gần khớp.

---

## Phụ lục 11 · Kiến trúc hệ thống

Khi hỏi: hệ thống gồm những khối nào, chạy ra sao.

Hệ thống có hai giai đoạn. Huấn luyện một lần rồi khóa: dữ liệu được kiểm trùng và chia tập, năm mô hình Frame-MobileNet học trên năm phần dữ liệu, rồi cSEBB đặt hộp và LBR sửa hộp. Khi phục vụ có hai luồng: luồng phân tích nhận bản ghi, chạy phát hiện, sinh mô tả, lưu sự kiện vào PostgreSQL; luồng hỏi đáp tách câu hỏi thành bộ lọc, lọc bằng SQL rồi xếp theo vector BGE-M3, và trả lời kèm bằng chứng.

---

## Phụ lục 12 · Hai bộ dữ liệu

Khi hỏi: dữ liệu lấy ở đâu, bao nhiêu.

DataSEC có 5.048 đoạn ngắn, 23,71 giờ, chỉ có nhãn loại âm. DataSED có 717 bản ghi dài, 18,68 giờ, có nhãn giây bắt đầu và kết thúc. Hai bộ cùng nhóm tác giả, cùng miền âm thanh môi trường. DataSED là dữ liệu chính để huấn luyện và chấm điểm; DataSEC chỉ dùng cho câu hỏi 1.

---

## Phụ lục 13 · Kiểm trùng và chia tập

Khi hỏi: làm sao chắc không rò dữ liệu giữa tập học và tập kiểm tra.

Nhóm em so dấu vân tay âm thanh giữa hai bộ dữ liệu. Ví dụ đoạn Sirens-0046 của DataSEC trùng bản ghi S-0233 của DataSED, độ giống 1,000000 trên 35 giây. Sau khi nghe lại các cặp nghi ngờ, nhóm em loại 11 đoạn DataSEC. DataSED chia theo nhóm bản ghi trùng: 438 bản ghi huấn luyện, 137 phát triển, 142 kiểm tra.

---

## Phụ lục 14 · Quá trình cải thiện qua các phiên bản

Khi hỏi: trước LBR nhóm đã làm những gì.

Từ v1 sang v2, nhóm em giảm mức nén theo thời gian để giữ độ phân giải. Hệ mốc dùng Frame-MobileNet, loại đã học trước theo từng khung. Hệ cơ sở dùng 5 mô hình, mỗi mô hình học trên một phần dữ liệu, và suy luận bằng cửa sổ chồng nhau. Bước cuối là LBR.

---

## Phụ lục 15 · So với nghiên cứu gần nhất

Khi hỏi: khác gì so với các nghiên cứu khác.

Biên sự kiện: Ebbers năm 2024 dùng luật cố định, Schmid năm 2026 học trong mô hình; LBR học sau mô hình. Ảo giác mô tả: ECHO năm 2024 và TAC năm 2026 đo sau khi sinh; nhóm em chặn lúc sinh và kiểm cả thời gian, thứ tự. Kiểm trùng: Weck và Serra năm 2023 trong một bộ, Wijngaard năm 2025 giữa nhiều bộ; nhóm em áp cho DataSEC và DataSED, nghe lại 35 cặp. RAG: LA-RAG năm 2026 lọc theo cửa sổ thời gian; nhóm em thêm quan hệ trước, sau giữa hai sự kiện. DataSED: bài của Fredianelli năm 2025 chưa có mô hình cơ sở; trong phạm vi nhóm em tra cứu, chưa thấy ai báo kết quả SED trên bộ này.

# Kịch bản đọc: báo cáo tiến độ với GVHD (bộ slide v4)

Dùng cùng `report/slide_tien_do_gvhd_v4.pptx` (20 slide). Tệp này là nguồn của ghi chú người nói trong PowerPoint: sửa lời ở đây rồi dựng lại slide (`scripts.build_progress_slides --style v4`), không sửa ghi chú trong PowerPoint.

**Cách dùng**

- Chữ thường: đọc thành tiếng.
- Dòng *Chỉ vào* (in nghiêng): lúc đó đưa chuột tới đâu trên slide, không đọc.
- Đoạn **(có thể bỏ)**: bỏ khi thiếu giờ.
- Khung **Để hiểu** (nền vàng, đầu mỗi slide): **không đọc**. Đây là ghi chú để học: slide nằm ở đâu trong câu chuyện, vì sao nhóm làm vậy, con số nghĩa là gì, và dẫn sang slide sau thế nào. Khung này không có trong ghi chú PowerPoint.
- Khung **Nếu thầy hỏi**: **không đọc**. Đây là ý trả lời nhanh khi thầy hỏi một chữ trên slide nghĩa là gì.
- Thời lượng: phần đọc thành tiếng khoảng 21 phút nếu đọc 170 tiếng mỗi phút như bản v3; bỏ các đoạn (có thể bỏ) bớt khoảng 2 phút. Mốc thời gian ghi ở từng slide cộng lại khoảng 24 phút vì đã tính chỗ dừng để chỉ hình.
- Số đọc đúng như trên slide, ví dụ 0,2965 đọc "không phẩy hai chín sáu lăm". Với câu có số, đọc ý trước rồi mới đọc số.
- Thứ tự học: đọc phần **Học trước** một lần, rồi khung **Để hiểu** của từng slide, cuối cùng mới tập lời đọc.
- Thuật ngữ đọc bằng tiếng Việt, kèm tiếng Anh ở lần đầu như trên slide; bảng dưới đây giải thích mọi thuật ngữ.
- Hai người trình bày: Phát đọc slide 1–8 và 18–20, Tính đọc slide 9–17. Chỗ đổi người có dấu ⇄.

## Học trước: đề tài từ đầu đến cuối

Phần này **không đọc** khi trình bày. Nó kể lại cả đề tài theo thứ tự trước sau, để khi đọc từng slide biết slide đó nằm ở đâu trong câu chuyện và vì sao nhóm làm như vậy. Nên đọc phần này một lần trước, rồi đọc khung **Để hiểu** (nền vàng) ở đầu mỗi slide, cuối cùng mới tập lời đọc.

### 1. Bài toán, nói bằng một ví dụ

Đặt một micro bên đường và thu một bản ghi dài vài phút. Máy đo tiếng ồn chỉ cho biết bản ghi ồn bao nhiêu đề-xi-ben. Đề tài muốn trả lời thêm ba câu: tiếng ồn đến từ **nguồn nào**, **bắt đầu lúc nào**, **kéo dài bao lâu**. Ví dụ hai đêm cùng mức ồn, nhưng một đêm do xe cộ, một đêm do công trường, thì cách xử lý khác nhau.

Hệ thống làm bốn việc nối tiếp nhau:

1. **Phát hiện sự kiện (SED).** Đọc bản ghi, đưa ra danh sách "hộp". Mỗi hộp gồm loại âm, giây bắt đầu và giây kết thúc, ví dụ: tiếng chim từ giây 0 đến giây 20.
2. **Viết mô tả.** Biến danh sách hộp thành câu, ví dụ "Phát hiện: tiếng chim, 2 lần, 0,0–20,0 giây". Bộ viết mô tả chỉ được nhìn danh sách hộp, không nghe âm thanh.
3. **Lưu vào kho sự kiện.** Mỗi bản ghi được lưu kèm danh sách hộp, mô tả, và một vector để tìm theo nghĩa.
4. **Trả lời câu hỏi (RAG).** Người dùng hỏi, ví dụ "bản ghi nào có tiếng kính vỡ trước tiếng còi?". Hệ thống đổi câu hỏi thành bộ lọc, tìm trong kho, rồi trả lời kèm bằng chứng: mã bản ghi và khoảng thời gian.

Điều cần nhớ nhất: **bước 2, 3, 4 chỉ dùng danh sách hộp của bước 1.** Nếu bước 1 bỏ sót một âm, mô tả không thể nhắc âm đó, và câu hỏi về âm đó cũng không tìm ra bản ghi. Luận điểm của báo cáo cuối (slide 13) xuất phát từ chính điều này.

### 2. Hai bộ dữ liệu

- **DataSED** có 717 bản ghi dài, tổng 18,68 giờ, 21 loại âm, với **nhãn mạnh**: người gán ghi rõ từng âm bắt đầu và kết thúc ở giây nào. Đây là dữ liệu chính để huấn luyện và chấm SED.
- **DataSEC** có 5.048 đoạn ngắn rời, tổng 23,71 giờ, 22 loại âm, chỉ có **nhãn yếu**: mỗi đoạn chỉ biết là loại âm gì, không biết âm bắt đầu, kết thúc ở đâu. Nhóm dùng nó để huấn luyện mô hình phân loại, và để thử xem học trước trên nó có giúp SED không (Câu hỏi nghiên cứu 1).

Hai bộ do cùng một nhóm tác giả công bố, nên có thể chứa cùng một bản ghi gốc. Nếu một đoạn DataSEC chính là một phần của bản ghi trong tập kiểm tra DataSED, mô hình học trước trên DataSEC sẽ "thấy đề trước". Vì vậy nhóm kiểm trùng trước khi huấn luyện, và loại 11 đoạn DataSEC trùng.

### 3. Ba phần dữ liệu, và vì sao tập kiểm tra chỉ mở một lần

DataSED được chia cố định thành ba phần: tập huấn luyện 438 bản ghi, tập phát triển 137, tập kiểm tra 142. Dễ hiểu nhất là so với việc ôn thi:

- **Tập huấn luyện** là bài tập: mô hình học trên đó.
- **Tập phát triển** là đề thi thử: dùng để so các phương án và chọn phương án tốt.
- **Tập kiểm tra** là đề thi thật: chỉ làm một lần để lấy điểm cuối.

Nếu xem điểm thi thật rồi quay lại sửa bài, điểm đó không còn nói lên năng lực thật. Vì vậy nhóm giữ ba quy tắc: chọn và chỉnh hệ trên dữ liệu khác tập kiểm tra; viết luật chọn ra trước khi xem số (**ghi trước**); mỗi cấu hình đã khóa chỉ đo trên tập kiểm tra một lần, và lượt đo nào cũng ghi sổ.

Có 14 bản ghi tiếng tua-bin gió không có nhãn sự kiện (8 ở tập huấn luyện, 3 ở tập phát triển, 3 ở tập kiểm tra). Chấm trên chúng thì mọi dự đoán đều bị tính là sai, nên từ hệ mốc trở đi nhóm chỉ chấm trên bản ghi có nhãn: tập phát triển còn 134, tập kiểm tra còn 139. Vì thế slide có chỗ ghi 142, có chỗ ghi 139.

**Dự đoán ngoài mẫu** là cách có thêm "đề thi thử". Tập phát triển chỉ có 134 bản ghi, quá ít, nên hệ đứng đầu trên đó hay đổi khi sang dữ liệu khác. Nhóm gộp các bản ghi có nhãn của tập huấn luyện và tập phát triển thành 564 bản ghi, chia 5 phần, học trên 4 phần và dự đoán phần còn lại, lặp 5 lượt. Kết quả: cả 564 bản ghi đều có một dự đoán từ mô hình chưa từng học bản ghi đó, tức có 564 bài thi thử thay vì 134. Tập kiểm tra không nằm trong 564 bản ghi này.

### 4. Vì sao có nhiều cách chấm

Mỗi cách chấm trả lời một câu hỏi khác nhau. Lấy một ví dụ: có tiếng tàu hỏa thật từ giây 10 đến giây 40, hệ đưa ra hộp tàu hỏa từ giây 8 đến giây 40.

| Cách chấm | Câu hỏi nó trả lời | Với ví dụ tàu hỏa |
|----|----------|--------|
| F1 theo sự kiện | Hộp có đúng loại âm và bắt đầu đúng chỗ không (lệch tối đa 0,2 giây)? | Tính sai, vì bắt đầu lệch 2 giây |
| Độ phủ sự kiện | Âm thật có được tìm ra không (hộp cùng loại phủ ít nhất 10% thời gian của nó)? | Tính đã tìm ra |
| F1 theo đoạn | Trong từng giây, có nhận ra đúng loại âm không? | Gần như đúng mọi giây |
| PSDS-1, PSDS-2 | Như hai dòng đầu, nhưng gộp trên nhiều ngưỡng; PSDS-1 đòi biên khớp, PSDS-2 chỉ đòi tìm ra | PSDS-1 phạt, PSDS-2 gần như không |
| nDCG@10 | 10 kết quả truy hồi đầu có chứa bản ghi cần tìm, và xếp nó cao không? | (dùng cho truy hồi) |
| Ảo giác, bỏ sót | Mô tả có nhắc âm không có thật, hay quên âm có thật không? | (dùng cho mô tả) |

Hai cách quan trọng nhất là: **F1 theo sự kiện đo biên có chuẩn không**, còn **độ phủ đo có tìm ra âm không**. Giữa kỳ nhóm chỉ nhìn F1; sau giữa kỳ mới thấy độ phủ mới là thứ quyết định mô tả và truy hồi.

**Khoảng tin cậy 95%** đi cùng hầu hết các phép so. Hai hệ chênh nhau một chút có thể chỉ do may rủi của mẫu. Nhóm lấy mẫu lại các bản ghi 1.000 lần để xem hiệu giữa hai hệ dao động trong khoảng nào. Nếu khoảng đó chứa 0 thì hệ mới có thể không hơn hệ cũ, nên nhóm không gọi là cải thiện.

### 5. Các thế hệ SED và tên gọi

| Tên trong báo cáo | Mã cũ | Khóa lúc | Điểm chính |
|----|----|----|----------|
| SED v1 | v1 | trước giữa kỳ | CNN14; nén thời gian 64 lần nên biên quá thô |
| SED v2 | v2 | trước giữa kỳ | chỉ nén 8 lần, thêm BiGRU, tăng cường dữ liệu |
| Hệ mốc | f2 | giữa kỳ | 3 mô hình Frame-MobileNet, ghép hộp bằng cSEBB |
| Hệ cơ sở | B0 | 14/10 | 5 mô hình Frame-MobileNet, cửa sổ chồng nhau, chọn trên 564 bản ghi ngoài mẫu |
| LBR chính | V2 | 10/11 | hệ cơ sở cộng LBR, chọn cho F1 cao nhất |
| LBR ứng dụng | V3 | 10/11 | hệ cơ sở cộng LBR, chọn cho độ phủ cao nhất; dùng trong ứng dụng |

LBR **không** phải một mô hình SED mới: mô hình vẫn là hệ cơ sở, LBR chỉ sửa các hộp ở đầu ra. Nhóm đổi tên vì mã cũ (f2, B0, V2, V3) chỉ có nghĩa với người trong nhóm; tên mới nói luôn vai trò của hệ.

### 6. Ba câu hỏi nghiên cứu và câu trả lời

| Câu hỏi | Hỏi gì | Trả lời ngắn |
|----|----------|----------|
| Câu hỏi nghiên cứu 1 | Học trước trên DataSEC có giúp SED trên DataSED không? | Không đo được khác biệt (kết quả âm tính) |
| Câu hỏi nghiên cứu 2 | Mô tả có bám sát danh sách sự kiện không? | Có ràng buộc thì không bịa âm; nhưng so với âm thật vẫn sót, vì SED sót |
| Câu hỏi nghiên cứu 3 | Truy hồi kết hợp có hơn chỉ ngữ nghĩa không? | Không, ở 3 trên 4 kho; chế độ bổ sung hơn cả hai |

Câu hỏi 1 so nhánh C (học trước trên AudioSet rồi DataSEC) với nhánh B (chỉ AudioSet), không so với nhánh A (học từ đầu), vì so với A sẽ lẫn tác dụng của việc học trước nói chung. DataSEC không giúp có lẽ vì nó chỉ có nhãn cho cả đoạn: nó dạy mô hình **nhận ra** âm, nhưng không dạy **đặt biên**, mà lỗi chính của SED lại nằm ở biên.

"Âm tính" không có nghĩa là thất bại. Nhóm đã đo cẩn thận (nhiều lần huấn luyện, có khoảng tin cậy), và kết luận được một điều có ích: thêm dữ liệu nhãn yếu kiểu DataSEC không đáng công cho SED.

Ngoài ba câu hỏi, phần SED (mục tiêu 3) có cải thiện lớn nhất: LBR chính nâng F1 theo sự kiện trên tập kiểm tra từ 0,1806 lên 0,2965.

### 7. Tám tuần sau giữa kỳ, theo thứ tự nhân quả

1. **Giữa kỳ** dừng ở hệ mốc với ba vấn đề: F1 thấp, bỏ sót nhiều, truy hồi kết hợp thua chỉ ngữ nghĩa (slide 4).
2. Chọn hệ trên 134 bản ghi quá nhiễu, nên nhóm **đổi cách chọn** sang 564 bản ghi ngoài mẫu, và chọn được **hệ cơ sở** ngày 14/10 (slide 6).
3. Nhóm thử thêm nhiều mô hình mạnh hơn, nhưng **không cách nào hơn hệ cơ sở** (slide 6, 7).
4. Thay vì thử tiếp, nhóm **đếm lại lỗi**, và thấy mô hình đã nghe thấy phần lớn âm; bước ghép xác suất thành hộp mới làm mất âm hoặc đặt biên sai (slide 8).
5. Lỗi nằm sau mô hình, nên nhóm làm **LBR** để sửa hộp mà không huấn luyện lại mô hình. F1 tăng rõ (slide 9, 10).
6. Đo thêm **độ phủ**, nhóm thấy LBR chính làm biên chuẩn hơn nhưng không tìm thêm âm. Từ đó có hai cấu hình, và rút ra **luận điểm**: mô tả và truy hồi phụ thuộc vào độ phủ (slide 11, 13).
7. Áp luận điểm vào hai phần sau: lỗi của mô tả chủ yếu do SED sót (slide 14); truy hồi kết hợp thua vì bộ lọc loại mất bản ghi mà SED đã sót (slide 15); từ đó thêm **chế độ bổ sung** (slide 16).
8. Ứng dụng web dùng **LBR ứng dụng**, vì người dùng cần ít bỏ sót (slide 17); báo cáo được viết lại quanh luận điểm mới (slide 18).

## Bảng thuật ngữ

Slide 3 chỉ có các mục chính; bảng này đủ mọi thuật ngữ dùng trong buổi báo cáo. Nghĩa lấy theo mục 2.2 của bản gọn.

| Tiếng Việt | Tiếng Anh | Nghĩa |
|----|----|----------|
| phát hiện sự kiện âm thanh | SED (Sound Event Detection) | Tìm trong bản ghi có những âm gì, mỗi âm bắt đầu và kết thúc ở giây nào. |
| hộp | predicted segment | Một đoạn [loại âm, giây bắt đầu, giây kết thúc] do hệ thống dự đoán; nhãn của người gán có cùng dạng. |
| biên | boundary (onset / offset) | Thời điểm bắt đầu (onset) và kết thúc (offset) của một sự kiện. |
| nhãn gốc | ground truth | Sự kiện do người gán trong bộ dữ liệu DataSED, dùng làm đáp án khi chấm. |
| tập kiểm tra | test set | Phần dữ liệu (139 bản ghi có nhãn) chỉ dùng để chấm điểm cuối; không dùng để chọn hay chỉnh hệ. Mỗi cấu hình đã khóa chỉ đo trên tập này một lần. |
| tập phát triển | dev set | Phần dữ liệu để chọn và chỉnh hệ (134 bản ghi có nhãn). |
| dự đoán ngoài mẫu | out-of-fold | Dự đoán cho một bản ghi do mô hình chưa từng học bản ghi đó đưa ra; có được nhờ kiểm chứng chéo 5 phần trên 564 bản ghi (tập huấn luyện gộp tập phát triển). |
| kiểm chứng chéo 5 phần | 5-fold cross-validation | Chia dữ liệu thành 5 phần; mỗi lượt học trên 4 phần và dự đoán phần còn lại. |
| F1 theo sự kiện | event-based F1 | Một hộp được tính đúng khi đúng loại âm và thời điểm bắt đầu lệch không quá 0,2 s so với nhãn gốc (thời điểm kết thúc được nới theo độ dài sự kiện); F1 là trung bình điều hòa của độ chính xác và độ đầy đủ. |
| micro, macro | micro / macro average | Micro cộng dồn đúng, sai của mọi loại âm rồi mới tính F1, nên loại âm nhiều sự kiện chi phối; macro tính F1 từng loại âm rồi lấy trung bình, mỗi loại âm nặng như nhau. Luật chọn hệ dùng micro. |
| F1 theo đoạn | segment-based F1 | Chia bản ghi thành từng giây và chỉ hỏi trong giây đó có loại âm ấy hay không; không phạt lệch biên dưới 1 giây. |
| dung sai | collar | Mức lệch biên cho phép khi chấm F1 theo sự kiện: 0,2 s ở thời điểm bắt đầu. |
| độ phủ sự kiện | event coverage | Tỷ lệ sự kiện thật được tìm ra: một sự kiện được tính là đã tìm ra khi các hộp cùng loại âm phủ ít nhất 10% thời lượng của nó. Không đòi biên khớp chặt. Đây là khái niệm trung tâm của luận điểm. |
| PSDS | Polyphonic Sound Detection Score | Điểm tổng hợp trên cả dải ngưỡng: PSDS-1 đòi hộp chồng lấp nhiều với sự kiện (biên khớp), PSDS-2 chỉ đòi chồng lấp ít (phát hiện được) và phạt nhầm loại âm. Hai hệ chỉ so được khi dùng cùng một lưới ngưỡng. |
| khoảng tin cậy 95% | 95% CI | Tính bằng bootstrap ghép cặp: lấy mẫu lại các bản ghi 1.000 lần, chấm cả hai hệ trên cùng mẫu. Báo cáo chỉ gọi một hiệu là cải thiện khi khoảng này không chứa 0. |
| LBR | Learned Boundary Refinement | Tinh chỉnh biên học được: bước hậu xử lý sau mô hình SED, gồm bộ tinh chỉnh (dời biên từng hộp) và bộ chấm lại (ước lượng xác suất hộp đúng để giữ hay bỏ). Không huấn luyện lại mô hình SED. |
| cây tăng cường gradient | gradient boosting | Mô hình gồm nhiều cây quyết định nhỏ, cây sau học sửa phần sai còn lại của các cây trước; LBR dùng bản của thư viện scikit-learn. |
| học chéo lồng nhau | nested cross-fitting | Chia bản ghi thành nhiều phần; bộ học dùng cho phần nào chỉ học trên các phần còn lại, nên không bản ghi nào bị chấm bởi bộ học đã thấy nhãn của nó. |
| ghi trước | pre-registration | Viết luật chọn và cấu hình ra (ADR, commit) trước khi xem kết quả, để không chỉnh theo số đẹp. |
| tiền huấn luyện | pretraining | Học trước trên bộ dữ liệu lớn (AudioSet hay DataSEC), rồi học tiếp trên DataSED. |
| tăng cường dữ liệu | data augmentation | Biến đổi âm thanh khi huấn luyện (trộn hai mẫu, đổi âm lượng, đổi dải tần) để mô hình đỡ học thuộc. |
| chưng cất tri thức | knowledge distillation | Mô hình học theo đầu ra mềm của một mô hình khác đã huấn luyện (mô hình thầy). |
| mô tả | caption | Đoạn văn tóm tắt các sự kiện của một bản ghi, sinh từ danh sách sự kiện. |
| ảo giác | hallucination | Mô tả nhắc một nguồn âm không có trong nguồn được so (danh sách dự đoán hoặc nhãn gốc). |
| bỏ sót | omission | Tỷ lệ loại âm có trong nguồn mà mô tả không nhắc tới (tính theo loại âm). |
| ràng buộc | constrained decoding | Mô hình ngôn ngữ chỉ được sinh chữ theo một ngữ pháp dựng từ danh sách sự kiện, nên không thể nhắc âm ngoài danh sách. |
| suy diễn bối cảnh | context inference | Mô tả thêm nguyên nhân hay bối cảnh không có trong danh sách sự kiện, ví dụ 'có tai nạn'. |
| truy hồi | retrieval | Tìm các bản ghi khớp với câu hỏi trong kho sự kiện. |
| RAG | Retrieval-Augmented Generation | Sinh câu trả lời dựa trên kết quả truy hồi; ở đề tài, câu trả lời bắt buộc kèm bằng chứng (mã bản ghi, khoảng thời gian). |
| kho sự kiện | event store | Cơ sở dữ liệu PostgreSQL lưu sự kiện của một hệ SED; mỗi hệ một kho, nên có 4 kho để so truy hồi. |
| chỉ lọc | filter-only | Chỉ trả bản ghi có sự kiện thỏa mọi điều kiện của câu hỏi. |
| chỉ ngữ nghĩa | vector-only | Xếp bản ghi theo độ gần nghĩa giữa câu hỏi và mô tả (vector BGE-M3), không lọc. |
| kết hợp | hybrid | Lọc theo điều kiện trước, rồi xếp các bản ghi thỏa điều kiện theo độ gần nghĩa. |
| bổ sung | backfill | Giữ danh sách kết hợp ở đầu; nếu chưa đủ 10 kết quả thì lấp chỗ trống bằng kết quả gần nghĩa nhất, được đánh dấu riêng. |
| nDCG@10 | normalized Discounted Cumulative Gain | Điểm xếp hạng của 10 kết quả đầu: bản ghi liên quan càng nằm cao càng được điểm; 1 là xếp hoàn hảo. Bản ghi liên quan được tính từ nhãn gốc. |
| bộ phân tích câu hỏi | query parser | Mô hình ngôn ngữ đổi câu hỏi tự nhiên thành bộ lọc (loại âm, quan hệ thời gian). |
| hệ mốc | f2 | Hệ SED khóa ở giữa kỳ (Frame-MobileNet + cSEBB); tên mã cũ f2. |
| hệ cơ sở | B0 | Hệ SED khóa ngày 14/10: 5 mô hình theo 5 phần dữ liệu, suy luận cửa sổ chồng nhau; tên mã cũ B0. |
| LBR chính | V2 | Hệ cơ sở + LBR, ngưỡng chọn cho F1 theo sự kiện cao nhất; kết quả chính. Mã cũ V2. |
| LBR ứng dụng | V3 | Hệ cơ sở + LBR, ngưỡng chọn cho độ phủ cao nhất với độ chính xác theo giao nhau ít nhất 0,6; dùng trong ứng dụng. Mã cũ V3. |

---

## Slide 1 · Bìa (khoảng 30 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Mở đầu: tên đề tài, và hôm nay chỉ trình bày phần làm sau giữa kỳ.

**Trước đó.** Ở buổi giữa kỳ (đầu tháng 10), nhóm đã trình bày khung hệ thống bốn bước và kết quả ban đầu với hệ mốc. Thầy đã biết khung đó, nên buổi này không giải thích lại từng bước.

**Vì sao nói "chỉ phần mới".** Để thầy biết mọi con số hôm nay là kết quả đã khóa sau giữa kỳ, và để buổi báo cáo đủ ngắn. Nếu thầy muốn nhắc lại khung hệ thống, dùng mục 1 của phần "Học trước".

**Dẫn sang slide 2.** Slide 2 cho thầy thấy trước bốn kết quả chính, để thầy biết cả buổi sẽ đi tới đâu.
:::

Dạ em chào thầy. Hôm nay nhóm em báo cáo tiến độ khóa luận "Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG".

Buổi giữa kỳ nhóm đã trình bày hệ thống và kết quả ban đầu. Hôm nay em chỉ trình bày phần mới làm từ sau giữa kỳ. Cuối buổi nhóm có ba điểm xin ý kiến thầy.

> **Nếu thầy hỏi**
>
> **Hệ thống làm gì, nói một câu?** Nhận bản ghi âm thanh môi trường, tìm các âm có trong đó cùng thời điểm bắt đầu và kết thúc, viết mô tả bằng chữ, lưu thành kho sự kiện, rồi trả lời câu hỏi về lịch sử kèm bằng chứng là bản ghi và khoảng thời gian.
>
> **RAG là gì?** Retrieval-Augmented Generation: tìm dữ liệu liên quan trước (truy hồi), rồi mới sinh câu trả lời dựa trên dữ liệu đó. Ở đây dữ liệu là các sự kiện đã phát hiện, nên câu trả lời luôn chỉ ra được bản ghi và giây nào.

*(Sang slide 2)*

---

## Slide 2 · Nội dung và bốn kết quả chính (khoảng 1 phút)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Mục lục năm phần, và bốn con số tóm tắt kết quả.

**Vì sao đưa số lên trước.** Nói kết luận trước, rồi mới giải thích. Thầy nghe các phần sau sẽ biết chúng dẫn tới đâu.

**Hiểu bốn ô số.**

- Ô 1 so hệ mốc (giữa kỳ, 0,164) với LBR chính (0,297). Đây là F1 theo sự kiện, cách chấm chặt về biên.
- Ô 2 là độ phủ của LBR ứng dụng, cách chấm lỏng, chỉ hỏi có tìm ra âm không. 0,8203 nghĩa là cứ 100 âm thật thì tìm ra khoảng 82.
- Ô 3 và ô 4 là truy hồi, so giữa kỳ với kho của LBR ứng dụng. nDCG@10 đo chất lượng 10 kết quả đầu; "câu có trả lời" đếm câu hỏi nhận được ít nhất một bằng chứng.

**Vì sao các ô dùng hai cấu hình khác nhau.** Mỗi ô lấy cấu hình hợp với điều nó đo. F1 là kết quả chính nên dùng LBR chính. Độ phủ và truy hồi là chuyện của ứng dụng nên dùng LBR ứng dụng. Đây là chỗ dễ bị hỏi; slide 9 và 11 giải thích kỹ.

**Dòng "Luận điểm mới".** Là ý sẽ được chứng minh ở slide 13. Cần nhớ: F1 đo biên có chuẩn không, độ phủ đo có tìm ra âm không; mô tả và truy hồi cần cái thứ hai.

**Dẫn sang slide 3.** Slide 3 là bảng thuật ngữ để thầy tra khi cần.
:::

*Chỉ vào: năm phần bên trái.*

Buổi báo cáo gồm năm phần: từ giữa kỳ đến nay; phát hiện sự kiện; mô tả và truy hồi; ứng dụng và báo cáo; cuối cùng là tổng kết.

*Chỉ vào: bốn ô số bên phải.*

Bốn ô bên phải là bốn kết quả chính so với giữa kỳ, đều đo trên tập kiểm tra:

- F1 theo sự kiện, tiếng Anh là event-based F1, tăng từ **0,164 lên 0,297**.
- Độ phủ sự kiện, event coverage, của cấu hình LBR ứng dụng là **0,8203**. Nghĩa là hơn bốn phần năm số âm thật được tìm ra.
- Truy hồi kết hợp có nDCG@10 tăng từ **0,415 lên 0,670**. nDCG@10 là điểm xếp hạng của 10 kết quả đầu, bằng 1 là xếp hoàn hảo.
- Số câu hỏi có câu trả lời tăng từ **65 lên 95**, trên tổng 97 câu.

*Chỉ vào: dòng "Luận điểm mới" ở dưới.*

Điều mới quan trọng nhất là luận điểm ở dòng dưới: mô tả và câu trả lời tốt lên khi **độ phủ sự kiện** tăng, chứ không phải khi F1 tăng. Em sẽ giải thích ở phần 3.

> **Nếu thầy hỏi**
>
> **F1 là gì?** Trung bình điều hòa của độ chính xác (bao nhiêu phần trăm hộp dự đoán là đúng) và độ đầy đủ (bao nhiêu phần trăm âm thật được tìm đúng).
>
> **F1 theo sự kiện khác độ phủ thế nào?** F1 theo sự kiện đòi đúng loại âm và thời điểm bắt đầu lệch không quá 0,2 giây. Độ phủ chỉ hỏi âm thật có được tìm ra không: chỉ cần hộp cùng loại âm phủ ít nhất 10% thời lượng của nó.
>
> **Vì sao ô thứ hai và thứ tư là LBR ứng dụng, còn ô đầu là LBR chính?** Hai cấu hình có chung bộ tinh chỉnh, khác ở bộ chấm lại. LBR chính chọn hộp cho F1 cao nhất, là kết quả chính; LBR ứng dụng chọn hộp cho độ phủ cao nhất, dùng trong ứng dụng. Slide 9 giải thích.

*(Sang slide 3)*

---

## Slide 3 · Thuật ngữ dùng trong buổi báo cáo (khoảng 30 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Chỉ là bảng tra, không cần đọc hết từng dòng.

**Vì sao cần.** Thầy không chuyên về âm thanh, mà báo cáo dùng nhiều thuật ngữ, mỗi cái có tên Việt và tên Anh. Bản trước trộn hai thứ tiếng nên khó theo dõi. Quy ước từ bản này: lần đầu trên mỗi slide ghi "tiếng Việt (tiếng Anh)", sau đó chỉ dùng tiếng Việt.

**Cách học.** Slide chỉ có 14 thuật ngữ chính; bảng đủ ở phần "Bảng thuật ngữ" của tệp này. Nên học kỹ năm khái niệm, vì gần như slide nào sau đó cũng dùng: **hộp**, **F1 theo sự kiện**, **độ phủ sự kiện**, **dự đoán ngoài mẫu**, **khoảng tin cậy 95%**. Phần "Học trước" mục 3 và 4 giải thích bằng ví dụ.

**Dẫn sang slide 4.** Slide 4 bắt đầu câu chuyện: giữa kỳ dừng ở đâu.
:::

*Chỉ vào: hai bảng.*

Trước khi vào nội dung, em xin để bảng thuật ngữ ở đây. Cột đầu là tên tiếng Việt nhóm dùng trong báo cáo, cột hai là tên tiếng Anh, cột ba là nghĩa ngắn. Ví dụ, "hộp" là một đoạn gồm loại âm, giây bắt đầu và giây kết thúc mà hệ thống đưa ra. F1 theo sự kiện tính một hộp là đúng khi đúng loại âm và bắt đầu lệch không quá 0,2 giây. nDCG@10 chấm 10 kết quả đầu. Thầy có thể quay lại slide này khi cần.

Trên các slide sau, thuật ngữ được ghi kèm tiếng Anh ở lần đầu xuất hiện.

> **Nếu thầy hỏi**
>
> **Tập kiểm tra khác tập phát triển thế nào?** Tập phát triển (dev, 134 bản ghi có nhãn) dùng để chọn và chỉnh hệ. Tập kiểm tra (test, 139 bản ghi có nhãn) chỉ để chấm điểm cuối; mỗi cấu hình đã khóa chỉ được đo trên đó một lần.
>
> **Khoảng tin cậy 95% đọc thế nào?** Đó là khoảng của hiệu giữa hai hệ, tính bằng bootstrap ghép cặp: lấy mẫu lại các bản ghi 1.000 lần, chấm cả hai hệ trên cùng mẫu. Khoảng không chứa 0 thì nhóm mới gọi là cải thiện.

*(Sang slide 4)*

---

## Slide 4 · Giữa kỳ: hệ thống còn ba vấn đề (khoảng 1 phút 30 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Tình trạng lúc giữa kỳ, để thầy thấy các phần sau sửa cái gì.

**Ba vấn đề, và vì sao là vấn đề.**

- **F1 thấp (0,164).** Phần lớn âm thật không được tìm đúng cả loại lẫn biên.
- **295 hộp cho 740 âm thật.** Hệ quá "dè dặt", chỉ đưa ra hộp khi rất chắc. Bỏ sót ở đây thì mô tả và truy hồi phía sau cũng thiếu theo.
- **Kết hợp (0,415) thua chỉ ngữ nghĩa (0,526).** Lẽ ra thêm bộ lọc chính xác thì kết quả phải tốt hơn. Lúc giữa kỳ nhóm chưa giải thích được; slide 15 mới giải thích: bộ lọc loại mất những bản ghi mà SED đã sót âm.

**Hai dòng xám.**

- DataSEC không giúp: đây là câu trả lời âm tính của Câu hỏi nghiên cứu 1, đã có từ giữa kỳ (xem "Học trước" mục 6).
- Tương quan 0,62: hệ đứng đầu trên tập phát triển chưa chắc đứng đầu trên tập kiểm tra. Nghĩa là cách chọn hệ lúc đó không đáng tin. Đây là lý do của slide 6.

**Hàng đổi tên.** Từ đây chỉ dùng tên mới. Hệ mốc là hệ giữa kỳ; hệ cơ sở là hệ SED cuối cùng; LBR chính và LBR ứng dụng là hệ cơ sở cộng bước sửa hộp, khác nhau ở cách chọn hộp giữ lại.

**Dẫn sang slide 5.** Slide 5 cho thấy tám tuần sau đó nhóm làm gì để giải ba vấn đề này.
:::

Trước hết, em nhắc lại chỗ giữa kỳ dừng lại. Có ba vấn đề.

*Chỉ vào: ô đỏ thứ nhất.*

Một, F1 còn thấp. Hệ khóa lúc đó, trong báo cáo cuối gọi là **hệ mốc**, có F1 micro **0,164** trên tập kiểm tra, macro **0,121**.

*Chỉ vào: ô giữa, hai cột 295 và 740.*

Hai, bỏ sót nhiều âm. Hệ chỉ đưa ra **295** hộp dự đoán, trong khi có **740** âm thật. Tức là chưa tới một nửa.

*Chỉ vào: ô phải, 0,415 và 0,526.*

Ba, thêm bộ lọc lại làm truy hồi kém đi. Truy hồi kết hợp (hybrid), tức lọc theo loại âm rồi xếp theo nghĩa, đạt nDCG@10 **0,415**. Trong khi chỉ xếp theo nghĩa, chỉ ngữ nghĩa (vector-only), đạt **0,526**.

*Chỉ vào: hai dòng xám dưới ba ô.*

Ngoài ra còn hai điều. Tiền huấn luyện (pretraining) thêm trên DataSEC không giúp SED. Và chọn hệ trên tập phát triển (dev) không đáng tin: thứ hạng các hệ trên tập phát triển và tập kiểm tra chỉ tương quan **0,62**.

*Chỉ vào: bốn nút tên ở hàng cuối.*

Hàng cuối là cách đổi tên. Mã cũ f2 nay gọi là hệ mốc, tức hệ giữa kỳ. B0 là hệ cơ sở, gồm 5 mô hình. V2 và V3 là hai cấu hình LBR: **LBR chính** và **LBR ứng dụng**. Từ đây em dùng tên mới.

> **Nếu thầy hỏi**
>
> **Micro và macro khác nhau thế nào?** Micro cộng dồn số đúng, sai của mọi loại âm rồi mới tính F1, nên loại âm có nhiều sự kiện chi phối. Macro tính F1 từng loại âm rồi lấy trung bình, mỗi loại âm nặng như nhau. Luật chọn hệ dùng micro vì ít dao động hơn.
>
> **0,62 là gì?** Hệ số tương quan hạng Spearman giữa thứ hạng các ứng viên trên tập phát triển và trên tập kiểm tra. Bằng 1 là giữ nguyên thứ tự; 0,62 nghĩa là thứ tự xáo trộn khá nhiều.
>
> **DataSEC không giúp nghĩa là sao?** So nhánh có DataSEC (C) với nhánh không có (B), hiệu F1 là −0,0029, khoảng tin cậy từ −0,0254 đến +0,0199, chứa 0. DataSEC chỉ có nhãn cho cả đoạn, không có thời điểm bắt đầu, kết thúc.

*(Sang slide 5)*

---

## Slide 5 · Tám tuần sau giữa kỳ đã làm gì (khoảng 1 phút)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Dòng thời gian tám tuần, để thầy thấy thứ tự công việc.

**Đọc theo nhân quả, không chỉ theo ngày.** Chọn hệ mới (vì chọn trên tập phát triển không đáng tin) → thử thêm mô hình (không hơn) → đếm lại lỗi rồi làm LBR (vì thấy lỗi ở biên) → tra lại tài liệu, rà soát, thêm chế độ bổ sung → viết lại báo cáo. Mục 7 của phần "Học trước" kể đầy đủ chuỗi này.

**Vì sao có ba ô "218 lần chạy, 42 lượt đo, một lần".** Để chứng minh số trung thực.

- **Manifest** là tệp ghi cấu hình, phiên bản mã và dữ liệu của mỗi lần chạy. Nhờ nó, số nào trong báo cáo cũng truy ngược được về lần chạy đã sinh ra nó.
- **42 lượt đo tập kiểm tra** nghe nhiều, nhưng đó là các hệ khác nhau qua nhiều thế hệ, mỗi hệ đã khóa trước khi đo. Không phải đo đi đo lại một hệ để chọn lần đẹp nhất.

**"Bỏ chữ lần đầu".** Khi tra lại tài liệu, nhóm thấy đã có công trình gần với một số đóng góp, nên không còn nói "lần đầu" (slide 18).

**Dẫn sang slide 6.** Vào phần 2, bắt đầu từ chặng đầu tiên: đổi cách chọn hệ.
:::

*Chỉ vào: dòng thời gian, đi từ trái sang phải.*

Tám tuần sau giữa kỳ chia thành bảy chặng.

- Từ 8 đến 14/10: **chọn hệ mới**, chấm trên dự đoán ngoài mẫu (out-of-fold). Ngày 14/10 khóa **hệ cơ sở**, F1 micro **0,1806**.
- Ngày 8/11: **thử 4 hướng** mới để tìm thêm âm, không hướng nào hơn hệ cơ sở.
- Ngày 9 và 10/11: **làm LBR**, F1 micro lên **0,2965**. Đây là chặng quan trọng nhất.
- Ngày 11/11: tra lại tài liệu và bỏ chữ "lần đầu". Ngày 23 đến 24/11: rà soát độc lập và thêm chế độ truy hồi bổ sung. Từ 27/11 đến 3/12: viết **bản gọn 134 trang**.

*Chỉ vào: ba ô số ở dưới.*

**(có thể bỏ)** Để số đo trung thực, nhóm có **218** lần chạy, lần nào cũng lưu cấu hình và phiên bản mã, gọi là manifest. Có **42** lượt đo SED trên tập kiểm tra (test set), lượt nào cũng ghi sổ. Và mỗi cấu hình đã khóa chỉ được đo trên tập kiểm tra **một lần**.

Dòng dưới cùng là nguyên tắc: tập kiểm tra chỉ để chấm điểm cuối; chọn và chỉnh hệ đều làm trên dữ liệu khác.

> **Nếu thầy hỏi**
>
> **Bốn hướng ở ngày 8/11 là gì?** Tổ hợp 3 lần huấn luyện hệ cơ sở; chưng cất tri thức (knowledge distillation); cửa sổ 20 giây; tăng cường âm lượng và dải tần. Không hướng nào có hiệu dương rõ so với hệ cơ sở.
>
> **Vì sao phải ghi sổ lượt đo tập kiểm tra?** Mỗi lần nhìn số tập kiểm tra rồi sửa hệ là một lần "học" trên tập kiểm tra. Ghi sổ để chứng minh không chọn hệ theo số tập kiểm tra.

*(Sang slide 6)*

---

## Slide 6 · Cách chọn hệ mới: chấm trên 564 bản ghi mô hình chưa học (khoảng 1 phút 30 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Cách chọn hệ mới, và kết quả so mọi ứng viên với hệ cơ sở.

**Trước đó.** Slide 4 cho thấy chọn trên tập phát triển không đáng tin (tương quan 0,62). Thực tế, ba ứng viên thắng vòng sàng lọc trên tập phát triển đều thua khi đo lại trên dữ liệu lớn hơn.

**Vì sao 564 bản ghi tốt hơn 134.** Mẫu lớn gấp hơn bốn lần, nên hiệu giữa hai hệ ít dao động hơn. Vẫn công bằng vì mỗi bản ghi được dự đoán bởi mô hình chưa học nó. Tập kiểm tra vẫn để nguyên, không đụng tới.

**Đọc hình bên phải.** Mỗi dòng là một ứng viên so với hệ cơ sở. Chấm bên phải số 0 là hơn, bên trái là kém; vạch ngang là khoảng tin cậy. Vạch cắt qua 0 thì không kết luận được. Bảy cách cải tiến mô hình đều quanh 0, nghĩa là đổi mô hình không còn giúp. LBR tách hẳn khỏi 0, là cách duy nhất có tác dụng rõ.

**Vì sao vẫn giữ hệ cơ sở**, dù trên tập kiểm tra nó chưa chắc hơn hệ mốc: nó được chọn theo luật ghi trước trên 564 bản ghi, và nó có sẵn dự đoán ngoài mẫu cho cả 564 bản ghi. Đó chính là dữ liệu LBR cần để học (slide 9).

**Lưu ý.** Slide này đã có kết quả LBR, dù LBR được giải thích ở slide 9. Nếu thầy hỏi ngay ở đây, trả lời ngắn: "đó là bước sửa hộp sau mô hình, em xin giải thích ở slide 9".

**Dẫn sang slide 7.** Slide 7 tóm lại các thế hệ SED, để thầy thấy hệ cơ sở và LBR nằm ở đâu.
:::

Sang phần 2, phát hiện sự kiện. Thay đổi đầu tiên là **cách chọn hệ**.

Ở giữa kỳ, nhóm chọn hệ trên tập phát triển. Tập này nhỏ nên kết quả chọn bị nhiễu, như slide trước đã thấy.

*Chỉ vào: lưới 5 × 5 bên trái.*

Vì vậy nhóm gộp tập huấn luyện và tập phát triển thành **564 bản ghi**, chia thành 5 phần. Đây là kiểm chứng chéo 5 phần (5-fold cross-validation). Ở mỗi lượt, ô xanh là phần mô hình chưa học; mô hình học trên 4 phần còn lại rồi dự đoán phần xanh. Sau 5 lượt, mỗi bản ghi có đúng một dự đoán từ mô hình chưa từng thấy nó. Nhóm gọi đó là **dự đoán ngoài mẫu** (out-of-fold).

*Chỉ vào: hình bên phải; các dòng xám quanh vạch 0, rồi các dòng xanh ở dưới.*

Hình bên phải so mọi ứng viên với hệ cơ sở trên các dự đoán này. Mỗi chấm là hiệu F1, vạch ngang là khoảng tin cậy 95% (95% CI). Vạch chạm 0 nghĩa là không chắc có khác biệt.

Có **7 cách** cải tiến mô hình, như thêm transformer, BEATs hay chưng cất tri thức. Cả bảy đều nằm quanh 0, nghĩa là không cách nào hơn hệ cơ sở. Chỉ các dòng LBR màu xanh ở dưới tách hẳn khỏi 0: LBR chính hơn hệ cơ sở **+0,0990**, khoảng tin cậy không chứa 0.

*Chỉ vào: ô 0,2342.*

**(có thể bỏ)** Hệ cơ sở đạt **0,2342** trên dự đoán ngoài mẫu. Trên tập kiểm tra, nó hơn hệ mốc một chút, nhưng khoảng tin cậy chứa 0, nên nhóm không gọi là tốt hơn.

> **Nếu thầy hỏi**
>
> **Bảy cách cụ thể là gì?** Frame-MobileNet thêm transformer; bản đó có chưng cất tri thức; tổ hợp hệ cơ sở với transformer; BEATs huấn luyện tiếp; tổ hợp hệ cơ sở với BEATs; tổ hợp 3 lần huấn luyện hệ cơ sở; tăng cường âm lượng và dải tần. Hiệu từ −0,0290 đến +0,0002.
>
> **Khoảng tin cậy của LBR chính ở đây là bao nhiêu?** +0,0761 đến +0,1200.
>
> **Hệ cơ sở hơn hệ mốc bao nhiêu trên tập kiểm tra?** +0,0164, khoảng tin cậy từ −0,0128 đến +0,0495.
>
> **Transformer, BEATs là gì?** Transformer là kiểu mạng nơ-ron dùng cơ chế chú ý, xem cả chuỗi cùng lúc. BEATs là một mô hình âm thanh lớn tiền huấn luyện tự giám sát, có trọng số công bố.

*(Sang slide 7)*

---

## Slide 7 · Năm thế hệ SED (khoảng 1 phút)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Năm thế hệ SED; mỗi thế hệ sửa một nguyên nhân đã đo được.

**Mạch lý do.**

- **SED v1** thấp vì CNN14 nén thời gian 64 lần: mỗi quyết định ứng với khoảng 0,64 giây. Dù nhận dạng hoàn hảo, F1 theo sự kiện cũng không vượt 0,6294.
- **SED v2** giảm nén còn 8 lần (80 ms một khung) và thêm BiGRU, để mô hình nhìn được ngữ cảnh trước và sau mỗi khung.
- **Hệ mốc** đổi sang bộ mã hóa Frame-MobileNet, đã được học trước để quyết định theo từng khung 40 ms, và dùng cSEBB đặt biên ở chỗ xác suất tăng hoặc giảm mạnh nhất.
- **Hệ cơ sở** giữ mô hình, chỉ đổi cách dùng: lấy trung bình 5 mô hình, và cho cửa sổ 10 giây trượt mỗi 5 giây để âm ở mép cửa sổ không bị cắt.
- **LBR** không phải mô hình SED mới; nó sửa hộp ở đầu ra của hệ cơ sở.

**Đọc biểu đồ.** Cột tăng dần, nhưng bước nhảy lớn nhất là cột cuối (LBR). Tức là sửa đầu ra lợi hơn đổi mô hình.

**Hàng đỏ.** Các hướng hợp lý theo tài liệu nhưng đo ra không hơn. Vẫn báo, vì kết quả âm tính cũng là thông tin.

**Dẫn sang slide 8.** Slide 8 giải thích vì sao nhóm nghĩ tới việc sửa đầu ra.
:::

*Chỉ vào: biểu đồ cột, đi từ trái sang phải.*

SED (phát hiện sự kiện âm thanh) đã qua năm thế hệ. Biểu đồ là F1 micro trên tập kiểm tra của từng thế hệ: SED v1 **0,0941**, SED v2 **0,1476**, hệ mốc **0,1643**, hệ cơ sở **0,1806**, và hệ cơ sở cộng LBR chính **0,2965**.

*Chỉ vào: danh sách bên phải.*

Mỗi thế hệ sửa một nguyên nhân đã đo được:

- **SED v1** dùng CNN14. Mạng này nén trục thời gian 64 lần, nên biên quá thô.
- **SED v2** chỉ nén 8 lần, thêm BiGRU, là một mạng hồi quy đọc chuỗi theo hai chiều, và tăng cường dữ liệu (data augmentation).
- **Hệ mốc** dùng bộ mã hóa Frame-MobileNet đã tiền huấn luyện (pretraining), cộng cSEBB là cách ghép xác suất thành hộp.
- **Hệ cơ sở** dùng 5 mô hình và cửa sổ chồng nhau.
- **LBR** sửa biên sau mô hình.

*Chỉ vào: bốn nút đỏ ở hàng dưới.*

**(có thể bỏ)** Hàng đỏ là các hướng đã thử thêm mà không hơn hệ cơ sở: BEATs đóng băng (frozen), chưng cất tri thức (knowledge distillation), cửa sổ 20 giây, và tăng cường âm lượng, dải tần.

> **Nếu thầy hỏi**
>
> **Vì sao hai cột đầu là 142 bản ghi, ba cột sau là 139?** SED v1 và v2 được chấm trên 142 bản ghi kiểm tra. Từ hệ mốc, nhóm chỉ chấm trên 139 bản ghi có nhãn, vì 3 bản ghi tiếng tua-bin gió không có nhãn sự kiện.
>
> **"Nén thời gian 64 lần" là sao?** Mạng gộp 64 khung liên tiếp thành một, nên mỗi quyết định ứng với khoảng 0,64 giây; không thể đặt biên chính xác hơn mức đó.
>
> **Tăng cường dữ liệu là gì?** Biến đổi âm thanh khi huấn luyện, như trộn hai mẫu (mixup) hay đổi trọng số dải tần (FilterAugment), để mô hình đỡ học thuộc.
>
> **cSEBB là gì?** Một cách ghép từ chuỗi xác suất thành hộp: tìm biên ở chỗ xác suất đổi hướng, còn ngưỡng chỉ quyết định giữ hay bỏ hộp. Của Ebbers và cộng sự.
>
> **Đóng băng (frozen) là gì?** Giữ nguyên trọng số của bộ mã hóa, chỉ học phần đầu ra phía trên.

*(Sang slide 8)*

---

## Slide 8 · Chẩn đoán: mô hình nghe thấy, bước ghép hộp làm mất (khoảng 1 phút 30 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Đếm lỗi của hệ cơ sở. Đây là bước ngoặt của tám tuần.

**Trước đó.** Thử thêm nhiều mô hình mà không cách nào hơn (slide 6, 7). Thay vì thử tiếp, nhóm hỏi ngược lại: hệ đang sai ở đâu?

**Cách đếm.** Lấy 3.294 âm thật trong 564 bản ghi ngoài mẫu, xem từng âm bị bỏ sót vì lý do gì. Dùng dữ liệu ngoài mẫu nên không chạm tập kiểm tra.

**Hai loại lỗi chính.**

- **Không có hộp cùng loại nào chồng lên** (1.477 âm). Tưởng là mô hình không nghe thấy, nhưng 789 âm trong số đó mô hình cho xác suất từ 0,9 trở lên. Mô hình nghe thấy rõ; chính bước ghép xác suất thành hộp đã bỏ mất.
- **Có hộp cùng loại nhưng lệch biên** (872 âm), phần lớn lệch ở thời điểm bắt đầu. Với âm kéo dài, hộp hay mở sớm khoảng 1,5 giây, quá xa dung sai 0,2 giây.

**Ý nghĩa.** Cả hai loại lỗi đều nằm **sau mô hình**. Lỗi lại có hướng (mở sớm, khác nhau theo loại âm), mà lỗi có hướng thì có thể học để sửa.

**Mức trần 0,4641.** Nhóm cố ý dùng nhãn gốc để dời biên các hộp đã có. Đây không phải kết quả, chỉ để biết: nếu sửa được biên thì còn rất nhiều chỗ để tăng so với 0,2342, nên hướng này đáng làm.

**Dẫn sang slide 9.** Slide 9 là cách sửa: LBR. Từ slide 9, Tính trình bày.
:::

Trước khi thử thêm mô hình, nhóm đếm lại lỗi của hệ cơ sở trên 564 bản ghi ngoài mẫu. Bước này không dùng tập kiểm tra.

*Chỉ vào: hình trên, thanh xanh dài nhất.*

Hình trên chia **2.702** âm thật bị bỏ sót theo loại lỗi. Loại nhiều nhất là không có hộp nào chồng lên.

*Chỉ vào: ô "592 / 3.294".*

Tổng cộng có **3.294** âm thật, hệ chỉ tìm đúng **592** theo chuẩn event-based F1.

*Chỉ vào: ô "789 (53%)", rồi cột cam cao nhất trong hình.*

Điểm quan trọng: trong các âm không có hộp nào, **789 âm, tức 53%**, mô hình vẫn cho xác suất từ **0,9** trở lên. Nghĩa là **mô hình đã nghe thấy**, nhưng bước ghép xác suất thành hộp làm mất.

*Chỉ vào: ô "−1,5 s".*

Lỗi biên cũng có hướng: với âm kéo dài như tàu hỏa hay máy bay, hộp mở sớm khoảng **1,5 giây**.

*Chỉ vào: ô "0,4641".*

Nếu sửa biên đúng trong khoảng 1 giây, F1 lên **0,4641**, so với **0,2342** hiện tại. Đây chỉ là mức trần để biết hướng này đáng làm.

Kết luận ở dòng dưới: lỗi nằm **sau mô hình**, nên nhóm học cách sửa hộp, không huấn luyện lại mô hình. ⇄ *Tính*

> **Nếu thầy hỏi**
>
> **789 là 53% của cái gì?** Của 1.477 âm thật không có hộp dự đoán cùng loại âm nào.
>
> **Mức trần 0,4641 tính thế nào?** Dùng chính nhãn gốc để dời biên các hộp đã có trong khoảng ±1 giây. Đây là phép thử "nếu biên đúng thì được bao nhiêu", không phải kết quả của hệ.
>
> **Xác suất 0,9 là xác suất gì?** Xác suất lớn nhất mà mô hình cho loại âm đó, trong khoảng thời gian của âm thật.

*(Sang slide 9)*

---

## Slide 9 · LBR: học cách dời biên và chấm lại từng hộp (khoảng 1 phút 30 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** LBR là gì và học như thế nào.

**Nối với slide 8.** Slide 8 tìm ra hai loại lỗi; LBR có hai bộ học, mỗi bộ nhắm một loại:

- Lỗi lệch biên → **bộ tinh chỉnh** đoán nên dời thời điểm bắt đầu, kết thúc bao nhiêu.
- Hộp đúng bị bỏ, hộp sai được giữ → **bộ chấm lại** xét lại từng hộp, kể cả những hộp mà hệ cơ sở đã bỏ vì điểm thấp, rồi tự quyết giữ hay bỏ dựa trên nhiều thông tin hơn điểm thô.

**LBR đọc gì để quyết định.** Điểm của hộp, độ dài, loại âm, và đường xác suất của mô hình quanh hai biên. Ví dụ đường xác suất lên từ từ ở đầu hộp tàu hỏa thì có thể hộp đang mở sớm.

**Vì sao dùng cây tăng cường gradient.** Dữ liệu học là một bảng: mỗi hộp một dòng, mỗi đặc trưng một cột. Loại mô hình này thường dùng cho dữ liệu bảng, học nhanh, không cần huấn luyện lại mô hình âm thanh.

**Vì sao cần học chéo lồng nhau.** LBR học trên dự đoán ngoài mẫu, có nhãn gốc. Nếu học và chấm trên cùng bản ghi, LBR sẽ "nhớ đáp án" và điểm sẽ cao giả. Học chéo lồng nhau giữ cho điểm ngoài mẫu của LBR trung thực, nhờ đó nhóm mới ghi trước cấu hình rồi mở tập kiểm tra.

**Hai cấu hình khác nhau thế nào.** Cùng bộ tinh chỉnh và cùng đặc trưng; khác ở bộ chấm lại:

- **LBR chính:** bộ chấm lại học "hộp đúng" theo nghĩa chặt của F1 theo sự kiện (bắt đầu lệch không quá 0,2 giây), và chọn ngưỡng cho F1 cao nhất. Giữ ít hộp, hộp nào giữ cũng khá chắc.
- **LBR ứng dụng:** bộ chấm lại học "hộp đúng" theo nghĩa lỏng (chồng lên âm thật cùng loại ít nhất 10%), và chọn ngưỡng cho độ phủ cao nhất, với độ chính xác theo giao nhau ít nhất 0,6. Giữ nhiều hộp hơn: ít bỏ sót, nhưng có thêm hộp sai.

Giống như chỉnh độ nhạy của chuông báo: nhạy quá thì báo nhầm, kém nhạy thì bỏ sót.

**Điều cần nói thật nếu bị hỏi.** LBR ứng dụng được nghĩ ra sau khi xem kết quả của LBR chính trên dữ liệu ngoài mẫu (không phải trên tập kiểm tra), rồi được ghi trước và đo trên tập kiểm tra cùng một lượt. Vì vậy nó là cấu hình cho ứng dụng, không thay kết quả chính.

**Hình bên trái dựng tay.** Nói rõ để thầy không tưởng là dữ liệu thật.

**Dẫn sang slide 10.** Slide 10 là kết quả của LBR chính trên tập kiểm tra.
:::

LBR là viết tắt của Learned Boundary Refinement, tức **tinh chỉnh biên học được**. Đây là bước chạy sau mô hình SED, không huấn luyện lại mô hình.

*Chỉ vào: hình bên trái. Nói rõ đây là hình dựng tay.*

Hình trái là minh họa dựng tay, không phải dữ liệu. LBR gồm hai bộ học nhỏ, đều là cây tăng cường gradient (gradient boosting).

*Chỉ vào: nửa trên của hình.*

Bộ thứ nhất là **bộ tinh chỉnh**. Với mỗi hộp, nó đọc điểm, độ dài, loại âm và xác suất quanh biên, rồi đoán nên dời thời điểm bắt đầu, kết thúc bao nhiêu. Trong hình, hộp mở sớm được dời về gần nhãn gốc.

*Chỉ vào: nửa dưới, vạch ngưỡng đỏ.*

Bộ thứ hai là **bộ chấm lại**. Nó ước lượng xác suất mỗi hộp là đúng. Hộp trên vạch ngưỡng thì giữ, dưới thì bỏ.

*Chỉ vào: danh sách bên phải.*

Hai bộ này học bằng học chéo lồng nhau (nested cross-fitting): bộ học nào cũng không chấm bản ghi mà nó đã học. Cấu hình được ghi trước (pre-registration), rồi mới mở tập kiểm tra.

*Chỉ vào: hai nút dưới cùng.*

Nhóm có hai cấu hình, chung bộ tinh chỉnh, khác ở bộ chấm lại và ngưỡng: **LBR chính** lấy ngưỡng cho F1 cao nhất, là kết quả chính. **LBR ứng dụng** lấy ngưỡng cho độ phủ cao nhất, dùng trong ứng dụng.

> **Nếu thầy hỏi**
>
> **Cây tăng cường gradient là gì?** Mô hình gồm nhiều cây quyết định nhỏ; cây sau học sửa phần sai còn lại của các cây trước. Nhóm dùng bản của thư viện scikit-learn: một cây hồi quy đoán độ dời biên, một cây phân loại đoán hộp đúng hay sai.
>
> **Học chéo lồng nhau tránh rò nhãn thế nào?** Chia bản ghi thành nhiều phần; bộ học dùng cho phần nào chỉ được học trên các phần còn lại. Vì vậy không bản ghi nào bị chấm bởi bộ học đã thấy nhãn của nó.
>
> **Ghi trước là gì?** Viết luật chọn và cấu hình vào tài liệu quyết định (ADR) và commit trước khi xem số tập kiểm tra, để không chỉnh theo số đẹp.
>
> **LBR ứng dụng khác LBR chính cụ thể thế nào?** Bộ chấm lại của LBR ứng dụng học "hộp đúng" theo nghĩa lỏng: chồng lên âm thật cùng loại ít nhất 10%, thay vì bắt đầu lệch không quá 0,2 giây. Ngưỡng chọn cho độ phủ cao nhất, với điều kiện độ chính xác theo giao nhau ít nhất 0,6.
>
> **LBR khác cSEBB thế nào?** cSEBB là luật cố định để ghép hộp. LBR học từ dữ liệu cách sửa các hộp mà cSEBB đã ghép.

*(Sang slide 10)*

---

## Slide 10 · LBR chính trên tập kiểm tra: F1 tăng rõ (khoảng 1 phút 30 giây) ⇄ *Tính*

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Kết quả của LBR chính trên tập kiểm tra, cải thiện lớn nhất của đề tài.

**Hiểu con số.**

- Micro từ 0,1806 lên 0,2965: tính gộp mọi loại âm. Macro từ 0,1366 lên 0,2356: mỗi loại âm nặng như nhau, nên loại âm hiếm cũng được tính đủ. Cả hai cùng tăng, tức không phải chỉ vài loại âm nhiều sự kiện kéo lên.
- Hiệu +0,1159, khoảng tin cậy từ +0,0741 đến +0,1593: cả khoảng nằm bên phải 0, nên đây là cải thiện thật, không phải may rủi.

**Ba ô dưới trả lời câu hỏi "LBR có quá khớp không".**

- Quá khớp là học thuộc dữ liệu đã thấy. Nếu LBR quá khớp, nó sẽ đẹp trên dữ liệu ngoài mẫu mà tụt trên tập kiểm tra. Ở đây hiệu ngoài mẫu (+0,0990) và hiệu trên tập kiểm tra (+0,1159) cùng hướng, cùng cỡ.
- Tăng ở 15 loại âm, không chỉ ở một hai loại.
- Với 19 loại âm hợp bối cảnh đô thị Việt Nam, kết quả vẫn tăng (0,1892 lên 0,3120). Chỉ là lọc loại âm trên DataSED, chưa phải dữ liệu thu ở Việt Nam.

**Dẫn sang slide 11.** F1 tăng chưa phải toàn bộ câu chuyện; slide 11 cho thấy LBR chính đánh đổi cái gì.
:::

Tập kiểm tra được mở một lần cho các cấu hình đã khóa.

*Chỉ vào: biểu đồ cột bên trái.*

Trên **139** bản ghi, LBR chính tăng F1 theo sự kiện (event-based F1) micro từ **0,1806 lên 0,2965**, macro từ **0,1366 lên 0,2356**.

*Chỉ vào: khung bên phải, số lớn rồi trục số.*

Hiệu micro là **+0,1159**. Khoảng tin cậy 95% (95% CI) từ **+0,0741 đến +0,1593**. Trên trục số, cả khoảng nằm bên phải số 0, nên đây là cải thiện đáng tin, và là cải thiện lớn nhất của đề tài.

*Chỉ vào: ba ô ở dưới.*

Ba ô dưới trả lời câu hỏi LBR có quá khớp không.

- Ô một: hiệu trên dự đoán ngoài mẫu là **+0,0990**, sang tập kiểm tra là **+0,1159**, cùng hướng và cùng cỡ. Nếu quá khớp thì sang tập kiểm tra sẽ tụt.
- Ô hai: theo loại âm, F1 tăng ở **15** loại, giảm ở 2 loại, 3 loại vẫn bằng 0.
- Ô ba: trên **19** loại âm hợp bối cảnh đô thị Việt Nam, F1 từ **0,1892 lên 0,3120**.

> **Nếu thầy hỏi**
>
> **Ba loại âm vẫn bằng 0 là vì sao?** Mô hình gốc không sinh hộp đúng loại âm đó; LBR chỉ sửa được hộp đã có, không tạo hộp mới.
>
> **Loại âm nào tăng mạnh nhất?** Các loại âm kéo dài bị mở sớm, như tàu hỏa, máy bay, đúng như chẩn đoán ở slide 8.
>
> **19 loại âm Việt Nam là gì?** Lọc bỏ các loại âm ít gặp ở đô thị Việt Nam khỏi 21 loại âm của DataSED. Đây chỉ là lọc trên DataSED, chưa phải dữ liệu thu ở Việt Nam.
>
> **Quá khớp (overfitting) là gì?** Học thuộc dữ liệu đã thấy nên điểm cao trên dữ liệu đó nhưng tụt trên dữ liệu mới.

*(Sang slide 11)*

---

## Slide 11 · LBR chính: biên chuẩn hơn, nhưng không tìm thêm âm (khoảng 1 phút 45 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** LBR chính làm biên chuẩn hơn nhưng không tìm thêm âm. Đây là phát hiện dẫn tới luận điểm.

**Trước đó.** Giữa kỳ nhóm chỉ đo F1 theo sự kiện. Sau khi có LBR, nhóm đo thêm độ phủ (xem "Học trước" mục 4) và thấy hai chỉ số đi ngược nhau.

**Vì sao F1 tăng mà độ phủ không tăng.** F1 theo sự kiện thưởng hộp có biên khớp. LBR chính dời biên cho khớp hơn và bỏ bớt hộp yếu, nên F1 tăng. Nhưng nó gần như không tìm thêm âm mới, và bỏ cả một ít hộp đúng, nên độ phủ giảm nhẹ (0,5351 xuống 0,5108). F1 theo đoạn giảm (0,7260 xuống 0,5965) cũng vì bớt hộp: có những giây có âm thật mà không còn hộp nào.

**Đọc hình.** Mỗi hàng là một hệ trên cùng một bản ghi. Nhìn từng loại âm của nhãn gốc, rồi xem hàng nào có vạch cùng màu ở cùng chỗ. LBR ứng dụng có nhiều vạch nhất: bắt được tiếng chim và sấm, nhưng cũng thêm tiếng quạ không có thật. Đó đúng là đánh đổi của nó.

**Ý nghĩa.** Hai cấu hình phục vụ hai mục đích: LBR chính khi cần biên chuẩn (kết quả nghiên cứu), LBR ứng dụng khi cần không bỏ sót (người dùng ứng dụng).

**Dẫn sang slide 12.** Trước khi nói tới mô tả và truy hồi, slide 12 trả lời câu thầy hay hỏi: F1 khoảng 0,30 là cao hay thấp.
:::

LBR chính có một đánh đổi mà giữa kỳ chưa thấy, vì lúc đó nhóm chưa đo **độ phủ sự kiện** (event coverage). Độ phủ trả lời câu hỏi đơn giản: trong các âm thật sự có trong bản ghi, hệ tìm ra được bao nhiêu phần trăm. Chỉ cần hộp đúng loại âm và chồng lên ít nhất 10% thời gian của âm đó là tính đã tìm ra, không cần khớp biên.

*Chỉ vào: hình trên, hàng "Nhãn gốc" trước.*

Hình là một bản ghi thật của tập phát triển. Mỗi hàng là một hệ, mỗi vạch màu là một âm. Hàng đầu là nhãn gốc: tiếng chim suốt bản ghi, sấm, máy bay phản lực và xe chạy qua.

*Chỉ vào: lần lượt ba hàng dưới.*

Hệ mốc và LBR chính chỉ bắt được vài đoạn. LBR ứng dụng bắt được tiếng chim và sấm, nhưng thêm tiếng quạ không có trong nhãn, và vẫn sót xe chạy qua.

*Chỉ vào: bốn ô số ở dưới.*

Bốn ô dưới là số trên tập kiểm tra. Độ phủ của hệ cơ sở là **0,5351**. Với LBR chính, độ phủ còn **giảm nhẹ xuống 0,5108**, dù F1 tăng. F1 theo đoạn 1 giây (segment-based F1) cũng giảm, từ **0,7260 xuống 0,5965**. Tức là LBR chính làm **biên chuẩn hơn**, nhưng **không tìm thêm âm**.

LBR ứng dụng đi ngược lại: độ phủ **0,8203**.

> **Nếu thầy hỏi**
>
> **F1 theo đoạn là gì?** Chia bản ghi thành từng giây, chỉ hỏi trong giây đó có loại âm ấy hay không. Không phạt lệch biên dưới 1 giây.
>
> **Vì sao F1 tăng mà độ phủ giảm?** Bộ chấm lại bỏ các hộp yếu, phần lớn là hộp sai, nên F1 tăng; nhưng cũng bỏ một ít hộp đúng, nên độ phủ giảm nhẹ. Bộ tinh chỉnh chỉ dời biên, không tạo hộp mới.
>
> **LBR ứng dụng đổi lại mất gì?** Độ chính xác theo giao nhau thấp hơn: 0,7812 so với 0,9706 của hệ cơ sở. Nó đưa ra 668 hộp cho 740 âm thật.
>
> **Bản ghi trong hình là bản nào?** S-0009 của tập phát triển; kết quả LBR ở đây là dự đoán ngoài mẫu.

*(Sang slide 12)*

---

## Slide 12 · F1 khoảng 0,30 là cao hay thấp? (khoảng 1 phút 15 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Đặt F1 khoảng 0,30 cạnh hai mốc để thầy thấy nó không thấp như con số trông có vẻ.

**Mốc 1: con người.** DataSED có 8 cặp bản ghi giống hệt nhau mà người gán nhãn hai lần. So hai lần gán với nhau cho biết chính con người khớp nhau đến đâu: chỉ 0,5785 với dung sai 0,2 giây. Nghĩa là ngay nhãn gốc cũng không đặt biên chính xác tới mức 0,2 giây. Máy không thể khớp nhãn tốt hơn nhiều so với việc nhãn tự khớp với chính nó.

**Vì sao F1 theo đoạn lại gần mức người (98%).** F1 theo đoạn chỉ hỏi trong từng giây có âm gì, không quan tâm biên. Hệ gần mức người ở đây, tức là **nhận ra âm gì thì đã ổn, đặt biên chính xác mới khó**. Điều này khớp với chẩn đoán ở slide 8.

**Vì sao không nói "ngang người".** Mẫu chỉ có 8 cặp, quá ít để khẳng định.

**Mốc 2: kết quả đã công bố.** Chỉ để hình dung độ khó: bài toán ghi âm đời thực ở DCASE 2016 cũng có F1 rất thấp. Dữ liệu khác nhau nên không so trực tiếp.

**Dẫn sang slide 13.** Vào phần 3: từ các kết quả SED, nhóm rút ra luận điểm cho mô tả và truy hồi.
:::

F1 khoảng 0,30 nghe thấp, nên nhóm đặt nó cạnh hai mốc.

*Chỉ vào: đường đứt trong hình, rồi ô 51%.*

Mốc thứ nhất là các đường đứt. DataSED có **8 cặp** bản ghi giống hệt nhau mà người gán nhãn hai lần. Coi lần gán này là đáp án, lần kia là dự đoán, thì với dung sai (collar) **0,2 giây**, hai lần gán chỉ khớp nhau **0,5785**. LBR chính đạt khoảng **51%** mức đó.

*Chỉ vào: cột bên phải của hình, rồi ô 98%.*

Nhưng với F1 theo đoạn 1 giây (segment-based F1), hệ cơ sở đạt khoảng **98%** của mức đồng thuận **0,7425**. Nghĩa là nhận ra trong từng giây có âm gì thì đã gần mức đồng thuận; **đặt biên chính xác** mới là chỗ khó. Vì mẫu chỉ có 8 cặp, nhóm không khẳng định là ngang người.

*Chỉ vào: hai dòng dưới bên trái.*

**(có thể bỏ)** Mốc thứ hai là kết quả đã công bố. Ở DCASE **2016** nhiệm vụ 3, ghi âm đời thực, F1 chỉ từ **0,015 đến 0,081**. Hệ cơ sở DCASE **2023** trên DESED có PSDS-1 là **0,327**. Dữ liệu khác nhau, nên đây chỉ để hình dung độ khó, không so trực tiếp.

> **Nếu thầy hỏi**
>
> **DCASE là gì?** Detection and Classification of Acoustic Scenes and Events, cuộc thi và hội thảo hằng năm về phát hiện, phân loại âm thanh.
>
> **PSDS là gì?** Polyphonic Sound Detection Score, điểm tổng hợp trên cả dải ngưỡng. PSDS-1 đòi hộp chồng lấp nhiều với sự kiện (biên khớp); PSDS-2 chỉ đòi chồng lấp ít và phạt nhầm loại âm.
>
> **DESED là gì?** Bộ dữ liệu âm thanh trong nhà dùng ở DCASE, đoạn 10 giây, phần lớn tổng hợp.
>
> **Dung sai 0,2 giây là gì?** Mức lệch thời điểm bắt đầu cho phép khi chấm F1 theo sự kiện; thời điểm kết thúc được nới theo độ dài sự kiện.

*(Sang slide 13)*

---

## Slide 13 · Độ phủ sự kiện quyết định chất lượng mô tả và truy hồi (khoảng 1 phút 15 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Luận điểm của báo cáo cuối: mô tả và truy hồi tốt lên theo độ phủ, không theo F1.

**Trước đó.** Slide 11 cho thấy F1 và độ phủ có thể đi ngược nhau. Câu hỏi tiếp theo: với phần mô tả và truy hồi phía sau, cái nào quan trọng hơn?

**Đọc bốn biểu đồ.** Biểu đồ đầu (F1) xếp: LBR chính cao nhất. Ba biểu đồ sau (độ phủ, nDCG@10, câu có trả lời) xếp giống nhau: LBR ứng dụng cao nhất, LBR chính gần bằng hệ cơ sở. Tức là thứ tự của mô tả và truy hồi đi theo độ phủ, không theo F1.

**Vì sao như vậy.** Chuỗi ba khối ở dưới slide chính là mục 1 của phần "Học trước": bước 2, 3, 4 chỉ dùng danh sách hộp của bước 1. Âm bị SED sót thì không có trong danh sách; mô tả không được nhắc âm ngoài danh sách; bộ lọc chỉ giữ bản ghi có âm cần tìm. Còn việc biên lệch 1 giây thì gần như không ảnh hưởng: mô tả vẫn nhắc đúng âm, bộ lọc vẫn giữ đúng bản ghi.

**Ý nghĩa thực tế.** Muốn hệ hỏi đáp tốt hơn thì phải tìm ra nhiều âm hơn: ở bước SED (như LBR ứng dụng), hoặc ở bước truy hồi (như chế độ bổ sung ở slide 16).

**Dẫn sang slide 14.** Hai slide sau kiểm luận điểm này, lần lượt cho mô tả và cho truy hồi.
:::

Sang phần 3, mô tả và truy hồi. Từ các kết quả trên, nhóm rút ra **luận điểm của báo cáo cuối**.

*Chỉ vào: ba nhãn màu ở trên, rồi biểu đồ đầu tiên.*

Bốn biểu đồ so ba hệ trên tập kiểm tra: xám là hệ cơ sở, xanh dương là LBR chính, xanh lá là LBR ứng dụng. Biểu đồ đầu là F1 theo sự kiện (event-based F1): LBR chính cao nhất, **0,2965**, so với **0,1806** và **0,2287**.

*Chỉ vào: ba biểu đồ nền xanh, quét từ trái sang phải.*

Ba biểu đồ nền xanh là độ phủ sự kiện (event coverage), nDCG@10 của truy hồi kết hợp, và số câu có trả lời trên **97**. Cả ba xếp cùng một thứ tự. Độ phủ: **0,5351, 0,5108, 0,8203**. nDCG@10: **0,383, 0,404, 0,670**. Câu có trả lời: **58, 62, 95**. LBR ứng dụng vượt hẳn, còn LBR chính gần như ngang hệ cơ sở.

*Chỉ vào: chuỗi ba khối ở dưới.*

Lý do nằm ở chuỗi phía dưới. SED bỏ sót một âm thì âm đó không có trong danh sách sự kiện. Bộ sinh mô tả chỉ được nhắc âm có trong danh sách, nên mô tả không nhắc âm đó. Bộ lọc chỉ trả bản ghi có âm thỏa điều kiện, nên truy hồi cũng không tìm ra.

*Chỉ vào: dòng xanh lá cuối.*

Vì vậy, muốn mô tả và câu trả lời đúng hơn thì phải **tăng độ phủ**, ở SED hoặc ở bước truy hồi, chứ không chỉ tăng F1.

> **Nếu thầy hỏi**
>
> **"Câu có trả lời" tính thế nào?** Câu trả lời có ít nhất một bằng chứng (bản ghi và khoảng thời gian), trên 97 câu hỏi có ít nhất một bản ghi liên quan.
>
> **nDCG@10 tính thế nào?** Xét 10 kết quả đầu; bản ghi liên quan (theo nhãn gốc) càng nằm cao càng được nhiều điểm, rồi chia cho điểm của cách xếp hoàn hảo. Bằng 1 là hoàn hảo.
>
> **Vì sao bộ sinh không được nhắc âm ngoài danh sách?** Để mô tả không bịa: mọi âm được nhắc đều có bằng chứng là một sự kiện. Cái giá là bỏ sót theo SED.

*(Sang slide 14)*

---

## Slide 14 · Mô tả (caption): không bịa âm, nhưng vẫn bỏ sót (khoảng 1 phút 30 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Mô tả không bịa âm, nhưng vẫn bỏ sót, và lỗi đó chủ yếu do SED.

**Hai cách so, cần phân biệt rõ.**

- **So với danh sách dự đoán:** đo lỗi của **bộ viết mô tả**. Câu hỏi: nó có nhắc âm ngoài danh sách không? Kết quả đã có từ giữa kỳ: có ràng buộc thì ảo giác bằng 0.
- **So với nhãn gốc:** đo lỗi của **cả chuỗi** (SED cộng bộ viết). Câu hỏi: mô tả có đúng với âm thật không? Đây là phần mới.

**Đọc biểu đồ.** Ở ba hệ đầu, mô tả quên khoảng một phần ba số loại âm có thật. Lý do không nằm ở bộ viết, vì so với danh sách nó không quên. Lý do là SED không đưa các âm đó vào danh sách. LBR ứng dụng tìm nhiều âm hơn nên bỏ sót giảm mạnh (0,107), nhưng ảo giác so với nhãn gốc tăng (0,178), vì danh sách của nó có cả hộp sai. Lại đúng đánh đổi ở slide 11.

**Ràng buộc là gì, nói đơn giản.** Mô hình ngôn ngữ chỉ được viết theo một khuôn dựng từ danh sách sự kiện, nên không thể viết tên âm ngoài danh sách. Vì vậy "ảo giác bằng 0" là do cách dựng, không phải do mô hình giỏi. Điều đáng đo là cái giá của ràng buộc (bỏ sót) và mức sai của cách viết tự do.

**Vì sao ứng dụng dùng mô tả theo mẫu.** Câu ràng buộc gần giống câu theo mẫu, mà mô tả theo mẫu không có lỗi đo được và không tốn tính toán. Trong ứng dụng, mô hình ngôn ngữ chỉ dùng để đọc câu hỏi.

**Dẫn sang slide 15.** Slide 15 kiểm luận điểm ở phần truy hồi.
:::

*Chỉ vào: ô "0" ở góc trên.*

Với mô tả (caption), ô đầu là kết quả đã có từ giữa kỳ. So với danh sách sự kiện dự đoán, bộ sinh **không bịa**: ảo giác (hallucination) bằng 0.

*Chỉ vào: biểu đồ bên trái.*

Điểm mới là so thêm với **nhãn gốc** (ground truth), trên tập phát triển. Biểu đồ trái là mô tả theo mẫu của bốn hệ. Cột đỏ là bỏ sót (omission): hệ mốc **0,373**, hệ cơ sở **0,342**, LBR chính **0,415**, LBR ứng dụng **0,107**. Cột xám là ảo giác so với nhãn gốc: **0,011, 0,019, 0,022** và **0,178**.

*Chỉ vào: ô "0,342–0,415".*

Tức là ở ba hệ đầu, mô tả bỏ sót từ **0,342 đến 0,415**, khoảng một phần ba số loại âm có thật. LBR ứng dụng giảm bỏ sót còn **0,107**, nhưng ảo giác lên **0,178**, vì nó dự đoán cả những âm sai.

*Chỉ vào: hai dòng xanh lá.*

Với cách viết tự do bằng mô hình ngôn ngữ, mô tả hay thêm bối cảnh không có thật, từ **0,259 đến 0,403** số mô tả. Khi có ràng buộc (constrained decoding), con số này về 0.

*Chỉ vào: dòng đỏ ở dưới.*

Kết luận: lỗi còn lại của mô tả chủ yếu do **SED bỏ sót**, không do bộ sinh.

*Chỉ vào: hai dòng xanh dương.*

**(có thể bỏ)** Thêm hai việc nhỏ. Mô tả gom theo loại âm ngắn đi, từ **400** xuống **119** ký tự. Và nhãn "độ tin cậy thấp" mang thông tin thật: mệnh đề gắn nhãn này chỉ đúng **17/98** lần, còn câu thường đúng **202/228** lần.

> **Nếu thầy hỏi**
>
> **Ảo giác và bỏ sót tính thế nào?** Ảo giác là tỷ lệ lần nhắc nguồn âm không có trong nguồn được so. Bỏ sót là tỷ lệ loại âm có trong nguồn mà mô tả không nhắc. Nguồn là danh sách dự đoán (đo lỗi của bộ sinh) hoặc nhãn gốc (đo độ đúng với âm thanh).
>
> **Ràng buộc (constrained decoding) là gì?** Mô hình ngôn ngữ Qwen chỉ được sinh chữ theo một ngữ pháp dựng riêng cho từng bản ghi từ danh sách sự kiện, nên không thể nhắc âm ngoài danh sách và phải theo đúng thứ tự thời gian.
>
> **"Theo mẫu" là gì?** Mô tả ghép bằng câu mẫu cố định từ danh sách sự kiện, không dùng mô hình ngôn ngữ. Ứng dụng dùng cách này.
>
> **Suy diễn bối cảnh là gì?** Mô tả thêm nguyên nhân hay bối cảnh không có trong danh sách, ví dụ "có tai nạn".
>
> **Bộ đo ảo giác có tin được không?** Nó khớp người đọc ở mức 0,896 và 0,936, nhưng chỉ bắt được 62% nguồn âm nằm ngoài hệ loại âm, nên ảo giác của cách viết tự do là cận dưới.

*(Sang slide 15)*

---

## Slide 15 · Truy hồi: bộ lọc loại mất bản ghi vì SED bỏ sót (khoảng 1 phút 15 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Vì sao truy hồi kết hợp thua chỉ ngữ nghĩa, vấn đề số 3 còn treo từ giữa kỳ.

**Nhắc lại ba chế độ.** Chỉ ngữ nghĩa: xếp mọi bản ghi theo độ gần nghĩa giữa câu hỏi và mô tả, không lọc. Kết hợp: chỉ giữ bản ghi có đủ âm mà câu hỏi đòi (theo danh sách dự đoán), rồi mới xếp. Nhãn "đúng" để chấm lấy từ nhãn gốc.

**Vì sao kết hợp thua.** Bộ lọc chạy trên âm **dự đoán**. Một bản ghi thật sự có tiếng còi, nhưng SED sót tiếng còi, thì bộ lọc loại bản ghi đó, dù nó là đáp án đúng. Chỉ ngữ nghĩa không lọc nên vẫn có cơ hội đưa bản ghi đó lên. Đếm ở kho hệ cơ sở: gần một nửa số cặp (câu hỏi, bản ghi đúng) bị bộ lọc loại.

**Vì sao kho LBR ứng dụng lại thắng.** Độ phủ cao nên ít âm bị sót, bộ lọc ít loại nhầm (chỉ còn 127 cặp), và lợi thế của bộ lọc (kết quả nào cũng đúng điều kiện) mới thể hiện ra. Lại đúng luận điểm ở slide 13.

**Bộ phân tích câu hỏi không phải nguyên nhân chính.** Nó chỉ làm đổi kết quả ở 4 đến 12 câu trên 97, ít hơn nhiều so với phần do SED.

**Dẫn sang slide 16.** Đã biết lỗi nằm ở chỗ bộ lọc để trống, slide 16 là cách lấp chỗ trống đó.
:::

Ở truy hồi, câu hỏi là: truy hồi kết hợp, tức lọc trước rồi xếp theo nghĩa, có tốt hơn chỉ xếp theo nghĩa không.

*Chỉ vào: biểu đồ cột bên trái.*

Biểu đồ trái là nDCG@10 trên tập kiểm tra, ở bốn kho sự kiện. Xám là chỉ ngữ nghĩa (vector-only), xanh là kết hợp (hybrid). Ở ba kho đầu, kết hợp thấp hơn: hệ mốc **0,415** so với **0,526**, hệ cơ sở **0,383** so với **0,458**, LBR chính **0,404** so với **0,491**. Chỉ ở kho LBR ứng dụng thì kết hợp cao hơn: **0,670** so với **0,630**.

*Chỉ vào: hình bên phải, phần xám.*

Vì sao? Không phải do xếp sai thứ tự, mà do **bộ lọc loại mất kết quả**. Hình phải đếm **705** cặp gồm câu hỏi và bản ghi đúng. Phần xám là các cặp bị bộ lọc loại, vì SED không tìm ra âm mà câu hỏi cần.

*Chỉ vào: bốn ô số ở dưới.*

- Kho hệ cơ sở: **349 / 705** cặp đúng bị loại, gần một nửa.
- Kho LBR ứng dụng: chỉ còn **127** cặp.
- Kho hệ mốc: **32/97** câu hỏi không có kết quả nào khi dùng kết hợp.

**(có thể bỏ)** Bộ phân tích câu hỏi (query parser) cũng có lỗi, nhưng chỉ làm đổi kết quả ở **4 đến 12** câu trên 97, ít hơn nhiều so với phần do SED.

> **Nếu thầy hỏi**
>
> **Kho sự kiện (event store) là gì?** Cơ sở dữ liệu PostgreSQL lưu sự kiện của một hệ SED. Mỗi hệ một kho, nên có 4 kho để so truy hồi trên cùng 97 câu hỏi.
>
> **Chỉ ngữ nghĩa xếp theo nghĩa bằng cách nào?** Đổi câu hỏi và mô tả của từng bản ghi thành vector bằng mô hình BGE-M3 (dùng được cả tiếng Việt và tiếng Anh), rồi xếp theo độ gần của hai vector.
>
> **Bộ phân tích câu hỏi là gì?** Mô hình ngôn ngữ đổi câu hỏi tự nhiên thành bộ lọc: loại âm cần có và quan hệ thời gian như "trước", "sau", "chồng nhau". Nó đúng hoàn toàn 0,855 trên câu mẫu.
>
> **"Bản ghi đúng" lấy từ đâu?** Tính từ nhãn gốc, theo đúng nghĩa của bộ lọc, không từ dự đoán của SED.

*(Sang slide 16)*

---

## Slide 16 · Chế độ bổ sung (backfill): lọc trước, rồi bù kết quả gần nghĩa (khoảng 1 phút 15 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Chế độ bổ sung: giữ ưu điểm của bộ lọc, bù nhược điểm bỏ sót.

**Ý tưởng.** Kết hợp đúng điều kiện nhưng hay để trống ô vì SED sót. Chỉ ngữ nghĩa lấp đầy ô nhưng không bảo đảm điều kiện. Bổ sung lấy cả hai: kết quả thỏa bộ lọc đứng đầu, ô còn trống lấp bằng kết quả gần nghĩa nhất, và đánh dấu riêng là "gần khớp".

**Vì sao được phép đo trên tập kiểm tra.** Chế độ này nghĩ ra sau khi xem lỗi ở slide 15. Để công bằng, định nghĩa được ghi trước, không có tham số nào để chỉnh, kiểm trên tập phát triển, rồi mới đo trên tập kiểm tra đúng một lần.

**Hiểu kết quả.** Hơn chỉ ngữ nghĩa và hơn kết hợp ở cả 4 kho, khoảng tin cậy đều dương, tức cải thiện thật.

**Cái giá, phải nói rõ.** Chỉ 29 đến 57% kết quả thỏa bộ lọc; phần còn lại chỉ là gợi ý gần nghĩa. Vì vậy câu trả lời chỉ khẳng định dựa trên phần thỏa bộ lọc, còn phần gần nghĩa chỉ hiện như gợi ý để người dùng tự nghe lại.

**Dẫn sang slide 17.** Vào phần 4: các kết quả trên được đưa vào ứng dụng web thế nào.
:::

Từ phân tích đó, nhóm thêm **chế độ bổ sung** (backfill).

*Chỉ vào: hình minh họa bên trái, từng hàng, rồi danh sách bên phải.*

Hình trái minh họa **10** ô kết quả của một câu hỏi, ở bốn chế độ:

- Chỉ lọc (filter-only): chỉ trả bản ghi thỏa điều kiện, nên thường để trống nhiều ô.
- Chỉ ngữ nghĩa (vector-only): lấp đủ 10 ô theo độ gần nghĩa, nhưng nhiều kết quả không thỏa điều kiện.
- Kết hợp (hybrid): lọc trước rồi xếp theo nghĩa, nên cũng để trống.
- Bổ sung: như kết hợp, rồi **lấp ô trống bằng kết quả gần nghĩa nhất**.

*Chỉ vào: hai ô xanh lá.*

Kết quả trên tập kiểm tra: so với chỉ ngữ nghĩa, nDCG@10 của chế độ bổ sung cao hơn **+0,041 đến +0,097**, ở cả 4 kho. So với kết hợp, cao hơn **+0,057 đến +0,160**, và mọi khoảng tin cậy đều dương.

*Chỉ vào: ô đỏ "29–57%".*

Cái giá là chỉ **29 đến 57%** kết quả thỏa bộ lọc; phần còn lại chỉ gần nghĩa. Vì vậy giao diện tách riêng phần gần khớp, và câu trả lời chỉ khẳng định dựa trên phần thỏa bộ lọc.

> **Nếu thầy hỏi**
>
> **Chế độ bổ sung có tham số nào để chỉnh không?** Không. Định nghĩa được ghi trước, kiểm trên tập phát triển, rồi đo tập kiểm tra một lần.
>
> **Vì sao không dùng luôn chỉ ngữ nghĩa?** Chỉ ngữ nghĩa không bảo đảm điều kiện cứng như "dài hơn 30 giây" hay "kính vỡ trước tiếng còi"; các điều kiện đó cần bộ lọc trong cơ sở dữ liệu.

*(Sang slide 17)*

---

## Slide 17 · Ứng dụng web: thiết kế lại, chạy được trên CPU (khoảng 1 phút)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Ứng dụng web chạy thật, dùng đúng hệ đã đo.

**Vì sao ứng dụng dùng LBR ứng dụng, không dùng LBR chính.** Người dùng ứng dụng muốn biết "có âm đó không, ở khoảng nào" để nghe lại. Bỏ sót một âm thì họ không bao giờ biết để nghe; còn biên lệch một chút thì họ vẫn tự nghe ra. Theo luận điểm ở slide 13, độ phủ cao cũng giúp truy hồi tốt hơn.

**Vì sao chạy trên CPU.** Để ứng dụng chạy được trên máy thường, không cần card đồ họa. Trung vị 3,89 giây cho một bản ghi là chấp nhận được với việc giám sát không cần tức thời.

**"691 / 692 sự kiện trùng".** Nhóm chạy hệ trong ứng dụng và hệ đã đo trên cùng dữ liệu để chắc ứng dụng không dùng nhầm phiên bản. Kiểm này chạy trên GPU; trên CPU chưa đo, là một giới hạn.

**Bằng chứng bấm được.** Mỗi câu trả lời kèm mốc thời gian, bấm vào là nghe đúng đoạn đó. Đây là cách đề tài làm cho câu trả lời kiểm được bằng tai, đúng tinh thần "trả lời có bằng chứng".

**Dẫn sang slide 18.** Slide 18 nói về báo cáo viết.
:::

Sang phần 4, ứng dụng và báo cáo. Ứng dụng web được thiết kế lại vào đầu tháng 12.

*Chỉ vào: ảnh lớn bên trái.*

Ảnh trái là màn hình chính: dòng thời gian có sóng âm, mỗi loại âm một làn, các làn gom và tô màu theo 5 họ âm. Bên dưới là mô tả, mỗi câu một dòng, và bảng sự kiện.

*Chỉ vào: ảnh bên phải.*

Ảnh phải là màn hình câu trả lời. Mỗi bằng chứng có mốc thời gian, bấm vào là nghe đúng đoạn đó. Kết quả gần nghĩa được để riêng.

*Chỉ vào: ba ô số.*

Ứng dụng dùng LBR ứng dụng, vì với người dùng, ít bỏ sót quan trọng hơn biên chặt. Chạy trên CPU, trung vị **3,89 giây** để tải lên và phân tích một bản ghi, và **0,22 giây** để trả lời một truy vấn.

**(có thể bỏ)** Nhóm cũng kiểm hệ đang chạy trong ứng dụng đúng là hệ đã đo: **691 / 692** sự kiện trùng khi chạy trên GPU.

> **Nếu thầy hỏi**
>
> **Trung vị 3,89 giây là trên bao nhiêu lần đo?** 10 lần; phân vị 95 là 11,96 giây.
>
> **Sao kiểm trên GPU mà ứng dụng chạy CPU?** Phép kiểm trùng được chạy trên GPU; mức trùng trên CPU chưa đo, nhóm ghi rõ là giới hạn.
>
> **Ứng dụng dùng công nghệ gì?** Giao diện React; dịch vụ API FastAPI; cơ sở dữ liệu PostgreSQL có pgvector; mô hình ngôn ngữ Qwen chạy bằng llama.cpp; đóng gói bằng Docker.

*(Sang slide 18)*

---

## Slide 18 · Báo cáo: dùng bản gọn làm bản chính (khoảng 1 phút) ⇄ *Phát*

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Báo cáo viết đã sửa những gì, và vì sao.

**Vì sao làm bản gọn.** Bản đầy đủ dài và dùng nhiều mã nội bộ. Bản gọn viết câu ngắn, mỗi khái niệm một tên, và được dùng làm bản chính.

**Vì sao viết lại luận điểm.** Luận điểm cũ xoay quanh F1. Sau khi có slide 11 và 13, nhóm thấy độ phủ mới là thứ nối SED với mô tả và truy hồi, nên viết lại cả báo cáo quanh ý đó.

**Vì sao bỏ chữ "lần đầu".** Khi tra lại tài liệu, nhóm thấy đã có công trình gần với một số đóng góp: có bộ đo cho mô tả âm thanh, có công trình đo chuyển giao giữa các bộ dữ liệu, có hệ hỏi đáp âm thanh lưu sự kiện trong cơ sở dữ liệu. Nói "lần đầu" mà hội đồng biết các công trình đó thì mất uy tín, nên nhóm nói là "áp dụng và mở rộng".

**Vì sao nhắc QCVN 26:2025.** Để trả lời câu "đề tài dùng vào việc gì ở Việt Nam". Quy chuẩn quản lý tiếng ồn theo loại nguồn, khung giờ và thời gian phát ra, đúng ba điều hệ thống trả lời. Nhưng hệ không đo mức ồn bằng máy đo chuẩn, nên chỉ là công cụ sàng lọc: chọn khoảng thời gian đáng nghe lại hoặc đo lại, không phải bằng chứng vi phạm.

**Dẫn sang slide 19.** Phần cuối: tổng kết giữa kỳ so với hiện tại.
:::

*Chỉ vào: hình bên trái, rồi hai ô 134 và 14.*

Về báo cáo, nhóm làm **bản gọn** và dùng nó làm bản chính: **134 trang**, với **14 biểu đồ mới** vẽ từ kết quả đã khóa. Hình bên trái là Hình 1.1, tổng quan hệ thống, vẽ lại.

*Chỉ vào: bốn dòng bên phải.*

Bốn thay đổi chính:

- **Luận điểm** viết lại quanh độ phủ sự kiện (event coverage), như phần 3 vừa trình bày.
- **Thuật ngữ** được Việt hóa và thống nhất: mỗi khái niệm chỉ một tên.
- Sau khi tra lại tài liệu liên quan (related work), nhóm **bỏ mọi khẳng định "lần đầu"**; đóng góp 2 và 3 được trình bày là áp dụng và mở rộng kỹ thuật đã có.
- Nhóm nối đề tài với **QCVN 26:2025**, quy chuẩn kỹ thuật quốc gia về tiếng ồn, nhưng chỉ ở mức công cụ sàng lọc nguồn âm, không đo mức ồn.

> **Nếu thầy hỏi**
>
> **Đóng góp 2 và 3 là gì?** Đóng góp 2: bộ đo mức bám sát sự kiện của mô tả; gần với các chỉ số đã có như ECHO, TAC. Đóng góp 3: đo chuyển giao có kiểm soát trùng lặp giữa hai bộ dữ liệu; gần với công trình của Weck và Serra.
>
> **QCVN 26:2025 của cơ quan nào?** Bộ Nông nghiệp và Môi trường; thay QCVN 26:2010.
>
> **Phần minh bạch nằm ở đâu?** Sổ ghi 42 lượt đo SED trên tập kiểm tra; các hạn chế gộp ở Chương 7; khai báo dùng AI ở Phụ lục D.

*(Sang slide 19)*

---

## Slide 19 · Giữa kỳ → hiện tại (khoảng 1 phút 15 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Tổng kết: so giữa kỳ với hiện tại, và mức đạt bảy mục tiêu.

**Đọc bốn biểu đồ.** Mỗi biểu đồ lấy cấu hình hợp với điều nó đo (như slide 2): F1 dùng LBR chính; số hộp, nDCG@10 và câu có trả lời dùng LBR ứng dụng. Số hộp từ 295 lên 668 trên 740 âm thật cho thấy hệ hết "dè dặt".

**Đọc hàng bảy mục tiêu.**

- **Đạt:** làm xong và có số đo tốt.
- **Âm tính:** đã đo kỹ và kết luận DataSEC không giúp. Đây vẫn là một kết quả.
- **Một phần:** có tiến bộ nhưng chưa tới đích. SED mới khoảng một nửa mức người; truy hồi kết hợp chưa hơn chỉ ngữ nghĩa ở ba kho.
- **Có giới hạn:** chạy được nhưng có điều kiện (trên CPU, chưa thử với người dùng thật).

**Vì sao tự nói ra PSDS-2 giảm.** PSDS-2 nghiêng về "có tìm ra không", mà LBR chính không tìm thêm âm (slide 11), nên PSDS-2 giảm là hợp lý. Tự nói trước thì hội đồng thấy nhóm hiểu kết quả của mình, tốt hơn để hội đồng phát hiện.

**Dẫn sang slide 20.** Slide cuối: giới hạn, việc còn lại, và ba điểm xin ý kiến.
:::

Sang phần cuối, tổng kết.

*Chỉ vào: bốn biểu đồ, từ trái sang phải.*

Bốn biểu đồ so giữa kỳ với hiện tại, đều trên tập kiểm tra:

- F1 micro gần **gấp đôi**, từ **0,164 lên 0,297**, với LBR chính.
- Số hộp dự đoán, trên **740** âm thật, từ **295 lên 668**, với LBR ứng dụng.
- nDCG@10 của truy hồi kết hợp từ **0,415 lên 0,670**, và số câu có trả lời từ **65 lên 95** trên **97**, cũng với LBR ứng dụng.

*Chỉ vào: hàng bảy mục tiêu.*

Hàng dưới là mức đạt bảy mục tiêu.

- **Đạt**: dữ liệu; phân loại; mô tả.
- **Âm tính**: DataSEC, nghĩa là đã đo kỹ và kết luận nó không giúp SED.
- **Một phần**: SED mới đạt khoảng một nửa mức đồng thuận giữa hai lần gán nhãn; truy hồi kết hợp chưa hơn chỉ ngữ nghĩa ở ba kho.
- **Có giới hạn**: ứng dụng chạy được, nhưng trên CPU và chưa thử với người dùng thật.

*Chỉ vào: dòng đỏ cuối.*

Dòng cuối là hai điều nhóm phải nói thẳng: PSDS-2 giảm khi thêm LBR, từ **0,745** xuống **0,612**; và DataSEC không giúp SED.

> **Nếu thầy hỏi**
>
> **Phân loại đạt bao nhiêu?** Mô hình phân loại 22 lớp trên DataSEC đạt macro-F1 0,8466 trên tập kiểm tra.
>
> **Vì sao PSDS-2 giảm?** PSDS-2 gần với câu hỏi "có tìm ra không". LBR chính làm biên khớp hơn nhưng không tăng độ phủ, nên PSDS-1 (đòi biên khớp) tăng từ 0,3061 lên 0,3512, còn PSDS-2 giảm từ 0,7452 xuống 0,6116 trên cùng lưới ngưỡng.

*(Sang slide 20)*

---

## Slide 20 · Giới hạn · Việc còn lại · Xin ý kiến (khoảng 1 phút 30 giây)

::: {custom-style="Study Note"}
**Để hiểu slide này** (đọc khi học, không đọc khi trình bày)

**Slide nói gì.** Giới hạn, việc còn lại, và ba câu xin ý kiến thầy.

**Vì sao liệt kê giới hạn.** Hội đồng sẽ hỏi những điểm này. Mỗi giới hạn đều đã có ở các slide trước, nên khi bị hỏi chỉ cần chỉ lại slide:

- F1 theo đoạn và PSDS-2 giảm → slide 11, 19.
- Hệ cơ sở chưa chắc hơn hệ mốc → slide 6.
- Tập kiểm tra nhỏ nên khoảng tin cậy rộng → "Học trước" mục 3, 4.
- Chưa có bản ghi thu ở Việt Nam → slide 10, 18.
- Bộ phân tích câu hỏi chưa hoàn hảo → slide 15.

**Vì sao "không huấn luyện lại, không mở thêm tập kiểm tra".** Các số đã khóa và đã đo một lần. Đo thêm bây giờ sẽ làm giảm giá trị các số đó (xem "Học trước" mục 3).

**Ba câu xin ý kiến, và vì sao hỏi.**

1. Cách nêu hai cấu hình LBR: đây là chỗ dễ bị hiểu là "chọn số đẹp", nên cần thầy xác nhận cách trình bày.
2. Mức chi tiết của khai báo dùng AI: quy định của khoa chưa rõ, nên hỏi thầy.
3. Thời lượng và số slide: để chuẩn bị bộ slide hội đồng cho vừa.
:::

*Chỉ vào: cột "Giới hạn".*

Slide cuối có ba cột. Cột đầu là các giới hạn nhóm sẽ nói thẳng trước hội đồng:

- LBR làm F1 theo đoạn (segment-based F1) và PSDS-2 giảm, như đã trình bày.
- Hệ cơ sở hơn hệ mốc chưa chắc chắn, vì khoảng tin cậy chứa 0.
- Tập kiểm tra nhỏ, chỉ **139** bản ghi, nên khoảng tin cậy rộng.
- Chưa có bản ghi thu ở Việt Nam.
- Bộ phân tích câu hỏi (query parser) chỉ đúng hoàn toàn **0,855**.

*Chỉ vào: cột "Việc còn lại".*

Cột giữa là phần hồ sơ nhóm tự hoàn thiện: nhật ký tuần 5 đến 7 và tuần 9; nơi, ngày, chữ ký ở Lời cảm ơn; sửa khai báo dùng AI cho đúng thực tế. Nhóm sẽ không huấn luyện lại và không mở thêm tập kiểm tra.

*Chỉ vào: cột "Xin ý kiến thầy".*

Cuối cùng, nhóm em xin ý kiến thầy ba điểm ạ.

1. Trước hội đồng, nhóm định nêu LBR chính là kết quả chính, còn LBR ứng dụng là cấu hình cho ứng dụng. Thầy thấy cách nêu này đã ổn chưa ạ?
2. Phần khai báo dùng AI ở Phụ lục D nên chi tiết đến mức nào ạ?
3. Thời lượng trình bày và số slide cho buổi bảo vệ là bao nhiêu thì phù hợp ạ?

Em xin cảm ơn thầy đã lắng nghe.

> **Nếu thầy hỏi**
>
> **LBR đã kiểm trên bộ dữ liệu khác chưa?** Chưa. LBR mới học và đo trên DataSED; đây là một giới hạn.
>
> **"Đúng hoàn toàn 0,855" là gì?** Tỷ lệ câu hỏi mẫu mà bộ lọc sinh ra trùng khít bộ lọc chuẩn, sau khi chuẩn hóa thứ tự.

---

## Phụ: câu thầy có thể hỏi về cả đề tài

Ý trả lời ngắn, số lấy từ bản gọn. Không đọc nguyên văn.

**1. LBR học trên chính dữ liệu đó, có bị quá khớp hay rò nhãn không?**
LBR học bằng học chéo lồng nhau trên 564 bản ghi ngoài mẫu, nên không bản ghi nào được chấm bởi bộ học đã thấy nhãn của nó. Cấu hình được ghi trước rồi mới mở tập kiểm tra, và chỉ mở một lần. Hiệu trên tập kiểm tra (+0,1159) cùng hướng và cùng cỡ với hiệu ngoài mẫu (+0,0990).

**2. Độ phủ sự kiện tính thế nào?**
Một âm thật được tính là đã tìm ra khi các hộp cùng loại âm phủ ít nhất 10% thời lượng của nó. Độ phủ là tỷ lệ âm thật đạt điều kiện đó. Đây là phần "độ đầy đủ theo giao nhau" của PSDS (mục 2.2.3 bản gọn), không đòi biên khớp chặt.

**3. Vì sao PSDS-2 giảm khi thêm LBR?**
Trên cùng lưới ngưỡng log, LBR chính tăng PSDS-1 từ 0,3061 lên 0,3512, nhưng giảm PSDS-2 từ 0,7452 xuống 0,6116. Điều này khớp với việc LBR làm biên khớp hơn mà không tăng độ phủ. Mọi so sánh PSDS trong báo cáo dùng chung lưới ngưỡng log, vì với lưới ban đầu, PSDS-2 của LBR chính chỉ ra 0,2960 do nhiều hộp có điểm thấp hơn ngưỡng nhỏ nhất.

**4. DataSEC không giúp thì có nên bỏ không?**
Không có bằng chứng DataSEC giúp: với SED v2, hiệu C − B là −0,0029, khoảng tin cậy từ −0,0254 đến +0,0199; kết quả này không loại trừ một lợi ích nhỏ hơn +0,0199. Tiền huấn luyện nói chung vẫn giúp rõ: nhánh học từ đầu đạt 0,0360, nhánh tiền huấn luyện AudioSet đạt 0,0621. Hướng tiếp theo ở Chương 7 là huấn luyện chung nhãn mạnh của DataSED với nhãn yếu của DataSEC.

**5. Vì sao không thử thêm mô hình mạnh hơn?**
Nhóm đã thử bảy cách (slide 6), hiệu đều nằm trong khoảng −0,0290 đến +0,0002 so với hệ cơ sở. Chẩn đoán ở slide 8 cho thấy 53% số âm bị mất dù mô hình cho xác suất từ 0,9 trở lên, tức lỗi nằm ở bước ghép hộp. Ngoài ra, mỗi lần mở thêm tập kiểm tra làm giảm giá trị của các số đã khóa.

**6. Hệ cơ sở không hơn hệ mốc có ý nghĩa, sao vẫn chọn nó?**
Hệ được chọn theo luật ghi trước, trên 564 bản ghi ngoài mẫu: hệ cơ sở đạt 0,2342 ở đó. Trên tập kiểm tra, nó hơn hệ mốc +0,0164 nhưng khoảng tin cậy chứa 0, nên báo cáo không gọi là tốt hơn. Hệ cơ sở có sẵn dự đoán ngoài mẫu cho cả 564 bản ghi, là dữ liệu LBR cần để học.

**7. Nhãn mạnh và nhãn yếu khác nhau thế nào?**
Nhãn mạnh ghi rõ khoảng thời gian của từng sự kiện (DataSED). Nhãn yếu chỉ cho biết loại âm nào có mặt trong đoạn (DataSEC).

**8. Trùng lặp giữa DataSEC và DataSED xử lý thế nào?**
Nhóm dùng dấu vân âm thanh để tìm bản trùng giữa hai bộ, rồi nghe duyệt tay 35 cặp nghi ngờ; 11 clip DataSEC trùng với tập phát triển, tập kiểm tra của DataSED bị loại khỏi dữ liệu tiền huấn luyện.

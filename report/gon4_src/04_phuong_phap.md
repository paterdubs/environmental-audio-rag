# PHƯƠNG PHÁP

Hệ thống có ba chức năng, đúng như tên đề tài: phát hiện sự kiện, sinh mô tả và truy vấn. Tệp âm thanh thành sự kiện, sự kiện thành mô tả, rồi sự kiện và mô tả vào kho để trả lời câu hỏi. Chương đi theo đường đó: mục 4.1 cho bức tranh chung, mục 4.2 là mô hình phân loại trên DataSEC, mục 4.3 đến 4.5 là chức năng phát hiện (mô hình SED, ghép hộp sự kiện bằng cSEBB, và LBR do nhóm đề xuất), mục 4.6 là sinh mô tả, mục 4.7 là truy vấn bằng RAG, mục 4.8 là cách đánh giá. Các bước được đánh số theo từng chức năng (bảng dưới), ví dụ bước 1.9 là LBR. ⟪fig:overview⟫ gộp các bước phụ vào một hộp nên không ghi số.

## Luồng xử lý tổng thể

⟪tbl:functions⟫ tóm tắt đầu vào, đầu ra và các bước của từng chức năng. Phần ngoại tuyến (bước N1 đến N7) chạy một lần trên máy có GPU để học và khóa mọi tham số; ba chức năng chạy mỗi khi người dùng tải tệp lên hoặc đặt câu hỏi, và chỉ dùng tham số đã khóa. Nhờ vậy có thể đổi điểm vận hành (ngưỡng, cSEBB, LBR) mà không huấn luyện lại mô hình.

@@SPLITTABLE@@

@@CAP:tbl:functions|Ba chức năng của hệ thống@@

@@COLWIDTHS:19,37,22,22@@

| Chức năng | Đầu vào → đầu ra | Các bước | Mục |
|---|---|---|---|
| Ngoại tuyến | DataSEC, DataSED → trọng số mô hình, tham số cSEBB và LBR đã khóa | N1 đến N7 | Chương 3; mục 4.3 đến 4.5 |
| 1. Phát hiện sự kiện | tệp âm thanh → dòng thời gian sự kiện (lớp, lúc bắt đầu, lúc kết thúc, điểm) | 1.1 đến 1.10 | mục 4.3 đến 4.5 |
| 2. Sinh mô tả | dòng thời gian → mô tả tiếng Việt, tiếng Anh và tài liệu truy hồi có vector | 2.1 đến 2.5 | mục 4.6 |
| 3. Truy vấn (RAG) | câu hỏi → câu trả lời kèm bằng chứng (mã bản ghi, khoảng thời gian) | 3.1 đến 3.8 | mục 4.7 |

⟪fig:opchain⟫ là chuỗi phép tính của hệ đang phục vụ, kèm kích thước dữ liệu ở mỗi bước, chia ba khung theo ba chức năng như ⟪fig:overview⟫: từ cửa sổ âm thanh 160.000 mẫu, qua phổ log-mel và năm mô hình, đến ma trận xác suất $P$, các hộp sự kiện và dòng thời gian; rồi tài liệu $d$ (mô tả cùng danh sách sự kiện) và vectơ của nó; cuối cùng là truy hồi, bằng chứng và câu trả lời. Như ở ⟪fig:overview⟫, hộp vàng nhạt là bước có tham số học được hoặc đã chọn rồi khóa, hộp xám là phép tính cố định, chấm tròn đặc là chỗ rẽ nhánh.

![](report/gon4_figures/o02v4_operation_chain.png){width=15.5cm}

@@CAP:fig:opchain|Chuỗi phép tính của hệ đang phục vụ@@

@@NOTE:Nguồn: thông số đọc từ mã, cấu hình và manifest của hệ đang phục vụ (hệ cơ sở cộng LBR ứng dụng). k: mô hình thứ k trong tổ hợp; T: số khung 10 ms của bản ghi; ε: dung sai thời gian của điều kiện.@@

Báo cáo dùng bốn tên cho các hệ SED chính (⟪tbl:systems⟫); mã nội bộ tương ứng ở Phụ lục B.

@@SPLITTABLE@@

@@CAP:tbl:systems|Bốn hệ SED chính@@

@@COLWIDTHS:22,78@@

| Tên | Là gì |
|---|---|
| Hệ mốc | Tổ hợp 3 mô hình Frame-MobileNet, ghép sự kiện bằng cSEBB; khóa ở vòng chọn trước, giữ làm mốc so sánh |
| Hệ cơ sở | Tổ hợp 5 mô hình Frame-MobileNet (mỗi phần dữ liệu một mô hình), suy luận cửa sổ chồng nhau, cSEBB; hệ SED cuối cùng trước LBR |
| LBR chính | Hệ cơ sở cộng LBR, cấu hình cho F1 theo sự kiện cao nhất; kết quả chính của báo cáo |
| LBR ứng dụng | Hệ cơ sở cộng LBR, cấu hình ưu tiên độ phủ sự kiện (ít bỏ sót); dùng trong ứng dụng minh họa |


## Mô hình phân loại trên DataSEC

Mô hình phân loại vừa là bước giữa của nhánh C trong Câu hỏi nghiên cứu 1, vừa đáp ứng mục tiêu (2). Nó gồm bộ mã hóa CNN14 khởi tạo từ trọng số AudioSet [@kong2020panns] và hai đầu ra: 22 lớp cấp trên và 28 lớp con. Hàm mất mát có thêm một số hạng phạt việc đoán lớp con không thuộc lớp cấp trên đã đoán; hệ số của số hạng này (0,5) được chọn trên tập phát triển theo luật đặt trước. Vì `voices` và `music` chiếm 57,5% dữ liệu, huấn luyện dùng lấy mẫu cân bằng lớp.

## Chức năng phát hiện: mô hình SED

Mô hình SED dự đoán xác suất của 21 lớp tại từng khung trên cửa sổ 10 s, học bằng entropy chéo nhị phân (*binary cross-entropy*) có trọng số cho khung có sự kiện. Mô hình được làm lại qua ba thế hệ; mỗi thế hệ sửa một nguyên nhân lỗi đã đo được ở thế hệ trước.

- **SED v1** phục vụ Câu hỏi nghiên cứu 1 với ba nhánh dùng cùng tập chia, cùng số vòng huấn luyện (*epoch*) và cùng cách cắt cửa sổ. Nhánh A là mạng CRNN nhỏ học từ đầu; nhánh B và C dùng CNN14, B khởi tạo từ AudioSet, C từ bộ mã hóa của mô hình phân loại DataSEC. Bản CNN14 này nén trục thời gian 64 lần (khoảng 0,64 s mỗi quyết định), tự nó chặn F1 theo sự kiện ở 0,6294.
- **SED v2** sửa đúng nguyên nhân đó: chỉ nén thời gian 8 lần (80 ms mỗi khung), thêm BiGRU hai lớp, huấn luyện 30 vòng, tăng cường dữ liệu bằng cắt cửa sổ ngẫu nhiên, mixup và FilterAugment.
- **Thế hệ thứ ba** dùng bộ mã hóa tiền huấn luyện theo khung 40 ms [@schmid2025effective]: BEATs [@chen2022beats] đóng băng, và Frame-MobileNet [@morocutti2025tradeoffs] khoảng 3 triệu tham số, huấn luyện tiếp toàn bộ. Frame-MobileNet nhận sóng âm 16 kHz, tự tính phổ log-mel bên trong, và là bộ mã hóa của hệ mốc và hệ cơ sở.

### Các bước suy luận

Khi người dùng tải một tệp lên, bảy bước đầu của chức năng phát hiện (các bước 1.1 đến 1.7) cho ra ma trận xác suất $P$ của cả bản ghi:

- 1.1, kiểm tệp: nhận bốn định dạng (Chương 5), không quá 50 MB và 600 s; tính mã băm SHA-256, tệp đã có thì trả lại bản ghi cũ.
- 1.2, chuẩn hóa: đổi về đơn kênh 16 kHz, 16 bit như lúc huấn luyện.
- 1.3, cắt cửa sổ: cửa sổ 10 s (160.000 mẫu), trượt mỗi bước 5 s.
- 1.4, phổ log-mel: cửa sổ phân tích 25 ms, bước 10 ms, 128 dải mel, cho $X \in \mathbb{R}^{128 \times 1000}$.
- 1.5, mô hình: mỗi mô hình $f_k$ ($k = 1, \dots, 5$) cho chuỗi đặc trưng $H_k \in \mathbb{R}^{250 \times 960}$ (250 bước 40 ms); lớp tuyến tính và hàm sigmoid $\sigma$ cho 21 xác suất ở mỗi bước, mỗi bước lặp bốn lần để có 1.000 khung 10 ms.
- 1.6, trung bình tổ hợp: $P_w = \frac{1}{5}\sum_{k=1}^{5} \sigma(W_k H_k + b_k)$ cho cửa sổ $w$.
- 1.7, ghép cửa sổ: xác suất ở khung $t$ là trung bình có trọng số tam giác của các cửa sổ phủ khung đó, theo vị trí $\tau$ của khung trong cửa sổ:

$$P(t) = \frac{\sum_{w \ni t} \omega(\tau_w(t))\, P_w(\tau_w(t))}{\sum_{w \ni t} \omega(\tau_w(t))}, \qquad \omega(\tau) = \rho + (1-\rho)\left(1 - \left|\frac{2\tau}{N-1} - 1\right|\right)$$

⟪eqno:triangle⟫

Trong ⟪eq:triangle⟫, $N$ = 1.000 là số khung của một cửa sổ và $\rho$ = 0,3 là trọng số ở mép. Khung gần giữa cửa sổ, nơi mô hình thấy đủ ngữ cảnh hai phía, được tin hơn khung gần mép. Kết quả là $P \in [0,1]^{T \times 21}$, với $T$ là số khung 10 ms của bản ghi.

### Huấn luyện Frame-MobileNet

Mỗi mô hình khởi tạo từ trọng số tiền huấn luyện trên AudioSet, rồi học tiếp toàn bộ trên DataSED: 30 vòng, hệ số học $3 \cdot 10^{-4}$, giảm theo hàm cosin, cắt cửa sổ ngẫu nhiên và mixup với xác suất 0,5; trọng số cho khung có sự kiện bị chặn ở 10. Hệ cơ sở gồm năm mô hình, mỗi mô hình học trên bốn trong năm phần của 564 bản ghi có nhãn thuộc tập huấn luyện và tập phát triển. Nhờ vậy mỗi bản ghi trong 564 bản ghi có một dự đoán ngoài mẫu, từ mô hình chưa học nó (bước N3 và N4); các dự đoán này dùng để chọn tham số cSEBB và học LBR. Huấn luyện SED không cho kết quả giống hệt nhau giữa các lần chạy, kể cả cùng hạt giống ngẫu nhiên (*seed*), nên mỗi cấu hình được huấn luyện nhiều lần và lấy trung bình xác suất (tổ hợp mô hình, *ensemble*).

### Vì sao chọn Frame-MobileNet

Frame-MobileNet không được chọn trước. Nhóm thử bốn họ bộ mã hóa (CRNN nhỏ, CNN14, BEATs, Frame-MobileNet) qua hai vòng chọn có luật ghi trước: ứng viên có F1 theo sự kiện micro cao nhất được chọn, và tập kiểm tra không được dùng để chọn. Vòng thứ nhất so 11 ứng viên bằng kiểm chứng chéo 5 phần trên 134 bản ghi có nhãn của tập phát triển (⟪tbl:encoders⟫; kết quả kiểm tra ở ⟪tbl:s13⟫, Phụ lục B). Tổ hợp 3 mô hình Frame-MobileNet đứng đầu và được khóa thành hệ mốc; CRNN nhỏ không vào vòng này vì đã thua rõ ngay từ SED v1.

@@SPLITTABLE@@

@@CAP:tbl:encoders|Vòng chọn thứ nhất: các bộ mã hóa đã thử@@

@@COLWIDTHS:24,23,35,18@@

| Bộ mã hóa | Số tham số | Ứng viên | F1 micro |
|---|---|---|---|
| CNN14, SED v1 | 75,5 triệu | Nhánh C, tổ hợp 4 mô hình | 0,1620 |
| CNN14, SED v2 | 75,5 triệu, thêm BiGRU | Nhánh B, 1 mô hình | 0,2031 |
| | | Nhánh B, tổ hợp 3 mô hình | 0,2212 |
| | | Nhánh C, tổ hợp 3 mô hình | 0,2285 |
| | | Nhánh B và C, tổ hợp 6 mô hình | 0,2237 |
| BEATs đóng băng | 90,4 triệu (không học), thêm BiGRU | Tổ hợp 3 mô hình | 0,2286 |
| | | BEATs cùng CNN14 v2, 6 mô hình | 0,2070 |
| Frame-MobileNet | 3,0 triệu | Tổ hợp 3 mô hình (hệ mốc) | 0,2383 |
| | | Frame-MobileNet cùng CNN14 v2, 6 mô hình | 0,2354 |
| | | Hàm mất mát focal, 3 mô hình | 0,2268 |
| | | Focal cùng hệ mốc | 0,2319 |

@@NOTE:Nguồn: s13_ranking_annotated_20260928.json; F1 micro kiểm chứng chéo 5 phần (chia theo nhóm rò rỉ) trên 134 bản ghi có nhãn của tập phát triển. Số tham số đọc từ bản lưu trọng số (CNN14: phần tích chập nạp từ AudioSet). Mỗi ứng viên dùng điểm của cách ghép tốt hơn giữa ngưỡng chung và cSEBB.@@

Hệ mốc chỉ hơn ứng viên thứ hai 0,0029, nhỏ hơn độ lệch chuẩn giữa các phần (0,0562), nên vòng này không chứng minh Frame-MobileNet tốt hơn mọi ứng viên. Trên tập kiểm tra, tổ hợp BEATs đóng băng còn có F1 micro cao hơn hệ mốc (0,1817 so với 0,1643, khoảng tin cậy chồng nhau); nhóm không chọn lại vì như vậy là chọn trên tập kiểm tra.

Vì 134 bản ghi quá nhiễu, vòng thứ hai chọn theo hai tầng: sàng lọc trên tập phát triển (so với lần huấn luyện Frame-MobileNet tốt nhất, 0,2330), rồi huấn luyện lại ứng viên qua sàng lọc trên đủ 5 phần và so với hệ cơ sở trên dự đoán ngoài mẫu của 564 bản ghi. Ứng viên chỉ thay hệ cơ sở khi khoảng tin cậy của hiệu nằm hẳn trên 0 (⟪tbl:screen⟫).

@@SPLITTABLE@@

@@CAP:tbl:screen|Vòng chọn thứ hai: các phương án thay bộ mã hóa@@

@@COLWIDTHS:34,20,18,28@@

| Ứng viên | Sàng lọc (mốc 0,2330) | Ngoài mẫu, F1 micro | Hiệu so với hệ cơ sở [KTC 95%] |
|---|---|---|---|
| Hệ cơ sở: Frame-MobileNet, 5 mô hình | | 0,2342 | |
| Frame-MobileNet cùng transformer | 0,2559 | 0,2136 | −0,0206 [−0,0453; +0,0062] |
| Như trên, trọng số tiền huấn luyện có chưng cất tri thức | 0,2779 | 0,2076 | −0,0267 [−0,0522; −0,0004] |
| Tổ hợp hệ cơ sở và bản transformer có chưng cất | ghi trước, không sàng lọc | 0,2305 | −0,0037 [−0,0293; +0,0248] |
| BEATs huấn luyện tiếp toàn bộ | 0,2509 | 0,2052 | −0,0290 [−0,0546; +0,0001] |
| Tổ hợp hệ cơ sở và BEATs | ghi trước, không sàng lọc | 0,2303 | −0,0039 [−0,0310; +0,0243] |
| Frame-MobileNet cùng BiGRU | 0,2318 | dừng ở sàng lọc | |
| Frame-MobileNet, thêm đầu ra học biên | 0,2188 | dừng ở sàng lọc | |

@@NOTE:Nguồn: oof_selection_20261009.json, oof_selection_20261014.json (564 bản ghi, 5 phần, bootstrap 1.000 lần) và tệp chọn của các lần sàng lọc. Transformer và BiGRU là hai phần nối tiếp đã tiền huấn luyện của EfficientSED [@morocutti2025tradeoffs]; hai tổ hợp liên họ được ghi trước nên đi thẳng vào so ngoài mẫu.@@

Ba ứng viên qua sàng lọc đều đảo chiều khi đo trên 564 bản ghi; bốn hướng thử thêm không thay bộ mã hóa cũng không vượt hệ cơ sở (⟪fig:oofcands⟫, Chương 6). Tóm lại, nhóm giữ Frame-MobileNet vì nó đứng đầu theo luật ở cả hai vòng, không phương án nào vượt nó với khoảng tin cậy trên 0, nó nhỏ (3,0 triệu tham số so với 75,5 triệu của CNN14 và 90,4 triệu của BEATs, nên chạy được trên CPU), và cho đầu ra mỗi 40 ms. Nhóm không khẳng định nó tốt hơn mọi bộ mã hóa khác, vì chênh lệch ở vòng thứ nhất nằm trong nhiễu.

## Từ xác suất đến sự kiện: cSEBB

Bước ghép cơ bản (mục 2.3) dùng một ngưỡng chung cho mọi lớp, vì ngưỡng riêng từng lớp bị quá khớp tập phát triển (Chương 6). Hệ mốc và hệ cơ sở thay bước này bằng cSEBB (bước 1.8), do nhóm tự cài đặt theo bài báo [@ebbers2024sound]: chỗ xác suất tăng mạnh nhất mở sự kiện, chỗ giảm mạnh nhất đóng sự kiện, còn ngưỡng chỉ quyết định giữ hay bỏ.

Với xác suất $p_c(t)$ của lớp $c$, bộ lọc bậc dài $\tau$ tính hiệu giữa trung bình nửa sau và nửa trước tại mỗi ranh giới khung:

$$\delta_c(t) = \frac{1}{h}\sum_{i=0}^{h-1} p_c(t+i) \;-\; \frac{1}{h}\sum_{i=1}^{h} p_c(t-i), \qquad h = \tfrac{\tau}{2} \cdot 100$$

⟪eqno:sebb⟫

Cực đại dương của $\delta_c$ mở một hộp, cực tiểu âm kế tiếp đóng hộp. Hai hộp liền nhau được gộp nếu chỗ thấp nhất giữa chúng cách đỉnh của cả hai hộp dưới một ngưỡng. Điểm của hộp là xác suất trung bình trong hộp. Hệ cơ sở dùng $\tau$ = 0,32 s, ngưỡng gộp 0,3 và giữ hộp có điểm từ 0,9 trở lên; ba giá trị này được chọn trên dự đoán ngoài mẫu của 564 bản ghi (bước N5).

## Tinh chỉnh biên và chấm lại hộp sự kiện (LBR)

LBR (Learned Boundary Refinement, tinh chỉnh biên học được) là bước 1.9, nằm sau cSEBB. Đây là phần nhóm đề xuất, và là thay đổi duy nhất vượt hệ cơ sở có ý nghĩa thống kê (Chương 6). LBR không đổi mô hình SED: nó nhận ma trận xác suất $P$ và các hộp cSEBB, rồi học từ dự đoán ngoài mẫu cách dời biên của từng hộp và cách chấm lại xem hộp có đúng không.

### Động cơ: lỗi nằm ở biên hộp

Trên dự đoán ngoài mẫu, hệ cơ sở chỉ khớp đúng 592 trong 3.294 sự kiện tham chiếu (⟪fig:fnbreakdown⟫). Trong 2.702 sự kiện bị bỏ sót, 1.477 không có hộp cùng lớp nào chồng lên, nhưng 789 trong số đó (53%) có xác suất lớn nhất từ 0,9 trở lên: mô hình đã nghe thấy, chỉ là hộp bị loại. Thêm 872 sự kiện có hộp nhưng lệch biên, phần lớn ở biên đầu (656). Chỗ hỏng chủ yếu nằm ở biên hộp, không phải ở việc nhận ra âm thanh.

![](report/gon_figures/r05_fn_breakdown.png){width=15cm}

@@CAP:fig:fnbreakdown|Phân loại sự kiện bị hệ cơ sở bỏ sót@@

@@NOTE:Nguồn: lbr_diagnosis_20261109.json (dự đoán ngoài mẫu trên 564 bản ghi của tập huấn luyện và tập phát triển; không dùng tập kiểm tra). Biểu đồ phải: xác suất lớn nhất của mô hình trong các sự kiện không có hộp cùng lớp.@@

Độ lệch biên đầu lại có hướng và khác nhau theo lớp (⟪fig:onsetbias⟫): lớp ngắn như `glass_breaking` hay `horn` nằm trong dung sai, còn lớp kéo dài như `train` và `jet_aircrafts` bị đoán sớm, trung vị khoảng −1,5 s. Nếu biết trước biên đúng, sửa biên trong phạm vi ±1 s đã nâng F1 micro ngoài mẫu từ 0,2342 lên 0,4641. Đó là trần lý thuyết, nhưng cho thấy độ lệch có hệ thống này có thể học để sửa mà không huấn luyện lại mô hình. Đó là ý tưởng của LBR.

![](report/gon_figures/c11_onset_bias.png){width=15.5cm}

@@CAP:fig:onsetbias|Độ lệch lúc bắt đầu theo lớp của hệ cơ sở@@

@@NOTE:Nguồn: lbr_diagnosis_20261109.json; trung vị trên các sự kiện khớp 1–1 cùng lớp, dự đoán ngoài mẫu; cột đỏ là lớp lệch ra ngoài dung sai 0,2 s.@@

### Hai bộ học

LBR gồm hai bộ học, đều là cây tăng cường gradient (mục 2.7), học trên dự đoán ngoài mẫu (⟪fig:lbr⟫). Bộ tinh chỉnh dự đoán độ dời của lúc bắt đầu và lúc kết thúc cho từng hộp. Bộ chấm lại nhận đặc trưng của hộp cùng độ dời vừa dự đoán, rồi ước lượng xác suất hộp đó đúng; hộp được giữ nếu điểm vượt ngưỡng.

@@DIAGRAM:lbr@@

@@CAP:fig:lbr|Hai bộ học của LBR@@

@@NOTE:Nguồn: mã bước LBR trong ml/postprocessing.@@

Đầu vào là các hộp cSEBB có điểm từ 0,5 trở lên, mỗi hộp $b = (c, s, e, p)$ gồm lớp, lúc bắt đầu, lúc kết thúc và điểm. Ngưỡng 0,5 thấp hơn 0,9 của hệ cơ sở, để LBR xét lại cả những hộp hệ cơ sở đã bỏ. Sau khi dời, hộp cùng lớp chồng hoặc chạm nhau được gộp làm một, và biên được kẹp trong độ dài bản ghi.

### Đặc trưng của mỗi biên

Mỗi hộp có hai vector đặc trưng 147 chiều, một cho biên đầu ($t_b = s$) và một cho biên cuối ($t_b = e$). Phần lớn là xác suất của chính lớp $c$ đọc quanh biên, trong cửa sổ ±4 s với bước $\Delta t$ = 0,08 s:

$$x_b = \big[\,m,\; \mathrm{onehot}(c),\; u_b,\; v_b\,\big], \qquad u_b = \big(p_c(t_b + j\Delta t)\big)_{j=-50}^{50}$$

⟪eqno:lbrfeat⟫

Trong ⟪eq:lbrfeat⟫, $m$ là thông tin hộp, $u_b$ là 101 giá trị xác suất của lớp $c$ quanh biên, và $v_b$ là xác suất lớn nhất của các lớp khác, cho biết lúc đó có âm khác át đi hay không (⟪tbl:lbrfeatures⟫). Điểm nằm ngoài bản ghi được ghi −1.

@@CAP:tbl:lbrfeatures|Đặc trưng của một biên trong LBR@@

@@COLWIDTHS:38,12,50@@

| Nhóm đặc trưng | Số chiều | Ý nghĩa |
|---|---|---|
| Thông tin hộp | 4 | Điểm cSEBB, độ dài hộp, lúc bắt đầu, khoảng từ lúc kết thúc đến cuối bản ghi |
| Lớp của hộp | 21 | Vector một-nóng (*one-hot*) của lớp; cho phép học độ lệch riêng từng lớp |
| Đường xác suất của lớp | 101 | $p_c$ tại $t_b - 4$ s đến $t_b + 4$ s, mỗi 0,08 s |
| Lớp khác lớn nhất | 21 | Giá trị lớn nhất của 20 lớp còn lại, lấy mỗi 0,4 s trong cùng cửa sổ |

@@NOTE:Nguồn: hàm feature_matrices trong ml/postprocessing/boundary_refine.py; cửa sổ, bước và ngưỡng hộp đọc từ LbrConfig.@@

⟪fig:lbrexample⟫ là một hộp thật thuộc tập phát triển: cSEBB đặt biên đầu của hộp `workshop` sớm hơn nhãn 0,92 s, dù đường xác suất chỉ tăng vọt ngay trước biên đúng. Bộ tinh chỉnh dời biên đầu thêm 0,81 s; sai số còn −0,11 s ở biên đầu và 0,04 s ở biên cuối, nên hộp thành khớp đúng.

![](report/gon3_figures/n10_lbr_example.png){width=15.5cm}

@@CAP:fig:lbrexample|Một hộp thật trước và sau LBR@@

@@NOTE:Nguồn: dự đoán ngoài mẫu của hệ cơ sở và sự kiện của LBR chính trên bản ghi S-0446 (tập phát triển); n10_lbr_example.json. Hình vẽ đường xác suất quanh hai biên, biên của cSEBB, biên theo nhãn và biên sau LBR. Ví dụ do nhóm chọn để minh họa, không đại diện cho mọi hộp.@@

### Đích học và mô hình

Đích của bộ tinh chỉnh là độ dời có dấu từ biên của hộp tới biên gần nhất của một sự kiện tham chiếu cùng lớp có chồng lên hộp:

$$\Delta_{\mathrm{on}} = s^{*} - s, \qquad \Delta_{\mathrm{off}} = e^{*} - e$$

⟪eqno:lbrtarget⟫

Hộp không chồng lên sự kiện cùng lớp nào, hoặc có $|\Delta| > 4$ s, không dùng để học. Mỗi biên có một mô hình hồi quy riêng, $\hat{\Delta}_{\mathrm{on}} = g_{\mathrm{on}}(x_s)$ và $\hat{\Delta}_{\mathrm{off}} = g_{\mathrm{off}}(x_e)$, dùng sai số tuyệt đối để ít bị kéo bởi vài hộp lệch rất xa. Biên mới là:

$$s' = \max\big(0,\; s + \hat{\Delta}_{\mathrm{on}}\big), \qquad e' = \max\big(e + \hat{\Delta}_{\mathrm{off}},\; s' + 0{,}04\big)$$

⟪eqno:lbrapply⟫

Giới hạn 0,04 s ở ⟪eq:lbrapply⟫ giữ cho hộp không bị đảo ngược. Bộ chấm lại là mô hình phân loại nhị phân $h$, nhận vector 271 chiều (đặc trưng biên đầu, đường xác suất quanh biên cuối và hai độ dời) và cho điểm mới $q \in [0,1]$. Nhãn để học $h$ là hộp đã dời có đúng không: ở LBR chính, "đúng" theo tiêu chí khớp của F1 theo sự kiện (mục 2.2.2); ở LBR ứng dụng, "đúng" khi hộp chồng lên một sự kiện cùng lớp ít nhất 10% thời lượng. Ba mô hình dùng chung siêu tham số cố định, ghi trước khi chạy: 300 cây, hệ số học 0,05, tối đa 31 lá mỗi cây, ít nhất 20 mẫu mỗi lá.

### Học chéo lồng nhau

Nếu học LBR rồi đo trên cùng dự đoán, nhãn sẽ lọt vào bước đo và kết quả bị thổi phồng. Vì vậy nhóm dùng học chéo lồng nhau với 5 phần, giống các phần của hệ cơ sở (⟪fig:lbrnested⟫), theo quy tắc: nhãn của phần $k$ không được dùng ở bất kỳ bước nào áp lên phần $k$.

@@DIAGRAM:lbrnested@@

@@CAP:fig:lbrnested|Học chéo lồng nhau của LBR@@

@@NOTE:Nguồn: hàm fit_lbr và crossfit_lbr trong ml/postprocessing/lbr_crossfit.py. Vòng ngoài để đánh giá; vòng trong để tạo độ dời, nhãn bộ chấm lại và ngưỡng.@@

Với mỗi phần $k$ của vòng ngoài, LBR chỉ học trên bốn phần còn lại:

1. Trong bốn phần đó, mỗi phần $j$ nhận độ dời từ một bộ tinh chỉnh học trên ba phần kia (vòng trong), nên không hộp nào nhận độ dời từ mô hình đã thấy nhãn của nó.
2. Các hộp được dời theo độ dời vòng trong, rồi gán nhãn đúng hoặc sai cho bộ chấm lại; điểm của bộ chấm lại cũng tính theo vòng trong.
3. Ngưỡng $t$ của điểm được chọn trên bốn phần, trong lưới 26 giá trị từ 0,005 đến 0,85: cho F1 theo sự kiện micro cao nhất với LBR chính; cho độ phủ sự kiện cao nhất, với độ chính xác theo giao nhau không dưới 0,6, với LBR ứng dụng.
4. Học lại hai bộ học trên cả bốn phần, áp lên phần $k$ với ngưỡng $t$.

Lặp lại cho $k = 1, \dots, 5$ cho ra dự đoán ngoài mẫu của LBR trên đủ 564 bản ghi, so được trực tiếp với hệ cơ sở. Ngưỡng chọn của LBR chính nằm trong khoảng 0,005 đến 0,03, vì bộ chấm lại cho điểm rất lệch về hai phía. Mô hình dùng trong ứng dụng (bước N6) học trên cả năm phần, ghi mã băm SHA-256 vào manifest; khi nạp, hệ thống từ chối tệp có mã băm khác.

### Ba cấu hình và đóng góp của từng thành phần

Nhóm so các cấu hình theo luật ghi trước (⟪tbl:lbrablation⟫). Riêng việc dời biên (LBR bản 1, giữ hộp theo điểm cSEBB) tăng F1 micro ngoài mẫu 0,0701; thêm bộ chấm lại (LBR chính) đưa mức tăng lên 0,0990; cả hai có khoảng tin cậy nằm hẳn trên 0, nên LBR chính được chọn. Áp LBR học trên hệ cơ sở lên một tổ hợp 3 lần huấn luyện khác, mức tăng vẫn giữ (dòng cuối), tức LBR không chỉ khớp với một mô hình cụ thể.

@@CAP:tbl:lbrablation|Đóng góp của từng thành phần LBR@@

@@COLWIDTHS:36,14,14,36@@

| Cấu hình | F1 micro | F1 macro | Hiệu micro [KTC 95%] |
|---|---|---|---|
| Hệ cơ sở (cSEBB, ngưỡng 0,9) | 0,2342 | 0,1797 | |
| LBR bản 1: chỉ tinh chỉnh biên | 0,3043 | 0,2343 | +0,0701 [+0,0496; +0,0896] |
| LBR chính: tinh chỉnh biên và chấm lại | 0,3332 | 0,2454 | +0,0990 [+0,0761; +0,1200] |
| LBR chính áp lên tổ hợp 3 lần huấn luyện | 0,3505 | 0,2622 | +0,1160 [+0,0933; +0,1373] |

@@NOTE:Nguồn: oof_selection_20261109_LBR.json; dự đoán ngoài mẫu trên 564 bản ghi. Hiệu của dòng cuối so với chính tổ hợp đó trước LBR (F1 micro 0,2344). Thiết kế LBR được thăm dò trên chính các dự đoán này, nên con số chính của LBR là kết quả trên tập kiểm tra ở Chương 6.@@

LBR ứng dụng dùng cùng bộ tinh chỉnh, nhưng bộ chấm lại học theo tiêu chí giao nhau và ngưỡng chọn cho độ phủ sự kiện cao nhất, tức ưu tiên không bỏ sót. Cấu hình này được đề ra sau khi xem kết quả ngoài mẫu, nên không dùng làm số chính; nó được khóa trước khi đo trên tập kiểm tra và dùng trong ứng dụng.

LBR có cái giá: trên dự đoán ngoài mẫu, LBR chính làm giảm F1 theo đoạn (0,7007 xuống 0,5684) và độ phủ sự kiện (0,5495 xuống 0,4866), vì bộ chấm lại bỏ cả những hộp đúng lớp nhưng biên chưa đủ khớp.

## Chức năng sinh mô tả

Bộ sinh mô tả chỉ nhận danh sách sự kiện, không nhận âm thanh hay thông tin bối cảnh. Mỗi mô tả phải thỏa ba ràng buộc, đều có kiểm thử tự động: (G1) mọi nguồn âm được nhắc đều thuộc danh sách sự kiện; (G2) mỗi lần nhắc gắn với một sự kiện làm bằng chứng; (G3) không có từ về nguyên nhân, ý định, bối cảnh hay mức nguy hiểm, như *emergency*, *crime*, *intruder*. Danh sách rỗng được mô tả là "không phát hiện sự kiện thuộc các lớp mục tiêu", không phải "bản ghi im lặng". ⟪fig:captionflow⟫ là năm bước trong ứng dụng (2.1 đến 2.5), cùng nhánh thí nghiệm của Câu hỏi nghiên cứu 2.

@@DIAGRAM:captionflow@@

@@CAP:fig:captionflow|Các bước sinh mô tả@@

@@NOTE:Nguồn: ml/captioning (timeline.py, grouped.py, lexicon.py), ml/retrieval/document_builder.py, ml/configs/serving_caption.yaml. Hình gồm các bước trong ứng dụng và nhánh thí nghiệm của Câu hỏi nghiên cứu 2.@@

### Chuẩn hóa dòng thời gian và từ điển

Bước 2.1 kiểm từng sự kiện (lớp thuộc hệ lớp, $0 \le s < e \le D$, điểm trong $[0, 1]$); sự kiện sai làm bước này dừng với lỗi, để đầu ra SED hỏng không thành một mô tả trông như hợp lệ. Sự kiện được sắp theo thời gian; bước này không gộp sự kiện và không suy thêm nhãn.

Mỗi lớp có một cụm từ chuẩn trong từ điển tiếng Anh và tiếng Việt, ví dụ `birds` là "tiếng chim". Hai lớp gộp được viết đúng mức nhãn cho phép, ví dụ `thunder_fireworks_gunshot` là "âm thanh dạng xung giống tiếng sấm, pháo hoa hoặc tiếng súng". Từ điển tiếng Anh còn có cụm từ đồng nghĩa (318 mẫu khớp) để bộ chấm nhận ra lớp trong câu do mô hình ngôn ngữ viết. Danh sách từ cấm của G3 có 23 từ tiếng Anh và một danh sách tiếng Việt tương ứng ("khẩn cấp", "tội phạm", "nguy hiểm"…), so khớp giữ nguyên dấu để "tới phạm vi" không bị nhận nhầm thành "tội phạm".

### Sinh mô tả theo mẫu, gộp theo lớp

Bước 2.2 sinh mô tả bằng mẫu câu cố định. Mẫu của Câu hỏi nghiên cứu 2 viết một câu cho mỗi sự kiện, ví dụ "Có thể nghe thấy tiếng chim từ 0,0 đến 5,2 giây.". Với danh sách dày của LBR ứng dụng, cách này cho câu rất dài, nên ứng dụng gộp theo lớp: mỗi lớp một mệnh đề gồm cụm từ của lớp, số lần xuất hiện, lúc bắt đầu sớm nhất và lúc kết thúc muộn nhất, ví dụ "Phát hiện: tiếng chim, 2 lần, 0,0–20,0 giây.". Nếu điểm cao nhất của lớp dưới ngưỡng $\theta$ = 0,4756 (phân vị 33,3% điểm sự kiện của LBR ứng dụng trên tập phát triển), nhãn đổi thành "Có thể có (độ tin cậy thấp)". Mỗi mệnh đề ghi lại mã của sự kiện đầu tiên thuộc lớp đó làm bằng chứng. Mô tả tiếng Anh và tiếng Việt được sinh song song.

### Kiểm G1–G3 và dựng tài liệu truy hồi

Ở bước 2.3, mô tả có từ cấm làm việc phân tích dừng với lỗi thay vì được lưu. G1 và G2 đúng theo cấu tạo, vì mỗi mệnh đề sinh từ đúng một lớp có trong danh sách và mang mã sự kiện bằng chứng. Bước 2.4 ghép tài liệu truy hồi $d$ của bản ghi: hai mô tả, bản tóm tắt sự kiện (mỗi sự kiện một dòng "lớp, lúc bắt đầu–lúc kết thúc, điểm") và một dòng tổng (độ dài, số sự kiện, danh sách lớp). Bước 2.5 nhúng $d$ bằng BGE-M3 thành vector 1024 chiều [@chen2024m3], rồi ghi tất cả vào năm bảng trong một giao dịch: lỗi ở bất kỳ bảng nào làm cả lần ghi bị hoàn tác.

### Bốn cách sinh của Câu hỏi nghiên cứu 2

Câu hỏi nghiên cứu 2 so bốn cách sinh trên cùng một danh sách sự kiện, cho cả bốn hệ SED:

- theo mẫu: câu cố định điền từ danh sách sự kiện, dùng để kiểm tra bộ đo;
- tự do: mô hình ngôn ngữ Qwen3.5-9B chạy trên máy bằng llama.cpp, viết không ràng buộc;
- ràng buộc: cùng mô hình, nhưng bị giới hạn bằng ngữ pháp (mục 2.7); mô hình chỉ còn chọn nhắc sự kiện nào và dừng ở đâu;
- ràng buộc + phủ: như trên, nhưng bắt buộc nhắc sự kiện đầu tiên của mỗi lớp.

Lời nhắc yêu cầu "một câu mô tả ngắn bằng tiếng Anh" và đưa danh sách sự kiện dạng JSON (JavaScript Object Notation); mô hình chạy với nhiệt độ 0 và hạt giống cố định, nên cùng đầu vào cho cùng câu. Với `birds` 0,0–5,2 s và `horn` 6,1–7,0 s, ngữ pháp của cách ràng buộc là:

- `root ::= (f0 | f1) "."`
- `f0 ::= "The sound of birds" verb " from 0.0 to 5.2 seconds" r1`
- `f1 ::= "The sound of horn" verb " from 6.1 to 7.0 seconds"`
- `r1 ::= (separator "the sound of horn" verb? " from 6.1 to 7.0 seconds")?`

trong đó `verb` là "can be heard" hoặc "can be detected", và `separator` là một trong năm liên từ cố định. Câu chỉ đi tới theo thứ tự thời gian, mỗi sự kiện nhắc tối đa một lần; ở cách ràng buộc + phủ, `r1` bỏ dấu `?` cuối nên không được bỏ qua `horn`. Như vậy hai cách có ràng buộc không thể nhắc nguồn âm ngoài danh sách; điều đáng đo là cái giá của ràng buộc (bỏ sót) và mức lệch của cách viết tự do. Câu của cách ràng buộc gần như câu theo mẫu, nên ứng dụng dùng mô tả theo mẫu, vốn không có lỗi đo được và không tốn tính toán.

⟪fig:timeline⟫ quay lại bản ghi S-0009. Mô tả sinh từ dự đoán của hệ mốc là: *"The sound of jet aircrafts can be heard from 0.3 to 10.0 seconds, followed by the sound of birds from 10.0 to 29.2 seconds and the sound of birds from 90.0 to 108.8 seconds."* Câu hợp lệ theo G1–G3, nhưng so với nhãn gốc, nó đặt tiếng máy bay phản lực sai chỗ và bỏ qua bốn sự kiện: mô tả chỉ đúng tới mức SED đúng.

![](report/figures/m05_dev_timeline.png){width=13cm}

@@CAP:fig:timeline|Nhãn gốc và dự đoán của hệ mốc trên bản ghi S-0009@@

@@NOTE:Nguồn: tệp mô tả của hệ mốc trên tập phát triển.@@

## Chức năng truy vấn: RAG trên kho sự kiện

Chức năng truy vấn là phần RAG của hệ thống, gồm ba khâu như ở mục 2.6 (⟪fig:ragflow⟫):

- khâu R (truy hồi), bước 3.4 đến 3.6: lấy các bản ghi liên quan từ kho sự kiện do hai chức năng trước tạo ra;
- khâu A (ghép bằng chứng), bước 3.7: chọn đúng những sự kiện làm câu trả lời đúng;
- khâu G (sinh), bước 3.8: viết câu trả lời chỉ từ các sự kiện đó, bằng mẫu câu cố định.

Mô hình ngôn ngữ chỉ có mặt ở bước 3.2, để hiểu câu hỏi; khâu G không dùng mô hình ngôn ngữ (lý do ở cuối mục).

@@DIAGRAM:ragflow@@

@@CAP:fig:ragflow|Chức năng truy vấn theo ba khâu R, A, G@@

@@NOTE:Nguồn: ml/retrieval (query_parser.py, store.py, fusion.py, answer.py) và services/api/app/retrieval.py.@@

### Kho tri thức

Mỗi bản ghi trong kho có các sự kiện, hai mô tả và tài liệu truy hồi $d$ kèm vector BGE-M3 (mục 4.6). Kho là PostgreSQL 16 với phần mở rộng pgvector, để bộ lọc, điều kiện thời gian và xếp hạng vector nằm trong một câu SQL; vector được đánh chỉ mục HNSW (Hierarchical Navigable Small World). Khi đánh giá, mỗi hệ SED có một kho riêng nhưng dùng chung bộ 100 câu truy vấn; trong ứng dụng, kho chứa các bản ghi người dùng đã tải lên.

### Hiểu câu hỏi: từ câu tự nhiên thành bộ lọc

Bộ lọc $F$ có ba loại điều kiện, dùng riêng hoặc kết hợp: tập lớp phải có mặt (`classes_all`), ràng buộc thời lượng (một lớp có sự kiện dài hơn $m$ giây), và một điều kiện thời gian giữa hai lớp $a$, $b$ trong cùng bản ghi, kèm dung sai $\varepsilon$ (⟪fig:predicates⟫). Mỗi điều kiện được viết một lần bằng SQL để truy hồi và một lần bằng Python để tính mức liên quan từ nhãn gốc; một kiểm thử bảo đảm hai cách viết cho cùng kết quả.

![](report/gon2_figures/n04_temporal_predicates.png){width=15.5cm}

@@CAP:fig:predicates|Bốn điều kiện thời gian giữa hai sự kiện@@

@@NOTE:Nguồn: mã điều kiện thời gian của bộ truy hồi (dung sai mặc định 0). Hình kèm công thức và ví dụ câu hỏi; mỗi cặp hộp được kiểm bằng chính hàm điều kiện đó. Một cặp thỏa within thì cũng thỏa overlaps.@@

Bộ phân tích câu hỏi (bước 3.2) chuyển câu tiếng Việt hoặc tiếng Anh thành $F$ dạng JSON bằng Qwen3.5-9B chạy trên máy, với lời nhắc gồm chỉ dẫn và bốn ví dụ mẫu. Đầu ra bị ràng buộc bởi một lược đồ JSON sinh từ 21 lớp và bốn điều kiện, nên không thể tạo lớp hay điều kiện không tồn tại; nhưng mô hình vẫn có thể hiểu sai nghĩa, chẳng hạn đảo vai trò của $a$ và $b$. Vì vậy độ đúng của bộ phân tích được đo riêng, và ở bước 3.3 bộ lọc hiện thành thẻ để người dùng sửa trước khi truy vấn. Khi mô hình ngôn ngữ không chạy, người dùng vẫn lọc tay được.

### Khâu R: truy hồi

Ở bước 3.4, câu hỏi được nhúng bằng BGE-M3 thành vector $\mathbf{v}_q$, cùng không gian với tài liệu, nên câu hỏi tiếng Việt tìm được tài liệu tiếng Anh. Ở bước 3.5, một câu SQL vừa giữ các bản ghi thỏa mọi điều kiện của $F$ (mệnh đề WHERE), vừa xếp chúng theo khoảng cách cosin (mệnh đề ORDER BY)

$$\operatorname{dist}(q, d) = 1 - \frac{\mathbf{v}_q \cdot \mathbf{v}_d}{\lVert \mathbf{v}_q \rVert\, \lVert \mathbf{v}_d \rVert}$$

⟪eqno:cosine⟫

và lấy $k$ = 10 bản ghi đầu. Hệ thống có bốn chế độ truy hồi:

- chỉ lọc: trả các bản ghi thỏa mọi điều kiện, xếp theo lúc xuất hiện của lớp được hỏi;
- chỉ ngữ nghĩa: xếp hạng theo ⟪eq:cosine⟫, không lọc;
- kết hợp: lọc trước, rồi xếp hạng theo vector trong tập đã lọc;
- bổ sung (bước 3.6, mặc định của ứng dụng): giữ danh sách của chế độ kết hợp, rồi lấp chỗ trống cho đủ 10 kết quả bằng kết quả của chế độ chỉ ngữ nghĩa (⟪fig:backfill⟫). Kết quả lấp thêm được gắn nhãn "gần khớp, không thỏa bộ lọc" và không được dùng làm bằng chứng.

![](report/gon2_figures/n05_backfill_slots.png){width=15.5cm}

@@CAP:fig:backfill|Danh sách kết quả của ba chế độ truy hồi@@

@@NOTE:Ví dụ do nhóm dựng, khi chỉ có bốn bản ghi thỏa bộ lọc; hàng "Bổ sung" được tính bằng chính hàm bổ sung của bộ truy hồi.@@

Chế độ bổ sung xuất phát từ phân tích lỗi trên tập kiểm tra (Chương 6), nên nó được ghi lại trước, kiểm trên tập phát triển, rồi mới đo trên tập kiểm tra một lần.

### Khâu A: ghép bằng chứng

Bước 3.7 biến danh sách bản ghi thành ngữ cảnh cho khâu sinh. Với mỗi bản ghi, hệ thống đọc các sự kiện đã lưu, kiểm lại $F$, rồi chọn đúng những sự kiện làm $F$ đúng: sự kiện sớm nhất của mỗi lớp được hỏi, cặp $(a, b)$ đầu tiên thỏa điều kiện thời gian, sự kiện đầu tiên dài hơn $m$ giây. Mỗi sự kiện bằng chứng gồm mã bản ghi, mã sự kiện, lớp, lúc bắt đầu và lúc kết thúc. Kết quả lấp thêm không có bằng chứng nào.

### Khâu G: sinh câu trả lời có bằng chứng

Bước 3.8 viết câu trả lời bằng tiếng Việt hoặc tiếng Anh (theo ngôn ngữ của truy vấn, mặc định tiếng Việt) chỉ từ các sự kiện bằng chứng, theo mẫu cố định:

- câu đếm: "{n} trong {k} kết quả đầu thoả bộ lọc.", hoặc "Không bản ghi nào trong kho thoả bộ lọc đã áp dụng.";
- tối đa ba câu trích dẫn, mỗi câu một bản ghi: "Trong {mã bản ghi}, {nguồn âm} ở {bắt đầu}–{kết thúc} giây, sau đó {nguồn âm} ở …", với tên nguồn âm lấy từ từ điển của mục 4.6;
- nếu có kết quả lấp thêm: "Thêm {n} kết quả gần nghĩa nhưng không thoả bộ lọc: {các mã bản ghi}.", chỉ nêu tên, không khẳng định gì về chúng.

Câu trả lời đi kèm danh sách bằng chứng và bộ lọc đã áp, để người dùng bấm vào từng khoảng thời gian mà nghe lại. Mỗi câu trích dẫn nhắc lại đúng một sự kiện bằng chứng, nên mọi khẳng định truy được về kho; khi đánh giá, một bộ kiểm độc lập vẫn đọc lại văn bản câu trả lời và đối chiếu mọi cặp (lớp, khoảng thời gian) với bằng chứng.

Ví dụ một lượt chạy thật trên ứng dụng ngày 03/10/2026 (chế độ kết hợp, $k$ = 5; ứng dụng khi đó phục vụ hệ mốc): câu hỏi "Có tiếng người nói trước tiếng động cơ xe chạy không tải không?" được đổi thành điều kiện before với $a$ = `voices`, $b$ = `vehicle_idling`. Câu SQL trả về một bản ghi. Khâu A chọn tiếng người nói ở 18,16–19,36 s và động cơ xe chạy không tải ở 119,52–130,72 s. Khâu G viết: "1 trong 1 kết quả đầu thoả bộ lọc. Trong upload:caf44de3…, tiếng người nói ở 18,2–19,4 giây, sau đó tiếng động cơ xe chạy không tải ở 119,5–130,7 giây."

### Vì sao khâu G không dùng mô hình ngôn ngữ

RAG kinh điển dùng mô hình sinh nơ-ron ở khâu G; đề tài cố ý thay bằng mẫu câu, vì ba lý do. Một, mẫu câu bảo đảm mọi khẳng định truy được về một sự kiện; trên tập kiểm tra, số khẳng định thiếu bằng chứng bằng 0 ở mọi cấu hình (Chương 6). Hai, thí nghiệm Câu hỏi nghiên cứu 2 cho thấy khi bị ràng buộc đủ chặt để không nói sai, mô hình ngôn ngữ viết gần như câu theo mẫu, còn khi viết tự do thì có thể thêm bối cảnh và nguồn âm không có trong danh sách. Ba, mẫu câu không cần GPU và cho cùng kết quả mỗi lần chạy. Cái giá là câu trả lời cứng và chỉ trả lời được ba loại điều kiện (Chương 7).

## Cách đánh giá

Tập huấn luyện dùng để học mô hình; tập phát triển và dự đoán ngoài mẫu dùng để chọn ngưỡng, bản lưu trọng số (*checkpoint*) và cấu hình; tập kiểm tra chỉ dùng để đo cấu hình đã khóa, mỗi cấu hình một lần. Lựa chọn được lưu vào git trước khi sinh dự đoán cho tập kiểm tra, mọi lần dùng tập kiểm tra được ghi sổ, và không cấu hình nào được chọn lại sau khi xem kết quả kiểm tra.

Bộ 100 câu truy vấn gồm 21 câu một lớp, 27 câu nhiều lớp, 30 câu quan hệ thời gian và 22 câu thời lượng, chọn theo nhãn của tập huấn luyện; mỗi câu có bộ lọc chuẩn viết tay và câu hỏi tiếng Anh, tiếng Việt. Trên tập kiểm tra, 97/100 câu có ít nhất một bản ghi liên quan. ⟪tbl:evalmap⟫ nối mỗi câu hỏi và mục tiêu với chỉ số chính và bảng kết quả.

@@CAP:tbl:evalmap|Câu hỏi, chỉ số và nơi báo kết quả@@

@@COLWIDTHS:30,44,26@@

| Câu hỏi hoặc mục tiêu | Chỉ số chính (mục định nghĩa) | Kết quả |
|---|---|---|
| Mục tiêu (2): phân loại trên DataSEC | F1 macro, tỷ lệ phân loại đúng, tỷ lệ nhất quán, ECE (2.2.4) | ⟪tbl:classifier⟫ |
| Câu hỏi nghiên cứu 1: chuyển giao từ DataSEC | F1 theo sự kiện micro; khoảng tin cậy bootstrap; kiểm định t Welch (2.2.2, 2.2.7) | ⟪tbl:rq1⟫ |
| Mục tiêu (3): SED và LBR | F1 theo sự kiện micro và macro; F1 theo đoạn; độ phủ sự kiện; PSDS-1 và PSDS-2 (2.2.1 đến 2.2.3) | ⟪tbl:sedfinal⟫, ⟪tbl:calibration⟫ |
| Câu hỏi nghiên cứu 2: mô tả bám sát sự kiện | Ảo giác, bỏ sót, thêm bối cảnh, gọi tên quá cụ thể, từ cấm (2.2.5) | ⟪tbl:rq2final⟫ |
| Câu hỏi nghiên cứu 3: truy hồi | nDCG@10, độ đúng bộ lọc, khẳng định thiếu bằng chứng (2.2.6) | ⟪tbl:rq3final⟫ |
| Bộ phân tích câu hỏi | Hợp lược đồ, đúng hoàn toàn, đúng điều kiện thời gian (2.2.6) | ⟪tbl:parser⟫ |
| Mục tiêu (7): ứng dụng | Độ trễ, hệ số thời gian thực (mục 5.7) | ⟪tbl:latency⟫ |

@@NOTE:Nguồn: định nghĩa chỉ số ở mục 2.2; bảng kết quả ở Chương 5 và Chương 6.@@

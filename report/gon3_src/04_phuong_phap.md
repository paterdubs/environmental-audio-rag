# PHƯƠNG PHÁP

Hệ thống có ba chức năng, đúng như tên đề tài: phát hiện sự kiện, sinh mô tả, và truy vấn. Dữ liệu đi theo một đường cố định: tệp âm thanh thành sự kiện, sự kiện thành mô tả, rồi sự kiện và mô tả vào kho để trả lời câu hỏi. Mục 4.1 cho bức tranh chung. Mục 4.2 nói về mô hình phân loại trên DataSEC. Ba mục 4.3 đến 4.5 là chức năng phát hiện: mô hình SED, bước ghép xác suất thành hộp sự kiện (cSEBB), và bước tinh chỉnh biên học được (LBR), phần nhóm đề xuất. Mục 4.6 là chức năng sinh mô tả, mục 4.7 là chức năng truy vấn, nơi hệ thống dùng RAG. Mục 4.8 nói cách đánh giá từng phần. Mỗi bước mang đúng số hiệu của nó trên ⟪fig:overview⟫ (Chương 1), ví dụ bước 1.9 là LBR.

## Luồng xử lý tổng thể

⟪tbl:functions⟫ tóm tắt đầu vào, đầu ra và các bước của từng chức năng. Phần ngoại tuyến (bước N1 đến N7) chạy một lần trên máy có GPU để học và khóa mọi tham số; ba chức năng chạy mỗi khi người dùng tải tệp lên hoặc đặt câu hỏi, và chỉ dùng tham số đã khóa.

@@SPLITTABLE@@

@@CAP:tbl:functions|Ba chức năng của hệ thống: đầu vào, đầu ra và các bước@@

@@COLWIDTHS:19,37,22,22@@

| Chức năng | Đầu vào → đầu ra | Bước trên ⟪fig:overview⟫ | Mục |
|---|---|---|---|
| Ngoại tuyến | DataSEC, DataSED → trọng số mô hình, tham số cSEBB và LBR đã khóa | N1 đến N7 | Chương 3; mục 4.3 đến 4.5 |
| 1. Phát hiện sự kiện | tệp âm thanh → dòng thời gian sự kiện (lớp, lúc bắt đầu, lúc kết thúc, điểm) | 1.1 đến 1.10 | mục 4.3 đến 4.5 |
| 2. Sinh mô tả | dòng thời gian → mô tả tiếng Việt, tiếng Anh và tài liệu truy hồi có vector | 2.1 đến 2.5 | mục 4.6 |
| 3. Truy vấn (RAG) | câu hỏi → câu trả lời kèm bằng chứng (mã bản ghi, khoảng thời gian) | 3.1 đến 3.8 | mục 4.7 |

⟪fig:opchain⟫ là chuỗi phép tính của hệ đang phục vụ, kèm kích thước dữ liệu ở mỗi bước. Tệp âm thanh được đổi về đơn kênh 16 kHz và cắt thành các cửa sổ 10 s, trượt mỗi bước 5 s. Mỗi cửa sổ gồm 160.000 mẫu $x$, được đổi thành phổ log-mel $X$ gồm 128 dải và 1.000 khung 10 ms. Mô hình Frame-MobileNet thứ $k$, ký hiệu $f_k$, cho chuỗi đặc trưng $H_k$ với bước 40 ms; một lớp tuyến tính đưa về 21 lớp, và mỗi bước được lặp bốn lần để trở lại khung 10 ms. Xác suất của năm mô hình được lấy trung bình, rồi các cửa sổ chồng nhau được ghép theo trọng số tam giác thành ma trận xác suất $P$ của cả bản ghi.

cSEBB tách $P$ thành các hộp sự kiện (lớp, lúc bắt đầu, lúc kết thúc, điểm); LBR dời biên và chấm lại điểm của từng hộp. Kết quả là dòng thời gian sự kiện, được viết thành mô tả song ngữ và ghép thành tài liệu $d$ của bản ghi. Khi hỏi, câu hỏi $q$ được đổi thành bộ lọc $F$, và kho trả về 10 bản ghi thỏa $F$ gần nghĩa nhất với $q$. Như ở ⟪fig:overview⟫, hộp vàng nhạt là bước có tham số học được, hộp xám là phép tính cố định.

Mọi tham số của bước ghép sự kiện (ngưỡng, cSEBB, LBR) được chọn ngoại tuyến rồi khóa lại, nên có thể đổi điểm vận hành mà không huấn luyện lại mô hình. Báo cáo dùng bốn tên cho các hệ SED chính (⟪tbl:systems⟫); mã nội bộ tương ứng nằm ở Phụ lục B.

@@SPLITTABLE@@

@@CAP:tbl:systems|Bốn hệ SED chính được so sánh trong báo cáo@@

@@COLWIDTHS:22,78@@

| Tên | Là gì |
|---|---|
| Hệ mốc | Tổ hợp 3 mô hình Frame-MobileNet, ghép sự kiện bằng cSEBB; được khóa ở vòng chọn trước, giữ làm mốc so sánh |
| Hệ cơ sở | Tổ hợp 5 mô hình Frame-MobileNet (mỗi phần dữ liệu một mô hình), suy luận cửa sổ chồng nhau, cSEBB; là hệ SED cuối cùng trước LBR |
| LBR chính | Hệ cơ sở cộng LBR, cấu hình cho F1 theo sự kiện cao nhất; là kết quả chính của báo cáo |
| LBR ứng dụng | Hệ cơ sở cộng LBR, cấu hình ưu tiên độ phủ sự kiện (ít bỏ sót); dùng trong ứng dụng minh họa |

![](report/gon_figures/o02_operation_chain.png){width=15.5cm}

@@CAP:fig:opchain|Chuỗi phép tính của hệ đang phục vụ, từ tín hiệu âm thanh đến câu trả lời, kèm kích thước dữ liệu ở mỗi bước@@

@@NOTE:Nguồn: thông số đọc từ mã, cấu hình và manifest của hệ đang phục vụ (hệ cơ sở cộng LBR ứng dụng). k: mô hình thứ k trong tổ hợp; T: số khung 10 ms của bản ghi; ε: dung sai thời gian của điều kiện.@@

## Mô hình phân loại trên DataSEC

Mô hình phân loại vừa là bước giữa của nhánh C trong Câu hỏi nghiên cứu 1, vừa đáp ứng mục tiêu (2). Mô hình gồm bộ mã hóa CNN14 khởi tạo từ trọng số AudioSet [@kong2020panns] và hai đầu ra, một cho 22 lớp cấp trên và một cho 28 lớp con. Hàm mất mát có thêm một số hạng phạt việc đoán lớp con không thuộc lớp cấp trên đã đoán; hệ số của số hạng này (0,5) được chọn trên tập phát triển theo luật đặt trước. Vì `voices` và `music` chiếm 57,5% dữ liệu, huấn luyện dùng lấy mẫu cân bằng lớp.

## Chức năng phát hiện: mô hình SED

Mô hình SED dự đoán xác suất của 21 lớp tại từng khung trên cửa sổ 10 s. Hàm mất mát là entropy chéo nhị phân (*binary cross-entropy*), có trọng số cho khung có sự kiện vì khung có sự kiện ít hơn nhiều. Mô hình được làm lại qua nhiều thế hệ; mỗi thế hệ sửa một nguyên nhân lỗi đã đo được ở thế hệ trước.

SED v1 phục vụ Câu hỏi nghiên cứu 1 với ba nhánh dùng cùng tập chia, cùng số vòng huấn luyện (*epoch*) và cùng cách cắt cửa sổ. Nhánh A là một mạng CRNN nhỏ học từ đầu; nhánh B và C dùng CNN14, B khởi tạo từ AudioSet, C từ bộ mã hóa của mô hình phân loại DataSEC. Về sau nhóm phát hiện bản CNN14 trong mã của nhóm (gộp thời gian ở cả sáu khối) nén trục thời gian 64 lần, mỗi quyết định ứng với khoảng 0,64 s; riêng điều này đã chặn F1 theo sự kiện ở 0,6294 kể cả khi nhận dạng hoàn hảo (Chương 6). SED v2 sửa đúng nguyên nhân đó thay vì dò siêu tham số: chỉ nén thời gian 8 lần (80 ms mỗi khung), thêm BiGRU hai lớp, huấn luyện 30 vòng, tăng cường dữ liệu bằng cắt cửa sổ ngẫu nhiên, mixup và FilterAugment.

Thế hệ tiếp theo dùng bộ mã hóa tiền huấn luyện theo khung, độ phân giải 40 ms, với trọng số lấy từ kho mã kèm bài của Schmid và cộng sự [@schmid2025effective]: BEATs [@chen2022beats] đóng băng, chỉ học phần đầu ra, và Frame-MobileNet [@morocutti2025tradeoffs] khoảng 3 triệu tham số, huấn luyện tiếp toàn bộ. Frame-MobileNet nhận sóng âm 16 kHz và tự tính phổ log-mel 128 dải bên trong mô hình; đặc trưng 64 dải mel trích sẵn ở Chương 3 chỉ dùng cho SED v1 và v2. Frame-MobileNet là bộ mã hóa của hệ mốc và hệ cơ sở.

### Các bước suy luận của chức năng phát hiện

Khi người dùng tải một tệp lên, hệ thống chạy bảy bước đầu của chức năng phát hiện (1.1 đến 1.7 trên ⟪fig:overview⟫), cho ra ma trận xác suất $P$ của cả bản ghi:

- Bước 1.1, kiểm tệp: dịch vụ API nhận tệp ở bốn định dạng âm thanh được hỗ trợ (liệt kê ở Chương 5), không quá 50 MB và 600 s, rồi tính mã băm SHA-256; nếu mã băm đã có trong kho, hệ thống trả lại bản ghi cũ thay vì phân tích lại.
- Bước 1.2, chuẩn hóa tín hiệu: đọc tệp, đổi về đơn kênh 16 kHz và lượng tử về 16 bit, đúng như dữ liệu lúc huấn luyện.
- Bước 1.3, cắt cửa sổ: cửa sổ dài $L$ = 10 s (160.000 mẫu), trượt mỗi bước 5 s, nên mỗi thời điểm (trừ hai đầu bản ghi) nằm trong hai cửa sổ.
- Bước 1.4, phổ log-mel: cửa sổ phân tích 25 ms (400 mẫu), bước 10 ms (160 mẫu), 128 dải mel, cho $X \in \mathbb{R}^{128 \times 1000}$ mỗi cửa sổ; phép tính này nằm bên trong Frame-MobileNet.
- Bước 1.5, mô hình: mỗi mô hình $f_k$ ($k = 1, \dots, 5$) cho chuỗi đặc trưng $H_k \in \mathbb{R}^{250 \times 960}$ (250 bước 40 ms). Lớp tuyến tính và hàm sigmoid $\sigma$ cho 21 xác suất ở mỗi bước, mỗi bước được lặp bốn lần để có 1.000 khung 10 ms.
- Bước 1.6, trung bình tổ hợp: xác suất của cửa sổ $w$ là trung bình của năm mô hình, $P_w = \frac{1}{5}\sum_{k=1}^{5} \sigma(W_k H_k + b_k)$.
- Bước 1.7, ghép cửa sổ: xác suất ở khung $t$ của bản ghi là trung bình có trọng số của các cửa sổ phủ khung đó, với trọng số tam giác theo vị trí $\tau$ của khung trong cửa sổ:

$$P(t) = \frac{\sum_{w \ni t} \omega(\tau_w(t))\, P_w(\tau_w(t))}{\sum_{w \ni t} \omega(\tau_w(t))}, \qquad \omega(\tau) = \rho + (1-\rho)\left(1 - \left|\frac{2\tau}{N-1} - 1\right|\right)$$

⟪eqno:triangle⟫

Trong ⟪eq:triangle⟫, $N$ = 1.000 là số khung của một cửa sổ và $\rho$ = 0,3 là trọng số ở mép. Khung gần giữa cửa sổ, nơi mô hình thấy đủ ngữ cảnh hai phía, được tin hơn khung gần mép bị cắt. Kết quả là $P \in [0,1]^{T \times 21}$, với $T$ là số khung 10 ms của bản ghi.

### Huấn luyện Frame-MobileNet

Mỗi mô hình Frame-MobileNet khởi tạo từ trọng số tiền huấn luyện trên nhãn theo khung của AudioSet, rồi học tiếp toàn bộ trên DataSED: 30 vòng, hệ số học $3 \cdot 10^{-4}$ cho cả mạng (chọn bằng một lượt thử ngắn trên tập phát triển), một vòng khởi động rồi giảm theo hàm cosin, cắt cửa sổ ngẫu nhiên và mixup với xác suất 0,5. Trọng số cho khung có sự kiện trong hàm mất mát bị chặn trên ở 10. Bản lưu trọng số được chọn theo độ chính xác trung bình theo khung trên phần dữ liệu không học. Hệ cơ sở gồm năm mô hình, mỗi mô hình học trên bốn trong năm phần của 564 bản ghi có nhãn thuộc tập huấn luyện và tập phát triển, sau khi bỏ các bản ghi thiếu nhãn khỏi dữ liệu học và gộp các bản ghi trùng từng byte thành một mẫu. Nhờ vậy mỗi bản ghi trong 564 bản ghi có một dự đoán ngoài mẫu, từ mô hình không học trên nó (bước N3 và N4); các dự đoán này là dữ liệu để chọn tham số cSEBB và học LBR ở hai mục sau.

Huấn luyện SED không cho kết quả giống hệt nhau giữa các lần chạy, kể cả cùng hạt giống ngẫu nhiên (*seed*). Vì vậy mỗi cấu hình được huấn luyện nhiều lần, và ứng viên là trung bình xác suất của các mô hình (tổ hợp mô hình, *ensemble*).

### Vì sao chọn Frame-MobileNet

Frame-MobileNet không được chọn trước. Nhóm đã thử bốn họ bộ mã hóa (mạng CRNN nhỏ, CNN14, BEATs, Frame-MobileNet) cùng nhiều biến thể, qua hai vòng chọn có luật ghi trước. Luật chung: ứng viên có F1 theo sự kiện micro cao nhất được chọn, và tập kiểm tra không được dùng để chọn.

Vòng thứ nhất so 11 ứng viên bằng kiểm chứng chéo 5 phần trên 134 bản ghi có nhãn của tập phát triển (⟪tbl:encoders⟫; kết quả kiểm tra của từng ứng viên ở ⟪tbl:s13⟫, Phụ lục B). Các ứng viên dùng Frame-MobileNet đứng đầu, và tổ hợp 3 mô hình Frame-MobileNet được khóa thành hệ mốc. Mạng CRNN nhỏ của nhánh A không có trong vòng này vì nó thua rõ các nhánh dùng CNN14 ngay từ SED v1 (Chương 6).

@@CAP:tbl:encoders|Vòng chọn thứ nhất: các bộ mã hóa đã thử, F1 theo sự kiện micro kiểm chứng chéo trên tập phát triển@@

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

@@NOTE:Nguồn: s13_ranking_annotated_20260928.json (5 phần chia theo nhóm rò rỉ của 134 bản ghi có nhãn); số tham số đọc từ bản lưu trọng số (CNN14: phần tích chập nạp từ AudioSet). Ứng viên dùng điểm của cách ghép tốt hơn giữa ngưỡng chung và cSEBB.@@

Hệ mốc chỉ hơn ứng viên thứ hai 0,0029, nhỏ hơn độ lệch chuẩn giữa các phần (0,0562), nên vòng này không chứng minh Frame-MobileNet tốt hơn mọi ứng viên; nó chỉ là ứng viên đứng đầu theo luật. Trên tập kiểm tra, đo một lần sau khi đã khóa, tổ hợp BEATs đóng băng có F1 micro cao hơn hệ mốc (0,1817 so với 0,1643), với khoảng tin cậy chồng lên nhau; nhóm không chọn lại vì như vậy là chọn trên tập kiểm tra.

Vì kiểm chứng chéo trên 134 bản ghi quá nhiễu, vòng thứ hai chọn theo hai tầng. Tầng sàng lọc huấn luyện mỗi ứng viên một lần và so trên tập phát triển với lần huấn luyện Frame-MobileNet tốt nhất (0,2330). Ứng viên vượt tầng sàng lọc được huấn luyện lại trên đủ 5 phần như hệ cơ sở, rồi so với hệ cơ sở trên dự đoán ngoài mẫu của 564 bản ghi, bằng hiệu F1 micro và khoảng tin cậy bootstrap ghép cặp; một ứng viên chỉ thay hệ cơ sở khi khoảng tin cậy nằm hẳn trên 0. ⟪tbl:screen⟫ liệt kê các phương án thay mô hình đã thử ở vòng này.

@@CAP:tbl:screen|Vòng chọn thứ hai: các phương án thay hoặc bổ sung bộ mã hóa so với hệ cơ sở@@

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

Ba ứng viên vượt sàng lọc đều đảo chiều khi đo trên 564 bản ghi, và không ứng viên nào có khoảng tin cậy nằm trên 0. Bản transformer có chưng cất thua có ý nghĩa thống kê; các ứng viên còn lại thua nhưng khoảng tin cậy chứa 0. Bốn hướng thử thêm không thay bộ mã hóa (thêm lần huấn luyện, chưng cất tri thức, cửa sổ 20 s, tăng cường âm lượng và dải tần) cũng không vượt hệ cơ sở (⟪fig:oofcands⟫, Chương 6).

Tóm lại, nhóm giữ Frame-MobileNet vì bốn lý do. Thứ nhất, nó đứng đầu theo luật chọn ghi trước ở cả hai vòng. Thứ hai, không phương án nào vượt nó với khoảng tin cậy nằm trên 0 khi đo trên 564 bản ghi. Thứ ba, nó nhỏ: 3,0 triệu tham số, so với 75,5 triệu của phần tích chập CNN14 và 90,4 triệu của BEATs, nên ứng dụng minh họa chạy được trên CPU trong Docker (độ trễ ở Chương 5). Thứ tư, nó cho đầu ra mỗi 40 ms, mịn hơn 0,64 s của CNN14 ở SED v1. Nhóm không khẳng định Frame-MobileNet tốt hơn mọi bộ mã hóa khác: chênh lệch ở vòng thứ nhất nằm trong nhiễu, và phần lớn ứng viên ở vòng thứ hai thua với khoảng tin cậy chứa 0.

## Từ xác suất đến sự kiện: cSEBB

Từ sau Câu hỏi nghiên cứu 1, bước ghép cơ bản (mục 2.3) dùng một ngưỡng chung cho mọi lớp, chọn bằng kiểm chứng chéo, vì ngưỡng riêng từng lớp bị quá khớp tập phát triển (Chương 6); số của Câu hỏi nghiên cứu 1 với SED v1 vẫn dùng ngưỡng riêng từng lớp chọn trên tập phát triển. Hai giới hạn độ dài luôn suy từ tập huấn luyện. Hệ mốc và hệ cơ sở thay bước này bằng cSEBB (bước 1.8), do nhóm tự cài đặt theo bài báo [@ebbers2024sound]: chỗ tăng mạnh nhất của xác suất mở sự kiện, chỗ giảm mạnh nhất đóng sự kiện, còn ngưỡng chỉ quyết định giữ hay bỏ.

Cụ thể, với xác suất $p_c(t)$ của lớp $c$, bộ lọc bậc dài $\tau$ tính hiệu giữa trung bình nửa sau và nửa trước tại mỗi ranh giới khung:

$$\delta_c(t) = \frac{1}{h}\sum_{i=0}^{h-1} p_c(t+i) \;-\; \frac{1}{h}\sum_{i=1}^{h} p_c(t-i), \qquad h = \tfrac{\tau}{2} \cdot 100$$

⟪eqno:sebb⟫

Cực đại dương của $\delta_c$ mở một hộp, cực tiểu âm kế tiếp đóng hộp đó. Hai hộp liền nhau được gộp nếu chỗ thấp nhất giữa chúng cách đỉnh của cả hai hộp dưới một ngưỡng tuyệt đối. Điểm của hộp là xác suất trung bình trong hộp. Hệ cơ sở dùng $\tau$ = 0,32 s, ngưỡng gộp 0,3 và giữ hộp có điểm từ 0,9 trở lên; ba giá trị này được chọn trên dự đoán ngoài mẫu của 564 bản ghi (bước N5). Cửa sổ 10 s không chồng nhau làm sự kiện ở mép cửa sổ bị cắt đôi; đó là lý do hệ cơ sở trượt cửa sổ mỗi 5 s và ghép theo ⟪eq:triangle⟫.

## Tinh chỉnh biên và chấm lại hộp sự kiện (LBR)

LBR (Learned Boundary Refinement, tinh chỉnh biên học được) là bước 1.9 trên ⟪fig:overview⟫, nằm sau cSEBB và trước dòng thời gian. Đây là phần nhóm đề xuất, và là thay đổi duy nhất vượt hệ cơ sở có ý nghĩa thống kê trong toàn bộ quá trình (Chương 6). LBR không đổi mô hình SED: nó nhận đúng ma trận xác suất $P$ và các hộp cSEBB, rồi học từ dự đoán ngoài mẫu cách dời biên của từng hộp và cách chấm lại xem hộp có đúng hay không.

### Động cơ: lỗi nằm ở biên hộp

Phân tích lỗi trên dự đoán ngoài mẫu của hệ cơ sở (⟪fig:fnbreakdown⟫) cho thấy hệ chỉ khớp đúng 592 trong 3.294 sự kiện tham chiếu. Trong 2.702 sự kiện bị bỏ sót, 1.477 không có hộp dự đoán cùng lớp nào chồng lên. Nhưng 789 trong số đó (53%) có xác suất lớn nhất từ 0,9 trở lên: mô hình đã nghe thấy, chỉ là hộp bị loại ở bước ghép. Thêm 872 sự kiện có hộp cùng lớp nhưng lệch biên, phần lớn ở biên đầu (656). Như vậy mô hình nhận ra khá nhiều sự kiện; chỗ hỏng nằm ở biên hộp sau bước ghép.

![](report/gon_figures/r05_fn_breakdown.png){width=15cm}

@@CAP:fig:fnbreakdown|Phân loại 2.702 sự kiện bị hệ cơ sở bỏ sót trên dự đoán ngoài mẫu, và xác suất lớn nhất của mô hình trong các sự kiện không có hộp cùng lớp@@

@@NOTE:Nguồn: lbr_diagnosis_20261109.json (564 bản ghi của tập huấn luyện và tập phát triển; không dùng tập kiểm tra).@@

Độ lệch biên đầu có hướng và khác nhau theo lớp (⟪fig:onsetbias⟫): lớp ngắn như `glass_breaking` hay `horn` nằm trong dung sai, còn lớp kéo dài như `train` và `jet_aircrafts` bị đoán sớm, trung vị khoảng −1,5 s. Nếu biết trước biên đúng thì sửa biên trong phạm vi ±1 s đã nâng F1 theo sự kiện micro ngoài mẫu từ 0,2342 lên 0,4641; con số này chỉ là trần lý thuyết, nhưng cho thấy phần còn có thể cải thiện nằm ở biên. Độ lệch có hệ thống như vậy có thể học để sửa mà không huấn luyện lại mô hình SED; đó là ý tưởng của LBR.

![](report/gon_figures/c11_onset_bias.png){width=15.5cm}

@@CAP:fig:onsetbias|Trung vị độ lệch thời điểm bắt đầu theo lớp của hệ cơ sở trên dự đoán ngoài mẫu; cột đỏ là lớp lệch ra ngoài dung sai 0,2 s@@

@@NOTE:Nguồn: lbr_diagnosis_20261109.json; tính trên các sự kiện khớp 1–1 cùng lớp.@@

### Bài toán và các thành phần

LBR gồm hai bộ học, đều là cây tăng cường gradient (mục 2.7), học trên dự đoán ngoài mẫu (⟪fig:lbr⟫). Bộ tinh chỉnh dự đoán độ dời của lúc bắt đầu và lúc kết thúc cho từng hộp. Bộ chấm lại nhận đặc trưng của hộp cùng độ dời vừa dự đoán, rồi ước lượng xác suất hộp đó đúng; hộp được giữ nếu điểm vượt ngưỡng.

@@DIAGRAM:lbr@@

@@CAP:fig:lbr|Hai bộ học của LBR và cách học chéo lồng nhau@@

@@NOTE:Nguồn: mã bước LBR trong ml/postprocessing.@@

Đầu vào là các hộp cSEBB có điểm từ 0,5 trở lên, mỗi hộp $b = (c, s, e, p)$ gồm lớp, lúc bắt đầu, lúc kết thúc và điểm. Ngưỡng 0,5 thấp hơn nhiều so với 0,9 của hệ cơ sở: LBR được xét lại cả những hộp mà hệ cơ sở đã bỏ, đúng nhóm "mô hình đã nghe thấy nhưng hộp bị loại" ở ⟪fig:fnbreakdown⟫. Đầu ra là danh sách hộp đã dời biên và được giữ lại; các hộp cùng lớp chồng hoặc chạm nhau sau khi dời được gộp làm một (lấy lúc bắt đầu sớm nhất, lúc kết thúc muộn nhất, điểm lớn nhất), và biên được kẹp trong độ dài bản ghi.

### Đặc trưng của mỗi biên

Mỗi hộp có hai vector đặc trưng, một cho biên đầu ($t_b = s$) và một cho biên cuối ($t_b = e$), mỗi vector 147 chiều (⟪tbl:lbrfeatures⟫). Phần lớn là xác suất của chính lớp $c$ đọc quanh biên, trong cửa sổ ±4 s với bước $\Delta t$ = 0,08 s:

$$x_b = \big[\,m,\; \mathrm{onehot}(c),\; u_b,\; v_b\,\big], \qquad u_b = \big(p_c(t_b + j\Delta t)\big)_{j=-50}^{50}$$

⟪eqno:lbrfeat⟫

Trong ⟪eq:lbrfeat⟫, $m = (p,\ e-s,\ s,\ D-e)$ là thông tin hộp với $D$ là độ dài bản ghi, $u_b$ là 101 giá trị xác suất của lớp $c$ quanh biên, và $v_b$ gồm 21 giá trị $\max_{c' \ne c} p_{c'}(t_b + j\Delta t)$ với $j = -50, -45, \dots, 50$. Điểm nằm ngoài bản ghi được ghi −1, để cây quyết định phân biệt được "ngoài bản ghi" với "xác suất bằng 0". Đường xác suất của lớp khác cho biết lúc đó có âm khác át đi hay không.

@@CAP:tbl:lbrfeatures|Đặc trưng của một biên trong LBR (147 chiều)@@

@@COLWIDTHS:38,12,50@@

| Nhóm đặc trưng | Số chiều | Ý nghĩa |
|---|---|---|
| Thông tin hộp | 4 | Điểm cSEBB, độ dài hộp, lúc bắt đầu, khoảng từ lúc kết thúc đến cuối bản ghi |
| Lớp của hộp | 21 | Vector một-nóng (*one-hot*) của lớp; cho phép học độ lệch riêng từng lớp |
| Đường xác suất của lớp | 101 | $p_c$ tại $t_b - 4$ s đến $t_b + 4$ s, mỗi 0,08 s |
| Lớp khác lớn nhất | 21 | Giá trị lớn nhất của 20 lớp còn lại, lấy mỗi 0,4 s trong cùng cửa sổ |

@@NOTE:Nguồn: hàm feature_matrices trong ml/postprocessing/boundary_refine.py; cửa sổ, bước và ngưỡng hộp đọc từ LbrConfig.@@

⟪fig:lbrexample⟫ vẽ các đặc trưng này cho một hộp thật thuộc tập phát triển. cSEBB đặt biên đầu của hộp `workshop` sớm hơn nhãn 0,92 s, ngoài dung sai 0,2 s, dù đường xác suất chỉ tăng vọt ngay trước biên đúng. Bộ tinh chỉnh đọc đúng hình dạng đó và dời biên đầu thêm 0,81 s; sau khi dời, sai số biên đầu còn −0,11 s và sai số biên cuối còn 0,04 s, nên hộp trở thành khớp đúng theo F1 theo sự kiện.

![](report/gon3_figures/n10_lbr_example.png){width=15.5cm}

@@CAP:fig:lbrexample|Một hộp thật trước và sau LBR: đường xác suất quanh hai biên (đặc trưng của bộ tinh chỉnh), biên của cSEBB, biên theo nhãn và biên sau LBR@@

@@NOTE:Nguồn: dự đoán ngoài mẫu của hệ cơ sở và sự kiện của LBR chính trên bản ghi S-0446 (tập phát triển); n10_lbr_example.json. Ví dụ do nhóm chọn để minh họa, không đại diện cho mọi hộp.@@

### Đích học và mô hình

Đích của bộ tinh chỉnh là độ dời có dấu từ biên của hộp tới biên gần nhất của một sự kiện tham chiếu cùng lớp có chồng lên hộp:

$$\Delta_{\mathrm{on}} = s^{*} - s, \qquad \Delta_{\mathrm{off}} = e^{*} - e$$

⟪eqno:lbrtarget⟫

Hộp không chồng lên sự kiện nào cùng lớp, hoặc có $|\Delta| > 4$ s, không có đích và không dùng để học bộ tinh chỉnh. Mỗi biên có một mô hình hồi quy riêng, $\hat{\Delta}_{\mathrm{on}} = g_{\mathrm{on}}(x_s)$ và $\hat{\Delta}_{\mathrm{off}} = g_{\mathrm{off}}(x_e)$, dùng hàm mất mát sai số tuyệt đối để mô hình dự đoán trung vị độ dời, ít bị kéo bởi vài hộp lệch rất xa. Biên mới là:

$$s' = \max\big(0,\; s + \hat{\Delta}_{\mathrm{on}}\big), \qquad e' = \max\big(e + \hat{\Delta}_{\mathrm{off}},\; s' + 0{,}04\big)$$

⟪eqno:lbrapply⟫

Giới hạn 0,04 s ở ⟪eq:lbrapply⟫ bảo đảm hộp không bị đảo ngược hay co về một điểm. Bộ chấm lại là mô hình phân loại nhị phân $h$, nhận vector 271 chiều gồm đặc trưng biên đầu, đường xác suất quanh biên cuối và hai độ dời vừa dự đoán, rồi cho điểm mới $q = h(z) \in [0,1]$. Nhãn để học $h$ là hộp đã dời biên có đúng hay không: ở LBR chính, "đúng" theo tiêu chí khớp của F1 theo sự kiện (biên đầu lệch không quá 0,2 s, biên cuối không quá 0,2 s hoặc 20% độ dài sự kiện); ở LBR ứng dụng, "đúng" khi hộp chồng lên một sự kiện cùng lớp ít nhất 10% thời lượng của cả hộp lẫn sự kiện. Cả ba mô hình dùng chung siêu tham số cố định, ghi trước khi chạy và không chỉnh: 300 cây, hệ số học 0,05, tối đa 31 lá mỗi cây, ít nhất 20 mẫu mỗi lá, không dừng sớm, hạt giống 20260922.

### Học chéo lồng nhau

Nếu học LBR trên dự đoán ngoài mẫu rồi đo trên chính dự đoán đó, nhãn sẽ lọt vào bước đo và kết quả bị thổi phồng. Nhóm vì vậy dùng học chéo lồng nhau với 5 phần chia theo nhóm rò rỉ, giống các phần của hệ cơ sở (⟪fig:lbrnested⟫). Quy tắc là: nhãn của phần $k$ không được dùng ở bất kỳ bước nào áp lên phần $k$.

@@DIAGRAM:lbrnested@@

@@CAP:fig:lbrnested|Học chéo lồng nhau của LBR: vòng ngoài để đánh giá, vòng trong để tạo độ dời, nhãn bộ chấm lại và ngưỡng@@

@@NOTE:Nguồn: hàm fit_lbr và crossfit_lbr trong ml/postprocessing/lbr_crossfit.py.@@

Với mỗi phần $k$ của vòng ngoài, LBR chỉ học trên bốn phần còn lại:

- Bước 1: trong bốn phần đó, mỗi phần $j$ nhận độ dời từ một bộ tinh chỉnh học trên ba phần kia (vòng trong), nên không hộp nào nhận độ dời từ mô hình đã thấy nhãn của nó.
- Bước 2: các hộp được dời theo độ dời vòng trong, rồi gán nhãn đúng hoặc sai cho bộ chấm lại. Điểm của bộ chấm lại cũng được tính theo vòng trong.
- Bước 3: ngưỡng $t$ của điểm được chọn trên bốn phần, trong lưới 26 giá trị từ 0,005 đến 0,85, sao cho mục tiêu của cấu hình cao nhất: F1 theo sự kiện micro với LBR chính, độ phủ sự kiện với điều kiện độ chính xác theo giao nhau không dưới 0,6 với LBR ứng dụng.
- Bước 4: học lại bộ tinh chỉnh và bộ chấm lại trên cả bốn phần, áp lên phần $k$ với ngưỡng $t$ vừa chọn.

Lặp lại cho $k = 1, \dots, 5$ cho ra dự đoán ngoài mẫu của LBR trên đủ 564 bản ghi, so được trực tiếp với hệ cơ sở bằng bootstrap ghép cặp. Ngưỡng chọn ở năm phần của LBR chính nằm trong khoảng 0,005 đến 0,03: bộ chấm lại cho điểm rất lệch về hai phía, nên ngưỡng thấp vẫn loại được phần lớn hộp sai. Mô hình dùng trong ứng dụng (bước N6) được học theo đúng quy trình trên với cả năm phần, ghi mã băm SHA-256 vào manifest; khi nạp, hệ thống từ chối tệp có mã băm khác.

### Ba cấu hình và đóng góp của từng thành phần

Nhóm so ba cấu hình theo luật ghi trước: LBR bản 1 (chỉ tinh chỉnh biên, giữ hộp theo điểm cSEBB với ngưỡng $\lambda$ chọn trong 8 giá trị từ 0,5 đến 0,95), LBR chính (tinh chỉnh biên và chấm lại), và LBR ứng dụng. ⟪tbl:lbrablation⟫ cho thấy cả hai thành phần đều có ích: riêng việc dời biên tăng F1 micro ngoài mẫu 0,0701, thêm bộ chấm lại tăng tiếp lên tổng cộng 0,0990, cả hai có khoảng tin cậy nằm hẳn trên 0. Theo luật, LBR chính được chọn vì F1 micro cao nhất và hơn LBR bản 1 quá 0,005. Để kiểm LBR có chỉ khớp với một mô hình cụ thể hay không, nhóm áp LBR học trên dự đoán của hệ cơ sở lên dự đoán của một tổ hợp 3 lần huấn luyện khác; mức tăng vẫn giữ (dòng cuối của bảng).

@@CAP:tbl:lbrablation|Đóng góp của từng thành phần LBR trên dự đoán ngoài mẫu (564 bản ghi)@@

@@COLWIDTHS:36,14,14,36@@

| Cấu hình | F1 micro | F1 macro | Hiệu micro [KTC 95%] |
|---|---|---|---|
| Hệ cơ sở (cSEBB, ngưỡng 0,9) | 0,2342 | 0,1797 | |
| LBR bản 1: chỉ tinh chỉnh biên | 0,3043 | 0,2343 | +0,0701 [+0,0496; +0,0896] |
| LBR chính: tinh chỉnh biên và chấm lại | 0,3332 | 0,2454 | +0,0990 [+0,0761; +0,1200] |
| LBR chính áp lên tổ hợp 3 lần huấn luyện | 0,3505 | 0,2622 | +0,1160 [+0,0933; +0,1373] |

@@NOTE:Nguồn: oof_selection_20261109_LBR.json. Hiệu của dòng cuối so với chính tổ hợp đó trước LBR (F1 micro 0,2344). Thiết kế LBR được thăm dò trên chính các dự đoán ngoài mẫu này, nên con số chính của LBR là kết quả trên tập kiểm tra ở Chương 6.@@

LBR ứng dụng dùng cùng bộ tinh chỉnh nhưng bộ chấm lại học theo tiêu chí giao nhau, và ngưỡng chọn cho độ phủ sự kiện cao nhất với độ chính xác theo giao nhau không dưới 0,6 (mục 2.2.3), tức ưu tiên không bỏ sót. LBR ứng dụng được đề ra sau khi xem kết quả chọn trên dự đoán ngoài mẫu, nên không dùng làm số chính; nó được khóa trước khi đo trên tập kiểm tra, là cấu hình của ứng dụng minh họa và được báo cạnh các hệ khác ở Câu hỏi nghiên cứu 2 và 3.

LBR có cái giá: dự đoán ngoài mẫu cho thấy LBR chính làm giảm F1 theo đoạn (0,7007 xuống 0,5684) và độ phủ sự kiện (0,5495 xuống 0,4866). Bộ chấm lại học theo tiêu chí biên chặt 0,2 s, nên nó bỏ cả những hộp đúng lớp nhưng biên chưa đủ khớp. Kết quả trên tập kiểm tra và phần thảo luận đánh đổi này ở Chương 6.

## Chức năng sinh mô tả

Bộ sinh mô tả chỉ nhận danh sách sự kiện, không nhận âm thanh hay thông tin bối cảnh. Mỗi mô tả phải thỏa ba ràng buộc, đều có kiểm thử tự động:

- G1: mọi nguồn âm được nhắc đều thuộc danh sách sự kiện.
- G2: mỗi lần nhắc đều gắn với một sự kiện làm bằng chứng.
- G3: không có từ về nguyên nhân, ý định, bối cảnh hay mức nguy hiểm, như *emergency*, *crime*, *intruder*.

Danh sách rỗng được mô tả là "không phát hiện sự kiện thuộc các lớp mục tiêu", không phải "bản ghi im lặng". ⟪fig:captionflow⟫ là năm bước của chức năng này trong ứng dụng (2.1 đến 2.5), cùng nhánh thí nghiệm của Câu hỏi nghiên cứu 2 không chạy trong ứng dụng.

@@DIAGRAM:captionflow@@

@@CAP:fig:captionflow|Các bước của chức năng sinh mô tả trong ứng dụng và nhánh thí nghiệm của Câu hỏi nghiên cứu 2@@

@@NOTE:Nguồn: ml/captioning (timeline.py, grouped.py, lexicon.py), ml/retrieval/document_builder.py, ml/configs/serving_caption.yaml.@@

### Chuẩn hóa dòng thời gian

Bước 2.1 kiểm từng sự kiện trước khi viết: lớp phải thuộc hệ lớp, $0 \le s < e \le D$, và điểm nằm trong $[0, 1]$. Sự kiện sai làm bước này dừng với lỗi, để một đầu ra SED hỏng không thành một mô tả trông như hợp lệ. Sự kiện được sắp theo lúc bắt đầu, lúc kết thúc, rồi tên lớp, và được đánh số ổn định. Bước này không gộp sự kiện, không đổi điểm và không suy thêm nhãn; gộp hay không là việc của bước ghép (mục 4.4 và 4.5).

### Từ điển và danh sách từ cấm

Mỗi lớp có một cụm từ chuẩn trong từ điển tiếng Anh và một cụm từ chuẩn trong từ điển tiếng Việt, ví dụ `birds` là "tiếng chim". Hai lớp gộp nhiều nguồn được viết theo đúng mức nhãn cho phép, không tách bằng suy đoán: `sirens_and_alarms` là "âm thanh giống còi hú hoặc chuông báo động", `thunder_fireworks_gunshot` là "âm thanh dạng xung giống tiếng sấm, pháo hoa hoặc tiếng súng". Từ điển tiếng Anh còn có cụm từ đồng nghĩa (318 mẫu khớp) để bộ chấm của Câu hỏi nghiên cứu 2 nhận ra lớp trong câu do mô hình ngôn ngữ viết. Danh sách từ cấm của G3 có 23 từ tiếng Anh và một danh sách tương ứng tiếng Việt (ví dụ "khẩn cấp", "tội phạm", "nguy hiểm", "cảnh báo"). Từ điển tiếng Việt nằm ở tệp riêng và so khớp giữ nguyên dấu, vì bỏ dấu có thể khiến bộ kiểm G3 khớp nhầm, chẳng hạn "tới phạm vi" thành "tội phạm".

### Sinh mô tả theo mẫu, gộp theo lớp

Bước 2.2 sinh mô tả bằng mẫu câu cố định. Mẫu dùng cho Câu hỏi nghiên cứu 2 viết một câu cho mỗi sự kiện, ví dụ "Có thể nghe thấy tiếng chim từ 0,0 đến 5,2 giây.". Với danh sách dày của LBR ứng dụng, cách này cho câu rất dài, nên ứng dụng dùng biến thể gộp theo lớp:

- Bước a: nhóm sự kiện theo lớp, các lớp xếp theo lần xuất hiện đầu tiên.
- Bước b: mỗi lớp viết một mệnh đề gồm nhãn, cụm từ của lớp, số lần xuất hiện nếu nhiều hơn một, lúc bắt đầu của sự kiện đầu và lúc kết thúc muộn nhất, ví dụ "Phát hiện: tiếng chim, 2 lần, 0,0–20,0 giây.".
- Bước c: nếu điểm cao nhất của mọi sự kiện thuộc lớp đó vẫn dưới ngưỡng $\theta$ = 0,4756, nhãn đổi thành "Có thể có (độ tin cậy thấp)". Ngưỡng này là phân vị 33,3% điểm sự kiện của LBR ứng dụng trên tập phát triển, ghi trong tệp cấu hình.
- Bước d: mỗi mệnh đề ghi lại mã của sự kiện đầu tiên thuộc lớp đó làm bằng chứng.

Mô tả tiếng Anh và tiếng Việt được sinh song song từ cùng dòng thời gian, mỗi thứ tiếng với từ điển riêng.

### Kiểm G1–G3 và dựng tài liệu truy hồi

Ở bước 2.3, mọi mô tả đi qua bộ kiểm từ cấm trước khi lưu; nếu có từ cấm, việc phân tích dừng với lỗi thay vì lưu mô tả. G1 và G2 đúng theo cấu tạo: mỗi mệnh đề sinh từ đúng một lớp có trong danh sách và mang mã sự kiện bằng chứng, lưu ở bảng nối mô tả với sự kiện (Chương 5). Bộ chấm của Câu hỏi nghiên cứu 2 vẫn kiểm lại cả ba ràng buộc trên toàn bộ tập đo.

Bước 2.4 ghép tài liệu truy hồi $d$ của bản ghi gồm ba phần: hai mô tả (tiếng Anh, tiếng Việt); bản tóm tắt sự kiện chuẩn, mỗi sự kiện một dòng "lớp, lúc bắt đầu–lúc kết thúc, điểm"; và một dòng tổng gồm độ dài bản ghi, số sự kiện, số nguồn âm chồng nhau nhiều nhất và danh sách lớp. Phần tóm tắt được giữ cạnh câu văn vì mô tả gộp không nêu thời điểm của từng sự kiện. Bước 2.5 nhúng $d$ bằng BGE-M3 thành vector 1024 chiều [@chen2024m3], rồi ghi bản ghi, sự kiện, mô tả, bằng chứng của mô tả và tài liệu có vector vào năm bảng trong một giao dịch: lỗi ở bất kỳ bảng nào làm cả lần ghi bị hoàn tác.

### Bốn cách sinh của Câu hỏi nghiên cứu 2

Câu hỏi nghiên cứu 2 so bốn cách sinh trên cùng một danh sách sự kiện, lặp lại cho cả bốn hệ SED:

- Theo mẫu: câu cố định điền từ danh sách sự kiện; bám sát theo thiết kế, dùng để kiểm tra bộ đo.
- Tự do: mô hình ngôn ngữ Qwen3.5-9B chạy trên máy bằng llama.cpp, viết không ràng buộc.
- Ràng buộc: cùng mô hình và lời nhắc, nhưng bị giới hạn bằng ngữ pháp (mục 2.7). Ngữ pháp chỉ cho phép một câu liệt kê một phần các sự kiện theo thứ tự thời gian, với tên nguồn âm lấy từ từ điển và thời điểm lấy đúng từ sự kiện; mô hình chỉ còn chọn nhắc sự kiện nào và dừng ở đâu.
- Ràng buộc + phủ: như trên, nhưng bắt buộc nhắc sự kiện đầu tiên của mỗi lớp, nên không bỏ sót lớp.

Ba cách dùng mô hình ngôn ngữ có chung lời nhắc: lời nhắc hệ thống yêu cầu "một câu mô tả ngắn bằng tiếng Anh", lời nhắc người dùng đưa độ dài bản ghi và danh sách sự kiện dạng JSON (JavaScript Object Notation). Mô hình là Qwen3.5-9B lượng tử 4 bit, chạy bằng llama.cpp với một luồng phục vụ, nhiệt độ 0 và hạt giống cố định, nên cùng đầu vào cho cùng câu. Ngữ pháp được sinh lại cho từng bản ghi. Với dòng thời gian gồm `birds` 0,0–5,2 s và `horn` 6,1–7,0 s, ngữ pháp của cách ràng buộc là:

- `root ::= (f0 | f1) "."`
- `f0 ::= "The sound of birds" verb " from 0.0 to 5.2 seconds" r1`
- `f1 ::= "The sound of horn" verb " from 6.1 to 7.0 seconds"`
- `r1 ::= (separator "the sound of horn" verb? " from 6.1 to 7.0 seconds")?`

trong đó `verb` chỉ là "can be heard" hoặc "can be detected", và `separator` là một trong năm liên từ cố định. Câu có thể bắt đầu ở sự kiện bất kỳ nhưng chỉ đi tới theo thứ tự thời gian, và mỗi sự kiện được nhắc tối đa một lần. Ở cách ràng buộc + phủ, `r1` bỏ dấu `?` cuối (không được bỏ qua `horn`) vì đó là sự kiện đầu tiên của lớp. Giới hạn số token được nâng theo độ dài câu dài nhất mà ngữ pháp cho phép, để câu không bị cắt giữa chừng.

Với ngữ pháp như trên, hai cách có ràng buộc không thể nhắc nguồn âm ngoài danh sách; điều đó đến từ cách xây dựng nên không cần đo. Điều đáng đo ở Câu hỏi nghiên cứu 2 là cái giá của ràng buộc (bỏ sót) và mức lệch của cách viết tự do. Câu của cách ràng buộc cũng gần như câu theo mẫu, nên ứng dụng dùng mô tả theo mẫu, vốn không có lỗi đo được và không tốn tính toán; trong hệ thống chạy thật, mô hình ngôn ngữ chỉ dùng để phân tích câu hỏi.

⟪fig:timeline⟫ quay lại bản ghi S-0009, đặt sự kiện theo nhãn gốc cạnh sự kiện do hệ mốc dự đoán. Mô tả sinh từ dự đoán là: *"The sound of jet aircrafts can be heard from 0.3 to 10.0 seconds, followed by the sound of birds from 10.0 to 29.2 seconds and the sound of birds from 90.0 to 108.8 seconds."* Câu hợp lệ theo G1–G3 vì mọi nguồn âm và mốc thời gian đều có sự kiện dự đoán tương ứng, nhưng so với nhãn gốc, nó đặt tiếng máy bay phản lực sai chỗ và bỏ qua bốn sự kiện.

![](report/figures/m05_dev_timeline.png){width=13cm}

@@CAP:fig:timeline|Sự kiện theo nhãn gốc và theo dự đoán của hệ mốc trên bản ghi S-0009 (tập phát triển)@@

@@NOTE:Nguồn: tệp mô tả của hệ mốc trên tập phát triển.@@

## Chức năng truy vấn: RAG trên kho sự kiện

Chức năng truy vấn là phần RAG của hệ thống. Theo Lewis và cộng sự (mục 2.6), RAG gồm ba khâu: truy hồi (R) lấy các mục liên quan từ một kho tri thức ngoài; ghép ngữ cảnh (A) đưa các mục đó cho bộ sinh; và sinh (G) viết câu trả lời chỉ dựa trên ngữ cảnh đã ghép. Ở đề tài, kho tri thức là kho sự kiện do hai chức năng trước tạo ra; khâu R là bước 3.4 đến 3.6, khâu A là bước 3.7, khâu G là bước 3.8 (⟪fig:ragflow⟫). Mô hình ngôn ngữ chỉ có mặt ở bước 3.2, để hiểu câu hỏi. Khâu G dùng mẫu câu cố định, không dùng mô hình ngôn ngữ; lý do và cái giá của lựa chọn này nằm ở cuối mục.

@@DIAGRAM:ragflow@@

@@CAP:fig:ragflow|Chức năng truy vấn theo ba khâu của RAG: truy hồi (R), ghép bằng chứng (A) và sinh câu trả lời (G)@@

@@NOTE:Nguồn: ml/retrieval (query_parser.py, store.py, fusion.py, answer.py) và services/api/app/retrieval.py.@@

### Kho tri thức

Mỗi bản ghi trong kho có các sự kiện (lớp, lúc bắt đầu, lúc kết thúc, điểm), hai mô tả, và tài liệu truy hồi $d$ kèm vector BGE-M3 1024 chiều (mục 4.6). Nhóm dùng PostgreSQL 16 với phần mở rộng pgvector, để bộ lọc, điều kiện thời gian và xếp hạng vector nằm trong một câu truy vấn SQL; vector được đánh chỉ mục HNSW (Hierarchical Navigable Small World) theo khoảng cách cosin. Mỗi hệ SED có một kho riêng cho tập phát triển và tập kiểm tra nhưng dùng chung bộ 100 câu truy vấn, nên so được giữa các hệ. Trong ứng dụng, kho chứa các bản ghi người dùng đã tải lên.

### Hiểu câu hỏi: từ câu tự nhiên thành bộ lọc

Bộ lọc $F$ có ba loại điều kiện, dùng riêng hoặc kết hợp: tập lớp phải có mặt (`classes_all`), ràng buộc thời lượng (một lớp có sự kiện dài hơn $m$ giây), và một điều kiện thời gian giữa hai lớp $a$, $b$ trong cùng bản ghi, kèm dung sai $\varepsilon$ (⟪fig:predicates⟫); một cặp thỏa within thì cũng thỏa overlaps. Mỗi điều kiện được viết một lần bằng SQL để truy hồi và một lần bằng Python để tính mức liên quan từ nhãn gốc; một kiểm thử bảo đảm hai cách viết cho cùng kết quả.

![](report/gon2_figures/n04_temporal_predicates.png){width=15.5cm}

@@CAP:fig:predicates|Bốn điều kiện thời gian giữa sự kiện a và sự kiện b, kèm công thức và ví dụ câu hỏi@@

@@NOTE:Nguồn: mã điều kiện thời gian của bộ truy hồi (dung sai mặc định 0). Mỗi cặp hộp trong hình được kiểm bằng chính hàm điều kiện đó.@@

Bộ phân tích câu hỏi (bước 3.2) chuyển câu tiếng Việt hoặc tiếng Anh thành $F$ dạng JSON bằng Qwen3.5-9B chạy trên máy. Lời nhắc gồm chỉ dẫn (chỉ trả JSON, chỉ dùng mã lớp và điều kiện trong danh sách, giữ đúng chiều "a trước b", dung sai bằng 0 nếu câu hỏi không nói) và bốn ví dụ mẫu, hai tiếng Anh, hai tiếng Việt. Đầu ra bị ràng buộc bởi một lược đồ JSON sinh tự động từ 21 lớp và bốn điều kiện, với nhiệt độ 0 và hạt giống cố định. Lược đồ bảo đảm hình thức (không thể tạo lớp hay điều kiện không tồn tại) nhưng không bảo đảm nghĩa: mô hình vẫn có thể đảo vai trò của $a$ và $b$. Vì vậy độ đúng của bộ phân tích được đo riêng, và ở bước 3.3 bộ lọc hiện thành thẻ trên giao diện để người dùng sửa trước khi truy vấn. Dịch vụ API kiểm lại mọi mã lớp trong $F$; lớp ngoài 21 lớp bị từ chối. Khi mô hình ngôn ngữ không chạy, API báo lỗi rõ và người dùng vẫn lọc tay được.

### Khâu R: truy hồi

Ở bước 3.4, câu hỏi được nhúng bằng BGE-M3 thành vector $\mathbf{v}_q$, cùng không gian với tài liệu, nên câu hỏi tiếng Việt tìm được tài liệu có mô tả tiếng Anh và ngược lại. Ở bước 3.5, một câu SQL duy nhất làm hai việc. Mệnh đề WHERE giữ các bản ghi thỏa mọi điều kiện của $F$: tập lớp của tài liệu chứa `classes_all`, và với điều kiện thời gian hay thời lượng, tồn tại sự kiện (hoặc cặp sự kiện $a$, $b$) trong bảng sự kiện thỏa điều kiện. Mệnh đề ORDER BY xếp các bản ghi còn lại theo khoảng cách cosin

$$\operatorname{dist}(q, d) = 1 - \frac{\mathbf{v}_q \cdot \mathbf{v}_d}{\lVert \mathbf{v}_q \rVert\, \lVert \mathbf{v}_d \rVert}$$

⟪eqno:cosine⟫

và lấy $k$ = 10 bản ghi đầu. Hệ thống có bốn chế độ truy hồi. Chế độ chỉ lọc trả các bản ghi thỏa mọi điều kiện, xếp theo lúc xuất hiện của lớp được hỏi. Chế độ chỉ ngữ nghĩa xếp hạng theo ⟪eq:cosine⟫, không lọc. Chế độ kết hợp lọc trước, rồi xếp hạng theo vector trong tập đã lọc. Chế độ bổ sung (bước 3.6, chế độ mặc định của ứng dụng) giữ nguyên danh sách của chế độ kết hợp, rồi lấp các chỗ còn trống cho đủ 10 kết quả bằng kết quả của chế độ chỉ ngữ nghĩa (⟪fig:backfill⟫). Kết quả lấp thêm được gắn nhãn "gần khớp, không thỏa bộ lọc" và không được dùng làm bằng chứng.

![](report/gon2_figures/n05_backfill_slots.png){width=15.5cm}

@@CAP:fig:backfill|Danh sách 10 kết quả của ba chế độ truy hồi khi chỉ có bốn bản ghi thỏa bộ lọc@@

@@NOTE:Ví dụ do nhóm dựng; hàng "Bổ sung" được tính bằng chính hàm bổ sung của bộ truy hồi.@@

Chế độ bổ sung xuất phát từ phân tích lỗi của ba chế độ đầu trên tập kiểm tra (Chương 6), nên định nghĩa của nó được ghi lại trước, kiểm trên tập phát triển, rồi mới đo trên tập kiểm tra đúng một lần.

### Khâu A: ghép bằng chứng

Bước 3.7 biến danh sách bản ghi thành ngữ cảnh cho khâu sinh. Với mỗi bản ghi theo thứ tự xếp hạng, hệ thống đọc các sự kiện đã lưu, kiểm lại $F$ bằng chính hàm điều kiện dùng để tính mức liên quan, rồi chọn đúng những sự kiện làm $F$ đúng:

- Với mỗi lớp trong `classes_all`: sự kiện sớm nhất của lớp đó.
- Với điều kiện thời gian: cặp $(a, b)$ đầu tiên theo thời gian thỏa điều kiện.
- Với ràng buộc thời lượng: sự kiện đầu tiên của lớp dài hơn $m$ giây.

Các sự kiện được bỏ trùng và xếp theo thời gian; mỗi sự kiện bằng chứng gồm mã bản ghi, mã sự kiện, lớp, lúc bắt đầu và lúc kết thúc. Bản ghi không thỏa $F$ (các kết quả lấp thêm) không có sự kiện bằng chứng nào.

### Khâu G: sinh câu trả lời có bằng chứng

Bước 3.8 viết câu trả lời bằng tiếng Việt hoặc tiếng Anh (theo ngôn ngữ của truy vấn, mặc định tiếng Việt) chỉ từ các sự kiện bằng chứng, theo mẫu cố định:

- Câu đếm: "{n} trong {k} kết quả đầu thoả bộ lọc.", với $k$ là số kết quả trả về, hoặc "Không bản ghi nào trong kho thoả bộ lọc đã áp dụng." khi không bản ghi nào thỏa.
- Tối đa ba câu trích dẫn, mỗi câu một bản ghi: "Trong {mã bản ghi}, {nguồn âm} ở {bắt đầu}–{kết thúc} giây, sau đó {nguồn âm} ở …", với tên nguồn âm lấy từ từ điển của mục 4.6.
- Nếu có kết quả lấp thêm: "Thêm {n} kết quả gần nghĩa nhưng không thoả bộ lọc: {các mã bản ghi}.", chỉ nêu tên, không khẳng định gì về lớp hay thời gian của chúng.

Câu trả lời đi kèm danh sách bằng chứng và bộ lọc đã áp, để giao diện cho người dùng bấm vào từng khoảng thời gian mà nghe lại. Cách sinh này bảo đảm bốn ràng buộc theo cấu tạo: mỗi câu trích dẫn nhắc lại một sự kiện bằng chứng (A1); không có kết quả thì bằng chứng rỗng và bộ lọc vẫn được trả về (A2); không có từ về nguyên nhân, ý định hay mức nguy hiểm, cùng danh sách từ cấm với mô tả (A3); và mọi bộ lọc đã áp được ghi kèm (A4). Khi đánh giá, một bộ kiểm độc lập đọc lại văn bản câu trả lời, tìm mọi cặp (lớp, khoảng thời gian) và đối chiếu với danh sách bằng chứng; số khẳng định thiếu bằng chứng được báo ở Chương 6.

Ví dụ sau là một lượt chạy thật trên ứng dụng minh họa ngày 03/10/2026 (chế độ kết hợp, $k$ = 5; ứng dụng khi đó phục vụ hệ mốc). Câu hỏi "Có tiếng người nói trước tiếng động cơ xe chạy không tải không?" được bộ phân tích đổi thành điều kiện thời gian before với $a$ = `voices`, $b$ = `vehicle_idling`, dung sai 0. Câu SQL trả về một bản ghi thỏa điều kiện. Khâu A chọn hai sự kiện của bản ghi đó, tiếng người nói ở 18,16–19,36 s và động cơ xe chạy không tải ở 119,52–130,72 s. Khâu G viết: "1 trong 1 kết quả đầu thoả bộ lọc. Trong upload:caf44de3…, tiếng người nói ở 18,2–19,4 giây, sau đó tiếng động cơ xe chạy không tải ở 119,5–130,7 giây." (mã bản ghi được rút gọn ở đây).

### Vì sao khâu G không dùng mô hình ngôn ngữ

RAG kinh điển dùng một mô hình sinh nơ-ron ở khâu G. Đề tài cố ý thay bằng mẫu câu, vì ba lý do. Thứ nhất, mọi khẳng định trong câu trả lời phải truy được về một sự kiện, và mẫu câu bảo đảm điều đó theo cấu tạo; đo trên tập kiểm tra, số khẳng định thiếu bằng chứng bằng 0 ở mọi cấu hình (Chương 6). Thứ hai, thí nghiệm của Câu hỏi nghiên cứu 2 cho thấy khi bị ràng buộc đủ chặt để không nói sai, mô hình ngôn ngữ viết gần như câu theo mẫu, còn khi viết tự do thì có thể thêm bối cảnh và nguồn âm không có trong danh sách. Thứ ba, mẫu câu không cần GPU và cho cùng kết quả mỗi lần chạy. Cái giá là câu trả lời cứng và không trả lời được câu hỏi ngoài ba loại điều kiện; báo cáo ghi điều này ở phần hạn chế (Chương 7). Vì vậy báo cáo gọi chức năng này là RAG trên dòng thời gian sự kiện, với bộ sinh câu trả lời ràng buộc vào bằng chứng.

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

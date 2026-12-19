# CƠ SỞ LÝ THUYẾT

## Phát hiện sự kiện âm thanh

Phát hiện sự kiện âm thanh (SED) trả lời câu hỏi "cái gì xảy ra và khi nào" [@mesaros2021tutorial]. Với bản ghi S-0009 ở ⟪fig:problem⟫, đầu ra là một danh sách đoạn, mỗi đoạn có tên lớp, lúc bắt đầu và lúc kết thúc. Nhiều nguồn có thể vang cùng lúc, nên SED đa âm gán nhiều nhãn cho cùng một khung thời gian.

Nhãn mạnh ghi khoảng thời gian của từng sự kiện; nhãn yếu chỉ cho biết lớp nào có mặt [@mesaros2021tutorial]. Nhãn mạnh tốn công hơn nhiều, vì biên của âm thanh môi trường thường mờ: tiếng xe to dần rồi nhỏ dần chứ không bật tắt. DataSEC có nhãn theo đoạn, DataSED có nhãn mạnh [@fredianelli2025environmental].

Đầu vào của mô hình là phổ log-mel, một "ảnh" thời gian–tần số của tín hiệu (hàng giữa của ⟪fig:problem⟫). Kiến trúc hay dùng là mạng tích chập hồi quy (Convolutional Recurrent Neural Network – CRNN) [@mesaros2021tutorial]. Phần mạng nơ-ron tích chập (Convolutional Neural Network – CNN) đọc ảnh phổ; phần hồi quy, trong SED v1 và SED v2 của đề tài là mạng hồi quy có cổng hai chiều (Bidirectional Gated Recurrent Unit – BiGRU), theo dõi diễn biến theo thời gian. Bộ mã hóa Frame-MobileNet của hệ cơ sở (Chương 4) không có phần hồi quy. Mô hình cho ra xác suất của từng lớp tại từng khung, và chuỗi xác suất phải qua bước ghép (mục 2.3) mới thành sự kiện.

## Các chỉ số đánh giá

Mục này định nghĩa các chỉ số của Chương 6 với đúng tham số trong mã đánh giá. Gọi số sự kiện phát hiện đúng (True Positive – TP), báo nhầm (False Positive – FP) và bỏ sót (False Negative – FN) là $TP$, $FP$, $FN$. Độ chính xác (*precision*) cho biết trong những gì hệ báo có bao nhiêu là thật; độ đầy đủ (*recall*) cho biết trong những gì có thật hệ tìm được bao nhiêu:

$$P = \frac{TP}{TP+FP}, \qquad R = \frac{TP}{TP+FN}, \qquad F_1 = \frac{2PR}{P+R}$$

⟪eqno:f1⟫

Các chỉ số dưới đây khác nhau ở chỗ thế nào thì được tính là một lần đúng.

### F1 theo đoạn

F1 theo đoạn chia trục thời gian thành các đoạn 1 s và hỏi, với từng đoạn và từng lớp, lớp đó có mặt hay không; $TP$, $FP$, $FN$ được đếm trên các cặp (đoạn, lớp) [@mesaros2016metrics]. Chỉ số này không phạt lệch biên dưới 1 s. Đề tài tính nó bằng thư viện `sed_eval`.

### F1 theo sự kiện, micro và macro

F1 theo sự kiện đòi mỗi sự kiện dự đoán khớp một sự kiện thật cùng lớp [@mesaros2016metrics]. Lúc bắt đầu chỉ được lệch tối đa một dung sai (*collar*) $\tau = 0{,}2$ s; lúc kết thúc được lệch nhiều hơn khi sự kiện dài:

$$\Delta_{off} \le \max\left(\tau,\ \rho \cdot L_{ref}\right), \qquad \tau = 0{,}2\ \text{s},\ \rho = 0{,}2$$

⟪eqno:collar⟫

với $L_{ref}$ là độ dài sự kiện thật; sự kiện dài 6 s vì vậy có dung sai cuối 1,2 s. Đây là chỉ số chính của phần phát hiện. Cách micro cộng dồn $TP$, $FP$, $FN$ của mọi lớp rồi mới tính F1, nên lớp nhiều sự kiện chi phối kết quả. Cách macro lấy trung bình F1 của từng lớp, nên lớp hiếm có trọng số ngang lớp phổ biến [@mesaros2016metrics]:

$$F_1^{micro} = F_1\Big(\sum_c TP_c,\ \sum_c FP_c,\ \sum_c FN_c\Big), \qquad F_1^{macro} = \frac{1}{|\mathcal{C}|}\sum_{c \in \mathcal{C}} F_{1,c}$$

⟪eqno:micromacro⟫

Theo quy ước của `sed_eval`, lớp mà hệ không dự đoán lần nào không có F1 xác định và bị bỏ khỏi trung bình macro. Báo cáo nêu cả hai số. Việc chọn hệ thống dùng micro, vì luật chọn đã ghi trước bằng micro và micro ít dao động hơn trên tập phát triển nhỏ.

### Chỉ số theo giao nhau và PSDS

Với giám sát môi trường, câu hỏi "sự kiện có được phát hiện không" nhiều khi quan trọng hơn biên chính xác. Bilen và cộng sự đề xuất ba tiêu chí theo mức chồng lấp thời gian [@bilen2020psds]. Theo tiêu chí phát hiện (Detection Tolerance Criterion – DTC), một dự đoán là đúng khi ít nhất tỷ lệ $\rho_{DTC}$ thời lượng của nó nằm trên sự kiện thật cùng lớp. Theo tiêu chí phủ nhãn (Ground Truth intersection Criterion – GTC), một sự kiện thật được tính là đã phát hiện khi các dự đoán cùng lớp phủ ít nhất $\rho_{GTC}$ thời lượng của nó. Theo tiêu chí nhầm lớp (Cross-Trigger Tolerance Criterion – CTTC), dự đoán sai lớp chồng lên sự kiện lớp khác ít nhất $\rho_{CTTC}$ bị tính là nhầm lớp. Với $\rho_{DTC} = \rho_{GTC} = 0{,}1$ và $\rho_{CTTC} = 0{,}3$, đề tài tính hai chỉ số tại một ngưỡng:

$$C = \frac{N_{GTC}}{N_{ref}}, \qquad P_{\cap} = \frac{N_{GTC}}{N_{GTC} + N_{\neg DTC}}$$

⟪eqno:intersection⟫

trong đó $N_{ref}$ là số sự kiện thật, $N_{GTC}$ là số sự kiện thật đạt GTC và $N_{\neg DTC}$ là số dự đoán không đạt DTC, kể cả dự đoán nhầm lớp. $C$ là độ phủ sự kiện, khái niệm trung tâm của luận điểm (Chương 1); $P_{\cap}$ là độ chính xác theo giao nhau.

⟪fig:metricconcept⟫ so hai cách chấm trên một sự kiện dài 6 s. F1 theo sự kiện chỉ nhận dự đoán A (lệch đầu 0,15 s, lệch cuối 0,4 s). Dự đoán B bắt đầu muộn 0,7 s nên bị tính một lần bỏ sót cộng một lần báo nhầm, dù nó phủ gần hết sự kiện; dự đoán C bị cắt làm hai hộp, không hộp nào khớp biên. Độ phủ nhận cả A, B và C; chỉ D, không có hộp nào, bị cả hai cách chấm coi là bỏ sót. Hai hệ vì vậy có thể xếp hạng ngược nhau theo hai thước đo, như LBR chính và hệ cơ sở ở Chương 6.

![](report/gon2_figures/n02_metric_concept.png){width=15.5cm}

@@CAP:fig:metricconcept|Một sự kiện thật dài 6 s và bốn dự đoán giả định, chấm theo F1 theo sự kiện và theo độ phủ sự kiện@@

@@NOTE:Ví dụ do nhóm dựng. Kết luận "khớp" và "được phủ" được tính bằng chính mã đánh giá của hệ thống (thư viện `sed_eval` và `psds_eval`) với tham số ở mục 2.2.2 và 2.2.3.@@

Điểm phát hiện âm thanh đa âm (Polyphonic Sound Detection Score – PSDS) không gắn với một ngưỡng mà quét cả dải ngưỡng [@bilen2020psds]. Ở mỗi ngưỡng, nó lấy tỷ lệ sự kiện được phát hiện của từng lớp và số báo nhầm mỗi giờ $e$, trong đó phần nhầm lớp được nhân trọng số $\alpha_{CT}$. PSDS là diện tích dưới đường cong đó đến $e_{max}$, chuẩn hóa về $[0, 1]$:

$$\text{PSDS} = \frac{1}{e_{max}} \int_0^{e_{max}} \Big(\mu_{TPR}(e) - \alpha_{ST}\, \sigma_{TPR}(e)\Big)\, de$$

⟪eqno:psds⟫

với $\mu_{TPR}$ và $\sigma_{TPR}$ là trung bình và độ lệch chuẩn giữa các lớp; số hạng thứ hai phạt hệ chỉ tốt ở vài lớp. PSDS-1 nhấn mạnh định vị đúng thời điểm ($\rho_{DTC} = \rho_{GTC} = 0{,}7$, $\alpha_{CT} = 0$). PSDS-2 nhấn mạnh việc tránh nhầm lớp ($\rho_{DTC} = \rho_{GTC} = 0{,}1$, $\rho_{CTTC} = 0{,}3$, $\alpha_{CT} = 0{,}5$). Cả hai dùng $\alpha_{ST} = 1$ và $e_{max} = 100$. Hai hệ chỉ so được PSDS khi tính trên cùng một lưới ngưỡng.

### Chỉ số phân loại

Mô hình phân loại trên DataSEC được đo bằng tỷ lệ phân loại đúng (*accuracy*) và F1 macro trên 22 lớp cấp trên và 28 lớp con. Tỷ lệ nhất quán là tỷ lệ mẫu có lớp con dự đoán nằm trong lớp cấp trên dự đoán. Sai số hiệu chuẩn kỳ vọng (Expected Calibration Error – ECE) đo độ tin cậy của xác suất: mô hình hiệu chuẩn tốt mà báo "chắc 80%" thì đúng khoảng 80% số lần. ECE chia dự đoán vào $B = 15$ khoảng theo độ tin cậy rồi lấy trung bình có trọng số của độ lệch giữa tỷ lệ đúng và độ tin cậy trong từng khoảng:

$$\text{ECE} = \sum_{b=1}^{B} \frac{|B_b|}{N} \,\big|\operatorname{acc}(B_b) - \operatorname{conf}(B_b)\big|$$

⟪eqno:ece⟫

Hiệu chuẩn nhiệt độ chia logit cho một hằng số $T$ chọn trên tập phát triển; cách này không đổi thứ hạng dự đoán.

### Chỉ số bám sát của mô tả

Mô tả được chấm ở hai mức. So với danh sách sự kiện dự đoán mà bộ sinh nhận được, phép chấm đo lỗi của riêng bộ sinh; so với nhãn gốc của bản ghi, nó đo độ đúng với âm thanh thật. Gọi $\mathcal{M}$ là các lần nhắc nguồn âm trong một mô tả, tìm bằng từ điển cụm từ, và $\mathcal{C}$ là tập lớp trong danh sách sự kiện. Tỷ lệ ảo giác $H$ và tỷ lệ bỏ sót $O$ của một mô tả là

$$H = 1 - \frac{|\{m \in \mathcal{M} : \text{lớp}(m) \in \mathcal{C}\}|}{|\mathcal{M}|}, \qquad O = 1 - \frac{|\{c \in \mathcal{C} : c \text{ được nhắc}\}|}{|\mathcal{C}|}$$

⟪eqno:halluc⟫

với $H = 0$ khi mô tả không nhắc nguồn âm nào và $O = 0$ khi danh sách rỗng; số báo cáo là trung bình trên các bản ghi. Nếu danh sách có tiếng chim và tiếng còi báo động mà mô tả viết "tiếng chim hót, rồi một chiếc xe chạy qua", thì "xe" là ảo giác và tiếng còi báo động bị bỏ sót.

Thêm bối cảnh (như "một buổi sáng yên bình") và dùng từ cấm G3 (như "nguy hiểm", Chương 4) là cờ theo từng mô tả; gọi tên quá cụ thể là tỷ lệ lần nhắc dùng tên cụ thể hơn lớp (như "tiếng súng" khi lớp chỉ là `thunder_fireworks_gunshot`, tức sấm, pháo hoa hoặc súng). Độ phủ bằng chứng là tỷ lệ lần nhắc có sự kiện làm bằng chứng; độ đúng thứ tự là tỷ lệ cặp lần nhắc có thứ tự trong câu khớp thứ tự thời gian. BLEU-4 (Bilingual Evaluation Understudy) và CIDEr (Consensus-based Image Description Evaluation) đếm cụm từ trùng câu mẫu, nên chỉ đo độ giống câu mẫu.

### Chỉ số truy hồi và câu trả lời

Với câu truy vấn $q$, gọi $R_q$ là tập bản ghi liên quan, tính từ nhãn gốc theo đúng nghĩa của bộ lọc, và $r_i$ là bản ghi xếp thứ $i$. Lợi ích tích lũy chiết khấu chuẩn hóa (normalized Discounted Cumulative Gain – nDCG) ở 10 kết quả đầu là

$$\text{nDCG@}10 = \frac{\sum_{i=1}^{10}\mathbb{1}[r_i \in R_q]/\log_2(i+1)}{\sum_{i=1}^{\min(|R_q|,10)}1/\log_2(i+1)}$$

⟪eqno:ndcg⟫

Chỉ số bằng 1 khi các vị trí đầu đều là bản ghi liên quan, và chỉ tính trên câu truy vấn có ít nhất một bản ghi liên quan. Độ đúng bộ lọc là tỷ lệ kết quả thỏa mọi điều kiện của câu truy vấn trên sự kiện đã lưu. Với câu trả lời, đề tài đo tỷ lệ khẳng định thiếu bằng chứng (nhắc nguồn âm không có trong bằng chứng), số câu có trả lời (có ít nhất một bằng chứng) và tỷ lệ trích đúng nhãn gốc (tỷ lệ bản ghi được trích thật sự liên quan).

### Chỉ số của bộ phân tích câu hỏi

Bộ phân tích câu hỏi đổi câu tự nhiên thành bộ lọc. Tỷ lệ hợp lược đồ là tỷ lệ đầu ra đọc được theo lược đồ bộ lọc; tỷ lệ đúng hoàn toàn là tỷ lệ câu có bộ lọc trùng khít bộ lọc chuẩn. Độ chính xác và độ đầy đủ theo lớp so tập lớp sinh ra với tập lớp chuẩn; độ đúng điều kiện thời gian chỉ tính trên câu có điều kiện thời gian.

### Khoảng tin cậy và kiểm định

Để so hai hệ $A$ và $B$ trên cùng $n$ bản ghi, đề tài dùng bootstrap ghép cặp theo bản ghi. Mỗi lần lặp lấy có hoàn lại $n$ bản ghi, cộng dồn $TP$, $FP$, $FN$ của từng hệ trên mẫu đó rồi tính

$$\Delta^{*} = F_1^{micro}(B^{*}) - F_1^{micro}(A^{*})$$

⟪eqno:bootstrap⟫

Sau 1.000 lần lặp, khoảng tin cậy 95% (KTC 95%) là phân vị 2,5% và 97,5% của các $\Delta^{*}$. Lấy mẫu theo bản ghi vì các sự kiện trong một bản ghi phụ thuộc nhau; với truy hồi, đơn vị là câu truy vấn. Dùng cùng một mẫu cho cả hai hệ loại phần dao động do độ khó riêng của từng bản ghi. Khi so hai nhóm lần huấn luyện (ví dụ ba lần chạy của nhánh B với ba lần của nhánh C), đề tài dùng kiểm định t Welch; khi so thứ hạng ứng viên giữa hai tập, dùng hệ số tương quan hạng Spearman $\rho$. Các khoảng tin cậy không hiệu chỉnh cho việc so nhiều lần. Hiệu có khoảng tin cậy chứa 0, hoặc nhỏ hơn độ dao động giữa các lần huấn luyện, không được gọi là cải thiện.

### Độ trễ

Độ trễ là thời gian từ lúc tải tệp lên đến lúc có kết quả. Hệ số thời gian thực là thời gian xử lý chia cho độ dài âm thanh; nhỏ hơn 1 nghĩa là xử lý nhanh hơn thời gian thật. Báo cáo nêu trung vị và phân vị 95%; với 10 lần đo, phân vị 95% gần như là giá trị lớn nhất.

## Từ xác suất đến sự kiện

Cách ghép thông thường làm mượt chuỗi xác suất bằng lọc trung vị, so với ngưỡng $\theta_c$ của từng lớp, nối các khoảng trống ngắn rồi bỏ các đoạn quá ngắn. Giới hạn độ dài được suy từ nhãn của tập huấn luyện, vì suy từ chính tập đang chấm là một dạng rò rỉ khó thấy. Ebbers và cộng sự chỉ ra rằng khi đó ngưỡng quyết định luôn cả biên: ngưỡng càng cao, lúc bắt đầu càng bị đẩy về chỗ xác suất vượt ngưỡng thay vì chỗ xác suất bắt đầu tăng [@ebbers2024sound]. Hộp bao sự kiện âm thanh (Sound Event Bounding Boxes – SEBB) của họ tách hai việc: ngưỡng chỉ quyết định giữ hay bỏ sự kiện, còn biến thể cSEBB (change-detection-based SEBB) đặt biên tại điểm xác suất đổi hướng. Trên 13 hệ thống của thử thách phát hiện và phân loại cảnh, sự kiện âm thanh (Detection and Classification of Acoustic Scenes and Events – DCASE) năm 2023, cSEBB tăng trung bình 4,1 điểm PSDS-1 và 3,4 điểm F1 so với lọc trung vị [@ebbers2024sound]. Số đó đo trên dữ liệu khác, nên nhóm thử lại cSEBB trên tập phát triển trước khi dùng.

Schmid và cộng sự thì thêm vào mô hình các bộ phận học riêng lúc bắt đầu và lúc kết thúc, nâng PSDS-1 của một mô hình CRNN trên AudioSet-Strong từ 41,1 lên 48,0 [@schmid2026boundary]; cách này phải huấn luyện lại mô hình. LBR của khóa luận (Chương 4) học sửa biên sau mô hình, trên xác suất đã có.

## Học chuyển giao

Học chuyển giao lấy mô hình đã học trên dữ liệu lớn rồi huấn luyện tiếp trên dữ liệu nhỏ. Kong và cộng sự công bố họ mạng nơ-ron âm thanh tiền huấn luyện (Pretrained Audio Neural Networks – PANNs), học trên AudioSet (hơn 5.000 giờ, 527 lớp) [@kong2020panns]. Mạng tích chập 14 lớp CNN14 của họ là điểm xuất phát của nhánh B và C. Các phép gộp (*pooling*) trong mạng làm giảm độ phân giải thời gian, và Chương 6 cho thấy điều này đặt giới hạn trên cho F1 theo sự kiện.

Schmid và cộng sự tiền huấn luyện mô hình trên nhãn theo khung của AudioSet Strong, cho đầu ra mỗi 40 ms. Trên bộ dữ liệu DESED (Domestic Environment Sound Event Detection Dataset), chỉ học thêm một lớp tuyến tính trên bộ mã hóa đóng băng đã đạt PSDS-1 từ 45,4 đến 49,2, gần với huấn luyện tiếp toàn bộ (47,6 đến 49,2) [@schmid2025effective]. Nhóm vì vậy thử hai bộ mã hóa có trọng số công bố trong kho mã của bài: BEATs (Bidirectional Encoder representation from Audio Transformers), một mô hình tự giám sát [@chen2022beats], và Frame-MobileNet của Morocutti và cộng sự [@morocutti2025tradeoffs]. Các số trên đo trên DESED, nên chỉ là lý do để thử. Khi huấn luyện, nhóm dùng Mixup, tức trộn hai mẫu và nhãn của chúng theo cùng tỷ lệ [@zhang2018mixup], và FilterAugment, tức nhân trọng số ngẫu nhiên lên các dải tần để mô phỏng các môi trường âm học khác nhau [@nam2022filteraugment].

Chuyển giao chỉ có nghĩa khi dữ liệu kiểm tra không nằm trong dữ liệu tiền huấn luyện. Một phần âm thanh của DataSEC và DataSED lấy từ Freesound và AudioSet [@fredianelli2025environmental], nên hai bộ có thể chung bản ghi gốc (Chương 3 kiểm điều này), và mô hình tiền huấn luyện trên AudioSet có thể đã nghe một phần âm thanh gốc. Rủi ro sau không định lượng được vì danh sách nguồn không được công bố.

## Mô tả bám sát sự kiện và ảo giác

Ji và cộng sự định nghĩa ảo giác trong sinh văn bản là nội dung "vô nghĩa hoặc không trung thành với nguồn được cung cấp" [@ji2023hallucination]. Ở đề tài, nguồn là danh sách sự kiện, nên ảo giác được định nghĩa hẹp và kiểm bằng máy (mục 2.2.5). ECHO (Evaluation of Caption Hallucination in audiO) đếm đối tượng được nhắc mà không có trong nhãn, nhưng không xét thời gian hay thứ tự [@kuan2024echo]; bộ mô tả kèm mốc thời gian TAC (Timestamped Audio Captioner) đo ảo giác bằng một mô hình chấm độ khớp âm thanh–văn bản [@kumar2026tac]. Chỉ số của nhóm so mô tả với dòng thời gian sự kiện bằng luật kiểm được; báo cáo gọi đó là áp dụng và mở rộng.

## Truy hồi và RAG

RAG của Lewis và cộng sự ghép một bộ truy hồi với một bộ sinh [@lewis2020rag]. Với câu hỏi $q$, bộ truy hồi $p_\eta$ chọn $k$ mục $z$ liên quan nhất từ một kho dữ liệu ngoài, rồi bộ sinh $p_\theta$ viết câu trả lời $y$ dựa trên $q$ và các mục đó:

$$p(y \mid q) \approx \sum_{z \in Z_k(q)} p_\eta(z \mid q)\, p_\theta(y \mid q, z)$$

⟪eqno:rag⟫

trong đó $Z_k(q)$ là $k$ mục có $p_\eta(z \mid q)$ lớn nhất. Có thể tách RAG thành ba khâu: truy hồi (R, *retrieval*) chọn mục từ kho; ghép ngữ cảnh (A, *augmentation*) đưa các mục đã chọn vào đầu vào của bộ sinh; và sinh (G, *generation*) viết câu trả lời chỉ dựa trên ngữ cảnh đó. Nhờ khâu R, câu trả lời dựa vào dữ liệu trong kho thay vì vào những gì mô hình đã nhớ khi huấn luyện. ⟪tbl:ragcompare⟫ đặt cách đề tài cài đặt từng khâu cạnh RAG kinh điển.

@@CAP:tbl:ragcompare|RAG kinh điển và RAG trên dòng thời gian sự kiện của đề tài@@

@@COLWIDTHS:20,36,44@@

| Thành phần | RAG kinh điển | Đề tài (mục 4.7) |
|---|---|---|
| Kho dữ liệu | Các đoạn văn bản (Wikipedia) | Sự kiện có cấu trúc (lớp, thời điểm, điểm) và tài liệu mô tả của từng bản ghi |
| R: truy hồi | Bộ truy hồi vector, lấy $k$ đoạn gần nhất | Lọc cứng trong SQL (lớp, thời lượng, điều kiện thời gian giữa hai sự kiện), rồi xếp hạng theo vector của mô hình nhúng |
| A: ghép ngữ cảnh | Nối các đoạn đã truy hồi vào đầu vào của bộ sinh | Chọn đúng những sự kiện làm bộ lọc đúng, làm bằng chứng |
| G: sinh | Mô hình sinh nơ-ron (BART) | Mẫu câu cố định, mỗi câu nhắc lại một sự kiện bằng chứng |
| Mô hình ngôn ngữ | Là bộ sinh | Chỉ đổi câu hỏi thành bộ lọc; không viết câu trả lời |
| Kiểm khẳng định | Không có | Đếm khẳng định không có sự kiện bằng chứng (mục 2.2.6) |

@@NOTE:Nguồn: cột RAG kinh điển theo Lewis và cộng sự [@lewis2020rag]; cột đề tài theo mã của bộ truy hồi và bộ trả lời.@@

Như vậy hệ thống có đủ ba khâu R, A, G của RAG. Khác ở khâu G: nhóm dùng mẫu câu thay cho mô hình sinh, để mọi khẳng định trong câu trả lời truy được về một sự kiện; lý do và cái giá của lựa chọn này nằm ở mục 4.7. Ở đề tài, kho là các sự kiện có cấu trúc, và câu trả lời bắt buộc kèm bằng chứng gồm mã bản ghi và khoảng thời gian. Mô hình nhúng đa ngữ BGE-M3 (BAAI General Embedding, Multi-Linguality, Multi-Functionality, Multi-Granularity), hỗ trợ hơn 100 ngôn ngữ, cho câu hỏi tiếng Việt và tiếng Anh dùng chung một kho [@chen2024m3]. Tìm theo vector không bảo đảm điều kiện cứng như "dài hơn 30 giây" hay "tiếng kính vỡ trước tiếng còi", nên nhóm lọc theo các điều kiện đó trong cơ sở dữ liệu trước rồi mới xếp hạng theo vector.

Hệ gần nhất là LA-RAG (Long Audio Retrieval-Augmented Generation): nó lưu sự kiện có mốc thời gian của âm thanh dài trong cơ sở dữ liệu SQL, đổi biểu thức như "trước buổi trưa" thành cửa sổ thời gian và lọc trước khi để mô hình ngôn ngữ trả lời [@hegde2026larag]. Nhóm không thấy trong đó điều kiện quan hệ giữa hai sự kiện (trước, sau, chồng nhau, nằm trong); đề tài bổ sung bốn điều kiện loại này.

## Hai kỹ thuật dùng trong hệ thống

Kỹ thuật thứ nhất là giải mã có ràng buộc bằng ngữ pháp. Mô hình ngôn ngữ sinh từng token $y_t$ theo phân phối $p(y_t \mid y_{<t}, x)$. Giải mã có ràng buộc chỉ giữ những token mà sau khi thêm vào, chuỗi vẫn là phần đầu của một câu thuộc ngôn ngữ $L(G)$ của ngữ pháp $G$:

$$p_G(y_t \mid y_{<t}, x) \propto p(y_t \mid y_{<t}, x)\cdot \mathbb{1}\big[\,y_{\le t} \in \operatorname{prefix}(L(G))\,\big]$$

⟪eqno:constrained⟫

Phần mềm llama.cpp cài đặt cơ chế này bằng ngữ pháp dạng GBNF (GGML Backus–Naur Form), sinh lại cho từng bản ghi từ danh sách sự kiện, nên mô hình chỉ nhắc được các lớp có trong danh sách, theo thứ tự thời gian, và điều kiện ⟪eq:grounding⟫ đúng ngay từ cấu tạo. Cái giá là câu văn bị bó hẹp và có thể bỏ sót khi danh sách dài.

Kỹ thuật thứ hai là cây tăng cường gradient kết hợp học chéo. Mô hình tăng cường gradient là tổng $F_M(x) = \sum_{m=1}^{M} \nu\, h_m(x)$, trong đó mỗi cây quyết định $h_m$ học sửa phần sai còn lại của $F_{m-1}$ và $\nu$ là hệ số học; LBR dùng bản cài đặt của scikit-learn. Vì mô hình được học và áp trên cùng dữ liệu, nhóm dùng học chéo (*cross-fit*): chia bản ghi thành $K$ phần, mô hình áp cho phần $k$ chỉ học trên $K-1$ phần còn lại, nên nhãn của một phần không lọt vào mô hình chấm chính phần đó.

## Vị trí của đề tài

Bài mô tả DataSED không báo mô hình cơ sở nào [@fredianelli2025environmental], và trong phạm vi tra cứu, nhóm không thấy công trình nào báo kết quả SED theo sự kiện trên DataSED. Từng thành phần của hệ thống đều đã có nền, kể cả kiểm tra trùng lặp dữ liệu: Weck và Serra dùng dấu vân âm thanh để tìm bản trùng giữa tập huấn luyện và tập đánh giá, và chỉ ra điểm truy hồi bị thổi phồng [@weck2023leakage]; Wijngaard và cộng sự đo mức chồng lấn giữa nhiều bộ dữ liệu âm thanh–ngôn ngữ [@wijngaard2025survey]. Phần riêng của đề tài là ghép các thành phần đó thành một hệ thống kiểm chứng được, trong đó mọi câu trả lời truy được về bản ghi và khoảng thời gian. Mọi nguồn trích trong chương được nhóm đọc toàn văn; phạm vi tra cứu ở mức khóa luận, không phải tổng quan hệ thống đầy đủ.

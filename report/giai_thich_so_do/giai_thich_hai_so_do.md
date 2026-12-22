---
title: "Giải thích hai sơ đồ của hệ thống"
subtitle: "Hình 1.2 (tổng quan hệ thống) và Hình 4.1 (chuỗi phép tính): từng ô, đầu vào, đầu ra, ví dụ chạy thật"
date: "22/12/2026"
toc-title: "Mục lục"
---

# Cách đọc tài liệu này

Báo cáo v3 có hai hình chính về hệ thống. Hai hình trả lời hai câu hỏi khác nhau:

| Hình | Trả lời câu hỏi | Mức chi tiết |
|---|---|---|
| Hình 1.2, Tổng quan hệ thống (`o01v4d_system_overview.png`) | Hệ thống có những khối nào, dữ liệu đi từ đâu tới đâu, phần nào học trước, phần nào chạy khi người dùng dùng? | Mỗi ô là một khối việc, gộp nhiều bước nhỏ |
| Hình 4.1, Chuỗi phép tính (`o02v4_operation_chain.png`) | Bên trong mỗi khối, dữ liệu có dạng gì, kích thước bao nhiêu, phép tính nào biến cái này thành cái kia? | Mỗi ô là một phép tính, kèm công thức và kích thước |

Nên đọc Hình 1.2 trước để biết "đang ở đâu", rồi xem Hình 4.1 để biết "bên trong làm gì". Phần cuối của tài liệu đặt hai hình cạnh nhau.

## Ký hiệu chung của hai hình

| Ký hiệu | Nghĩa |
|---|---|
| Hộp vàng nhạt | Bước có tham số học được, hoặc tham số được chọn trên dữ liệu rồi khóa lại (trọng số mô hình, ngưỡng cSEBB, mô hình LBR, mô hình nhúng, mô hình ngôn ngữ) |
| Hộp xám | Phép tính cố định, viết bằng tay, không học gì |
| Hộp viền đậm | LBR, phần do nhóm đề xuất |
| Chấm tròn đặc trên đường nối | Chỗ rẽ nhánh: cùng một dữ liệu đi hai đường |
| Mũi tên đứt (Hình 1.2) | Trọng số, tham số đã khóa đi từ phần huấn luyện xuống phần chạy thật |
| Khung viền đứt | Một vùng hoặc một chức năng |
| Khung viền liền, đậm "Phân tích bản ghi" (Hình 1.2) | Phần chạy mỗi khi người dùng tải một tệp lên |
| Chữ R, A, G ở góc hộp | Ba khâu của RAG: R truy hồi, A ghép bằng chứng, G sinh câu trả lời |

## Ví dụ trong tài liệu lấy từ đâu

Mọi ví dụ có số trong tài liệu này là kết quả chạy thật, không phải số minh họa:

- Phần phát hiện và sinh mô tả: chạy lại đúng hệ đang phục vụ (hệ cơ sở 5 mô hình Frame-MobileNet, cSEBB, LBR ứng dụng ở điểm ưu tiên phát hiện, bộ sinh mô tả gộp theo lớp, BGE-M3) trên CPU, cho 20 bản ghi mà ứng dụng minh họa dùng. Script `report/giai_thich_so_do/trace_pipeline.py`, kết quả `out/trace.json`. Số sự kiện mỗi bản ghi trùng với bản đo của ứng dụng minh họa (`docs/measurements/demo_seed_20261123.json`).
- Phần hỏi đáp: chạy thật bộ phân tích câu hỏi (Qwen3.5-9B qua llama.cpp, cùng lời nhắc và lược đồ JSON của ứng dụng) và BGE-M3, trên kho nhỏ gồm 20 bản ghi trên. Script `qa_examples.py`, kết quả `out/qa.json`.
- Bản ghi chạy xuyên suốt là **S-0574**: 31,4 giây, tiếng chim và tiếng ve, có 7 sự kiện trong nhãn gốc.

::: {custom-style="Vì sao"}
Lưu ý quan trọng khi dùng các ví dụ này trước hội đồng. Cả 20 bản ghi thuộc tập huấn luyện, vì ứng dụng minh họa chỉ dùng bản ghi tập huấn luyện để không làm lộ tập kiểm tra. Mô hình và LBR đã học nhãn của các bản ghi này, nên ví dụ chỉ cho thấy cơ chế từng bước, không cho thấy hệ thống chính xác đến đâu. Độ chính xác chỉ lấy từ tập kiểm tra ở Chương 6. Kho 20 bản ghi trong ví dụ hỏi đáp nằm trong bộ nhớ, không phải PostgreSQL; nó lọc bằng cùng hàm điều kiện viết bằng Python (một kiểm thử bảo đảm hàm này cho cùng kết quả với câu SQL) và xếp hạng bằng tích vô hướng của các vector đã chuẩn hóa (cùng thứ tự với khoảng cách cosin).
:::

# Bức tranh chung: ba chức năng và phần huấn luyện

Hệ thống có ba chức năng, đúng như tên đề tài, cộng một phần huấn luyện chạy trước một lần:

| Phần | Ai kích hoạt | Vào | Ra | Trên Hình 1.2 | Bước | Trên Hình 4.1 |
|---|---|---|---|---|---|---|
| Huấn luyện và đánh giá | Nhóm, một lần, trên máy có GPU | DataSEC, DataSED | Trọng số 5 mô hình, tham số cSEBB, mô hình LBR, số đánh giá | Hàng trên cùng | N1–N7 | Không vẽ khung này |
| 1. Phát hiện sự kiện | Người dùng tải tệp lên | Tệp âm thanh | Dòng thời gian: danh sách (lớp, lúc bắt đầu, lúc kết thúc, điểm) | Khung 1 trong "Phân tích bản ghi" | 1.1–1.10 | Khung 1 |
| 2. Sinh mô tả | Tự chạy ngay sau chức năng 1 | Dòng thời gian | Mô tả tiếng Việt, tiếng Anh; tài liệu $d$ và vector $e_r$ lưu vào kho | Khung 2 trong "Phân tích bản ghi" | 2.1–2.5 | Khung 2 |
| 3. Hỏi đáp (RAG) | Người dùng đặt câu hỏi | Câu hỏi tiếng Việt hoặc tiếng Anh | Câu trả lời kèm bằng chứng (mã bản ghi, khoảng thời gian) | Khung "3. Hỏi đáp (RAG)" | 3.1–3.8 | Khung 3 |

Thứ tự phụ thuộc rất quan trọng: phát hiện → mô tả → kho → hỏi đáp. Chức năng hỏi đáp không bao giờ nghe lại âm thanh; nó chỉ đọc những sự kiện mà chức năng phát hiện đã ghi vào kho. Vì vậy mô tả và câu trả lời chỉ đúng tới mức phát hiện đúng. Đây là lý do luận điểm của báo cáo xoay quanh **độ phủ sự kiện** (bao nhiêu sự kiện thật được ít nhất một dự đoán cùng lớp chồng lên), và là lý do ứng dụng chạy LBR ứng dụng chứ không phải LBR chính.

::: {custom-style="Ví dụ"}
Ví dụ một vòng đầy đủ. Người dùng tải S-0574 lên. Khung 1 cho 9 sự kiện thuộc hai lớp `birds` và `cicadas_and_crickets`. Khung 2 viết "Phát hiện: tiếng chim, 3 lần, 0,3–14,5 giây. Phát hiện: tiếng côn trùng như ve sầu hoặc dế, 6 lần, 0,8–31,3 giây.", ghép thành tài liệu, nhúng thành vector và ghi vào kho. Sau đó người dùng hỏi "Có tiếng chim trước tiếng còi xe không?". Khung 3 biến câu hỏi thành bộ lọc "birds trước horn", tìm trong kho các bản ghi thỏa bộ lọc (S-0574 không có còi xe nên không thỏa), và trả lời bằng khoảng thời gian cụ thể trong S-0031 và S-0339.
:::

# Hình 1.2: Tổng quan hệ thống

![Hình 1.2 của báo cáo v3: tổng quan hệ thống](report/gon4_figures/o01v4d_system_overview.png){width=16cm}

## Năm vùng của hình

| Vùng | Vị trí trên hình | Chạy khi nào | Gồm |
|---|---|---|---|
| Huấn luyện và đánh giá (ngoại tuyến) | Hàng trên cùng | Một lần, trước khi có ứng dụng | 7 ô, N1 đến N7 |
| Người dùng | Cột trái | Mỗi lần dùng | Giao diện web, API |
| Phân tích bản ghi | Khung viền đậm ở giữa | Mỗi lần tải tệp lên | Khung 1 (phát hiện, 5 ô) và khung 2 (sinh mô tả, 3 ô) |
| Hỏi đáp (RAG) | Khung dưới | Mỗi lần đặt câu hỏi | 6 ô, có nhãn R, A, G |
| Kho sự kiện | Cột phải | Luôn có | PostgreSQL + pgvector |

Đọc hình theo hai luồng. Luồng tải tệp: Giao diện web → Tiền xử lý → … → Dòng thời gian → Mô tả và Tài liệu → BGE-M3 → Kho sự kiện; đồng thời kết quả quay về giao diện. Luồng hỏi: Giao diện web → API → Câu hỏi → (Qwen và BGE-M3) → Truy hồi (đọc kho) → Bằng chứng → Câu trả lời → quay về giao diện. Mũi tên đứt từ hàng trên xuống là chỗ duy nhất phần huấn luyện chạm vào phần chạy thật: chỉ chuyển tham số đã khóa, không chuyển dữ liệu.

## Vùng huấn luyện và đánh giá (N1–N7)

![Vùng huấn luyện và đánh giá](report/giai_thich_so_do/out/o01_train.png){width=16cm}

Bảy ô chạy từ trái sang phải. Hai biểu tượng ở góc phải trên là hai thư viện học máy được dùng: PyTorch (học và chạy Frame-MobileNet, ô N3 và N4) và scikit-learn (cây tăng cường gradient của LBR, ô N6). Mũi tên phía trên "tập kiểm tra, giữ riêng" đi thẳng từ ô chia tập tới ô đánh giá: tập kiểm tra không đi qua bất kỳ bước học hay chọn nào.

### Ô N1: DataSEC, DataSED

- **Làm gì:** cung cấp dữ liệu. Hai bộ dữ liệu công bố trên Zenodo, giấy phép CC BY-NC-SA 4.0, cùng nhóm tác giả.
- **Vào:** hai tệp nén tải về, được kiểm MD5 trước khi giải nén.
- **Ra:** tệp âm thanh và nhãn. DataSEC: 5.048 đoạn âm thanh, 23,71 giờ, 22 lớp cấp trên và 28 lớp con; mỗi đoạn một nhãn theo thư mục, không có thời gian. DataSED: 717 bản ghi, 18,68 giờ, 4.034 sự kiện có lúc bắt đầu và lúc kết thúc, thuộc 21 lớp (lớp `wind_turbine` không có trong bản nhãn đa âm).
- **Vai trò:** DataSED là dữ liệu học và đo chức năng phát hiện. DataSEC dùng cho mô hình phân loại (mục 4.2), cho Câu hỏi nghiên cứu 1 và để kiểm trùng; mô hình Frame-MobileNet đang phục vụ không học trên DataSEC.

::: {custom-style="Vì sao"}
Cần cả hai bộ vì chúng bổ sung nhau: DataSED có thời gian (cần cho phát hiện sự kiện), DataSEC có nhiều đoạn hơn và có lớp con (cần cho phân loại). Nhưng cùng tác giả thì có nguy cơ chung bản ghi gốc, nên mới cần ô N2.
:::

### Ô N2: Tìm trùng, chia tập

- **Làm gì:** tìm các đoạn trùng trong và giữa hai bộ, rồi chia tập sao cho không đoạn trùng nào nằm ở hai tập khác nhau.
- **Vào:** toàn bộ tệp của hai bộ.
- **Bên trong:** ba tầng. Tầng 1 so mã băm của tệp. Tầng 2 so mã băm của tín hiệu sau khi đưa về cùng định dạng. Tầng 3 so "dấu vân tay" âm học (chuỗi MFCC theo từng giây) bằng độ tương đồng cosin trên đoạn chồng nhau dài nhất. Cặp chồng nhau từ 3 s trở lên được coi là trùng khi độ tương đồng từ 0,95, và được đưa đi nghe lại khi nằm trong khoảng 0,85 đến 0,95. Hai ngưỡng này chọn trên 24 cặp giống hệt nhau (thấp nhất 1,0000) và 5.000 cặp ngẫu nhiên khác lớp (cao nhất 0,9205).
- **Ra:** tập chia DataSED 438 / 137 / 142 bản ghi (huấn luyện / phát triển / kiểm tra), tập chia DataSEC 3.434 / 744 / 740 đoạn, và danh sách loại trừ. Cổng D4 kiểm năm điều kiện, cả hai bộ đạt 5/5; tập chia được khóa bằng SHA-256.

::: {custom-style="Ví dụ"}
`Sirens-0046` của DataSEC trùng `S-0233` của DataSED với độ tương đồng 1,000000 trên 35 s chồng nhau, và S-0233 nằm ở tập phát triển. 35 cặp giữa hai bộ rơi vào vùng nghe lại; nhóm nghe từng cặp (10 trùng, 1 không chắc, 24 khác nhau). Kết quả: 11 đoạn DataSEC (0,2179%) bị loại khỏi dữ liệu tiền huấn luyện; cộng 119 đoạn trùng ngay trong DataSEC, tổng 130 đoạn bị loại. Khi thử bỏ danh sách loại trừ, cổng D4 thất bại đúng ở tệp `Sirens-0046.wav`.
:::

::: {custom-style="Vì sao"}
Nếu một đoạn của tập kiểm tra lọt vào dữ liệu học, mô hình được "xem trước đề" và số kiểm tra bị thổi phồng. Chia theo nhóm trùng (nhóm rò rỉ) bảo đảm mọi bản sao của một âm thanh nằm cùng một tập.
:::

### Ô N3: Frame-MobileNet học 5 phần

- **Làm gì:** huấn luyện 5 mô hình phát hiện sự kiện.
- **Vào:** 564 bản ghi có nhãn của tập huấn luyện và tập phát triển, chia 5 phần theo nhóm rò rỉ.
- **Bên trong:** mỗi mô hình khởi tạo từ trọng số Frame-MobileNet đã tiền huấn luyện trên nhãn theo khung của AudioSet Strong, rồi học tiếp toàn bộ trên DataSED, mỗi mô hình học trên 4 trong 5 phần: 30 vòng, hệ số học $3 \cdot 10^{-4}$ giảm theo hàm cosin, cắt cửa sổ ngẫu nhiên, mixup với xác suất 0,5, entropy chéo nhị phân với trọng số khung có sự kiện chặn ở 10.
- **Ra:** 5 bộ trọng số $f_1, \dots, f_5$ (mũi tên đứt đi xuống ô "Frame-MobileNet 5 mô hình").

::: {custom-style="Vì sao"}
Học 5 phần có hai lợi ích. Một, mỗi bản ghi trong 564 bản ghi có một mô hình chưa từng học nó, nên ô N4 có dự đoán "ngoài mẫu" cho cả 564 bản ghi. Hai, khi phục vụ, lấy trung bình 5 mô hình ổn định hơn một mô hình, vì huấn luyện SED không cho kết quả giống hệt nhau giữa các lần chạy. Frame-MobileNet được chọn qua hai vòng chọn có luật ghi trước (mục 4.3); nó nhỏ (3,0 triệu tham số), chạy được trên CPU và cho đầu ra mỗi 40 ms.
:::

### Ô N4: Dự đoán ngoài mẫu

- **Làm gì:** cho mỗi bản ghi một ma trận xác suất $P$ từ mô hình chưa học bản ghi đó.
- **Vào:** 5 mô hình của N3 và 564 bản ghi.
- **Bên trong:** cùng cách suy luận như khi phục vụ (cửa sổ 10 s, bước 5 s, ghép bằng trọng số tam giác, xem khung 1 của Hình 4.1), chỉ khác là bản ghi thuộc phần $k$ được dự đoán bởi mô hình không học phần $k$.
- **Ra:** 564 ma trận xác suất $P$ "ngoài mẫu" (*out-of-fold*).

::: {custom-style="Vì sao"}
Đây là "tập phát triển lớn" để chọn tham số cSEBB (N5) và học LBR (N6) mà không chạm tập kiểm tra. Nếu dùng dự đoán của mô hình trên chính dữ liệu nó đã học, xác suất sẽ đẹp hơn thật và LBR sẽ học sai. Hệ cơ sở trên dự đoán ngoài mẫu đạt F1 theo sự kiện micro 0,2342.
:::

### Ô N5: Chọn cSEBB trên ngoài mẫu

- **Làm gì:** chọn ba tham số của bước ghép xác suất thành hộp sự kiện (cSEBB, xem khung 1 của Hình 4.1).
- **Vào:** 564 ma trận $P$ ngoài mẫu và nhãn gốc.
- **Ra:** $\tau$ = 0,32 s (độ rộng cửa sổ dò chỗ đổi), ngưỡng gộp 0,3, và ngưỡng giữ hộp 0,9 của hệ cơ sở. Mũi tên đứt đưa các giá trị này xuống ô "cSEBB → hộp sự kiện".

### Ô N6: Học LBR chéo lồng nhau (viền đậm)

- **Làm gì:** học hai bộ học của LBR: bộ tinh chỉnh dời biên (hai mô hình hồi quy $g_{\mathrm{on}}$, $g_{\mathrm{off}}$) và bộ chấm lại $h$ (mô hình phân loại), cùng ngưỡng giữ hộp.
- **Vào:** 564 ma trận $P$ ngoài mẫu, các hộp cSEBB có điểm từ 0,5 trở lên, nhãn gốc.
- **Bên trong:** cây tăng cường gradient của scikit-learn (300 cây, hệ số học 0,05, tối đa 31 lá, ít nhất 20 mẫu mỗi lá). Học chéo lồng nhau 5 phần: vòng ngoài để đánh giá, vòng trong để tạo độ dời, nhãn cho bộ chấm lại và ngưỡng, sao cho nhãn của phần $k$ không bao giờ được dùng ở bước nào áp lên phần $k$. Mô hình dùng trong ứng dụng học trên cả 5 phần và được ghi mã băm SHA-256; khi nạp, hệ thống từ chối tệp có mã băm khác.
- **Ra:** hai cấu hình. LBR chính: bộ chấm lại học theo tiêu chí khớp của F1 theo sự kiện, ngưỡng cho F1 cao nhất. LBR ứng dụng (đang phục vụ): cùng bộ tinh chỉnh, bộ chấm lại học theo tiêu chí giao nhau (chồng ít nhất 10%), ngưỡng 0,005 cho độ phủ cao nhất với độ chính xác theo giao nhau không dưới 0,6.

::: {custom-style="Ví dụ"}
Trên dự đoán ngoài mẫu, LBR chính nâng F1 theo sự kiện micro từ 0,2342 lên 0,3332 (+0,0990, khoảng tin cậy 95% [+0,0761; +0,1200]). Riêng việc dời biên đã tăng 0,0701.
:::

::: {custom-style="Vì sao"}
Viền đậm vì đây là phần nhóm đề xuất. Học chéo lồng nhau vì nếu học LBR rồi đo trên cùng dữ liệu, nhãn lọt vào bước đo và kết quả bị thổi phồng.
:::

### Ô N7: Đánh giá kiểm tra một lần

- **Làm gì:** đo các cấu hình đã khóa trên tập kiểm tra.
- **Vào:** tập kiểm tra (142 bản ghi, 139 có nhãn) đi thẳng từ N2 theo mũi tên "tập kiểm tra, giữ riêng"; cấu hình đã khóa và đã lưu vào git trước khi sinh dự đoán cho tập kiểm tra.
- **Ra:** các con số của Chương 6. Ví dụ: hệ cơ sở F1 micro 0,1806 [0,1261; 0,2384]; LBR chính 0,2965 [0,2293; 0,3603], hiệu +0,1159 [+0,0741; +0,1593]; LBR ứng dụng có độ phủ sự kiện 0,8203 và độ chính xác theo giao nhau 0,7812.

::: {custom-style="Vì sao"}
"Một lần" nghĩa là mỗi cấu hình đã khóa chỉ được đo một lần, và không cấu hình nào được chọn lại sau khi xem số kiểm tra. Tập kiểm tra không được dùng một lần theo nghĩa đen: sổ ghi có 42 lượt đánh giá SED trên tập kiểm tra, mỗi lượt cho một cấu hình đã khóa. Nếu được thử nhiều lần trên tập kiểm tra rồi giữ lần đẹp nhất, tập kiểm tra trở thành tập phát triển và số báo cáo không còn đáng tin.
:::

## Vùng người dùng và API

- **Giao diện web** (biểu tượng React, TypeScript, Vite, TanStack Query): nơi người dùng tải tệp lên, xem dòng thời gian, đọc mô tả, đặt câu hỏi và bấm vào khoảng thời gian để nghe lại.
- **API** (biểu tượng FastAPI): nhận yêu cầu từ giao diện, gọi dịch vụ suy luận (nơi chạy mô hình) và kho sự kiện, trả kết quả theo một dạng chung. API không nạp mô hình học sâu; khi một dịch vụ phụ thuộc chưa sẵn sàng, API trả mã 503 thay vì làm hỏng cả yêu cầu.
- **Mũi tên:** từ giao diện sang ô Tiền xử lý (tải tệp); mũi tên "kết quả" từ khung sinh mô tả về giao diện (dòng thời gian và mô tả); từ API sang ô Câu hỏi; mũi tên "câu trả lời + bằng chứng" từ ô Câu trả lời về giao diện.

## Khung 1. Phát hiện sự kiện

![Khối "Phân tích bản ghi": khung 1 (phát hiện) và khung 2 (sinh mô tả)](report/giai_thich_so_do/out/o01_analysis.png){width=16cm}

### Ô Tiền xử lý (16 kHz, log-mel), bước 1.1–1.4

- **Làm gì:** biến tệp người dùng thành các cửa sổ âm thanh chuẩn.
- **Vào:** một tệp WAV, FLAC, OGG hoặc MP3, không quá 50 MB và 600 s.
- **Bên trong:** 1.1 kiểm tệp (đuôi, kích thước, độ dài; tính SHA-256, tệp đã có thì trả lại bản ghi cũ); 1.2 đổi về đơn kênh 16 kHz, 16 bit như lúc huấn luyện; 1.3 cắt cửa sổ 10 s (160.000 mẫu), bước 5 s; 1.4 tính phổ log-mel.
- **Ra:** các cửa sổ, mỗi cửa sổ một phổ $X \in \mathbb{R}^{128 \times 1000}$.

::: {custom-style="Ví dụ"}
S-0574 là tệp WAV 44,1 kHz, đơn kênh, dài 31,38 s. Sau bước 1.2 còn 502.096 mẫu 16 kHz. Bước 1.3 cho 6 cửa sổ, bắt đầu ở 0; 5; 10; 15; 20 và 21,39 s (chi tiết ở phần Hình 4.1).
:::

Trong mã, phổ log-mel được tính bên trong mô hình Frame-MobileNet (mô hình nhận thẳng sóng âm); hình vẽ tách ra cho dễ hiểu.

### Ô Frame-MobileNet 5 mô hình (vàng), bước 1.5–1.7

- **Làm gì:** cho xác suất có mặt của 21 lớp tại mỗi khung 10 ms của cả bản ghi.
- **Vào:** các cửa sổ của ô trước; trọng số 5 mô hình từ N3 (mũi tên đứt).
- **Bên trong:** 1.5 mỗi mô hình cho 21 xác suất mỗi khung trong cửa sổ; 1.6 lấy trung bình 5 mô hình; 1.7 ghép các cửa sổ chồng nhau bằng trọng số tam giác.
- **Ra:** ma trận $P \in [0,1]^{T \times 21}$, $T$ là số khung 10 ms của bản ghi.

::: {custom-style="Ví dụ"}
S-0574 có $T$ = 3.139 khung, nên $P$ có kích thước 3.139 × 21. Xác suất lớn nhất của từng lớp trên cả bản ghi: `cicadas_and_crickets` 0,989, `birds` 0,977, rồi tới `vacuum_cleaner_fan_hairdryer` chỉ 0,236 và `workshop` 0,181; các lớp còn lại thấp hơn nữa.
:::

### Ô cSEBB → hộp sự kiện (vàng), bước 1.8

- **Làm gì:** biến đường xác suất liên tục của mỗi lớp thành các hộp sự kiện rời rạc.
- **Vào:** ma trận $P$; ba tham số đã khóa từ N5.
- **Bên trong:** chỗ xác suất tăng mạnh nhất mở hộp, chỗ giảm mạnh nhất đóng hộp; hai hộp liền nhau gần bằng nhau thì gộp; điểm của hộp là xác suất trung bình trong hộp.
- **Ra:** danh sách hộp (lớp, lúc bắt đầu, lúc kết thúc, điểm). Hệ cơ sở giữ hộp có điểm từ 0,9; LBR nhận mọi hộp có điểm từ 0,5.

::: {custom-style="Ví dụ"}
S-0574 có 42 hộp ứng viên. 11 hộp có điểm từ 0,5 nên đi vào LBR. Chỉ 2 hộp có điểm từ 0,9 (côn trùng 7,32–9,80 s và 13,24–14,68 s): đó là toàn bộ đầu ra nếu dừng ở hệ cơ sở.
:::

### Ô LBR: dời biên, chấm lại (vàng, viền đậm), bước 1.9

- **Làm gì:** sửa biên của từng hộp và chấm lại xem hộp có đúng không, mà không đổi mô hình SED.
- **Vào:** ma trận $P$ và các hộp có điểm từ 0,5; ba mô hình LBR và ngưỡng 0,005 từ N6.
- **Bên trong:** đọc đường xác suất của lớp quanh mỗi biên (±4 s), dự đoán độ dời biên, dời biên, chấm điểm mới, giữ hộp có điểm từ ngưỡng, gộp hộp cùng lớp chồng nhau, kẹp biên trong độ dài bản ghi.
- **Ra:** các hộp đã sửa với điểm mới.

::: {custom-style="Ví dụ"}
S-0574: 11 hộp vào, 11 hộp được giữ (điểm mới đều từ 0,005), ba hộp tiếng chim chồng nhau ở đầu bản ghi được gộp làm một, còn 9 sự kiện. Hộp tiếng chim 6,72–9,64 s (điểm 0,773, hệ cơ sở bỏ vì dưới 0,9) được dời biên đầu thêm 0,82 s thành 7,54–9,61 s, rất gần nhãn gốc 7,64–9,60 s, và được chấm lại 0,974.
:::

### Ô Dòng thời gian (lớp · thời gian), bước 1.10

- **Làm gì:** đóng gói kết quả phát hiện thành một đối tượng chuẩn.
- **Vào:** các hộp sau LBR.
- **Ra:** dòng thời gian gồm mã bản ghi, độ dài, phiên bản hệ lớp, phiên bản mô hình và danh sách sự kiện; mỗi sự kiện có mã sự kiện, lớp, lúc bắt đầu, lúc kết thúc, điểm.
- **Chấm rẽ nhánh ngay dưới ô:** dòng thời gian đi hai đường. Đường trái ("dòng thời gian") vào ô Mô tả theo mẫu; đường giữa ("các sự kiện") đi thẳng vào ô Tài liệu. Tài liệu cần cả hai: câu mô tả và danh sách sự kiện gốc.

## Khung 2. Sinh mô tả

### Ô Mô tả theo mẫu (Việt · Anh, kiểm G1–G3), bước 2.1–2.3

- **Làm gì:** viết một đoạn mô tả ngắn bằng tiếng Việt và tiếng Anh, chỉ từ danh sách sự kiện.
- **Vào:** dòng thời gian. Không nhận âm thanh, không nhận bối cảnh.
- **Bên trong:** 2.1 kiểm và sắp sự kiện theo thời gian (sự kiện sai làm bước này dừng với lỗi); 2.2 gộp theo lớp, mỗi lớp một mệnh đề "{nhãn}: {cụm từ của lớp}, {n} lần, {bắt đầu sớm nhất}–{kết thúc muộn nhất} giây."; nhãn là "Phát hiện", hoặc "Có thể có (độ tin cậy thấp)" khi điểm cao nhất của lớp dưới 0,4756; 2.3 kiểm từ cấm (G3).
- **Ra:** hai câu mô tả; mỗi mệnh đề ghi mã sự kiện làm bằng chứng (sự kiện đầu tiên của lớp). Mũi tên "kết quả" đưa mô tả về giao diện.

::: {custom-style="Ví dụ"}
S-0574: "Phát hiện: tiếng chim, 3 lần, 0,3–14,5 giây. Phát hiện: tiếng côn trùng như ve sầu hoặc dế, 6 lần, 0,8–31,3 giây." S-0339 cho ví dụ nhãn rào đón: tiếng chim có điểm cao nhất chỉ 0,100, nên mệnh đề là "Có thể có (độ tin cậy thấp): tiếng chim, 2 lần, 0,6–14,8 giây."
:::

::: {custom-style="Vì sao"}
Ba ràng buộc: G1 mọi nguồn âm được nhắc đều có trong danh sách sự kiện; G2 mỗi lần nhắc gắn với một sự kiện làm bằng chứng; G3 không có từ về nguyên nhân, ý định, bối cảnh hay mức nguy hiểm. Mẫu câu bảo đảm G1, G2 theo cấu tạo. Không dùng mô hình ngôn ngữ ở đây vì thí nghiệm Câu hỏi nghiên cứu 2 cho thấy khi bị ràng buộc đủ chặt để không nói sai, mô hình viết gần như câu theo mẫu; khi viết tự do thì có thể thêm nguồn âm không có trong danh sách.
:::

### Ô Tài liệu (mô tả + sự kiện), bước 2.4

- **Làm gì:** ghép một văn bản đại diện cho bản ghi để tìm kiếm sau này.
- **Vào:** hai câu mô tả (từ đường trái) và danh sách sự kiện (từ đường giữa).
- **Ra:** tài liệu $d$ gồm hai mô tả, bản tóm tắt sự kiện (mỗi sự kiện một dòng "lớp, bắt đầu–kết thúc, điểm") và dòng tổng (độ dài, số sự kiện, số âm chồng nhau nhiều nhất, danh sách lớp). Văn bản đầy đủ của S-0574 ở phần Hình 4.1.

### Ô BGE-M3 (1024 chiều, vàng), bước 2.5

- **Làm gì:** nhúng tài liệu thành vector để so nghĩa.
- **Vào:** tài liệu $d$.
- **Ra:** vector $e_r \in \mathbb{R}^{1024}$, chuẩn hóa độ dài bằng 1. Mũi tên sang Kho sự kiện: dòng thời gian, mô tả, tài liệu và vector được ghi vào kho trong một giao dịch.

::: {custom-style="Ví dụ"}
Vector của S-0574 có độ dài 1,0; bốn thành phần đầu là 0,0069; 0,0020; −0,0413; 0,0080. Các con số riêng lẻ không có nghĩa trực tiếp; chỉ phép so giữa hai vector (tích vô hướng) có nghĩa.
:::

::: {custom-style="Vì sao"}
BGE-M3 là mô hình nhúng đa ngữ: câu tiếng Việt và câu tiếng Anh cùng nghĩa cho vector gần nhau. Tài liệu chứa cả mô tả tiếng Việt lẫn tiếng Anh, nên hỏi bằng ngôn ngữ nào cũng tìm được.
:::

## Kho sự kiện (cột phải)

- **Là gì:** PostgreSQL 16 với phần mở rộng pgvector, nên lọc theo lớp, điều kiện thời gian và xếp hạng vector nằm trong một câu SQL.
- **Gồm:** 7 bảng: `recordings` (bản ghi), `events` (sự kiện), `event_subclass_predictions` (dự đoán lớp con), `captions` (mô tả), `caption_evidence` (bằng chứng của mô tả), `retrieval_documents` (tài liệu và vector), `runs` (phiên bản mô hình). Mỗi lần tải tệp ghi năm bảng `recordings`, `events`, `captions`, `caption_evidence`, `retrieval_documents` trong một giao dịch: lỗi ở bất kỳ bảng nào làm cả lần ghi bị hoàn tác. Vector được đánh chỉ mục HNSW.
- **Mũi tên hai chiều với ô Truy hồi:** truy hồi gửi câu SQL vào kho và nhận lại bản ghi cùng sự kiện.

## Khung 3. Hỏi đáp (RAG)

![Khung hỏi đáp và kho sự kiện](report/giai_thich_so_do/out/o01_qa.png){width=16cm}

RAG gồm ba khâu, ghi bằng chữ ở góc hộp: R (truy hồi), A (ghép bằng chứng), G (sinh câu trả lời). Ô Qwen không có chữ nào: nó chỉ hiểu câu hỏi, không thuộc ba khâu. Đây là chỗ duy nhất trong ứng dụng có mô hình ngôn ngữ.

### Ô Câu hỏi (Việt hoặc Anh), bước 3.1

- **Vào:** câu hỏi từ giao diện qua API.
- **Ra:** câu hỏi đi hai đường ở chấm rẽ nhánh: lên ô Qwen (để thành bộ lọc), xuống ô BGE-M3 (để thành vector).

### Ô Qwen3.5-9B (LLM): câu hỏi → bộ lọc F (vàng), bước 3.2–3.3

- **Làm gì:** đổi câu hỏi tự nhiên thành bộ lọc có cấu trúc.
- **Vào:** câu hỏi, cùng lời nhắc gồm chỉ dẫn, bốn ví dụ mẫu, danh sách 21 lớp và bốn điều kiện thời gian.
- **Bên trong:** mô hình chạy trên máy bằng llama.cpp, nhiệt độ 0, hạt giống cố định; đầu ra bị ép theo lược đồ JSON sinh từ 21 lớp và bốn điều kiện, nên không thể tạo lớp hay điều kiện không tồn tại.
- **Ra:** bộ lọc $F$, một trong ba loại: tập lớp phải có mặt (`classes_all`), điều kiện thời gian giữa hai lớp (`temporal`), hoặc thời lượng tối thiểu của một lớp (`duration`). Bước 3.3: bộ lọc hiện thành thẻ để người dùng sửa trước khi truy vấn.

::: {custom-style="Ví dụ"}
"Có tiếng chim trước tiếng còi xe không?" → `{"temporal": {"predicate": "before", "a": "birds", "b": "horn", "tolerance_s": 0.0}}`.
:::

::: {custom-style="Vì sao"}
Lược đồ chặn được lỗi "bịa lớp", nhưng không chặn được hiểu sai nghĩa (ví dụ đảo $a$ và $b$). Vì vậy độ đúng của bộ phân tích được đo riêng (0,855 trên câu theo khuôn, 0,925 trên câu diễn đạt lại) và người dùng sửa được thẻ. Khi mô hình ngôn ngữ không chạy, người dùng vẫn lọc tay được.
:::

### Ô BGE-M3: câu hỏi → vectơ (vàng, nhãn R), bước 3.4

- **Vào:** câu hỏi.
- **Ra:** vector $u \in \mathbb{R}^{1024}$, cùng mô hình và cùng không gian với vector tài liệu $e_r$.
- **Vì sao mang nhãn R:** nhúng câu hỏi là một phần của truy hồi (để xếp hạng theo nghĩa).

### Ô Truy hồi (SQL lọc F + cosin, nhãn R), bước 3.5–3.6

- **Làm gì:** lấy 10 bản ghi phù hợp nhất từ kho.
- **Vào:** bộ lọc $F$ và vector $u$ (hai mũi tên hợp lại ở đây).
- **Bên trong:** một câu SQL vừa giữ bản ghi thỏa $F$ (WHERE), vừa xếp theo khoảng cách cosin giữa $u$ và $e_r$ (ORDER BY), lấy 10 kết quả đầu. Nếu chưa đủ 10, chế độ bổ sung (mặc định của ứng dụng) lấp chỗ trống bằng kết quả gần nghĩa nhất không qua bộ lọc, gắn nhãn "gần khớp, không thỏa bộ lọc".
- **Ra:** danh sách tối đa 10 bản ghi, chia hai nhóm: thỏa bộ lọc và gần nghĩa.

### Ô Bằng chứng (sự kiện làm F đúng, nhãn A), bước 3.7

- **Làm gì:** với mỗi bản ghi thỏa bộ lọc, chọn đúng những sự kiện làm $F$ đúng.
- **Ra:** danh sách bằng chứng (mã bản ghi, mã sự kiện, lớp, lúc bắt đầu, lúc kết thúc): sự kiện sớm nhất của mỗi lớp được hỏi, cặp $(a, b)$ đầu tiên thỏa điều kiện thời gian, hoặc sự kiện đầu tiên dài hơn ngưỡng. Kết quả gần nghĩa không có bằng chứng.

### Ô Câu trả lời (theo mẫu, ≤ 3 bản ghi, nhãn G), bước 3.8

- **Làm gì:** viết câu trả lời chỉ từ bằng chứng, bằng mẫu câu cố định, theo ngôn ngữ của câu hỏi.
- **Ra:** câu đếm "{n} trong {k} kết quả đầu thoả bộ lọc."; tối đa ba câu trích dẫn "Trong {mã bản ghi}, {nguồn âm} ở {bắt đầu}–{kết thúc} giây, sau đó …"; và câu liệt kê kết quả gần nghĩa nếu có. Mũi tên "câu trả lời + bằng chứng" đưa về giao diện, nơi người dùng bấm vào từng khoảng thời gian để nghe lại.

::: {custom-style="Vì sao"}
RAG kinh điển dùng mô hình sinh ở khâu G. Đề tài cố ý thay bằng mẫu câu: mọi khẳng định truy được về một sự kiện (trên tập kiểm tra, số khẳng định thiếu bằng chứng bằng 0,000 ở mọi cấu hình), không cần GPU, và cùng đầu vào luôn cho cùng câu. Cái giá là câu trả lời cứng và chỉ trả lời được ba loại bộ lọc.
:::

# Hình 4.1: Chuỗi phép tính

![Hình 4.1 của báo cáo v3: chuỗi phép tính](report/gon4_figures/o02v4_operation_chain.png){width=16cm}

## Đối chiếu với Hình 1.2

| Đối tượng trên Hình 4.1 | Ô tương ứng trên Hình 1.2 | Bước |
|---|---|---|
| $x \in \mathbb{R}^{160000}$, ô "STFT, Mel 128, log", $X$ | Tiền xử lý | 1.1–1.4 |
| Ô "Frame-MobileNet $f_k$", $H_k$, ô "$W_k H_k + b_k$, lặp ×4", $Z_k$ | Frame-MobileNet 5 mô hình | 1.5 |
| Ô "$\bar{p} = (1/5)\sum_k \sigma(Z_k)$, ghép cửa sổ", $P$ | Frame-MobileNet 5 mô hình | 1.6–1.7 |
| Ô "cSEBB", các hộp $(c, t_{\mathrm{on}}, t_{\mathrm{off}}, \bar{s})$ | cSEBB → hộp sự kiện | 1.8 |
| Ô "LBR", các hộp $(c, \hat{t}_{\mathrm{on}}, \hat{t}_{\mathrm{off}}, s')$ | LBR; Dòng thời gian | 1.9–1.10 |
| Ô "Mô tả theo mẫu, kiểm G1–G3" | Mô tả theo mẫu | 2.1–2.3 |
| $d$ = mô tả + sự kiện | Tài liệu | 2.4 |
| Ô "BGE-M3: $f(d)/\lVert f(d) \rVert$", $e_r$ | BGE-M3 1024 chiều | 2.5 |
| Câu hỏi $q$ | Câu hỏi | 3.1 |
| Ô "LLM, lược đồ JSON", $F$ | Qwen3.5-9B | 3.2–3.3 |
| Ô "BGE-M3: $f(q)/\lVert f(q) \rVert$", $u$ | BGE-M3 câu hỏi → vectơ | 3.4 |
| Ô "$R$ = top-10 …" | Truy hồi | 3.5–3.6 |
| Ô "Bằng chứng: sự kiện làm F đúng" | Bằng chứng | 3.7 |
| Ô "Câu trả lời theo mẫu ≤ 3 bản ghi" | Câu trả lời | 3.8 |

Ký hiệu: $k$ là chỉ số mô hình trong tổ hợp ($k$ = 1…5); $T$ là số khung 10 ms của bản ghi; $c$ là lớp; $\varepsilon$ là dung sai thời gian của điều kiện. Ô chỉ có lưới ô vuông nhỏ là dữ liệu (ma trận, vector); ô có viền là phép tính.

## Khung 1: Phát hiện sự kiện, từng phép tính trên S-0574

![Khung 1 của Hình 4.1](report/giai_thich_so_do/out/o02_detect.png){width=16cm}

### Bước 1: sóng âm $x \in \mathbb{R}^{160000}$

Một cửa sổ là 10 s × 16.000 mẫu mỗi giây = 160.000 số thực. S-0574 dài 31,38 s nên có 502.096 mẫu sau khi đổi về 16 kHz. Cửa sổ trượt mỗi bước 5 s; cửa sổ cuối được căn theo cuối bản ghi để không bỏ sót đoạn cuối:

{{BẢNG:windows}}

Cửa sổ 6 bắt đầu ở 21,39 s thay vì 25 s, vì 25 + 10 = 35 s vượt quá độ dài bản ghi (lưới nhãn có 3.139 khung, tức 31,39 s).

### Bước 2: ô "STFT, Mel 128, log" → $X \in \mathbb{R}^{128 \times 1000}$

Phép tính cố định (hộp xám), làm lần lượt:

- nhấn tần cao (*pre-emphasis*);
- STFT: mỗi khung phân tích dài 400 mẫu (25 ms, cửa sổ Hann), FFT 512 điểm, bước 160 mẫu (10 ms), nên 10 s cho 1.000 khung;
- 128 dải mel (thang mel kiểu Kaldi, 0–7.000 Hz), lấy log, rồi chuẩn hóa $(x + 4{,}5)/5$.

Kết quả là một "ảnh" 128 hàng (tần số) × 1.000 cột (thời gian). Với cửa sổ đầu của S-0574, giá trị nằm trong khoảng −2,32 đến 2,83.

### Bước 3: ô "Frame-MobileNet $f_k$" (vàng) → $H_k \in \mathbb{R}^{250 \times 960}$

Mạng tích chập kiểu MobileNetV3, khoảng 3,0 triệu tham số. Nó nén hết trục tần số và nén trục thời gian 4 lần: 1.000 khung 10 ms thành 250 bước 40 ms; mỗi bước được mô tả bằng 960 số (960 kênh). Có 5 mô hình $f_1, \dots, f_5$ (5 bộ trọng số từ N3), cùng kiến trúc.

### Bước 4: ô "$W_k H_k + b_k$, lặp ×4" (vàng) → $Z_k \in \mathbb{R}^{1000 \times 21}$

Một lớp tuyến tính đổi 960 số của mỗi bước thành 21 điểm (*logit*), mỗi lớp một điểm: $W_k \in \mathbb{R}^{21 \times 960}$, $b_k \in \mathbb{R}^{21}$. Mỗi bước 40 ms được lặp 4 lần để về lại 1.000 khung 10 ms, khớp lưới nhãn.

### Bước 5: ô "$\bar{p} = (1/5)\sum_k \sigma(Z_k)$, ghép cửa sổ, trọng số $w(t)$" → $P \in [0,1]^{T \times 21}$

Hai việc, đều cố định (hộp xám).

Trung bình tổ hợp: hàm sigmoid $\sigma(z) = 1/(1 + e^{-z})$ đổi điểm thành xác suất trong $[0, 1]$; lấy trung bình 5 mô hình cho cửa sổ $w$:

$$\bar{p}_w = \frac{1}{5}\sum_{k=1}^{5} \sigma\big(Z_k\big)$$

Ghép cửa sổ: một khung $t$ thường nằm trong hai cửa sổ. Xác suất cuối là trung bình có trọng số, khung gần giữa cửa sổ được tin hơn khung ở mép (vì mô hình thấy đủ ngữ cảnh hai phía):

$$P(t) = \frac{\sum_{w \ni t} \omega(\tau_w)\, \bar{p}_w(\tau_w)}{\sum_{w \ni t} \omega(\tau_w)}, \qquad \omega(\tau) = 0{,}3 + 0{,}7\left(1 - \left|\frac{2\tau}{999} - 1\right|\right)$$

trong đó $\tau_w$ là vị trí của khung $t$ trong cửa sổ $w$ (0 đến 999); $\omega$ bằng 0,3 ở mép và 1 ở giữa.

::: {custom-style="Ví dụ"}
Tính tay tại $t$ = 18,00 s (khung 1.800), lớp côn trùng. Khung này nằm trong cửa sổ 3 (bắt đầu 10 s, vị trí $\tau$ = 800) và cửa sổ 4 (bắt đầu 15 s, $\tau$ = 300). Trọng số: $\omega(800)$ = 0,5789 và $\omega(300)$ = 0,7204. Xác suất trung bình 5 mô hình trong hai cửa sổ: 0,5037 và 0,6374. Vậy $P$ = (0,5789 × 0,5037 + 0,7204 × 0,6374) / (0,5789 + 0,7204) = 0,5778. Con số này trùng đúng giá trị $P$ mà hệ thống tính ra.
:::

Ma trận $P$ của S-0574 có kích thước 3.139 × 21. Hình dưới vẽ hai cột của $P$ (tiếng chim và côn trùng) theo thời gian, cùng nhãn gốc và kết quả các bước sau.

![S-0574 qua từng bước: (a) đường xác suất $P$ của hai lớp; (b) nhãn gốc, hộp cSEBB và dòng thời gian sau LBR](report/giai_thich_so_do/out/s0574_steps.png){width=16cm}

### Bước 6: ô "cSEBB, $\tau$ = 0,32 s, $\Delta_t = m_{\mathrm{sau}} - m_{\mathrm{trước}}$" (vàng) → các hộp $(c, t_{\mathrm{on}}, t_{\mathrm{off}}, \bar{s})$

Với mỗi lớp $c$, cSEBB tính tại mỗi khung độ chênh giữa xác suất trung bình của nửa cửa sổ phía sau và phía trước (mỗi nửa 0,16 s = 16 khung):

$$\Delta_t = m_{\mathrm{sau}}(t) - m_{\mathrm{trước}}(t), \qquad m_{\mathrm{sau}}(t) = \frac{1}{16}\sum_{i=0}^{15} P_c(t+i), \quad m_{\mathrm{trước}}(t) = \frac{1}{16}\sum_{i=1}^{16} P_c(t-i)$$

Cực đại dương của $\Delta_t$ (xác suất đang tăng mạnh) mở một hộp; cực tiểu âm kế tiếp (đang giảm mạnh) đóng hộp. Hai hộp liền nhau được gộp nếu chỗ thấp nhất giữa chúng cách đỉnh của cả hai hộp dưới 0,3. Điểm của hộp $\bar{s}$ là xác suất trung bình trong hộp. Ngưỡng chỉ dùng ở cuối, để giữ hay bỏ cả hộp.

::: {custom-style="Ví dụ"}
Hộp côn trùng mở ở 18,00 s: trung bình 16 khung sau là 0,6892, 16 khung trước là 0,3230, nên $\Delta$ = +0,3662, một cực đại dương. Hộp đóng ở 20,04 s; xác suất trung bình trong hộp là $\bar{s}$ = 0,8705. Với hệ cơ sở (ngưỡng 0,9), hộp này bị bỏ; với LBR (ngưỡng vào 0,5), hộp được xét tiếp. Cả bản ghi có 42 hộp ứng viên, 11 hộp từ 0,5, 2 hộp từ 0,9.
:::

### Bước 7: ô "LBR: $\varphi = P_c(\text{biên} \pm 4\ \text{s})$; $\hat{\delta} = g(\varphi)$, $s' = h(\varphi)$" (vàng, phần đề xuất) → các hộp $(c, \hat{t}_{\mathrm{on}}, \hat{t}_{\mathrm{off}}, s')$

Ba phép tính nối tiếp.

**(a) Đặc trưng $\varphi$.** Mỗi hộp có hai vector đặc trưng 147 chiều, một cho biên đầu, một cho biên cuối:

| Nhóm | Số chiều | Nội dung |
|---|---|---|
| Thông tin hộp | 4 | điểm cSEBB, độ dài hộp, lúc bắt đầu, khoảng từ lúc kết thúc đến cuối bản ghi |
| Lớp của hộp | 21 | vector một-nóng (*one-hot*) của lớp |
| Đường xác suất của lớp | 101 | $P_c$ tại biên −4 s, −3,92 s, …, +4 s (bước 0,08 s) |
| Lớp khác lớn nhất | 21 | xác suất lớn nhất của 20 lớp còn lại, mỗi 0,4 s trong cùng cửa sổ ±4 s |

Điểm nằm ngoài bản ghi được ghi −1.

**(b) Dời biên.** Hai mô hình hồi quy (cây tăng cường gradient, sai số tuyệt đối) dự đoán độ dời có dấu: $\hat{\delta}_{\mathrm{on}} = g_{\mathrm{on}}(\varphi_{\mathrm{on}})$, $\hat{\delta}_{\mathrm{off}} = g_{\mathrm{off}}(\varphi_{\mathrm{off}})$. Biên mới:

$$\hat{t}_{\mathrm{on}} = \max\big(0,\; t_{\mathrm{on}} + \hat{\delta}_{\mathrm{on}}\big), \qquad \hat{t}_{\mathrm{off}} = \max\big(t_{\mathrm{off}} + \hat{\delta}_{\mathrm{off}},\; \hat{t}_{\mathrm{on}} + 0{,}04\big)$$

Số 0,04 s giữ cho hộp không bị đảo ngược. Đích học của hai mô hình là khoảng cách có dấu từ biên của hộp tới biên của sự kiện thật cùng lớp chồng lên hộp.

**(c) Chấm lại.** Mô hình phân loại $h$ nhận vector 271 chiều (147 đặc trưng biên đầu, 122 đặc trưng quanh biên cuối gồm 101 + 21, và hai độ dời vừa dự đoán) và cho điểm mới $s' \in [0, 1]$: ước lượng xác suất hộp đã dời là đúng. Ở LBR ứng dụng, "đúng" nghĩa là hộp chồng lên một sự kiện thật cùng lớp ít nhất 10% thời lượng của cả hai; hộp được giữ nếu $s' \ge 0{,}005$. Cuối cùng các hộp cùng lớp chồng nhau được gộp (lấy biên ngoài cùng và điểm lớn nhất) và kẹp trong độ dài bản ghi.

::: {custom-style="Ví dụ"}
Hộp côn trùng 18,00–20,04 s. Thông tin hộp: [0,8705; 2,04; 18,00; 11,35] (11,35 = 31,39 − 20,04). Lớp côn trùng là lớp thứ 5 trong 21 lớp nên phần một-nóng có số 1 ở vị trí thứ 5. Đường xác suất quanh biên đầu tại −4, −2, 0, +2, +4 s là 0,980; 0,210; 0,578; 0,892; 0,383: tức 4 s trước có một đoạn côn trùng khác (hộp 13,24–14,68 s), rồi xác suất xuống thấp, rồi tăng lại. Bộ tinh chỉnh dự đoán $\hat{\delta}_{\mathrm{on}}$ = +0,15 s và $\hat{\delta}_{\mathrm{off}}$ = +0,56 s, nên hộp thành 18,15–20,60 s; bộ chấm lại cho $s'$ = 0,834, được giữ. So với nhãn gốc 17,95–21,12 s: biên cuối tốt lên (lệch 1,08 s còn 0,52 s, trong dung sai 0,63 s của sự kiện dài 3,17 s), nhưng biên đầu tệ đi (lệch 0,05 s thành 0,20 s), vượt dung sai 0,2 s chỉ 0,003 s. Kết quả: hộp đạt tiêu chí giao nhau nhưng không đạt tiêu chí khớp của F1 theo sự kiện. LBR không phải lúc nào cũng sửa đúng.
:::

Bảng dưới là cả 11 hộp đi qua LBR. Cột "Hệ cơ sở" cho biết hộp có được hệ cơ sở giữ không (điểm cSEBB từ 0,9). Cột cuối là sự kiện thật cùng lớp chồng lên hộp sau khi dời.

{{BẢNG:lbr_boxes}}

::: {custom-style="Ví dụ"}
Hộp minh họa rõ nhất là tiếng chim 6,72–9,64 s: hệ cơ sở bỏ nó (điểm 0,773 < 0,9), cSEBB đặt biên đầu sớm hơn nhãn 0,92 s. LBR dời biên đầu +0,82 s và gần như không đổi biên cuối, ra 7,54–9,61 s so với nhãn 7,64–9,60 s, và chấm lại 0,974. Hộp này thành khớp đúng. Đây chính là hai lỗi mà chẩn đoán ở mục 4.5 tìm ra: hộp đúng bị bỏ vì điểm dưới ngưỡng, và biên đầu đoán sớm.
:::

Ba hộp tiếng chim đầu bảng (0,26–1,73; 0,92–4,66 và 3,10–4,81 s sau khi dời) chồng nhau nên được gộp thành một sự kiện 0,26–4,81 s, điểm 0,114 (lớn nhất trong ba). 11 hộp còn 9 sự kiện. Đó là dòng thời gian của S-0574:

{{BẢNG:timeline}}

Nhãn gốc của S-0574 để so:

{{BẢNG:gt}}

::: {custom-style="Ví dụ"}
Tổng kết trên S-0574. Hệ cơ sở chỉ có 2 sự kiện, cả hai khớp, nên phủ 2 trong 7 sự kiện thật. Sau LBR có 9 sự kiện: 4 khớp theo F1 sự kiện, 7 đạt tiêu chí giao nhau, và mỗi sự kiện trong 7 nhãn gốc đều có ít nhất một sự kiện cùng lớp chồng lên. Hai sự kiện thừa (tiếng chim 0,26–4,81 s, điểm 0,114; côn trùng 30,16–31,26 s, điểm 0,008) là cái giá của ngưỡng 0,005: LBR ứng dụng chấp nhận thêm vài sự kiện điểm thấp để ít bỏ sót. Nhắc lại: S-0574 thuộc tập huấn luyện, nên con số này chỉ minh họa cơ chế; trên tập kiểm tra, LBR ứng dụng có độ phủ 0,8203 và độ chính xác theo giao nhau 0,7812.
:::

## Khung 2: Sinh mô tả

![Khung 2 của Hình 4.1](report/giai_thich_so_do/out/o02_caption.png){width=16cm}

### Ô "Mô tả theo mẫu, kiểm G1–G3" (xám)

Phép tính cố định. Với mỗi lớp có trong dòng thời gian, theo thứ tự lúc xuất hiện đầu tiên:

- $n$ = số sự kiện của lớp; khoảng = (bắt đầu sớm nhất, kết thúc muộn nhất); $s_{\max}$ = điểm lớn nhất của lớp;
- nhãn = "Phát hiện" nếu $s_{\max} \ge 0{,}4756$, ngược lại "Có thể có (độ tin cậy thấp)"; ngưỡng 0,4756 là phân vị 33,3% điểm sự kiện của LBR ứng dụng trên tập phát triển;
- mệnh đề = "{nhãn}: {cụm từ của lớp}, {n} lần, {bắt đầu}–{kết thúc} giây." (bỏ "{n} lần" khi $n$ = 1); bằng chứng = mã sự kiện đầu tiên của lớp.

Rồi kiểm từ cấm (G3); có từ cấm thì dừng với lỗi chứ không lưu.

::: {custom-style="Ví dụ"}
S-0574, lớp `birds`: 3 sự kiện (mã 1, 4, 6), sớm nhất 0,26 s, muộn nhất 14,52 s, điểm lớn nhất 0,974 ≥ 0,4756 → "Phát hiện: tiếng chim, 3 lần, 0,3–14,5 giây.", bằng chứng sự kiện 1. Lớp `cicadas_and_crickets`: 6 sự kiện, 0,81–31,26 s, điểm lớn nhất 0,995 → "Phát hiện: tiếng côn trùng như ve sầu hoặc dế, 6 lần, 0,8–31,3 giây.", bằng chứng sự kiện 2. Để ý: bằng chứng là sự kiện đầu tiên của lớp (sự kiện 1, điểm 0,114), không phải sự kiện điểm cao nhất.
:::

Hai câu mô tả của S-0574:

{{MÃ:caption_vi}}

{{MÃ:caption_en}}

### $d$ = mô tả + sự kiện (Việt, Anh)

Chấm rẽ nhánh phía trên cho thấy hai đường cùng vào $d$: đường "dòng thời gian" qua bộ sinh mô tả, đường "các sự kiện" đi thẳng. Văn bản đầy đủ của $d$ cho S-0574 (đúng như lưu trong kho):

{{MÃ:document}}

Phần "[caption]" là hai câu mô tả; phần "[canonical event summary]" là 9 sự kiện, mỗi dòng "lớp bắt đầu–kết thúc (điểm)"; dòng "duration …" ghi độ dài, số sự kiện và số âm chồng nhau nhiều nhất (ở đây 2, ví dụ tiếng chim và côn trùng cùng lúc ở 7,5–9,6 s); dòng "classes …" liệt kê lớp.

### Ô "BGE-M3: $f(d)/\lVert f(d) \rVert$" (vàng) → $e_r \in \mathbb{R}^{1024}$, lưu vào kho

$f$ là mô hình BGE-M3; chia cho độ dài để vector có độ dài 1. Nhờ vậy tích vô hướng của hai vector chính là cosin của góc giữa chúng: $e_r \cdot u = \cos(e_r, u)$, và khoảng cách cosin bằng $1 - e_r \cdot u$. Mũi tên từ $e_r$ đi xuống ô truy hồi của khung 3: vector này được dùng lại mỗi khi có câu hỏi.

## Khung 3: Hỏi đáp (RAG), từng phép tính trên một câu hỏi thật

![Khung 3 của Hình 4.1](report/giai_thich_so_do/out/o02_qa.png){width=16cm}

Câu hỏi chạy xuyên suốt: **"Có tiếng chim trước tiếng còi xe không?"**, trên kho 20 bản ghi.

### Câu hỏi $q$ và chấm rẽ nhánh

Câu hỏi đi hai đường song song: đường trên thành bộ lọc $F$, đường dưới thành vector $u$. Hai đường độc lập, hợp lại ở ô truy hồi.

### Ô "LLM, lược đồ JSON" (vàng) → $F = (c_1, \text{quan hệ}, c_2)$

Lời nhắc gửi cho Qwen3.5-9B gồm 10 tin nhắn: một chỉ dẫn hệ thống, bốn cặp ví dụ (câu hỏi mẫu và bộ lọc đúng), và câu hỏi thật kèm danh sách 21 lớp (tên tiếng Anh và tiếng Việt) và bốn điều kiện. Chỉ dẫn hệ thống:

{{MÃ:system_prompt}}

Lược đồ JSON có ba biến thể loại trừ nhau (`classes_all`, `temporal`, `duration`), nên mỗi lần mô hình trả đúng một loại bộ lọc; tên lớp chỉ được lấy từ 21 lớp, điều kiện chỉ từ bốn điều kiện. Đầu ra thô của mô hình cho câu hỏi ví dụ:

{{MÃ:parser_raw}}

Ghi chú trên hình "vd. trước: $a.t_{\mathrm{off}} \le b.t_{\mathrm{on}} + \varepsilon$" là định nghĩa của một trong bốn điều kiện thời gian giữa sự kiện $a$ (lớp $c_1$) và sự kiện $b$ (lớp $c_2$) trong cùng bản ghi:

| Điều kiện | Định nghĩa | Đọc là |
|---|---|---|
| before (trước) | $a.t_{\mathrm{off}} \le b.t_{\mathrm{on}} + \varepsilon$ | $a$ kết thúc trước khi $b$ bắt đầu |
| after (sau) | $a.t_{\mathrm{on}} \ge b.t_{\mathrm{off}} - \varepsilon$ | $a$ bắt đầu sau khi $b$ kết thúc |
| overlaps (chồng nhau) | $a.t_{\mathrm{on}} < b.t_{\mathrm{off}}$ và $b.t_{\mathrm{on}} < a.t_{\mathrm{off}}$ | hai sự kiện có lúc cùng xảy ra |
| within (nằm trong) | $a.t_{\mathrm{on}} \ge b.t_{\mathrm{on}}$ và $a.t_{\mathrm{off}} \le b.t_{\mathrm{off}}$ | $a$ nằm gọn trong $b$ |

Dung sai $\varepsilon$ mặc định là 0. Mỗi điều kiện được viết một lần bằng SQL (để truy hồi) và một lần bằng Python (để tính mức liên quan khi đánh giá); một kiểm thử bảo đảm hai cách viết cho cùng kết quả.

::: {custom-style="Vì sao"}
Câu hỏi ví dụ này gần giống một ví dụ mẫu trong lời nhắc ("Where are birds heard before a horn?"), nên dễ. Độ đúng thật của bộ phân tích được đo trên tập câu riêng: 0,855 với câu theo khuôn và 0,925 với câu diễn đạt lại.
:::

### Ô "BGE-M3: $f(q)/\lVert f(q) \rVert$" (vàng) → $u \in \mathbb{R}^{1024}$

Cùng mô hình với bước 2.5, áp lên câu hỏi. Vector $u$ có độ dài 1.

### Ô "$R = \text{top-}10_{\,r \models F}\; e_r \cdot u$; $|R| < 10$: bù không lọc" (xám)

Đọc công thức: trong các bản ghi $r$ thỏa bộ lọc $F$ (ký hiệu $r \models F$), lấy 10 bản ghi có $e_r \cdot u$ lớn nhất (gần nghĩa nhất). Nếu ít hơn 10 bản ghi thỏa $F$, lấp chỗ trống bằng các bản ghi gần nghĩa nhất còn lại, không xét bộ lọc (chế độ bổ sung).

::: {custom-style="Ví dụ"}
Trong 20 bản ghi, chỉ S-0031 và S-0339 thỏa "birds trước horn". Ví dụ S-0031: tiếng chim 23,07–25,04 s, còi xe 65,33–68,86 s, và 25,04 ≤ 65,33 + 0. Hai bản ghi này được xếp theo $e_r \cdot u$ (S-0031 0,644 trước S-0339 0,601), rồi 8 chỗ còn lại lấp bằng các bản ghi gần nghĩa nhất không thỏa bộ lọc.
:::

Bảng dưới là 12 bản ghi gần nghĩa nhất theo $e_r \cdot u$, và vị trí của chúng trong danh sách trả về:

{{BẢNG:cosine}}

::: {custom-style="Vì sao"}
Bảng cho thấy vì sao cần bộ lọc: các giá trị $e_r \cdot u$ rất sát nhau (0,56 đến 0,64), và S-0339 chỉ đứng thứ 5 theo nghĩa, sau ba bản ghi không thỏa bộ lọc. Vector biết bản ghi "nói về" chim và xe, nhưng không biết thứ tự thời gian; bộ lọc kiểm chính xác thứ tự đó. Ngược lại, khi ít bản ghi thỏa bộ lọc, phần bổ sung vẫn cho người dùng kết quả gần nghĩa, nhưng được gắn nhãn rõ để không bị hiểu là câu trả lời.
:::

### Ô "Bằng chứng: sự kiện làm F đúng" (xám)

Với mỗi bản ghi thỏa bộ lọc, hệ thống đọc lại các sự kiện đã lưu, kiểm lại $F$ và chọn cặp $(a, b)$ đầu tiên thỏa điều kiện:

- S-0031: tiếng chim (sự kiện 2) 23,07–25,04 s; còi xe (sự kiện 4) 65,33–68,86 s.
- S-0339: tiếng chim (sự kiện 1) 0,56–3,84 s; còi xe (sự kiện 8) 87,58–89,36 s.

Tám bản ghi gần nghĩa không có bằng chứng.

### Ô "Câu trả lời theo mẫu, ≤ 3 bản ghi" (xám) → câu trả lời kèm bằng chứng

Câu trả lời thật của hệ thống:

{{MÃ:answer_1}}

Mỗi khoảng thời gian trong câu trả lời là một sự kiện bằng chứng ở trên, làm tròn một chữ số. Bộ kiểm độc lập đọc lại văn bản câu trả lời và đối chiếu mọi cặp (lớp, khoảng thời gian) với bằng chứng: ở cả bốn câu hỏi ví dụ, không có khẳng định nào thiếu bằng chứng.

## Bốn câu hỏi chạy thật

{{BẢNG:questions}}

Câu trả lời của ba câu còn lại:

{{MÃ:answer_2}}

{{MÃ:answer_3}}

{{MÃ:answer_4}}

::: {custom-style="Vì sao"}
Ba điều nên biết khi đọc câu trả lời. Một, chỉ 3 bản ghi được trích dù có thể có nhiều hơn 3 bản ghi thỏa bộ lọc (câu 2 có 4, câu 3 có 5): giới hạn này giữ câu trả lời ngắn; mọi bản ghi vẫn có trong danh sách kết quả. Hai, chữ "sau đó" chỉ có nghĩa là sự kiện sau bắt đầu muộn hơn, không có nghĩa là sự kiện trước đã kết thúc: ở câu 2, trong S-0031 tiếng chim 23,1–25,0 s nằm trong khoảng xe chạy qua 0,8–41,3 s nhưng vẫn được nối bằng "sau đó". Ba, câu trả lời không mang nhãn rào đón như mô tả: ở câu 1, tiếng chim trong S-0339 có điểm chỉ 0,100 nhưng vẫn được nêu như mọi bằng chứng khác (lần này nhãn gốc của S-0339 có tiếng chim 2,09–13,64 s, nên câu trả lời đúng).
:::

# Đặt hai hình cạnh nhau: S-0574 đi hết hệ thống

| Bước | Ô trên Hình 1.2 | Đối tượng trên Hình 4.1 | Dữ liệu của S-0574 |
|---|---|---|---|
| 1.1–1.2 | Tiền xử lý | $x$ | 31,38 s, 44,1 kHz → 502.096 mẫu 16 kHz |
| 1.3 | Tiền xử lý | $x \in \mathbb{R}^{160000}$ | 6 cửa sổ, bắt đầu 0; 5; 10; 15; 20; 21,39 s |
| 1.4 | Tiền xử lý | $X \in \mathbb{R}^{128 \times 1000}$ | 6 phổ log-mel |
| 1.5 | Frame-MobileNet 5 mô hình | $H_k$, $Z_k$ | mỗi cửa sổ, mỗi mô hình: 250 × 960 → 1.000 × 21 |
| 1.6–1.7 | Frame-MobileNet 5 mô hình | $P$ | 3.139 × 21; $P$(18,00 s, côn trùng) = 0,5778 |
| 1.8 | cSEBB | các hộp, điểm $\bar{s}$ | 42 hộp; 11 từ 0,5; 2 từ 0,9 |
| 1.9 | LBR | các hộp, điểm $s'$ | 11 giữ, gộp còn 9 |
| 1.10 | Dòng thời gian | dòng thời gian | 9 sự kiện, 2 lớp |
| 2.1–2.3 | Mô tả theo mẫu | Mô tả theo mẫu | "Phát hiện: tiếng chim, 3 lần, 0,3–14,5 giây. …" |
| 2.4 | Tài liệu | $d$ | 2 câu mô tả, 9 dòng sự kiện, 2 dòng tổng |
| 2.5 | BGE-M3 | $e_r$ | vector 1024 chiều, độ dài 1 |
| 3.1–3.8 | Hỏi đáp | $q \to F$, $u \to R \to$ bằng chứng → câu trả lời | với câu hỏi "chim trước còi xe", S-0574 không thỏa bộ lọc (không có còi xe); nó đứng thứ 8 trong danh sách, là kết quả gần nghĩa |

# Câu hỏi hội đồng có thể hỏi về hai hình

Các câu trả lời dưới đây chỉ dùng số và nhận định có trong báo cáo v3.

**Đề tài có dùng RAG không, RAG nằm ở đâu?** Có, ở chức năng 3 (khung "3. Hỏi đáp (RAG)" trên cả hai hình). Kho tri thức là kho sự kiện do hai chức năng đầu tạo ra. R là truy hồi (nhúng câu hỏi bằng BGE-M3 và câu SQL lọc $F$ rồi xếp hạng cosin, bước 3.4–3.6), A là ghép bằng chứng (bước 3.7), G là sinh câu trả lời (bước 3.8). Khâu G dùng mẫu câu thay cho mô hình ngôn ngữ; mô hình ngôn ngữ chỉ dùng để hiểu câu hỏi (bước 3.2).

**Vì sao cần LBR khi đã có cSEBB?** Chẩn đoán trên dự đoán ngoài mẫu cho thấy hệ cơ sở chỉ khớp 592 trong 3.294 sự kiện; 789 sự kiện bị bỏ dù mô hình cho xác suất từ 0,9 (hộp bị loại), và nhiều hộp lệch biên đầu. Nếu biết trước biên đúng, sửa biên trong ±1 s đã nâng F1 micro ngoài mẫu từ 0,2342 lên 0,4641. LBR học cách sửa đó: ngoài mẫu 0,2342 → 0,3332; trên tập kiểm tra 0,1806 → 0,2965 (hiệu +0,1159 [+0,0741; +0,1593]).

**LBR học trên dữ liệu nào, có rò nhãn không?** Học trên dự đoán ngoài mẫu của 564 bản ghi tập huấn luyện và tập phát triển, bằng học chéo lồng nhau 5 phần, nên nhãn của phần $k$ không bao giờ dùng khi áp lên phần $k$. Tập kiểm tra chỉ dùng một lần ở N7, sau khi cấu hình đã khóa.

**Vì sao ứng dụng chạy LBR ứng dụng chứ không chạy LBR chính?** LBR chính tăng F1 theo sự kiện nhưng không tăng độ phủ sự kiện (0,5108 so với 0,5351 của hệ cơ sở trên tập kiểm tra). Mô tả và câu trả lời chỉ đúng tới mức sự kiện được phát hiện, nên ứng dụng dùng cấu hình ưu tiên không bỏ sót: độ phủ 0,8203, độ chính xác theo giao nhau 0,7812. Với truy hồi kết hợp, nDCG@10 trên kho LBR ứng dụng là 0,670, so với 0,383 (hệ cơ sở) và 0,404 (LBR chính), và trả lời được 95/97 câu. Cái giá là tỷ lệ trích đúng nhãn gốc thấp hơn (0,712 so với 0,915 của hệ cơ sở).

**Vì sao 5 mô hình và cửa sổ chồng nhau?** 5 mô hình vì học 5 phần để có dự đoán ngoài mẫu (N3, N4), và trung bình 5 mô hình ổn định hơn một mô hình. Cửa sổ chồng nhau với trọng số tam giác vì mô hình đoán kém ở mép cửa sổ, nơi thiếu ngữ cảnh một phía.

**Câu hỏi tiếng Việt tìm tài liệu thế nào?** BGE-M3 là mô hình nhúng đa ngữ, và tài liệu $d$ chứa cả mô tả tiếng Việt lẫn tiếng Anh. Bộ lọc $F$ dùng tên lớp tiếng Anh cố định nên không phụ thuộc ngôn ngữ câu hỏi.

**Nếu mô hình ngôn ngữ hiểu sai câu hỏi thì sao?** Lược đồ JSON chặn lớp và điều kiện không tồn tại, nhưng không chặn hiểu sai nghĩa. Vì vậy bộ lọc hiện thành thẻ cho người dùng sửa, và độ đúng được báo riêng (0,855 và 0,925). Khi mô hình ngôn ngữ tắt, người dùng vẫn lọc tay được.

**Hệ thống chạy nhanh không?** Trung vị 3,89 s để phân tích một bản ghi, nhanh hơn thời gian thật khoảng 14 lần; truy vấn 0,22 s (đo trên một máy). Đầu ra của dịch vụ khớp 691 trên 692 sự kiện so với kết quả đã khóa.

# Nguồn và cách dựng lại tài liệu này

- Hai hình: `report/gon4_figures/o01v4d_system_overview.png` (`scripts.build_system_overview_v4 --style d`) và `report/gon4_figures/o02v4_operation_chain.png` (`scripts.build_operation_chain_v4`).
- Nội dung phương pháp và các số kết quả: `report/gon4_src/03_du_lieu.md`, `04_phuong_phap.md`, `05_trien_khai.md`, `06_ket_qua.md` của báo cáo v3.
- Mã: `ml/inference` (suy luận), `ml/models/frame_mn_finetune.py` (Frame-MobileNet), `ml/postprocessing` (ghép cửa sổ, cSEBB, LBR), `ml/captioning/grouped.py` (mô tả), `ml/retrieval` (tài liệu, bộ phân tích câu hỏi, điều kiện thời gian, truy hồi, câu trả lời), `db/migrations/001_event_store.sql` (kho).
- Dựng lại (cần mô hình đang phục vụ; phần hỏi đáp cần llama.cpp chạy ở cổng 8081):

```text
.venv/Scripts/python.exe report/giai_thich_so_do/trace_pipeline.py S-0574,S-0339,...
.venv/Scripts/python.exe report/giai_thich_so_do/qa_examples.py
.venv/Scripts/python.exe report/giai_thich_so_do/plot_example.py
.venv/Scripts/python.exe report/giai_thich_so_do/build_docx.py
powershell -File scripts/update_docx_fields.ps1 -Path report/giai_thich_hai_so_do.docx
```

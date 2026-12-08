# Kiểm tra bản gọn v2

Bản v2 là bản sao của bản gọn (bản chính), viết gọn lại và dễ đọc hơn. Bản gốc
`report/Khoa_luan_environmental_audio_rag_ban_gon.{docx,pdf}` và nguồn `report/gon_src/`
giữ nguyên.

- Nguồn: `report/gon2_src/` (chép từ `report/gon_src/` ngày 07/12/2026 rồi sửa).
- Hình mới: `report/gon2_figures/` (sinh bằng `scripts.build_gon2_figures`, có `manifest.json`).
- Bảng riêng của v2: `report/gon2_tables/` (hiện chỉ có bảng khối lượng).
- Kết quả: `report/Khoa_luan_environmental_audio_rag_ban_gon_v2.{docx,pdf}`.

Dựng lại (hình n08 sinh trước bằng `.venv/Scripts/python.exe -m scripts.build_erd_figure`):

```bash
.venv/Scripts/python.exe -m scripts.build_midterm_report --source report/gon2_src \
  --output report/Khoa_luan_environmental_audio_rag_ban_gon_v2.docx \
  --bibliography report/gon2_src/bibliography.bib
.venv/Scripts/python.exe -m scripts.set_docx_image_widths report/Khoa_luan_environmental_audio_rag_ban_gon_v2.docx \
  --width report/gon_figures/o01_system_overview.png=15.5 \
  --width report/gon_figures/o02_operation_chain.png=15.5 \
  --width report/gon_figures/f03a_demo_upload_timeline.png=15.5 \
  --width report/gon_figures/f03b_demo_query_evidence.png=15.0
powershell -File scripts/update_docx_fields.ps1 -Path report/Khoa_luan_environmental_audio_rag_ban_gon_v2.docx
```

## Thay đổi chính

| Hạng mục | Bản gốc | Bản v2 |
|---|---|---|
| Số trang PDF | 134 | 111 |
| Chữ in đậm trong Chương 1–7 | nhiều nhãn đoạn in đậm | 4 chỗ (luận điểm, kết luận Câu hỏi nghiên cứu 1, hệ thống cuối) |
| Hình (kể cả phụ lục) | 38 | 33 (thêm 7 hình mới, bỏ 12 hình trùng ý với bảng hoặc hình khác) |

Bảy hình mới (`report/gon2_figures/`): n01 bản ghi S-0009 (Hình 1.1), n02 hai cách chấm một
sự kiện, n03 cặp trùng S-0233/Sirens-0046, n04 bốn điều kiện thời gian, n05 chế độ bổ sung,
n06 lịch sử dự án, n07 chuỗi độ phủ. Số trên n06, n07 đọc từ tệp kết quả đã khóa; hộp trong
n02, n04, n05 được kiểm bằng chính hàm chấm, hàm điều kiện và hàm bổ sung của hệ thống.

Hình 5.5 (sơ đồ thực thể – liên kết của kho sự kiện, `n08_erd`, thêm 08/12/2026) thay sơ đồ
bằng shape Word: đủ bảy bảng, mọi cột và kiểu dữ liệu, khóa chính và khóa ngoại, liên kết theo
ký hiệu chân quạ, đọc từ `db/migrations/001_event_store.sql` (`scripts.build_erd_figure`,
`tests/test_erd_figure.py`).

Nhật ký làm việc (cuối báo cáo) được viết lại theo yêu cầu người dùng ngày 08/12/2026: đủ 10
tuần, chia việc đều hơn thay vì bám lịch sử git, giữ đúng các mốc báo cáo nhắc tới (đo trên tập
kiểm tra 29/09, 14/10, 10/11; giữa kỳ 04/10; đóng băng 18/11). Ngày ghi dạng ngày/tháng, bảng
được ngắt trang.

Cấu trúc mục của Chương 3–6 giữ nguyên số mục, nên nhãn mục trên Hình 1.2 (tổng quan hệ thống)
vẫn đúng: `section_numbers(report/gon2_src) == section_numbers(report/gon_src)`. Ba mục được
gộp: 1.5 Phạm vi vào 1.4, 6.9 Thảo luận vào 6.8, 7.3 Mức khẳng định vào 7.2; hai tiểu mục
6.7.1 và 6.7.2 thành đoạn văn.

## Lỗi của bản gốc đã sửa trong v2

Mỗi dòng đối chiếu với mã hoặc tệp kết quả trước khi sửa. Chín dòng sau dòng "Tóm tắt, Abstract" do một lượt đọc kiểm chéo độc lập tìm ra; lượt này không thấy số nào sai.

| Chỗ | Bản gốc | Đúng là | Bằng chứng |
|---|---|---|---|
| 2.2.5, độ đúng thứ tự | tỷ lệ cặp lần nhắc *liền nhau* đúng thứ tự | mọi cặp lần nhắc | `ml/evaluation/grounding.py` (`_temporal_order`) |
| 2.2.5, ví dụ gọi tên quá cụ thể | "xe cứu thương" khi lớp là `sirens_and_alarms` | ví dụ đổi thành "tiếng súng" với `thunder_fireworks_gunshot`; "xe cứu thương" là từ cấm G3 trong từ điển tiếng Việt, không phải ví dụ gọi tên quá cụ thể | `ml/configs/caption_lexicon_vi.yaml` |
| 3.3, tìm bản trùng | ba tầng chạy "cả trong từng bộ lẫn giữa hai bộ" | tầng 1 và 2 chạy trong từng bộ; chỉ tầng 3 chạy cả giữa hai bộ | `scripts/find_duplicates.py` (bước `detect`) |
| 4.4, hai cấu hình LBR | chỉ khác ngưỡng | bộ chấm lại của LBR ứng dụng học theo tiêu chí giao nhau | ADR-0045 §11 |
| 6.3, quá khớp ngưỡng theo lớp | đặt ở đoạn SED v2 ("Cũng ở bước này") | đo trên ba nhánh A, B, C của SED v1 | ablation A2, CLAUDE §10 (24/09) |
| 6.7, độ đúng bộ lọc của chỉ ngữ nghĩa | "chỉ khoảng 27%" (mọi kho) | khoảng 27% ở ba kho độ phủ thấp, 49% ở kho LBR ứng dụng | `docs/measurements/rq3_modes_20261123.json` |
| 6.1, chỗ của bảng F1 theo lớp | Phụ lục B | Phụ lục C | `report/gon_src/90_phan_cuoi.md` |
| Phụ lục B | 50 ADR | 51 ADR | `docs/decisions/` |
| Tóm tắt, Abstract | LBR: 0,181 lên 0,297 (+0,116 [+0,074; +0,159]) | 0,1806 lên 0,2965 (+0,1159 [+0,0741; +0,1593]); 0,29649… làm tròn ba chữ số là 0,296, không phải 0,297 | `evaluation_phase_lbr_annotated.json` của B0 |
| 2.1, phần hồi quy của CRNN | "trong đề tài là BiGRU" | BiGRU chỉ có ở SED v1 và SED v2; Frame-MobileNet của hệ cơ sở không có phần hồi quy | `scripts/train_sed.py` (recipe `t2b`) |
| 2.2.5, gọi tên quá cụ thể | là "cờ" như hai chỉ số kia | là tỷ lệ lần nhắc dùng tên cụ thể hơn lớp | `ml/evaluation/grounding.py` |
| 3.4, chấm trên 142 bản ghi | chỉ SED v1 | SED v1 và SED v2 | `docs/thesis/tables/03_rq1.md`, mục 6.3 |
| 4.3 và 6.3, CNN14 nén 64 lần | nói như đặc điểm của CNN14 | là bản CNN14 trong mã của nhóm (gộp thời gian ở cả sáu khối); CNN14 gốc nén 32 lần | ADR-0030 §1 |
| 4.5, ngưỡng chung | áp cho mọi kết quả | số Câu hỏi nghiên cứu 1 với SED v1 dùng ngưỡng riêng từng lớp chọn trên tập phát triển | `postproc.json` của các run SED v1, ADR-0024 §6 |
| 6.3, độ nhạy dung sai | gộp vào câu "chẩn đoán trên tập phát triển" | đo trên tập kiểm tra | `docs/measurements/collar_sensitivity_20260924.json` |
| 6.4 và 7.3, kiểm LBR trên tổ hợp | "ba lần huấn luyện khác" | tổ hợp 3 hạt giống gồm cả hạt giống của hệ cơ sở | ADR-0043 §3 (P1) |
| 6.7, 7.2, "ba kho độ phủ thấp" | gồm kho hệ mốc | độ phủ của hệ mốc chưa đo; viết "ba kho của hệ mốc, hệ cơ sở và LBR chính" | `final_numbers_20261110.json` |
| 6.8, mặt trái của độ phủ cao | chỉ nêu mặt lợi | thêm ảo giác so với nhãn gốc tăng 0,022 lên 0,178 và trích đúng nhãn gốc giảm 0,915 xuống 0,712 | `caption_vs_gt_dev_20261124.json`, `final_numbers_20261110.json` |
| Bảng khối lượng (Phụ lục B) | 456 commit, 50 ADR (đếm 24/11) | đếm lại trên cây sạch ở commit `f713da9`; bảng riêng `report/gon2_tables/f12_workload.md`, bảng của bản chính giữ nguyên | `docs/measurements/workload_20261208.json` |

## Kiểm tra đã chạy

| Kiểm tra | Kết quả |
|---|---|
| `scripts.check_midterm_docx --source report/gon2_src` | 30/30 đạt |
| `scripts.check_report_acronyms --source report/gon2_src` | 0 vấn đề |
| `scripts.check_doc_claims` (thêm mẫu câu cho `gon2_src`) | 0 lỗi |
| Mục tài liệu tham khảo | 29/29 được trích |
| Số trong Chương 0–7 không có trong bản gốc, bảng đã khóa hay manifest hình | chỉ còn số suy ra trực tiếp (dung sai cuối 1,2 s = 0,2 × 6 s; 38 s là trung vị lớp `propeller_aircrafts`) và số mục |
| Nhãn mục của Hình 1.2 | khớp bản gốc |
| Trang chỉ có tiêu đề bảng ở phụ lục | đã hết (bảng dài được ngắt trang bằng marker `@@SPLITTABLE@@`) |

## Còn lại cho người dùng

- Nhật ký: cột "Ngày báo cáo GVHD" đang ghi theo lịch thứ Bảy hằng tuần (tuần 2 là 04/10);
  cần sửa theo ngày gặp thầy thật. Cột nhận xét để trống cho GVHD.
- Bản gốc (bản chính) vẫn ghi 0,297 trong Tóm tắt và Abstract (xem bảng trên).
- Slide: hình `x04` (`scripts/thesis_slides/figures.py`) ghi dự đoán B lệch 0,7 s, nhưng khoảng
  (2,9; 8,1) so với sự kiện (2,0; 8,0) lệch 0,9 s. Hình n02 của v2 dùng (2,7; 8,1), đúng 0,7 s.
- `scripts.thesis_slides.check_numbers` vẫn đối chiếu slide với DOCX bản gốc, không với v2.

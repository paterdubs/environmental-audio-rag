# CLAUDE.md

> **ĐỌC FILE NÀY ĐẦU TIÊN trong mỗi phiên làm việc mới.**
> **CẬP NHẬT Ở CUỐI MỖI BLOCK CÔNG VIỆC** (xem [§9](#9-giao-thức-cập-nhật)).
>
> Đây là **living context + progress tracker**. Nó trả lời *"đang ở đâu, làm gì
> tiếp"*. Nó **không** chứa đặc tả (→ [docs/SYSTEM.md](docs/SYSTEM.md)) và
> **không** chứa kế hoạch dài hạn (→ [docs/PLAN.md](docs/PLAN.md)).

---

## 1. Dự án là gì

**Grounded Environmental Audio Monitoring and RAG-based Event Retrieval**
Tên tiếng Việt (chốt 02/10/2026): **"Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự
kiện âm thanh môi trường dựa trên RAG"**. Khóa luận tốt nghiệp — Khoa học dữ liệu — IUH K18.

Hệ thống nhận recording môi trường liên tục → phát hiện sự kiện có định vị thời
gian (polyphonic SED) → sinh mô tả **bị ràng buộc vào event timeline** → lưu
event có cấu trúc → truy vấn lịch sử bằng RAG có trích dẫn recording/time span.

**Đóng góp nghiên cứu chính:**

- **C1** Grounded captioner có contract kiểm được bằng máy.
- **C2** Bộ metric đo factual grounding của caption âm thanh.
- **C3** Đo transfer isolated → continuous **có kiểm soát leakage xuyên dataset**.
- **C4** RAG trên event timeline có temporal predicate.

**Deadline:** **28/11/2026** (người dùng xác nhận 08/11; mốc 09/11 cũ đã lỗi thời). Đóng băng
giai đoạn P 18/11 (ADR-0043).

**Dự án này độc lập với `audio-security-rag`.** Không import artifact, không kế
thừa quyết định ngầm. Xem [ADR-0001](docs/decisions/ADR-0001-scope-and-datasets.md).

---

## 2. Bản đồ tài liệu

| File | Trả lời câu hỏi | Khi nào đọc |
|---|---|---|
| **CLAUDE.md** (file này) | *Đang ở đâu?* | **Mỗi phiên, đầu tiên** |
| [docs/PLAN.md](docs/PLAN.md) | *Làm gì, khi nào, nghiệm thu ra sao?* | Đầu mỗi tuần, khi chọn task |
| [docs/SYSTEM.md](docs/SYSTEM.md) | *Hệ thống là gì?* — đặc tả đầy đủ = khung báo cáo | Khi cần chi tiết kỹ thuật |
| [docs/DATA_PLAN.md](docs/DATA_PLAN.md) | *Chuẩn bị dữ liệu thế nào?* | **Suốt giai đoạn D1–D4** |
| [docs/taxonomy.md](docs/taxonomy.md) | 22 lớp nghĩa là gì, ranh giới ở đâu | Khi làm việc với nhãn hoặc caption |
| [docs/annotation_guideline.md](docs/annotation_guideline.md) | Quy ước xử lý nhãn | Khi viết parser nhãn |
| [docs/evaluation_protocol.md](docs/evaluation_protocol.md) | *Số nào có nghĩa, số đó KHÔNG nói gì* | **Trước khi báo cáo bất kỳ con số nào** |
| [docs/STATUS.md](docs/STATUS.md) | Snapshot đã đối soát, bằng chứng, giới hạn | Khi cần số liệu hiện hành |
| [docs/TRAINING_OPS_PLAN.md](docs/TRAINING_OPS_PLAN.md) | Tracking, kiểm tra, phân tích lỗi | Trước lần train mới |
| [docs/RELATED_WORK.md](docs/RELATED_WORK.md) | Văn liệu, mức xác minh V0–V4, nhật ký tra cứu (§10) | Khi viết Chương 2; **mỗi lần tra một nguồn** |
| **[docs/PAPER_NOTES.md](docs/PAPER_NOTES.md)** | *Phát hiện, kỹ thuật, nguồn, ý tưởng cho paper* — mỗi dòng trỏ artifact, kể cả kết quả âm tính | **Sau mỗi thí nghiệm**; khi viết báo cáo/paper |
| [docs/data_inventory.md](docs/data_inventory.md) | Số file/giờ theo class | Khi lo về dữ liệu |
| [docs/decisions/](docs/decisions/) | Vì sao chọn thế này | Khi định thay đổi kiến trúc |
| [docs/measurements/](docs/measurements/) | Số đo sinh tự động | Khi cần bằng chứng cho một claim |

---

## 3. Trạng thái hiện tại

**Cập nhật 22/12/2026 (tiếp 4) — Tài liệu hỏi đáp hội đồng (`report/hoi_dap_hoi_dong_v82.{docx,pdf}`, 46 trang).** Người dùng cần câu hỏi hội đồng có thể hỏi theo slide `report/slide_bao_ve_hoi_dong_v82.pptx` (tệp người dùng, chưa commit) kết hợp báo cáo v3, kèm câu trả lời và kết quả. 141 câu có câu trả lời mẫu: A mười hai câu gần như chắc chắn bị hỏi; B theo slide chính 3–18; C theo 20 slide phụ lục; D chủ đề chung (thống kê, mô hình, RAG, ứng dụng, dùng AI, tái lập); E câu vặn; cùng F tình huống, G 21 khái niệm nền, H câu hỏi lại hội đồng. Mỗi câu ghi người trả lời chính theo phân công Phụ lục D của báo cáo v3 (Phát: dữ liệu, LBR, sinh mô tả có ràng buộc, đánh giá; Tính: mô hình, kho sự kiện, truy hồi, ứng dụng), khác bảng tám mảng của tài liệu chuẩn bị 15/12 cũ. Mọi số đối chiếu với text của `KHOA_LUAN_v3.docx` và slide v82 bằng script nháp; chi tiết chỉ có ở ADR hoặc nhật ký (Q4_K_M, 0,50 so với 0,33 khi không học chéo, 52,6%, horn → sừng) được ghi nhãn. Nguồn `report/hoi_dap_hoi_dong/parts/*.md`, dựng bằng `report/hoi_dap_hoi_dong/build_docx.py` rồi `update_docx_fields.ps1`. Không số mới, không train, không mở test.

**Cập nhật 22/12/2026 (tiếp 3) — Tài liệu giải thích hai sơ đồ (`report/giai_thich_hai_so_do.{docx,pdf}`, 25 trang).** Người dùng muốn hiểu sâu Hình 1.2 và Hình 4.1 để ôn bảo vệ: từng ô làm gì, vào, ra, bên trong, ví dụ, vì sao; mỗi phép tính của Hình 4.1 có công thức và số thật. Ví dụ chạy lại đúng hệ đang phục vụ trên CPU cho 20 bản ghi TRAIN của ứng dụng minh họa (`report/giai_thich_so_do/trace_pipeline.py`, số sự kiện khớp `demo_seed_20261123`), bản ghi xuyên suốt S-0574 (tính tay $P$ tại 18,00 s = 0,5778 trùng hệ thống; 11 hộp qua LBR, gộp còn 9 sự kiện); bốn câu hỏi chạy thật qua Qwen3.5-9B và BGE-M3 trên kho 20 bản ghi trong bộ nhớ (`qa_examples.py`). Tài liệu ghi rõ ví dụ là bản ghi tập huấn luyện nên chỉ minh họa cơ chế; mọi số kết quả lấy từ báo cáo v3. Ghi nhận khi chạy: chữ "sau đó" trong câu trả lời chỉ nghĩa là bắt đầu muộn hơn (có thể chồng nhau), và câu trả lời không rào đón bằng chứng điểm thấp. Dựng bằng `report/giai_thich_so_do/build_docx.py` (Pandoc + python-docx) rồi `update_docx_fields.ps1`. Không số mới, không train, không mở test.

**Cập nhật 22/12/2026 (tiếp 2) — Hình 4.1 chuỗi phép tính vẽ lại cho khớp hình tổng quan (`report/gon4_figures/o02v4_operation_chain.png`, `scripts.build_operation_chain_v4`).** Ba khung theo ba chức năng (1. Phát hiện gồm cả hậu xử lý, 2. Sinh mô tả, 3. Hỏi đáp); dòng thời gian rẽ vào bước mô tả và tài liệu $d$ (mô tả + sự kiện, đúng `build_document`); câu hỏi rẽ LLM → F (trên) và BGE-M3 → u (dưới), hợp ở truy hồi, $e_r$ đi xuống từ khung sinh mô tả; thêm bằng chứng và câu trả lời theo mẫu ≤ 3 bản ghi (`MAX_CITED`); cSEBB tô vàng như hình tổng quan; phân số ghi 1/5 (⅕ cũ trông như ⅓). Hình cũ `report/gon_figures/o02_operation_chain.*` giữ cho báo cáo v2 và slide cũ. Báo cáo v3 vẫn 110 trang: hình đặt trước Bảng 4.2, Bảng 4.3 và 4.4 cho ngắt trang. Không số mới.

**Cập nhật 22/12/2026 (chốt) — Hình tổng quan kiểu d đã thay vào báo cáo v3 (`report/KHOA_LUAN_v3.{docx,pdf}`, vẫn 110 trang, kiểm 30/30).** Người dùng chốt `o01v4d_system_overview.png`. Thay ảnh Hình 1.2 ở `report/gon4_src/01_gioi_thieu.md` và viết lại đoạn dẫn: chú giải màu, viền đậm, R/A/G, chấm rẽ nhánh nay nằm trong lời văn vì hình không còn chú giải; hình gộp bước phụ nên không ghi số, Chương 4 vẫn đánh số N1–N7, 1.1–1.10, 2.1–2.5, 3.1–3.8 (sửa ba chỗ ở `04_phuong_phap.md` từng trỏ số hiệu trên hình). Slide v7 và v8 chưa thay ảnh. Không số mới, không train, không mở test.

**Cập nhật 22/12/2026 (tiếp) — Người dùng chọn kiểu b, thêm bản gọn `o01v4d_system_overview.png`.** Giữ nguyên kiểu b (hình minh họa, logo) nhưng bỏ số hiệu bước (N1…, 1.1…), bỏ chú giải màu và dải công cụ dưới hình; còn 15,5 × 15,6 cm. Tham số `clean` trong `Theme` (`--style d`). Giữ ký hiệu R, A, G trên hộp RAG (chú giải khâu phải nằm trong lời dẫn hình của báo cáo). **Chưa thay** hình trong báo cáo v3 và slide; chờ người dùng xem bản d.

**Cập nhật 22/12/2026 — Hình tổng quan hệ thống bản rút gọn, ba kiểu để chọn (`report/gon4_figures/o01v4{a,b,c}_system_overview.png`).** Người dùng thấy Hình 1.2 (v2, 31 hộp, 20,6 cm) quá to; muốn chỉ luồng chính của ba chức năng, chu trình huấn luyện và đánh giá chuẩn, mũi tên đúng, rẽ nhánh ở chỗ hai đầu vào/hai đầu ra, phát hiện + sinh mô tả một khối, hỏi đáp tách riêng. `scripts.build_system_overview_v4` vẽ 21 hộp (15,5 × 14,0 cm), ba kiểu: a chữ kiểu bài báo (bản chính đã thống nhất), b có hình minh họa và logo (17,0 cm), c khối tô màu theo chức năng. Rẽ nhánh đúng mã: chia tập → huấn luyện và tập kiểm tra giữ riêng tới N7; dòng thời gian → mô tả và tài liệu; câu hỏi → LLM (bộ lọc F) và BGE-M3, hợp ở truy hồi; tham số đã khóa đi xuống 1.5–1.7, 1.8, 1.9. Bước phụ gộp theo khoảng số nên số hiệu vẫn khớp Chương 4. Bản cân bằng trước đó `o01v3` (25 hộp) cũng giữ. **Chưa thay** hình trong báo cáo v3 và slide: chờ người dùng chọn kiểu (khi thay phải sửa câu 'mỗi bước một hộp' ở `report/gon4_src/01_gioi_thieu.md`). Không số mới, không train, không mở test.

**Cập nhật 22/12/2026 — Slide v8 từ bản v7 người dùng sửa tay (`report/slide_bao_ve_hoi_dong_v8.{pptx,pdf}`).** Người dùng đã sửa tay v7 trong PowerPoint (đổi hình thành hình vẽ, chỉnh bố cục) nên v8 không dựng lại từ mã: `scripts.thesis_slides.derive_v8` chép v7 rồi chỉ đổi chữ, vị trí, thứ tự (thao tác ở `pptx_ops`, nội dung ở `v8_content`, hình vẽ ở `v8_diagram`); v7 giữ nguyên làm bản gốc. Năm phần bám chương báo cáo v3: Phần 1 = Ch.1, Phần 2 = Ch.2 (2.1 ba chức năng, 2.2 độ đo, 2.3 học chuyển giao), Phần 3 = dữ liệu và Ch.4 (3.1 dữ liệu, 3.2 kiến trúc, 3.3 chỗ hỏng, 3.4 LBR, 3.5 mới: sinh mô tả và truy vấn, bốn điều kiện thời gian vẽ lại từ Hình 4.10), Phần 4 "Thực nghiệm" = Ch.5 (4.1 kiến trúc triển khai vẽ lại từ Hình 5.2, 4.2 giao diện Hình 5.5, 5.6), Phần 5 = Ch.6 và 7 (5.1–5.5). 20 slide chính, 20 phụ lục (thêm Bảng 6.8 DCASE, Hình 6.7 ba chế độ truy hồi, Bảng 6.11 bộ phân tích câu hỏi, Bảng 7.1 bảy mục tiêu). `check_numbers` chỉ còn 4 số trên hai slide người dùng tự vẽ (nhãn trục 0,1 và 1,0; điểm 0,88 và 0,51 của S-0156, đều là dữ liệu thật trước nằm trong ảnh). `check_style` còn báo các slide vẽ tay (đếm chữ trong hình vẽ, "không có hình"), giống v7. Không số mới, không train, không mở test.

**Cập nhật 21/12/2026 (tiếp 5) — Slide v7: phần Cơ sở lý thuyết làm lại.** Người dùng thấy phần 2 không ổn, muốn giới thiệu nhanh ba chức năng chính rồi học chuyển giao và độ đo, bỏ giải mã có ràng buộc. Phần 2 nay ba slide: 2.1 Ba chức năng chính (hình mới `report/slide_figures/z22_three_functions.png`, `figures_v7.functions_figure`: trên S-0009, sóng âm → dòng thời gian → câu mô tả, câu hỏi → đoạn thời gian; mô tả và câu trả lời là minh họa, cùng câu với y17), 2.2 Học chuyển giao (y02, AudioSet hơn 5.000 giờ, 527 lớp theo mục 2.4 báo cáo v3), 2.3 Độ đo (x04; mỗi chức năng một thước đo: F1 theo sự kiện và độ phủ, tỷ lệ ảo giác và bỏ sót, nDCG@10 và khẳng định thiếu bằng chứng). Bộ chính 17 slide, phụ lục 16. Không số mới, không train, không mở test.

**Cập nhật 21/12/2026 (tiếp 4) — Slide v7 thêm trang so LBR chính và LBR ứng dụng.** Người dùng muốn F1 của LBR chính và LBR ứng dụng trên cùng một trang. Slide chính mới 4.3 "LBR chính và LBR ứng dụng" (ba câu hỏi đổi thành 4.4): hình `report/slide_figures/z20_lbr_configs.png` (`scripts.thesis_slides.figures_v7`, đọc `docs/measurements/calibration_20261123.json`) gồm năm ô F1 micro 0,2 s, F1 macro, F1 micro 1 s, F1 theo đoạn 1 s, độ phủ sự kiện cho hệ cơ sở, LBR chính, LBR ứng dụng ở điểm F1 và ở điểm ưu tiên phát hiện; số lớn 0,2965 (LBR chính) và 0,8203 (độ phủ LBR ứng dụng ưu tiên phát hiện). Phụ lục thêm Bảng 6.7 "F1 theo bốn cách đo" kèm hàng đồng thuận hai lần gán nhãn. Slide 5.1 kết luận thay hình z18 bằng z21 (F1 theo sự kiện và độ phủ sự kiện của hệ cơ sở, LBR chính, LBR ứng dụng ở điểm ưu tiên phát hiện) và chỉ còn từ khóa, vì người dùng giải thích bằng lời. Nay 16 slide chính, 16 phụ lục, mười bảng. Số khớp Bảng 6.6, 6.7 của báo cáo v3. Không số mới, không train, không mở test.

**Cập nhật 21/12/2026 (tiếp 3) — Slide v7 rút gọn, phụ lục bảng số liệu, bỏ kịch bản.** Người dùng: 23 slide dài và lan man; bỏ ghi chú người nói và kịch bản; phụ lục cần bảng so sánh các mô hình trước khi chọn Frame-MobileNet và vài bảng số liệu quan trọng; hình kiến trúc lấy từ `KHOA_LUAN_v3.pdf`. Bộ chính còn 15 slide: bìa, nội dung, 1.1 bài toán và ba câu hỏi, 1.2 dữ liệu, 2.1 phát hiện sự kiện và độ đo, 2.2 RAG và giải mã có ràng buộc, 3.1 kiến trúc tổng quan (Hình 1.2 của báo cáo, `report/gon3_figures/o01v2_system_overview.png`), 3.2 chỗ hỏng hệ cơ sở, 3.3 LBR, 4.1 ngoài mẫu (+42%), 4.2 tập kiểm tra (+64%, +72%), 4.3 ba câu hỏi, 5.1 kết luận, liên hệ, cảm ơn. Phụ lục 15 slide (`defense7_appendix`): chín bảng chép đúng từ báo cáo v3 (Bảng 4.3, 4.4 hai vòng chọn bộ mã hóa ở đầu; 6.6, 6.5, 3.1 + 3.2, 6.2, 6.4, 6.9, 6.10; bỏ khoảng tin cậy trong ô ở 6.9, 6.10 và ghi rõ), cùng ví dụ sửa biên, chấm lại, cái giá của LBR, F1 theo lớp, đóng góp, so với văn liệu. Bốn slide bảng được 160 tiếng (`defense7_appendix.WORD_OVERRIDES`). Xóa `kich_ban_bao_ve_hoi_dong_v7.{md,docx,pdf}`; kịch bản các bộ cũ giữ vì bộ cũ dựng ghi chú từ đó. Kiểm số bằng `check_numbers --source report/KHOA_LUAN_v3.docx` (không còn check_sync). Không số mới, không train, không mở test.

**Cập nhật 21/12/2026 (tiếp 2) — Slide v7 theo mẫu của thầy (`report/slide_bao_ve_hoi_dong_v7.{pptx,pdf}`).** Thầy gửi mẫu `report/KLTN_Slide.pptx`; người dùng yêu cầu đổi gấp sang mẫu, bố cục năm phần 1 Tổng quan > 2 Cơ sở lý thuyết > 3 Mô hình đề xuất > 4 Thực nghiệm > 5 Kết luận, 15 phút, tái dùng hình và lời từ v6. Bộ v7 mở thẳng tệp mẫu (bìa, slide NỘI DUNG SmartArt năm phần, liên hệ, cảm ơn; bỏ slide công trình công bố theo người dùng), slide nội dung nền trắng, logo IUH góc trái, tiêu đề in hoa xanh 2E58A6, chữ Times New Roman (`kltn_theme`). 23 slide chính (bìa, nội dung, 1.1–5.2, liên hệ, cảm ơn) và 11 slide phụ lục lấy từ v6. Bìa và slide liên hệ ghi email hai sinh viên và hai giảng viên do người dùng đưa; ngày giữ như mẫu 23/12/2026; lớp ghi KHDL18A (mẫu ghi DHKHDL18, người dùng xem lại). Nội dung ở `defense7_{overview,model,results}`, ghép ở `defense_v7`. Kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v7.{md,docx,pdf}` (Phát 1–11, Tính 12–23; khoảng 2.550 tiếng, 15 phút; slide 8, 18, 20 có thể bỏ). `check_style` không tính logo là hình minh họa. Không số mới, không train, không mở test.

**Cập nhật 21/12/2026 (tiếp) — Slide v6 dùng hình ví dụ thay chữ, 19 slide chính.** Người dùng muốn mở rộng slide LBR bằng hình minh họa, thêm hình kết quả ở phần 4, làm lại bìa, slide nội dung và bài toán: "tất cả cần hình minh họa ví dụ thay vì dùng chữ". Bìa giữ chữ, nền mới giữ logo và mảng màu IUH, khung lục giác mang hình đề tài trên S-0009 (`y15_cover_bg`); nội dung là lộ trình năm chặng (`y16`); 1.1 là đầu vào → ba đầu ra trên S-0009 (`y17`; mô tả và câu trả lời ghi rõ là minh họa) — `figures_v6_story`. Phần LBR thay slide cơ chế bằng ba slide trên dự đoán ngoài mẫu thật của hệ cơ sở (`figures_v6_lbr`): 3.3 bốn bước trên S-0156 (`y11`), 3.4 sửa biên S-0443, 1/5 → 5/5 khớp (`y12`), 3.5 chấm lại S-0156, hộp 0,879 dưới ngưỡng 0,9 bị bỏ, 2/5 → 5/5 (`y13`); hai bản ghi là ví dụ chọn để minh họa, ghi trên slide, số khớp đối chiếu `event_counts_per_recording`. Phần 4 thêm F1 theo lớp trên tập kiểm tra (`z16`: 16 lớp tăng, 2 giảm, 3 bằng 0), ba câu hỏi thành ba biểu đồ (`z17`), kết luận có cặp cột F1 tăng, độ phủ không tăng (`z18`) — `figures_v6_results`, chỉ đọc tệp đánh giá đã lưu. Không còn slide chính chỉ có chữ. Lời đọc 2.580 tiếng (khoảng 15 phút; bỏ 6 slide ghi "có thể bỏ" còn khoảng 10–11 phút). Không số mới, không train, không mở test.

**Cập nhật 21/12/2026 — Slide hội đồng v6 cho 10–15 phút trình bày (`report/slide_bao_ve_hoi_dong_v6.{pptx,pdf}`).** Người dùng có 10–15 phút trình bày và 10–15 phút hỏi đáp; GVHD và phản biện đã nắm sâu hệ thống. Duyệt mạch năm phần (giới thiệu bài toán, luồng bài toán, điểm mới LBR, kết quả và độ đo, kết luận) và bố cục 16 slide; người dùng tự bỏ slide khi thiếu giờ (kịch bản ghi slide 2, 5, 10, 14 có thể bỏ, còn khoảng 10 phút). Phần 3 kể LBR theo mạch: bảy hướng đổi mô hình không vượt hệ cơ sở → tìm ra chỗ hỏng ở biên hộp (592/3.294 khớp, 789 sự kiện bị bỏ dù xác suất ≥ 0,9) → cơ chế LBR → bước ngoặt ngoài mẫu 0,2342 → 0,3332. 10 slide phụ lục "dành cho hỏi đáp" sau slide cảm ơn (kiến trúc, dữ liệu, kiểm trùng, ví dụ S-0446, cái giá của LBR, quá trình cải thiện, ba câu hỏi, so với văn liệu). Bốn hình mới `report/slide_figures/y10_flow, z14a_oof_models, z14b_oof_lbr, z15_fn_breakdown` (`scripts.thesis_slides.figures_v6`, cùng dữ liệu với c02 và `lbr_diagnosis_20261109`). Nội dung ở `defense6_{intro,lbr,results,appendix}`, ghép ở `defense_v6`; tách thân slide v5 thành hàm `*_body` để dùng lại (bộ v5 dựng lại trùng nội dung). Kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v6.{md,docx,pdf}` (Phát slide 1–7, Tính 8–16, khoảng 13 phút; phụ lục có gợi ý trả lời). Số đối chiếu với bản nộp mới nhất `KHOA_LUAN_v3.docx` (`check_numbers`/`check_sync` có thêm `--source`); vì vậy đổi "29–57%" của v5 (không có trong v3) thành 27% và viết rõ kết hợp thua chỉ ngữ nghĩa ở ba trong bốn kho. Không số mới, không train, không mở test.

**Cập nhật 20/12/2026 (tiếp) — Báo cáo version 3 rút gọn (`report/KHOA_LUAN_v3.{docx,pdf}`, 110 trang).** Người dùng thấy v2 nhiều chữ, khó đọc, thuật ngữ khó; muốn 100–110 trang và tên hình/bảng ngắn hơn trong hai danh mục. Nguồn mới `report/gon4_src/` (sao từ `gon3_src`; v2 giữ nguyên). Thân bài Chương 1–7 từ 27.442 xuống 21.616 từ; câu ngắn, bớt thuật ngữ, viết đầy đủ viết tắt ở lần đầu. Mọi chú thích hình/bảng rút còn vài từ (ví dụ "Kết quả chính", "Tổng quan hệ thống"); hai danh mục tự sinh lại. Bỏ 5 hình (Chương 6: hiệu RQ1 theo seed, các hiệu chính, trần độ phân giải; Chương 5: luồng hỏi đáp trùng sơ đồ ba khâu RAG, ảnh chip) và 2 bảng (công nghệ trùng Hình 5.1, F1 theo lớp hệ cơ sở trùng hình F1 theo lớp); số vẫn có trong lời văn. Giữ nguyên mục 4.3, 4.5, 4.7, hình chuỗi phép tính và hình dòng thời gian. Không số mới (so với `gon3_src`), không train, không mở test.

**Cập nhật 20/12/2026 — Báo cáo version 2 theo góp ý của thầy (`report/KHOA_LUAN_v2.{docx,pdf}`, 131 trang).** Thầy chỉ ra bốn chỗ thiếu; người dùng duyệt kế hoạch và yêu cầu làm trên bản sao. Nguồn mới `report/gon3_src/` (sao từ `gon2_src`; `KHOA_LUAN.docx` cũ giữ nguyên). (1) RAG: mục 2.6 có công thức RAG, bảng so với RAG gốc; mục 4.7 tách khâu R (bước 3.4–3.6), A (3.7), G (3.8, mẫu câu tất định, không dùng mô hình ngôn ngữ theo yêu cầu người dùng); mô hình ngôn ngữ chỉ ở bước hiểu câu hỏi. (2) Chương 4 viết lại theo ba chức năng, mục 4.6 sinh mô tả và 4.7 truy vấn chi tiết ngang mục phát hiện (bước, công thức, ví dụ). (3) Mục 4.5 "Tinh chỉnh biên và chấm lại hộp sự kiện (LBR)": động cơ, đặc trưng 147 chiều, đích, mô hình, học chéo lồng nhau, ba cấu hình, ví dụ S-0446 (`scripts.build_lbr_example`). (4) Sơ đồ tổng quan mở rộng từ hình cũ, giữ phong cách: N1–N7, 1.1–1.10, 2.1–2.5, 3.1–3.8, LBR viền đậm (`scripts.build_system_overview_v2` → `report/gon3_figures/o01v2_*`; đánh số Hình 1.2). Thêm mục 4.3 "Vì sao chọn Frame-MobileNet" (hai vòng chọn trên tập phát triển, ghi rõ không chứng minh hơn mọi mô hình). Ba sơ đồ khối mới `lbrnested`, `captionflow`, `ragflow`. Không train, không mở test, không số mới.

**Cập nhật 15/12/2026 (đêm) — Slide v5 có phần đóng góp.** Theo ý thầy (tách rõ cái của nhóm, cái phát triển thêm, cái dùng lại; đặt cạnh văn liệu), bộ v5 thêm phần 8 "Đóng góp và kết luận", nay 26 slide: 8.1 sơ đồ bốn mức đóng góp theo năm khâu hệ thống (`report/slide_figures/y09_contribution_map.png`, `figures_v5.contribution_map_figure`), 8.2 so với công trình gần nhất (Ebbers 2024, Schmid 2026, ECHO, TAC, Weck & Serra, Wijngaard, LA-RAG, Fredianelli; cách tả theo Chương 2 bản gọn), 8.3 đóng góp chính (LBR là phần nhóm đề xuất; ba điều nhóm tìm ra: 11 đoạn trùng, 789 sự kiện bị bỏ, độ phủ), 8.4 kết luận (chuyển từ 7.6). Slide cũ có nhãn mức đóng góp sau tên phần (`plain.LEVELS`, tham số `tags` của `plain.page`). Nội dung phần 8 ở `defense5_end`. Bìa và slide cảm ơn giữ giảng viên thứ hai người dùng tự thêm vào pptx (`defense5_end.ADVISORS`). Slide 8.2 được 105 tiếng (`WORD_OVERRIDES`, `check_style.limits_for`). Kịch bản thêm slide 22–24, khoảng 23 phút. Không số mới: check_sync, check_numbers, check_style 0 lỗi.

**Cập nhật 15/12/2026 (khuya, tiếp) — Nền và khung cho slide v5.** Người dùng thấy nền trắng quá trống, muốn có nền và hình khối. Slide nội dung nay có nền xám xanh nhạt `EEF2F7`, nội dung đặt trong một khung trắng bo góc có bóng mờ, góc phải trên có họa tiết lấy từ bìa IUH (tam giác xanh đậm, dải xanh, vạch vàng chéo; slide cảm ơn dùng bản màu đảo). Chỉ đổi `plain.page` (`panel`, `corner`); nội dung, số, kịch bản không đổi.

**Cập nhật 15/12/2026 (khuya) — Kịch bản v5 giọng nói tự nhiên, bản Word; slide v5 bớt trống.** Kịch bản `kich_ban_bao_ve_hoi_dong_v5.md` viết lại theo giọng nói với thầy (xưng nhóm em, em), giữ đủ mọi số; bản Word/PDF `report/slide/kich_ban_bao_ve_hoi_dong_v5.{docx,pdf}` (24 trang, `script_docx --source` + `update_docx_fields.ps1`). Người dùng thấy slide vẫn "đơn giản quá": bìa bố cục lại (dòng loại khóa luận, tên đề tài 26 pt, hai cột sinh viên/GVHD), slide Nội dung thành lưới hai cột có mục con, mỗi slide nội dung có dòng tên phần phía trên tiêu đề, một câu ý chính xám dưới tiêu đề và vạch tiến độ bảy phần ở góc phải; slide cảm ơn viết lại theo thầy. Giới hạn chữ của test bộ v5 nâng 60 → 80 tiếng/slide. Biểu đồ z10/z12/z13 cắt khung theo chữ (Arial làm cụt tiêu đề z12). Không số mới; check_sync, check_numbers, check_style 0 lỗi.

**Cập nhật 15/12/2026 (tối) — Bố cục bộ slide v5.** Người dùng duyệt nội dung, yêu cầu sửa bố cục cho chuyên nghiệp vì thầy chú trọng bố cục. `plain.py` viết lại thành lưới cố định: hình bên trái và cột chữ canh giữa theo chiều cao hình (`figure_side`), hoặc hình giữa và hàng chữ dưới (`figure_row`), slide chữ canh giữa dọc (`text_rows`); chú thích nghiêng xám cùng kiểu ngay dưới hình, hình dựng tay ghi "Minh họa/Sơ đồ dựng tay". Màu số theo luật: xanh đậm là số thường, xanh lá là cải thiện, đỏ là vấn đề tìm ra. Ba biểu đồ báo cáo vẽ lại bằng Arial cho cùng phông với slide (`figures_v5.report_charts_sans` → `report/slide_figures/z10, z12, z13`, cùng dữ liệu với c10/c12/c13). Nội dung, số và kịch bản không đổi; check_sync, check_numbers, check_style 0 lỗi.

**Cập nhật 15/12/2026 (tiếp) — Bộ slide hội đồng v5 kiểu đơn giản.** Người dùng thấy v4 vẫn nhiều chữ và "giống AI" (thẻ màu, chip, dải kết luận), duyệt bố cục bảy phần (giới thiệu bài toán, tổng quan hệ thống, cơ sở lý thuyết, dữ liệu, phương pháp và quá trình cải thiện, độ đo, kết quả). `scripts.build_defense_slides --style v5` → `report/slide_bao_ve_hoi_dong_v5.{pptx,pdf}`: 23 slide (bìa, nội dung, 21 slide đánh số mục 1.1–7.6 theo đúng bảy phần người dùng đưa; không có ô số phần), không phụ lục, nền trắng, mỗi slide một hình lớn và vài từ khóa hoặc số lớn (khối `scripts/thesis_slides/plain.py`, nội dung `defense5_intro`, `defense5_results`, ghép ở `defense_v5`). Năm hình nền trắng mới `report/slide_figures/y01–y03, y07, y08` (`scripts.thesis_slides.figures_v5`; y01–y03 là minh họa dựng tay, có ghi trên slide; y07/y08 là bản nền trắng của x07/x08). Ghi chú đọc từ kịch bản viết tay `report/slide/kich_ban_bao_ve_hoi_dong_v5.md` (Phát 1–11, Tính 12–23, khoảng 18 phút). Sửa hình x04: dự đoán B vẽ lệch 0,9 s trong khi nhãn ghi 0,7 s, nay vẽ đúng 0,7 s (bộ v3/v4 đã dựng vẫn nhúng ảnh cũ cho tới khi dựng lại). v4 và v3 giữ làm dự phòng. Không train, không mở test, không số mới.

**Cập nhật 15/12/2026 — Bộ slide hội đồng v4 rút gọn (15–20 phút).** Người dùng chỉ có 15–20 phút trình bày, duyệt bản rút gọn chỉ giữ trọng điểm. `scripts.build_defense_slides --style v4` → `report/slide_bao_ve_hoi_dong_v4.{pptx,pdf}`: 16 slide chính gọi lại nguyên các hàm slide v3 (hình, số không đổi; slide chế độ bổ sung đổi tiêu đề thành slide Câu hỏi 3) và 9 slide phụ lục giữ ghi chú v3. Ghi chú 16 slide chính đọc từ kịch bản viết tay `report/slide/kich_ban_bao_ve_hoi_dong_v4.md` (Phát 1–8, Tính 9–16; 2.369 tiếng, khoảng 15 phút). `check_sync` có thêm `--main N --no-glossary` cho bộ này. Kịch bản v4 sửa câu sai có trong ghi chú v3 ("LBR chính và ứng dụng cùng bộ học, khác ngưỡng"; đúng theo ADR-0045 §11 là bộ chấm lại của LBR ứng dụng học nhãn giao nhau). Bộ v3 giữ nguyên làm dự phòng khi hội đồng hỏi phần đã bỏ. Không train, không mở test, không số mới.

**Cập nhật 09/12/2026 — Bản hoàn thiện `v1.0`.** Chạy lại demo sau đợt dọn: `demo_check.ps1` đạt, kịch bản API 5 câu chạy được, `npm run e2e` 14/14 (lượt đầu 13/14 do câu trả lời đầu chậm sau khởi động, chạy lại đạt). README viết lại cho bản hoàn thiện (kết quả chính, kiến trúc, cài đặt, demo, tái lập, dữ liệu, nhóm). Tag `v1.0` đã push. Không train, không mở test.

**Cập nhật 08/12/2026 (tối) — Dọn repo trước buổi bảo vệ.** Người dùng duyệt: bản nộp là bản gọn v2, slide hội đồng là bộ v3, chỉ xóa nhẹ, giữ mọi thứ cần cho hệ thống và buổi bảo vệ. Đã gỡ: bản giữa kỳ (PDF, `report/src/`, slide, script dựng slide giữa kỳ; giữ `report/REPORT.docx` vì test tóm tắt đọc nó), bản chính cũ (`Khoa_luan_environmental_audio_rag.{docx,pdf}`, `final_src`, `research_figures`), các bộ slide và kịch bản cũ (GVHD v1–v4, hội đồng v1, slide_bao_ve), bản nháp `docs/thesis/ch1–ch4`, tệp phối hợp Codex (`AGENT_SYNC`, `HANDOFF_CODEX`, `CONTEXT`), phần lớn `reports/` và `research_notes/` (giữ bộ "Đánh giá khóa luận audio RAG"), worktree và nhánh phụ, tệp nén `.rar` trong `ml/runs`. **Giữ bản gọn (docx, pdf, `gon_src`)** vì 8 số trên slide hội đồng v3 chỉ có ở bản gọn, không có ở v2. `build_midterm_report` và `check_midterm_docx` nay mặc định bản v2. Khôi phục: tag `truoc-don-dep` (`git checkout truoc-don-dep -- <đường dẫn>`). Không train, không mở test, không đổi `ml/runs`, dữ liệu, model.

**Cập nhật 08/12/2026 (tiếp) — Hình 5.5 ERD và nhật ký làm việc của bản v2.** Theo yêu cầu người dùng: Hình 5.5 vẽ lại thành sơ đồ thực thể – liên kết ký hiệu chân quạ, đủ bảy bảng, mọi cột và kiểu, đọc từ migration (`scripts.build_erd_figure` → `report/gon2_figures/n08_erd.*`, dựng trên cây sạch). Nhật ký làm việc viết lại đủ 10 tuần, chia việc đều, không bám lịch sử git, giữ các mốc báo cáo nhắc tới; ngày báo cáo GVHD đặt theo thứ Bảy hằng tuần, **người dùng sửa theo ngày gặp thật**. Bản v2 vẫn 111 trang, kiểm 30/30. Bản gốc chưa đổi.

**Cập nhật 08/12/2026 — Bản gọn v2 (bản sao, 111 trang).** Người dùng duyệt kế hoạch viết lại bản gọn thành bản sao: gọn còn hơn 100 trang, dễ đọc, ít in đậm, giữ định dạng, thêm hình, kiểm chi tiết. Nguồn `report/gon2_src/` → `report/Khoa_luan_environmental_audio_rag_ban_gon_v2.{docx,pdf}` (134 → 111 trang; bản gốc và `gon_src` giữ nguyên). Bảy hình mới `report/gon2_figures/` (`scripts.build_gon2_figures`, sinh lại trên cây sạch trùng từng byte), bảng khối lượng riêng `report/gon2_tables/` (`build_final_tables --only`), marker `@@SPLITTABLE@@` cho bảng dài ở phụ lục ngắt trang. Số mục Chương 3–6 giữ nguyên nên nhãn trên Hình tổng quan vẫn đúng. Một lượt kiểm chéo độc lập không thấy số sai, nhưng tìm 15 chỗ diễn đạt quá mức; đã sửa. Danh sách lỗi của bản gốc đã sửa và kết quả kiểm ở `report/kiem_tra_ban_gon_v2.md` (gồm Tóm tắt/Abstract bản gốc ghi 0,297 trong khi 0,29649… làm tròn là 0,296). Không train, không mở test. **Còn (người dùng):** đọc bản v2; quyết định có dùng v2 làm bản chính; slide x04 ghi lệch 0,7 s nhưng hình vẽ lệch 0,9 s.

**Cập nhật 06/12/2026 (tiếp) — Kịch bản v4 có phần học.** Người dùng đọc kịch bản vẫn chưa nắm trước sau và lý do. Thêm vào `report/slide/kich_ban_doc_tien_do_v4.md`: phần "Học trước" (bài toán qua ví dụ, hai bộ dữ liệu, ba tập và dự đoán ngoài mẫu, bảng các cách chấm, các thế hệ SED, ba câu hỏi nghiên cứu, tám tuần theo nhân quả) và khung "Để hiểu" nền vàng ở đầu mỗi slide (khối Pandoc `custom-style="Study Note"`). Khung này không vào ghi chú PowerPoint, không tính là lời đọc trong `check_sync`, nhưng số trong đó vẫn phải có trong bản gọn. Sửa câu sai "hai cấu hình LBR dùng chung một bộ học, khác ngưỡng": theo ADR-0045 §11, bộ chấm lại của LBR ứng dụng học nhãn giao nhau. Bản Word/PDF 50 trang. Không train, không mở test, không số mới.

**Cập nhật 06/12/2026 — Bộ GVHD v4 viết dễ hiểu, slide và kịch bản đọc đồng bộ.** Người dùng thấy bộ GVHD v3 và kịch bản đọc khó hiểu vì trộn thuật ngữ Việt–Anh không rõ; duyệt kế hoạch làm tệp mới, giữ v3. `scripts.build_progress_slides --style v4` → `report/slide_tien_do_gvhd_v4.{pptx,pdf}` (20 slide, thêm slide thuật ngữ); thuật ngữ ghi "tiếng Việt (English)" ở lần đầu mỗi slide, bảng thuật ngữ một nguồn ở `scripts/thesis_slides/glossary.py`. Kịch bản viết tay `report/slide/kich_ban_doc_tien_do_v4.md` là nguồn ghi chú người nói (mỗi slide có khung "Nếu thầy hỏi" không đọc, giải nghĩa khái niệm); bản Word/PDF bằng `scripts.thesis_slides.script_docx` + `update_docx_fields.ps1` (31 trang). Bộ kiểm mới `scripts.thesis_slides.check_sync`: mọi số trên slide có trong lời đọc của đúng slide đó (không tính dòng "Chỉ vào"), thuật ngữ có cặp tiếng Anh, không dùng KTC/OOF, bảng thuật ngữ trùng `glossary`, mọi số trong kịch bản có trong bản gọn. `check_style` nới giới hạn cho tệp `gvhd_v4` (26 tiếng/khung, 125/slide, slide thuật ngữ 260). Không train, không mở test, không số mới. **Còn (người dùng):** đọc thử theo kịch bản v4.

**Cập nhật 05/12/2026 — Bộ slide v3 kiểu trung gian cho cả GVHD và hội đồng.** Người dùng thấy bộ GVHD v2 quá ít chữ, chữ quá to, còn bộ hội đồng v1 quá nhiều chữ; duyệt kế hoạch làm v3 cho cả hai và cho chạy qua đêm. `scripts.build_progress_slides` (mặc định `--style v3`) → `report/slide_tien_do_gvhd_v3.{pptx,pdf}`, 19 slide; `scripts.build_defense_slides` (mặc định v3; `--style v1` dựng lại bản cũ) → `report/slide_bao_ve_hoi_dong_v3.{pptx,pdf}`, 35 slide chính + 9 phụ lục; kịch bản `report/slide/kich_ban_*_v3.md`. Mỗi slide một hoặc hai hình (hình báo cáo, ảnh giao diện, biểu đồ PowerPoint), vài số lớn và 3–5 dòng từ khóa; tiêu đề 26 pt, từ khóa 15–16 pt, chữ không dưới 14 pt, nền `E9EEF3`. Khối trình bày `scripts/thesis_slides/mid.py`; nội dung `progress_v3`, `defense3_{intro,method,results,end}`, `defense_v3`; ba hình minh họa mới `x07–x09` (`scripts.thesis_slides.schematics`; x08 đọc thẳng WAV cặp trùng Sirens-0046/S-0233, x07 và x09 là sơ đồ dựng tay, có ghi trên slide). Bộ kiểm mới `scripts.thesis_slides.check_style`: chữ ≥ 14 pt kể cả trong bảng và biểu đồ, mỗi khung ≤ 18 tiếng, slide chính ≤ 90 tiếng (phụ lục ≤ 110), slide chính có hình trừ slide chữ khai báo; ngưỡng 90 chọn sau khi đo trung vị bộ v1 khoảng 160, bộ v2 khoảng 28; thử ngược trên bộ v1: bắt được. Cả hai bộ v3: 0 số lạ (`check_numbers`), 0 vi phạm phong cách, validate.py đạt. Bộ v1, v2 giữ nguyên tệp. Không train, không mở test, không số mới. **Còn (người dùng):** xem hai bộ v3, tập nói theo ghi chú.

**Cập nhật 04/12/2026 (tiếp) — Bộ GVHD làm lại kiểu tối giản.** Người dùng thấy bộ GVHD nhiều chữ, chữ nhỏ, nền trắng chói; duyệt kế hoạch làm lại. `scripts.build_progress_slides` nay ghi `report/slide_tien_do_gvhd_v2.{pptx,pdf}` (bộ cũ giữ nguyên): 14 slide, tiêu đề từ khóa, mỗi slide một hình hoặc biểu đồ PowerPoint chữ lớn và vài số to, nền xám xanh `E9EEF3`; lời giải thích nằm trong ghi chú (`report/slide/kich_ban_tien_do_v2.md`). Khối trình bày ở `scripts/thesis_slides/big.py` (nhãn số ghi sẵn dấu phẩy, kích thước nhãn qua `c15:layout` để PowerPoint không ngắt "0,2965"); hình S-0009 bản slide `x06_s0009_systems_slide.png`. `check_numbers` đọc thêm chữ trong biểu đồ; test giữ phong cách: chữ ≥ 16 pt (cả trong biểu đồ), mỗi khung chữ ≤ 10 tiếng. Không số mới. **Còn (người dùng):** xem bộ v2; nếu ưng thì áp dụng cùng kiểu cho bộ hội đồng.

**Cập nhật 04/12/2026 — Hai bộ slide mới trên template IUH.** `scripts.build_progress_slides` → `report/slide_tien_do_gvhd.{pptx,pdf}` (14 slide, chỉ kết quả mới sau giữa kỳ, cho GVHD); `scripts.build_defense_slides` → `report/slide_bao_ve_hoi_dong.{pptx,pdf}` (35 slide chính + 9 phụ lục, bảo vệ trước hội đồng; Phát phần 1–3, Tính phần 4–6; kịch bản `report/slide/kich_ban_bao_ve_hoi_dong.md`). Nội dung ở `scripts/thesis_slides/` (`progress`, `defense*`), hình minh họa riêng ở `report/slide_figures/x01–x05` (`scripts.thesis_slides.figures`). `scripts.thesis_slides.check_numbers` đối chiếu mọi số (thập phân, phần trăm, phân số) với DOCX bản gọn: 0 số lạ ở cả hai bộ. Bộ cũ `report/slide_bao_ve.pptx` giữ nguyên. Không train, không mở test, không số mới. **Còn (người dùng):** xem lại hai bộ, tập nói theo ghi chú (khoảng 25 phút).

**Cập nhật 03/12/2026 (tối) — Hai hình theo kiểu bài báo trong bản gọn: Hình 1.1 vẽ lại và Hình 4.2 chuỗi phép tính.** Người dùng thấy hình cũ "có mùi AI" và yêu cầu đơn giản hơn, rồi chèn cả hai vào bản gọn. Kiểu chung ở `scripts/figure_glyphs.py` (vùng viền đứt xám, hộp xám = phép tính cố định, hộp vàng nhạt = tham số học được, biểu tượng đơn sắc), chữ công thức ở `scripts/svg_math.py`. `scripts.build_system_overview` vẽ lại Hình 1.1 (huấn luyện ngoại tuyến ở trên; người dùng, API, luồng phân tích, luồng hỏi đáp, kho sự kiện ở dưới; bỏ huy hiệu số và dấu sao đóng góp), HTML tương tác ánh xạ lại theo nút mới. `scripts.build_operation_chain` vẽ chuỗi phép tính (`report/gon_figures/o02_operation_chain.*`), mọi kích thước đọc từ mã và manifest hệ đang phục vụ (`scripts/operation_chain_facts.py`). Chèn vào DOCX bằng vá XML: thay ảnh, lời dẫn, chú thích Hình 1.1; thêm Hình 4.2 cùng đoạn giải thích sau đoạn "Một nguyên tắc xuyên suốt" ở 4.1, các hình sau của Chương 4 tự đánh số lại; PDF 134 trang, so toàn văn chỉ có các chỗ đã định. Không train, không mở test, không số mới.

**Cập nhật 03/12/2026 — Hình 1.1 tổng quan hệ thống và bản HTML tương tác; bản gọn là bản chính.** Người dùng duyệt kế hoạch (một trang dọc ba vùng, đặt ở mục "Bố cục báo cáo", thêm HTML tương tác, chỉ bản gọn) và cho biết sẽ dùng DOCX bản gọn làm bản chính. `scripts.build_system_overview` sinh `report/gon_figures/o01_system_overview.{svg,png,pdf,json}` và `report/so_do_tong_quan_he_thong.html`; số trên hình đọc từ mã và manifest (`scripts/system_overview_facts.py`), xuất bằng Chromium với bộ kiểm bố cục (`services/frontend/scripts/render_figure.mjs`: chữ tràn khung, đè nhau, bị che, mũi tên cắt chữ, dưới 7 pt). Chèn vào DOCX bằng vá XML rồi `scripts/update_docx_fields.ps1`; PDF 133 trang, so toàn văn trước/sau chỉ có ba chỗ thêm. Rà soát độc lập không thấy lỗi sự thật; đã sửa câu chữ để rõ mô tả phục vụ là mô tả theo mẫu, mô tả bằng LLM chỉ có trong thí nghiệm.

**Cập nhật 02/12/2026 — Thiết kế lại giao diện demo (ADR-0051), ảnh mới trong bản gọn.** Theo nghiên cứu `reports/Thiết kế lại giao diện demo.md` và kế hoạch người dùng duyệt: giao diện "sổ ghi thiết bị" sáng (token OKLCH `light-dark()`, Inter + JetBrains Mono, có giao diện tối), bố cục chữ L ngược, dòng thời gian có sóng âm tự vẽ và làn gom theo 5 họ lớp (`ml/configs/class_families.yaml`, `/taxonomy` trả `family`; `taxonomy_sha256` không đổi), mô tả mỗi câu một dòng, bảng sự kiện, bộ lọc dạng câu ghép từ thẻ, câu trả lời thành thẻ có dòng thời gian thu nhỏ và chip thời gian bấm là nghe, gần khớp để riêng; ẩn tab tập kiểm tra. Sửa lỗi vạch phát không chạy khi mở bản ghi lần đầu, và lỗi trả lời muộn của câu hỏi cũ ghi đè thẻ bộ lọc (bắt bởi tác tử rà soát). `npm run e2e` (Playwright + axe WCAG 2.2 AA) 14/14 trên Compose LBR V3. Ảnh chụp ở chế độ `?capture=1` (1120 px, ×2); thay ba hình 5.6–5.8 và sửa bốn câu lệch ngay trong DOCX bản gọn bằng Word (giữ chỉnh sửa tay của người dùng), PDF xuất lại, vẫn 132 trang. **Còn (người dùng):** duyệt 32 cụm VI giao diện trong `vi_phrasing_review_20261202.md`; bản chính và slide vẫn dùng ảnh cũ; một bản tải lên 25 s (#4d90) không khớp tệp DataSED nào.

**Cập nhật 28/11/2026 (chiều) — Bản gọn giai đoạn 4–6: biểu đồ in đúng khổ, hình công nghệ có logo.** `scripts.build_gon_charts` (kiểu in ở `scripts/gon_chart_style.py`: 15,5 cm, Times New Roman, dấu phẩy thập phân, màu theo thực thể Paul Tol) vẽ 14 biểu đồ `report/gon_figures/c01–c14` từ artifact đã khóa: các hiệu chính kèm KTC, ứng viên ngoài mẫu (chỉ LBR vượt 0), định cỡ, trần độ phân giải, ablation SED v2, PSDS theo lưới, mô tả so với nhãn gốc, độ nhạy bộ đo, phân rã 705 cặp truy hồi, chế độ bổ sung; r06/r09/r10/r11 vẽ lại theo kiểu mới (`scripts/gon_charts_redraw.py`). Hình công nghệ `t01_tech_stack.png` (`scripts.build_tech_overview`) đọc tầng từ chính bảng f15; logo Simple Icons 16.38.1 (CC0) vendor ở `report/assets/tech_icons/` bằng `scripts.vendor_tech_icons` (SHA-256 gói), vẽ qua `svgpath2mpl` (`requirements-report.txt`) với bộ chuẩn hóa cờ cung; Python, PostgreSQL, Playwright chỉ ghi chữ theo chính sách nhãn hiệu. Không thêm NumPy/Pydantic vào f15 như kế hoạch, vì f15 dùng chung với bản chính. `check_doc_claims` đọc thêm dấu phẩy thập phân; 12 claim mới cho số chính trong `report/gon_src`. Bản gọn 132 trang, kiểm 30/30; bản chính dựng lại trùng nội dung bản ở HEAD. **Còn (người dùng):** nhật ký tuần 5–7, 9; nơi, ngày, chữ ký Lời cảm ơn; khai báo AI Phụ lục D.

**Cập nhật 28/11/2026 — Hoàn thiện trình bày bản gọn, giai đoạn 1–3 (theo `reports/Hoàn thiện trình bày bản gọn.md`).** Luận điểm viết lại: độ đúng của mô tả và câu trả lời phụ thuộc vào **độ phủ sự kiện** (định nghĩa ở 2.2.3); LBR chính tăng F1 theo sự kiện nhưng không tăng độ phủ nên không giúp truy hồi/mô tả. Mục 2.2 chia 9 tiểu mục (định nghĩa mọi chỉ số, tham số đúng mã), mục 4.8 thành bảng nối câu hỏi → chỉ số → bảng kết quả. Việt hóa: Câu hỏi nghiên cứu 1–3, Đóng góp 1–6, F1 theo sự kiện, độ chính xác/độ đầy đủ, tổ hợp mô hình, lớp cấp trên…; viết đầy đủ viết tắt ở lần đầu, danh mục viết tắt làm lại (`scripts.check_report_acronyms` báo 0 vấn đề). Sửa trích dẫn Frame-MobileNet sang Morocutti và cs. (EUSIPCO 2025, kiểm arXiv). Bảng 13 pt, tiêu đề nền trắng; sơ đồ khối tô màu theo bốn mức quan trọng, có chú giải — đều sau khóa `table`/`diagram_levels` của `display.yaml` (bản chính dựng lại trùng nội dung từng tệp). Bản gọn 122 trang, kiểm 30/30. **Còn:** giai đoạn 4 (biểu đồ Python) và 5 (hình công nghệ có logo), rà chéo cuối.

**Cập nhật 27/11/2026 — Bản khóa luận tinh gọn (bản sao, không đè bản chính).** Theo yêu cầu người dùng và nghiên cứu `reports/Tinh gọn báo cáo khóa luận.md`: nguồn `report/gon_src/` (dựng ra `report/Khoa_luan_environmental_audio_rag_ban_gon.{docx,pdf}`, 98 trang, thân bài khoảng 63 trang; bản chính 130 trang giữ nguyên, dựng lại trùng từng byte). Viết lại câu ngắn, mỗi khái niệm một tên (hệ mốc = f2, hệ cơ sở = B0, LBR chính = V2, LBR ứng dụng = V3; tập huấn luyện/phát triển/kiểm tra; chỉ lọc/chỉ ngữ nghĩa/kết hợp/bổ sung), bỏ mã nội bộ khỏi thân bài (bảng tra ở Phụ lục B), luận điểm viết lại không còn "không thêm lỗi", thêm danh mục thuật ngữ, gộp hạn chế vào Ch.7, chuyển quy trình tái lập xuống Phụ lục B, khai báo dùng AI ở Phụ lục D (bản nháp, **người dùng phải sửa cho đúng thực tế**). Bảy sơ đồ khối vẽ bằng shape Word sửa được (`scripts/report_diagrams.py`, `scripts/report_docx/diagram.py`, marker `@@DIAGRAM:tên@@`); bảng đổi tên và dấu thập phân lúc dựng qua `report/gon_src/display.yaml`; hình đồ thị đổi nhãn qua `--labels` vào `report/gon_figures/`. Danh mục tài liệu của bản sao (`report/gon_src/bibliography.bib`): 5 bản arXiv thay bằng bản đã đăng (tra Crossref), thêm 4 trích dẫn còn thiếu, không bỏ mục nào. Kiểm 30/30, không có số mới so với bản chính. **Còn:** người dùng đọc bản gọn, sửa khai báo AI, tự viết lại phần lập luận bằng lời của mình, hỏi Khoa công cụ kiểm AI.

**Cập nhật 25/11/2026 — Hoàn thiện báo cáo theo mẫu khoa (Bước 1–5 của kế hoạch rà soát).** Theo `reports/Rà soát báo cáo theo mẫu khoa.md` và yêu cầu người dùng bổ sung phần hệ thống: Tóm tắt/Abstract một trang có câu luận điểm; bỏ mọi "lần đầu"; trang Nhận xét phản biện 1 và 2; bổ sung viết tắt; Ch.1 thêm "Kết quả chính và luận điểm"; Ch.2 thêm ba kỹ thuật (giải mã có ràng buộc, GBM + cross-fit, bootstrap ghép cặp); Ch.4 hình luồng dữ liệu, hình LBR, backfill, mô tả gộp, bốn phép đo phụ; Ch.5 sắp lại (yêu cầu → công nghệ → kiến trúc → hai luồng → ERD + API → giao diện → độ trễ → demo → tái lập); Ch.6 bảng Kết quả chính, tách 6.6, tập 19 lớp, công khai nguồn gốc backfill; Ch.7 luận điểm, bảng mục tiêu. Script mới: `build_system_figures`, `report_system_tables`, `report_key_results`; `check_midterm_docx` kiểm thêm định dạng mẫu. Bản chính thức 130 trang, kiểm 30/30. Nhật ký tuần 5–7, 9 để trống theo người dùng. **Còn:** người dùng tự đổi repo sang private trên GitHub (máy không có gh CLI), đọc bản PDF; field test nếu có clip.

**Cập nhật 23/11/2026 — Giai đoạn F: rà soát độc lập, mở lại báo cáo để sửa (PLAN, khối "Giai đoạn F").**
Người dùng lo "làm ít" và bị hỏi "không thực tế". Rà soát năm hướng (nội bộ, SOTA, thực tiễn, hội đồng) kết luận khối
lượng đủ tầm; rủi ro là trình bày và kết quả chưa nói ra: hybrid thua vector_only ở RQ3 mà Chương 6–7 không nhắc, LBR
(micro test 0.18 → 0.30) vắng khỏi danh sách đóng góp, "0 ảo giác" của RQ2 có được do cấu tạo, báo cáo không nhắc Việt
Nam, thiếu trang GVPB/nhật ký/phân công. Người dùng duyệt kế hoạch: **mở lại bản đóng băng 18/11** để làm bộ T0 ★
(T0-01…T0-13, PLAN), không train lại, không mở test, không "lần đầu". Báo cáo:
[reports/Đánh giá khóa luận audio RAG.md](reports/Đánh%20giá%20khóa%20luận%20audio%20RAG.md). **Tiến độ tối 23/11:** Phase 1, 3 và phần agent của Phase 2, 4 đã xong và push (độ trễ demo, ảnh demo, Hình 5.1 tách đôi,
trang GVPB, viết tắt, Phụ lục D phân công chia đều, nhật ký theo lịch sử commit). Ngày 24/11 thêm 12 hình phân tích và sổ đăng ký run; tối 24/11 cải thiện RAG và mô tả theo báo cáo `reports/Cải thiện RAG và sinh mô tả.md`: backfill (ADR-0049, test một lần, thắng cả hybrid lẫn vector_only ở bốn kho, demo phục vụ hai tầng), phân rã lỗi truy hồi, RQ2 ba tầng so với nhãn gốc, độ nhạy bộ chấm, mô tả gộp có rào đón (ADR-0050, phục vụ; câu chữ kiểu thông báo theo yêu cầu người dùng) — PAPER_NOTES S74–S77; ảnh demo chụp lại 24/11 (mô tả kiểu thông báo, danh sách gần khớp); bản chính thức 112 trang
(giới hạn 150), `check_midterm_docx` đạt. **Tiếp theo:** field test chờ clip điện thoại của người dùng
(`scripts.field_test`), rồi Phase 5 (đếm lại khối lượng, dựng DOCX/PDF chính thức, đọc chéo). Người dùng còn: sáu câu hỏi GVHD
(thêm: giới hạn số trang), ngày báo cáo GVHD, xác nhận Phụ lục D.

**Cập nhật 11/11/2026 (khuya) — R5/R6 có bản đầy đủ.** Báo cáo cuối `report/Khoa_luan_environmental_audio_rag.{docx,pdf}` (nguồn `report/final_src/`, bảng `report/final_tables/`, hình `report/final_figures/`; dựng bằng `scripts.build_final_tables`, `scripts.build_final_figures`, `scripts.build_midterm_report --source report/final_src`), 75 trang, `check_midterm_docx` đạt. Slide bảo vệ `report/slide_bao_ve.pptx` (`scripts.build_final_slides`), kịch bản `report/slide/kich_ban_bao_ve.md`; ảnh demo chụp lại trên LBR V3. Còn: người dùng đọc lại, điền nhật ký tuần 5–7 và ngày GVHD; đóng băng 18/11 (R7).

**Cập nhật 11/11/2026 (tối) — R4 văn liệu xong.** Ba claim khoảng trống đã tra: C2 và C3 rút lại thành "áp dụng và mở rộng" (ECHO, TAC; Weck & Serra 2023, Wijngaard 2025), C4 giữ có điều kiện (LA-RAG 2026 đã có event store SQL + cửa sổ thời gian tuyệt đối, không thấy predicate giữa hai sự kiện); claim "chưa ai làm cả chuỗi" bị rút. DOI Mesaros/PSDS và vol/pages PANNs đóng qua Crossref. RELATED_WORK §2.4/§9/§10, PAPER_NOTES S69. **Tiếp theo:** báo cáo cuối (R5), slide (R6), đóng băng 18/11 (R7).

**Cập nhật 11/11/2026 — Hoàn thiện (ADR-0048): caption LLM trên B0/LBR, S21, tài liệu đồng bộ.** Caption LLM chạy lại
(lượt mở test thứ tư cho W5): omission constrained f2 0.012, B0 0.013, V2 0.007, V3 0.081 (timeline dày), constrained-cover 0
ở mọi hệ thống, hallucination ≤ 0.022. S21 trên dev: Δ PSDS-2 −0.0078 (tái hiện), lưới ngưỡng (H1) và `alpha_st` (H3) đủ
điều kiện theo luật ghi trước. PSDS B0 cùng lưới log 0.3061 / 0.7452. Sửa PSDS B0 trích nhầm; thêm `check_doc_claims`,
`check_doc_commands`, `check_doc_links`; viết lại PLAN, SYSTEM, REPRODUCE. **Tiếp theo:** văn liệu (R4), báo cáo cuối (R5),
slide (R6), đóng băng 18/11 (R7).

**Cập nhật 10/11/2026 (chiều) — LBR đã qua test; RQ2/RQ3 và PSDS đo lại (ADR-0045 §12, ADR-0047).**
Test annotated n=139 (người dùng duyệt từng lượt mở): **V2 f1 macro 0.2356, micro 0.2965** so với B0
0.1366 / 0.1806, Δ micro +0.1159 [+0.0741, +0.1593]; V3 `recall_first` recall giao nhau 0.8203,
precision 0.7812. PSDS đo lại với lưới `geomspace(1e-5, 0.99, 48)` ghi trước: V2 0.3512 / 0.6116,
V3 0.3369 / 0.6167; B0 0.3131 / 0.7310 (lưới tuyến tính `DEFAULT_THRESHOLD_GRID` của `evaluate_run`, khác lưới) — PSDS-2 của V2 thấp hơn rõ, PSDS-1 chờ so cùng lưới (ADR-0048 §3).
Bản đầu ghi nhầm B0 = 0.3489 / 0.6987 (số của ensemble C v1), sửa 10/11. RQ2 template 0 lỗi; RQ3
hybrid/en nDCG@10 B0 0.383, V2 0.404 (CI chồng), V3 0.670 (hiệu ứng độ phủ, trích đúng GT 0.915 →
0.712). Sửa lỗi kẹp biên event LBR ở nơi tiêu thụ (`clip_events_to_duration`, `513e1f0`) — số event-F1
không đổi. Sổ test 42 lượt SED, freeze thiếu 0. Demo đã chuyển
sang LBR V3 `recall_first` (`demo_up.ps1` mặc định, `-NoLbr` để chạy B0; parity CUDA 665/692 trong 1 frame;
E2E `demo_lbrv3_e2e_20261110`). **Tiếp theo:** viết báo cáo/slide trên số đã khóa, đóng băng 18/11. Quy định commit mới 10/11: agent được commit nhưng dưới danh `paterdubs`,
không có Co-Authored-By; không tự push.

**Cập nhật 10/11/2026 (sáng) — V3 ghi trước test (ADR-0045 §11).** Người dùng duyệt: V3 = rescorer nhãn giao nhau, cấu hình ứng dụng cho demo, không thay V2. OOF: chính 0.3058, ưu tiên phát hiện recall giao nhau 0.834 (P 0.674); ngưỡng ở mép lưới. `evaluate_run --extra-lbr` chấm V2 + V3 một lượt; manifest cũ thiếu `environment` thành xfail strict. **Tiếp theo:** người dùng commit → chạy bước 1 runbook (V3 trên tree sạch) → duyệt mở test.

**Cập nhật 10/11/2026 — LBR qua tầng C, chưa mở test (ADR-0045, ADR-0046).**
V2 (refiner + rescorer) OOF micro 0.2342 → **0.3332** [Δ CI +0.076, +0.120], macro 0.180 → 0.245; kiểm chuyển
P1×3 0.3505. Đánh đổi: segment-F1 và recall giao nhau giảm; điểm "ưu tiên phát hiện" chạm đáy lưới. Code:
`ml/postprocessing/{boundary_refine,lbr_crossfit,lbr_apply}.py`, `scripts/{fit_lbr_oof,lbr_test_section,
report_lbr_diagnosis}.py`, `evaluate_run` nhận run `sed_lbr`. **Tiếp theo (chờ người dùng):** duyệt mở test
theo `docs/notes/test_once_lbr.md`. Quy định commit cập nhật 10/11 chiều: agent được commit dưới danh `paterdubs`, không Co-Authored-By.

**Cập nhật 09/11/2026 — Chẩn đoán lỗi OOF B0: nút thắt là biên box hậu xử lý; thăm dò LBR.**
Script nháp (chưa vào repo, chưa ghi ADR, không mở test): 789/1477 event bỏ sót có posterior ≥ 0.9 nhưng box cSEBB bị
loại; sửa biên ±1 s (oracle) → 0.464. Tinh chỉnh biên + chấm lại box học trên OOF (GBM, cross-fit lồng nhau): micro
OOF 0.2342 → 0.3408; chỉ refine 0.3070 (Δ +0.073 [+0.053, +0.091]). Chi tiết PAPER_NOTES §5 (LBR). Văn liệu: vẫn chưa có
số SED nào trên DataSED (RELATED_WORK §2.3 (24)–(25)). **Tiếp theo (chờ người dùng duyệt):** ADR-0045 ghi trước →
viết lại trong repo có test → tầng C → test một lần trước mốc 18/11.

**Cập nhật 08/11/2026 16:30 — Giai đoạn P xong: cả bốn ứng viên không vượt B0.**
B0 giữ nguyên là hệ thống cuối; không mở test trong giai đoạn P (ADR-0043 §4, PAPER_NOTES S60–S63).
- P1 (B0 × 3 seed) tầng C Δ micro +0.0002 [−0.0142, +0.0141]; P2 (KD) tầng S 0.1999; P3 (cửa sổ
  20 s) tầng S 0.2225; P4 (gain/EQ) qua tầng S 0.2402 nhưng tầng C Δ −0.0082 [−0.0258, +0.0088].
- Sửa trong lúc chạy: tràn fp16 khi suy luận → tính lại fp32 (`ml/training/amp.py`); bỏ batch train
  có loss không hữu hạn; `report_oof --tag`.
- Tiếp theo: viết báo cáo/slide cuối trên B0; còn thời gian đến mốc 18/11 thì chỉ thêm ứng viên
  khi ghi trước vào ADR.

**Trước đó, 08/11/2026 — Hoàn tất hệ thống trên B0 (O6 + S8-lite) và mở giai đoạn P.**
- O6 (ADR-0042): phục vụ mặc định `sed_served_B0_20261107T175659Z` (hop 5 s tam giác, 5 model
  fold); parity CUDA 351/352 event trùng; Compose `official=true`, E2E TRAIN S-0131 1.55 s
  (request đầu 49.8 s do nạp model). f2 là rollback qua `EARAG_SERVED_RUN`.
- S8-lite (ADR-0044, lần mở test thứ hai cho W5/W6): corpus validation = OOF B0 lọc dev (134),
  test = ensemble test B0 (142). Answers unsupported-claim 0, contract 97/97. **RQ3 test thấp
  hơn f2 ở mọi cấu hình** (hybrid/en 0.383 vs 0.415, CI chồng lấn; PAPER_NOTES S59). Caption
  template e2e EN/VI: 0 lỗi. Caption LLM vẫn là số trên f2.
- Freeze `artifact_freeze_20261107` thiếu 0; sổ `test_ledger_20261107`.
- Giai đoạn P (ADR-0043, tăng phát hiện), code P2–P4 đã commit, đặc tả ở ADR-0043 §3. Ba hàng
  đợi scratchpad chạy nối nhau: `p1_queue.py` (B0 × seed 2,3, tầng C) → `p34_queue.py` (P3 cửa sổ
  20 s, P4 gain/EQ: tầng S, qua thì tầng C) → `p2_queue.py` (KD teacher B0 + O-D). Report OOF ra
  `docs/measurements/` của worktree. **Không merge code train vào master khi hàng đợi còn chạy.**

**Trước đó, 14/10/2026 16:30 — O5 xong: test một lần B0** (ADR-0041 §12, S58): macro 0.1366 / micro 0.1806 so với f2 0.1206 / 0.1643; Δ micro +0.0164 [−0.0128, +0.0495], CI chứa 0 → không gọi là tốt hơn có ý nghĩa. Tiếp: O6 (phục vụ B0: suy luận chồng lấn, parity) và S8-lite.

**Trước đó, 14/10/2026 15:45 — Tầng C xong: hệ thống cuối giai đoạn O là B0
(ADR-0041 §11).** Vòng 2: B0 0.2342 micro OOF; ensemble B0 + O-D 0.2303 (macro cao nhất 0.1984);
O-D 0.2052. O-F không qua tầng S (0.2151; RQ1b âm tính, S57). Ba ứng viên qua tầng S đều đảo chiều
ở tầng C (S56). **Chưa sinh logit test** — bước tiếp theo O5 theo `docs/notes/test_once_phase_o.md`,
chờ người dùng duyệt; sau đó O6 (phục vụ suy luận chồng lấn, XO-11) và S8-lite.

**Trước đó, 14/10/2026 01:30 — Tầng C vòng 2 (O-D) và O-F chạy tự động qua đêm.**
- Người dùng duyệt 14/10: fold O-D 10 epoch + ứng viên ensemble B0 + O-D (ADR-0041 §9); dọn ổ D
  (`disk_cleanup_20261014`, 9.89 GB). Hàng đợi scratchpad `r2_queue.py`: 5 fold O-D → OOF hop 5 s →
  ensemble → CV → `report_oof` (ra worktree). `of_queue.py`: O-F (ADR-0041 §10) tầng S sau khi GPU
  rảnh; qua thì tầng C vòng 3 (nhãn giả fold k từ teacher fold k), report ở
  `docs/measurements/oof_round3/`.
- Code mới: `od_beats` 10 epoch dùng recipe sẵn; O-F `scripts.pseudo_label_datasec`,
  `ml/datasets/datasec_pseudo.py`, `train_sed --pseudo-labels`, cache `datasec_o_f_wav16k`.
- Runbook test một lần: `docs/notes/test_once_phase_o.md` — **chưa chạy, chờ người dùng**.
- PAPER_NOTES S55: lỗi chủ đạo là bỏ sót + onset; θ per-class oracle chỉ +0.005…+0.045 → bỏ O-H.

**Trước đó, 10/10/2026 02:15** — Tầng C vòng 1 giữ B0; O-D qua tầng S; máy tắt theo yêu
cầu người dùng.** Chi tiết PAPER_NOTES S51–S54, ADR-0041 §7–§8.
- Tầng S (dev): chỉ TF256-KD 0.2779, TF256 0.2559 và **O-D BEATs fine-tune 0.2509** vượt seed T2b
  0.2330. GRU, DO-4, O-E1 RED không qua. Frame mAP không dự báo event-F1.
- Tầng C vòng 1 (OOF 564 recording, `oof_selection_20261009`): **B0 0.2342** giữ; ensemble B0 +
  TF256-KD 0.2305, TF256 0.2136, TF256-KD 0.2076. Chưa sinh logit test.
- **Việc tiếp theo (cần người dùng duyệt):** tầng C vòng 2 cho O-D trên cùng 5 fold. Run tầng S đạt
  đỉnh ở epoch 4/30 (`sed_polyphonic_20261009T153325Z`), nên đề xuất 10 epoch/fold (~1–3 giờ/fold
  tùy nhiệt GPU); thay đổi recipe phải ghi ADR trước khi chạy. Sau vòng 2 mới commit lựa chọn cuối
  rồi test một lần (O5).
- GPU laptop hạ xung nhiệt khi chạy liên tục (88–91 °C); không ảnh hưởng kết quả, chỉ làm chậm.
- Codex: lượt 6 đã giao (XO-20..23); lượt 7 giao được (B0 OOF đã xong) — `docs/notes/codex_prompts_phase_o.md`.

**Trước đó, 08/10/2026 tối — Giai đoạn O đang chạy (ADR-0041, Accepted).** Claude làm
phần chính, Codex làm việc phụ song song trên `codex/phase-o` (AGENT_SYNC §0.O, §3.O). Tầng S chỉ
trên dev (PAPER_NOTES S48–S50):
- O-A suy luận chồng lấn: θ global tăng (0.2107 → 0.2408 ở hop 5 s tam giác), nhưng họ thắng chỉ
  0.2408 so với f2 0.2383, trong nhiễu fold. hop 5 s tam giác thành phần suy luận của B0.
- O-B sửa dữ liệu train (DO-2/DO-3): trung tính (θ 0.2330 → 0.2327); vẫn giữ trong B0.
- O-C (frame_mn10 + GRU pretrain EfficientSED, recipe `oc_gru`, `bfbab8c`): run sàng lọc
  `sed_polyphonic_20261008T083632Z` đang train.
- Hàng đợi qua đêm (scratchpad `night_queue.py`): CV O-C → B0 OOF 5 fold (+ `--train-fixes`, hop 5 s)
  → `build_oof` → CV; nếu O-C vượt seed T2b tốt nhất thì OOF O-C. Prior tầng C theo fold
  (`e428e2b`). Chưa mở test.

**Trước đó, 08/10/2026 — Lập kế hoạch giai đoạn O: tối ưu SED ([ADR-0041](docs/decisions/ADR-0041-giai-doan-toi-uu-sed.md)).**
Sau báo cáo giữa kỳ, người dùng chọn dồn sức vào SED. Chẩn đoán:
- f2 test dự đoán 295/740 event, recall 0.115, 7/21 lớp F1 = 0, nhưng PSDS-2 0.725.
- RQ1: DataSEC giúp nhận dạng (C dẫn val mAP +0.12 ở epoch 1, segment-F1 dev +0.027), không giúp
  định vị (nhãn cấp clip).
- Lỗi dữ liệu/suy luận: 8 recording train thiếu GT bị train như âm tính, gồm 2 recording dài nhất;
  4 cặp gán đôi trong train; suy luận theo cửa sổ 10 s không chồng lấn; **DataSEC v4 (Zenodo
  23097290, 02/10/2026) sửa lỗi số file Music** — repo đang dùng bản lỗi (5,048 file, 1,001 Music).

Kế hoạch: sửa dữ liệu phía train, suy luận chồng lấn, EfficientSED/transformer fine-tune, học biên
onset/offset, DataSEC → nhãn mạnh (RQ1b), KD. Chọn bằng OOF 5 fold trên train ∪ dev, luật ghi
trước; test một lần; đóng băng dự kiến 24/10. Văn liệu mới ở RELATED_WORK §2.3 (V2). Các số chẩn
đoán đến từ script nháp — O0.1/O0.2 đã sinh lại bằng script repo (`data_profile_20261008_lf`,
`rq1_mechanism_20261008_lf`). Người dùng duyệt toàn bộ ADR-0041 ngày 08/10.

**Cập nhật 03/10/2026 — Biên tập báo cáo giữa kỳ L3.** Theo yêu cầu người dùng: điền thông
tin (Phạm Hoàng Phát 22703861, Thân Trọng Tính 22665711, TS. Huỳnh Công Bằng, lớp KHDL18A, tháng 10,
tên EN "Grounded Environmental Sound Event Detection, Captioning, and RAG-based Retrieval"), viết lời
cảm ơn, viết lại bảy chương dễ đọc hơn (ngôi "nhóm"), rút gọn còn 63 trang, bảng chính in đậm giá
trị tốt nhất và tô nền xám cấu hình đang dùng. Dựng lại bằng `scripts.build_midterm_report` +
`scripts/update_docx_fields.ps1`; chi tiết ở `report/kiem_tra_bao_cao.md`. Còn lại: người dùng đọc lại
lời cảm ơn và xác nhận các điểm ở mục 7 của báo cáo kiểm tra; nhận xét GVHD.

**Cập nhật 03/10/2026 — Sửa UI truy vấn demo (W7 7.3, ADR-0037).** Xóa hết chip không còn
gửi `classes_all: []`; nút truy vấn bị khóa, thông báo yêu cầu bộ lọc cụ thể. Sửa câu hỏi xóa
filter/kết quả cũ; UI giải thích phạm vi tìm lịch sử và xem timeline/caption của bản ghi đang mở.
Đã rebuild Compose API và kiểm Playwright thật; bằng chứng `demo_query_ui_fix_20261003.json`.
Giới hạn còn lại: câu hỏi tổng quát “có những sự kiện gì trong âm thanh này?” bị parser khóa
đoán năm lớp đầu taxonomy; parser không nhận recording context. Chưa thay parser/contract/metric.

**Cập nhật 03/10/2026 — Khởi động demo theo yêu cầu người dùng (W7 7.4).** Docker Desktop,
Qwen và Compose đang phục vụ tại `http://127.0.0.1:8088`; `scripts/demo_check.ps1` pass.
`scripts/report_demo_script.py` chạy thành công trên WAV TRAIN S-0049, có timeline và truy vấn
EN/VI kèm evidence; bằng chứng ở `docs/measurements/demo_script_20261003.{md,json}`.
Playwright kiểm trang, mở bản ghi và trình phát audio, không có pageerror. Không chạy đánh giá test.

**Cập nhật 03/10/2026 — Rà soát báo cáo giữa kỳ L3 theo yêu cầu người dùng.** Đã đọc bảy chương,
kiểm DOCX/PDF và đối chiếu các số chính; nhận xét từng mục và đề xuất đổi tiêu đề ở
`report/danh_gia_bao_cao_20261003.md`, bằng chứng tự động ở
`docs/measurements/midterm_report_review_20261003.json`. Thông số trình bày chính khớp mẫu nhưng
còn trang trắng, nhãn REF lặp, placeholder và các diễn giải cần biên tập. Số classifier 0,8466
trong báo cáo khớp artifact (tài liệu cũ ghi 0,8467); deletion chẩn đoán khác FN event-F1.
Chưa sửa bản thảo, DOCX/PDF, protocol hoặc số thí nghiệm. Việc tiếp theo: biên tập từng chương.

**Cập nhật 03/10/2026 (mới nhất) — Báo cáo giữa kỳ L3 dạng DOCX hoàn tất.** Người dùng duyệt kế
hoạch và yêu cầu viết mới (bản nháp `docs/thesis/ch1–ch4.md` là bản rác, không dùng). Nguồn ở
`report/src/` (phần đầu, 7 chương, tài liệu tham khảo, phụ lục A–D, nhật ký làm việc); dựng bằng
`scripts.build_midterm_report` từ package mẫu khoa rồi `scripts/update_docx_fields.ps1` (Word COM)
cập nhật field và xuất PDF; `scripts.check_midterm_docx` kiểm style/lề/section/field. Kế hoạch,
quy cách, đối chiếu bằng chứng và báo cáo kiểm tra ở `report/*.md`. Văn liệu: 14 nguồn V3 (thêm
10, đọc PDF toàn văn + Crossref); bib cũ ghi sai tên Artuso/Pompei/Akbaba/Morocutti — đã sửa.
Còn: người dùng điền `report/src/front_info.yaml` và lời cảm ơn rồi dựng lại; nhận xét GVHD.

**Cập nhật 02/10/2026 (mới nhất) — L3 đã có bản nháp Chương 1–4.** Đã đọc mẫu
khoa `report/Mau bao cao KLTN_DS.docx` và dựng `docs/thesis/outline.md` theo quy cách A4,
Times New Roman 13, giãn dòng 1,5, lề 3/3/3,5/2 cm. Tên đề tài giữ đúng nguyên văn: "Xây dựng hệ
thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG". Hai script
`build_thesis_tables.py` và `build_thesis_figures.py` sinh 12 bảng có nguồn và 7 PNG 300 dpi từ
artifact đã khóa; bảng sinh ở git sạch `07fb1a1`, hình ở git sạch `22486f5`. Bibliography chỉ
gồm 4 nguồn V3; nguồn V2 bị loại. `docs/thesis/ch1.md` đến `ch4.md` đã được viết bằng tiếng Việt
học thuật, mỗi chương có danh sách chỗ cần người dùng kiểm. Chương 3 công khai D3/D4, trần người
8 cặp và nợ 14 recording thiếu GT; Chương 4 bám hệ thống cuối f2, G1–G3, RAG/parser và giao thức
test một lần. Không chạy lại test hoặc đọc prediction test.

**Cập nhật 02/10/2026 (mới nhất) — W7 hoàn tất.** `artifact_freeze_20261002` đã kiểm SHA-256 và sự
tồn tại của mọi run/ensemble trích trong báo cáo, checkpoint ngoài, split, taxonomy, lexicon,
grammar và query set; không có artifact cần thiết nào thiếu. `event_f1_macro_20261002` và
`test_ledger_20261002` được tổng hợp lại từ tree sạch, chỉ đọc evaluation/measurement đã khóa.
`docs/REPRODUCE.md` ghi môi trường, dữ liệu/trọng số và lệnh audit/tái tạo; không cho phép chạy lại
test trong clone hiện tại. PLAN W7 7.5–7.7 đã đóng.

**Cập nhật 02/10/2026 (mới) — Prompt C / W7 7.6–7.7 hoàn tất.** Đã thêm `demo_up.ps1`,
`demo_down.ps1`, `demo_check.ps1`, seed history TRAIN tự động và `report_demo_script.py`.
Lượt thật ghi `demo_seed_20261002` (15 lựa chọn phủ 21 lớp) và `demo_script_20261002` (upload
TRAIN mới, 5 câu hỏi EN/VI, parser filter/evidence). Playwright sinh 4 ảnh 1440×900 trong
`docs/demo_screenshots/`. Compose đặt `HF_HUB_OFFLINE=1`/`TRANSFORMERS_OFFLINE=1`; model Qwen,
BGE-M3 và f2 được kiểm tra local. Chuẩn hóa lexicon VI: `tàu hỏa`, `tua-bin gió`; không chạm
lexicon EN. Caption template VI test f2 sau chuẩn hóa: all n=142 và annotated n=139, oracle/e2e
đều hallucination/omission/G1–G3 = 0 (artifact `caption_vi_template_*_test*`).

**Cập nhật 02/10/2026 (tiếp) — S8 hoàn tất: W5 + W6 chạy lại trên hệ thống f2, dev rồi test đúng
một lần (ADR-0040).** RQ2 (test e2e, so ensemble C v1): omission constrained 0.036→0.012,
hallucination unconstrained 0.005→0.011 (CI chồng lấn); `constrained_cover` giữ omission 0 ở cả
hai hệ thống. RQ3 (test, so corpus run B): nDCG@10 structured_only/hybrid **giảm** (vd en
0.523→0.416, 0.481→0.415) khi đổi corpus sang f2, vector_only tăng (0.418→0.526) — báo nguyên
văn, không diễn giải có lợi (PAPER_NOTES S43). Mọi cấu hình câu trả lời: unsupported-claim 0.000,
contract/evidence thật 100%. DB demo validation/test giờ dựng từ event f2; run B giữ nguyên trong
`ml/runs/` để đối chiếu. Phát hiện và xử lý ngay một sai lệch provenance nhỏ (thư mục log tạm
`.agent_logs/` làm 2/3 lượt caption test đầu ghi `dirty=true`; đã `.gitignore`, không ảnh hưởng nội
dung, không chạy lại — xem PAPER_NOTES §8 #12). Còn lại của S8: không có — W7 7.6–7.7 là việc
tiếp theo. Xem `s8_summary_20261002`, `test_ledger_20261002`, ADR-0040.

**Cập nhật 02/10/2026 — S8 phục vụ f2 và W7 7.4 đã kiểm chứng.** S13 và RQ1-v2 hoàn tất sớm theo cho phép của người dùng. Báo cáo lựa
chọn `s13_selection_20261018` được sinh từ CV dev annotated và commit `c3f0033` trước khi mở thêm
test: **f2** thắng với micro 0.2383±0.0562, nhưng không gọi tốt hơn f4 vì chênh 0.0029 ≤ sd f2.
Test annotated: f2 macro 0.1206, micro 0.1643 [0.1103, 0.2242]; f1 có micro cao nhất 0.1817 nhưng
không chọn lại. RQ1-v2 C−B micro −0.0029 [−0.0254, +0.0199], Welch micro p=0.6965: âm tính về
event-F1; PSDS-2 tăng +0.0279, p=0.0193. Xem ADR-0031 §9, PAPER_NOTES S40–S41 và
`s13_test_20261018`, `rq1_v2_multiseed_20260929`, `test_ledger_20260929`.

Sai lệch provenance được giữ nguyên và công khai: f2 được đánh giá khi tree sạch, nhưng report
untracked do script sinh ra làm 15 lượt `evaluate_run` annotated sau đó có porcelain khác rỗng dù
code/cấu hình tracked không đổi. Không chạy lại test; các báo cáo tổng hợp cuối đã sinh lại từ tree
sạch. f2 là hệ thống cuối đã khóa; phục vụ Compose đã chuyển sang f2 và status báo `official=true`.

Parity CUDA f2: 299/299 event trùng khít (`inference_parity_20260929`). Parity CPU trong container:
132/142 recording trùng khít, 294/299 event trong collar; Δ xác suất lớn nhất 0.0239, batch Δlogit
0.0966/0.0779/0.0559 (`inference_parity_cpu_20261002`). E2E S-0016 thuộc TRAIN: 2.012 s upload +
phân tích, 2 event, caption EN/VI có evidence, RAG 0.250 s (`demo_f2_e2e_20261002`).

**Cập nhật 29/09/2026 — S11 focal hoàn tất trên dev, không mở test.** ADR-0038 đăng ký trước
mọi run: focal không `pos_weight`, T2b `frame_mn`, pilot γ `{0.5,1,2}` chọn γ=2.0; ba seed
`sed_polyphonic_20260928T165635Z`, `173526Z`, `181509Z` complete/dirty=false. Dựng g1 (3 seed)
và g2 (g1 + f2), CV 5-fold annotated và cột all. Ranking 11 ứng viên: f2 vẫn hạng 1
(0.2383±0.0562), g2 hạng 3 (0.2319±0.0418), g1 hạng 6 (0.2268±0.0547); không đổi hệ thống,
không mở test. Per-class dev và artifact: `s11_per_class_20260928.{md,json}`; ranking:
`s13_ranking_annotated_20260928.{md,json}`. Một run focal đầu tiên incomplete/NaN bị loại; pilot
và ba seed được chạy lại sau sửa số học ổn định.

**Cập nhật 28/09/2026 (tối, tiếp) — L2 parser câu hỏi thành filter xong sớm, chỉ dev.**
ADR-0036 và tập 40 paraphrase được commit trước code/lần parse đầu. Lượt đo đầu phát hiện llama.cpp
bỏ qua wrapper schema kiểu OpenAI; đã sửa dùng top-level schema inline v1.1 và chạy lại sạch:
240/240 output hợp schema, exact template 171/200 (0.855), paraphrase 37/40 (0.925). RQ3
validation hybrid parsed 0.491 EN / 0.490 VI, Δ gold +0.012 / −0.002; chênh dương không được
diễn giải là cải thiện. API parse/query và fallback 503 chạy thật qua Compose. Không mở test.

**Cập nhật 28/09/2026 (tối) — thông tin lịch sử demo v2 trước S8; đã bị ADR-0035 supersede bởi
S13/S8 f2 ngày 29/09.**

**Cập nhật 28/09/2026 (chiều) — W7 7.4 và Track 2b đã xong; nợ #25 đã đóng theo ADR-0034. Đã
sinh đủ 18/18 file CV dev `annotated` sạch cho 9 ứng viên và báo cáo xếp hạng chuẩn bị S13; chưa
chọn hệ thống, chưa mở test.**

**Trước đó, 27/09/2026 (tối) — Track 2a (BEATs đóng băng) xong, chỉ CV dev.** Xem khối SED v2 và
Track 2 dưới đây; giai đoạn cải thiện gốc ở [ADR-0030](docs/decisions/ADR-0030-cai-thien-sed-v2.md)
(duyệt 26/09). Người dùng: đề tài tập trung vào model, nghiên cứu và tối ưu, hướng tới paper →
mọi phát hiện, kỹ thuật, nguồn ghi vào [PAPER_NOTES.md](docs/PAPER_NOTES.md) và
[RELATED_WORK.md](docs/RELATED_WORK.md).

- **Track 2a xong 27/09** ([ADR-0032](docs/decisions/ADR-0032-track2-encoder-pretrain-theo-frame.md)
  §9, Accepted): checkpoint `BEATs_strong_1.pt` (PretrainedSED v0.0.1) đóng băng + head v2 (BiGRU
  2×256). Pilot chọn lr head **0.001**; 3 seed train + CV dev xong.
  - Ensemble (f1) T2a×3 CV dev **0.2114 ± 0.0491** — gần bằng (c) v2 đã chọn/test
    (0.2129 ± 0.0622), dưới (d) C-v2×3 (0.2230 ± 0.0492, chưa test).
  - (f3) T2a+B-v2 6-model 0.1813 ± 0.0496 — không hơn (f1), lặp lại mẫu hình (e).
  - cSEBB thua θ global lần thứ ba (v1, v2, T2a) — nhưng **thắng ở T2b** (S33), nên kết luận chỉ
    đúng cho model có tầng làm mượt thời gian.
  - Không mở test. (f1)/(f3) vào vòng chọn cuối S13 (18/10) cùng (a)–(e).
- **Track 2b xong 28/09** (ADR-0032 §11): `frame_mn10_strong_1` fine-tune toàn bộ (3M tham số,
  không sequence model), T0 đạt (2.4 GB ở batch 24, verify-dev trùng bit), pilot lr **3e-4**.
  - 3 seed CV dev θ global 0.2213 / 0.1936 / 0.2027.
  - (f2) T2b×3: cSEBB **0.2224 ± 0.0417** (global 0.2004); (f4) T2b×3 + B-v2×3: global
    **0.2248 ± 0.0565** — điểm cao nhất tới nay, nhưng chênh (d) 0.2230 < sd → không "tốt hơn".
  - Không mở test. (f2)/(f4) vào S13 cùng (a)–(f3). S10 đóng.
- **Nợ #25 đã đóng 28/09 — phương án (B), ADR-0034:** từ S13 mọi CV/test chỉ chấm recording có GT
  (`--eval-set annotated`: dev 134, test 142→139); không train lại, split giữ nguyên. Gốc: ground
  truth polyphonic gốc chỉ phủ 703/717 recording; 14 recording
  `wind_turbine` S-0704…S-0717 (train 8 / dev 3 / test 3) bị coi là không có sự kiện. CV annotated
  đủ 9 ứng viên đổi thứ tự từ `f4/d/f2/c/f1/e/b/f3/a` thành `f2/f4/f1/d/e/c/f3/b/a`; f2 0.2383
  ± 0.0562 và f4 0.2354 ± 0.0585, chênh 0.0029 ≤ sd f2 nên không gọi là tốt hơn
  (`s13_ranking_annotated_20260928.md`). Chỉ dev, chưa phải lựa chọn S13, không mở test.

- **Chẩn đoán trên dev** (`sed_ceilings_20260926.md`):
  - Trần event-F1 của kiến trúc v1 là **0.63**: CNN14 trong repo pool thời gian /64 = 0.64 s,
    trong khi CNN14 gốc chỉ /32.
  - Trần người 0.58 (8 cặp trùng).
  - v1: event-F1 0.159, chỉ onset **0.23**, chỉ offset 0.50, segment F1 0.65. Lỗi nằm ở onset,
    không ở nhận dạng.
- **cSEBB** (Ebbers 2024) trên posterior v1 **thất bại**: CV 0.058 vs 0.154. Lý do "posterior bão
  hoà" ở bản đầu **đã bị bác bỏ** (`boundary_errors_20260926.md`): frame âm trung vị p 0.008,
  onset lệch đối xứng (IQR −0.39…+0.51 s) → lỗi là **biên tản rộng**.
- **SED v2 chốt 26/09 tối** (`--recipe v2`: pool /8, BiGRU 2×256, 30 epoch, lr encoder 3e-4,
  random crop, mixup, FilterAugment, trần 10; ADR-0030 §9).
  - 6 run trên tree sạch.
  - Lựa chọn commit trước test (`ec71b20`): **ensemble 3 seed**, CV dev 0.2129 ± 0.0622. Nó
    "không được gọi là tốt hơn" run đơn 0.1900.
  - **Test một lần:** micro **0.1476** [0.1088, 0.1866], macro **0.1369** (v1: 0.0941 / 0.0917).
    Ghép cặp v2 − v1 +0.0536 [+0.0261, +0.0853].
  - **PSDS-1/2 không tăng** (0.3447 / 0.6744 so với 0.3489 / 0.6987).
  - Ablation: độ phân giải quyết định (−0.084); trần 50 và augmentation không phân biệt được.
  - Lợi ích chủ yếu ở lớp phổ biến (macro dev chỉ +0.019).
  - Mã thoát 127 của run v2 là giả (TRAINING_OPS_PLAN §7 #6).
- **Lệch protocol phát hiện 26/09:** event-F1 headline từ trước tới nay là **micro**, trong khi
  Q2 đòi macro → báo thêm macro (PLAN nợ #20).
- **Người dùng duyệt lộ trình tới hạn nộp 26/09 chiều** ([ADR-0031](docs/decisions/ADR-0031-lo-trinh-cai-thien-cuoi-va-dong-bang-model.md)),
  mục tiêu **ưu tiên cải thiện kết quả**:
  - Con số chính là event-F1 **macro**, micro kèm; mọi vòng chọn vẫn bằng **micro**.
  - S9 RQ1-v2 (v2 khởi tạo DataSEC × 3 seed) train ngay sau khi chốt v2; test chỉ sau vòng
    chọn cuối.
  - S10 Track 2 PretrainedSED: cổng khả thi T0 → ADR-0032 → T2a (xong 27/09) → T2b `frame_mn10`.
  - **Mốc đóng băng model 18/10**: vòng chọn cuối ghi trước (ADR-0031 §4); S8 (W5/W6 + phục vụ)
    chạy **một lần** sau mốc; viết báo cáo 19/10–09/11.
  - ADR-0027, ADR-0029, ADR-0030, ADR-0032 → Accepted; cụm từ VI (ADR-0025) duyệt tạm.
  - Push nhánh phụ `wip/sed-v2`: quyền push bị chặn trong phiên agent → **người dùng tự chạy** (đã
    push tới `bbae05b` 27/09; commit Track 2a sau đó chưa push).

**Cập nhật:** 25/09/2026 — **mọi số SED đã tính lại** sau khi sửa lỗi ghép cửa sổ
dự đoán (`7ada7d7`: cửa sổ cuối căn theo cuối audio bị nối thay vì đặt theo offset →
~10 s cuối mỗi recording nhân đôi/dịch trễ); 11 run quét θ lại trên dev, test một lần
(`3208dbb`). **RQ1 vẫn âm tính.** Ba nhánh SED (A/B/C, ADR-0002) train 8 epoch GPU,
`git.dirty=false` (`rq1_delta_official_20260924.md`):

| | Nhánh A (scratch) | Nhánh B (AudioSet) | Nhánh C (AudioSet→DataSEC) |
|---|---:|---:|---:|
| event-based F1 | 0.0360 | 0.0621 | 0.0472 |
| PSDS-1 | 0.2059 | 0.2818 | 0.2873 |
| PSDS-2 | 0.4514 | 0.6456 | 0.6462 |

`Δ = C − B` của run chính thức đơn lẻ: event-F1 −0.0149 (run đơn lẻ không kết luận được).
Kết luận chốt dựa trên nhiều run (ADR-0021), Welch t-test:

| Metric | Chính: 7 run sạch (B n=3, C n=4) | Độ nhạy: 10 run (5/5) |
|---|---|---|
| event-based F1 | B 0.0610±0.0048 · C 0.0539±0.0088 · p=0.234 | B 0.0604 · C 0.0535 · p=0.124 |
| PSDS-1 | B 0.2902 · C 0.2892 · p=0.913 | p=0.313 |
| PSDS-2 | B 0.6498 · C 0.6591 · p=0.181 | p=0.772 |

CI bootstrap theo recording (ghép cặp, 26/09): C − B event-F1 −0.0071 [−0.0164, +0.0021].

**RQ1 âm tính:** pretraining thêm trên DataSEC không tạo khác biệt đo được (event-F1
nghiêng về B > C nhưng p 0.12–0.23 — không được viết "C nhỉnh hơn"). Pretraining nói
chung (B/C vs A) giúp rõ. Trọng tâm đóng góp chuyển sang C1/C2/C4 (ADR-0021).

**Vì sao event-F1 thấp** (`collar_sensitivity_20260924.md`): nới collar onset 0.2 → 1.0 s
làm event-F1 tăng ~3 lần (B 0.062 → 0.185) → định vị thời gian là nút thắt lớn (ADR-0014);
ở collar 2 s vẫn chỉ ~0.2 → còn lỗi nhận dạng lớp (nhầm lớp là loại lỗi nhiều nhất).

**Train SED không tất định cùng seed**: code train không đổi, cùng seed
20260922, nhưng frame macro-F1 B 0.5850→0.5705, C 0.5947→0.5893. Classifier (D2)
thì tái lập bit-for-bit. Mọi số SED từ nay phải báo mean ± sd nhiều run.


**Cổng dữ liệu D3/D4 đã đóng** (`data-v1.0`). **Split DataSEC đã đóng băng**
(70/15/15). **D1–D6 xong toàn bộ** (số D1 chính thức: coarse macro-F1 test
**0.8467**, `git.dirty=false`, commit `38c3b7c`; D4 chọn λ_cons=0.5, trùng khít
D1 — bằng chứng chéo tái lập). **E1–E4 xong** (nợ kỹ thuật đã đóng).

**Pipeline W3–W4 (G2/H1/H2) đã verify chạy thật end-to-end**, không chỉ trên
smoke-test mà trên cả 3 nhánh thật: lưu logit thô → quét ngưỡng (global +
per-class) → đóng băng `postproc.json` → event-based F1 + PSDS-1/2 + bootstrap
CI + phân tích lỗi. Sửa 4 lỗi thật trong lúc verify (2 lỗi thư viện
numpy2/thiết kế PSDS, 1 lỗi thiếu field, 1 lỗi hiệu năng 20x) — chi tiết ở
`docs/AGENT_SYNC.md` §5 và ADR-0020.

**Ablation A2/A3 xong cả bộ ba A/B/C — n=3, kết luận rõ ràng cho mỗi cái:**

- **A2 (global vs per-class θ): overfit dev là vấn đề hệ thống, không phải
  triệu chứng riêng của một baseline yếu.** Per-class dev→test: A **−48%**, B
  **−39%**, C **−41%** — **không biến mất** ở model mạnh hơn. Global ổn định hơn
  hẳn: A −15%, B −4%, C −2%. Sau khi tính lại, trên **test** global còn cao hơn
  per-class ở cả 3 nhánh (B 0.079 vs 0.062) — quan sát trên test, **không** được
  dùng để đổi θ. Phải ghi vào Hạn chế (evaluation_protocol §2.4: 21 bậc tự do fit
  trên dev 142 recording), không đổi `postproc.json` để "sửa".
- **A3 (median filter): không kết luận rõ hướng nào.** Δ tổng hợp gần 0 và đổi
  dấu giữa các nhánh: A +0.0063, B +0.0026, C **−0.0014**. `glass_breaking`
  chỉ bị ảnh hưởng ở nhánh A yếu; B/C Δ=0.0000.

**W5 (grounded caption) đã verify wiring thật trên cả ba nhánh A/B/C** (không
phải kết quả nghiên cứu, chỉ kiểm code chạy đúng trên dữ liệu thật thay vì
fixture 1-event): 0/426 recording lệch bất biến G1-G3, 0 lỗi `document_builder`.
Bắt được 1 bug thật trong lúc verify: `ml/evaluation/grounding.py::_temporal_order`
collapse onset khi một lớp lặp lại trong timeline — đã sửa.

**Ablation A5 (duration prior percentile, nợ kỹ thuật #8) xong trên cả A/B/C.**
`d_min_s` (percentile 5): phẳng, không cần đổi. `g_max_s` (percentile 50): tín
hiệu **nhất quán 3/3 nhánh** cho thấy percentile 25 tốt hơn (F1 tăng cả ba
nhánh: +0.005/+0.015/+0.005), percentile 75 tệ hơn hẳn (F1 giảm cả ba nhánh) — ứng viên thật cho một
vòng chọn lại trên dev, nhưng **chưa đổi ADR-0003** vì quan sát này đến từ
test, không phải dev (không được tuning trên test). → Đã chọn lại trên dev ở ADR-0024.

**Tối ưu SED không train lại xong (task 4.9, ADR-0024).** Ensemble trung bình xác suất
các run sạch + chọn kiểu θ / percentile `g_max` bằng CV 5 fold trên **dev** (chia theo
`leakage_group`); luật chọn hệ thống ghi trước và lựa chọn commit **trước** test
(`0387225`). Cả 5 ứng viên chọn θ global 0.95 + `g_max` p25; test: event-F1 tăng 5/5
(+0.030 … +0.043), precision và recall cùng tăng, PSDS-1 tăng, PSDS-2 giảm nhẹ. Hệ thống
chọn = **ensemble C: event-F1 0.0941 [0.0624, 0.1277], PSDS-1 0.3489, PSDS-2 0.6987** —
không cao nhất trên test (run đơn B 0.1048) nhưng CI chồng lấn, không chọn lại. Deletion
thành lỗi chính (dự đoán 408/740 event). ADR-0003 giữ nguyên cho số RQ1.

### Đã có ✅

| Hạng mục | Bằng chứng |
|---|---|
| Git baseline | `c9ccbc6` scaffold, `3c80110` archive audit |
| DataSEC archive verify | 6,414,663,316 B, MD5 `29fa9b8c…`, verdict `pass` |
| DataSED archive verify | 4,510,378,259 B, MD5 `44e093f6…`, verdict `pass` |
| **Taxonomy xác minh từ archive** | 22/22 coarse + 10/10 nhóm subclass khớp, 0 unmapped |
| Archive audit tái lập được | `scripts/audit_archive.py`, 7 test |
| License | `cc-by-nc-sa-4.0` cả hai, từ Zenodo record |
| DataSED inventory | 717 WAV, 18.6847 h, 44.1 kHz, mono 716 / stereo 1 |
| DataSED annotation | 4,034 poly event / 21 class; 4,309 mono / 22 class |
| DataSEC inventory | 5,048 WAV, 23.7082 h, 44.1 kHz, mono 5,048/5,048 | `data/manifests/datasec_inventory_summary.json` |
| DataSED dedup T1 | 8 nhóm exact duplicate |
| Log-mel v1 | 717/717 file, 16 kHz, 64 mel, 50 fps |
| SED baseline (dò đường) | frame macro-F1 test 0.359448 |
| Dedup T1/T2/T3 | `ml/dataops/fingerprint.py` + `duplicates.py` + `dedup_run.py`; 44 test |
| Hiệu chuẩn ngưỡng T3 | Giữ 0.95/0.85; positive min 1.0000, negative max 0.9205, 0/5,000 vượt 0.95 |
| Leakage check D4 | `ml/dataops/leakage.py`; 5 kiểm §8.4; chặn chạy trước D3 |
| **Cổng D3 chạy xong** | 84 nhóm / 219 file; **3 nhóm xuyên dataset**; `docs/measurements/dedup_20260923.md` |
| Trùng xuyên dataset | `Sirens-0046`↔`S-0233` sim **1.000000**/35 s · `Sirens-0067`↔`S-0211` **1.000000**/13 s · `Train-0012`↔`S-0213` 0.9548/31 s |
| Mắt nối D3→D4 | `scripts/apply_cross_exclusions.py` + 10 test |
| Split DataSED **đã sinh lại sau D3** | 438/137/142; 687 nhóm rò rỉ, cụm lớn nhất 4; sha256 `d2924a5e45c2b271…` |
| Cổng D4 | 5/5 kiểm PASS, **đã chứng minh không rỗng**: bỏ exclusion → kiểm 5 FAIL đúng `Sirens-0046` |
| Rò rỉ xuyên dataset | **1 clip** `Sirens-0046.wav` (trùng `S-0233` ở validation, sim 1.000000) → dải `minor` 0.0198% |
| Phiếu duyệt tay | `data/manifests/review_worksheet.csv` + `docs/measurements/review_worksheet_20260923.md` |
| **Duyệt tay 35 cặp** | Xong: 10 `duplicate` · 1 `unsure` · 24 `distinct`, `human:patphh` |
| Rò rỉ cuối | **11 clip** / 5,048 = **0.2179%** → dải `minor`, **RQ1 vẫn hợp lệ** |
| Độ nhất quán chú giải | 8 cặp byte-identical gán nhãn 2 lần: **67/94** biên trong collar 0.2 s; **2/8** bất đồng lớp |
| Test suite | **467 pass** (25/09 tối), ruff sạch |
| JSON Schema contracts | 6 schema Draft 2020-12; 13 test contract pass |
| CI baseline | `.github/workflows/ci.yml`; guard `services/api` không import torch pass |
| Tài liệu vận hành + annotation | `TRAINING_OPS_PLAN.md` và `annotation_guideline.md` đã cập nhật 23/09 |
| W4–W6 nền tảng | Metric/bootstrap/error harness, grounded caption, event-store/retrieval fixtures; 11 test pass |
| W3 nền tảng | Raw prediction NPZ contract, post-processing calibration guards và run manifest v2 đã có code/test |
| **Split DataSEC đóng băng** | 3,434/744/740 = 69.8/15.1/15.1; 50/50 nhãn (22 coarse+28 subclass) phủ cả 3 split; sha256 `e8d3099010ac2937…` |
| **`logmel_panns_v1` đã trích** | DataSEC 5,048 + DataSED 717 file, 32 kHz, config sha256 `bbf5188f…` |
| **Checkpoint AudioSet đã xác minh** | Zenodo `3576403`, SHA-256 `7f0ea3a7ad9622f7…`, 92.2301% tham số transplant vào `PannsCNN14Encoder` |
| **D1 — train E1 (DataSEC classifier, nhánh C bước giữa)** | Test coarse macro-F1 **0.8467**, subclass macro-F1 all/n≥10 **0.6266/0.8453**, parent-consistency **0.9526**; `ml/runs/classifier_datasec_20260923T121808Z` |
| `data_inventory.md` | Sinh tự động từ manifest + split đóng băng |
| **D2 seed reproducibility** | 2 run 12 epoch cùng seed → SHA-256 `best.pt` giống hệt nhau |
| **D3 per-class report** | `scripts/report_per_class_metrics.py`, 22 coarse + 28 subclass từ checkpoint D1 |
| **D4 consistency sweep** | λ_cons=0.5 chọn qua guardrail+parent-consistency; test trùng khít D1 |
| **D5 ECE calibration** | T=1.5681 (dev-only); ECE test trước/sau 0.0332→0.0564 (báo trung thực, không ép đẹp) |
| **D6 sampler ablation** | balanced vs uniform; balanced giữ mặc định (ADR-0002 §4, kết luận đã ghi) |
| **E1–E4 nợ kỹ thuật** | Ngưỡng dedup ngắn, fmax tần số cao, phân bố clip <1s, baseline random parent-consistency — cả 4 đóng |
| **F2 chuẩn hoá DataSED** | Train-only z-score cho `logmel_panns_v1`, sẵn cho nhánh B |
| **G2 prediction NPZ** | `collect_predictions()` trong `ml/training/sed.py`, wire vào `train_sed.py`, verify thật trên nhánh A |
| **H1 eval deps** | `sed_eval`+`psds_eval` cài, pin, **2 bug thật đã sửa** (numpy2 trong `psds_eval`, `float(namedtuple)` trong code mình) |
| **H2 threshold+eval pipeline** | `scripts/sweep_threshold.py` + `scripts/evaluate_run.py` chạy thật end-to-end, **2 bug thật + 1 bug hiệu năng (20x) đã sửa** |
| **H3 event store** | Docker Compose + `pgvector/pgvector:pg16`, migration chạy thật, pgvector xác nhận hoạt động |
| **Nhánh A SED chính thức** | `sed_polyphonic_20260923T173234Z`, `git.dirty=false`. Event-F1 **0.0360**, PSDS-1/2 **0.2059/0.4514** (tính lại 25/09) |
| **Nhánh B SED thật (I1+I3)** | `sed_polyphonic_20260924T015736Z`. Test frame macro-F1 **0.5850**; event-F1 **0.0616**, PSDS-1/2 **0.2558/0.6713** (tính lại 25/09) |
| **Nhánh C SED thật (I2+I4)** | `sed_polyphonic_20260924T021958Z`. Test frame macro-F1 **0.5947**; event-F1 **0.0518**, PSDS-1/2 **0.2950/0.6467** (tính lại 25/09) |
| **RQ1 thăm dò (I5)** | `Δ=C−B`: −0.0098/+0.0392/−0.0246; `Δ=C−A`: +0.0158/+0.0891/+0.1953 (tính lại 25/09). Thăm dò (B/C dirty, 1 seed) — kết luận chính ở ADR-0021 |
| **Sửa lỗi ghép cửa sổ SED** | `7ada7d7`; 11 run tính lại `3208dbb`; độ dài timeline khớp audio (≤ 1 frame) |
| **Ablation A2 xong bộ ba A/B/C** | Per-class overfit dev hệ thống: A −48%, B −39%, C −41%; global ổn định hơn (A −15%, B −4%, C −2%) |
| **Ablation A3 xong bộ ba A/B/C** | Không kết luận rõ hướng nào (Δ gần 0, đổi dấu: +0.0063/+0.0026/−0.0014) |
| **W5 5.6 unconstrained (Qwen3.5-9B)** | ADR-0022; dev+test sinh và chấm; lexicon v2 đóng băng `6f5634bb…`; audit: 7/8 "bịa" là lỗi lexicon |
| **W5 5.7–5.8 constrained + đánh giá** | ADR-0023; test: constrained 0 vi phạm bối cảnh/G3/gọi tên quá mức, omission e2e 0.28 vs unconstrained 0.06 |
| **Tối ưu SED (4.9, ADR-0024)** | `sed_optimization_20260925.md`; chọn trên dev → ensemble C + θ global 0.95 + `g_max` p25; test event-F1 0.0941, PSDS-1 0.3489 |
| **W5 rà phản biện (26/09)** | CI + hiệu số cặp RQ2; caption constrained hết bị cắt (ngân sách token theo ký tự, ADR-0023 §7); nhánh cover omission 0 (ADR-0026); SED tối ưu: omission constrained 0.284 → 0.036; lexicon vs người 0.896/0.936 (ADR-0022 §6) |
| **W5 caption tiếng Việt (ADR-0025)** | Template VI + lexicon VI riêng (khớp giữ dấu); timeline thật dev/test oracle+e2e: 0 bịa/sót/G3/gọi tên quá mức; hash EN `6f5634bb…` không đổi — cụm từ VI duyệt tạm 26/09 (xem lại khi hoàn thiện giao diện) |
| **W5 n-gram (tham khảo)** | ADR-0023 §6: BLEU-4/CIDEr so với template — chỉ đo độ giống văn phong, không kết luận |
| **W5 lớp gộp (taxonomy §7)** | ADR-0023 §5; test e2e: template/constrained 0 caption gọi subclass như sự thật, unconstrained 11/18 (`sirens_and_alarms`) và 22/39 (`thunder_fireworks_gunshot`) |
| **W5 wiring verify xong bộ ba A/B/C (J2/J4/J5/J6)** | 426 recording thật, 0 lệch bất biến G1-G3, `document_builder` 0 lỗi. Sửa 1 bug thật `_temporal_order` |
| **Ablation A5 xong bộ ba A/B/C (nợ kỹ thuật #8)** | d_min percentile phẳng; g_max percentile 25 tốt hơn nhất quán 3/3 nhánh, 75 tệ hơn nhất quán 3/3 — ứng viên thật cho hiệu chuẩn lại trên dev, chưa đổi ADR-0003 |

### Đang làm / chưa nghiệm thu ◐

| Hạng mục | Còn thiếu |
|---|---|
| W6 (event store, RAG) | ✅ S8 02/10: corpus validation/test dựng lại từ event f2 (ADR-0040 §3); run B giữ nguyên để đối chiếu |
| W7 (ứng dụng) | ✅ 7.1–7.7 hoàn tất 02/10; artifact freeze, measurement tổng và `REPRODUCE.md` đã commit |
| **SED v2** (ADR-0030) | ✅ chốt 26/09 tối (ADR-0030 §9) |
| **Cải thiện cuối** (ADR-0031) | ✅ S9–S13 hoàn tất sớm 29/09. Commit `c3f0033` khóa f2 trước test; f2 test macro/micro 0.1206/0.1643. Không chọn lại dù f1 micro test 0.1817. RQ1-v2 âm tính về event-F1; S12 không cần. |
| **S8** (ADR-0040) | ✅ 02/10: W5 (dev+test, cả 3 nhánh LLM) và W6 (RAG, 8 cấu hình validation+test) xong trên f2; `s8_summary_20261002` |
| Tài liệu | L3 có outline, bảng/hình/bibliography và bản nháp Chương 1–4; còn Chương 5–7, dàn trang và slide |

### Chưa có ○

Giải thích vì sao PSDS không tăng (PAPER_NOTES §6 #8) · Chương 5–7 của báo cáo luận văn · dàn
trang DOCX theo mẫu khoa · slide bảo vệ.

### Việc tiếp theo — theo thứ tự

Lịch đầy đủ ở PLAN, khối "Lộ trình tới hạn nộp" (ADR-0031 §7).

1. ~~S9 RQ1-v2~~ — ✅ hoàn tất 29/09: 3 B-v2 vs 3 C-v2 trên test annotated sau commit S13;
   bootstrap C−B micro −0.0029 [−0.0254, +0.0199], âm tính về event-F1 (PAPER_NOTES S41).
2. ~~S10 Track 2 — T2a~~ — ✅ 27/09 tối (ADR-0032 §9, PAPER_NOTES S28–S29): BEATs đóng băng +
   head v2, pilot lr=0.001, 3 seed, ensemble (f1) 0.2114±0.0491 (gần bằng (c), dưới (d)), (f3)
   0.1813±0.0496. cSEBB thua θ global lần 3. Chỉ CV dev, chưa mở test.
   ~~T2b~~ — ✅ 28/09 03:56 (ADR-0032 §11, PAPER_NOTES S32–S34): (f2) 0.2224 (cSEBB), (f4)
   0.2248 (global). Chỉ CV dev.
3. ~~Nợ #24~~ — ✅ 27/09 (`4135d17`). Giải thích S21 (PSDS) trên dev — còn mở.
4. ~~Nợ #25 + CV annotated~~ — ✅ 28/09, phương án (B) (ADR-0034); dữ liệu này đã dùng để
   khóa lựa chọn S13 ngày 29/09.
5. ~~S11 focal~~ — ✅ 29/09 (ADR-0038): γ=2, 3 seed T2b, g1/g2; âm tính với thay hệ thống.
6. ~~S13~~ — ✅ 29/09: f2 khóa trước test; mọi ứng viên và RQ1-v2 đã báo; không chọn lại.
7. ~~L2~~ — ✅ xong sớm 28/09, chỉ validation.
8. ~~S8~~ — ✅ 02/10 (ADR-0040): W5+W6 trên f2, dev rồi test một lần; `s8_summary_20261002`,
   `test_ledger_20261002`. RQ3 structured/hybrid giảm khi đổi corpus (PAPER_NOTES S43, báo nguyên
   văn). W7 7.6–7.7 và demo local đã hoàn tất 02/10.
9. **L3** — ◐ 02/10: outline, 12 bảng, 7 hình, bibliography và bản nháp Chương 1–4 đã có;
   tiếp theo viết Chương 5–7, đối chiếu số, dàn trang DOCX và làm slide.
- **Trong lúc có run đang train, không để tree bẩn.** Sửa tài liệu thì làm trong git worktree ngoài
  repo, rồi fast-forward giữa hai run.

---

## 4. Quyết định đã khóa

Không thảo luận lại trừ khi có lý do mới. Mỗi thay đổi phải kèm một ADR.

| Quyết định | Chọn | ADR | Lý do ngắn |
|---|---|---|---|
| Dataset | DataSEC + DataSED | [0001](docs/decisions/ADR-0001-scope-and-datasets.md) | Có audio + nhãn công bố, DOI rõ, bỏ được công gán nhãn thủ công |
| Miền tuyên bố | Environmental acoustic monitoring | 0001 | **Không** tuyên bố tội phạm, khẩn cấp, an ninh trường học |
| Benchmark chính | DataSED polyphonic, 21 class | 0001 | `wind_turbine` ngoài polyphonic label set |
| Encoder | Baseline CNN+BiGRU · Đề xuất PANNs CNN14 | [0002](docs/decisions/ADR-0002-encoder-va-nhanh-transfer.md) | 3 nhánh A/B/C; **RQ1 = C − B**, không phải C − A |
| Cân bằng lớp khi pretrain | Class-balanced sampling | 0002 | `voices`+`music` = 57.5% DataSEC |
| Threshold | Per-class θ quét **trên dev** | [0003](docs/decisions/ADR-0003-threshold-va-post-processing.md) | Duration prior suy từ **train**, không từ dev |
| Embedding | BGE-M3, 1024-dim | [0004](docs/decisions/ADR-0004-embedding-cho-retrieval.md) | Đa ngữ VI/EN cùng không gian |
| Database | PostgreSQL 16 + pgvector | [0005](docs/decisions/ADR-0005-database-va-vector-store.md) | Temporal predicate + filter + vector trong **một** câu SQL |
| Fingerprint T3 | Bỏ C0, delta trị tuyệt đối, `fmax` 7000, chuẩn hoá z-score corpus | [0007](docs/decisions/ADR-0007-fingerprint-va-luat-dedup.md) | Không chuẩn hoá thì 52.6% cặp ngẫu nhiên vượt ngưỡng review |
| Tỉ lệ split DataSED | **60/20/20**, không phải 70/15/15 | [0008](docs/decisions/ADR-0008-ti-le-split-datased.md) | ADR-0003 lập luận trên dev 142 = 60/20/20; code và candidate đều vậy |
| Ngưỡng T3 theo overlap | 0.95/0.85 khi overlap ≥ 3 s; **0.99, không review** khi ngắn hơn | [0009](docs/decisions/ADR-0009-nguong-phu-thuoc-overlap.md) | 95.5% cặp có overlap đúng 1 s — nhiễu của phép so 16.6M cặp |
| Kiểm 5 (D4) theo corpus | benchmark giữ nghĩa cũ; pretraining hỏi "clip đã loại có vắng mặt" | [0013](docs/decisions/ADR-0013-kiem-5-theo-corpus.md) | Dùng chung sẽ pass rỗng — DataSEC không có dev/test cần bảo vệ |
| Checkpoint AudioSet — phạm vi nạp | Chỉ transplant `conv_block1…6`, **không** faithful full CNN14 | [0018](docs/decisions/ADR-0018-nap-mot-phan-checkpoint-panns.md) | Checkpoint gốc có `spectrogram_extractor/bn0/fc1/fc_audioset` mà encoder repo không có — viết lại toàn bộ sẽ đổi input pipeline ở tuần 2/8 |
| `scripts/train_classifier.py` viết lại | Bỏ hẳn `AudioClassifier`/`ClassificationFeatureDataset` cũ, dùng `HierarchicalAudioClassifier` + registry | [0019](docs/decisions/ADR-0019-viet-lai-train-classifier-datasec.md) | Script cũ đọc 2 file **chưa từng tồn tại** trong git — chưa bao giờ chạy được |
| Giao thức ECE (D5) | Chỉ head coarse; temperature scaling, T chọn trên dev; 15 bin; 2 số trước/sau | [0017](docs/decisions/ADR-0017-hieu-chuan-ece-datasec.md) | Head subclass có lớp n_test<25 làm ECE ra nhiễu; DataSED không phải phân loại đơn nhãn |
| RQ1 kết quả âm tính | Phân tích chính 7 run sạch, độ nhạy 10 run; báo mean±sd, không số đơn lẻ; trọng tâm sang C1/C2/C4 | [0021](docs/decisions/ADR-0021-rq1-ket-qua-am-tinh.md) | Train SED không tất định cùng seed; B≈C ở mọi cách chọn tập run (p 0.12–0.91, số tính lại 25/09) |
| Cấu hình PANNs cho SED nhánh B/C | `--encoder {audio,panns}`; cùng cửa sổ 10s/5s theo giây; nhánh C không cần normalization riêng (đi kèm checkpoint D1) | [0020](docs/decisions/ADR-0020-cau-hinh-panns-cho-sed-nhanh-bc.md) | Nhánh C fine-tune tiếp từ trọng số đã quen chuẩn hoá DataSEC — tự tính lại theo DataSED sẽ đẩy input lệch phân bố đã pretrain |
| Checkpoint AudioSet | Zenodo `3576403`, SHA-256 xác minh; **license `not recorded`** — xử lý như chưa rõ, không giả định permissive | [0015](docs/decisions/ADR-0015-checkpoint-audioset-panns.md) | Không có nó, nhánh B/C train sai thứ ADR-0002 định nghĩa |
| Hierarchical head DataSEC | Một encoder, 2 head tuyến tính, consistency loss = -log(khối lượng xác suất đúng gia đình) | [0016](docs/decisions/ADR-0016-hierarchical-head-consistency-loss.md) | CE 28-way một mình không phạt lệch gia đình coarse |
| Temporal head CNN14 | interpolate(nearest) phục hồi T; độ phân giải thật vẫn ở khối 1.28s | [0014](docs/decisions/ADR-0014-doi-chieu-do-phan-giai-thoi-gian-cnn14.md) | Cắm CNN14 thẳng vào SED head sẽ vỡ shape loss so với target 50fps |
| Ngưỡng cohesion | **sim ≥ 0.93**, trên mức dương tính giả đã đo 0.9205 | [0012](docs/decisions/ADR-0012-nguong-cohesion.md) | Ở 0.85 chaining tạo khối 315 file mật độ 0.024, lệch tỉ lệ split 5 điểm |
| Nguồn nhãn DataSEC | Cây thư mục, module **torch-free** `ml/dataops/datasec_labels.py` | [0011](docs/decisions/ADR-0011-nhan-va-do-phu-lop-datasec.md) | Không có file annotation; cổng dữ liệu không được phụ thuộc torch |
| Tập lớp kiểm phủ D4 | DataSED **21** polyphonic · DataSEC **50** (22 coarse + 28 subclass) | 0011 | Đo được 0/22 và 0/28 lớp kẹt trong < 3 `leakage_group` |
| Định danh item DataSEC | **`file_id`**, không bịa `recording_id` | [0010](docs/decisions/ADR-0010-dinh-danh-datasec-va-cong-freeze.md) | Archive chỉ phát hành clip rời; nguồn gốc đã nằm trong `leakage_group` đo được |
| Nghĩa của loại trừ D3 | Tách theo corpus: benchmark **giữ + buộc cùng nhóm**, pretraining **vắng mặt** | 0010 | Luật chung làm trượt chính split đã đóng băng |
| Subclass trên continuous | Chỉ báo trên DataSEC | [0006](docs/decisions/ADR-0006-danh-gia-subclass.md) | DataSED không có subclass ground truth |
| Caption song ngữ | EN benchmark, VI giao diện, embed cả hai | 0004 | So được với văn liệu AAC, truy vấn được tiếng Việt |
| Caption tiếng Việt | Template tất định + lexicon VI **file riêng**, khớp giữ dấu | [0025](docs/decisions/ADR-0025-caption-tieng-viet.md) | Không đổi hash EN đóng băng của RQ2; bỏ dấu làm G3 khớp nhầm ("tới phạm vi" → "tội phạm") |
| Hệ thống SED tối ưu | Ensemble C + θ global 0.95 + `g_max` p25, **chọn trên dev** | [0024](docs/decisions/ADR-0024-toi-uu-sed-ensemble-va-chon-hau-xu-ly-tren-dev.md) | Luật chọn ghi trước, commit trước test; ADR-0003 giữ cho số RQ1 |
| SED v2 | Recipe v2 (pool /8, BiGRU 2×256, 30 epoch, augmentation) + luật chọn ghi trước | [0030](docs/decisions/ADR-0030-cai-thien-sed-v2.md) | Sửa nguyên nhân đo được (pool /64, train ngắn) thay vì dò siêu tham số |
| Con số chính event-F1 | **Macro** trước, micro kèm; mọi vòng chọn hệ thống vẫn bằng **micro** | [0031](docs/decisions/ADR-0031-lo-trinh-cai-thien-cuoi-va-dong-bang-model.md) | Q2 đòi macro; luật chọn đã ghi trước bằng micro; micro ít nhiễu hơn trên dev 137 recording |
| Mốc đóng băng model | **18/10/2026**; vòng chọn cuối ghi trước; S8 (W5/W6 + phục vụ) chạy **một lần** sau mốc | 0031 | Không chạy lại W5/W6 nhiều lần (mỗi lần thêm một lượt mở test); dành 19/10–09/11 cho viết báo cáo |
| Không có risk score | Bỏ hoàn toàn | 0001 | Không có cơ sở gán mức nguy hiểm cho nguồn âm |

---

## 5. Thỏa thuận làm việc với AI

### Luôn làm

- **Đọc `CLAUDE.md` → `docs/PLAN.md` (tuần hiện tại) trước khi code.** Không tự
  chọn task ngoài kế hoạch.
- Task nào cũng bám vào một dòng trong `PLAN.md`. Không có dòng khớp → hỏi trước.
- **Dùng `.venv/Scripts/python.exe`**, không dùng `python` trên PATH (thiếu dependency).
- Chạy script validate trước khi tuyên bố xong. **"Code chạy" ≠ "nghiệm thu"**.
- Viết ADR vào `docs/decisions/` cho mỗi thay đổi kiến trúc.
- Cập nhật `CLAUDE.md` ở cuối mỗi block (§9).
- **Báo cáo trung thực:** test trượt thì nói trượt kèm output; bỏ bước nào thì nói rõ.
- **Số trong docs phải sinh từ script**, không chép tay. Mọi số phải truy được về
  artifact trong `data/manifests/` hoặc `ml/runs/`.
- **Ghi dẫn chứng cho paper** (người dùng 26/09: đề tài tập trung vào model, nghiên cứu,
  tối ưu, hướng tới paper):
  - Mỗi thí nghiệm, kỹ thuật thử và kết quả, **kể cả âm tính**, vào
    [PAPER_NOTES.md](docs/PAPER_NOTES.md), kèm số và file dẫn chứng.
  - Mỗi nguồn đã tra vào [RELATED_WORK.md](docs/RELATED_WORK.md): trích dẫn đầy đủ, mức
    V0–V4, cách tiếp cận (đọc trực tiếp hay qua tóm tắt), và một dòng trong nhật ký tra
    cứu §10.
  - Ý tưởng chưa làm vào PAPER_NOTES §5, không làm ngay.
- Sau khi sửa `ml/configs/taxonomy.yaml`: **grep toàn repo tìm tên lớp cũ TRƯỚC
  khi coi là xong.** `class_id` xuất hiện trong manifest, split, checkpoint và
  caption lexicon; đổi taxonomy mà không quét lại để lại dòng mồ côi mang lớp đã mất.

### Không bao giờ làm

- ❌ **Bịa số liệu, bịa tên dataset, bịa trích dẫn paper.** Không chắc → đánh dấu
  `⚠️ CẦN XÁC MINH` và ghi vào "Nợ kỹ thuật" của `PLAN.md`.
- ❌ Chạm test set để tuning bất cứ thứ gì. θ chọn trên **dev**, khóa lại, test
  chạy **một lần**.
- ❌ Suy duration prior từ dev hoặc test — chỉ từ train ([evaluation_protocol §2.2](docs/evaluation_protocol.md)).
- ❌ Tự viết lại metric đã có thư viện chuẩn (`sed_eval`, `psds_eval`).
- ❌ Dùng `taxonomy.class_ids` cho SED head — phải là `polyphonic_class_ids` (21).
- ❌ Tự tách lớp gộp `sirens_and_alarms` hay `thunder_fireworks_gunshot` bằng suy đoán.
- ❌ Sửa raw annotation. Nghi ngờ → ghi phân tích lỗi, không sửa dữ liệu.
- ❌ Commit audio, feature tensor, checkpoint hoặc vector index.
- ❌ Để `services/api` import torch hoặc load checkpoint.
- ❌ Mở rộng scope. Ý tưởng hay → ghi vào §8, không làm ngay.
- ❌ Viết caption suy diễn nguyên nhân/ý định/mức nguy hiểm (ràng buộc G3).

### Ưu tiên khi phải đánh đổi

1. **Tính đúng đắn của phương pháp** (không rò rỉ, không tuning trên test) — không bao giờ hy sinh
2. Nghiệm thu của tuần hiện tại
3. Đóng góp nghiên cứu C1/C2/C3
4. Độ hoàn thiện kỹ thuật
5. Độ đẹp của giao diện

### Ngôn ngữ

- Tài liệu, comment giải thích *vì sao*, giao diện, caption VI: **tiếng Việt**
- Code, tên biến, docstring, `class_id`, caption EN: **tiếng Anh**
- **Không dịch `class_id`** — luôn `glass_breaking`, không phải `kinh_vo`

---

## 6. Quy ước

| Hạng mục | Quy ước |
|---|---|
| Kích thước file | Code 200–400 dòng thường, 800 tối đa |
| Kích thước hàm | < 50 dòng |
| `file_id` | `<dataset>:<relative_path>` |
| `recording_id` | `datased:S-0001` hoặc `upload:<uuid>` |
| `class_id` | snake_case tiếng Anh, đúng 22 giá trị trong `ml/configs/taxonomy.yaml` |
| SED class list | **21** class từ `taxonomy.polyphonic_class_ids` |
| Run ID | `<task>_<YYYYMMDDTHHMMSSZ>` |
| Model version | `<component>-v<major>.<minor>`, ví dụ `sed-v1.0` |
| Commit | `<type>: <mô tả>` — feat, fix, refactor, docs, test, chore, exp. **Thân bắt buộc** (từ 24/09): mục *Bối cảnh* · *Thay đổi* · *Kiểm chứng* · *Ảnh hưởng*, tiếng Việt có dấu; tách commit theo nhóm logic |
| Nhánh | Hiện tại `master` |
| Config | YAML trong `ml/configs/`, **không hardcode** hyperparameter |
| Seed | 20260922 cho split và training |
| API response | Envelope `{success, data, error, meta}` |
| ADR | `ADR-NNNN-short-title.md`, 6 mục cố định |
| Measurement | `<chủ đề>_<YYYYMMDD>.md` hoặc `<run_id>.md`, **sinh tự động** |
| Số trong artifact | Giữ đầy đủ; làm tròn chỉ ở tầng trình bày |

---

## 7. Lệnh hay dùng

```bash
# ==== Chất lượng ==== (không chạy qua pipe: `| tail` nuốt mã thoát)
.venv/Scripts/python.exe -m pytest -q
.venv/Scripts/python.exe -m ruff check .
.venv/Scripts/python.exe -m scripts.check_doc_claims      # số chính trong docs ↔ artifact (docs/claims.yaml)
.venv/Scripts/python.exe -m scripts.check_doc_commands    # lệnh trong REPRODUCE/CLAUDE/DEMO ↔ code
.venv/Scripts/python.exe -m scripts.check_doc_links       # link tương đối trong docs chính

# ==== Dữ liệu: D0 — metadata và toàn vẹn archive ====
.venv/Scripts/python.exe -m scripts.data_sources metadata datasec datased
.venv/Scripts/python.exe -m scripts.data_sources download datasec --workers 8
.venv/Scripts/python.exe -m scripts.audit_archive datasec
.venv/Scripts/python.exe -m scripts.audit_archive datased --labels-in-annotations
.venv/Scripts/python.exe -m scripts.report_archive_audit datasec datased

# ==== Dữ liệu: D1–D2 ====
.venv/Scripts/python.exe -m scripts.data_sources extract datasec
.venv/Scripts/python.exe -m scripts.build_inventory datased
.venv/Scripts/python.exe -m scripts.prepare_datased
.venv/Scripts/python.exe -m scripts.extract_features datased

# ==== Dữ liệu: D3–D4 ====
.venv/Scripts/python.exe -m scripts.find_duplicates signatures --workers 8
.venv/Scripts/python.exe -m scripts.find_duplicates calibrate
.venv/Scripts/python.exe -m scripts.find_duplicates detect
.venv/Scripts/python.exe -m scripts.find_duplicates regroup   # đổi ngưỡng, không so lại
.venv/Scripts/python.exe -m scripts.report_duplicates
.venv/Scripts/python.exe -m scripts.create_splits datased
.venv/Scripts/python.exe -m scripts.apply_cross_exclusions datased
.venv/Scripts/python.exe -m scripts.build_review_worksheet     # sinh phiếu duyệt tay
.venv/Scripts/python.exe -m scripts.apply_review_decisions     # sau khi điền phiếu
.venv/Scripts/python.exe -m scripts.check_leakage datased

# ==== Huấn luyện ====
.venv/Scripts/python.exe -m scripts.train_classifier --epochs 30 --device cuda
.venv/Scripts/python.exe -m scripts.train_sed --evaluate-test                        # nhánh A
.venv/Scripts/python.exe -m scripts.train_sed --encoder panns --audioset-checkpoint "artifacts/checkpoints/Cnn14_mAP=0.431.pth" --evaluate-test   # nhánh B
.venv/Scripts/python.exe -m scripts.train_sed --encoder panns --datasec-checkpoint ml/runs/<classifier_run>/checkpoints/best.pt --evaluate-test  # nhánh C
# Số chính thức: chạy trên tree sạch (`git status --porcelain` rỗng — file untracked cũng tính là dirty)
.venv/Scripts/python.exe -m scripts.report_run ml/runs/<run_id>

# ==== Đánh giá SED (sau khi train) ====
.venv/Scripts/python.exe -m scripts.sweep_threshold ml/runs/<run_id>    # θ trên dev → postproc.json
.venv/Scripts/python.exe -m scripts.evaluate_run ml/runs/<run_id>       # test một lần
.venv/Scripts/python.exe -m scripts.report_rq1_multiseed --branch-b <runs...> --branch-c <runs...>
.venv/Scripts/python.exe -m scripts.report_branch_per_class --branch-b <runs...> --branch-c <runs...>
.venv/Scripts/python.exe -m scripts.report_collar_sensitivity ml/runs/<run_id> [...]
.venv/Scripts/python.exe -m scripts.report_threshold_ablation ml/runs/<run_id>      # A2
.venv/Scripts/python.exe -m scripts.report_median_filter_ablation ml/runs/<run_id>  # A3
.venv/Scripts/python.exe -m scripts.report_duration_prior_ablation ml/runs/<run_id> # A5
.venv/Scripts/python.exe -m scripts.generate_captions ml/runs/<run_id>  # verify wiring W5

.venv/Scripts/python.exe -m scripts.report_confusable_pairs ml/runs/<run> [...]   # 4.6, dev
.venv/Scripts/python.exe -m scripts.report_multirun_bootstrap --branch B <runs...> --branch C <runs...>
.venv/Scripts/python.exe -m scripts.report_pos_weight_ablation ml/runs/<run> [...] # A4

# ==== Cải thiện SED (ADR-0030) ====
.venv/Scripts/python.exe -m scripts.report_sed_ceilings [--run ml/runs/<run>]  # trần + phân rã lỗi, dev
.venv/Scripts/python.exe -m scripts.select_sebb_cv ml/runs/<run> --workers 6    # cSEBB, CV dev
.venv/Scripts/python.exe -m scripts.select_postproc_cv ml/runs/<run> --modes global --workers 6
.venv/Scripts/python.exe -m scripts.train_sed --encoder panns --audioset-checkpoint "artifacts/checkpoints/Cnn14_mAP=0.431.pth" --recipe v2 --seed <s>   # KHÔNG --evaluate-test
.venv/Scripts/python.exe -m scripts.evaluate_run ml/runs/<run> --split dev --postproc <file>  # dev in-sample
.venv/Scripts/python.exe -m scripts.dump_predictions ml/runs/<run> --verify-dev   # đường dump trùng bit?
.venv/Scripts/python.exe -m scripts.dump_predictions ml/runs/<run> --split test   # CHỈ sau khi lựa chọn đã commit
.venv/Scripts/python.exe -m scripts.build_ensemble --splits dev --label v2 <runs...>  # ensemble chỉ-dev
.venv/Scripts/python.exe -m scripts.select_sed_v2 --candidate "nhãn=ml/runs/<run>" ...  # luật ADR-0030 §5, chỉ dev
.venv/Scripts/python.exe -m scripts.report_sed_v2_ablation --full <3 seed> --ablation "nhãn=<run>" ...
.venv/Scripts/python.exe -m scripts.report_boundary_errors --run "nhãn=ml/runs/<run>" ...  # xác suất + sai số biên, dev
.venv/Scripts/python.exe -m scripts.report_event_f1_macro   # macro từ per-class đã lưu, không chạy lại test
# Thứ tự đầy đủ sau hàng đợi: PLAN, khối "SED v2", mục Runbook

# ==== Hệ thống cuối B0 + LBR (ADR-0041/0045/0047/0048; chi tiết docs/REPRODUCE.md) ====
.venv/Scripts/python.exe -m scripts.fit_lbr_oof --source ml/runs/<sed_oof_B0_h5_*> --transfer ml/runs/<sed_oof_P1_B0x3_h5_*> --label B0
.venv/Scripts/python.exe -m scripts.export_lbr_oof_events --lbr-run ml/runs/<sed_lbr_*> --point f1
.venv/Scripts/python.exe -m scripts.report_psds_diagnosis --eval-set annotated            # chỉ dev
.venv/Scripts/python.exe -m scripts.report_rq2_llm_systems --split dev --eval-set annotated
.venv/Scripts/python.exe -m scripts.report_final_numbers --rq2-llm <json> --psds-diagnosis <json>

# ==== Retrieval (W6) ====
docker compose up -d
.venv/Scripts/python.exe -m scripts.build_retrieval_index --split validation test
.venv/Scripts/python.exe -m scripts.evaluate_retrieval --split validation   # test: một lần
.venv/Scripts/python.exe -m scripts.evaluate_answers --split validation

# ==== Ứng dụng (W7, ADR-0029) ====
.venv/Scripts/python.exe -m scripts.check_inference_parity    # phục vụ = hệ thống đã đo
.venv/Scripts/python.exe -m scripts.serve_demo                # db → inference → api + UI :8010
docker compose --profile app up -d --build                     # api + UI trong Docker :8088
cd services/frontend && npm ci && npm test && npm run build

# ==== Hình báo cáo ====
.venv/Scripts/python.exe -m scripts.build_system_overview     # Hình 1.1 + HTML tương tác (cần Node + Playwright)
.venv/Scripts/python.exe -m scripts.build_operation_chain     # Hình 4.2 chuỗi phép tính (cần Node + Playwright)

# ==== Bản gọn v2 (report/gon2_src; quy trình dựng ở report/kiem_tra_ban_gon_v2.md) ====
.venv/Scripts/python.exe -m scripts.build_gon2_figures           # bảy hình mới của v2
.venv/Scripts/python.exe -m scripts.build_erd_figure             # Hình 5.5 ERD chân quạ (n08, cần Node + Playwright)
.venv/Scripts/python.exe -m scripts.set_docx_image_widths <docx> --width <ảnh>=<cm>
.venv/Scripts/python.exe -m scripts.check_report_acronyms --source report/gon2_src

# ==== Báo cáo version 2 (report/gon3_src → report/KHOA_LUAN_v2.{docx,pdf}) ====
.venv/Scripts/python.exe -m scripts.build_system_overview_v2     # sơ đồ tổng quan mở rộng o01v2 (cần Node + Playwright)
.venv/Scripts/python.exe -m scripts.build_lbr_example            # ví dụ LBR n10 (S-0446, dev OOF)
.venv/Scripts/python.exe -m scripts.build_midterm_report --source report/gon3_src --output report/KHOA_LUAN_v2.docx --bibliography report/gon_src/bibliography.bib
.venv/Scripts/python.exe -m scripts.check_midterm_docx --docx report/KHOA_LUAN_v2.docx --source report/gon3_src

# ==== Báo cáo version 3 rút gọn (report/gon4_src → report/KHOA_LUAN_v3.{docx,pdf}) ====
.venv/Scripts/python.exe -m scripts.build_system_overview_v4     # hình tổng quan rút gọn, ba kiểu a/b/c → report/gon4_figures/o01v4*_system_overview (cần Node + Playwright)
.venv/Scripts/python.exe -m scripts.build_operation_chain_v4    # Hình 4.1 chuỗi phép tính khớp hình tổng quan d → report/gon4_figures/o02v4_operation_chain (cần Node + Playwright)
.venv/Scripts/python.exe report/giai_thich_so_do/build_docx.py   # tài liệu giải thích hai sơ đồ → report/giai_thich_hai_so_do.docx (ví dụ: trace_pipeline.py, qa_examples.py cần llama.cpp, plot_example.py)
.venv/Scripts/python.exe report/hoi_dap_hoi_dong/build_docx.py   # tài liệu hỏi đáp hội đồng → report/hoi_dap_hoi_dong_v82.docx (rồi update_docx_fields.ps1)
.venv/Scripts/python.exe -m scripts.build_midterm_report --source report/gon4_src --output report/KHOA_LUAN_v3.docx --bibliography report/gon_src/bibliography.bib
.venv/Scripts/python.exe -m scripts.set_docx_image_widths report/KHOA_LUAN_v3.docx --width report/gon4_figures/o01v4d_system_overview.png=15.5 --width report/gon4_figures/o02v4_operation_chain.png=15.5 --width report/gon_figures/f03a_demo_upload_timeline.png=15.5 --width report/gon_figures/f03b_demo_query_evidence.png=15.0
powershell -File scripts/update_docx_fields.ps1 -Path report/KHOA_LUAN_v3.docx
.venv/Scripts/python.exe -m scripts.check_midterm_docx --docx report/KHOA_LUAN_v3.docx --source report/gon4_src
.venv/Scripts/python.exe -m scripts.check_report_acronyms --source report/gon4_src

# ==== Slide (mặc định bộ v3; --style v2 / v1 dựng lại bộ cũ) ====
.venv/Scripts/python.exe -m scripts.thesis_slides.schematics      # hình minh họa x07–x09
.venv/Scripts/python.exe -m scripts.build_progress_slides          # GVHD v3 (--style v2)
.venv/Scripts/python.exe -m scripts.build_defense_slides           # hội đồng v3 (--style v1)
.venv/Scripts/python.exe -m scripts.build_progress_slides --style v4   # GVHD v4, ghi chú từ kich_ban_doc_tien_do_v4.md
.venv/Scripts/python.exe -m scripts.thesis_slides.check_sync report/slide_tien_do_gvhd_v4.pptx
.venv/Scripts/python.exe -m scripts.thesis_slides.script_docx    # kịch bản v4 → DOCX (rồi update_docx_fields.ps1)
.venv/Scripts/python.exe -m scripts.thesis_slides.check_numbers report/slide_bao_ve_hoi_dong_v3.pptx
.venv/Scripts/python.exe -m scripts.build_defense_slides --style v4   # hội đồng rút gọn, ghi chú từ kich_ban_bao_ve_hoi_dong_v4.md
.venv/Scripts/python.exe -m scripts.thesis_slides.check_sync report/slide_bao_ve_hoi_dong_v4.pptx --script report/slide/kich_ban_bao_ve_hoi_dong_v4.md --main 16 --no-glossary
.venv/Scripts/python.exe -m scripts.thesis_slides.figures_v5        # hình nền trắng y01–y09 của bộ v5
.venv/Scripts/python.exe -m scripts.build_defense_slides --style v5   # hội đồng 26 slide kiểu đơn giản, ghi chú từ kich_ban_bao_ve_hoi_dong_v5.md
.venv/Scripts/python.exe -m scripts.thesis_slides.check_sync report/slide_bao_ve_hoi_dong_v5.pptx --script report/slide/kich_ban_bao_ve_hoi_dong_v5.md --main 26 --no-glossary
.venv/Scripts/python.exe -m scripts.thesis_slides.figures_v6        # hình y10–y17, z14a–z18 của bộ v6
.venv/Scripts/python.exe -m scripts.build_defense_slides --style v6   # hội đồng 19 slide + 10 phụ lục, ghi chú từ kich_ban_bao_ve_hoi_dong_v6.md
.venv/Scripts/python.exe -m scripts.thesis_slides.check_sync report/slide_bao_ve_hoi_dong_v6.pptx --script report/slide/kich_ban_bao_ve_hoi_dong_v6.md --main 19 --no-glossary --source report/KHOA_LUAN_v3.docx
.venv/Scripts/python.exe -m scripts.thesis_slides.check_numbers report/slide_bao_ve_hoi_dong_v6.pptx --source report/KHOA_LUAN_v3.docx
.venv/Scripts/python.exe -m scripts.thesis_slides.figures_v7        # hình z20 so LBR chính và LBR ứng dụng, z21 slide kết luận, z22 ba chức năng (slide 2.1)
.venv/Scripts/python.exe -m scripts.build_defense_slides --style v7   # theo mẫu report/KLTN_Slide.pptx, 17 slide + 16 phụ lục (10 bảng của báo cáo v3), không ghi chú
.venv/Scripts/python.exe -m scripts.thesis_slides.check_numbers report/slide_bao_ve_hoi_dong_v7.pptx --source report/KHOA_LUAN_v3.docx
.venv/Scripts/python.exe -m scripts.thesis_slides.check_style report/slide_bao_ve_hoi_dong_v7.pptx
.venv/Scripts/python.exe -m scripts.thesis_slides.derive_v8        # v8 = chép v7 người dùng sửa tay, đổi chữ/thứ tự; 20 slide + 20 phụ lục
.venv/Scripts/python.exe -m scripts.thesis_slides.check_numbers report/slide_bao_ve_hoi_dong_v8.pptx --source report/KHOA_LUAN_v3.docx
.venv/Scripts/python.exe -m scripts.thesis_slides.check_style --counts report/slide_bao_ve_hoi_dong_v3.pptx
powershell -File scripts/export_pptx.ps1 -Pptx report/slide_bao_ve_hoi_dong_v3.pptx -Pdf report/slide_bao_ve_hoi_dong_v3.pdf
```

---

## 8. Ý tưởng để dành

Không làm bây giờ. Ghi ở đây để khỏi mở rộng scope giữa chừng.

- Hop nhỏ hơn 320 cho class impulsive (`Gunshot` chỉ ~5 frame ở 50 fps).
- **Từ giai đoạn SED v2 (chi tiết, rủi ro, nguồn ở [PAPER_NOTES §5](docs/PAPER_NOTES.md)):**
  - ~~Transformer pretrain theo frame (PretrainedSED, 40 ms)~~ — **đã duyệt 26/09**, thành S10
    (ADR-0031 §3).
  - Soundscape tổng hợp từ clip DataSEC train (kiểu DESED/Scaper) — cơ chế transfer khác
    pretraining. ADR-0031 §5: chỉ làm khi còn ≥ 1 tuần trước mốc 18/10.
  - Train chung nhãn mạnh DataSED + nhãn yếu DataSEC.
  - ~~Loss focal/asymmetric thay `pos_weight` cho lớp hiếm bị bỏ sót~~ — thành S11 (ADR-0031 §5),
    nếu còn thời gian.
  - Frequency dynamic convolution.
- `logmel_v2` với ref cố định, để giữ mức áp suất âm tuyệt đối.
- Multi-task: SED + subclass cùng lúc thay vì hai giai đoạn.
- Spatial SED nếu tìm được dataset multi-channel cùng miền.
- Gán nhãn subclass cho một tập con DataSED để RQ4 trả lời đầy đủ.
- Streaming thật với overlap-add và event stitching.
- Đối chiếu với dataset của nhóm tác giả khác để kiểm tính suy rộng.

---

## 9. Giao thức cập nhật

Cuối mỗi block công việc:

1. Cập nhật §3 nếu trạng thái đổi.
2. Thêm dòng vào §10 nhật ký, có ngày.
3. Cập nhật [docs/STATUS.md](docs/STATUS.md) nếu có artifact mới.
4. Viết ADR nếu có quyết định kiến trúc.
5. Sinh measurement bằng script nếu có số mới.
6. Ghi phát hiện, kỹ thuật và kết quả (kể cả âm tính) vào [PAPER_NOTES.md](docs/PAPER_NOTES.md);
   nguồn mới vào [RELATED_WORK.md](docs/RELATED_WORK.md) §2.1/§10.

**Không ghi "đã hoàn thành" nếu chưa có command và artifact kiểm chứng.**

---

## 10. Nhật ký tiến độ

### 2026-12-25 — Dọn ổ đĩa sau khi nộp

Người dùng duyệt xóa 7,2 GB: `data/cache` (dựng lại bằng `scripts.cache_waveforms`, thêm `--source datasec_o_f` cho phần DataSEC), `best.pt` của 3 run BEATs thử learning rate, 5 tệp `last.pt`, checkpoint ATST-F không dùng, tệp zip template trùng. SHA-256 từng tệp ở `docs/measurements/disk_cleanup_20261225.json` (`data/cache` chỉ ghi số tệp và dung lượng). Manifest, dự đoán, kết quả đánh giá giữ nguyên; 513 artifact của `artifact_freeze_20261111` còn đủ và đúng kích thước (không băm lại). Theo yêu cầu người dùng, xóa thư mục và tài nguyên Docker của dự án cũ `audio-security-rag` trên máy; bản GitHub không đụng tới.

### 2026-12-22 — Tài liệu hỏi đáp hội đồng

Người dùng yêu cầu suy ra thật nhiều câu hội đồng có thể hỏi theo slide v82 và báo cáo v3, kèm câu trả lời và kết quả, ghi vào tệp Word mới. Đọc chữ 40 slide và các chương v3; chạy lại bộ nạp ví dụ của slide 10 để biết đúng nghĩa 0,88 / 0,92 / 0,51 của S-0156. Tự bắt khi đối chiếu: câu PSDS nói báo cáo có cột lưới tuyến tính (v3 đã bỏ cột này); câu đề xuất nói "số SED đầu tiên trên DataSED" (báo cáo cố ý tránh chữ "đầu tiên"); phân loại đóng góp tự đặt lệch Bảng 1.3 (viết lại theo đúng sáu đóng góp); ba câu suy diễn không có số đo (độ lệch hai khung 40 ms, cực điểm của bộ chấm lại, "tất định" của llama.cpp). Bảng phân công của tài liệu 15/12 khác Phụ lục D v3; tài liệu mới theo v3. Bộ kiểm số còn 8 mục, đều là ngày, mã bản ghi hoặc phần trăm quy từ số của báo cáo. Gate: ruff sạch, pytest 1397 pass.

### 2026-12-22 — Tài liệu giải thích hai sơ đồ

Người dùng cần giải thích từng ô của Hình 1.2 và Hình 4.1, kèm đầu vào, đầu ra và ví dụ, viết vào một tệp Word. Đối chiếu mã trước khi viết: phổ mel của Frame-MobileNet (0–7.000 Hz, Kaldi), $\Delta$ của cSEBB (16 khung mỗi phía), vector chấm lại 271 chiều (147 + 122 + 2), năm bảng ghi khi tải tệp. Tự bắt khi xem trang: mục lục tiếng Anh, trang gần trống do ngắt trang trước mọi chương, câu trích trong khối mã bị ngắt giữa chữ (đổi sang khối dòng có kiểu riêng), cột bảng chia đều làm số xuống dòng (chia theo độ dài nội dung), ngoặc kép JSON bị đổi thành ngoặc cong (thoát ký tự). Câu "tập kiểm tra dùng một lần" sửa theo đúng báo cáo: 42 lượt, mỗi cấu hình đã khóa một lần. Gate: ruff sạch, pytest 1397 pass.

### 2026-12-22 — Hình tổng quan rút gọn, ba kiểu

Người dùng duyệt kế hoạch và cho chạy tự động qua đêm, sáng tự chọn một trong ba kiểu. Trước khi vẽ, đối chiếu luồng trong mã: `retrieval.py` gọi bộ hiểu câu hỏi và nhúng câu hỏi rồi `store.search(filters, vector)`; `build_document(caption, timeline)` nhận cả mô tả lẫn sự kiện; `MAX_CITED = 3`. Tự bắt khi xem ảnh: nhãn hai nhánh của dòng thời gian nằm đè viền dải sinh mô tả (dời vào hàng tên dải); chú giải ghi khâu A là "bổ sung" trong khi báo cáo gọi là "ghép bằng chứng" (sửa theo báo cáo). Ruff trên toàn repo báo 3 lỗi ở `scripts/thesis_slides/derive_v8.py`, `pptx_ops.py`: tệp chưa commit của một phiên khác đang làm slide v8, không đụng tới. Gate: pytest 1392 pass.

### 2026-12-22 — Slide v8 từ bản v7 sửa tay

Người dùng chạy /plan: bố cục bám chương báo cáo, 15 phút, ưu tiên LBR và kết quả; trả lời ba câu (giữ tên "Thực nghiệm", Phần 4 hai slide, dữ liệu ở đầu Phần 3) rồi cho chạy tự động qua đêm. Mọi chữ mới đối chiếu `report/gon4_src` ("không cần mạng", "0,22 s", "14 lần", ví dụ của Hình 4.10). Xem 40 slide xuất bằng PowerPoint: hình Hình 4.10 dạng ảnh chữ quá nhỏ nên vẽ lại bằng hình PowerPoint; "BGE-M3" bị ngắt dòng trong hộp suy luận; bảng RQ3 nằm sau bảng mục tiêu nên sửa thứ tự phụ lục. Gate: ruff sạch, pytest 1397 pass.

### 2026-12-21 (tiếp 5) — Slide v7: Cơ sở lý thuyết giới thiệu nhanh

Người dùng: phần 2 cần giới thiệu nhanh ba chức năng chính, rồi học chuyển giao và độ đo; không cần giải mã có ràng buộc. Thay hai slide cũ (phát hiện kèm độ đo; RAG kèm giải mã có ràng buộc) bằng ba slide. Số trên slide lấy từ mục 2.2 và 2.4 của báo cáo v3. Xem ảnh xuất bằng PowerPoint: khung cột 3 của hình mới bị cắt mép phải, đã thu hẹp cột. Gate: ruff sạch, pytest 1392 pass, check_numbers 0 số lạ, check_style 0 vi phạm.

### 2026-12-21 (tiếp 4) — Slide v7: trang so LBR chính và LBR ứng dụng

Người dùng: thêm kết quả F1 của LBR chính và LBR ứng dụng lên cùng một trang. Lấy số từ `calibration_20261123.json` (nguồn của Bảng 6.7), kiểm từng số có trong `KHOA_LUAN_v3.docx` (báo cáo ghi 0,7821, không phải 0,7820). Thêm slide 4.3 có biểu đồ năm ô và Bảng 6.7 ở phụ lục. Xem ảnh xuất bằng PowerPoint: không tràn chữ. Gate: ruff sạch, pytest 1392 pass, check_numbers 0 số lạ, check_style 0 vi phạm.

### 2026-12-21 (tiếp 3) — Slide v7 rút gọn, phụ lục bảng

Người dùng yêu cầu bỏ kịch bản, rút gọn, thêm phụ lục bảng và thay hình kiến trúc bằng hình trong báo cáo v3. Đọc danh mục bảng và các trang bảng của `KHOA_LUAN_v3.pdf` (trang in = trang PDF − 18), chép chữ và số theo bản in (tên hiển thị như "hệ cơ sở", "LBR chính"). Hình 1.2 gần vuông (2439×2550 px) nên đặt cao hết vùng dưới tiêu đề, không có câu ý chính. check_style bắt bốn slide bảng 123–152 tiếng (nới 160 cho riêng các slide đó) và một câu ghi chú 19 tiếng (rút). Xem ảnh xuất bằng PowerPoint: các bảng ở 14 pt không tràn. Gate: ruff sạch, pytest đủ.

### 2026-12-21 (tiếp 2) — Slide v7 theo mẫu của thầy

Người dùng chạy /plan cho việc đổi sang mẫu của thầy, trả lời bốn câu (bỏ slide công trình, email, ngày như mẫu, ghi ra v7). Trước đó chốt v6 13 slide chính bằng commit `12dc0e9`. Khi bỏ slide mẫu, python-pptx đặt tên phần slide mới trùng `slide5.xml` nên phải đánh số lại tên phần. check_sync bắt MSSV trên slide liên hệ chưa có trong lời đọc; check_style bắt slide 1.3 94 tiếng (rút còn 88). Xem ảnh xuất bằng PowerPoint: sửa lời chỉ hình slide 3.5 (ảnh ở bên phải). Gate: ruff sạch, pytest 1392 pass.

### 2026-12-21 (tiếp) — Slide v6: hình ví dụ thay chữ

Người dùng: mở rộng slide LBR bằng hình, thêm hình kết quả, làm lại slide 1–3, mọi chỗ dùng hình ví dụ thay chữ. Chọn hai bản ghi ví dụ bằng cách tìm trên dự đoán ngoài mẫu bản ghi LBR tăng nhiều sự kiện khớp nhất; S-0009 (hình bài toán) bị LBR làm giảm 2 sự kiện khớp nên không dùng làm ví dụ LBR. Số khớp trong hình tính lại và kiểm bằng `event_counts_per_recording`. Lớp mèo của hệ cơ sở có F1 NaN do không có dự đoán nào: tính 0 sau khi kiểm độ phủ bằng 0 (có test). Tự bắt khi xem PDF: nhãn "nhãn gốc" sát tiêu đề ô 1 của hình bốn bước; hình ba câu hỏi nhỏ (bỏ chú thích để hình to hơn). Test viết sai dung sai biên cuối (sự kiện 2 s được 0,4 s), sửa ca thử. Lời đọc đầu tiên 2.666 tiếng, rút còn 2.580. Gate: ruff sạch, pytest 1386 pass + 2 test mới, check_sync/numbers/style 0 lỗi.

### 2026-12-21 — Slide hội đồng v6 (16 slide + 10 phụ lục)

Người dùng chạy /plan; bản 16 slide bị chê hơi dài, bản 11 slide được đề xuất, rồi người dùng quay lại bố cục 16 slide vì sẽ tự bỏ slide khi thiếu giờ. Tách thân slide v5 thành hàm dùng lại; dựng lại v5 và so từng mục trong tệp nén: chỉ khác dấu thời gian trong bảng tính nhúng của biểu đồ. Bộ kiểm số với báo cáo v3 bắt "29–57%" (có ở bản gọn, không có ở v3) nên đổi sang 27%; đọc lại mục RQ3 của v3 thì thấy kết hợp thua chỉ ngữ nghĩa ở ba kho chứ không phải bốn (kho LBR ứng dụng đảo chiều), đã sửa câu trong kịch bản. `check_style` bắt slide 4.3 (95 tiếng) và câu kết slide cảm ơn (24 tiếng một khung), đã rút. Xem 26 slide trên PDF xuất bằng PowerPoint: chữ trong bốn hình mới chỉ khoảng 11 pt khi đặt lên slide, vẽ lại với chữ lớn và khung hẹp hơn. Gate: ruff sạch, pytest 1386 pass.

### 2026-12-20 (tiếp) — Báo cáo version 3 rút gọn

Người dùng: v2 quá nhiều chữ, khó hiểu; muốn 100–110 trang và tên hình/bảng ngắn. Rút từng chương, dựng lại và đo trang sau mỗi lượt: 131 → 127 → 120 → 112 → 111 → 110. Khi số trang chững lại thì nguyên nhân là hình lớn bị đẩy sang trang sau, hoặc chương kết thúc chỉ còn vài dòng ở trang mới. Tự bắt: định nghĩa phép kiểm Welch suýt bị cắt khỏi Chương 2 trong khi bảng nối chỉ số ở Chương 4 còn trích nó; PSDS chưa được viết đầy đủ ở lần đầu trong Chương 1 (bộ kiểm viết tắt bắt được); phụ lục ghi cứng "Hình 6.4", đã đổi thành tham chiếu tự động; lệnh bash dài bị từ chối nên phải ghi script ra tệp rồi chạy. Bộ so số nháp chỉ thấy "5.7", là số mục chứ không phải số liệu; các tham chiếu "mục X.Y" kiểm bằng tay. Kết quả kiểm: `check_midterm_docx` 30/30, viết tắt 0 lỗi, claim 0 lỗi, ruff sạch, pytest 1385 pass.

### 2026-12-20 — Báo cáo version 2 theo góp ý của thầy

Người dùng duyệt kế hoạch bốn điểm cùng bổ sung: tên 4.5 tiếng Việt kèm (LBR), sơ đồ mở rộng từ hình cũ, khâu G không thêm mô hình ngôn ngữ, giải thích vì sao chọn Frame-MobileNet. Mọi mô tả đối chiếu mã (mẫu câu trả lời và ngôn ngữ ở `answer.py`, lời nhắc bộ hiểu câu hỏi, từ cấm tiếng Việt, ngưỡng rào đón trong `serving_caption.yaml`) và tệp đo (vòng chọn `s13_ranking_annotated`, `oof_selection_20261009/20261014`, `oof_selection_20261109_LBR`). Phần Frame-MobileNet viết đúng mức: đứng đầu theo luật ghi trước ở cả hai vòng, nhưng chênh vòng 1 (+0,0029) nhỏ hơn độ lệch chuẩn và BEATs đóng băng có micro kiểm tra cao hơn. Tự bắt khi xem PDF: bảng 4.1 bị đẩy sang trang sau để lại nửa trang trắng, bảng hệ thống bị xích vào hình chuỗi phép tính (dùng `@@SPLITTABLE@@`, dời hình); công thức đặc trưng ngắt dòng xấu (tách đôi). Bộ kiểm viết tắt bắt MP3, TF256, BGE-M3, JSON chưa định nghĩa. Gate: ruff sạch, pytest 1385 pass, `check_midterm_docx` 30/30, claim 0 lỗi, viết tắt 0.

### 2026-12-15 (đêm) — Phần đóng góp trong slide v5

Người dùng: thể hiện trên slide cái nhóm đóng góp, cái dùng lại, cái phát hiện và phát triển thêm, rồi nhấn phần thật sự của nhóm. Thêm phần 8 (ba slide đóng góp, kết luận chuyển xuống 8.4) và nhãn mức đóng góp trên slide cũ. Trước khi dựng lại, so chữ pptx đang có với bản ở HEAD: người dùng đã tự thêm "TS. Nguyễn Minh Hạnh" vào bìa, nên đưa vào mã (bìa và slide cảm ơn) để không mất. Mức gán theo bảng sáu đóng góp Chương 1; đổi tên mức "phát hiện" thành "nhóm tìm ra" vì trùng chữ với "phát hiện sự kiện"; slide 3.3 mang cả nhãn dùng lại và phát triển thêm cho khớp sơ đồ 8.1. Xem 26 slide trên PDF xuất bằng PowerPoint: sửa hàng bảng 8.2 cao không đều và hai ô chữ sát mép trong sơ đồ. Gỡ hai tệp kịch bản `_moi` (bản tạm lúc tệp chính bị khóa). Gate: ruff sạch, pytest 1378 pass.

### 2026-12-15 (khuya, tiếp 2) — Chuẩn bị hỏi đáp theo ý thầy

Người dùng gửi ghi chép ý thầy: xác định đóng góp mới / cải biên / tham khảo, so sánh với tài liệu người khác (vì sao chọn cái này), phân công, hạn chế và khó khăn, câu hỏi hỏi lại. Viết `report/slide/chuan_bi_hoi_dap_hoi_dong.{md,docx,pdf}` (9 trang): câu trả lời mẫu theo giọng nói và bảng tra, chỉ dùng số và nhận định đã có trong bản gọn v2, ADR và nhật ký (đóng góp giữ đúng mức "áp dụng và mở rộng" như Chương 1 và 7, phân công đúng Phụ lục D). Bộ slide v5 chưa có slide đóng góp hay phân công.

### 2026-12-15 (khuya, tiếp) — Nền và khung cho slide v5

Người dùng: nền trắng quá trống, cần nền, bố cục và hình khối. Thêm nền nhạt, khung trắng chứa nội dung và họa tiết góc theo bìa IUH; vạch tiến độ dời sang trái để không đè họa tiết. Xem 23 slide trên PDF: không đè chữ. Gate: ruff sạch, pytest 1378 pass, kiểm tài liệu 0 lỗi.

### 2026-12-15 (khuya) — Kịch bản v5 tự nhiên, bản Word, slide v5 bớt trống

Người dùng yêu cầu kịch bản giọng tự nhiên, xưng thầy/nhóm/em, chuyển Word, rồi sửa tiếp bố cục slide 1, 2 và các slide còn lại vì vẫn đơn giản quá. Viết lại lời đọc từng slide, giữ nguyên số (check_sync 0 lệch). Xem 23 slide trên PDF: sửa slide 1.2 tràn xuống chân trang (giảm cỡ chữ), tiêu đề biểu đồ z12 bị cụt "0,70" khi đổi sang Arial (lưu với bbox tight). Gate: ruff sạch, pytest 1378 pass, kiểm tài liệu 0 lỗi.

### 2026-12-15 (tối) — Bố cục bộ slide v5

Người dùng: nội dung ổn, sửa bố cục cho đơn giản, trọng tâm, chuyên nghiệp. Lập kế hoạch năm điểm (lưới cố định canh giữa dọc, một phông, luật màu số, chú thích thống nhất, slide chữ canh giữa) rồi làm. Xem 23 slide trên PDF xuất bằng PowerPoint; sửa tên "Frame-MobileNet" bị ngắt ở gạch nối (slide 3.2). Gate: ruff sạch, pytest 1378 pass, kiểm tài liệu 0 lỗi.

### 2026-12-15 (tiếp) — Bộ slide hội đồng v5 kiểu đơn giản

Người dùng yêu cầu làm lại theo bảy phần, "đừng AI quá": hình đơn giản, từ khóa, ít chữ, bố cục đơn giản. Viết khối trình bày mới thay vì sửa khối `mid` (không thẻ, không chip, không viền màu). `check_sync`, `check_numbers`, `check_style` đều 0 lỗi; `check_numbers` bắt "438 / 137" bị đọc thành phân số không có trong bản gọn (đổi sang dấu chấm giữa). Xem 22 slide trên PDF xuất bằng PowerPoint: sửa ba số lớn bị xuống dòng (slide 16–18) và nhãn đè đường cong trong hình y01. Khi dùng lại hình x04 thì xác nhận lỗi đã ghi từ 08/12 (vẽ lệch 0,9 s, nhãn 0,7 s) và sửa hình. Test mới kiểm bộ v5 khớp kịch bản và không slide nội dung nào quá 60 tiếng. Sau đó người dùng thấy tiêu đề dạng câu khẳng định "không ổn", yêu cầu tiêu đề đánh số bám đúng bảy phần: thêm slide Nội dung, tiêu đề 1.1–7.6, bỏ ô số phần; danh sách của người dùng có hai mục số 2 nên đánh liên tục 1–7. `check_sync` bỏ qua số mục đầu tiêu đề (5.2) khi tìm số cần đọc.

### 2026-12-15 — Bộ slide hội đồng v4 rút gọn

Người dùng chỉ có 15–20 phút, yêu cầu tóm tắt bộ v3 (35 slide, ghi chú khoảng 6.000 tiếng ≈ 35 phút) rồi làm bản mới chỉ giữ trọng tâm; phương án 20 slide bị yêu cầu rút thêm, duyệt bản 16 slide. Tái dùng hàm slide v3 nên không có số mới; `check_sync`, `check_numbers`, `check_style` đều 0 lỗi. Thử ngược `check_sync`: xóa một số khỏi lời đọc thì bị báo thiếu, sửa 0,4641 thành 0,4642 thì bị báo số không có trong bản gọn. Xem 16 slide trên PDF xuất bằng PowerPoint: không tràn chữ. Khi đọc lại ghi chú v3 để viết lời mới, phát hiện câu sai về LBR ứng dụng (đã sửa ở GVHD v4 ngày 06/12 nhưng còn trong bộ hội đồng v3); kịch bản v4 viết đúng, bộ v3 chưa sửa.

### 2026-12-09 — Kiểm demo sau dọn repo, README hoàn thiện, tag v1.0

Người dùng yêu cầu chạy lại demo để xem đợt dọn có ảnh hưởng không, rồi viết lại README và push bản hoàn thiện. Docker Desktop đang tắt nên bật lại; `demo_up.ps1` thoát mã 4 sau khi đã in "Demo sẵn sàng" (chưa rõ nguồn, dịch vụ vẫn chạy). Câu "máy bay trước còi xe" ra 0 bằng chứng là đúng vì tiếng máy bay phủ 0,4–136,6 s. Số trong README đối chiếu tệp kết quả; một link ADR-0049 sai tên bị `check_doc_links` bắt. pytest 1375 pass, ruff sạch.

### 2026-12-08 (tối) — Dọn repo trước buổi bảo vệ

Người dùng yêu cầu rút gọn repo; lập kế hoạch ba mức, người dùng chọn xóa nhẹ. Đặt tag `truoc-don-dep` và push trước khi xóa. Đối chiếu slide hội đồng v3 với v2 bằng `check_numbers` thì thấy 8 số chỉ có ở bản gọn, nên giữ bản gọn. Script đổi link chết thành chữ ban đầu không giải mã `%20`, đổi nhầm 3 link tới tệp còn tồn tại (CLAUDE, PLAN); đã đảo lại. Gỡ junction `.venv` trong worktree bằng `os.rmdir` trước khi xóa worktree. Gate: pytest 1375 pass, ruff sạch, `check_doc_links` 0 lỗi (thêm README), `check_doc_commands`, `check_doc_claims` 0 lỗi, `check_midterm_docx` 30/30 trên v2, `check_numbers` slide v3 0 số lạ, dựng thử slide v3 chạy được.

### 2026-12-08 (tiếp) — ERD chân quạ và nhật ký làm việc cho bản v2

Người dùng muốn Hình 5.5 chuẩn như sách giáo khoa và nhờ tự điền nhật ký. Bộ vẽ SVG mới đọc thẳng migration; lần dựng đầu bộ kiểm bố cục bắt chữ "PK, FK" đè tên cột và tên cột dài tràn ô, đã nới cột khóa và bề rộng bảng. Bảng nhật ký dài hơn nên bị đẩy sang trang sau và cột ngày bị ngắt số; sửa bằng `@@SPLITTABLE@@` và ngày dạng ngày/tháng. Kiểm 30/30, claim 0 lỗi, pytest 1376 pass. Không train, không mở test.

### 2026-12-08 — Bản gọn v2: viết gọn, hình mới, kiểm chi tiết

Người dùng duyệt kế hoạch bảy yêu cầu. Rút gọn theo từng chương rồi đo trang sau mỗi lượt dựng; chỗ dư chủ yếu do hình lớn rơi xuống trang sau và các trang cuối chương chỉ còn vài dòng, nên sửa có chủ đích ở đó. Tự bắt: trang chỉ có tiêu đề bảng ở phụ lục (bảng ≤ 24 hàng bị giữ liền một khối), trang trắng sau mục lục (mục lục vừa khít trang), làm tròn 0,297 sai ở Tóm tắt; `report_workload --help` vô tình chạy đo trên cây bẩn (đã đo lại trên worktree sạch, junction tới dữ liệu được gỡ trước khi xóa worktree). Kiểm chéo độc lập (một tác tử): không số sai, 15 chỗ diễn đạt (ví dụ "nhánh C đi tiếp từ nhánh B", độ nhạy dung sai đo trên tập kiểm tra chứ không phải phát triển, độ phủ của hệ mốc chưa đo) — đã sửa và ghi vào nhật ký kiểm tra. check_midterm_docx 30/30, check_doc_claims 0 lỗi, viết tắt 0, 29/29 tài liệu được trích, pytest 1370 pass. Không train, không mở test.

### 2026-12-06 (tiếp) — Ghi chú học trong kịch bản v4

Người dùng: kịch bản vẫn khó hiểu vì thiếu bối cảnh trước sau và lý do; muốn ghi chú để học. Viết phần tổng quan và 20 khung "Để hiểu" từ bản gọn và ADR, đối chiếu từng ý trước khi viết. Tự bắt: lời đọc slide 2 và 9 nói hai cấu hình LBR chỉ khác ngưỡng, sai so với ADR-0045 §11 (bộ chấm lại của LBR ứng dụng học nhãn giao nhau) — đã sửa; kiểm thêm rằng LBR xét lại hộp có điểm từ 0,5 trong khi hệ cơ sở giữ từ 0,9, nên câu "bộ chấm lại xét lại cả hộp hệ cơ sở đã bỏ" đúng. Pandoc không gán kiểu riêng cho mục danh sách trong khối, nên `script_docx` tô tiếp các mục danh sách ngay sau đoạn "Để hiểu" (có test). check_sync, check_numbers, check_style đều 0. Không train, không mở test.

### 2026-12-06 — Bộ GVHD v4 và kịch bản đọc đồng bộ, viết dễ hiểu

Người dùng: slide và kịch bản v3 khó hiểu, thuật ngữ Việt–Anh lẫn lộn; muốn viết đơn giản, đồng bộ hai tệp, kèm giải nghĩa khái niệm để trả lời khi thầy hỏi. Làm tệp mới, giữ v3. Mọi số trong kịch bản đối chiếu với bản gọn; bộ kiểm bắt một số tự đếm ("3.600 tiếng") không có trong báo cáo, đã bỏ. Bài test của `check_sync` bắt hai chỗ bộ kiểm đếm sót số (khoảng "29–57%", "592 / 3.294" bị đọc thành ngày) và chỗ dòng "Chỉ vào" được tính là đã đọc; đã sửa trước khi dùng. Xem ảnh xuất bằng PowerPoint: sửa tiêu đề mốc thời gian xuống dòng (slide 5), nhãn "Chưng cất tri thức (knowledge distillation)" tràn (slide 7), cột cuối tràn khung (slide 20). Thời lượng ghi theo số đếm: khoảng 21 phút ở 170 tiếng mỗi phút như v3. Không train, không mở test.

### 2026-12-05 (tối) — Kịch bản đọc cho bộ GVHD v3

Người dùng cần kịch bản để đọc khi chia sẻ màn hình: `report/slide/kich_ban_doc_tien_do_v3.md` (viết tay, khác tệp ghi chú sinh tự động `kich_ban_tien_do_v3.md`). Mỗi slide có lời nói, dòng chỉ chỗ trên màn hình, đoạn có thể bỏ; cuối tệp có sáu câu hỏi có thể gặp. Đối chiếu 120 số với DOCX bản gọn bằng luật của `check_numbers`: 0 số lạ. Đếm tiếng cho thấy bản đọc đủ khoảng 24 phút, nên thời lượng ghi theo số đếm chứ không theo con số 15 phút của ghi chú cũ. Sửa một câu tả giao diện cho khớp báo cáo (mỗi lớp một làn, màu theo năm họ lớp).

### 2026-12-05 — Bộ slide v3 kiểu trung gian

Người dùng: bộ GVHD v2 "ít chữ mà chữ to quá", bộ hội đồng v1 quá nhiều chữ; duyệt kế hoạch làm v3 cho cả hai, cho tự dựng hình minh họa và chạy qua đêm. Luật 75 tiếng mỗi slide ban đầu làm nhiều slide vượt (6 slide bộ GVHD, 20 lỗi ở bộ hội đồng), phần lớn chỉ dư vài tiếng; nâng lên 90 kèm lý do đo được, rồi rút chữ tới 0 vi phạm. Một lần rút gọn không giảm số tiếng ("v1, v2: chấm trên…"), đã sửa lại. Tự bắt khi xem ảnh xuất bằng PowerPoint: vạch 0,9205 cắt chữ "nghe lại" (slide 9), nhãn thẻ tràn khung, hình chuỗi phép tính quá nhỏ khi đặt ngang (đổi thành hình trái, thẻ phải), chip LBR xuống dòng, cột bảng phụ lục ngắt tên lớp; ước lượng bề rộng chữ 0,49 em làm chữ đè dòng ở cột hẹp nên giữ 0,52. Không train, không mở test.

### 2026-12-04 (tiếp) — Làm lại bộ GVHD kiểu tối giản

Người dùng: "nhiều chữ quá, kiểu AI", muốn từ khóa to, hình minh họa và hình số liệu, nền đỡ chói; duyệt kế hoạch 14 slide, ghi tệp `_v2` vì tệp cũ đang mở trong PowerPoint. Biểu đồ vẽ bằng biểu đồ PowerPoint từ số trong bản gọn (bộ kiểm số đọc cả nhãn biểu đồ: 0 số lạ). Tự bắt khi xem ảnh xuất bằng PowerPoint: nhãn số bị ngắt "0,4 / 15" ở cột hẹp dù đã tắt word wrap (sửa bằng kích thước nhãn `c15:layout`), nhãn số chạm tiêu đề biểu đồ (chừa khoảng trên cột), nhãn "7 hướng…" đè vạch 0, hai thẻ bị xuống dòng. Test phong cách được thử ngược trên bộ cũ: bắt được. Không train, không mở test.

### 2026-12-04 — Hai bộ slide: báo cáo tiến độ cho GVHD và bảo vệ trước hội đồng

Người dùng duyệt kế hoạch, nâng bộ bảo vệ lên 30–35 slide, yêu cầu ghi tệp mới, khung đơn giản nhưng dày thông tin và nhiều hình, rồi cho chạy tự động. Thêm bộ kiểm số so với DOCX; nó bắt ba số diễn giải lại không có trong báo cáo (p làm tròn 0,23/0,70, "26 đến 40%", ví dụ lệch 0,7 s), đã đổi sang số đúng của báo cáo. Render bằng PowerPoint và xem từng slide; sửa chữ tràn trong ô số liệu và bảng chồng lên chú thích. Không train, không mở test.

### 2026-12-03 (tối) — Vẽ lại hai hình theo kiểu bài báo và chèn vào bản gọn

Người dùng duyệt bản nháp chuỗi phép tính kiểu mới, yêu cầu sửa Hình 1.1 cho bớt "mùi AI", rồi chèn cả hai vào bản gọn và tự viết lời dẫn khớp chương. Tự bắt: bộ kiểm mũi tên ban đầu chặn nhầm hàng có hộp sát nhau dù mũi tên đủ dài (đổi sang đo chính mũi tên); lệnh dựng chèn `--pdf` giữa `--png` và đường dẫn; chú thích Hình 1.1 xuất hiện hai lần (thân bài và danh mục hình) nên chuỗi tìm phải kèm thẻ `w:t`; ảnh Hình 1.1 thật là `image2.png`, kiểm không dùng chung; một tiến trình Word chạy ngầm còn sót làm lần cập nhật field thứ hai lỗi COM, đóng tiến trình đó rồi chạy lại. Không train, không mở test, không số mới.

### 2026-12-03 — Hình tổng quan hệ thống (Hình 1.1) và bản HTML tương tác

Người dùng yêu cầu lên kế hoạch và gợi ý cho một sơ đồ kiến trúc lớn, chi tiết, có logo và tương tác; duyệt cả bốn khuyến nghị và thêm bản HTML. Tự bắt khi xem ảnh: khung Compose nền trắng vẽ đè lên ô Dịch vụ API (bộ kiểm lúc đó chưa có phép "hình che chữ", đã thêm và thử bằng SVG sai cố ý: bắt đủ 5 lỗi); nhãn mũi tên chạm ô số; số và đơn vị bị tách dòng (dùng khoảng trắng không ngắt); mã nguồn bị chèn ký tự khoảng trắng không ngắt và ký tự backspace thật do thoát chuỗi khi vá tệp (đã thay bằng escape). Word đổi tên ảnh nhúng khi lưu, script thay ảnh tìm theo quan hệ chứ không theo tên. Không train, không mở test, không đổi số liệu.

### 2026-12-02 — Thiết kế lại giao diện demo và cập nhật ảnh bản gọn

Người dùng yêu cầu nghiên cứu, lập kế hoạch rồi thiết kế lại giao diện (cũ, khó nhìn) và đưa ảnh mới vào bản gọn. Bốn hướng nghiên cứu (kiểm kê giao diện, mẫu dòng thời gian âm thanh, mẫu trích dẫn RAG, hệ thiết kế) → báo cáo; người dùng chọn cả bốn phương án khuyến nghị. Tự bắt khi xem ảnh: lớp phủ vạch phát là grid item chiếm mọi hàng nên đẩy các làn xuống hàng ngầm (đổi sang định vị tuyệt đối); vùng cắt ảnh tính theo khung nhìn thay vì trang; `docker compose up` chạy tay làm mất cấu hình LBR V3 (ảnh ghi "SED B0 · Hệ thống chính thức") — dựng lại bằng `demo_up.ps1`; ảnh tổng quan đầu dùng bản ghi có mô tả kiểu cũ, lệch câu báo cáo — đổi bản ghi; `AddPicture` của Word chèn cạnh chứ không thay ảnh — khôi phục DOCX từ bản sao lưu và chạy lại có xóa ảnh cũ. axe bắt lỗi nhãn không chứa chữ nhìn thấy (WCAG 2.5.3). Không train, không mở test, không đổi số liệu.

### 2026-11-28 (chiều) — Bản gọn giai đoạn 4–6: biểu đồ Python, hình công nghệ có logo, rà chéo

Người dùng cho làm tiếp các giai đoạn còn lại. Vẽ 10 hình tầng A theo kiểu in và vẽ lại 4 hình cũ (chữ Anh, dấu chấm thập phân, nhãn đè nhau) thay vì chèn bản cũ; xem từng ảnh trước khi chèn. Tự bắt khi viết lời dẫn: câu "phần lớn câu hòa" sai với kho LBR ứng dụng (50 thắng, 42 hòa) và câu "các lần chạy thành phần đều sạch" sai với dòng tham chiếu SED v1 — đã sửa trước khi dựng. svgpath2mpl 1.0.0 không đọc được cờ cung viết liền của Docker và PyTorch; viết `normalise_path`, kiểm trùng đỉnh với bản gốc ở 11 biểu tượng còn lại. Script so số chỉ thấy hai số mới, cả hai từ artifact: −0,0290 có claim; 542 là số nguyên (bộ kiểm claim chỉ đọc số thập phân) nên đối chiếu tay với `lbr_psds_grid_20261110_annotated.json`. Không train, không mở test, không đo mới.

### 2026-11-28 — Hoàn thiện trình bày bản gọn, giai đoạn 1–3

Người dùng nêu 10 yêu cầu (viết đầy đủ thuật ngữ, danh mục, Việt hóa, tách 2.2, bảng 13 pt, màu sơ đồ theo cấp, tiêu đề bảng trắng, thêm biểu đồ, hình công nghệ có logo, rà chuyên gia); nghiên cứu 7 hướng rồi duyệt kế hoạch, làm giai đoạn 1–3 trước. Rà soát cho thấy lỗi lập luận nặng nhất: luận điểm lấy LBR chính làm ví dụ "có tác dụng" trong khi truy hồi và mô tả không tốt lên; đã viết lại quanh độ phủ sự kiện. Tự bắt: lệnh `sed` biến `\t` trong công thức thành dấu tab (từ đó sửa bằng tệp script); bảng 7 cột vỡ số ở 13 pt nên bỏ cột PSDS lưới tuyến tính khỏi Bảng 6.6; Abstract có chữ "first" bị bộ kiểm cấm. Trích dẫn `schmid2025effective` cho Frame-MobileNet là sai (bài đó không nhắc MobileNet). Không train, không mở test, không số mới (script so số chỉ thấy đổi dạng % → 0–1).

### 2026-11-27 — Bản khóa luận tinh gọn, sơ đồ sửa được trong Word

Người dùng yêu cầu rút gọn, viết dễ hiểu, thuật ngữ không bị bắt bẻ, sơ đồ vẽ bằng khối Word, rà tài liệu tham khảo, làm trên bản sao; chạy /deep-research (năm hướng) rồi /plan, duyệt và cho chạy tự động. Thêm cờ `--bibliography`, tầng hiển thị bảng (`display.py`), đổi nhãn hình (`figure_labels.py`), bộ vẽ sơ đồ DrawingML (canvas `wpc` nội dòng) cùng 7 sơ đồ đọc từ manifest, giới hạn tải lên, tệp kiểm kê và migration. Kiểm bằng Word 365: mở được, cập nhật field, xuất PDF. Tự bắt: Pandoc đọc "- (1)" thành danh sách lồng làm mất số (đã thoát ngoặc); bộ đánh dấu hàng nền xám chạy trước bước đổi tên (giữ regex theo tên gốc); nhãn dài đè khung trong hình SED (tách hai dòng); heredoc nuốt `\n` hai lần (sửa bằng Edit). Script nháp so số: văn bản bản gọn không có số nào ngoài bản chính và các bảng kết quả. Không train, không mở test, không đo mới.

### 2026-11-25 — Hoàn thiện báo cáo theo mẫu khoa và bổ sung phần hệ thống

Người dùng duyệt Bước 1–5 của kế hoạch rà soát, thêm yêu cầu về luồng dữ liệu, luồng hệ thống, công nghệ và hình minh họa hệ thống, rồi giao chạy tự động qua đêm. Mọi hình và bảng hệ thống sinh từ mã (manifest B0, migration SQL, decorator FastAPI, tệp phụ thuộc) và có test chống lệch. Tự bắt: hàm `keep_with_next` ghi ký tự điều khiển thay cho tham chiếu nhóm (heredoc nuốt dấu gạch ngược) làm Word không mở được DOCX; sửa và thêm test ký tự; mô tả gộp ở Ch.4 viết theo văn ADR cũ, lệch với câu kiểu thông báo trong mã, đã sửa theo `ml/captioning/grouped.py`; hình luồng dữ liệu ghi WAV/FLAC trong khi API nhận cả OGG/MP3, nay đọc hằng số từ `services/common/audio.py`. Không train, không mở test, không đo mới ngoài đếm lại khối lượng repo.

### 2026-11-24 (tối) — Cải thiện RAG và sinh mô tả (ADR-0049, ADR-0050)

Người dùng yêu cầu tìm hướng cải thiện RAG và mô tả (/deep-research, /plan), duyệt kế hoạch, cho đưa backfill lên test và làm cả Pha 4. Ba tác tử nghiên cứu (rà soát nội bộ, văn liệu RAG, văn liệu mô tả) → `reports/Cải thiện RAG và sinh mô tả.md`. Backfill ghi trước ở ADR-0049, kiểm HNSW không cắt kết quả lọc, validation rồi test một lần: nDCG@10 hơn vector_only +0.041…+0.097 và hơn hybrid +0.057…+0.160 ở bốn kho. Phân rã lỗi truy hồi (B0: 349/705 cặp liên quan bị loại vì SED). RQ2 ba tầng trên dev: so với nhãn gốc mọi nhánh bỏ sót 0.34–0.42 lớp ở f2/B0/V2. Độ nhạy bộ chấm: ~100% trong từ điển, 62% ngoài taxonomy. Mô tả gộp có rào đón (ADR-0050): V3 ngắn 400→119 ký tự (câu chữ kiểu thông báo), mệnh đề rào đón đúng 17/98 so với 202/228. Demo: API/UI backfill hai tầng, bộ sinh gộp. Tự bắt: một câu nói sai độ lệch giữa các nhánh ở V3; chỉ số ảo giác theo số lần nhắc bị loãng nên thêm chỉ số theo lớp trước khi commit measurement; θ chép tay sai, thêm test so YAML với measurement; một lượt test phân rã lỗi chạy khi tree bẩn, chạy lại trùng hoàn toàn. Không train, không mở test ngoài hai lượt đọc danh sách đã lưu (đã ghi sổ test).

### 2026-11-24 — Tăng tính nghiên cứu của báo cáo: 12 hình phân tích, sổ đăng ký run

Người dùng yêu cầu báo cáo mang đậm tính nghiên cứu (số liệu, biểu đồ, log, theo dõi), giới hạn 150 trang, bỏ qua câu hỏi GVHD, để trống nhật ký tuần 5–7 và 9. `scripts.build_research_figures` sinh r01–r12 từ artifact đã đóng băng (dữ liệu, độ dài sự kiện, nhật ký huấn luyện 5 fold B0, hành trình SED, lỗi OOF của B0, lệch onset theo lớp, F1 theo lớp, dev so với test, RQ1 theo seed, RQ2 theo cách sinh, RQ3 theo truy vấn, dòng thời gian run); `scripts.report_run_registry` lập sổ 218 run. Mọi con số trong đoạn diễn giải được kiểm lại bằng dữ liệu, bắt và sửa 6 lỗi diễn đạt trước khi commit, trong đó một câu sai có từ trước ở Chương 4 ("hơn nửa số bỏ sót có p ≥ 0,9" thực là 53% của nhóm không có hộp cùng lớp) và câu "run bẩn không dùng cho số chính" (mốc v1 có manifest bẩn, đã dựng lại sạch trùng byte). Báo cáo chính thức 104 trang, `check_midterm_docx` 25/25. Không train, không mở test.

### 2026-11-23 (tối) — Thực hiện giai đoạn F: Phase 1–4 phần agent

Người dùng duyệt và yêu cầu bắt đầu từ Phase 1; thêm giữ so sánh phân loại với FA2025 (làm thành bảng lịch sử theo phiên bản dữ liệu, đọc trực tiếp PDF FA2025 và README dự án trên DataSEC v4). Viết lại Chương 1, 2, 4–7 (RQ3, RQ2, LBR, định cỡ, QCVN 26:2025, khối lượng), bốn script đo mới (`report_rq3_modes`, `report_lbr_context`, `report_calibration`, `report_workload`), `report_latency` (độ trễ demo trên CPU), badge giao diện đọc từ `/models/status`, chụp lại ảnh. Thư mục `gold` của dự án cũ được dò: AudioSet Strong 10 giây, hệ lớp an ninh, có nguy cơ nhiễm tiền huấn luyện nên không dùng làm field test; chờ clip điện thoại. Không train, không chạm test, push tới `f01fda3`.

### 2026-11-23 — Rà soát độc lập trước nộp; lập kế hoạch giai đoạn F

Người dùng yêu cầu kiểm tra tổng quát (sợ "làm ít", "không thực tế"). Chạy năm hướng nghiên cứu song song, lưu ghi chú
ở `research_notes/Đánh giá khóa luận audio RAG/` và báo cáo tổng hợp ở `reports/`. Kiểm hạ tầng dựng báo cáo:
`@@REVIEWPAGE@@` đã có ở `00_phan_dau.md:43`, badge `StatusBar.tsx` ghi cứng "SED f2/v2". Móc thực tiễn chính:
QCVN 26:2025/BNNMT (thay QCVN 26:2010, hiệu lực 14/11/2025). Người dùng duyệt kế hoạch và việc mở lại bản đóng băng;
ghi vào PLAN "Giai đoạn F". Chưa sửa báo cáo, chưa chạy đo nào, không train, không chạm test.

### 2026-11-11 (khuya) — R5/R6: báo cáo cuối, slide bảo vệ, ảnh demo LBR V3

Chạy tự động trong lúc người dùng vắng, commit và push dưới danh `paterdubs` theo yêu cầu. Viết lại Chương 4–7 (B0, LBR, PSDS, RQ2/RQ3 bốn hệ SED, kết luận), cập nhật Chương 1–2 theo R4; bảng và hình sinh từ `final_numbers`, sổ test, freeze. Slide 19+3 trang có ghi chú người nói. Docker Desktop và llama.cpp được bật để chụp lại ảnh demo, rồi tắt bằng `demo_down.ps1`. Tuần 5–7 của nhật ký làm việc chưa có ghi chép trong nhật ký dự án nên để người dùng bổ sung.

### 2026-11-11 (tối) — R4: tra văn liệu cho ba claim khoảng trống

Người dùng giao chạy tự động ba tiếng (commit và push dưới danh `paterdubs`). Ba truy vấn WebSearch mở rộng, tải và đọc sáu bài arXiv (LA-RAG, TAC, ECHO, Weck & Serra, Xie, Wijngaard), Crossref cho DOI/vol. LA-RAG làm đổi trạng thái C4 và claim chuỗi: không còn viết "lần đầu". Phạm vi tra có giới hạn, ghi ở RELATED_WORK §2.4 và §9.

### 2026-11-11 — Hoàn thiện: đồng bộ tài liệu, caption LLM trên B0/LBR, chẩn đoán PSDS

Người dùng duyệt ADR-0048. Phát hiện và sửa số PSDS của B0 trích nhầm số ensemble C ở bảy chỗ (0.3489 / 0.6987 → 0.3131 / 0.7310);
thêm `check_doc_claims` (87 claim), `check_doc_commands`, `check_doc_links`. PLAN, SYSTEM, REPRODUCE viết lại theo B0/LBR. Hàng đợi
caption LLM 18 file chạy đêm: một lần llama-server CUDA out of memory (chạy lại đúng file), lỗi provenance dirty=true của lần
chấm đầu bị bắt và chấm lại. Chẩn đoán PSDS gặp MemoryError ở cSEBB của f2 → quy tắc 50,000 event ghi trước khi chạy. Kết quả ở
PAPER_NOTES S67–S68, ADR-0048 "Kết quả". Không push.

### 2026-11-10 (chiều) — Test LBR, RQ2/RQ3 trên event LBR, PSDS đo lại, sổ test và freeze

Người dùng duyệt lượt mở test thứ ba cho W5/W6 và đo lại PSDS với lưới ghi trước. Lượt validation V3 dừng
ở timeline vì 14/945 event vượt cuối recording → kẹp ở nơi tiêu thụ (`513e1f0`, ADR-0047 §5), không đổi
số event-F1. Chẩn đoán PSDS chỉ trên dev OOF: `T_GRID` cũ cắt ~55% box của V2 (điểm rescorer rất lệch).
Lưới `geomspace(1e-5, 0.99, 48)` ghi trước (`a5678f8`), đo một lần: V2 0.2146/0.2960 → 0.3512/0.6116,
V3 0.3354/0.6158 → 0.3369/0.6167; PSDS-2 của V2 vẫn dưới B0 0.7310 (lưới tuyến tính; bản đầu ghi
nhầm 0.6987 của ensemble C v1, sửa theo ADR-0048 §4). Sổ test và freeze mở rộng cho LBR
(`f24c59a`, `604ebfb`). Ghi PAPER_NOTES S65/S66/C6/R4/R5, ADR-0045 §12, ADR-0047 kết quả, STATUS. Người
dùng đổi quy định: agent được commit dưới danh `paterdubs`, không Co-Authored-By; không push.

### 2026-11-10 — Ghi trước V3 và gộp vào lượt mở test

Người dùng duyệt gợi ý: ghi V3 (rescorer nhãn giao nhau) thành cấu hình ứng dụng trước khi mở test, xfail strict cho manifest cũ thiếu `environment`. Thêm `matches_intersection`, biến thể v3, `scripts/fit_lbr_application.py`, `evaluate_run --extra-lbr`; chạy thử lệnh test trên dev (in-sample, đã dọn). Bản xem trước V3 trùng số thăm dò; ngưỡng ở mép lưới, ghi nguyên văn. Gate 1114 pass. Không commit, không mở test.

### 2026-11-09/10 — Triển khai LBR theo kế hoạch đã duyệt; tầng C chọn V2

Người dùng duyệt kế hoạch (LBR + thước ứng dụng + tập 19 lớp Việt Nam, sàn precision 0.6, demo ưu tiên phát
hiện). Ghi trước ADR-0045/0046, viết code test trước. Đột biến cho thấy bản đầu của test chống rò nhãn vô hiệu
— đã sửa. Phát hiện `psds_eval` bỏ lớp 0 TP khỏi macro. Lượt tầng C đầu dừng trước khi có số vì event cùng lớp
chồng nhau → gộp box (ADR-0045 §3). Lượt sạch: V2 chọn (S64). Commit tới `71b5a55`; từ đó người dùng commit tay.
Không mở test, không push.

### 2026-11-09 — Rà soát lịch sử kết quả, chẩn đoán lỗi OOF, thăm dò LBR, tra văn liệu

Người dùng bất lực vì các cải thiện bổ sung không ăn, yêu cầu rà lịch sử và tìm hướng cải thiện rõ rệt. Phân rã 2702 FN
của B0 trên OOF (script nháp): 55% không có box cùng lớp, nhưng hơn nửa số đó posterior ≥ 0.9; 32% lệch biên 1-1, onset
dự đoán sớm (lớp dài −1…−1.5 s). λ theo lớp, dịch onset toàn cục không đủ. Bộ tinh chỉnh biên + chấm lại box học
trên OOF nâng micro 0.2342 → 0.3408 (cross-fit lồng nhau), giữ được khi chuyển sang posterior ensemble 3 seed (0.3484).
Tra văn liệu: chưa ai báo SED trên DataSED; nhóm tác giả chỉ có bài phân loại CLAP. Ghi PAPER_NOTES §5, RELATED_WORK
§2.3/§10. Không train, không mở test, không push.

### 2026-11-08 (chiều) — Giai đoạn P: P1–P4 đều âm tính, giữ B0

Ba hàng đợi scratchpad chạy nối nhau. P1 (tầng C) và P2, P3 (tầng S) không đạt. P3 dừng hai lần ở
epoch 5: chẩn đoán đầu (BatchNorm nhiễm NaN khi train) sai; phát lại tất định cho thấy một batch
validation tràn fp16 ở `encoder.features.16.0` → `amp_forward` tính lại fp32 (batch hữu hạn trùng
bit, artifact cũ không đổi). P4 bị guard recipe chặn (sửa `9785ed8`), rồi qua tầng S 0.2402 nhưng
đảo chiều ở tầng C (S63) — lần thứ tư sau S56. `report_oof` trùng tên báo cáo cùng ngày → `--tag`.
Gate 860 pass, 9 skip. Không mở test, không push.

### 2026-11-08 — Hoàn tất hệ thống trên B0: O6, S8-lite; mở giai đoạn P

Người dùng xác nhận hạn 28/11 và giao hai luồng: hoàn tất hệ thống, và tiếp tục tăng khả năng
phát hiện. O6: `ServedSed` đọc `config.serving` (hop/gộp), `build_served_system`, mặc định B0
(ADR-0042). S8-lite (ADR-0044): `filter_predictions` cắt OOF B0 theo split để dev không in-sample;
`score_template_e2e` chấm template không cần LLM; W6 4 cấu hình validation rồi test một lần. RQ3
test giảm so f2 — báo nguyên văn (S59). Sửa `freeze_artifacts` đòi nhầm best.pt của run nhãn giả;
`report_demo_e2e --label`. ADR-0043 ghi trước P1–P4; P1 chạy nền. Không push.

### 2026-10-08 (chiều–tối) — Giai đoạn O: tầng S cho O-A/O-B, code O-C, merge hai lượt Codex

Người dùng giao vai: Claude làm phần chính (kế hoạch, train, code cải thiện), Codex làm phần phụ
song song (prompt do Claude soạn). Merge hai lượt Codex (`bdfa1b9`, `abd171e`; XO-1..XO-10,
XO-12). Khóa đuôi dòng cho `ml/configs/**` sau khi autocrlf đổi hash taxonomy trong worktree.

- **O-A** (`dump_predictions --hop-seconds --weighting`, gộp tam giác): bốn biến thể CV dev
  annotated. Sửa hai lỗi OOM của selector với artifact hop 2.5 s (`_is_binary` thay `np.isin`;
  sigmoid theo cửa sổ, kết quả trùng bit). Kết quả S49.
- **O-B** (`--train-fixes`): trung tính, S50. Chạy thêm CV annotated cho seed T2b gốc để so cùng
  thước.
- **Tầng C**: Codex phát hiện prior duration của selector lấy từ train gốc, rò nhãn fold held-out
  trên artifact OOF → sửa `e428e2b` (prior theo fold). Kiểm tay `apply_cv_fold` + `train_tables`
  cho 5 fold trước khi xếp hàng train.
- **O-C** (`bfbab8c`): `FrameMnSED` thêm GRU tùy chọn, nạp strict 308 + 16 tensor từ
  EfficientSED, từ chối checkpoint/model lệch GRU; recipe `oc_gru` chỉ khác `t2b` ở GRU.
- Gate cuối: ruff sạch, pytest 835 pass / 4 skip. Không mở test, không push. Người dùng ngủ:
  hàng đợi qua đêm tự chạy B0 OOF và O-C OOF có điều kiện (luật tầng S ghi trong ADR-0041 §2).

### 2026-10-08 — Kiểm tra RQ1 và lập kế hoạch giai đoạn O (ADR-0041, Proposed)

Người dùng hỏi vì sao RQ1 không cải thiện như lý thuyết, rồi yêu cầu lập kế hoạch tối ưu SED.
Phân tích `history.json` của 6 run v2 và phân rã trên dev (script nháp): DataSEC tăng tốc hội tụ
và nhận dạng, không cải thiện định vị. Rà dữ liệu và hồ sơ lỗi f2 (chỉ đọc evaluation đã lưu,
không chạy lại test). Phát hiện: recording thiếu GT vẫn vào train với target 0
(`ml/datasets/features.py`); cặp gán đôi ở train; suy luận không chồng lấn. Tra văn liệu mới
(RealDESED, boundary-aware SPL 2026, EfficientSED, CP-JKU DCASE 2024) và phát hiện DataSEC v4.
Viết ADR-0041, khối "Giai đoạn O" trong PLAN, RELATED_WORK §2.3 + §10. Không train, không chạm
test, không sửa dữ liệu; chưa commit vì tree đang có thay đổi chưa commit từ phiên trước.

Người dùng duyệt toàn bộ ADR-0041 (→ Accepted) và cho dọn ổ trước giai đoạn O:
- Xóa `best.pt` của 15 run phụ: 3 run v1 dirty, 3 run A4, 3 run ablation v2, 6 classifier pilot.
  Trước đó kiểm rằng không run nào nằm trong freeze, là member ensemble hay được Compose dùng.
  Đã ghi SHA-256 vào `docs/measurements/checkpoint_cleanup_20261008.json`; predictions/manifest/
  evaluation giữ nguyên. Hai pilot classifier trùng hash với D1; checkpoint D1 `121808Z` vẫn còn,
  hash khớp `5ab56f3e…`.
- Purge pip/npm/uv cache.
- Kết quả: ổ D 14.3 → 27.2 GB trống, ổ C 30.1 → 44.9 GB trống. pytest 750 pass, 4 skip.
- Không đụng: Docker vhdx (chứa DB demo), cache faster-whisper (không thuộc dự án), `last.pt`
  và các run pilot không được tham chiếu (người dùng không chọn).

### 2026-10-04 — Dựng lại slide báo cáo giữa kỳ (L3)

Người dùng: slide cũ dày chữ, nhiều thuật ngữ, kịch bản không rõ, thiếu bảng kết quả của REPORT.docx.
Viết bộ dựng `scripts.build_midterm_slides` (+ `scripts/midterm_slides/`): mở template IUH, giữ bìa,
nền sáng cho nội dung; 29 slide chính + 7 phụ lục; mỗi kịch bản một khung 4 ô (hỏi · làm · so · đo);
mỗi slide kết quả = bảng thật từ cùng tệp bảng của DOCX (in đậm tốt nhất, nền xám đang dùng) + ô
"Đọc kết quả" / "Không có nghĩa là"; ghi chú người nói ở mọi slide chính; kịch bản lời nói sinh ra
`report/slide/kich_ban_slide_giua_ky.md`. Ví dụ thật S-0009 và câu hỏi demo; TP/FP/FN của f2 tính từ
`evaluation_cv_annotated.json` đã khóa. Sửa notes master thiếu placeholder và content type `image/jpg`
của template. Kiểm: render bằng PowerPoint COM, validate.py đạt, đối chiếu số với REPORT.docx; ruff
sạch; pytest 750 pass / 4 skip. Bản cũ sao lưu ở scratchpad. Không train, không chạy test, không push.

### 2026-10-03 — Biên tập báo cáo giữa kỳ L3 (viết lại, rút gọn, tô đậm bảng)

Người dùng yêu cầu điền thông tin, viết lại bảy chương cho dễ hiểu, giảm 85 → khoảng 60 trang, viết
lời cảm ơn, rút gọn kết quả và tô đậm/tô nền. Viết lại từng chương (19.900 → 15.100 từ), bỏ bảng/hình
trùng ý (31 → 21 bảng, 7 → 4 hình), thêm tuỳ chọn `keep/cols/best/group/used` cho `@@INCLUDE@@`
(chỉ đổi trình bày, thêm 3 test). Lỗi tự gây và đã sửa: `sed` làm mất vài cụm "f2" ở Chương 6
(khôi phục, rà lại bằng so tập số cũ/mới); bìa EN tràn trang; lỡ chạy `ruff format scripts` làm đổi
72 tệp không liên quan (đã `git checkout`). Kết quả: 63 trang, `check_midterm_docx` đạt, ruff sạch,
pytest 747 pass/4 skip. Không train, không chạy đánh giá test, không push.

### 2026-10-03 — Kiểm tra và sửa lỗi bộ lọc rỗng trong demo (W7 7.3)

Tái hiện câu hỏi trong ảnh: parser trả năm lớp đầu taxonomy; gửi `classes_all: []` trả 422.
Nguyên nhân UI: kiểm `Object.keys` coi mảng rỗng/field undefined là filter; lỗi cũ còn hiện sau
đổi câu hỏi. Thêm chuẩn hóa filter trước gửi, khóa query khi không còn filter, xóa trạng thái
cũ khi sửa câu hỏi và hướng dẫn phạm vi tìm kiếm. Không thay parser đã khóa bởi ADR-0036.
Gate: npm test, npm run build, pytest query_parser/api_service/api_boundaries, ruff check;
rebuild Compose API rồi Playwright kiểm xóa hết chip, sửa câu hỏi và query chim có evidence.
Artifact: `docs/measurements/demo_query_ui_fix_20261003.json`. Câu hỏi tổng quát về recording
đang mở vẫn chưa được hỗ trợ; các chip parser đoán không phải sự kiện phát hiện trong audio.

### 2026-10-03 — Chạy demo local cho người dùng (W7 7.4)

Khởi động Docker Desktop và `scripts/demo_up.ps1`, giữ history upload hiện có.
`scripts/demo_check.ps1` pass; `scripts/report_demo_script.py --base-url http://127.0.0.1:8088`
upload WAV TRAIN S-0049 và chạy câu hỏi EN/VI có evidence, sinh `demo_script_20261003.md/json`.
Playwright mở giao diện, chọn bản ghi và kiểm trình phát audio; không có lỗi JavaScript.
Giữ các dịch vụ chạy để người dùng thử. Không đổi model/config/split, không chạy benchmark test.

### 2026-10-03 — Rà soát độc lập nội dung và định dạng báo cáo L3

Theo yêu cầu đánh giá trước khi sửa, đọc `report/src/` và kiểm trực tiếp DOCX/PDF. Chạy
`scripts.check_midterm_docx`, kiểm thêm XML, trích PDF, render trang chọn lọc và đọc metric đã
lưu. Ghi nhận xét từng mục, các lỗi diễn giải K01–K16 và bảng tiêu đề đề xuất trong
`report/danh_gia_bao_cao_20261003.md`; JSON bằng chứng có hash tài liệu ở `docs/measurements/`.
Đọc trực tiếp mã CNN14 của tác giả và FAQ Creative Commons để giới hạn hai khẳng định chưa
chuẩn. Không sửa báo cáo gốc, không inference/train/evaluate test. Rà soát là cơ sở biên tập,
không phải xác nhận mọi trích dẫn và mọi số trong toàn báo cáo.

### 2026-10-03 — Báo cáo giữa kỳ L3 dạng DOCX theo mẫu khoa

Người dùng chạy /plan, duyệt kế hoạch và cho viết mới hoàn toàn. Đọc trực tiếp mẫu khoa (chữ hướng
dẫn + styles/numbering/sections/header/footer): style thực tế lệch hướng dẫn chữ ở Heading 1–4,
Caption, TOC → chuẩn hóa theo chữ, ghi `report/quy_cach_bao_cao.md`. Pandoc với reference-doc làm
mất numbering `CHƯƠNG %1` (numId 32) nên viết `scripts/report_docx/` lắp gói từ package mẫu: bìa,
5 section, caption STYLEREF+SEQ, REF, TOC/TOF, tài liệu tham khảo nhóm ngôn ngữ + alphabet theo họ.
Word COM cập nhật field và xuất PDF; render 85 trang để sửa bố cục (tràn bìa, cột bảng bị ép,
bảng tách dòng nguồn, chữ sơ đồ quá nhỏ, `|` trong ô bảng, escape hai lần). Nâng 10 nguồn lên V3
bằng PDF toàn văn + Crossref; phát hiện bib cũ sai tên 4 tác giả. Thay hình pipeline/per-class
cũ (hình per-class cũ báo F1 cho lớp 9 sự kiện, trái protocol). Phát hiện mâu thuẫn tài liệu:
CLAUDE W2 ghi `logmel_panns_v1` 50 fps, config là 100 fps; SYSTEM.md còn bảng phạm vi lỗi thời.
Một lệnh `rm report/*.docx` suýt xóa mẫu khoa (thất bại vì tệp bị khóa; SHA kiểm lại khớp) —
từ nay xóa theo tên cụ thể. Gate: ruff sạch; pytest 744 pass, 4 skip. Không push.

### 2026-10-02 — Viết bản nháp Chương 1–4 của báo cáo L3

Viết `docs/thesis/ch1.md` đến `ch4.md` theo outline và ngôi “chúng tôi”, commit riêng từng
chương. Chương 1 khóa phạm vi environmental monitoring, không an ninh/khẩn cấp/risk score;
Chương 2 chỉ trích 4 nguồn V3 có trong bibliography; Chương 3 chèn bảng sinh tự động và ghi rõ
D3/D4, duyệt tay 35 cặp, trần người 8 cặp, nợ 14 recording thiếu GT cùng ADR-0034; Chương 4 mô
tả v1/v2/Track 2/f2, cSEBB, G1–G3, event store, RAG, parser L2 và luật chọn ghi trước–test một
lần. Không chạy lại đánh giá test và không đọc `predictions/test.npz`.

### 2026-10-02 — Dựng khung, bảng và hình cho báo cáo L3

Đưa mẫu Word chính thức của khoa vào repo, trích quy cách định dạng và tạo outline 7 chương dùng
đúng tên đề tài. Thêm hai builder từ artifact: 12 bảng Markdown (dữ liệu đến runtime) và 7 hình
PNG 300 dpi (kiến trúc, dữ liệu, SED, kết quả, timeline dev, giao diện), đều sinh từ tree sạch và
có nguồn/provenance. `bibliography.bib` chỉ giữ 4 nguồn mức V3 trong RELATED_WORK. Không viết văn
chương, không chạy lại metric test và không mở `predictions/test.npz`.

### 2026-10-02 — Đóng W7: artifact freeze, measurement tổng và tái lập

Thêm `scripts.freeze_artifacts` và chạy từ tree sạch: toàn bộ artifact cần thiết cho báo cáo đều
tồn tại, SHA-256 được ghi ở `artifact_freeze_20261002`. Tổng hợp lại macro Event-F1 và sổ test chỉ
từ JSON/measurement đã có (`event_f1_macro_20261002`, `test_ledger_20261002`), không mở hay tính lại
test. `REPRODUCE.md` tách audit an toàn trong clone hiện tại khỏi quy trình tái tạo test trong clone
mới có phê duyệt. W7 7.5–7.7 được đánh dấu hoàn tất.

### 2026-10-02 (mới) — Hoàn thiện demo local (Prompt C)

Đã chạy Compose với offline flags, seed history chỉ từ split TRAIN, chạy script kịch bản qua API
và chụp ảnh fallback Playwright. Không sửa raw annotation/split/taxonomy; không train hoặc chọn
lại hệ thống. Hai cặp lệch chính tả trong lexicon VI được chuẩn hóa đúng yêu cầu, lexicon EN giữ
nguyên. Xem `DEMO.md`, `demo_seed_20261002`, `demo_script_20261002` và thư mục screenshot.

### 2026-10-02 (tiếp) — S8 hoàn tất: W5 + W6 chạy lại trên f2

Codex khóa runbook ADR-0040 và bắt đầu chạy W5 trên dev (ba nhánh `unconstrained`,
`constrained`, `constrained_cover`), rồi bị ngắt giữa chừng do giới hạn phiên lúc đang sinh
caption `constrained_cover_dev`. llama.cpp (Qwen3.5-9B, build b11158) vẫn chạy khỏe — tiếp tục
đúng runbook đã khóa, không khởi động lại server để giữ tính tất định (một slot, greedy).

**W5 dev** (`90c8406`): `constrained_cover_dev` hoàn tất (274 caption, 0 bị cắt, 7038 s). Chấm cả
ba nhánh bằng `score_captions`/`report_caption_per_class`/`report_caption_ngram`/
`report_vi_template` trên cả hai eval-set (`all`/`annotated`). `constrained_cover` giữ omission
0.0000 đúng thiết kế ADR-0026.

**W5 test** (`72d425a`) — mở test đúng một lần theo ADR-0040: cần cờ `--frozen-lexicon-sha256`
(lexicon đã đóng băng từ ADR-0022, không phải lần đóng băng mới). Ba nhánh test (284
caption/nhánh, 0 bị cắt) chạy tuần tự. **Tự bắt một sai lệch provenance**: hai lượt đầu
(`unconstrained_test`, `constrained_test`) ghi `git.dirty=true` vì thư mục log tạm của agent
(`.agent_logs/`, tạo để theo dõi hàng đợi nền) chưa nằm trong `.gitignore` — không phải thay đổi
code/dữ liệu. Sửa ngay giữa hàng đợi (`2ee5cb2`), nhánh thứ ba (`constrained_cover_test`, nhánh
quan trọng nhất vì là thiết kế mới) chạy sạch hoàn toàn. Không chạy lại hai lượt đầu.

**W6** (`4a27e3a`): `build_retrieval_index --replace` dựng lại corpus `validation` (từ
`sed_ensemble_t2b_20260927T200914Z/predictions/dev.npz`) và `test` (từ
`sed_ensemble_s13_f2_20260929T045053Z/predictions/test.npz`), cùng hậu xử lý cSEBB đã khóa. Bốn
cấu hình validation (gold/parsed × retrieval/answers) xác nhận wiring sạch (contract 96/96,
unsupported-claim 0.000) trước khi mở bốn cấu hình tương ứng trên test. `report_s8_summary` tổng
hợp so với baseline cũ (ensemble C v1 cho RQ2, corpus run B cho RQ3); `report_test_ledger` ghi sổ
40 lượt SED + 16 caption + 6 retrieval/answers đã chạm test.

**Kết quả chính** (PAPER_NOTES S43): RQ2 giữ hướng cũ, không đổi khi chuyển sang f2. RQ3
`structured_only`/`hybrid` **giảm** nDCG@10 khi đổi corpus (vd en 0.523→0.416) — ảnh hưởng của
đổi hệ thống SED/hậu xử lý, không phải lỗi retrieval; `vector_only` tăng. Báo nguyên văn cả hai
chiều, không diễn giải có lợi. Mọi cấu hình câu trả lời: unsupported-claim 0.000, contract/evidence
thật 100%.

Gate: ruff sạch; pytest 738 pass, 19 warning. Không push — 6 commit mới từ phiên trước
(`d102af1`…`4a27e3a`) cộng dồn vào các commit chưa push.

### 2026-09-29 — S13 khóa f2 trước test; hoàn tất test annotated và RQ1-v2

Người dùng cho phép chạy S13 sớm. Kiểm đủ CV annotated sạch của 11 ứng viên, sinh
`s13_selection_20261018.{md,json}` và commit `c3f0033` trước khi mở test mới. Tại commit đó,
(d)/(e)/(f1)–(f4)/(g1)/(g2) chưa có `test.npz`; f2 được khóa theo CV micro 0.2383±0.0562.

Sau commit, sinh test prediction đúng một lần cho các base run chưa chạm test, dựng tám ensemble
test-only và đánh giá `annotated` bằng hậu xử lý đã chọn trên dev. f2 đạt macro 0.1206, micro
0.1643 [0.1103, 0.2242]. f1 có micro test cao nhất 0.1817 và g1 có macro cao nhất 0.1617, nhưng
không chọn lại. Báo cáo giữ nguyên thứ tự CV ở `s13_test_20261018.{md,json}`; sổ có 40 lượt đánh
giá SED test ở `test_ledger_20260929.{md,json}`.

RQ1-v2: báo cáo đa seed cho B-v2/C-v2 và bootstrap ghép cặp theo 139 recording annotated. C−B
micro −0.0029 [−0.0254, +0.0199]; Welch micro p=0.6965, macro p=0.4220. PSDS-2 tăng +0.0279,
p=0.0193. Kết luận về event-F1 vẫn âm tính (PAPER_NOTES S41).

Sai lệch vận hành: sau lượt f2 trên tree sạch, report untracked do `evaluate_run` sinh ra làm 15
lượt annotated còn lại chạy khi porcelain khác rỗng; code và cấu hình tracked không đổi. Không
chạy lại test để tránh lần thứ hai. Ghi đầy đủ ở ADR-0031 §9 và PAPER_NOTES §8; các báo cáo tổng
hợp cuối được sinh lại từ tree sạch. Commit thực thi: `33c0265`, `f642729`.

### 2026-09-29 — S11 focal hoàn tất, CV annotated và ranking 11 ứng viên

ADR-0038 ghi trước focal không `pos_weight`, T2b `frame_mn`, pilot γ `{0.5, 1, 2}` và chọn γ=2.0.
Ba seed `sed_polyphonic_20260928T165635Z`, `173526Z`, `181509Z` complete/dirty=false; `dump_predictions
--verify-dev` trùng SHA cho cả ba. Dựng g1 (3 seed) và g2 (g1 + f2), chạy postproc/cSEBB CV 5 fold
trên `annotated` và `all` (all chỉ đối chiếu). Ranking sinh bằng script: f2 hạng 1 0.2383±0.0562,
g2 hạng 3 0.2319±0.0418, g1 hạng 6 0.2268±0.0547; không đổi hệ thống, không mở test. Per-class
dev ở `s11_per_class_20260928.{md,json}`. Một run đầu incomplete/NaN bị loại; không dùng số đó.
Gate sau script: ruff sạch; pytest 642 passed, 3 skipped, 19 warnings trong worktree, sau merge sẽ chạy
lại toàn bộ trước commit tài liệu.

### 2026-09-28 (tối, tiếp) — L2 parser câu hỏi → filter và RQ3 parsed validation

Khóa ADR-0036 và `query_parse_paraphrase_v1.csv` (40 câu, 20 EN/20 VI) ở `aafd8ec` trước khi
viết/chạy parser. Module HTTP torch-free sinh JSON Schema từ 21 lớp + bốn predicate; prompt
few-shot, temperature 0, seed 20260922. API thêm `/retrieval/parse`; `/retrieval/query` tự parse
khi thiếu filter, trả `filters_source`, và trả 503 rõ khi llama.cpp tắt.

Lượt đầu `dfcafa1` phát hiện build b11158 âm thầm bỏ qua wrapper OpenAI-style và `$ref`; không dùng
số/RQ3 dẫn xuất đó. Sửa ở `38bcf53` sang top-level `json_schema` và inline ba biến thể, probe đối
nghịch xác nhận enum thật sự bị ép. Lượt sạch v1.1 (`query_parser_20260928`) có 240/240 output hợp
schema: template exact 0.855, paraphrase 0.925; predicate 0.767/1.000. Lỗi semantic vẫn giữ nguyên.

RQ3 chỉ `validation`, 96 câu có relevant: hybrid 0.491 EN / 0.490 VI, Δ gold +0.012 / −0.002;
structured 0.507/0.502, Δ +0.009/+0.005. Filter sai có thể tình cờ cho thứ hạng tốt hơn nên Δ
dương không chứng minh parser cải thiện retrieval. Không chạy test, không thay lỗi bằng gold.
Compose/API thật healthy; RELATED_WORK không đổi vì không dùng nguồn nghiên cứu mới.

Gate sau code: ruff sạch; pytest **695 pass, 0 skip, 19 warnings**, PostgreSQL Docker healthy.
Không push.

### 2026-09-28 (tối) — demo phục vụ v2 trước S8, parity CUDA/CPU và E2E

Người dùng duyệt ngoại lệ chỉ cho demo: thêm `EARAG_SERVED_RUN`/`EARAG_SERVED_POSTPROC`, mặc định
code vẫn là ensemble C v1; `served_run`/`official` được đưa qua inference tới
`/api/v1/models/status`. `ServedSed` đã dựng đúng v2 từ manifest (pool /8, BiGRU 2×256), không
hardcode. Compose profile `app` trỏ ensemble v2 ba seed; volume `ml/runs` đã bao phủ đủ member.
ADR-0035 ghi rõ rollback bằng cách bỏ env và recording cũ không bị phân tích lại ngầm.

Run phục vụ `150934Z` thiếu `test.npz` trên workspace, trong khi bản dựng sạch tương đương
`155630Z` giữ artifact này. Hai run có cùng ba member, `dev.npz` và `postproc_cv.json` trùng hash;
parity dùng `--reference-run` để ghi provenance tường minh. Trên 142 recording, CUDA có 419/425
event trùng chính xác, CPU container 400/425; cả hai 425/425 trong collar. CUDA tái tạo batch từng
member với Δlogit=0; CPU khác fp32 như ADR-0033. Đây chỉ là so output đóng băng, không tính metric.

Compose build lại và `db`/`inference`/`api` đều healthy. Measurement E2E sinh tự động từ TRAIN
`S-0016`: upload+phân tích 5.113 s, 2 event, hai caption EN/VI có evidence; RAG hybrid 0.270 s,
2 evidence và chứa recording vừa upload. Gate sau khi thêm harness: ruff sạch; pytest **688 pass,
0 skip, 19 warnings** với PostgreSQL Docker bật. Không push.

### 2026-09-28 (chiều) — đủ CV annotated cho 9 ứng viên; sinh bảng chuẩn bị S13

Hàng đợi tuần tự chạy 09:29–14:38, cả 18 bước (9 ứng viên × θ/cSEBB) đều `rc=0`. Kiểm trực tiếp
18/18 JSON: `eval_set="annotated"`, `git.dirty=false`; không còn tiến trình `select_*`. Không đọc
test. Với ứng viên (c), hai file so sánh `all` còn thiếu nên chạy bổ sung CV **dev-only** trên tree
sạch; SHA-256 `postproc_cv.json` trước/sau giữ nguyên
`765F4141FB840249E3765E410D982C5F64C3C3A1A18E338CD4A0B9FB560AA2D6`.

Thêm `scripts.report_s13_ranking` + test fixture, rồi sinh
`docs/measurements/s13_ranking_annotated_20260928.{md,json}` trên commit sạch. Thứ hạng `all`
`f4/d/f2/c/f1/e/b/f3/a` đổi thành annotated `f2/f4/f1/d/e/c/f3/b/a`; cả 9 Δ đều dương
(+0.0054…+0.0257). f2 0.2383 ± 0.0562 đứng trước f4 0.2354 ± 0.0585, nhưng chênh 0.0029 ≤ sd
f2 nên **không được gọi là tốt hơn**. Ghi PAPER_NOTES S35 và ADR-0034 §5. Đây chỉ là CV dev chuẩn
bị cho S13 ngày 18/10, chưa chọn hệ thống và chưa mở test.

Gate Windows: ruff sạch; pytest **613 pass, 7 skip, 19 warnings**. Docker Desktop tắt nên test DB
tự skip. Không push.

### 2026-09-28 (rạng sáng, tự động) — P1 demo Docker, P2 Track 2b, P3 văn liệu; phát hiện nợ #25

Người dùng giao chạy tự động qua đêm theo runbook PLAN (P1 → P2 → P3) và dọn ổ D.

**Dọn ổ D (7.8 → 18.7 GB trống):** xoá 19 file `last.pt` (10.87 GB) của các run SED đã
`complete` — không code nào đọc lại `last.pt`, `best.pt` giữ nguyên, danh sách lưu ở scratchpad.
Không đụng dữ liệu cá nhân, `artifacts/llm` (cần cho S8), hay run classifier.

**P1 — W7 7.4 xong** (ADR-0033 §6): build lần đầu thành công (inference 1.75 GB, torch CPU), compose
healthy sau 67 s, upload WAV thật (S-0001, split train) qua :8088 ra 5 event + caption EN/VI trong
37 s, RAG hybrid/structured trả đúng có trích dẫn. Parity CPU đo **trong container** (torch khác
host): 403/408 event trong collar (CUDA 405/408); log-mel lệch một bậc float16 do khác nền tảng.
Sửa một test DB giả định corpus upload trống. Stack `api`/`inference` đang **dừng** để nhường RAM cho
train — bật lại bằng `docker compose --profile app up -d`.

**P2 — Track 2b xong** (ADR-0032 §10–§11): vendor `frame_mn` (thay torchvision/torchaudio bằng
bản tối thiểu, nạp strict 308 tensor), wrapper `FrameMnSED`, `--encoder frame_mn --recipe t2b`,
luật pilot ghi trước khi có số (`5b2db08`). T0 đạt (2.4 GB, verify-dev trùng bit), pilot lr 3e-4,
3 seed, (f2)/(f4), CV — hàng đợi tự chạy 23:46 → 03:56 không lỗi, áp đủ 4 bài học đêm trước (lr đọc
từ JSON và kiểm thuộc tập ứng viên). Kết quả ở §3. Hai điều mới: cSEBB thắng lần đầu (S33) và trộn
họ giúp ở (f4) (S34).

**P3 — nợ #21 đóng:** tải thẳng HTML bài DataSED và DCASE 2016 T3, đọc toàn văn → V3. Đối chiếu bài
với archive lộ ra **nợ #25**: ground truth polyphonic gốc chỉ phủ 703 recording, nhưng split benchmark
gồm cả 14 recording `wind_turbine` → coi là không có sự kiện. Đo trên dev (script mới
`report_polyphonic_coverage`): ảnh hưởng +0.002 micro, thứ hạng không đổi. **Không tự sửa split** —
để người dùng chọn. Bài còn cho biết một phần audio lấy từ AudioSet (S31, rủi ro cho kết luận
pretraining).

Gate 669 pass (DB bật), ruff sạch. Chưa push (quyền push chặn trong phiên agent).

### 2026-09-27 (tối) — Track 2a (BEATs đóng băng) xong; sự cố hàng đợi tự sửa

Người dùng duyệt push (`bbae05b` → `wip/sed-v2`) và duyệt Track 2 thật ("tải checkpoint BEATs và
làm Track 2 thật"). Tải `BEATs_strong_1.pt` (PretrainedSED v0.0.1), SHA-256 `db13a79a…` khớp kích
thước release; chép tối thiểu mã BEATs @`1aa47e48` (MIT) vào `ml/models/external/beats/`, viết
fbank Kaldi bằng torch (`ml/features/kaldi_fbank.py`, trùng bit torchaudio 2.11.0), wrapper đóng
băng (`ml/models/beats_frozen.py`), head v2 dùng lại trên embedding (`ml/models/embedding_sed.py`),
dataset waveform cùng lưới cửa sổ/nhãn v2 (`ml/datasets/waveforms.py`), loader chạy encoder đóng
băng trong đường dữ liệu (`ml/training/encoded.py`). Nối vào `train_sed.py`/`dump_predictions.py`
qua `--encoder beats --recipe t2a`. Commit `52f2f45`; T0 bước 3–4 xong (`7437760`): VRAM 1.6 GB
batch 24, ~64 s mã hoá/epoch, 1 epoch dev hết đường ống trùng bit.

**Sự cố tự bắt và tự sửa**: hàng đợi pilot lr đầu tiên hỏng — `report_pilot_lr.py` in bảng tiếng
Việt ra console cp1252 Windows, vỡ `UnicodeEncodeError` *sau khi* đã ghi đúng file `.json`/`.md`
(dữ liệu không mất), nhưng làm hàng đợi đọc biến lr ra rỗng và chạy tiếp 3 run "chính thức" với
`--learning-rate ""` — lỗi argparse ngay lập tức, chưa chạm GPU, không tạo run nào. Kiểm bằng
`git log`/đọc trực tiếp file report trước khi kết luận: dữ liệu pilot đúng (lr=0.001 chọn đúng
luật), chỉ commit message và biến shell bị ảnh hưởng. Sửa `sys.stdout.reconfigure(utf-8)`, sửa
amend message commit pilot, và viết lại script hàng đợi (bug thật thứ hai: `exit` trong subshell
của command substitution không dừng được vòng lặp cha — mọi lần thất bại chỉ lặng lẽ tiếp tục với
biến rỗng; bug thứ ba: `rc=$?` bị `$(date …)` xen giữa ghi đè thành 0). Chạy lại sạch từ đầu.

3 seed T2a (lr 0.001) train + CV xong (mỗi seed ~2.5 giờ — chậm hơn ước tính T0 vì T0 chỉ đo
encoder thuần, chưa tính I/O `num_workers=0` + backward head + eval train/dev mỗi epoch). Ensemble
(f1) T2a×3 CV dev **0.2114 ± 0.0491** — gần bằng (c) v2 đã chọn/test (0.2129 ± 0.0622), dưới (d)
C-v2×3 (0.2230 ± 0.0492). (f3) T2a+B-v2 6-model 0.1813 ± 0.0496 — không hơn (f1), lặp lại mẫu hình
(e). cSEBB thua θ global lần thứ ba liên tiếp (v1, v2, giờ T2a) — đủ chắc để viết thành kết luận
âm tính tổng quát (PAPER_NOTES S28–S29). Không mở test; (f1)/(f3) vào vòng chọn cuối S13.

Gate 643 pass (thêm 8 test contract từ 5 run mới), 4 skip. T2b (`frame_mn10` fine-tune toàn bộ)
còn lại, cần cổng T0 riêng vì không đóng băng nên VRAM khác hẳn.

### 2026-09-27 (đêm, tự động) — S9 xong; ensemble (d)/(e) + CV dev; sửa nợ #24

Theo dõi qua đêm theo yêu cầu người dùng ("tự theo dõi và tự động làm tiếp"). S9 báo `S9 DONE`
03:53: 3 run C-v2 hoàn tất trên tree sạch, code train vẫn trùng `e808df4` (kiểm lại trước khi
dùng). CV dev per-seed C-v2 (0.1913 / 0.2166 / 0.2170) rất sát B-v2 (0.1900 / 0.2096 / 0.2169) —
**sơ bộ**, không phải kết luận RQ1-v2 chính thức (test chờ S13, PAPER_NOTES S26).

Dựng tiếp ứng viên (d) C-v2 3-seed và (e) B-v2+C-v2 6-model đã ghi trước ở ADR-0031 §4, chạy CV
cả hai họ hậu xử lý. **(d) có CV dev 0.2230 ± 0.0492 — cao nhất trong mọi ứng viên non-Track2
tính tới nay**, vượt cả hệ thống đã chọn và test đêm qua (0.2129 → test 0.1476). (e) trộn hai
cách khởi tạo không giúp (0.2050, thấp hơn cả (d) lẫn (c)) (S27). Không mở test cho (d)/(e) —
đợi vòng chọn cuối S13 xét cùng lúc với Track 2.

Sửa nợ #24 (`4135d17`): `best_validation` giờ đọc đúng `config.select_metric` thay vì luôn max
macro_f1 — trước đây con số này sai (không liên quan checkpoint đã chọn) cho mọi run v2, nhưng
không ai từng trích nó (mọi báo cáo v2 đọc thẳng `history.json`).

**Dừng lại trước khi chạm Track 2 thật**, dù GPU đã rảnh: ADR-0032 (chọn BEATs so với ATST-F,
cách cache embedding, tải checkpoint ~364 MB) vẫn ở Proposed — đây là quyết định thiết kế thật,
khác các bước đêm nay vốn chỉ thực thi luật đã có sẵn. Để người dùng xem qua trước khi tôi tải
checkpoint ngoài và viết code Track 2 vào master.

Gate (ruff + pytest) 608 pass, 4 skip (test DB tự bỏ qua — Docker Desktop được người dùng tắt,
xác nhận không ảnh hưởng S9 vì `ml/training`/`select_postproc_cv`/`select_sebb_cv` không đụng
PostgreSQL).

### 2026-09-26 (tối) — SED v2 chốt theo luật ghi trước; test một lần; S9 bắt đầu; Track 2 T0 bước 1–2

Runbook chạy đúng thứ tự.
- **Ensemble chỉ-dev** bằng script repo: `dev.npz` trùng từng byte bản xem trước; CV khớp.
- **Measurement dev** (`8795960`): ablation (độ phân giải −0.084; trần 50 và augmentation không
  phân biệt được, luật S12 không đòi thêm seed), biên, phân rã lỗi v2 (`--tag v2`, vì file cùng
  ngày sẽ ghi đè v1 — sửa ở `3b08999`), macro dev (thứ hạng trùng micro).
- **Lựa chọn** chạy lại trên tree sạch và commit **trước test** (`ec71b20`): ensemble 3 seed.
- **Test một lần** (`43d5847`): micro 0.1476, macro 0.1369, so với v1 0.0941 / 0.0917. Bootstrap ghép
  cặp +0.0536 [+0.0261, +0.0853]. **PSDS không tăng** → PAPER_NOTES S21 và §6 #8.
- **S9** bắt đầu 23:17 trên tree sạch, code train trùng `e808df4`.
- **Track 2** (`df8f3c0`): PretrainedSED lên V3 (đọc PDF v2, code, LICENSE). Bắt được một dòng số sai
  phiên bản trong bản V2. Frozen gần bằng fine-tune → ADR-0032 đổi thứ tự sang BEATs đóng băng
  trước; ứng viên (f1)–(f4) ghi trước khi có số.

Tự bắt:
- Gate trượt vì thư mục ensemble xem trước (script nháp, manifest thiếu `command`) → chuyển ra
  scratchpad, không xoá.
- Báo nhầm "post_queue không chạy" (kiểm quá sớm) → đã đính chính.

### 2026-09-26 (chiều, tiếp) — Người dùng duyệt lộ trình tới hạn nộp (ADR-0031)

Người dùng nhờ gợi ý cho mọi quyết định đang chờ, với mục tiêu ưu tiên cải thiện kết quả, rồi duyệt
toàn bộ gợi ý. ADR-0031 ghi:
- con số chính là macro, chọn vẫn bằng micro;
- RQ1-v2 (S9) và Track 2 PretrainedSED với cổng khả thi T0 (S10);
- vòng chọn cuối có ứng viên ghi trước, tại **mốc đóng băng 18/10**;
- S8 chạy một lần sau mốc; viết báo cáo 19/10–09/11 (trước đó chỉ nằm ở W8).

ADR-0027, 0029, 0030 → Accepted; cụm từ VI duyệt tạm.

Kiểm trước khi ghi:
- Checkpoint DataSEC khớp encoder v2 đủ 74 tensor (dựng trên thiết bị meta, đọc checkpoint bằng
  mmap, vì máy chỉ còn 2.6 GB RAM lúc đang train) → S9 không cần sửa code.
- Hai script báo cáo RQ1 đọc cứng `postproc.json`/`evaluation.json` → cần tuỳ chọn tên file cho
  RQ1-v2 (ghi vào S9).

Siết thêm: test của RQ1-v2 chỉ mở sau vòng chọn cuối, để số test không dẫn hướng Track 2. Sửa hai
giới hạn lỗi thời trong protocol §12: mẫu người C2 đã có số; RQ3 đã có số nhưng dùng bộ lọc có sẵn.
Push nhánh phụ `wip/sed-v2` bị chặn quyền trong phiên agent → người dùng tự chạy.

### 2026-09-26 (chiều) — Chuẩn bị chốt SED v2 trong lúc chờ; đo bác bỏ "posterior bão hoà"

Run 1 v2 xong: CV dev 0.1900 ± 0.0523 (sơ bộ). Mọi run v2 thoát 127 — tái hiện được: cuDNN
giải phóng GRU nhiều lớp có dropout lúc tắt (Windows), sau khi artifact đã ghi → follower CV
kiểm `manifest.complete`. Công cụ (`550daec`): luật ADR-0030 §5 thành code *trước* khi có đủ
seed, ablation, sai số biên, macro, `build_ensemble --splits`, timeout DB (bộ test 13.5 phút
→ 57 s). **Tự bác bỏ:** `boundary_errors_20260926.md` cho thấy v1 không bão hoà (frame âm
trung vị 0.008) và onset lệch đối xứng — sửa ADR-0030 §1.2, PAPER_NOTES (S17), protocol §12,
SYSTEM, STATUS. Runbook sau hàng đợi ở PLAN. Code train không đổi giữa các run (đã kiểm diff).

### 2026-09-26 (trưa) — SED v2: chẩn đoán, văn liệu, code, hàng đợi; tài liệu cho paper

Người dùng: event-F1 quá thấp, "tự nghĩ cách, tìm hiểu văn liệu".

**Chẩn đoán trên dev** (`dd5d3b9`):
- Trần event-F1 của v1 là 0.63, vì CNN14 trong repo pool thời gian /64; bản gốc /32, đối
  chiếu code 26/09.
- Trần người 0.58.
- v1 chỉ onset 0.23, chỉ offset 0.50, segment F1 0.65.
- cSEBB tự viết theo bài Ebbers 2024 thất bại trên v1, CV 0.058 vs 0.154 (`9dc78dc`). Giả
  thuyết "posterior bão hoà" để giải thích việc này sau đó bị đo bác bỏ (xem 26/09 chiều).

**SED v2** (`8b1df60`, ADR-0030 `ead5a2f`):
- Pool /8, BiGRU sau encoder, 30 epoch cosine, lr encoder 3e-4 (pilot dev), random crop,
  mixup, FilterAugment, trần 10.
- `dump_predictions --verify-dev` trùng bit.
- Hàng đợi 6 run bắt đầu 10:33 trên tree sạch `e808df4`.

**Tài liệu cho paper** (người dùng: đề tài hướng tới paper, lưu mọi thông tin, kỹ thuật,
nguồn):
- Tạo `docs/PAPER_NOTES.md`.
- RELATED_WORK §2.1 (9 nhóm nguồn, mức V2–V3) và §10 (nhật ký tra cứu).
- Cập nhật ADR-0030, evaluation_protocol (§3.3b trần, dev mode), SYSTEM §5.7, PLAN (khối
  SED v2, nợ #19–#22), STATUS.
- Viết trong git worktree ngoài repo để hàng đợi không thấy tree bẩn.

**Tự bắt khi đối chiếu nguồn:**
- ADR-0030 ghi DCASE 2016 T3 là "onset-only" mà thiếu collar; thật ra là 250 ms. Đã sửa.
- STATUS ghi "CNN14 ~1.28 s/khối"; ở 100 fps thật ra là 0.64 s. Đã sửa.
- **Mọi event-F1 headline là micro trong khi Q2 đòi macro** (nợ #20).

### 2026-09-26 (sáng, tự động) — W4 đóng (A4); W7 7.1–7.4 làm sớm

A4 (ADR-0028, ghi trước): trần 10 tốt nhất trên dev (0.123 vs 0.081) và test (0.0725 vs
0.0621); 30/không clip tăng dev nhưng giảm test; giữ trần 50. W7 (ADR-0029, chờ duyệt):
inference phục vụ ensemble C — parity trùng bit khi cùng batch, 405/408 event trong collar;
api không torch; frontend React; compose (api) + `scripts.serve_demo`; sổ test
`test_ledger_20260926.md`. Tự bắt: ruff lỗi lọt qua pipe (đính chính 74388da), test DB để
lại dòng rác (đã xoá), file upload mồ côi khi DB lỗi (đã sửa).

### 2026-09-26 (tiếp) — W4: CI bootstrap cho event-F1 trung bình nhiều run

`scripts.report_multirun_bootstrap`: đếm (Nref, Nsys, Ntp) theo recording một lần, bootstrap
ghép cặp bằng cộng dồn (micro-F1), kiểm khớp `evaluation.json` từng run. C − B −0.0071
[−0.0164, +0.0021] — RQ1 âm tính đứng vững. Nghiệm thu W4 chỉ còn 4.7 (A4). 529 test pass
(commit f035e66 ghi nhầm 533).

### 2026-09-26 — W4 4.6: `confusable_with` từ cặp nhầm đo được

`ml/evaluation/confusion.py` đếm substitution (event bị bỏ lỡ chồng bởi dự đoán sai, đa âm
không tính); `scripts.report_confusable_pairs` chạy trên dev, 7 run sạch B/C. 1,482 lượt; 4/15
cặp giả thuyết âm học xác nhận mạnh (horn↔sirens 7/7, birds↔cicadas, lawn_mower↔workshop,
train↔vehicle_pass_by), nhiều cặp đo được là đồng xuất hiện trong cảnh chứ không phải giống âm.
taxonomy.md §8.1.

### 2026-09-26 (rạng sáng, tự động) — W6: query set v2, event store, BGE-M3, benchmark RQ3

W5 push xong (CI xanh, `fe16594`). Chế độ tự động: ADR-0027 (chờ duyệt) — hai corpus dev/test,
event run B, document caption template EN + VI, BGE-M3. Query set v2 chọn theo GT train: 97/100
câu có relevant trên test (trước 25/100). Nạp PostgreSQL + pgvector (Docker), test tích hợp: SQL
chọn đúng và đủ như ngữ nghĩa Python. Test: nDCG@10 structured 0.523 > hybrid 0.481 > vector
0.418; filter exactness 1.000; hybrid kém structured (−0.042 [−0.085, −0.004]) — vector trong
tập đã lọc không giúp với document template. Một sai sót tự bắt: commit 8e37a9a ghi test pass
khi thực tế 1 test contract hỏng — sửa ở commit sau, từ đó chuỗi commit dùng `set -e`.

### 2026-09-26 (đêm) — Rà W5 phản biện: sửa 6 lỗi, thêm 4 cải thiện

Người dùng hỏi "W5 đã xong chưa, còn lỗi gì". Rà thấy: 16/558 caption constrained bị cắt
giữa câu (trần 256 token); metric thứ tự bị gọi sai là Kendall τ và thưởng caption ít mention
(unconstrained 0.941 → 0.887 khi chỉ tính caption ≥2 mention); RQ2 thiếu CI (vi phạm Q3/Q5);
`score_captions` 0% coverage; tài liệu đánh giá lỗi thời. Sửa: ngân sách token — lần 1 theo
tokenizer vẫn để lọt 3 caption (model sinh token vụn hơn tokenizer chuẩn), lần 2 theo **ký
tự** thì 0/558; sinh lại cả file, caption vốn kết thúc tự nhiên trùng từng byte (264/264 dev,
278/278 test). Lộ thêm: llama.cpp chỉ tất định theo chuỗi request (bộ nhớ đệm prompt).

Cải thiện (người dùng chọn cả 4): nhánh `constrained_cover` (ADR-0026, ghi luật trước test) —
omission 0, không thua unconstrained ở metric nào; e2e trên SED tối ưu — omission constrained
0.284 → 0.036 (bỏ sót do timeline dài); lỗi theo lớp; người dùng đọc mù 60 caption — lexicon
precision 0.896, recall 0.936, dễ dãi hơn người, bỏ lọt kiểu bịa "hammer strikes" che sau từ
địa điểm "workshop". Dọn ổ D 26.4 GB (người dùng duyệt). 509 test pass.

### 2026-09-25 (tối) — Tối ưu SED không train lại theo giao thức ghi trước; W5 đóng

**Tối ưu (4.9, ADR-0024).** CV 5 fold trên dev cho 5 ứng viên (3 ensemble, 2 run đơn
chính thức); cả năm chọn θ global 0.95 + `g_max` p25. Luật chọn hệ thống thành code
(`scripts.report_sed_optimization`), lựa chọn **ensemble C** commit bằng `--dev-only`
trước khi mở test, rồi test một lần mỗi ứng viên: event-F1 tăng 5/5 (+0.030 … +0.043),
hệ thống chọn 0.0941 — không cao nhất trên test (run đơn B 0.1048), CI chồng lấn, báo
đúng như vậy. Kiểm thêm trên dev: θ = 0.95 nằm ở biên lưới nhưng đỉnh thật ở 0.95–0.97
(`threshold_grid_edge_20260925.md`) → giữ lưới. Dựng lại 3 ensemble trên tree sạch:
digest trùng khít (manifest cũ ghi `dirty=true`).

**CV song song.** Lần đầu 12 worker hết bộ nhớ sau 52 phút (mỗi worker ~0.8 GB commit;
máy chỉ còn ~11.5 GB trống) và `pool.map` chỉ báo lỗi khi mọi task khác xong. Sửa:
`as_completed` + huỷ task chờ, xếp việc dài trước, in tiến độ, dùng 8 worker; parity
với bản tuần tự trùng từng bit. `git_state` tách sang `ml/provenance.py` để script
đánh giá không kéo torch.

**W5 đóng** (diễn đạt lớp gộp §7, ADR-0023 §5): template/constrained 0 vi phạm,
unconstrained gọi subclass như sự thật 11/18 và 22/39 caption (e2e test).

**Rà W6** tìm 2 lỗi thiết kế trước khi code: `query_set.py` dùng lớp `car`/`dog` không
tồn tại (lọc rỗng im lặng), và relevance lấy từ chính bộ lọc đang đánh giá (vòng tròn).
Đã sửa: lớp từ taxonomy + kiểm thành viên; `ml/retrieval/relevance.py` tính relevance từ
annotation với đúng ngữ nghĩa SQL (test chạy SQL trên SQLite, phép thử đột biến `<=`→`<`
bị bắt). Đo được: chỉ 25/100 query có relevant trên test → nợ #18 cho 6.7.

**Rà nghiệm thu W5 trước khi push** (người dùng: "hoàn thành tất cả ở W5 mới push")
tìm hai phần đặc tả chưa làm: caption tiếng Việt (ADR-0004, HANDOFF §A2) và n-gram "để
tham khảo" (evaluation_protocol §8.3). Đã làm cả hai (ADR-0025, ADR-0023 §6). Lexicon VI
ở file riêng để hash EN của RQ2 không đổi; chấm lại RQ2 dev/test trùng từng byte. Test
bắt được lỗi YAML tách cụm theo dấu phẩy; sửa kèm lỗi lệch `mention_span` của template.
486 test pass.

### 2026-09-25 — W5 xong phần RQ2; sửa lỗi ghép cửa sổ SED làm đổi mọi số SED

Chọn Qwen3.5-9B chạy cục bộ (llama.cpp) cho cả hai nhánh caption (ADR-0022), mở
rộng lexicon trên dev rồi đóng băng trước test. Smoke-test lộ lỗi ghép cửa sổ SED
(`7ada7d7`) → 11 run tính lại, RQ1 vẫn âm tính (`3208dbb`, `8deb71a`). Nhánh
constrained dùng grammar dãy con theo onset (ADR-0023). **RQ2 trên test:** ràng buộc
đưa suy diễn bối cảnh, gọi tên quá mức và G3 về 0, nhưng omission e2e 0.06 → 0.28;
hallucination nguồn âm ở sàn ở cả hai nhánh. Sửa metric thứ tự để dùng evidence
(bắt được trên dev). 435 test pass.

### 2026-09-24 (tiếp) — RQ1 có câu trả lời thăm dò đầu tiên; ablation A2 xác nhận lặp lại trên model mạnh hơn

Codex train xong nhánh B (I1) và C (I2) thật trên GPU, cả hai 8 epoch. Nhận I3
(đánh giá nhánh B) vì lúc đó Codex đang bận I2 — không tranh chấp file
(`ml/runs/sed_polyphonic_20260924T015736Z` không ai khác chạm tới):
`sweep_threshold` + `evaluate_run`, ra event-F1 **0.0479**, PSDS-1/2
**0.2132/0.6690**. Codex tự chạy I4 (nhánh C: event-F1 0.0568, PSDS-1/2
0.2512/0.6290) và I6 (sửa nhãn sai checkpoint hash đã treo từ hôm qua) song
song, không giẫm chân.

Khi cả I3 và I4 đều có `evaluation.json`, chạy `scripts.report_rq1_delta` —
**Codex cũng tự chạy độc lập cùng lúc, hai kết quả khớp bit-for-bit** (script
deterministic, đọc thẳng artifact có sẵn): `Δ = C − B` (RQ1) = event-F1
**+0.0089**, PSDS-1 **+0.0380**, PSDS-2 **−0.0401**. Hướng event-F1/PSDS-1
đúng kỳ vọng ADR-0002 (pretraining DataSEC giúp thêm so với chỉ AudioSet);
PSDS-2 đi ngược hướng — chưa kết luận, cần seed thứ hai (I7) trước khi diễn
giải, và cả B/C đều `git.dirty=true` nên đây vẫn là **số thăm dò**.

Tận dụng nhánh B (`ml/runs/` không xung đột), lặp lại ba script tự viết hôm
qua (J1/J2/J3/J4) trên nhánh B — mục đích: kiểm xem các phát hiện trên nhánh A
(baseline yếu, 12/21 lớp F1=0) có phải chỉ là triệu chứng của một model chưa
học được gì, hay là vấn đề thiết kế thật sẽ còn tồn tại trên model tốt hơn.

**Kết quả quan trọng nhất: ablation A2 (global vs per-class θ) không những lặp
lại trên nhánh B mà còn RÕ HƠN.** Nhánh A (yếu): per-class dev→test −66%,
global −18%. Nhánh B (mạnh hơn nhiều, event-F1 gấp đôi): per-class dev→test
**−38.7%**, global chỉ **−1.3%**. Per-class overfit dev không giảm đi khi
model tốt hơn — nếu có gì thì khoảng cách tuyệt đối còn tệ hơn. Đây là bằng
chứng hai điểm dữ liệu độc lập cho đúng cảnh báo của evaluation_protocol §2.4
(21 bậc tự do fit trên dev 142 recording): phải ghi vào Hạn chế của báo cáo
cuối như một giới hạn cấu trúc của phương pháp, không phải một chi tiết vụn
của nhánh A.

Ablation A3 (median filter) trên nhánh B không cho kết luận rõ hướng nào (Δ
tổng hợp dương nhẹ, giống nhánh A) — nhân đó sửa luôn một khiếm khuyết nhỏ đã
gieo từ hôm qua: caveat "nếu run này là nhánh A" trong
`report_median_filter_ablation.py` là text tĩnh gắn cứng theo tên nhánh; giờ
tính động theo tỷ lệ lớp thật có F1=0, đúng với bất kỳ run nào được truyền vào.

W5 wiring verify (J2/J4) chạy thêm trên nhánh B: 0/142 anomaly, cùng kết quả
sạch như nhánh A — cộng dồn 284 recording thật đã verify không lỗi.

Test suite 336 → **337 pass** (Codex thêm 1 test cho I6), ruff sạch. Board
(`AGENT_SYNC.md`) và trạng thái §3 của file này cập nhật đầy đủ ba nhánh + RQ1.

### 2026-09-24 (tiếp 4) — A5: ablation duration prior percentile, tín hiệu nhất quán 3/3 cho g_max

Người dùng yêu cầu tiếp tục làm việc độc lập; chọn nợ kỹ thuật #8 (`PLAN.md`):
percentile 5 (`d_min_s`) và 50 (`g_max_s`) trong ADR-0003 §3 được chọn không có
cơ sở thực nghiệm.

Thêm `d_min_percentile`/`g_max_percentile` làm tham số tùy chọn của
`derive_duration_priors` (mặc định 5.0/50.0 — không đổi hành vi của
`sweep_threshold.py`, khoá lại bằng test cũ vẫn pass nguyên) thay vì viết lại
logic phần trăm vị riêng cho ablation. Viết
`scripts/report_duration_prior_ablation.py`: giữ θ per-class cố định (đã đóng
băng), suy lại prior với percentile khác trên **train**, đo event-based F1 trên
**test** — cùng phạm vi thu hẹp có chủ ý như A3 (không quét lại θ cho mỗi tổ
hợp, tốn kém hơn nhiều).

**Tự bắt một lỗi khi viết test**: đặt tên hàm nội bộ là `test_event_f1` —
pytest tự động thu thập nó như một test thật và crash khi gọi. Đổi tên thành
`evaluate_test_f1`. Bài học lặp lại: bất kỳ tên bắt đầu bằng `test_` trong một
module bị pytest quét đều là rủi ro, kể cả khi không phải trong thư mục
`tests/`.

Chạy trên cả ba nhánh A/B/C, kết quả:

- **`d_min_s` (percentile 5): phẳng.** Đổi percentile trong [1, 25] chỉ lệch
  F1 ±0.003–0.004 ở cả ba nhánh — không có lý do thực nghiệm để đổi.
- **`g_max_s` (percentile 50): tín hiệu mạnh, nhất quán 3/3 nhánh.** Percentile
  25 cải thiện F1 ở **cả ba** nhánh (+0.0010/+0.0128/+0.0049 cho A/B/C).
  Percentile 75 làm giảm F1 rõ rệt ở **cả ba** nhánh (−0.0120/−0.0168/−0.0214).
  Ba lần lặp lại cùng hướng trên ba mô hình độc lập là bằng chứng khá chắc đây
  không phải nhiễu.

**Không đổi ADR-0003.** Quan sát này đến từ **test**, và CLAUDE.md §5 cấm tuyệt
đối tuning trên test. Ghi vào `PLAN.md` nợ kỹ thuật #8 như một ứng viên thật
cho vòng chọn percentile trên **dev** trong tương lai — không tự ý sửa giá trị
mặc định chỉ vì ablation post-hoc cho kết quả có lợi.

Test suite 342 → **345 pass**, ruff sạch.

### 2026-09-24 (tiếp 3) — I7: seed=1 xong cho B/C, phát hiện PSDS-1/2 không phân biệt được với nhiễu seed

Codex train xong seed=1 cho cả nhánh B (`sed_polyphonic_20260924T031616Z`) và C
(`sed_polyphonic_20260924T033537Z`). Chạy `sweep_threshold`+`evaluate_run` cho
cả hai (CPU-only) trong lúc GPU rảnh giữa hai lượt train của Codex — cùng mẫu
hình đã làm với I3.

**Thay vì chỉ nhìn hai con số cạnh nhau**, viết `scripts/report_seed_variance.py`
để so sánh có nguyên tắc: đo biến thiên giữa 2 seed trên mỗi nhánh, rồi hỏi
"|Δ RQ1| có lớn hơn biến thiên đó không, và lớn hơn *bao nhiêu*" — một tỷ lệ,
không phải chỉ đúng/sai nhị phân, vì lần đầu chạy binary check tất cả các
metric đều "vượt" nhưng che mất việc PSDS-2 chỉ vượt 11% trong khi event-F1
vượt 720%.

**Kết quả, viết trung thực dù không có lợi:**

| Metric | Biến thiên seed lớn nhất | \|Δ RQ1\| | Tỷ lệ |
|---|---:|---:|---:|
| event-based F1 | 0.0011 | 0.0089 | **8.2×** |
| PSDS-1 | 0.0287 | 0.0380 | **1.32×** |
| PSDS-2 | 0.0363 | 0.0401 | **1.11×** |

Chỉ event-based F1 vượt biến thiên seed đủ xa để coi là tín hiệu. PSDS-1 và
PSDS-2 — hai trong ba metric chính đã báo cáo cho RQ1 — có tỷ lệ quá gần 1 để
khẳng định chắc chắn khác nhiễu giữa các lần chạy độc lập, dù cùng hướng "dương"
với ADR-0002 kỳ vọng. Đây không phải lỗi cần sửa; là giới hạn thật của thiết kế
2-seed, phải vào Hạn chế nguyên văn khi viết Chương kết quả — không được chọn
diễn giải PSDS-1/2 như bằng chứng ủng hộ RQ1 mà bỏ qua biên độ mỏng này.

Test suite 338 → **342 pass**, ruff sạch.

### 2026-09-24 (tiếp 2) — J6: hoàn tất bộ ba A/B/C cho ablation A2/A3, kết luận A2 giờ có n=3

Trong lúc Codex chạy I7 (seed=1 cho B và C, khoá GPU), chạy nốt J1/J3/J2/J4 cho
nhánh C — `sed_polyphonic_20260924T021958Z` đã có `postproc.json`/`evaluation.json`
từ I4, không tranh chấp gì với I7 (chạy trên run mới, thư mục khác hẳn).

**A2 giờ có bằng chứng từ 3 nhánh độc lập, không còn là quan sát của một mô
hình:** per-class dev→test A −66% → B −38.7% → C **−28.6%** — giảm dần đúng
hướng "model tốt hơn thì overfit đỡ hơn", nhưng **không về 0**. Global luôn ổn
định và ở phía ngược lại: A −18% → B −1.3% → C **+0.7%** (test tốt hơn dev).
Đây là bằng chứng đủ chắc để khẳng định: per-class θ có đóng góp overfit dev
thật, mang tính hệ thống của thiết kế (21 bậc tự do trên 142 recording dev),
không phải nhiễu của một run cụ thể — phải vào Hạn chế báo cáo cuối nguyên
văn, không diễn giải thành "chỉ nhánh yếu mới bị".

**A3 với n=3 lại cho kết luận ngược lại — không có hiệu ứng hệ thống nào:** Δ
tổng hợp A +0.0025, B +0.0035, C **−0.0015** — quá nhỏ và đổi dấu, không đủ để
khẳng định median filter giúp hay hại. `glass_breaking` (lớp ADR-0003 nêu đích
danh) chỉ có hiệu ứng lớn ở nhánh A (model gần như đoán ngẫu nhiên); ở B/C
median filter không đổi gì (Δ=0.0000) — giả thuyết hợp lý nhất: ở model tốt
hơn, các đoạn dự đoán glass_breaking đã đủ dài để không bao giờ chạm điều kiện
lọc, nên câu hỏi ban đầu của ADR-0003 hoá ra không áp dụng khi model đã học
đủ tốt.

Wiring verify (J2/J4) trên nhánh C: 0/142 anomaly, `document_builder` 0 lỗi —
cộng dồn 426 recording thật qua cả ba nhánh không phát sinh lỗi mới. Test
suite 337 → **338 pass**, ruff sạch. Không đụng GPU, không đụng run Codex
đang dùng cho I7.

### 2026-09-24 — Trong lúc Codex train nhánh B/C (I1-I7), làm song song A2 + verify W5 thật; sửa 1 bug thật ở grounding

Codex nhận I1-I7 (train + đánh giá nhánh B/C, tính RQ1). Trong lúc đó, làm hai
việc **không cần GPU**, không chạm file Codex đang giữ:

1. **J1 — Ablation A2 cho nhánh A** (evaluation_protocol §2.4).
   `threshold_ablation.json` mới có θ của cả hai chế độ, chưa có F1 tổng hợp đa
   lớp **đồng thời** cho per-class (H2 chỉ tối ưu từng lớp độc lập). Viết
   `scripts/report_threshold_ablation.py`, dùng lại priors/θ đã đóng băng,
   không sửa `postproc.json`. Kết quả trên nhánh A: **per-class overfit dev rõ
   rệt** — dev→test global −18% (0.0456→0.0372), per-class −66%
   (0.0644→0.0220). Đúng cảnh báo của §2.4; không đổi lại postproc chính thức,
   chỉ ghi vào hạn chế.

2. **J2 — verify wiring caption+grounding thật trên nhánh A** (chuẩn bị trước
   W5, cùng mẫu hình G2/H1/H2/H3 tuần trước). Viết `scripts/generate_captions.py`
   chạy pipeline `process_recordings` → `canonicalize_timeline` →
   `TemplateCaptioner` → `evaluate_grounding` (G1-G3) trên **142 recording,
   1,256 event thật** của test set nhánh A — thứ mà `test_captioning_foundation.py`
   chưa từng làm (mọi fixture chỉ có đúng 1 event/timeline).

   **Bắt được 1 bug thật ngay lần chạy đầu**: `_temporal_order` trong
   `ml/evaluation/grounding.py` dùng `{class_id: onset}` — một dict thường,
   nên khi một lớp xuất hiện ≥2 lần trong timeline (rất phổ biến ở dự đoán
   polyphonic thật), chỉ onset của **lần xuất hiện cuối** sống sót, làm sai
   `temporal_order_accuracy` cho mọi mention của lớp đó. **91/142 (64%)**
   recording bị ảnh hưởng — precision/recall/coverage vẫn đúng 1.0, chỉ riêng
   order sai. Sửa: mỗi mention văn bản claim onset **chưa bị claim, sớm nhất**
   của đúng lớp theo thứ tự xuất hiện trong text, thay vì tra một giá trị duy
   nhất theo lớp. Thêm 2 test khoá lại (lặp lớp đúng thứ tự phải ra 1.0; mention
   nhiều hơn số event thật phải ra 0.0, không được "vô tình đúng"). Sau sửa:
   0/142 anomaly.

Đây là bug thứ 5 trong chuỗi "code chỉ có test fixture cô lập, chưa từng chạy
trên dữ liệu thật" của tuần này (sau 4 lỗi ở G2/H1/H2) — cùng nguyên nhân gốc:
fixture tối giản (1 event) không đại diện cho input thật (polyphonic, nhiều
event cùng lớp). Test suite 314 → 332 pass, ruff sạch. Không đụng GPU,
không đụng file `ml/runs/`, `scripts/train_sed.py`,
`scripts/{sweep_threshold,evaluate_run}.py` mà Codex đang chạy song song.

**Tiếp** — J3: ablation A3 (ADR-0003: "median filter có làm mất event ngắn
như `glass_breaking` không?"). So `median_w` đóng băng vs `median_w=1` (không
lọc) trên test nhánh A, giữ nguyên θ/duration prior khác. Kết quả: tổng hợp
lọc nhỉnh hơn (+0.0025); `glass_breaking` cụ thể — lọc **tốt hơn** hẳn (0.0556
vs 0.0227), ngược lại lo ngại ban đầu của ADR-0003. Nhưng nhánh A quá yếu (đa
số 21 lớp có F1=0 vì mới scratch 8 epoch) nên kết luận **chưa đại diện** — ghi
rõ trong report, phải chạy lại trên B/C trước khi đưa vào báo cáo cuối.

Trong lúc đó Codex báo I1 (nhánh B) xong thật: `sed_polyphonic_20260924T015736Z`,
`complete=true`, test frame macro-F1 **0.5850** — đúng hướng kỳ vọng so với
nhánh A scratch. Test suite 332 → **336 pass**, ruff sạch.

### 2026-09-23 (tiếp) — D1–D6/E1–E4 xong toàn bộ; verify pipeline W3.4–W4.4 thật, sửa 4 lỗi

Trong lúc Codex đóng nốt D4/D6/E1–E4 (đều xong, đã verify độc lập: D4 chọn
λ_cons=0.5 qua guardrail, trùng khít số D1 — bằng chứng chéo tái lập tốt),
làm song song hai task chuẩn bị trước cho W3–W4 (G2, H1–H3) rồi **verify bằng
cách chạy thật**, không chỉ đọc code:

1. **G2** — `collect_predictions()` trong `ml/training/sed.py`, wire vào
   `train_sed.py` để ghi `predictions/{dev,test}.npz`. Verify: train nhánh A
   thật 1 epoch, load lại NPZ, khớp 137/142 recording đúng split.

2. **H1** — cài `sed_eval`/`psds_eval` (chưa từng được pin dù code báo lỗi nói
   vậy), smoke-test runtime thật thay vì chỉ `pip install`. Tìm và sửa 2 lỗi
   thật: `psds_eval` 0.5.3 gọi `int(np.argwhere(...))` — numpy 2.x không cho
   `int()` mảng `ndim>0` dù `size==1`, vỡ ở **mọi** lần chạy PSDS thật vì
   `max_efpr=100` luôn ngoài phạm vi FPR quan sát (không phải lỗi fixture, lặp
   lại giống hệt trên 3 fixture độc lập trước khi kết luận là lỗi thư viện).
   Vá bằng bản sao trung thực của `_auc`, chỉ đổi `.item()`. Bug thứ hai: code
   tự viết `psds_score()` gọi `float(namedtuple)` — luôn `TypeError`, chưa
   từng chạy thật từ lúc viết.

3. **H3** — bật Docker daemon, `docker compose up` thật với
   `pgvector/pgvector:pg16`, chạy `001_event_store.sql` qua container, xác
   nhận `pgvector` hoạt động bằng insert vector 1024-dim + truy vấn cosine
   distance — không dừng ở "tạo bảng được".

4. **H2** — viết `scripts/sweep_threshold.py` + `scripts/evaluate_run.py`.
   Smoke-test end-to-end thật (không phải unit test cô lập) lộ ra 2 lỗi thiết
   kế nữa: `event_based_f1` **chưa từng được test với >1 recording** —
   `sed_eval.EventBasedMetrics.evaluate()` raise `ValueError` khi một lời gọi
   trộn nhiều file (mọi test trước đó chỉ dùng fixture 1 recording); và PSDS
   ban đầu chỉ dùng **đúng một** operating point (θ đã đóng băng cho
   event-based F1) thay vì quét cả dải như evaluation_protocol §3.1 đòi hỏi
   ("hiệu năng trên toàn dải operating point") — sửa bằng cách quét lại
   `DEFAULT_THRESHOLD_GRID`.

   **Một phát hiện hiệu năng đáng kể**, tìm bằng đo trực tiếp thay vì đoán:
   `sweep_per_class_thresholds` (code cũ, đã test từ trước) gọi
   `process_recordings` xử lý **cả 21 lớp** ở mỗi lần thử một ngưỡng, dù 20
   lớp còn lại đã bị suppress về threshold=1.0. Đo: 4.26 giây/lần × 399 lần
   (21 lớp × 19 ngưỡng) ≈ **30 phút** cho một sweep duy nhất. Thêm tham số
   `only_classes` vào `probabilities_to_events`/`process_recordings` để chỉ
   tính đúng lớp đang quét — xác nhận bằng test kết quả giống hệt trước/sau,
   giảm còn 0.225 giây/lần (**20×**). Sweep thật sau đó chạy xong **6 phút 33
   giây** thay vì phải chờ hơn một giờ.

**Bài học lặp lại của phiên này:** cả bốn lỗi trên đều là code **chưa từng
được chạy thật** (chỉ có test cô lập hoặc chưa cài dependency) — đúng mẫu hình
đã thấy ở `train_classifier.py` (ADR-0019), checkpoint quên `--checkpoint`, và
namespace `dev`/`validation`. Smoke-test end-to-end trên dữ liệu thật, dù chỉ
1 epoch CPU, tiếp tục là cách rẻ nhất để bắt lỗi trước khi giao Codex chạy thật
trên nhánh B/C.

Test suite 285 → **314 pass**, ruff sạch. Không commit số giả — run smoke-test
throwaway đã xoá sau khi verify.

### 2026-09-23 (tiếp) — Chuẩn bị trước kiến trúc SED nhánh B/C (W3), trước khi D-series xong

Rà `scripts/train_sed.py` trước khi Codex chạm tới W3, thay vì chờ phát hiện lúc
đã chặn (đúng mẫu hình đã lặp ở C1/D4/D1 tuần này). Phát hiện script hiện tại
**không có đường nào cắm PANNs vào** mà không tự đoán: `SoundEventDetector`
luôn dùng `AudioEncoder` mặc định, feature set hardcode `logmel_v1`/50fps,
`window_frames`/`hop_frames` gắn với fps đó, và chưa phân biệt cách nạp trọng số
giữa nhánh B (AudioSet trực tiếp) và nhánh C (qua checkpoint D1).

Chốt ADR-0020: `--encoder {audio,panns}` + `--audioset-checkpoint`/
`--datasec-checkpoint`; cùng cửa sổ 10s/5s **theo giây** giữa các nhánh (nhánh
`panns` ở 100fps thật đo B3 cần window_frames=1000/hop=500, không phải giữ 500/250
cũ đổi nghĩa thành 5s). Điểm tinh tế nhất: **nhánh C không cần truyền
`normalization_path`** — `input_mean`/`input_std` là buffer nằm trong chính
state_dict của checkpoint D1, `load_classifier_encoder` tự mang theo. Nhánh B
thì ngược lại, cần chuẩn hoá riêng tính từ train DataSED (chưa từng đo) — thêm
task **F2** vào board, độc lập hoàn toàn với D2-D6, Codex có thể làm ngay.

### 2026-09-23 — W3: prediction, post-processing và reproducibility

Thêm contract NPZ nguyên tử cho logits/targets/mask/recording/time metadata với
SHA-256 và kiểm đúng 21 `polyphonic_class_ids`; thêm chuyển frame→event, median
filter, duration prior train-only, threshold sweep dev-only và schema
`postproc.json`; nâng run manifest lên v2 với seed evidence, git revision,
data/split/taxonomy/feature/postproc hash và policy chặn final measurement khi
run dirty/provisional/incomplete. Targeted tests từng nhánh pass và Ruff pass.
Chưa tạo logits, threshold, prior hay metric thật trước khi D3/D4 freeze.

### 2026-09-23 — W2: nền tảng DataSEC và PANNs

Triển khai các phần W2 không cần kết quả D4: loader phân cấp DataSEC (22 coarse,
28 subclass) và class-balanced sampler; encoder/classifier CNN14-compatible với
chính sách batch an toàn cho 8 GB VRAM; cùng `logmel_panns_v1` (32 kHz, 64 mel,
50 fps) theo config. Test model và log-mel pass; test loader bị chặn bởi lỗi
khởi tạo PyTorch cấp hệ điều hành `0x8007000e` trong môi trường hiện tại. Chưa
train, chưa sinh checkpoint hay metric trước khi D3/D4 freeze.

### 2026-09-23 — W4–W6: nền tảng đánh giá, caption và retrieval

Thêm adapter chuẩn cho `sed_eval`/`psds_eval`, bootstrap CI theo recording và
phân tích lỗi SED; timeline canonicalizer, lexicon 22 lớp + lexicon cấm,
template captioner và grounding metrics G1–G3; migration PostgreSQL/pgvector,
document builder, bốn temporal predicate và query set deterministic 100 câu.
Fixture tests ba nhánh pass 11 test. Dependency metric tùy chọn và database
chưa chạy trong môi trường này; không tạo số liệu nghiên cứu.

### 2026-09-23 — W1: contract, CI và tài liệu độc lập

Hoàn tất song song ba hạng mục không phụ thuộc D3: sáu JSON Schema trung lập
framework trong `contracts/` (recording, event, timeline, inference response,
retrieval result, run manifest), kèm 13 test bằng Draft 2020-12; CI GitHub
Actions chạy Ruff, pytest và guard AST/grep cấm `services/api` import `torch`;
và cập nhật `TRAINING_OPS_PLAN.md` cùng `annotation_guideline.md` về preflight,
ranh giới test, lineage và bất biến annotation. Xác minh độc lập: 14 test
(contracts + API boundary) pass và Ruff trên phạm vi mới pass. Full suite chưa
nghiệm thu trong block này vì fingerprint D3 đang được Claude Code sửa song song
và môi trường hiện không tạo được thư mục `%TEMP%` của pytest.

### 2026-09-22 — Viết lại hệ thống tài liệu

Tài liệu bản đầu (1,133 dòng) bị đánh giá là mơ hồ. Viết lại theo mức chi tiết
của dự án tiền nhiệm, nhưng **không copy scope**: bỏ toàn bộ bộ máy gán nhãn thủ
công (Scaper, gold set gán mù, kappa, ngân sách công người) vì DataSEC/DataSED có
annotation công bố; bỏ risk scoring và alert service vì ADR-0001 cấm tuyên bố
khẩn cấp.

Đã viết lại: `SYSTEM.md` 180→1,584, `taxonomy.md` 103→554, `DATA_PLAN.md`
141→578, `evaluation_protocol.md` 114→389, và `CLAUDE.md` (mới).

### 2026-09-22 — Phase 1: xác minh archive và git baseline

**Git.** Repo trước đó chưa có commit nào. Tạo `c9ccbc6` (scaffold, 98 file) và
`3c80110` (archive audit). Trước đó mọi run manifest ghi `git.revision: "HEAD"`
với `dirty: true`, tức không tái lập được.

**DataSEC đã tải xong** — trái với STATUS cũ ghi "đang chạy". Archive
6,414,663,316 byte khớp đúng byte, MD5 `29fa9b8cc84cfa69aa4e5e674e780383` khớp,
verify hết 10.3 s.

**Viết `ml/dataops/archive_audit.py`** thay vì chạy lệnh rời rồi chép số. Audit
đọc central directory của ZIP nên rẻ, chạy được *trước* giải nén — đúng vai trò
cổng D0/D1. Hỗ trợ hai kiểu layout nhãn: cây thư mục (DataSEC) và bảng annotation
(DataSED).

**Cổng taxonomy PASS.** `docs/taxonomy.md` §3 tự đặt điều kiện phải xác minh
subclass từ archive. Kết quả: **22/22 coarse class ánh xạ được, 10/10 nhóm
subclass khớp chính xác (28 subclass), 0 nhãn ngoài taxonomy.** Bảng subclass
trong docs là đúng.

**Ba phát hiện làm đổi thiết kế:**

1. **Imbalance 38:1.** `voices` 1,900 (37.6%) + `music` 1,001 (19.8%) = 57.5%
   DataSEC. Pretraining không cân bằng sẽ học chủ yếu phân biệt nói với nhạc →
   ADR-0002 yêu cầu class-balanced sampling.
2. **4 subclass dưới 25 file** (`Crickets` 20, `Olive shaker` 20, `Magpies` 21,
   `Lawn mower` 21). Với 70/15/15 thì test chỉ 3–4 mẫu → metric per-subclass vô
   nghĩa. `evaluation_protocol.md` §4 quy định báo số tuyệt đối thay vì tỷ lệ.
3. **Không archive nào chứa LICENSE/README.** License `cc-by-nc-sa-4.0` chỉ lấy
   được từ Zenodo record. `SA` nghĩa là checkpoint nếu công bố phải cùng license,
   không được MIT/Apache. Đã sửa `DATA_PLAN.md` §2–§3 vốn giả định sai.

**Rủi ro R1 nâng mức lên CAO:** hai dataset cùng 6 tác giả, cùng miền, công bố
cách nhau 4 tháng. Cổng D3 không phải thủ tục mà là rủi ro leakage thật của toàn
bộ RQ1.

**Một lỗi test bắt được.** `--skip-md5` làm verdict **luôn** trả `fail_checksum`
vì `md5_actual` bị gán `"(skipped)"` rồi so với giá trị mong đợi. Sửa thành
`str | None` và thêm verdict riêng `pass_unverified_md5`, để một lần bỏ qua
checksum không bao giờ đọc thành `pass`.

### 2026-09-23 — Cổng D3 chạy xong; ba lỗi phương pháp bị đo ra

**Kết quả chính: DataSEC và DataSED **có** chung bản ghi nguồn.** Ba cặp đạt
`duplicate`, hai trong đó similarity **1.000000** trên 35 s và 13 s chồng lấp:
`Sirens-0046`↔`S-0233`, `Sirens-0067`↔`S-0211`, và `Train-0012`↔`S-0213` (0.9548/31 s).
Similarity tuyệt đối trên 35 giây không phải trùng hợp — clip DataSEC là trích
đoạn của recording DataSED. Rủi ro R1 được xác nhận bằng đo, không còn là giả định.

Dải báo động hiện là `clean` (0/5,048) nhưng **chưa kết luận được**: luật loại
trừ xuyên dataset cần split, mà split phải sinh sau D3. Còn 35 quyết định của
người đang treo.

**Ba lỗi phương pháp, cả ba đều chỉ lộ ra khi chạy trên dữ liệu thật:**

1. **Fingerprint như đặc tả không phân biệt được gì.** Hiệu chuẩn lần đầu: 52.6%
   cặp ngẫu nhiên khác nhãn vượt ngưỡng review, negative max 0.983 còn cao hơn
   positive min. Hai nguyên nhân: `C0` phụ thuộc gain chi phối cosine, và thiếu
   chuẩn hoá theo thống kê corpus. Sau khi sửa: positive min 1.0000, negative max
   0.9205, 0/5,000 vượt 0.95. Ngưỡng 0.95/0.85 của DATA_PLAN là đúng; cách đo
   khoảng cách mới là chỗ sai. → ADR-0007.

2. **Gom cạnh `review` vào nhóm tạo một thành phần 2,310 file** (2,200 DataSEC +
   110 DataSED) nối bằng đúng ngưỡng yếu nhất 0.850. Chaining của single-linkage.
   Và gom cạnh review chính là "xử lý tự động" mà DATA_PLAN §7.3 cấm — cài đúng
   chữ nhưng vi phạm tinh thần ở một tầng khác. Giờ chỉ union cạnh `duplicate`.

3. **44,915 cặp `review` là cổng không chạy được.** Nguyên nhân là bài toán so
   sánh bội: FPR 0.22% mỗi cặp × 16.6 triệu cặp ≈ 36,000 dương tính giả. Cột
   `overlap` tách hai quần thể dứt khoát — mọi dải dưới 0.95 có median overlap
   **đúng 1.0 giây**, trong khi ba cặp thật có 35/13/31 giây. Ngưỡng giờ phụ
   thuộc overlap, và review nội bộ thành ràng buộc "cùng split" thay vì quyết
   định xoá. Hàng đợi người: **44,915 → 35**. → ADR-0009.

**Một lỗi thiết kế tự bắt được:** `regroup` ban đầu tin vào `verdict` đã lưu
trong cache, nên đổi ngưỡng xong vẫn ra kết quả cũ. Cache giờ chỉ giữ số đo;
verdict tính lại mỗi lần.

**Sửa sự thật trong tài liệu:** DataSEC là **44.1 kHz** chứ không phải 16 kHz như
DATA_PLAN §7.2 ghi. T2 **không** bắt được đổi bit-depth (49.5% mẫu lệch 1 LSB,
hệ thống ở tầng libsndfile) — chính là ví dụ DATA_PLAN dùng để biện minh cho T2.
Trên hai dataset này T2 tìm được đúng 24 cặp, bằng hệt T1, tức là một tầng rỗng.

**Chốt tỉ lệ split 60/20/20** (ADR-0008): code, split candidate và lập luận
"dev 142" của ADR-0003 đều đã là 60/20/20; chỉ một bảng trong DATA_PLAN ghi
70/15/15 mà không có ADR nào đứng sau.

### 2026-09-23 (tiếp) — D4 chạy xong; hai lỗi lệch namespace suýt cho kết quả sai

**Split sinh lại sau D3: 438/137/142**, sha256 `d2924a5e45c2b271…`. Khoá nhóm giờ
hợp nhất ba nguồn — `content_sha256`, `duplicate_groups.csv`, và
`split_cohesion_pairs.csv` — nên vi phạm kiểm 3 **không thể xảy ra** thay vì bị
phát hiện sau. 687 nhóm, cụm lớn nhất 4 recording (0.6%).

**Hai lỗi lệch namespace `file_id`, cùng một gốc, suýt cho kết quả sai:**

Split lưu `recording_id` (`S-0233`), cổng D3 lưu `file_id`
(`datased:<đường dẫn>.wav`). Ghép `f"datased:{recording_id}"` cho ra khoá không
khớp gì. Hậu quả không phải crash — mà là **mọi phép giao thành rỗng, và cổng
giao rỗng thì luôn báo pass**:

1. `create_splits` bỏ qua toàn bộ ràng buộc D3, vẫn ra split trông hợp lý
   (largest group = 2 thay vì 4).
2. `apply_cross_exclusions` báo **"0 clip rò rỉ"** trong khi `S-0233` nằm ở
   validation và trùng similarity **1.000000** với `Sirens-0046.wav`. Đúng thứ
   rò rỉ mà cả cổng D3 tồn tại để chặn.

Phát hiện được là nhờ đối chiếu tay `S-0233 -> validation` với báo cáo "0 rò rỉ".
Đã thêm guard raise ở cả `build_leakage_groups` và `apply_cross_exclusions`: nếu
một dataset có ràng buộc nhưng **không khớp được item nào**, đó là lỗi tên chứ
không phải dữ liệu sạch.

**Kết quả cuối sau khi sửa:** 1 clip pretraining bị loại
(`DATASEC/Sirens and alarms/Sirens/Sirens-0046.wav`), tỷ lệ 0.0198% → dải
**`minor`**: loại, ghi số vào báo cáo, **RQ1 vẫn hợp lệ**.

**Cổng D4: 5/5 PASS, và đã chứng minh không rỗng** — bỏ exclusion ra thì kiểm 5
FAIL, gọi đúng tên `Sirens-0046.wav` và `dup-0063` chạm validation. Sau hai lần
bị pass rỗng lừa, một cổng báo PASS mà không chứng minh được nó chạm dữ liệu thì
không đáng tin.

**Việc còn lại của người:** 35 cặp xuyên dataset ở dải review. Đã sinh phiếu
`data/manifests/review_worksheet.csv` kèm hướng dẫn nghe và lệnh `ffplay` sẵn cho
từng cặp. `unsure` được xử lý thận trọng như `duplicate`.

### 2026-09-23 (tiếp) — Duyệt tay xong; quan sát của người mở ra phát hiện lớn hơn

**Duyệt 35 cặp:** 10 `duplicate`, 1 `unsure`, 24 `distinct` (`human:patphh`).
Rò rỉ cuối: **11 clip DataSEC / 5,048 = 0.2179%** → dải **`minor`**: loại, ghi số
vào báo cáo, **RQ1 vẫn hợp lệ**. D4 pass 5/5.

**Quan sát của người duyệt dẫn tới phát hiện quan trọng nhất trong ngày.** Báo
rằng phần lớn cặp sai có audio 1 là nhạc, audio 2 là tiếng trực thăng *có một
giọng nói lặp đi lặp lại*. Truy ra:

- **20/24 cặp sai (83%) chỉ dính hai recording `S-0606` và `S-0622`** — mà hai
  file này byte-identical với nhau.
- Chú giải của nó: `propeller_aircrafts` 0.32-25.23 s phủ gần hết, cộng **4 event
  `voices` cách nhau đều 6.6-7.0 s**, mỗi event khoảng 1 s. Đó là một giọng lặp
  tuần hoàn, không phải hội thoại. Cấu trúc tuần hoàn trên nền băng rộng chính là
  thứ làm fingerprint nhầm với nhạc.

**Từ đó phát hiện DataSED có 8 cặp recording byte-identical được chú giải độc lập
hai lần** - một phép đo agreement có sẵn, không tốn công gán nhãn:

| | |
|---|---:|
| Biên nằm trong collar 0.2 s | **67 / 94** |
| Lệch biên lớn nhất | **12.72 s** (`S-0289`/`S-0500`, một event `jet_aircrafts`) |
| Cặp bất đồng lớp hoặc số event | **2 / 8** |

Hai ca bất đồng lớp là bằng chứng trực tiếp về cặp dễ nhầm, lấy từ **ground
truth** chứ không từ ma trận nhầm của model:
`lawn_mower_brush_cutter_olive_shaker` và `propeller_aircrafts` (S-0397/S-0585,
lệch cả ba lần xuất hiện), và `vacuum_cleaner_fan_hairdryer` với
`lawn_mower_brush_cutter_olive_shaker` (S-0062/S-0198).

**Hệ quả đã ghi vào `evaluation_protocol.md`:** collar 0.2 s **chặt hơn độ chính
xác của chính nhãn**. Cải thiện nhỏ hơn mức bất đồng này không phân biệt được với
nhiễu nhãn và không được tuyên bố. Cỡ mẫu 8 cặp - là tín hiệu cảnh báo, không
phải nghiên cứu agreement, và phải báo cáo đúng như vậy.

**Một lỗi công cụ:** Excel trên Windows tiếng Việt lưu lại phiếu duyệt bằng
cp1252, gây `UnicodeDecodeError` và **mất dấu 29/35 ghi chú**. Trình đọc giờ thử
lần lượt utf-8-sig, utf-8, cp1252, latin-1 và cảnh báo số ô mất ký tự. Quyết định
không bị ảnh hưởng (toàn ASCII), nhưng ghi chú đi vào phụ lục thì nên viết lại.

### 2026-09-23 (tiếp) — Nhật ký duyệt hoàn chỉnh, đối chứng được với ground truth

Phiếu duyệt đã lưu lại bằng UTF-8, **0 ghi chú mất dấu**. Quyết định không đổi
(10 `duplicate` / 1 `unsure` / 24 `distinct`), nên mọi số phía sau giữ nguyên:
rò rỉ 11 clip = 0.2179%, dải `minor`, D4 pass 5/5.

`scripts.report_duplicates` giờ đọc thẳng phiếu và xuất **nhật ký quyết định**
đầy đủ 35 dòng kèm ghi chú — vật liệu phụ lục. Trước đó báo cáo vẫn in "35 cặp
chưa có quyết định" vì nó đọc số từ hàng đợi chứ không đọc phiếu.

**Ghi chú của người duyệt khớp ground truth ở mọi ca kiểm được**, nên phần duyệt
tay này có thể dẫn trong báo cáo như một bước có kiểm chứng, không phải một khâu
tin vào lời khai:

| Ghi chú | Chú giải DataSED |
|---|---|
| `S-0323` "siren" | `sirens_and_alarms` 1.06-56.38 |
| `S-0089` "tiếng người nói chuyện và noise quạt" | `voices` 0-38.63 + `vacuum_cleaner_fan_hairdryer` 5.68-17.76 |
| `S-0594` (2 cặp `duplicate` với Helicopters) | 3 event `propeller_aircrafts` |

7 cặp `duplicate` còn để trống ghi chú (`rev-003`, `004`, `006`, `011`, `022`,
`029`, `035`). Không chặn gì; nêu ra để phụ lục biết chỗ còn thiếu lý do.

**Một số báo cáo sai đã sửa:** trình đọc báo encoding là `utf-8-sig` cho file
**không có BOM**, vì `utf-8-sig` giải mã được cả hai. Giờ kiểm BOM tường minh nên
tên encoding trong artifact đúng với thứ nằm trên đĩa. Thêm `tests/test_textio.py`.

### 2026-09-23 (tiếp) — Gỡ hai chặn kiến trúc của split DataSEC

Rà đường đi để mở khoá split DataSEC thì lộ ra hai câu hỏi chưa ai trả lời, cả
hai đều không phải lỗi cú pháp.

**DataSEC không có `recording_id`, và cổng D4 đòi có.** `check_leakage` phân giải
khoá split qua `<dataset>_recordings.csv`; DataSEC không có file đó, không có cột
`recording_id`, và đặt tên cột hash là `sha256` chứ không phải `content_sha256`.
Khác biệt phản ánh hai cách công bố: DataSED phát hành *recording* 60 s có
annotation riêng, DataSEC phát hành *clip* rời và **không** cho biết clip nào cắt
từ bản thu nào.

Quyết định: không bịa `recording_id`. Quan hệ nguồn gốc giữa clip DataSEC là thứ
cổng D3 **đã đo** — nó nằm trong `leakage_group`. Thêm một định danh suy đoán bên
cạnh vừa là tuyên bố không có cơ sở, vừa là namespace **thứ ba** trong repo đã hai
lần hỏng vì lệch namespace. Khoá và tên cột giờ khai báo tập trung ở
`ml/dataops/registry.py`; ánh xạ của DataSEC là đồng nhất nhưng vẫn đi qua manifest
để item lạ vỡ tại chỗ thay vì thành một phép giao rỗng ở tầng trên.

**Cổng freeze đọc một con số của dataset khác.** Bản ghi đóng băng ghi
`leaked_pretraining_clips = 11`, nhưng 11 đếm **clip DataSEC** trùng dev/test
DataSED — trong bản ghi của DataSED nó đọc như thể DataSED rò rỉ 11 file.

Thử đặt luật "mọi loại trừ phải vắng mặt khỏi split" thì **split đã đóng băng của
DataSED trượt ngay**: đo được **13/13** dòng `datased:` đang nằm trong split, và
**0/13** vi phạm bất biến cùng `leakage_group`. Tức `exclusions.csv` gộp hai động
từ khác nhau dưới một tên: với benchmark, `exclude_duplicate` nghĩa là *buộc cùng
split* (xoá thì benchmark teo lại); với corpus pretraining, loại trừ nghĩa là
*vắng mặt thật*. Cổng giờ tách luật theo corpus, từ chối kết luận "sạch" trên phép
giao rỗng, và ghi kèm phạm vi cho con số báo động. → ADR-0010.

**Không đụng tới `data-v1.0`:** `check_leakage datased` vẫn 5/5 PASS,
`split_sha256` vẫn `d2924a5e45c2b271…`. Test 218 → **231 pass**, ruff sạch.

### 2026-09-23 (tiếp) — Cổng D4 đọc được nhãn DataSEC, và thôi đọc cứng 21 lớp

Hai chặn còn lại của split DataSEC, cả hai nằm trong kiểm 4 và **không** làm
chương trình vỡ — chúng làm nó trả lời sai.

**Nhãn.** `load_labels` đọc `data/annotations/<dataset>_<mode>_events.csv`; DataSEC
không có file nào như vậy, nhãn nằm ở cây thư mục. Logic suy nhãn đã tồn tại nhưng
nằm trong `ml/datasets/datasec.py`, module `import torch` ở cấp module — mà chính
môi trường này đã một lần không khởi tạo được torch (`0x8007000e`, nhật ký W2). Một
cổng dữ liệu phụ thuộc thứ có thể không nạp được là cổng có thể bị bỏ qua đúng lúc
cần nó nhất. Tách sang `ml/dataops/datasec_labels.py` (vùng torch-free), `datasec.py`
import lại nên không có hai bản logic, và thêm test chạy cổng trong tiến trình con
khẳng định `torch` không nằm trong `sys.modules`.

**Số lớp.** Kiểm phủ đọc cứng `polyphonic_class_ids` = 21. Đúng cho DataSED —
`wind_turbine` ngoài nhãn polyphonic nên đòi nó sẽ làm trượt một split đúng. Sai cho
DataSEC: 22 lớp coarse, lớp nào cũng có clip.

**Đo trước khi chốt có nên đòi cả 28 subclass.** Trên 4,918 clip còn lại sau khi loại
130: **4,457** `leakage_group`, cụm lớn nhất **315 file (6.4%)** — không phải 326, vì
loại trừ đã lấy đi một phần. Và **0/22 coarse, 0/28 subclass** kẹt trong < 3 nhóm.
Không lớp nào *bị buộc* vắng mặt, nên cổng được phép đòi cả hai mức: tập kiểm phủ của
DataSEC là **50** nhãn. Cụm 315 nằm gọn trong bất kỳ split nào ở cả hai tỉ lệ, nên
câu hỏi khả thi của split DataSEC đã có nửa câu trả lời. → ADR-0011.

**Vẫn không đụng `data-v1.0`:** `check_leakage datased` 5/5 PASS, `split_sha256`
giữ nguyên. Test 231 → **242 pass**, ruff sạch.

### 2026-09-23 (tiếp) — Split DataSEC chạy được, và một khối 315 file hoá ra là ảo

**Split DataSEC sinh lần đầu ra 65.2/20.4/14.5** thay vì 70/15/15 đã chốt. Lệch 5
điểm không phải sai số làm tròn: một `leakage_group` **315 file** rơi trọn vào
validation.

**Cụm đó không phải một cụm.** 315 đỉnh nhưng chỉ 1,171 cạnh trên 49,455 cạnh tối
đa — **mật độ 0.024**, trong khi cụm trùng thật phải ≈ 1.0. 70 đỉnh dính vào bằng
đúng **một** cạnh. Và nó trộn bốn lớp: `voices` 259, `music` 42,
`thunder_fireworks_gunshot` 13, `propeller_aircrafts` 1. Một cụm chứa cả tiếng
người lẫn tiếng nổ không phải "cùng một bản thu nguồn".

Đây đúng là lỗi ADR-0009 §2 đã sửa cho cạnh `duplicate` (khối 2,310 file nối bằng
ngưỡng yếu nhất 0.850). Lần đó chỉ sửa `build_groups`; cohesion vẫn union toàn bộ
cạnh `review`, nên **cùng một cơ chế hỏng còn nguyên ở tầng bên cạnh** — chưa ai
nhìn thấy vì DataSED cụm lớn nhất chỉ có 4.

**Ngưỡng không phải chọn tay.** Bỏ cạnh xuyên lớp chỉ làm cụm co 315 → 254;
chaining nằm bên trong `voices` (37.6% DataSEC). Hiệu chuẩn ADR-0007 đã có sẵn con
số cần: negative max = **0.9205** trên 5,000 cặp ngẫu nhiên khác nhãn. Cohesion giờ
đòi `sim ≥ 0.93` — trên mức nhiễu đã đo. Cặp 1,731 → **109**, cụm lớn nhất 315 → **4**.

| | Trước | Sau |
|---|---:|---:|
| Tỉ lệ split DataSEC | 65.2/20.4/14.5 | **69.8/15.1/15.1** |
| Cụm lớn nhất | 315 | **4** |
| Phủ lớp | — | **50/50** nhãn ở cả 3 split |

Subclass hỗ trợ thấp ra đúng như ADR-0006 §4 dự báo: `magpies` 13/3/3, `crickets`
14/3/3, `olive_shaker` 14/3/3, `lawn_mower` 15/3/3 — báo bằng số tuyệt đối.

**`data-v1.0` không sinh lại, và điều đó chứng minh được.** Luật mới chỉ *bỏ* cạnh
nên phân hoạch mới mịn hơn; split thoả nhóm cũ thì tự động thoả nhóm mới. Kiểm trên
split đã đóng băng: 0 vi phạm với cả hai luật, `split_sha256` giữ nguyên.

**Một mìn đã gỡ:** `find_duplicates regroup` gọi `_finalise`, mà hàm đó **ghi đè
`exclusions.csv`** bằng luật nội bộ — chạy nó sẽ xoá sạch 11 quyết định của người
và đặt lại `cross_dataset_exclusions_pending_split`. Thêm action `cohesion` chỉ ghi
đúng một file. → ADR-0012. Test 242 → **245 pass**.

### 2026-09-23 (tiếp) — Split DataSEC đóng băng; CNN14 cắm được vào SED head

**A5/A6 xong.** Cổng D4 chạy được cho DataSEC: kiểm 5 gốc chỉ có nghĩa cho
benchmark (bảo vệ dev/test), nên viết `check_pretraining_exclusions_absent` —
câu hỏi tương ứng cho corpus pretraining là "clip đã loại có vắng mặt". Phá thử:
chèn lại 1 clip đã loại (`Helicopters-0050.wav`) → FAIL đúng file → ADR-0013.
Freeze split DataSEC: `exclusion_policy` xác nhận đúng vai trò — 130/130 phải
vắng mặt, 0 grouped (khác hẳn 13/13 giữ lại của DataSED). Phá thử guard: sửa 1
byte split đã đóng băng → cổng chặn đúng lúc.

**C1 phát hiện một vấn đề sâu hơn đặc tả ban đầu.** Codex đo trực tiếp:
`PannsCNN14Encoder` nén T còn T/64 (pool cả tần số lẫn thời gian 6 lần), trong
khi `SoundEventDetector` cần output đúng T frame để khớp target 50fps. Sửa
`strict=True` một mình sẽ không đủ — đây là vỡ shape loss, không phải tương thích
checkpoint. `SoundEventDetector` giờ nhận `encoder` qua constructor; forward
phục hồi T bằng `interpolate(mode="nearest")` (không dùng linear — mỗi frame đã
pool mang thông tin của ~64 frame gốc, nội suy tuyến tính sẽ bịa ra giá trị
không tồn tại); `PannsCNN14Encoder` guard input < 64 frame với lỗi rõ thay vì để
`avg_pool2d` vỡ khó hiểu; `load_classifier_encoder` kiểm khớp kiểu encoder trước
`strict=True`. **Giới hạn khoa học ghi vào ADR-0014:** phục hồi shape không phục
hồi thông tin — nhánh CNN14 chỉ định vị được ở khối 1.28s, thô hơn collar 0.2s
của evaluation_protocol. Ảnh hưởng thật lên RQ1 (C−B) chưa đo, để lại làm nợ sau
D1. 6 test mới pass.

**Đóng 8 mục `[MỞ]` của Codex**, phần lớn là phản biện đúng chỗ: E1 (thiếu
negative ngắn để hiệu chuẩn — chỉ đo positive không đủ xác nhận ngưỡng), E2
(chưa định nghĩa "lớp tần số cao"), E3 (không có entry point sinh report), E4
(random có ≥3 nghĩa). Cả bốn đã chốt đặc tả đo được, viết vào §6 và ADR-0006 §7
(công thức đóng $k_c/28$ cho baseline parent-consistency). Refill 7 task TODO.

Test 245 → **257 pass**, ruff sạch. `data-v1.0` không bị động tới.

### 2026-09-23 (tiếp) — Hai lỗ hổng kế hoạch phát hiện trước khi giao D1

Trước khi để Codex chạy D1 (train E1), rà lại ADR-0002 thì thấy hai chỗ thiếu.

**Không có task nào lấy checkpoint AudioSet.** ADR-0002 định nghĩa nhánh B/C
đều khởi tạo từ "PANNs CNN14 (AudioSet)", nhưng `ml/models/panns.py` ghi rõ
không tự tải checkpoint, và chưa ai giao việc lấy nó. Nếu D1 chạy thẳng
`PannsCNN14Encoder()` (khởi tạo ngẫu nhiên) rồi train trên DataSEC, kết quả
không phải nhánh C như thiết kế — RQ1 (`C − B`) sẽ so sánh nhầm thứ. Tra cứu
qua WebSearch tìm được nguồn (Kong et al. 2020, Zenodo, CC-BY-4.0) nhưng
**chưa tải/hash để xác minh** — ghi `⚠️ CẦN XÁC MINH` cho từng mục, trạng thái
ADR **Proposed** chứ không phải Accepted, và giao Task F1 cho Codex tải + xác
minh thật, kèm hướng xử lý nếu không tải được (đổi tên nhánh, không âm thầm
coi CNN14-scratch là nhánh B/C). → ADR-0015.

**D4 chưa có kiến trúc, chỉ có mô tả một câu.** "Subclass head + consistency
loss" chưa trả lời: hai head chia sẻ gì, consistency loss tính công thức nào.
Viết `ml/models/hierarchical.py`: một encoder dùng chung, hai head tuyến tính
(22-way coarse, 28-way subclass); consistency loss ép **tổng khối lượng xác
suất** subclass rơi đúng gia đình coarse (không phải chỉ đúng subclass) —
tương ứng trực tiếp với metric "parent-consistency rate" đã định nghĩa ở
ADR-0006 §2, mà CE 28-way một mình không tối ưu cho. 12 lớp coarse không
subclass được loại khỏi cả subclass loss lẫn consistency loss bằng cùng một
mask. → ADR-0016, 8 test pass.

D4 trên board giờ thu hẹp đúng phạm vi còn lại: quét `λ_cons` trên dev và báo
số — kiến trúc không còn là việc của Codex.

Test 257 → **265 pass**, ruff sạch. Board thêm F1 (checkpoint) và G1
(data_inventory.md — số thuần, an toàn cho Codex).

### 2026-09-23 (tiếp) — C2 đo VRAM: `safe_batch_size` sai lệch ~12 lần so với thật

`safe_batch_size` viết từ scaffold ban đầu (chưa đo, chỉ suy đoán) dự đoán
batch **2** cho cửa sổ 10 giây trên GPU 8 GB. Codex đo thật trên RTX 3070
Laptop (8.59 GB): batch **24** ở 10 giây chỉ tốn 5.895 GB; batch 32 tốn
7.739 GB — sát trần nhưng vẫn dưới. Chọn 24 (không phải 32) làm chính sách mới
để còn đệm cho overhead hệ thống. Sai lệch ~12 lần cho thấy suy đoán ban đầu
quá dè dặt tới mức làm hỏng throughput train nếu không đo lại trước W2. C3
(gradient accumulation khi batch < 4) đúng đắn xác định **không áp dụng** —
tiền đề kích hoạt nó không còn đúng sau khi batch thật lớn hơn nhiều.

B4 cũng lộ một khoảng trống: DataSEC chưa từng có `logmel_v1` (chỉ DataSED có
cả hai bộ đặc trưng). Quyết định chuyển B4 sang so sánh trên DataSED thay vì
trích thêm `logmel_v1` cho DataSEC — ADR-0019 vừa loại bỏ hẳn nhánh
`AudioClassifier` từng là lý do duy nhất cần đặc trưng đó cho DataSEC, nên
trích thêm sẽ là công vô ích.

### 2026-09-23 (tiếp) — D1 chạy thật: kết quả tốt, và hai lần tự bắt lỗi của chính mình

Viết lại `scripts/train_classifier.py` xong (ADR-0019), chạy thử 1 epoch để bắt
lỗi sớm thì lộ ra một bug thật: **`validation.loss: NaN`**. Nguyên nhân —
`hierarchical_loss` gọi `cross_entropy(subclass_logits, subclass_target,
ignore_index=-1)` **vô điều kiện**; PyTorch chia tổng loss cho số phần tử hợp
lệ trong chính batch đó, và nếu 100% item một batch thuộc 12 lớp coarse không
subclass thì số chia là 0 → NaN, không phải 0 như trực giác. Validation loader
dùng `shuffle=False` nên các dòng cùng lớp nằm liền kề, làm tình huống này xảy
ra thật ngay ở epoch đầu; train loader dùng `ClassBalancedSampler` nên hiếm
gặp — đây là lý do train loss không lộ bug mà validation lộ ngay. Sửa: chỉ
gọi `cross_entropy` khi `valid.any()`; thêm test khoá lại hành vi
(`ml/models/hierarchical.py`, `tests/test_hierarchical.py`, 11/11 pass).

Chạy full 12 epoch lần đầu **quên truyền `--checkpoint`** — đúng lỗi
[ADR-0015](docs/decisions/ADR-0015-checkpoint-audioset-panns.md) §3 cảnh báo trước:
encoder khởi tạo ngẫu nhiên thay vì AudioSet, kết quả không phải nhánh C như
ADR-0002 định nghĩa. Tự bắt được qua đọc lại `manifest.config.checkpoint_path`
— thấy `null` thay vì đường dẫn thật — trước khi tin bất kỳ con số nào. Xoá
run sai, chạy lại với `artifacts/checkpoints/Cnn14_mAP=0.431.pth` (SHA-256
khớp đúng F1). Một epoch với checkpoint đúng đã vượt cả 12 epoch scratch:
validation coarse macro-F1 0.590 so với 0.487.

**Kết quả D1 cuối** (`ml/runs/classifier_datasec_20260923T121808Z`, 12 epoch,
checkpoint AudioSet, 92.2301% tham số transplant):

| Metric (test) | Giá trị |
|---|---:|
| coarse macro-F1 | **0.8467** |
| subclass macro-F1 (tất cả node) | 0.6266 |
| subclass macro-F1 (n≥10, 5 node) | **0.8453** |
| parent-consistency rate | 0.9526 |

Run đầu tiên có `git.dirty=true` (nhiều thay đổi chưa commit trong phiên) nên
chỉ coi là thăm dò. Sau khi commit (`38c3b7c`), chạy lại đúng cùng lệnh trên
tree sạch: **số ra giống hệt bit-for-bit** — cùng seed `20260922`,
`cudnn.deterministic=True` (đặt trong `seed_everything`), không có nguồn
ngẫu nhiên nào lọt ra ngoài kiểm soát. Đây là bằng chứng gián tiếp cho D2
(seed reproducibility), dù D2 với tư cách một task riêng (train hai lần độc
lập, so checkpoint hash) vẫn chưa chạy. Run `classifier_datasec_20260923T121808Z`
(`git.dirty=false`) là số **khoá chính thức**.

Thêm `scripts/report_classifier_run.py` in lại đúng số từ
`manifest.json`/`metrics.json`/`history.json`, không tính toán lại.

Test 268 → **275 pass**, ruff sạch.

### 2026-09-23 (tiếp) — D1 suýt bị giao cho một script chết từ đầu dự án

Người dùng hỏi "đang làm gì" — nhân đó rà lại đường D1 trước khi Codex chạm
tới, thay vì chờ Codex tự phát hiện. Kiểm `scripts/train_classifier.py`:
**chưa bao giờ chạy được**. Hai file nó đọc — `data/manifests/datasec_clips.csv`
và `data/splits/datasec.csv` — **0 commit nào tạo ra** kể từ scaffold ban đầu
(`c9ccbc6`). `ml/runs/` chỉ có hai run SED, không có run classifier nào —
khớp với việc không ai từng chạy thử.

Ngoài đường dẫn sai còn bốn lớp không tương thích khác: model
(`AudioClassifier`/`AudioEncoder`, không ứng với nhánh nào trong ADR-0002 —
nhánh A train thẳng trên DataSED, không qua bước DataSEC), dataset
(`ClassificationFeatureDataset` trả `(x, label)` — không khớp
`DataSECFeatureDataset` trả `(x, coarse, subclass)` mà D4 cần), split (khoá
`clip_id`, không phải `file_id` như registry đã chốt ở ADR-0010), và feature
(`logmel_v1` 16kHz thay vì `logmel_panns_v1` 32kHz mà CNN14 cần).

Quyết định: viết lại hoàn toàn, không vá. → ADR-0019. Ban đầu đề xuất thêm một
lớp `NormalizedPannsEncoder` bọc ngoài để thay `bn0`, nhưng phát hiện F1 (Codex
làm song song) đã có cơ chế tốt hơn — buffer `input_mean`/`input_std` ngay
trong `PannsCNN14Encoder` — nên rút đề xuất, dùng thẳng cái đã có thay vì viết
trùng. Tự sửa lại ADR ngay khi thấy thực tế tốt hơn dự kiến, không giữ đề xuất
cũ vì đã lỡ viết ra.



Codex báo B1, A4, G1, và phần tải/remap checkpoint của F1 đã xong. Kiểm độc lập
thay vì tin ngay: chạy lại `pytest -q` (267 pass) và `tests/test_panns.py`
riêng (5/5 pass, gồm 2 test remap mới); tính tay 75,493,452/81,853,340 khớp
đúng "92.2301%" đã báo; đối chiếu `docs/data_inventory.md` với
`datasec_split_20260923.md` — chênh lệch từng lớp cộng dồn đúng **130**, khớp
khít số clip bị loại đã biết từ trước. Không tìm thấy số nào bịa hay sai.

**Codex sửa đúng một sai sót của tôi.** ADR-0015 (viết trước đó cùng ngày) ghi
license checkpoint là "CC-BY-4.0 (theo trang Zenodo)" — dựa trên tóm tắt
WebSearch, không đọc trực tiếp trang. Codex tải thật, đọc trực tiếp, và trường
Rights trên Zenodo `3576403` **để trống** — không phải CC-BY-4.0. Đã sửa
ADR-0015: xoá khẳng định sai, ghi `not recorded`, và đổi cách xử lý thành thận
trọng nhất (chỉ dùng nghiên cứu/nội bộ, không công bố lại checkpoint hay bản
fine-tune với license lỏng hơn NC-SA của dữ liệu). Đây đúng ví dụ cụ thể cho
quy tắc CLAUDE.md §5 "không dùng tóm tắt tìm kiếm để báo cáo" — tóm tắt tự tin
nêu một license không tồn tại trên nguồn thật.

F1 còn lại đúng một việc: chuẩn hoá thay `bn0` cần thống kê train DataSEC, chờ
B2. Không đánh ✅ non — Codex giữ đúng kỷ luật "chưa có artifact thì chưa xong".



Codex nhận F1 (tải checkpoint AudioSet), xác minh đúng nguồn (Zenodo `3576403`,
`Cnn14_mAP=0.431.pth`, MD5 `595633ac2d1cac7ef04ebf70e2fee4e4`, 1.4 GB) rồi
**dừng lại thay vì tải xong và load `strict=False` cho qua**: checkpoint gốc có
`spectrogram_extractor`, `logmel_extractor`, `bn0`, `conv_block1…6`, `fc1`,
`fc_audioset`; `PannsCNN14Encoder` trong repo chỉ có `blocks.0…5`. Không phải
lệch tên khoá — là khác kiến trúc ở phạm vi rộng hơn hẳn một khối, và
`strict=True` như F1 yêu cầu ban đầu **không thể** thoả.

Đây đúng tinh thần giao thức: "một task bị Codex bác bỏ có lý do kèm số đo là
một task thành công". Nếu Codex tự ý nới `strict=False`, checkpoint sẽ nạp một
phần ngẫu nhiên (bao nhiêu tuỳ khớp tên khoá tình cờ), và nhánh B/C sẽ mang một
encoder không ai biết chính xác đã pretrain bao nhiêu — âm thầm làm hỏng RQ1 mà
không có dấu hiệu lỗi nào.

**Quyết định:** không viết lại thành faithful full CNN14 (đổi input toàn bộ
pipeline từ log-mel sang waveform thô, chi phí không tương xứng ở tuần 2/8).
Chỉ transplant `conv_block1…6` vào `blocks.0…5` — ánh xạ khoá tường minh,
`strict=True` áp trên **tập con đã remap** chứ không phải cả checkpoint, báo %
tham số transplant thật thay vì giả định. `bn0` bị bỏ có chủ đích, thay bằng
chuẩn hoá thống kê trên tập train DataSEC — ghi rõ đây là xấp xỉ, không phải
tương đương, trong Hạn chế. → ADR-0018.

Kết quả: F1 dùng lại đúng phần tải dở (24,649,728 B, resume bằng `curl -C -`),
kèm hướng dẫn dừng đúng lúc nếu vẫn không tải xong (fallback đổi tên nhánh đã
định sẵn ở ADR-0015 §3, không âm thầm gọi CNN14-scratch là B/C).

### 2026-09-23 (tiếp) — D5 (ECE) chốt đặc tả trước khi Codex chạm tới

Rà tiếp hàng đợi trong lúc Codex làm B1 (song song, không giẫm file): D5 chỉ
ghi "ECE calibration + reliability diagram" — cùng dạng thiếu đặc tả từng chặn
D4 trước ADR-0016. Chốt trước khi thành điểm nghẽn: chỉ hiệu chuẩn head
**coarse** trên DataSEC (subclass có 4 lớp n_test<25 làm ECE ra nhiễu; DataSED
là bài toán đa nhãn theo frame, không khớp ECE cổ điển). Phương pháp temperature
scaling — một tham số, không đổi thứ hạng dự đoán, $T$ chọn trên **dev** rồi
khoá, áp một lần lên test đúng kỷ luật ADR-0003. Báo **hai** ECE (trước/sau),
không tự chỉnh $T$ để ép số giảm nếu hiệu chuẩn không giúp gì. → ADR-0017.

Không viết code cho việc này — đúng nguyên tắc mới ở `AGENT_SYNC.md` §0: Claude
ra đặc tả, Codex triển khai toàn bộ D5.

### 2026-09-23 (chốt) — Đóng băng split, rà soát toàn bộ

**Rà soát một lượt:** 218 test pass, ruff sạch, D4 pass 5/5, và **mọi artifact
nhất quán chéo** — số file trong audit khớp inventory, tổng split khớp 717, hash
split khớp metadata, số exclusion cross khớp alarm, 132 loại trừ nội bộ khớp đúng
số nhóm nội bộ, 0 file_id trùng trong `exclusions.csv`.

**Ba thứ rác đã dọn:**

- `data/manifests/1.csv` — bản xuất Excel hỏng của phiếu duyệt, **cắt cụt** ghi
  chú giữa chừng ("độ l", "audio thứ") và mất `decided_by` ở 3 dòng. Không chứa
  thông tin nào phiếu thật không có. Đã xoá.
- `.test-tmp-prediction-{artifacts,final,integration}/` — rác từ lần chạy
  `pytest --basetemp=` trỏ vào repo. Đã xoá và thêm `.test-tmp-*/` vào `.gitignore`.
- Quét secret trên toàn bộ code: 0 hit. File lớn nhất sẽ commit là
  `datasec_inventory.csv` 1.0 MB — manifest hợp lệ.

**Đóng băng split.** `scripts/freeze_split.py` chỉ cho đóng băng khi D4 pass,
báo cáo D4 **không** phải pass rỗng, loại trừ xuyên dataset đã áp, và **không còn
cặp nào chờ người quyết định**. Ghi `datased_polyphonic.frozen.json`.

Kèm guard ở `check_leakage`: split đã đóng băng mà file đổi thì cổng **từ chối
chạy**. Đã kiểm chứng bằng cách sửa split thật — cổng dừng và in cả hai hash.
Sinh lại split rồi quên chạy lại cổng là cách im lặng nhất để làm hỏng mọi kết
quả phía sau, vì mọi số đã báo cáo đều gắn với đúng một split.
### 2026-09-28 (tối, tiếp) — Frontend natural search và DEMO (ADR-0037)

Frontend đã thêm luồng câu hỏi tự nhiên → `/retrieval/parse` → chip filter sửa được → query; parser lỗi/LLM tắt báo rõ và giữ bộ lọc thủ công. `/api/v1/models/status` được hiển thị, `official=false` có nhãn demo; evidence giữ recording + onset/offset để mở đúng timeline/audio. Script `scripts/report_vi_phrasing_review.py` sinh `vi_phrasing_review_20260928.{md,json}` gồm 38 cụm chờ người dùng duyệt, không sửa lexicon VI. `docs/DEMO.md` ghi lệnh llama.cpp/compose, chỉ dùng TRAIN và rollback v1.

Gate frontend: `npm test` 7 pass; `npm run build` xanh. Gate Python sẽ chạy trước commit. Không mở test split và không thêm số metric.

### 2026-10-02 — S8 phục vụ f2 và W7 7.4

Đã commit parity CUDA f2 (`9523e9f`), xác nhận revision `b49bba6` và 299/299 event trùng khít.
Compose được bổ sung các mount manifest/split/annotation/scripts cần cho parity; build healthy, status
`served_run=sed_ensemble_t2b_20260927T200914Z`, `official=true`. Parity CPU container và E2E S-0016
đã sinh artifact f2; UI đổi model badge khi official=true. Không chạy metric test, không train, không
đổi split/taxonomy/postproc. Cần gate cuối và commit các thay đổi còn lại.

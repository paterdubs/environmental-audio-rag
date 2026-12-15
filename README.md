# Environmental Audio RAG

**Xây dựng hệ thống phát hiện, sinh mô tả và truy vấn sự kiện âm thanh môi trường dựa trên RAG**
*Grounded Environmental Sound Event Detection, Captioning, and RAG-based Retrieval*

Khóa luận tốt nghiệp ngành Khoa học dữ liệu, Trường Đại học Công nghiệp TP.HCM (IUH), khóa 18.

> **Trạng thái: hoàn thành.** Hệ thống chạy được từ đầu đến cuối, mọi số liệu đã khóa và truy
> ngược được tới tệp kết quả trong repo. Bản nộp:
> [báo cáo khóa luận (PDF, 111 trang)](report/Khoa_luan_environmental_audio_rag_ban_gon_v2.pdf),
> [slide bảo vệ](report/slide_bao_ve_hoi_dong_v3.pptx) kèm
> [kịch bản](report/slide/kich_ban_bao_ve_hoi_dong_v3.md), [bản tóm tắt kết quả](report/summary.pdf).

![Tổng quan hệ thống](report/gon_figures/o01_system_overview.png)

---

## Mục lục

1. [Hệ thống làm gì](#1-hệ-thống-làm-gì)
2. [Kết quả chính](#2-kết-quả-chính)
3. [Kiến trúc và công nghệ](#3-kiến-trúc-và-công-nghệ)
4. [Cấu trúc repository](#4-cấu-trúc-repository)
5. [Cài đặt](#5-cài-đặt)
6. [Chạy demo](#6-chạy-demo)
7. [Tái lập kết quả và kiểm thử](#7-tái-lập-kết-quả-và-kiểm-thử)
8. [Dữ liệu và giấy phép](#8-dữ-liệu-và-giấy-phép)
9. [Tài liệu](#9-tài-liệu)
10. [Nhóm thực hiện](#10-nhóm-thực-hiện)

---

## 1. Hệ thống làm gì

Đầu vào là một bản ghi âm thanh môi trường dài (tiếng xe, máy bay, còi, chim, người nói…). Hệ thống:

1. **Phát hiện sự kiện âm thanh** (SED đa âm): mỗi sự kiện có lớp, thời điểm bắt đầu và kết thúc.
2. **Sinh mô tả có căn cứ**: câu mô tả chỉ được nói về các sự kiện có trong dòng thời gian; mỗi lần
   nhắc tới một nguồn âm đều trỏ về một sự kiện cụ thể.
3. **Lưu sự kiện có cấu trúc** vào PostgreSQL + pgvector, kèm vector ngữ nghĩa của mô tả.
4. **Trả lời câu hỏi bằng tiếng Việt hoặc tiếng Anh** (RAG): câu hỏi được tách thành bộ lọc (lớp,
   quan hệ thời gian trước/sau/chồng lấn, thời lượng), truy hồi bản ghi phù hợp và trả lời kèm trích
   dẫn bản ghi + khoảng thời gian; bấm vào trích dẫn là nghe đúng đoạn đó.

```text
audio → SED (B0 + LBR) → dòng thời gian sự kiện → mô tả có căn cứ
      → kho sự kiện (PostgreSQL + pgvector) → truy hồi + câu trả lời có trích dẫn
```

**Phạm vi.** Hệ thống chỉ mô tả nguồn âm quan sát được. Nó không tuyên bố phát hiện tội phạm, ý
định, tình trạng khẩn cấp hay mức nguy hiểm ([ADR-0001](docs/decisions/ADR-0001-scope-and-datasets.md)).

## 2. Kết quả chính

Đánh giá trên tập kiểm tra của DataSED (139 bản ghi có nhãn, 21 lớp đa âm). Tập kiểm tra chỉ được mở
sau khi cấu hình đã chọn và commit trên tập phát triển; ngưỡng, tiền nghiệm thời lượng và mô hình
không bao giờ chọn trên tập kiểm tra ([evaluation protocol](docs/evaluation_protocol.md)).

| Câu hỏi nghiên cứu | Kết quả |
|---|---|
| **RQ1.** Tiền huấn luyện thêm trên DataSEC (clip rời) có giúp SED trên DataSED (bản ghi liên tục)? | **Âm tính.** Tiền huấn luyện AudioSet giúp rõ; thêm DataSEC không tạo khác biệt đo được (C − B micro −0,0029, KTC 95% [−0,0254; +0,0199]). Rò rỉ trùng lặp giữa hai bộ dữ liệu được kiểm soát trước khi đo ([ADR-0021](docs/decisions/ADR-0021-rq1-ket-qua-am-tinh.md)). |
| **RQ2.** Mô tả ràng buộc vào dòng thời gian có ít ảo giác hơn sinh tự do? | Ràng buộc đưa suy diễn bối cảnh, gọi tên quá cụ thể và từ cấm về 0; nhánh có ràng buộc độ phủ bỏ sót 0 sự kiện. So với nhãn gốc, lỗi còn lại đến từ SED chứ không từ bộ sinh. |
| **RQ3.** Lọc cấu trúc + truy hồi vector có tốt hơn từng cách riêng? | Kết hợp thuần thua truy hồi vector khi SED bỏ sót. Chế độ **bổ sung** (backfill) thắng cả hai ở cả bốn kho sự kiện, ví dụ kho B0: nDCG@10 0,500 so với vector 0,458 và kết hợp 0,383 ([ADR-0049](docs/decisions/ADR-0049-rq3-backfill.md)). |

**Phát hiện sự kiện.** Hệ cuối gồm hệ cơ sở **B0** (Frame-MobileNet tiền huấn luyện AudioSet Strong,
tổ hợp 5 mô hình theo fold, suy luận chồng lấn) và **LBR**: bộ tinh chỉnh biên và chấm lại hộp sự kiện
học trên dự đoán ngoài mẫu, không cần huấn luyện lại SED.

| Hệ | F1 theo sự kiện, macro | F1 theo sự kiện, micro |
|---|---:|---:|
| B0 | 0,1366 | 0,1806 |
| B0 + LBR (chính) | **0,2356** | **0,2965** |

Hiệu micro +0,1159, KTC 95% [+0,0741; +0,1593]
([ADR-0045](docs/decisions/ADR-0045-lbr-tinh-chinh-bien-va-cham-lai-box.md)). Demo dùng cấu hình
LBR ưu tiên phát hiện (độ đầy đủ theo giao nhau 0,8203), là cấu hình ứng dụng chứ không phải số chính.

**Hiệu năng demo** (CPU, `docs/measurements/latency_lbrv3_20261123.md`): tải lên + phân tích trung vị
3,89 s cho bản ghi 3–180 s (hệ số thời gian thực trung vị 0,072); truy vấn kết hợp trung vị 0,22 s.

Kết quả âm tính và giới hạn được báo đầy đủ trong Chương 6–7 của báo cáo và
[PAPER_NOTES](docs/PAPER_NOTES.md).

## 3. Kiến trúc và công nghệ

| Tầng | Thành phần | Công nghệ |
|---|---|---|
| Huấn luyện ngoại tuyến | Đặc trưng, SED, LBR, đánh giá | Python, PyTorch, scikit-learn, `sed_eval`, `psds_eval` |
| Suy luận | Dịch vụ SED + LBR, sinh mô tả | FastAPI (`services/inference`) |
| API | Tải lên, dòng thời gian, truy vấn, trạng thái mô hình | FastAPI (`services/api`, không import torch) |
| Kho sự kiện | 7 bảng, lọc thời gian + vector trong một câu SQL | PostgreSQL 16 + pgvector (`db/migrations/`) |
| Truy hồi | Vector đa ngữ Việt–Anh | BGE-M3 (1024 chiều) |
| Tách câu hỏi | Câu hỏi → bộ lọc JSON theo schema | Qwen3.5-9B qua llama.cpp |
| Giao diện | Dòng thời gian, mô tả, hỏi đáp có trích dẫn | React + Vite, Playwright + axe (WCAG 2.2 AA) |
| Triển khai | db, inference, api + giao diện | Docker Compose |

Hợp đồng dữ liệu giữa các tầng là JSON Schema trong [`contracts/`](contracts/). Đặc tả đầy đủ:
[docs/SYSTEM.md](docs/SYSTEM.md).

## 4. Cấu trúc repository

```text
environmental-audio-rag/
├── contracts/     # JSON Schema giữa dữ liệu, mô hình và dịch vụ
├── data/          # manifest, split, nhãn dẫn xuất (audio gốc không nằm trong git)
├── db/            # migration của kho sự kiện
├── docs/          # đặc tả, protocol, 51 ADR, số đo sinh tự động
├── ml/            # datasets, features, models, training, postprocessing, captioning, retrieval, evaluation
├── report/        # báo cáo khóa luận, slide, hình và bảng sinh từ kết quả
├── scripts/       # điểm vào tái lập toàn bộ pipeline
├── services/      # api, inference, frontend
└── tests/         # kiểm thử đơn vị, hợp đồng, tích hợp
```

`ml/runs/`, `artifacts/` (checkpoint, BGE-M3, model LLM) và dữ liệu thô không nằm trong git.

## 5. Cài đặt

Yêu cầu: Python 3.12, Node.js (đã kiểm với bản 24), Docker Desktop; GPU NVIDIA chỉ cần khi huấn luyện.

```bash
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe -m pip install -r requirements-torch.txt --index-url https://download.pytorch.org/whl/cu128
.venv/Scripts/python.exe -m pip install -r requirements-eval.txt       # sed_eval, psds_eval
.venv/Scripts/python.exe -m pip install -r requirements-db.txt         # kho sự kiện
.venv/Scripts/python.exe -m pip install -r requirements-retrieval.txt  # BGE-M3
.venv/Scripts/python.exe -m pip install -r requirements-services.txt   # FastAPI
```

Trên Linux/macOS thay `.venv/Scripts/python.exe` bằng `.venv/bin/python`.

## 6. Chạy demo

Cần các run B0/LBR trong `ml/runs/`, BGE-M3 trong `artifacts/hf/` và model Qwen trong
`artifacts/llm/` (không có trong git). Hướng dẫn đầy đủ: [docs/DEMO.md](docs/DEMO.md).

```powershell
.\scripts\demo_up.ps1      # bật llama.cpp, db, inference, api + giao diện; mở http://127.0.0.1:8088
.\scripts\demo_check.ps1   # kiểm nhanh dịch vụ, model và dữ liệu
.\scripts\demo_down.ps1    # tắt khi xong
```

Thêm `-NoLbr` vào `demo_up.ps1` để phục vụ B0 không có LBR. Kiểm giao diện:
`cd services/frontend && npm ci && npm run e2e` (cần demo đang chạy).

| Dòng thời gian | Hỏi đáp có trích dẫn |
|---|---|
| ![Dòng thời gian](report/gon_figures/f03a_demo_upload_timeline.png) | ![Hỏi đáp](report/gon_figures/f03b_demo_query_evidence.png) |

## 7. Tái lập kết quả và kiểm thử

```bash
.venv/Scripts/python.exe -m pytest -q          # 1375 test
.venv/Scripts/python.exe -m ruff check .
.venv/Scripts/python.exe -m scripts.check_doc_claims     # số trong tài liệu khớp tệp kết quả
.venv/Scripts/python.exe -m scripts.check_doc_links
```

- Quy trình tái lập từ dữ liệu thô đến số trong báo cáo: [docs/REPRODUCE.md](docs/REPRODUCE.md).
- Lệnh hay dùng theo từng giai đoạn: [CLAUDE.md §7](CLAUDE.md).
- Mọi số đo được sinh bằng script vào [docs/measurements/](docs/measurements/); số trong tài liệu được
  kiểm tự động với [docs/claims.yaml](docs/claims.yaml).
- Sổ các lượt đã chạm tập kiểm tra: `docs/measurements/test_ledger_*.md`.

## 8. Dữ liệu và giấy phép

| Bộ dữ liệu | Vai trò | DOI | Số tệp |
|---|---|---|---:|
| DataSEC | Clip sự kiện rời: tiền huấn luyện, phân loại | [10.5281/zenodo.17033970](https://doi.org/10.5281/zenodo.17033970) | 5.048 |
| DataSED | Bản ghi liên tục: SED đa âm, benchmark chính | [10.5281/zenodo.15346092](https://doi.org/10.5281/zenodo.15346092) | 717 |

Tác giả bộ dữ liệu: Fredianelli L., Artuso F., Pompei G., Licitra G., Iannace G., Akbaba A. Cả hai
phát hành theo **CC BY-NC-SA 4.0**: đặc trưng, checkpoint và mô tả sinh từ dữ liệu này nếu công bố
phải cùng giấy phép và không dùng cho mục đích thương mại. Nhãn và metadata dẫn xuất có trong repo:
[data/NOTICE.md](data/NOTICE.md). Mã nguồn bên thứ ba vendor trong `ml/models/external/` giữ giấy
phép gốc (xem `NOTICE.md` trong từng thư mục).

Repo không chứa audio, đặc trưng, checkpoint hay vector index. Tải dữ liệu và kiểm toàn vẹn:
`scripts.data_sources` và `scripts.audit_archive` ([docs/DATA_PLAN.md](docs/DATA_PLAN.md)).

## 9. Tài liệu

| Tài liệu | Nội dung |
|---|---|
| [Báo cáo khóa luận](report/Khoa_luan_environmental_audio_rag_ban_gon_v2.pdf) | Bản nộp, 7 chương + phụ lục |
| [docs/SYSTEM.md](docs/SYSTEM.md) | Đặc tả hệ thống |
| [docs/evaluation_protocol.md](docs/evaluation_protocol.md) | Số nào có nghĩa, số nào không được diễn giải |
| [docs/DATA_PLAN.md](docs/DATA_PLAN.md), [docs/taxonomy.md](docs/taxonomy.md) | Dữ liệu, chống trùng lặp, split; 22 lớp và ranh giới |
| [docs/decisions/](docs/decisions/) | 51 quyết định kiến trúc (ADR) |
| [docs/PAPER_NOTES.md](docs/PAPER_NOTES.md) | Mọi thí nghiệm, kể cả kết quả âm tính, kèm tệp bằng chứng |
| [docs/RELATED_WORK.md](docs/RELATED_WORK.md) | Văn liệu và mức xác minh nguồn |
| [docs/STATUS.md](docs/STATUS.md), [CLAUDE.md](CLAUDE.md) | Trạng thái có bằng chứng, nhật ký tiến độ |

## 10. Nhóm thực hiện

- Phạm Hoàng Phát (22703861)
- Thân Trọng Tính (22665711)
- Giảng viên hướng dẫn: TS. Huỳnh Công Bằng, TS. Nguyễn Minh Hạnh

Lớp KHDL18A, Trường Đại học Công nghiệp TP.HCM.

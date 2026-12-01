# ADR-0051 — Thiết kế lại giao diện demo: sự kiện lên trước, mã máy ra sau

**Status:** Accepted (người dùng duyệt kế hoạch 01/12/2026: frontend + backend nhỏ, ẩn tab tập kiểm tra,
hướng "sổ ghi thiết bị sáng", sửa trực tiếp DOCX bản gọn)
**Date:** 2026-12-01

## Context

Người dùng thấy giao diện demo "cổ lỗ, không thích mắt". Rà soát nội bộ và nghiên cứu văn liệu
(`reports/Thiết kế lại giao diện demo.md`) cho thấy vấn đề là thứ bậc thông tin, không phải công nghệ:

- UUID, chuỗi phiên bản mô hình khoảng 75 ký tự và JSON bộ lọc được trình bày to nhất.
- Mô tả hiện thành một đoạn gạch chân toàn bộ; câu trả lời RAG lặp lại 10 UUID tới ba lần.
- 14/21 màu lớp dưới 3:1 so với nền làn; chữ mờ 3,30:1.
- Lỗi thật: vạch phát không chạy khi mở bản ghi lần đầu (listener gắn trước khi `<audio>` tồn tại;
  tái hiện: âm thanh ở 2,4 s, ô "Vị trí" vẫn 0,0 s), nên lệnh tua từ trích dẫn cũng có thể mất.
- Bốn câu trong báo cáo lệch với mã: "mỗi lớp một dòng", "bấm Câu hỏi để xem bộ lọc",
  "không hiển thị dữ liệu kiểm tra" (có tab Test), "20 bản ghi" (ảnh hiện 32).

## Decision

1. **Giữ kiến trúc, đổi trình bày.** Một trang React, CSS viết tay theo token OKLCH với `light-dark()`,
   không thêm thư viện giao diện. Font Inter Variable + JetBrains Mono Variable (OFL, đóng gói offline).
   Giao diện sáng trước (vì phải in), nút chuyển giao diện tối; một màu nhấn xanh lam chỉ cho tương tác.
2. **Bố cục chữ L ngược.** Thanh trên (trạng thái, huy hiệu mô hình rút gọn, chi tiết hệ thống mở ra
   được), cột trái (tải lên, nguồn, lọc lớp, bản ghi có tên người đọc), khung bản ghi, khung hỏi đáp
   thành cột phải ở màn từ 1360 px.
3. **Dòng thời gian là trung tâm.** Sóng âm tự vẽ (giải mã 8 kHz bằng `OfflineAudioContext`, trang trí),
   thước thời gian tròn có đơn vị, làn gom theo họ lớp, bấm sự kiện là tua và phát, Alt+←/→ nhảy sự kiện,
   bảng sự kiện làm bản tương đương văn bản. Mô tả hiển thị nguyên văn, mỗi câu một dòng bấm được.
4. **Họ lớp chỉ để trình bày.** `ml/configs/class_families.yaml` gom 21 lớp vào 5 họ (động vật, con người,
   giao thông, máy móc, tín hiệu và âm xung); `/api/v1/taxonomy` trả thêm `family`. Tách khỏi
   `taxonomy.yaml` để `taxonomy_sha256` không đổi. Màu mã hóa họ; tên lớp luôn ghi bằng chữ.
   Tên họ không dùng từ chỉ mức nguy hiểm (ADR-0001, ADR-0050).
5. **Danh sách bản ghi có tóm tắt.** `GET /api/v1/recordings` trả `meta.summaries` (số sự kiện, tập lớp)
   để các dòng giữ đúng contract `recording.json`. Không thêm endpoint, không đổi bảng.
6. **Hỏi đáp giữ mọi ràng buộc của ADR-0037/0049.** Phân tích và tìm là hai bước; bộ lọc thành một câu
   ghép từ thẻ sửa được (thêm lớp, đổi chỗ a/b, sửa độ lệch, độ dài); parser lỗi thì mở bộ lọc trống;
   không gửi bộ lọc rỗng; câu trả lời dựng thành thẻ theo bản ghi từ `evidence`/`documents` (văn bản
   `answer` giữ nguyên vì chỉ số RQ3 đọc nó, xem được trong "Xem văn bản câu trả lời gốc"); gần khớp
   ở khu riêng ghi "gần khớp, không thỏa bộ lọc". Câu trả lời mới của câu hỏi cũ bị bỏ khi câu hỏi đổi.
7. **Ẩn tập kiểm tra.** Giao diện chỉ có "Bản tải lên" và "Tập phát triển"; `?corpus=test` rơi về bản
   tải lên. API giữ corpus `test` cho đánh giá.

## Alternatives considered

- shadcn/ui + Tailwind: bị loại vì ra đúng vẻ mặc định cần tránh, viết lại toàn bộ CSS.
- wavesurfer.js 8.1.1 cho sóng âm: tốt nhưng không có ARIA/bàn phím; tự vẽ ~40 dòng đủ cho phần trang trí
  và không làm bảng công nghệ của báo cáo thiếu một hàng.
- Mỗi lớp một màu (21 màu): không bảng màu uy tín nào phân biệt được 21 màu (Carbon 14, Paul Tol 9).
- Sửa `taxonomy.yaml` để thêm họ: bị loại vì đổi `taxonomy_sha256` đã khóa trong freeze.

## Consequences

- API image phải dựng lại (`ml/class_families.py` thêm vào Dockerfile).
- Số dòng mã giao diện tăng; bảng khối lượng của báo cáo là ảnh chụp ngày 24/11 nên không đổi.
- Ảnh báo cáo chụp ở chế độ chụp `?capture=1` (giao diện sáng, 1120 px, ×2) để chữ in khoảng 6 pt.
- Thêm `@axe-core/playwright` (MPL-2.0, chỉ để kiểm) và `e2e/demo.e2e.mjs` chạy tay trên stack đang chạy.

## Verification

- `npm test`: 47 test (bảng màu và token đạt tương phản WCAG ở cả hai giao diện, tách dòng mô tả,
  sửa bộ lọc, thẻ câu trả lời, URL không mở tập kiểm tra, nhãn bản ghi, sóng âm).
- `npm run e2e` trên Compose (LBR V3 `recall_first`): 14/14 — 10 hành vi đã khóa (gồm lỗi vạch phát,
  parser 503, bộ lọc rỗng, câu trả lời muộn) và axe WCAG 2.2 AA ở 4 trạng thái, giao diện sáng và tối.
- `pytest` (1313, có PostgreSQL), `ruff`, `check_doc_links/commands/claims` sạch.

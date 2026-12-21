"""Nội dung chữ của bộ slide v8: tiêu đề mới, ba slide mới, bốn bảng phụ lục.

Mọi số chép từ `report/KHOA_LUAN_v3.pdf`: Bảng 5.1, 5.2, 6.8, 6.11, 7.1, Hình 4.10, 5.2,
5.5, 5.6, 6.7 và mục 6.5, 6.7. Bảng 7.1 là đánh giá của nhóm, chép nguyên văn.
"""

from __future__ import annotations

PART_NAMES = {1: "Tổng quan", 2: "Cơ sở lý thuyết", 3: "Mô hình đề xuất", 4: "Thực nghiệm",
              5: "Kết luận"}

# Tiêu đề mới của các slide giữ lại từ v7; khóa là tên trong derive_v8.V7.
MAIN_TITLES = {
    "metrics": "2.2 ĐỘ ĐO",
    "transfer": "2.3 HỌC CHUYỂN GIAO",
    "data": "3.1 DỮ LIỆU",
    "architecture": "3.2 KIẾN TRÚC TỔNG QUAN",
    "baseline": "3.3 CHỖ HỎNG CỦA HỆ CƠ SỞ",
    "lbr": "3.4 LBR: TINH CHỈNH BIÊN VÀ CHẤM LẠI HỘP",
    "oof": "5.1 SO SÁNH NGOÀI MẪU",
    "test": "5.2 KẾT QUẢ TRÊN TẬP KIỂM TRA",
    "configs": "5.3 LBR CHÍNH VÀ LBR ỨNG DỤNG",
    "questions": "5.4 BA CÂU HỎI NGHIÊN CỨU",
    "conclusion": "5.5 KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN",
}

NEW_SLIDES = {
    "describe": {
        "title": "3.5 SINH MÔ TẢ VÀ TRUY VẤN",
        "lead": "Trong ứng dụng, mô hình ngôn ngữ chỉ dùng để hiểu câu hỏi",
        "caption": "Vẽ lại từ Hình 4.10 của báo cáo",
        "cards": [
            ("Mô tả:", " theo mẫu, gộp theo lớp; kiểm G1–G3"),
            ("Hiểu câu hỏi:", " Qwen3.5-9B → bộ lọc, người dùng sửa được"),
            ("Truy hồi:", " lọc điều kiện, rồi xếp theo nghĩa"),
            ("Trả lời:", " mẫu câu, kèm đoạn thời gian nghe lại"),
        ],
    },
    "deploy": {
        "title": "4.1 KIẾN TRÚC TRIỂN KHAI",
        "lead": "Ứng dụng web chạy trên máy cá nhân, mô hình đã khóa",
        "caption": "Vẽ lại từ Hình 5.2 của báo cáo",
        "cards": [
            ("Docker Compose:", " ba dịch vụ, không cần mạng"),
            ("llama.cpp:", " hiểu câu hỏi ngay trên máy"),
            ("Phân tích trên CPU:", " trung vị 3,89 s, nhanh hơn thời gian thật khoảng 14 lần"),
            ("Truy vấn:", " 0,22 s mỗi câu hỏi"),
        ],
    },
    "interface": {
        "title": "4.2 GIAO DIỆN NGƯỜI DÙNG",
        "lead": "Tải lên: dòng thời gian, mô tả; hỏi: bản ghi kèm đoạn nghe lại",
        "figures": [
            ("gon_figures/f03a_demo_upload_timeline.png", "Hình 5.5 · dòng thời gian và mô tả"),
            ("gon_figures/f03b_demo_query_evidence.png", "Hình 5.6 · câu trả lời kèm bằng chứng"),
        ],
    },
}

# Hộp của sơ đồ kiến trúc (inch): (x, y, w, h, tiêu đề, dòng phụ, nền, viền, màu chữ).
ARCH_BOXES = {
    "user": (0.68, 2.00, 1.86, 0.95, "Người dùng", "trình duyệt", "F2F4F7", "D0D5DD", "344054"),
    "web": (2.88, 2.00, 2.10, 0.95, "Giao diện web", "React, Vite", "E4EAF4", "C5D2E8", "1F3A60"),
    "llama": (0.68, 3.38, 1.86, 1.10, "llama.cpp", "câu hỏi → bộ lọc", "FDE7C7", "B45309",
              "7A3307"),
    "api": (2.88, 3.38, 2.10, 1.10, "Dịch vụ API", "FastAPI, không PyTorch", "475467", "475467",
            "FFFFFF"),
    "infer": (5.25, 3.38, 1.80, 1.10, "Suy luận", "SED, LBR\nBGE-M3", "1F7A4D", "1F7A4D",
              "FFFFFF"),
    "store": (2.88, 4.90, 2.10, 0.95, "Kho sự kiện", "PostgreSQL + pgvector", "2E58A6", "2E58A6",
              "FFFFFF"),
}
ARCH_ARROWS = [
    ("user", "web"), ("web", "api"), ("api", "llama"), ("api", "infer"), ("api", "store"),
]
COMPOSE_FRAME = (2.76, 1.88, 4.39, 4.09)

# Bốn điều kiện thời gian (Hình 4.10): tên, nghĩa, ví dụ, đoạn của a và b theo tỷ lệ bề rộng ô.
PREDICATES = [
    ("before", " · a trước b", "kính vỡ trước tiếng còi", (0.04, 0.38), (0.52, 0.96)),
    ("after", " · a sau b", "tiếng còi sau tiếng kính vỡ", (0.62, 0.96), (0.04, 0.42)),
    ("overlaps", " · a chồng b", "tiếng nói chồng với tiếng máy", (0.04, 0.60),
     (0.40, 0.96)),
    ("within", " · a nằm trong b", "tiếng chim trong lúc có tiếng công trường",
     (0.36, 0.66), (0.04, 0.96)),
]
PREDICATE_AREA = (0.78, 1.98, 6.18, 4.30)
COMPOSE_LABEL = "Docker Compose"

APPENDIX_TABLES = {
    "dcase": {
        "title": "MỐC SO SÁNH DCASE",
        "lead": "Bảng 6.8 · dữ liệu và chỉ số khác nhau nên không so trực tiếp được",
        "widths": [3.6, 3.7, 4.9],
        "aligns": ["l", "l", "l"],
        "size": 14,
        "highlight": [5],
        "rows": [
            ["Bối cảnh", "Chỉ số", "Mốc công bố"],
            ["DCASE 2016 nhiệm vụ 3, ghi âm đời thực",
             "F1 theo sự kiện, chỉ xét thời điểm bắt đầu",
             "0,015 đến 0,081 trên 16 hệ; hệ cơ sở 0,063"],
            ["DCASE 2022 nhiệm vụ 4, DESED", "PSDS-1 / PSDS-2", "Hệ cơ sở 0,315 / 0,543"],
            ["DCASE 2023 nhiệm vụ 4A, DESED", "PSDS-1 / PSDS-2",
             "Hệ cơ sở 0,327 / 0,538; hệ cơ sở có BEATs 0,510 / 0,798"],
            ["DCASE 2023 nhiệm vụ 4B, MAESTRO Real", "F1 micro / macro",
             "Hệ cơ sở 0,7413 / 0,3528"],
            ["Khóa luận (tập kiểm tra, 21 lớp)",
             "F1 theo sự kiện micro / macro; PSDS-1 / PSDS-2",
             "0,2965 / 0,2356 (LBR chính); 0,3061 đến 0,3512 / 0,6116 đến 0,7452"],
        ],
    },
    "parser": {
        "title": "BỘ PHÂN TÍCH CÂU HỎI",
        "lead": "Bảng 6.11 · đầu ra đúng lược đồ ở 240/240 câu",
        "widths": [2.6, 0.9, 1.6, 1.6, 1.8, 1.8, 1.9],
        "aligns": ["l", "r", "r", "r", "r", "r", "r"],
        "size": 16,
        "note": "Lỗi chủ yếu ở điều kiện thời gian (0,767); giao diện cho sửa thẻ bộ lọc",
        "rows": [
            ["Tập", "n", "Hợp lược đồ", "Đúng hoàn toàn", "Độ chính xác theo lớp",
             "Độ đầy đủ theo lớp", "Đúng điều kiện thời gian"],
            ["Câu theo mẫu", "200", "1,0000", "0,8550", "1,0000", "1,0000", "0,7667"],
            ["Câu diễn đạt lại", "40", "1,0000", "0,9250", "0,9836", "1,0000", "1,0000"],
        ],
    },
    "goals": {
        "title": "BẢY MỤC TIÊU VÀ MỨC ĐẠT",
        "lead": "Bảng 7.1 · mức đạt do nhóm đánh giá theo bằng chứng đã nêu",
        "widths": [4.1, 1.9, 6.2],
        "aligns": ["l", "l", "l"],
        "size": 14,
        "highlight": [3],
        "rows": [
            ["Mục tiêu", "Mức đạt", "Ghi chú"],
            ["(1) Dữ liệu có nguồn gốc rõ, tập chia cố định", "Đạt",
             "Kiểm trùng ba tầng, cổng D4 đạt 5/5, tập chia khóa bằng SHA-256"],
            ["(2) Phân loại 22 lớp trên DataSEC", "Đạt", "Macro-F1 0,8466 trên tập kiểm tra"],
            ["(3) SED 21 lớp và tinh chỉnh biên", "Đạt một phần",
             "LBR chính đạt F1 theo sự kiện micro 0,2965, khoảng 51% mức đồng thuận giữa hai "
             "lần gán nhãn; định vị biên vẫn là nút thắt"],
            ["(4) Đo chuyển giao từ DataSEC sang DataSED", "Đạt (kết quả âm tính)",
             "Không có khác biệt đo được với cả hai thế hệ SED"],
            ["(5) Mô tả bám sát sự kiện và đo ảo giác", "Đạt",
             "Không vi phạm so với dự đoán; so với nhãn gốc, lỗi do SED vẫn còn"],
            ["(6) Truy hồi kết hợp lọc và ngữ nghĩa", "Đạt một phần",
             "Chế độ kết hợp thấp hơn chỉ ngữ nghĩa ở ba kho; chế độ bổ sung cao hơn cả hai"],
            ["(7) Ứng dụng web từ đầu đến cuối", "Đạt, có giới hạn",
             "Chạy trên CPU; chưa có đăng nhập, chưa xử lý luồng, chưa thử với người dùng thật"],
        ],
    },
}

# Bảng phụ lục chép nguyên từ báo cáo nên được nhiều chữ hơn slide trình bày (check_style).
TABLE_WORD_LIMITS = (("MỐC SO SÁNH DCASE", 160), ("BẢY MỤC TIÊU VÀ MỨC ĐẠT", 215))

PICTURE_APPENDIX = {
    "title": "TRUY HỒI: BA CHẾ ĐỘ",
    "lead": "Hình 6.7 · bổ sung cao hơn chỉ ngữ nghĩa +0,041 đến +0,097",
    "tag": "PHÁT TRIỂN THÊM",
    "figure": "gon_figures/r13_rq3_backfill.png",
    "caption": "Tập kiểm tra, bộ lọc chuẩn; số trên cột cam là tỷ lệ kết quả thỏa bộ lọc",
}

__all__ = ["APPENDIX_TABLES", "ARCH_ARROWS", "ARCH_BOXES", "COMPOSE_FRAME", "COMPOSE_LABEL",
           "MAIN_TITLES", "NEW_SLIDES", "PART_NAMES", "PICTURE_APPENDIX", "PREDICATES",
           "PREDICATE_AREA", "TABLE_WORD_LIMITS"]

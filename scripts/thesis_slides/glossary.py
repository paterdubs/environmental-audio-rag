# ruff: noqa: E501  (chuỗi tiếng Việt dài trên slide, ngắt dòng không có lợi)
"""Bảng thuật ngữ Việt–Anh dùng chung cho bộ slide GVHD v4 và kịch bản đọc của nó.

Một nguồn duy nhất: slide "Thuật ngữ" (các mục `on_slide`), bảng đầu kịch bản và bộ kiểm đồng bộ
(`scripts.thesis_slides.check_sync`) cùng đọc danh sách này. Nghĩa viết theo mục 2.2 của bản gọn
(định nghĩa chỉ số) và Chương 4 (LBR, truy hồi), chỉ rút ngắn lời, không đổi nội dung.

Quy ước viết trên slide: thuật ngữ thường gọi bằng tiếng Việt thì ghi "tiếng Việt (English)";
thuật ngữ thường gọi bằng tiếng Anh thì ghi "English (giải nghĩa)". Khi chuỗi `vi` của một mục
có `pair=True` xuất hiện trên slide, chuỗi `en` của nó cũng phải có trên chính slide đó.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Term:
    vi: str          # cách viết trên slide và trong kịch bản
    en: str          # tên tiếng Anh (hoặc mã nội bộ cũ với các tên hệ)
    meaning: str     # nghĩa trong một câu, đủ để trả lời khi được hỏi
    on_slide: bool = False   # có mặt trên slide "Thuật ngữ"
    pair: bool = True        # bắt buộc ghi kèm `en` trên slide nào có `vi`
    short: str = ""          # nghĩa ngắn cho slide (một dòng); rỗng thì dùng `meaning`


TERMS: tuple[Term, ...] = (
    Term("phát hiện sự kiện âm thanh", "SED (Sound Event Detection)",
         "Tìm trong bản ghi có những âm gì, mỗi âm bắt đầu và kết thúc ở giây nào.",
         on_slide=True, short="tìm âm gì, bắt đầu và kết thúc lúc nào", pair=False),
    Term("hộp", "predicted segment",
         "Một đoạn [loại âm, giây bắt đầu, giây kết thúc] do hệ thống dự đoán; nhãn của người gán "
         "có cùng dạng.", on_slide=True, short="đoạn [loại âm, bắt đầu, kết thúc] hệ thống đưa ra", pair=False),
    Term("biên", "boundary (onset / offset)",
         "Thời điểm bắt đầu (onset) và kết thúc (offset) của một sự kiện.",
         on_slide=True, short="thời điểm bắt đầu và kết thúc", pair=False),
    Term("nhãn gốc", "ground truth",
         "Sự kiện do người gán trong bộ dữ liệu DataSED, dùng làm đáp án khi chấm.",
         on_slide=True, short="sự kiện do người gán, dùng làm đáp án"),
    Term("tập kiểm tra", "test set",
         "Phần dữ liệu (139 bản ghi có nhãn) chỉ dùng để chấm điểm cuối; không dùng để chọn hay "
         "chỉnh hệ. Mỗi cấu hình đã khóa chỉ đo trên tập này một lần.",
         on_slide=True, short="chỉ dùng chấm điểm cuối, không dùng để chọn", pair=False),
    Term("tập phát triển", "dev set",
         "Phần dữ liệu để chọn và chỉnh hệ (134 bản ghi có nhãn).", pair=False),
    Term("dự đoán ngoài mẫu", "out-of-fold",
         "Dự đoán cho một bản ghi do mô hình chưa từng học bản ghi đó đưa ra; có được nhờ kiểm "
         "chứng chéo 5 phần trên 564 bản ghi (tập huấn luyện gộp tập phát triển).",
         on_slide=True, short="dự đoán do mô hình chưa học bản ghi đó"),
    Term("kiểm chứng chéo 5 phần", "5-fold cross-validation",
         "Chia dữ liệu thành 5 phần; mỗi lượt học trên 4 phần và dự đoán phần còn lại."),
    Term("F1 theo sự kiện", "event-based F1",
         "Một hộp được tính đúng khi đúng loại âm và thời điểm bắt đầu lệch không quá 0,2 s so "
         "với nhãn gốc (thời điểm kết thúc được nới theo độ dài sự kiện); F1 là trung bình điều "
         "hòa của độ chính xác và độ đầy đủ.",
         on_slide=True, short="hộp đúng loại âm, bắt đầu lệch ≤ 0,2 s"),
    Term("micro, macro", "micro / macro average",
         "Micro cộng dồn đúng, sai của mọi loại âm rồi mới tính F1, nên loại âm nhiều sự kiện "
         "chi phối; macro tính F1 từng loại âm rồi lấy trung bình, mỗi loại âm nặng như nhau. "
         "Luật chọn hệ dùng micro.", pair=False),
    Term("F1 theo đoạn", "segment-based F1",
         "Chia bản ghi thành từng giây và chỉ hỏi trong giây đó có loại âm ấy hay không; không "
         "phạt lệch biên dưới 1 giây."),
    Term("dung sai", "collar",
         "Mức lệch biên cho phép khi chấm F1 theo sự kiện: 0,2 s ở thời điểm bắt đầu."),
    Term("độ phủ sự kiện", "event coverage",
         "Tỷ lệ sự kiện thật được tìm ra: một sự kiện được tính là đã tìm ra khi các hộp cùng loại "
         "âm phủ ít nhất 10% thời lượng của nó. Không đòi biên khớp chặt. Đây là khái niệm trung "
         "tâm của luận điểm.",
         on_slide=True, short="tỷ lệ âm thật được tìm ra, không đòi biên khớp"),
    Term("PSDS", "Polyphonic Sound Detection Score",
         "Điểm tổng hợp trên cả dải ngưỡng: PSDS-1 đòi hộp chồng lấp nhiều với sự kiện (biên "
         "khớp), PSDS-2 chỉ đòi chồng lấp ít (phát hiện được) và phạt nhầm loại âm. Hai hệ chỉ so "
         "được khi dùng cùng một lưới ngưỡng.", pair=False),
    Term("khoảng tin cậy 95%", "95% CI",
         "Tính bằng bootstrap ghép cặp: lấy mẫu lại các bản ghi 1.000 lần, chấm cả hai hệ trên "
         "cùng mẫu. Báo cáo chỉ gọi một hiệu là cải thiện khi khoảng này không chứa 0.",
         on_slide=True, short="không chứa 0 thì khác biệt mới đáng tin"),
    Term("LBR", "Learned Boundary Refinement",
         "Tinh chỉnh biên học được: bước hậu xử lý sau mô hình SED, gồm bộ tinh chỉnh (dời biên "
         "từng hộp) và bộ chấm lại (ước lượng xác suất hộp đúng để giữ hay bỏ). Không huấn luyện "
         "lại mô hình SED.", on_slide=True, short="học cách dời biên và chấm lại từng hộp", pair=False),
    Term("cây tăng cường gradient", "gradient boosting",
         "Mô hình gồm nhiều cây quyết định nhỏ, cây sau học sửa phần sai còn lại của các cây "
         "trước; LBR dùng bản của thư viện scikit-learn."),
    Term("học chéo lồng nhau", "nested cross-fitting",
         "Chia bản ghi thành nhiều phần; bộ học dùng cho phần nào chỉ học trên các phần còn lại, "
         "nên không bản ghi nào bị chấm bởi bộ học đã thấy nhãn của nó."),
    Term("ghi trước", "pre-registration",
         "Viết luật chọn và cấu hình ra (ADR, commit) trước khi xem kết quả, để không chỉnh theo "
         "số đẹp."),
    Term("tiền huấn luyện", "pretraining",
         "Học trước trên bộ dữ liệu lớn (AudioSet hay DataSEC), rồi học tiếp trên DataSED."),
    Term("tăng cường dữ liệu", "data augmentation",
         "Biến đổi âm thanh khi huấn luyện (trộn hai mẫu, đổi âm lượng, đổi dải tần) để mô hình "
         "đỡ học thuộc."),
    Term("chưng cất tri thức", "knowledge distillation",
         "Mô hình học theo đầu ra mềm của một mô hình khác đã huấn luyện (mô hình thầy)."),
    Term("mô tả", "caption",
         "Đoạn văn tóm tắt các sự kiện của một bản ghi, sinh từ danh sách sự kiện.",
         on_slide=True, short="đoạn văn kể lại các sự kiện trong bản ghi", pair=False),
    Term("ảo giác", "hallucination",
         "Mô tả nhắc một nguồn âm không có trong nguồn được so (danh sách dự đoán hoặc nhãn gốc).",
         on_slide=True, short="mô tả nhắc âm không có thật"),
    Term("bỏ sót", "omission",
         "Tỷ lệ loại âm có trong nguồn mà mô tả không nhắc tới (tính theo loại âm).", pair=False),
    Term("ràng buộc", "constrained decoding",
         "Mô hình ngôn ngữ chỉ được sinh chữ theo một ngữ pháp dựng từ danh sách sự kiện, nên "
         "không thể nhắc âm ngoài danh sách."),
    Term("suy diễn bối cảnh", "context inference",
         "Mô tả thêm nguyên nhân hay bối cảnh không có trong danh sách sự kiện, ví dụ 'có tai "
         "nạn'.", pair=False),
    Term("truy hồi", "retrieval",
         "Tìm các bản ghi khớp với câu hỏi trong kho sự kiện.",
         on_slide=True, short="tìm bản ghi khớp câu hỏi", pair=False),
    Term("RAG", "Retrieval-Augmented Generation",
         "Sinh câu trả lời dựa trên kết quả truy hồi; ở đề tài, câu trả lời bắt buộc kèm bằng "
         "chứng (mã bản ghi, khoảng thời gian).", pair=False),
    Term("kho sự kiện", "event store",
         "Cơ sở dữ liệu PostgreSQL lưu sự kiện của một hệ SED; mỗi hệ một kho, nên có 4 kho để "
         "so truy hồi."),
    Term("chỉ lọc", "filter-only",
         "Chỉ trả bản ghi có sự kiện thỏa mọi điều kiện của câu hỏi."),
    Term("chỉ ngữ nghĩa", "vector-only",
         "Xếp bản ghi theo độ gần nghĩa giữa câu hỏi và mô tả (vector BGE-M3), không lọc."),
    Term("kết hợp", "hybrid",
         "Lọc theo điều kiện trước, rồi xếp các bản ghi thỏa điều kiện theo độ gần nghĩa.",
         pair=False),
    Term("bổ sung", "backfill",
         "Giữ danh sách kết hợp ở đầu; nếu chưa đủ 10 kết quả thì lấp chỗ trống bằng kết quả "
         "gần nghĩa nhất, được đánh dấu riêng.", pair=False),
    Term("nDCG@10", "normalized Discounted Cumulative Gain",
         "Điểm xếp hạng của 10 kết quả đầu: bản ghi liên quan càng nằm cao càng được điểm; 1 là "
         "xếp hoàn hảo. Bản ghi liên quan được tính từ nhãn gốc.",
         on_slide=True, short="điểm xếp hạng 10 kết quả đầu, 1 là hoàn hảo", pair=False),
    Term("bộ phân tích câu hỏi", "query parser",
         "Mô hình ngôn ngữ đổi câu hỏi tự nhiên thành bộ lọc (loại âm, quan hệ thời gian)."),
    Term("hệ mốc", "f2",
         "Hệ SED khóa ở giữa kỳ (Frame-MobileNet + cSEBB); tên mã cũ f2.",
         short="hệ giữa kỳ (mã cũ f2)", pair=False),
    Term("hệ cơ sở", "B0",
         "Hệ SED khóa ngày 14/10: 5 mô hình theo 5 phần dữ liệu, suy luận cửa sổ chồng nhau; "
         "tên mã cũ B0.", short="hệ 5 mô hình, khóa 14/10 (mã cũ B0)", pair=False),
    Term("LBR chính", "V2",
         "Hệ cơ sở + LBR, ngưỡng chọn cho F1 theo sự kiện cao nhất; kết quả chính. Mã cũ V2.",
         short="ngưỡng cho F1 cao nhất (mã cũ V2)", pair=False),
    Term("LBR ứng dụng", "V3",
         "Hệ cơ sở + LBR, ngưỡng chọn cho độ phủ cao nhất với độ chính xác theo giao nhau ít nhất "
         "0,6; dùng trong ứng dụng. Mã cũ V3.",
         short="ngưỡng cho độ phủ cao nhất (mã cũ V3)", pair=False),
)

SLIDE_TERMS: tuple[Term, ...] = tuple(term for term in TERMS if term.on_slide)
PAIRED: tuple[Term, ...] = tuple(term for term in TERMS if term.pair)


def markdown_table() -> str:
    """Bảng đầu kịch bản: đủ mọi mục, nghĩa đầy đủ."""
    # Số gạch của dòng phân cách cho Pandoc tỷ lệ cột 2 : 2 : 5 (cột nghĩa rộng nhất).
    rows = ["| Tiếng Việt | Tiếng Anh | Nghĩa |", "|----|----|----------|"]
    rows += [f"| {t.vi} | {t.en} | {t.meaning} |" for t in TERMS]
    return "\n".join(rows)


__all__ = ["PAIRED", "SLIDE_TERMS", "TERMS", "Term", "markdown_table"]

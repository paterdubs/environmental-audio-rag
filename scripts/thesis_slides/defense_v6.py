"""Bộ bảo vệ bản v6: 13 slide chính cho buổi 10–15 phút, năm phần, giao diện template IUH v2.

Mạch theo người dùng (21/12): giới thiệu bài toán, luồng xử lý, điểm mới LBR (bước ngoặt nhóm tìm
ra), kết quả, kết luận. GVHD và giảng viên phản biện đã nghe báo cáo chi tiết. Sau góp ý 21/12 (khối
lượng còn nhiều; chỉ giữ điểm chính và mức cải thiện tính bằng phần trăm), bộ chính còn 13 slide;
slide chi tiết (ví dụ LBR trên bản ghi thật, độ đo, ba câu hỏi, độ phủ) chuyển xuống mười lăm slide
phụ lục (`defense6_appendix`), mở khi hội đồng hỏi. Giao diện theo template IUH v2 người dùng đưa
(`iuh_theme`); dải chữ dọc của template ở mép phải nên vùng nội dung hẹp lại (`plain.area`).

Ghi chú người nói không viết trong mã: `apply_notes` đọc từng mục "## Slide N" (slide chính) và
"## Phụ lục N" (phụ lục) của kịch bản `report/slide/kich_ban_bao_ve_hoi_dong_v6.md`. Số trên slide
đối chiếu với bản nộp v3 (`report/KHOA_LUAN_v3.docx`); phần trăm cải thiện là phép tính trên hai
số của báo cáo (`derived`):
`check_sync --main 13 --no-glossary --source report/KHOA_LUAN_v3.docx`.
"""

from __future__ import annotations

import re
from pathlib import Path

from scripts.midterm_slides import kit
from scripts.midterm_slides.deck import Deck
from scripts.thesis_slides import (
    defense6_appendix,
    defense6_intro,
    defense6_lbr,
    defense6_results,
    iuh_theme,
    plain,
    progress_v4,
)
from scripts.thesis_slides.defense import FOOTER, INFO

SCRIPT = kit.ROOT / "report" / "slide" / "kich_ban_bao_ve_hoi_dong_v6.md"
REFERENCE = kit.ROOT / "report" / "KHOA_LUAN_v3.docx"
SECTIONS = {
    1: "Bài toán",
    2: "Luồng xử lý",
    3: "Điểm mới: LBR",
    4: "Kết quả",
    5: "Kết luận",
}
SLIDES = [*defense6_intro.SLIDES, *defense6_lbr.SLIDES, *defense6_results.SLIDES]
TOTAL = len(SLIDES)
APPENDIX = defense6_appendix.APPENDIX
# Slide không có ảnh, có chủ ý: mục lục (vẽ bằng shape) và hai slide chữ ở phụ lục.
TEXT_SLIDES = (defense6_intro.TEXT_SLIDES | defense6_lbr.TEXT_SLIDES
               | defense6_results.TEXT_SLIDES | defense6_appendix.TEXT_SLIDES)
WORD_OVERRIDES = defense6_appendix.WORD_OVERRIDES
APPENDIX_HEADING = re.compile(r"^## Phụ lục (\d+) · .*$", re.MULTILINE)


def appendix_sections(path: Path = SCRIPT) -> dict[int, str]:
    """Thân từng mục "## Phụ lục N · …" (tới dấu --- hoặc mục kế tiếp)."""
    text = path.read_text(encoding="utf-8")
    marks = list(APPENDIX_HEADING.finditer(text))
    sections: dict[int, str] = {}
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(text)
        body = text[mark.end():end]
        sections[int(mark.group(1))] = body.split("\n---")[0].split("\n## ")[0].strip()
    return sections


def apply_notes(pres, path: Path = SCRIPT) -> None:
    """Ghi chú của slide N = mục "Slide N"; của phụ lục N = mục "Phụ lục N"."""
    main = progress_v4.script_sections(path)
    extra = appendix_sections(path)
    if sorted(main) != list(range(1, TOTAL + 1)):
        raise ValueError(f"Kịch bản có mục cho slide {sorted(main)}, bộ có {TOTAL} slide")
    if sorted(extra) != list(range(1, len(APPENDIX) + 1)):
        raise ValueError(f"Kịch bản có mục phụ lục {sorted(extra)}, bộ có {len(APPENDIX)}")
    for number, slide in enumerate(pres.slides, start=1):
        body = main[number] if number <= TOTAL else extra[number - TOTAL]
        kit.notes(slide, progress_v4.plain(body))


def build_slides(deck: Deck) -> None:
    with plain.area(iuh_theme.CONTENT_RIGHT):
        for make in [*SLIDES, *APPENDIX]:
            make(deck)
    apply_notes(deck.pres)


__all__ = ["APPENDIX", "FOOTER", "INFO", "REFERENCE", "SCRIPT", "SECTIONS", "TEXT_SLIDES",
           "TOTAL", "WORD_OVERRIDES", "appendix_sections", "apply_notes", "build_slides"]

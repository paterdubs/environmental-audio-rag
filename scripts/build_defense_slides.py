"""Dựng slide bảo vệ khóa luận trước hội đồng từ template IUH (mặc định bản v3, kiểu trung gian).

35 slide chính và 9 slide phụ lục; số chép từ bản gọn
`report/Khoa_luan_environmental_audio_rag_ban_gon.docx` và được
`scripts.thesis_slides.check_numbers` đối chiếu. `--style v1` dựng lại bản nhiều chữ cũ
(`report/slide_bao_ve_hoi_dong.pptx`); không ghi đè `report/slide_bao_ve.pptx` cũ hơn nữa.
Kịch bản lời nói in ra `report/slide/`. `--style v4` dựng bản rút gọn 16 slide cho buổi 15–20 phút;
ghi chú của nó đọc từ kịch bản viết tay `report/slide/kich_ban_bao_ve_hoi_dong_v4.md`, nên lệnh này
không ghi đè kịch bản đó. `--style v5` dựng bộ 26 slide kiểu đơn giản (hình lớn, từ khóa),
ghi chú đọc từ `kich_ban_bao_ve_hoi_dong_v5.md`. `--style v6` dựng bộ 16 slide cho buổi 10–15 phút
(năm phần, điểm mới LBR) cùng 10 slide phụ lục, ghi chú đọc từ `kich_ban_bao_ve_hoi_dong_v6.md`.
`--style v7` dựng bộ theo mẫu slide KLTN của thầy (`report/KLTN_Slide.pptx`), năm phần, 15 slide
chính và 15 phụ lục (bảng số liệu của báo cáo v3), không có ghi chú người nói nên không có kịch bản.

    .venv/Scripts/python.exe -m scripts.build_defense_slides
    powershell -File scripts/export_pptx.ps1 -Pptx report/slide_bao_ve_hoi_dong_v3.pptx `
        -Pdf report/slide_bao_ve_hoi_dong_v3.pdf
"""

from __future__ import annotations

import argparse
from pathlib import Path
from types import ModuleType

from scripts.midterm_slides import kit
from scripts.thesis_slides import (
    defense,
    defense_v3,
    defense_v4,
    defense_v5,
    defense_v6,
    defense_v7,
    output,
    ui,
)

STYLES: dict[str, ModuleType] = {"v1": defense, "v3": defense_v3, "v4": defense_v4,
                                 "v5": defense_v5, "v6": defense_v6,
                                 "v7": defense_v7}
# Bộ có kịch bản viết tay làm nguồn ghi chú: không sinh lại kịch bản từ ghi chú.
HANDWRITTEN = {"v4", "v5", "v6"}
# Bộ không có ghi chú người nói (người dùng 21/12): không sinh kịch bản.
WITHOUT_NOTES = {"v7"}
DEFAULT_STYLE = "v3"


def default_paths(style: str) -> tuple[Path, Path]:
    """v1 giữ tên tệp cũ (không hậu tố) để dựng lại đúng bản đã commit."""
    suffix = "" if style == "v1" else f"_{style}"
    return (kit.ROOT / "report" / f"slide_bao_ve_hoi_dong{suffix}.pptx",
            kit.ROOT / "report" / "slide" / f"kich_ban_bao_ve_hoi_dong{suffix}.md")


OUTPUT, SCRIPT = default_paths(DEFAULT_STYLE)


def build(path: Path, style: str = DEFAULT_STYLE) -> None:
    content = STYLES[style]
    # Bộ v7 dựng trên mẫu slide KLTN của thầy (`kltn_theme`), các bộ khác trên mẫu IUH cũ.
    if hasattr(content, "open_deck"):
        deck = content.open_deck()
    else:
        deck = ui.open_deck(content.FOOTER, content.SECTIONS, content.TOTAL)
    content.build_slides(deck)
    output.save(deck, path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--style", choices=sorted(STYLES), default=DEFAULT_STYLE)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--script", type=Path)
    args = parser.parse_args()
    pptx, script = default_paths(args.style)
    pptx, script = args.output or pptx, args.script or script
    build(pptx, args.style)
    if args.style in WITHOUT_NOTES:
        print(f"Đã ghi {pptx} (không có ghi chú người nói)")
        return
    if args.style in HANDWRITTEN:
        print(f"Đã ghi {pptx}; ghi chú lấy từ {STYLES[args.style].SCRIPT}")
        return
    output.write_script(pptx, script, heading="Kịch bản bảo vệ khóa luận trước hội đồng",
                        builder="scripts.build_defense_slides")
    print(f"Đã ghi {pptx} và {script}")


if __name__ == "__main__":
    main()

"""Dựng slide bảo vệ khóa luận trước hội đồng (`report/slide_bao_ve_hoi_dong.pptx`) từ template IUH.

35 slide chính và 9 slide phụ lục; số chép từ bản gọn
`report/Khoa_luan_environmental_audio_rag_ban_gon.docx` và được
`scripts.thesis_slides.check_numbers` đối chiếu. Không ghi đè `report/slide_bao_ve.pptx` cũ.
Kịch bản lời nói in ra
`report/slide/kich_ban_bao_ve_hoi_dong.md`.

    .venv/Scripts/python.exe -m scripts.build_defense_slides
    powershell -File scripts/export_pptx.ps1 -Pptx report/slide_bao_ve_hoi_dong.pptx `
        -Pdf report/slide_bao_ve_hoi_dong.pdf
"""

from __future__ import annotations

import argparse
from pathlib import Path

from scripts.midterm_slides import kit
from scripts.thesis_slides import defense, output, ui

OUTPUT = kit.ROOT / "report" / "slide_bao_ve_hoi_dong.pptx"
SCRIPT = kit.ROOT / "report" / "slide" / "kich_ban_bao_ve_hoi_dong.md"


def build(path: Path) -> None:
    deck = ui.open_deck(defense.FOOTER, defense.SECTIONS, defense.TOTAL)
    defense.build_slides(deck)
    output.save(deck, path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--script", type=Path, default=SCRIPT)
    args = parser.parse_args()
    build(args.output)
    output.write_script(args.output, args.script,
                        heading="Kịch bản bảo vệ khóa luận trước hội đồng",
                        builder="scripts.build_defense_slides")
    print(f"Đã ghi {args.output} và {args.script}")


if __name__ == "__main__":
    main()

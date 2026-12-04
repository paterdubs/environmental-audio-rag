"""Dựng slide báo cáo tiến độ cho GVHD (`report/slide_tien_do_gvhd_v2.pptx`) từ template IUH.

Chỉ trình bày kết quả mới từ sau giữa kỳ. Hình đọc từ `report/gon_figures`,
`report/slide_figures` (sinh bởi `scripts.thesis_slides.figures`) và `docs/demo_screenshots`;
không chạy suy luận hay đánh giá nào. Kịch bản lời nói in ra `report/slide/kich_ban_tien_do_v2.md`.

    .venv/Scripts/python.exe -m scripts.build_progress_slides
    powershell -File scripts/export_pptx.ps1 -Pptx report/slide_tien_do_gvhd_v2.pptx `
        -Pdf report/slide_tien_do_gvhd_v2.pdf
"""

from __future__ import annotations

import argparse
from pathlib import Path

from scripts.midterm_slides import kit
from scripts.thesis_slides import output, progress, ui

OUTPUT = kit.ROOT / "report" / "slide_tien_do_gvhd_v2.pptx"
SCRIPT = kit.ROOT / "report" / "slide" / "kich_ban_tien_do_v2.md"


def build(path: Path) -> None:
    deck = ui.open_deck(progress.FOOTER, progress.SECTIONS, progress.TOTAL)
    progress.build_slides(deck)
    output.save(deck, path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--script", type=Path, default=SCRIPT)
    args = parser.parse_args()
    build(args.output)
    output.write_script(args.output, args.script, heading="Kịch bản báo cáo tiến độ cho GVHD",
                        builder="scripts.build_progress_slides")
    print(f"Đã ghi {args.output} và {args.script}")


if __name__ == "__main__":
    main()

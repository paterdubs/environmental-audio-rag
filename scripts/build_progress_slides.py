"""Dựng slide báo cáo tiến độ cho GVHD từ template IUH (mặc định bản v3, kiểu trung gian).

Chỉ trình bày kết quả mới từ sau giữa kỳ. Hình đọc từ `report/gon_figures`,
`report/slide_figures` (sinh bởi `scripts.thesis_slides.figures` và
`scripts.thesis_slides.schematics`) và `docs/demo_screenshots`; không chạy suy luận hay đánh giá
nào. `--style v2` dựng lại bản tối giản cũ; `--style v4` là bản viết dễ hiểu, ghi chú đọc từ
`report/slide/kich_ban_doc_tien_do_v4.md`. Kịch bản lời nói in ra `report/slide/`.

    .venv/Scripts/python.exe -m scripts.build_progress_slides
    powershell -File scripts/export_pptx.ps1 -Pptx report/slide_tien_do_gvhd_v3.pptx `
        -Pdf report/slide_tien_do_gvhd_v3.pdf
"""

from __future__ import annotations

import argparse
from pathlib import Path
from types import ModuleType

from scripts.midterm_slides import kit
from scripts.thesis_slides import output, progress, progress_v3, progress_v4, ui

STYLES: dict[str, ModuleType] = {"v2": progress, "v3": progress_v3, "v4": progress_v4}
# Bộ có kịch bản đọc viết tay làm nguồn ghi chú: không sinh lại tệp kịch bản từ ghi chú.
HAND_SCRIPT = {"v4"}
DEFAULT_STYLE = "v3"


def default_paths(style: str) -> tuple[Path, Path]:
    return (kit.ROOT / "report" / f"slide_tien_do_gvhd_{style}.pptx",
            kit.ROOT / "report" / "slide" / f"kich_ban_tien_do_{style}.md")


OUTPUT, SCRIPT = default_paths(DEFAULT_STYLE)


def build(path: Path, style: str = DEFAULT_STYLE) -> None:
    content = STYLES[style]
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
    if args.style in HAND_SCRIPT:
        print(f"Đã ghi {pptx} (ghi chú lấy từ {STYLES[args.style].SCRIPT})")
        return
    output.write_script(pptx, script, heading="Kịch bản báo cáo tiến độ cho GVHD",
                        builder="scripts.build_progress_slides")
    print(f"Đã ghi {pptx} và {script}")


if __name__ == "__main__":
    main()

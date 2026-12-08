"""Dựng báo cáo khóa luận (DOCX) từ nguồn Markdown theo mẫu khoa; mặc định bản nộp v2.

Chỉ đọc nguồn Markdown, bảng/hình đã sinh từ artifact và bibliography; không chạy suy luận hay
đánh giá nào.

    .venv/Scripts/python.exe -m scripts.build_midterm_report
    powershell -File scripts/update_docx_fields.ps1
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import yaml

from scripts.report_docx import bib as biblio
from scripts.report_docx import display as disp
from scripts.report_docx.markdown import prepare
from scripts.report_docx.ooxml import transform_body
from scripts.report_docx.package import FrontInfo, assemble, marker_handlers

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "report" / "gon2_src"
TEMPLATE = ROOT / "report" / "Mau bao cao KLTN_DS.docx"
BIBLIOGRAPHY = SOURCE / "bibliography.bib"
OUTPUT = ROOT / "report" / "Khoa_luan_environmental_audio_rag_ban_gon_v2.docx"
BUILD = ROOT / "report" / "build"


def find_pandoc() -> str:
    found = shutil.which("pandoc")
    if found:
        return found
    for candidate in (
        Path("C:/Program Files/Pandoc/pandoc.exe"),
        Path.home() / "AppData/Local/Pandoc/pandoc.exe",
    ):
        if candidate.is_file():
            return str(candidate)
    raise SystemExit("Không tìm thấy Pandoc")


def body_inner(docx: Path) -> str:
    with zipfile.ZipFile(docx) as archive:
        xml = archive.read("word/document.xml").decode("utf-8")
    inner = xml[xml.index("<w:body>") + len("<w:body>") : xml.rindex("</w:body>")]
    return inner[: inner.rindex("<w:sectPr")] if "<w:sectPr" in inner else inner


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument(
        "--source", type=Path, default=SOURCE, help="thư mục nguồn (mặc định report/gon2_src)"
    )
    parser.add_argument(
        "--build-dir", type=Path, default=BUILD, help="thư mục dựng trung gian"
    )
    parser.add_argument(
        "--bibliography",
        type=Path,
        default=BIBLIOGRAPHY,
        help="tệp BibTeX (mặc định report/gon2_src/bibliography.bib)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    entries = biblio.load(args.bibliography.resolve())
    numbers = biblio.numbering(entries)
    source = args.source.resolve()
    files = sorted(source.glob("[0-9][0-9]_*.md"))
    shown = disp.load(source / "display.yaml")
    text, registry = prepare(files, ROOT, numbers, shown)
    cited = {key for key in numbers if f"[{numbers[key]}" in text or f", {numbers[key]}" in text}
    unused = sorted(set(numbers) - cited)
    build = args.build_dir.resolve()
    build.mkdir(parents=True, exist_ok=True)
    merged = build / "report_body.md"
    merged.write_text(text, encoding="utf-8", newline="\n")
    body_docx = build / "report_body.docx"
    subprocess.run(
        [
            find_pandoc(),
            str(merged),
            "--from=markdown+tex_math_dollars-citations",
            "--to=docx",
            f"--resource-path={ROOT}",
            f"--output={body_docx}",
        ],
        check=True,
    )
    body = transform_body(body_inner(body_docx), registry,
                          marker_handlers(entries, shown.diagram_levels), shown.table.header_fill)
    info = FrontInfo(**yaml.safe_load((source / "front_info.yaml").read_text(encoding="utf-8")))
    assemble(TEMPLATE, body_docx, body, info, args.output, shown.table)
    print(
        f"Đã ghi {args.output}: {len(files)} tệp nguồn, "
        f"{len(registry.numbers)} đối tượng đánh số, {len(entries)} tài liệu tham khảo."
    )
    if unused:
        print(
            f"Cảnh báo: tài liệu trong danh mục nhưng không được trích: {unused}", file=sys.stderr
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()

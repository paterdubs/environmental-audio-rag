"""Dựng tài liệu giải thích hai sơ đồ (Hình 1.2, Hình 4.1) thành DOCX.

Nguồn chữ ở giai_thich_hai_so_do.md. Các chỗ `{{BẢNG:tên}}`, `{{MÃ:tên}}` được điền từ
out/trace.json và out/qa.json (do trace_pipeline.py, qa_examples.py sinh), để số trong bảng
không chép tay. Ảnh vùng của hai hình được cắt từ PNG của báo cáo. Pandoc đổi Markdown sang
DOCX (công thức thành phương trình Word); sau đó chỉnh phông, khung ví dụ, bảng, số trang.

    .venv/Scripts/python.exe report/giai_thich_so_do/build_docx.py
    powershell -File scripts/update_docx_fields.ps1 -Path report/giai_thich_hai_so_do.docx
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from scripts.gon_chart_style import vn  # noqa: E402
from scripts.thesis_slides.script_docx import (  # noqa: E402
    FONT,
    NOTE_FILL,
    STUDY_FILL,
    footer_page_number,
    grid,
    set_font,
    shade,
)

SOURCE = HERE / "giai_thich_hai_so_do.md"
OUTPUT = ROOT / "report" / "giai_thich_hai_so_do.docx"
OUT = HERE / "out"
FIGURES = ROOT / "report" / "gon4_figures"
BLUE = RGBColor(0x1F, 0x3A, 0x5F)
INK = RGBColor(0x1F, 0x23, 0x28)
EXAMPLE, WHY, QUOTE = "Ví dụ", "Vì sao", "Trích nguyên văn"
# Vùng cắt (pixel ảnh gốc): khung huấn luyện, khối phân tích, khung hỏi đáp; ba khung Hình 4.1.
CROPS = {
    "o01_train": ("o01v4d_system_overview.png", (0, 0, 2439, 445)),
    "o01_analysis": ("o01v4d_system_overview.png", (0, 560, 2439, 1420)),
    "o01_qa": ("o01v4d_system_overview.png", (0, 1460, 2439, 2450)),
    "o02_detect": ("o02v4_operation_chain.png", (0, 0, 2439, 775)),
    "o02_caption": ("o02v4_operation_chain.png", (0, 825, 2439, 1185)),
    "o02_qa": ("o02v4_operation_chain.png", (0, 1235, 2439, 2200)),
}
BREAK_BEFORE = ("Cách đọc", "Hình 1.2", "Hình 4.1", "Câu hỏi hội đồng")
NAMES = {"birds": "tiếng chim", "cicadas_and_crickets": "côn trùng"}


def crops() -> None:
    for name, (source, box) in CROPS.items():
        with Image.open(FIGURES / source) as image:
            image.crop(box).save(OUT / f"{name}.png")


def s(value: float, decimals: int = 2) -> str:
    return vn(value, decimals)


def table(header: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def overlaps(a: dict, b: dict) -> bool:
    return min(a["offset_s"], b["offset_s"]) - max(a["onset_s"], b["onset_s"]) > 0


def tables(trace: dict, qa: dict) -> dict[str, str]:
    rec = trace["records"][0]
    gt = rec["gt"]
    out: dict[str, str] = {}
    starts = rec["window_starts_s"]
    out["windows"] = table(
        ["Cửa sổ", "Từ (s)", "Đến (s)", "Ghi chú"],
        [[str(i + 1), s(t), s(t + 10), "căn theo cuối bản ghi" if t % 5 else ""]
         for i, t in enumerate(starts)])
    rows = []
    for box, ref, kept in zip(rec["lbr_in"], rec["lbr_refined"], rec["lbr_kept"], strict=True):
        label = [f"{s(g['onset_s'])}–{s(g['offset_s'])}" for g in gt
                 if g["class_id"] == box["class_id"] and overlaps(g, ref)]
        rows.append([NAMES[box["class_id"]], f"{s(box['onset_s'])}–{s(box['offset_s'])}",
                     s(box["score"], 3), "giữ" if box["score"] >= 0.9 else "bỏ",
                     f"{vn(ref['onset_s'] - box['onset_s'], 2, sign=True)} / "
                     f"{vn(ref['offset_s'] - box['offset_s'], 2, sign=True)}",
                     f"{s(ref['onset_s'])}–{s(ref['offset_s'])}", s(ref["score"], 3),
                     "giữ" if kept else "bỏ", "; ".join(label) or "không có"])
    out["lbr_boxes"] = table(
        ["Lớp", "Hộp cSEBB (s)", "Điểm s̄", "Hệ cơ sở (≥ 0,9)", "Dời đầu / cuối (s)",
         "Sau dời (s)", "Điểm chấm lại s′", "LBR (≥ 0,005)", "Nhãn gốc chồng lên (s)"], rows)
    rows = []
    for e, primary, inter in zip(rec["timeline"]["events"], rec["lbr_primary"],
                                 rec["lbr_intersection"], strict=True):
        rows.append([str(e["event_id"]), NAMES[e["class_id"]],
                     f"{s(e['onset_s'])}–{s(e['offset_s'])}", s(e["score"], 3),
                     "có" if primary else "không", "có" if inter else "không"])
    out["timeline"] = table(["Mã", "Lớp", "Thời gian (s)", "Điểm", "Khớp theo F1 sự kiện",
                             "Chồng ≥ 10%"], rows)
    out["gt"] = table(["Lớp", "Thời gian (s)"], [[NAMES[g["class_id"]],
                                                   f"{s(g['onset_s'])}–{s(g['offset_s'])}"]
                                                  for g in gt])
    first = qa["queries"][0]
    satisfying = set(first["satisfying"])
    tier = dict(first["tiers"])
    rows = []
    for rank, (rid, cos) in enumerate(first["cosine"][:12], start=1):
        place = first["backfill"].index(rid) + 1 if rid in first["backfill"] else "—"
        rows.append([str(rank), rid.split(":")[1], s(cos, 3), "có" if rid in satisfying
                     else "không", str(place),
                     {"match": "thỏa F, có bằng chứng", "near": "gần nghĩa"}.get(
                         tier.get(rid, ""), "ngoài 10")])
    out["cosine"] = table(["Hạng cosin", "Bản ghi", "e_r·u", "Thỏa F", "Vị trí trả về",
                           "Nhãn trong câu trả lời"], rows)
    rows = []
    for x in qa["queries"]:
        rows.append([x["question"], "`" + json.dumps(x["filters"], ensure_ascii=False) + "`",
                     str(len(x["satisfying"])), str(min(3, len(x["hybrid"]))),
                     str(len(x["backfill"]) - len(x["hybrid"]))])
    out["questions"] = table(["Câu hỏi", "Bộ lọc F do LLM trả", "Bản ghi thỏa F",
                              "Bản ghi được trích", "Kết quả gần nghĩa"], rows)
    return out


def codes(trace: dict, qa: dict) -> dict[str, str]:
    rec = trace["records"][0]
    first = qa["queries"][0]
    found = {
        "document": rec["document"]["text"],
        "caption_en": rec["captions"]["en"]["text"],
        "caption_vi": rec["captions"]["vi"]["text"],
        "parser_raw": first["raw"],
        "system_prompt": qa["system_prompt"],
    }
    for index, query in enumerate(qa["queries"], start=1):
        found[f"answer_{index}"] = query["answer"]
    return found


MARKDOWN_SPECIAL = re.compile(r"""([\\`*_\[\]<>$"'])""")
SEPARATOR = re.compile(r"^\|(\s*:?-+:?\s*\|)+\s*$")


def escape(line: str) -> str:
    """Giữ nguyên chữ khi đưa vào Markdown (ngoặc vuông, gạch dưới, dấu sao…)."""
    return MARKDOWN_SPECIAL.sub(r"\\\1", line)


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def column_width(header: str, body: list[str]) -> int:
    """Tiêu đề được xuống dòng nên chỉ tính từ dài nhất; ô thân tính cả chuỗi."""
    longest_word = max((len(word) for word in header.split()), default=0)
    return max(10, min(28, max([longest_word, *(len(cell) for cell in body)])))


def balance_tables(text: str) -> str:
    """Số gạch ở dòng phân cách tỉ lệ với ô dài nhất của cột, để Pandoc chia bề rộng cột hợp lý."""
    lines = text.split("\n")
    for index, line in enumerate(lines):
        if not SEPARATOR.match(line) or index == 0:
            continue
        block = [lines[index - 1]]
        for row in lines[index + 1:]:
            if not row.startswith("|"):
                break
            block.append(row)
        header, rows = cells(block[0]), [cells(row) for row in block[1:]]
        widths = [column_width(header[col], [row[col] for row in rows if col < len(row)])
                  for col in range(len(cells(line)))]
        lines[index] = "|" + "|".join("-" * width for width in widths) + "|"
    return "\n".join(lines)


def fill(text: str) -> str:
    trace = json.loads((OUT / "trace.json").read_text(encoding="utf-8"))
    qa = json.loads((OUT / "qa.json").read_text(encoding="utf-8"))
    found_tables, found_codes = tables(trace, qa), codes(trace, qa)

    def table_sub(match: re.Match) -> str:
        return found_tables[match.group(1)]

    def code_sub(match: re.Match) -> str:
        lines = [escape(line) for line in found_codes[match.group(1)].splitlines() if line]
        body = "\n".join("| " + line for line in lines)
        return f'::: {{custom-style="{QUOTE}"}}\n{body}\n:::'

    text = re.sub(r"\{\{BẢNG:(\w+)\}\}", table_sub, text)
    text = re.sub(r"\{\{MÃ:(\w+)\}\}", code_sub, text)
    text = balance_tables(text)
    if "{{" in text:
        raise SystemExit("còn chỗ trống chưa điền: " + text[text.index("{{"):][:40])
    return text


def pandoc(markdown: str, target: Path) -> None:
    exe = shutil.which("pandoc")
    if exe is None:
        raise SystemExit("Không tìm thấy pandoc trên PATH")
    filled = OUT / "filled.md"
    filled.write_text(markdown, encoding="utf-8")
    subprocess.run([exe, str(filled), "-f", "markdown", "-t", "docx", "--toc",
                    "--toc-depth=2", f"--resource-path={ROOT}", "-o", str(target)],
                   check=True, cwd=ROOT)


def styles(doc) -> None:
    for section in doc.sections:
        section.page_height, section.page_width = Cm(29.7), Cm(21.0)
        section.left_margin = section.right_margin = Cm(2.0)
        section.top_margin = section.bottom_margin = Cm(2.0)
    names = {style.name for style in doc.styles}
    for name in ("Normal", "Body Text", "First Paragraph", "Compact", EXAMPLE, WHY, QUOTE):
        if name in names:
            style = doc.styles[name]
            set_font(style, 12, color=INK)
            style.paragraph_format.line_spacing = 1.2
            style.paragraph_format.space_after = Pt(6)
            style.paragraph_format.space_before = Pt(0)
    for name, size in (("Title", 20), ("Subtitle", 13), ("Heading 1", 17), ("Heading 2", 14.5),
                       ("Heading 3", 12.5), ("TOC Heading", 15)):
        if name in names:
            set_font(doc.styles[name], size, True, BLUE)
            doc.styles[name].paragraph_format.keep_with_next = True
    for name in ("Source Code", "Verbatim Char"):
        if name in names:
            doc.styles[name].font.name = "Consolas"
            doc.styles[name].font.size = Pt(9)
    for name in ("Image Caption",):
        if name in names:
            set_font(doc.styles[name], 10.5, color=RGBColor(0x55, 0x55, 0x55))


def boxes(doc) -> None:
    for paragraph in doc.paragraphs:
        name = paragraph.style.name
        if name in (EXAMPLE, WHY):
            shade(paragraph, STUDY_FILL if name == EXAMPLE else NOTE_FILL)
            paragraph.paragraph_format.left_indent = Cm(0.2)
            paragraph.paragraph_format.right_indent = Cm(0.2)
            paragraph.paragraph_format.space_after = Pt(3)
        if name == "Heading 1" and paragraph.text.startswith(BREAK_BEFORE):
            paragraph.paragraph_format.page_break_before = True
        if name == QUOTE:
            shade(paragraph, "F2F2F2")
            paragraph.paragraph_format.left_indent = Cm(0.4)


def tables_style(doc) -> None:
    for table in doc.tables:
        size = 9 if len(table.columns) >= 8 else 10
        grid(table)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        for index, row in enumerate(table.rows):
            for cell in row.cells:
                if index == 0:
                    pr = cell._tc.get_or_add_tcPr()
                    fill = OxmlElement("w:shd")
                    for key, value in (("val", "clear"), ("color", "auto"), ("fill", "EEF2F7")):
                        fill.set(qn(f"w:{key}"), value)
                    pr.append(fill)
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.line_spacing = 1.05
                    paragraph.paragraph_format.space_after = Pt(1)
                    for run in paragraph.runs:
                        run.font.size = Pt(size)
                        run.font.name = run.font.name or FONT
                        if index == 0:
                            run.font.bold = True


def main() -> None:
    OUT.mkdir(exist_ok=True)
    crops()
    pandoc(fill(SOURCE.read_text(encoding="utf-8")), OUTPUT)
    doc = Document(str(OUTPUT))
    styles(doc)
    boxes(doc)
    tables_style(doc)
    footer_page_number(doc)
    doc.save(str(OUTPUT))
    print(f"Đã ghi {OUTPUT}")


if __name__ == "__main__":
    main()

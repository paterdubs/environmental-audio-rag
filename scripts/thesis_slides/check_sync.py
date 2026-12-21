"""Kiểm bộ slide GVHD v4 và kịch bản đọc của nó có nói cùng một điều.

Năm luật, đọc từ tệp .pptx đã dựng và tệp kịch bản .md:

1. Kịch bản có đúng một mục "## Slide N" cho mỗi slide 1..N.
2. Mọi số hiện trên slide N (chữ, bảng, nhãn biểu đồ; trừ bìa và chân trang) có trong phần được
   nói của mục "Slide N" (không tính dòng "Chỉ vào"), để người đọc không bỏ qua số nào đang chiếu.
3. Thuật ngữ có cặp (`glossary.PAIRED`): slide nào có chữ tiếng Việt thì có cả tên tiếng Anh.
4. Không dùng chữ viết tắt khó hiểu đã bỏ (`BANNED`) trên slide hay trong kịch bản.
5. Bảng thuật ngữ trong kịch bản trùng `glossary.markdown_table()`, và mọi số trong kịch bản (kể
   cả phần hỏi đáp không vào ghi chú) có trong bản gọn, theo luật của `check_numbers`.

    .venv/Scripts/python.exe -m scripts.thesis_slides.check_sync report/slide_tien_do_gvhd_v4.pptx

Bộ hội đồng v4 chỉ có kịch bản cho các slide chính và không dùng cặp thuật ngữ Việt–Anh: `--main N`
giới hạn luật 1–2 ở slide 1..N, `--no-glossary` bỏ luật 3, 4 và bảng thuật ngữ của luật 5.

    .venv/Scripts/python.exe -m scripts.thesis_slides.check_sync \
        report/slide_bao_ve_hoi_dong_v4.pptx \
        --script report/slide/kich_ban_bao_ve_hoi_dong_v4.md --main 16 --no-glossary

Bộ hội đồng v6 lấy số từ bản nộp v3, nên luật 5 đối chiếu với DOCX đó: `--source
report/KHOA_LUAN_v3.docx` (lặp lại để dùng nhiều tệp; mặc định như `check_numbers`).
"""

from __future__ import annotations

import argparse
import re
from collections.abc import Iterable
from pathlib import Path

from pptx import Presentation

from scripts.thesis_slides import check_numbers, derived, glossary
from scripts.thesis_slides.progress_v4 import SCRIPT, script_sections

# Số cần đọc: thập phân, nghìn, phần trăm, phân số, số nguyên từ 10 trở lên. Không tính số dính
# chữ cái (SED v1, nDCG@10, PSDS-1), số hiệu hình (Hình 4.3), số mục đầu tiêu đề (5.2), quy
# chuẩn (QCVN 26:2025) và ngày tháng (14/10, 08–14/10, 27/11–03/12).
NUMBER = re.compile(r"(?<![\w@.,:/])[+−-]?\d+(?:[.,]\d+)*(?![\w@:]|[.,/]\d)")
DATE = re.compile(r"(?<![\d,.])\d{1,2}(?:–\d{1,2})?/(\d{1,2})(?![\d.,])")
FIGURE_REF = re.compile(r"(?:Hình|Bảng) \d+\.\d+")
# Số mục ở đầu tiêu đề slide ("5.2 Tìm chỗ cần cải thiện"), không phải số liệu.
SECTION_NUMBER = re.compile(r"(?m)^\d+\.\d+(?=\s)")
BANNED = ("KTC", "OOF")


def slide_texts(path: Path) -> dict[int, str]:
    """Chữ hiện trên từng slide (không gồm ghi chú, chân trang); slide 1 là bìa mẫu, bỏ qua."""
    texts: dict[int, list[str]] = {}
    for index, text in check_numbers.slide_texts(path):
        texts.setdefault(index, []).append(text)
    notes = {index: slide.notes_slide.notes_text_frame.text
             for index, slide in enumerate(Presentation(str(path)).slides, start=1)
             if slide.has_notes_slide}
    shown: dict[int, str] = {}
    for index, parts in texts.items():
        if index == 1:
            continue
        note = notes.get(index)
        shown[index] = "\n".join(p for p in parts if p != note)
    return shown


def numbers(text: str) -> set[str]:
    """Các số cần có trong lời đọc, viết không dấu (+0,1159 → 0,1159)."""
    text = FIGURE_REF.sub(" ", text)
    text = SECTION_NUMBER.sub(" ", text)
    text = DATE.sub(lambda m: " " if int(m.group(1)) <= 12 else m.group(), text)
    text = re.sub(r"(?<=\d)/(?=\d)", " / ", text)
    found = set()
    for match in NUMBER.finditer(text):
        token = match.group().lstrip("+−-")
        if "," in token or "." in token or int(token) >= 10:
            found.add(token)
    return found


def _said(token: str, script: str) -> bool:
    return re.search(r"(?<![\d,.])" + re.escape(token) + r"(?![\d]|[.,]\d)", script) is not None


def spoken(section: str) -> str:
    """Phần được nói của một mục: bỏ dòng chỉ dẫn "Chỉ vào", vì dòng đó không đọc thành tiếng."""
    return "\n".join(line for line in section.splitlines()
                     if not line.lstrip("*_ ").startswith("Chỉ vào"))


def missing_numbers(shown: dict[int, str], sections: dict[int, str]) -> list[str]:
    found = []
    for index, text in sorted(shown.items()):
        script = spoken(sections.get(index, ""))
        found += [f"slide {index}: số {token} không có trong lời đọc"
                  for token in sorted(numbers(text)) if not _said(token, script)]
    return found


def unpaired_terms(shown: dict[int, str]) -> list[str]:
    found = []
    for index, text in sorted(shown.items()):
        lower = text.lower()
        found += [f"slide {index}: có “{term.vi}” nhưng thiếu “{term.en}”"
                  for term in glossary.PAIRED
                  if term.vi.lower() in lower and term.en.lower() not in lower]
    return found


def banned_words(named_texts: Iterable[tuple[str, str]]) -> list[str]:
    return [f"{name}: dùng chữ viết tắt {word}" for name, text in named_texts
            for word in BANNED if re.search(rf"\b{word}\b", text)]


def unsourced_script_numbers(script: str, reference: str) -> list[str]:
    found = []
    derived_percents = derived.percent_tokens(reference)
    for line in script.splitlines():
        for token, shown in check_numbers.tokens(line):
            if token in check_numbers.EXTERNAL or token in derived_percents:
                continue
            if "/" in token:
                ok = check_numbers._fraction_present(*token.split("/"), reference)
            elif token.endswith("%"):
                number = token[:-1]
                ok = re.search(rf"(?<![\d,]){re.escape(number)}(?:–\d+)?%|–{re.escape(number)}%",
                               reference) is not None
            else:
                ok = check_numbers._present(token, reference)
            if not ok:
                found.append(f"kịch bản: số {shown} không có trong bản gọn")
    return sorted(set(found))


def problems(pptx: Path, script_path: Path = SCRIPT, reference: str | None = None, *,
             main: int | None = None, glossary_rules: bool = True) -> list[str]:
    """`main`: chỉ đối chiếu slide 1..main (phụ lục không có lời đọc); mặc định mọi slide."""
    script = script_path.read_text(encoding="utf-8")
    sections = script_sections(script_path)
    count = main or len(Presentation(str(pptx)).slides)
    found: list[str] = []
    if sorted(sections) != list(range(1, count + 1)):
        found.append(f"kịch bản có mục {sorted(sections)}, bộ slide có {count} slide")
    shown = {index: text for index, text in slide_texts(pptx).items() if index <= count}
    found += missing_numbers(shown, sections)
    if glossary_rules:
        found += unpaired_terms(shown)
        found += banned_words([*((f"slide {i}", t) for i, t in shown.items()),
                               ("kịch bản", script)])
        if glossary.markdown_table() not in script:
            found.append("kịch bản: bảng thuật ngữ khác glossary.markdown_table()")
    found += unsourced_script_numbers(script, check_numbers.corpus() if reference is None
                                      else reference)
    return found


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--script", type=Path, default=SCRIPT)
    parser.add_argument("--main", type=int, help="chỉ đối chiếu slide 1..N (bỏ phụ lục)")
    parser.add_argument("--no-glossary", action="store_true",
                        help="bỏ luật cặp thuật ngữ, chữ viết tắt cấm và bảng thuật ngữ")
    parser.add_argument("--source", type=Path, action="append",
                        help="DOCX nguồn của luật 5 thay cho mặc định của check_numbers")
    args = parser.parse_args()
    reference = check_numbers.corpus(args.source) if args.source else None
    found = problems(args.pptx, args.script, reference, main=args.main,
                     glossary_rules=not args.no_glossary)
    print(f"{args.pptx.name} ↔ {args.script.name}: {len(found)} lệch")
    for line in found:
        print("  " + line)
    raise SystemExit(1 if found else 0)


if __name__ == "__main__":
    main()

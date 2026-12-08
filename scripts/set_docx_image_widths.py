"""Đặt lại bề rộng một số hình trong DOCX đã dựng, giữ nguyên tỉ lệ.

Pandoc thu mọi ảnh rộng hơn vùng chữ về khoảng 14,82 cm. Bản gọn có bốn hình được chỉnh tay
về 15,5 cm hoặc 15 cm (Hình 1.1, Hình 4.2 và hai ảnh giao diện); bước này làm lại việc đó sau
khi dựng. Hình được nhận theo nội dung tệp (SHA-256 của ảnh nguồn so với ảnh trong gói), không
theo tên trong gói, vì Pandoc đặt lại tên ảnh. Chỉ sửa hai thẻ kích thước của đúng các hình đó;
phần còn lại của `word/document.xml` giữ nguyên từng byte.

    .venv/Scripts/python.exe -m scripts.set_docx_image_widths report/X.docx \
        --width report/gon_figures/o01_system_overview.png=15.5
"""

from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

EMU_PER_CM = 360_000
INLINE = re.compile(r"<wp:inline\b.*?</wp:inline>", re.S)
EMBED = re.compile(r'r:embed="([^"]+)"')
EXTENT = re.compile(r'<wp:extent cx="(\d+)" cy="(\d+)"')
XFRM_EXT = re.compile(r'(<a:xfrm>.*?<a:ext )cx="\d+" cy="\d+"', re.S)
REL = re.compile(r"<Relationship\b[^>]*>")


def _attr(tag: str, name: str) -> str | None:
    found = re.search(rf'\b{name}="([^"]*)"', tag)
    return found.group(1) if found else None


def media_targets(rels_xml: str) -> dict[str, str]:
    """rId → đường dẫn trong gói (`word/media/...`) của các quan hệ ảnh."""
    out = {}
    for tag in REL.findall(rels_xml):
        rid, target, kind = _attr(tag, "Id"), _attr(tag, "Target"), _attr(tag, "Type")
        if rid and target and kind and kind.endswith("/image"):
            out[rid] = "word/" + target.lstrip("/").removeprefix("word/")
    return out


def _resize(segment: str, width_cm: float) -> str:
    old = EXTENT.search(segment)
    if old is None:
        raise ValueError("hình không có thẻ wp:extent")
    cx_old, cy_old = int(old.group(1)), int(old.group(2))
    cx = round(width_cm * EMU_PER_CM)
    cy = round(cy_old * cx / cx_old)
    segment = EXTENT.sub(f'<wp:extent cx="{cx}" cy="{cy}"', segment, count=1)
    resized, count = XFRM_EXT.subn(rf'\g<1>cx="{cx}" cy="{cy}"', segment, count=1)
    if count != 1:
        raise ValueError("hình không có thẻ a:xfrm/a:ext")
    return resized


def set_widths(docx: Path, widths: dict[Path, float]) -> dict[Path, int]:
    """Đổi bề rộng các hình khớp ảnh nguồn; trả số hình đã đổi theo từng ảnh nguồn.

    Ảnh nguồn nào không khớp hình nào trong tệp thì báo lỗi và không ghi gì.
    """
    wanted = {hashlib.sha256(p.read_bytes()).hexdigest(): (p, cm) for p, cm in widths.items()}
    with zipfile.ZipFile(docx) as archive:
        xml = archive.read("word/document.xml").decode("utf-8")
        targets = media_targets(archive.read("word/_rels/document.xml.rels").decode("utf-8"))
        digest = {rid: hashlib.sha256(archive.read(path)).hexdigest()
                  for rid, path in targets.items()}
    counts = {p: 0 for p in widths}

    def replace(match: re.Match[str]) -> str:
        segment = match.group(0)
        embed = EMBED.search(segment)
        hit = wanted.get(digest.get(embed.group(1), "")) if embed else None
        if hit is None:
            return segment
        counts[hit[0]] += 1
        return _resize(segment, hit[1])

    updated = INLINE.sub(replace, xml)
    missing = [str(p) for p, n in counts.items() if n == 0]
    if missing:
        raise ValueError(f"không tìm thấy hình nào khớp: {', '.join(missing)}")
    _rewrite(docx, "word/document.xml", updated.encode("utf-8"))
    return counts


def _rewrite(docx: Path, name: str, data: bytes) -> None:
    """Ghi lại gói với một phần thay nội dung, giữ thứ tự và cách nén của các phần khác."""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".docx", dir=docx.parent) as tmp:
        temp = Path(tmp.name)
    try:
        with zipfile.ZipFile(docx) as src, zipfile.ZipFile(temp, "w") as dst:
            for info in src.infolist():
                dst.writestr(info, data if info.filename == name else src.read(info.filename))
        shutil.move(temp, docx)
    finally:
        temp.unlink(missing_ok=True)


def parse_width(text: str) -> tuple[Path, float]:
    path, _, cm = text.rpartition("=")
    if not path or not cm:
        raise argparse.ArgumentTypeError(f"cần dạng đường_dẫn=cm, nhận '{text}'")
    width = float(cm.replace(",", "."))
    if not 1.0 <= width <= 17.0:
        raise argparse.ArgumentTypeError(f"bề rộng {width} cm ngoài khoảng 1–17 cm")
    return Path(path), width


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path)
    parser.add_argument("--width", type=parse_width, action="append", required=True,
                        help="ảnh nguồn và bề rộng mới, ví dụ report/gon_figures/a.png=15.5")
    args = parser.parse_args()
    widths = dict(args.width)
    for path in widths:
        if not path.is_file():
            raise SystemExit(f"không có tệp ảnh: {path}")
    try:
        counts = set_widths(args.docx, widths)
    except ValueError as error:
        raise SystemExit(str(error)) from error
    for path, count in counts.items():
        print(f"{path}: {count} hình → {widths[path]} cm")


if __name__ == "__main__":
    main()

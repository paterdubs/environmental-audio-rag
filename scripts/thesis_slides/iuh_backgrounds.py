"""Tách bốn ảnh nền của template PowerPoint IUH bản v2 (16:9) cho bộ slide hội đồng v6.

Người dùng (21/12) đưa bộ template mới của trường (`report/drive-download-…/Template Powerpoint v2
(ty le 16-9).pptx`) và muốn đổi mạnh hình thức slide theo đó. Template đặt nền của mỗi layout là
một ảnh JPG 8000 × 4500: bìa (dải chevron, ảnh tòa nhà mờ), nội dung (header xanh có logo, dải chữ
dọc "Innovation - Unity - Humanity", tab xanh viền vàng góc dưới trái), nền xanh có hoa văn, và
slide kết (ảnh trong khung lục giác). Script chép bốn ảnh đó, thu về 3200 × 1800 (đủ cho máy chiếu
1080p, nhẹ hơn khoảng 10 lần), vào `report/slide_figures/iuh2_*.jpg`.

    .venv/Scripts/python.exe -m scripts.thesis_slides.iuh_backgrounds
"""

from __future__ import annotations

import argparse
import io
import re
import zipfile
from pathlib import Path

from PIL import Image

from scripts.thesis_slides import ui

TEMPLATE = (ui.ROOT / "report" / "drive-download-20261221T052134Z-1-001"
            / "Template Powerpoint v2 (ty le 16-9).pptx")
# Tên layout trong template → tên ảnh nền.
LAYOUTS = {
    "Title Slide": "cover",
    "Title and Content": "content",
    "Title Only": "blue",
    "Slide End": "end",
}
SIZE = (3200, 1800)


def background_path(kind: str) -> Path:
    return ui.SLIDE_FIG / f"iuh2_{kind}.jpg"


def _layout_images(archive: zipfile.ZipFile) -> dict[str, str]:
    """Tên layout → đường dẫn ảnh nền trong gói pptx."""
    found: dict[str, str] = {}
    for name in archive.namelist():
        match = re.fullmatch(r"ppt/slideLayouts/(slideLayout\d+)\.xml", name)
        if not match:
            continue
        xml = archive.read(name).decode("utf-8")
        title = re.search(r'<p:cSld name="([^"]+)"', xml)
        if not title or title.group(1) not in LAYOUTS or "<p:bg><p:bgPr><a:blipFill" not in xml:
            continue
        r_id = re.search(r'<p:bg><p:bgPr><a:blipFill[^>]*><a:blip r:embed="([^"]+)"', xml).group(1)
        rels = archive.read(f"ppt/slideLayouts/_rels/{match.group(1)}.xml.rels").decode("utf-8")
        target = re.search(rf'Id="{r_id}"[^>]*Target="\.\./media/([^"]+)"', rels).group(1)
        found[title.group(1)] = f"ppt/media/{target}"
    return found


def extract(template: Path = TEMPLATE) -> list[Path]:
    written = []
    with zipfile.ZipFile(template) as archive:
        images = _layout_images(archive)
        missing = set(LAYOUTS) - set(images)
        if missing:
            raise ValueError(f"Template thiếu ảnh nền cho layout {sorted(missing)}")
        for layout, kind in LAYOUTS.items():
            with Image.open(io.BytesIO(archive.read(images[layout]))) as image:
                resized = image.convert("RGB").resize(SIZE, Image.Resampling.LANCZOS)
            path = background_path(kind)
            path.parent.mkdir(parents=True, exist_ok=True)
            resized.save(path, "JPEG", quality=90, optimize=True)
            written.append(path)
    return written


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--template", type=Path, default=TEMPLATE)
    args = parser.parse_args()
    for path in extract(args.template):
        print(path)


if __name__ == "__main__":
    main()

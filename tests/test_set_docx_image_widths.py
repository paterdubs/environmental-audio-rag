"""Kiểm bước đặt lại bề rộng hình sau khi dựng DOCX."""

from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path

import pytest

from scripts.set_docx_image_widths import media_targets, parse_width, set_widths

IMAGE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"


def _inline(rid: str, cx: int, cy: int) -> str:
    return (
        f'<wp:inline><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="1" name="P"/>'
        f'<a:graphic><a:graphicData><pic:pic><pic:blipFill><a:blip r:embed="{rid}"/>'
        f'</pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/>'
        f"</a:xfrm></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline>"
    )


def _docx(tmp_path: Path) -> Path:
    path = tmp_path / "x.docx"
    rels = (
        '<Relationships>'
        f'<Relationship Id="rId1" Type="{IMAGE_REL}" Target="media/a.png"/>'
        f'<Relationship Id="rIdFig2" Type="{IMAGE_REL}" Target="media/b.png"/>'
        '</Relationships>'
    )
    body = f"<w:body><w:p>{_inline('rId1', 5335200, 2667600)}</w:p>" \
           f"<w:p>{_inline('rIdFig2', 5335200, 1000000)}</w:p></w:body>"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("[Content_Types].xml", "<Types/>")
        archive.writestr("word/document.xml", body)
        archive.writestr("word/_rels/document.xml.rels", rels)
        archive.writestr("word/media/a.png", b"anh-a")
        archive.writestr("word/media/b.png", b"anh-b")
    return path


def _extents(path: Path) -> list[tuple[int, int, int, int]]:
    with zipfile.ZipFile(path) as archive:
        xml = archive.read("word/document.xml").decode("utf-8")
    out = []
    for seg in re.findall(r"<wp:inline.*?</wp:inline>", xml, re.S):
        e = re.search(r'<wp:extent cx="(\d+)" cy="(\d+)"', seg)
        x = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', seg)
        out.append((int(e.group(1)), int(e.group(2)), int(x.group(1)), int(x.group(2))))
    return out


def test_resizes_only_matching_image_and_keeps_aspect(tmp_path):
    docx = _docx(tmp_path)
    source = tmp_path / "a.png"
    source.write_bytes(b"anh-a")

    counts = set_widths(docx, {source: 15.5})

    assert counts == {source: 1}
    first, second = _extents(docx)
    assert first == (5580000, 2790000, 5580000, 2790000)
    assert second == (5335200, 1000000, 5335200, 1000000)


def test_unmatched_source_raises_and_leaves_file_untouched(tmp_path):
    docx = _docx(tmp_path)
    before = docx.read_bytes()
    stranger = tmp_path / "c.png"
    stranger.write_bytes(b"khong-co-trong-goi")

    with pytest.raises(ValueError, match="không tìm thấy"):
        set_widths(docx, {stranger: 15.5})

    assert docx.read_bytes() == before


def test_other_parts_are_copied_byte_for_byte(tmp_path):
    docx = _docx(tmp_path)
    source = tmp_path / "b.png"
    source.write_bytes(b"anh-b")

    set_widths(docx, {source: 15.0})

    with zipfile.ZipFile(docx) as archive:
        assert archive.read("word/media/a.png") == b"anh-a"
        assert archive.read("word/_rels/document.xml.rels").startswith(b"<Relationships>")
        assert [i.filename for i in archive.infolist()][0] == "[Content_Types].xml"


def test_media_targets_keeps_only_image_relations():
    rels = (
        f'<Relationship Id="rId3" Type="{IMAGE_REL}" Target="media/z.png"/>'
        '<Relationship Id="rId4" Type="http://x/styles" Target="styles.xml"/>'
    )
    assert media_targets(rels) == {"rId3": "word/media/z.png"}


@pytest.mark.parametrize("text", ["a.png", "a.png=", "a.png=0.5", "a.png=40"])
def test_parse_width_rejects_bad_values(text):
    with pytest.raises(argparse.ArgumentTypeError):
        parse_width(text)


def test_parse_width_accepts_decimal_comma():
    assert parse_width("x/a.png=15,5") == (Path("x/a.png"), 15.5)

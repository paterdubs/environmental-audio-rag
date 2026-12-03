"""Hình tổng quan toàn hệ thống (Hình 1.1 của bản khóa luận tinh gọn) và bản HTML tương tác.

Một trang dọc ba vùng: người dùng và giao diện; phần trực tuyến (Docker Compose, llama.cpp, ổ đĩa
gắn chỉ đọc); quy trình nghiên cứu ngoại tuyến. Hai luồng thao tác đánh số (tải lên 1–7, hỏi đáp
A–G), dấu đóng góp ★ và nhãn mục cho biết nơi trình bày chi tiết. Số liệu đọc từ mã và manifest
(`scripts.system_overview_facts`); ảnh giao diện thu nhỏ cắt từ docs/demo_screenshots.

    .venv/Scripts/python.exe -m scripts.build_system_overview

Ra: report/gon_figures/o01_system_overview.{svg,png,pdf} và report/so_do_tong_quan_he_thong.html.
PNG và PDF xuất bằng Chromium của Playwright (services/frontend), kèm bộ kiểm chữ tràn khung, chữ
đè nhau và cỡ chữ in tối thiểu; kiểm không đạt thì lệnh dừng với mã lỗi.
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import shutil
import subprocess
import sys
from pathlib import Path

from scripts.svg_figure import LEADING, MUTED, Canvas, text_width
from scripts.system_overview_facts import OverviewFacts, collect, fmt
from scripts.system_overview_layout import (
    BODY,
    CM,
    KIND,
    LOCKED,
    PAD,
    Box,
    P,
    W,
    _lead,
    badge,
    body,
    card,
    chip,
    chip_height,
    facts_line,
    flow_arrow,
    glyph,
    logo_row,
    shield,
    star,
    tag,
    wrapped,
)

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "report" / "gon_figures"
STEM = "o01_system_overview"
HTML_OUT = ROOT / "report" / "so_do_tong_quan_he_thong.html"
SHOTS = ROOT / "docs" / "demo_screenshots"
FRONTEND = ROOT / "services" / "frontend"
MAX_HEIGHT_CM = 20.6  # vùng chữ cao 23,7 cm, chừa chỗ cho chú thích và ghi chú
TITLE = "Tổng quan hệ thống"
DESCRIPTION = ("Ba vùng: người dùng và giao diện web; phần trực tuyến gồm dịch vụ API, dịch vụ suy "
               "luận, kho sự kiện, llama.cpp và ổ đĩa gắn chỉ đọc; quy trình nghiên cứu ngoại "
               "tuyến gồm chuẩn bị dữ liệu, huấn luyện, đánh giá và khóa kết quả.")
# (tệp ảnh, vùng cắt trái-trên-phải-dưới theo pixel); tỷ lệ 2,2:1 như khung ảnh trên hình.
THUMB_RATIO = 2.2
THUMBS = {
    "upload": ("01-overview.png", (660, 535, 2190, 1230)),
    "filters": ("03-filter-chip.png", (24, 80, 1476, 740)),
    "answer": ("04-rag-evidence.png", (24, 50, 1476, 710)),
}
RIGHT_W = 84.0


def thumbnails(width_px: int = 760) -> dict[str, str]:
    """Ảnh giao diện thu nhỏ dạng data URI (JPEG), để tệp SVG và HTML tự chứa."""
    from PIL import Image

    out = {}
    for key, (name, crop) in THUMBS.items():
        with Image.open(SHOTS / name) as image:
            part = image.convert("RGB").crop(crop)
        height = round(width_px * part.height / part.width)
        buffer = io.BytesIO()
        part.resize((width_px, height), Image.LANCZOS).save(buffer, "JPEG", quality=90)
        out[key] = "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode()
    return out


# ------------------------------------------------------------------ vùng 1: người dùng
PANELS = (
    ("upload", "Tải tệp, xem bản ghi",
     "{families}, mô tả mỗi lớp một dòng; bấm một sự kiện để nghe."),
    ("filters", "Hỏi, sửa thẻ bộ lọc",
     "Câu hỏi thành bộ lọc dạng thẻ; sửa lớp và quan hệ thời gian trước khi tìm."),
    ("answer", "Đọc câu trả lời, nghe bằng chứng",
     "Thẻ bản ghi khớp kèm khoảng thời gian; bấm để mở đúng đoạn và phát."),
)


def ui_zone(c: Canvas, facts: OverviewFacts, thumbs: dict[str, str], top: float
            ) -> dict[str, Box]:
    lines = facts_line(facts)
    inner = W - 2 * P - 12
    pw = (inner - 2 * 7) / 3
    image_w = pw - 8
    image_h = image_w / THUMB_RATIO
    desc_rows = [wrapped(desc.format(**lines), image_w, max_lines=2) for *_, desc in PANELS]
    panel_h = 12 + image_h + 4 + 2 * BODY * LEADING + 3
    zone = Box(P, top, W - 2 * P, 17 + panel_h + 5)
    card(c, zone, "plain", "z-ui")
    baseline = top + 11
    width = c.text(P + 6, baseline, "NGƯỜI DÙNG VÀ GIAO DIỆN WEB", size=8, bold=True, box="z-ui")
    tag(c, f"Mục {facts.sections['ui']}", P + 6 + width + 5, baseline, "z-ui")
    logo_row(c, (("react", "React"), ("typescript", "TypeScript"), ("vite", "Vite"),
                 ("reactquery", "TanStack Query")), W - P - 6, baseline, "z-ui")
    boxes = {}
    for index, ((key, title, _), rows) in enumerate(zip(PANELS, desc_rows, strict=True)):
        box = Box(P + 6 + index * (pw + 7), top + 17, pw, panel_h)
        boxes[key] = box
        with c.group(data_node=f"ui-{key}"):
            card(c, box, "white", f"p-{key}")
            c.text(box.x + 4, box.y + 9, title, size=7.5, bold=True, box=f"p-{key}")
            c.image(thumbs[key], box.x + 4, box.y + 12, image_w, image_h)
            body(c, box.x + 4, box.y + 12 + image_h + 4 + BODY * 0.9, rows, f"p-{key}")
    boxes["zone"] = zone
    return boxes


# ------------------------------------------------------------------ vùng 2: trực tuyến
API_CHIPS = (
    ("Nhận {formats}, tối đa {max_mb} MB, {max_s} s", (), False),
    ("Mã băm SHA-256: tệp đã có thì trả mã bản ghi cũ", (), False),
    ("Ghi {upload_tables} bảng trong một giao dịch; lỗi thì hoàn tác, xóa tệp", (), True),
    ("Phân tích câu hỏi thành bộ lọc; lỗi thì đặt bộ lọc bằng tay", (), True),
    ("Lọc cứng, xếp hạng cosine; chế độ bổ sung lấp chỗ trống", (4,), False),
    ("Chỉ trích bản ghi khớp bộ lọc; gần khớp ghi riêng", (), True),
)
PIPELINE = (  # (khóa chữ hoặc chữ, hình, loại ô, dấu đóng góp)
    ("Giải mã tệp, đơn kênh 16 kHz", "wave", "white", ()),
    ("Log-mel 128 dải, khung 10 ms", "spec", "white", ()),
    ("window", "windows", "white", ()),
    ("ensemble", "nn", "model", ()),
    ("probs", "heat", "white", ()),
    ("cSEBB tách hộp sự kiện", "boxes", "white", ()),
    ("LBR ứng dụng: dời biên, chấm lại", "refine", "model", (5,)),
    ("Dòng thời gian sự kiện", "timeline", "white", ()),
    ("Mô tả theo mẫu Việt, Anh, có rào đón", "text", "model", ()),
    ("Tài liệu truy hồi", "doc", "white", ()),
    ("vector", "vector", "store", ()),
)


def _api_card(c: Canvas, facts: OverviewFacts, box_x: float, top: float, width: float
              ) -> Box:
    values = {"formats": facts.formats, "max_mb": facts.max_mb, "max_s": fmt(facts.max_s),
              "upload_tables": len(facts.upload_tables)}
    texts = [t.format(**values) for t, *_ in API_CHIPS]
    cw = (width - 2 * 4 - 2 * 3) / 3
    heights = [chip_height(t, cw, shields=sh, stars=st)
               for t, (_, st, sh) in zip(texts, API_CHIPS, strict=True)]
    row_h = (max(heights[:3]), max(heights[3:]))
    box = Box(box_x, top, width, 15 + row_h[0] + 4 + row_h[1] + 4)
    with c.group(data_node="api"):
        card(c, box, "plain", "api", sw=0.8)
        baseline = top + 10.5
        c.logo("fastapi", box.x + 4, baseline - 7.2, 8)
        x = box.x + 14.5
        x += c.text(x, baseline, "Dịch vụ API (FastAPI)", size=8, bold=True, box="api") + 6
        shield(c, x, baseline - 6.4)
        x += 9
        x += c.text(x, baseline, "không nạp PyTorch", size=BODY, fill=MUTED, box="api") + 8
        c.text(box.right - 4, baseline, "dịch vụ phụ thuộc lỗi → mã 503", size=BODY, fill=MUTED,
               anchor="end", box="api")
        for index, (text, (_, stars, shields)) in enumerate(zip(texts, API_CHIPS, strict=True)):
            row, col = divmod(index, 3)
            y = top + 15 + (row_h[0] + 4 if row else 0)
            chip(c, Box(box.x + 4 + col * (cw + 3), y, cw, row_h[row]), text, "white",
                 f"api-{index}", stars=stars, shields=shields)
    return box


def _inference_card(c: Canvas, facts: OverviewFacts, box: Box) -> None:
    lines = facts_line(facts)
    cw = (box.w - 2 * 4 - 3 * 6) / 4
    texts = [lines.get(t, t) for t, *_ in PIPELINE]
    ch = max(chip_height(t, cw, glyph_kind="wave", stars=p[3])
             for t, p in zip(texts, PIPELINE, strict=True))
    with c.group(data_node="inference"):
        card(c, box, "model", "inference", sw=0.8)
        baseline = box.y + 10.5
        x = box.x + 4
        for slug in ("fastapi", "pytorch", "huggingface"):
            c.logo(slug, x, baseline - 7.2, 8)
            x += 11.5
        x += c.text(x, baseline, "Dịch vụ suy luận (CPU)", size=8, bold=True,
                    box="inference") + 10
        badge(c, "4", x, baseline - 2.6, "upload")
        c.text(box.right - 4, baseline, "nạp một lần khi khởi động", size=BODY, fill=MUTED,
               anchor="end", box="inference")
        cells = []
        for index in range(12):
            row, col = divmod(index, 4)
            col = col if row % 2 == 0 else 3 - col
            cells.append(Box(box.x + 4 + col * (cw + 6), box.y + 15 + row * (ch + 6), cw, ch))
        for index, (text, (_, kind, fill, stars)) in enumerate(zip(texts, PIPELINE,
                                                                     strict=True)):
            chip(c, cells[index], text, fill, f"inf-{index + 1}", glyph_kind=kind,
                 stars=stars, data_flow="upload", data_step="4")
        for a, b in zip(cells[:10], cells[1:11], strict=True):
            if abs(a.y - b.y) < 0.1:
                start, end = ((a.right, a.y + ch / 2), (b.x, b.y + ch / 2)) if b.x > a.x \
                    else ((a.x, a.y + ch / 2), (b.right, b.y + ch / 2))
            else:
                start, end = (a.cx, a.bottom), (b.cx, b.y)
            c.arrow((start, end), color=MUTED, sw=0.6, data_flow="upload", data_step="4")
        chip(c, cells[11], "Nhúng câu hỏi khi truy vấn", "query", "inf-query",
             glyph_kind="query", dash="2 1.4", data_flow="query", data_step="E")


def online_zone(c: Canvas, facts: OverviewFacts, top: float) -> dict[str, Box]:
    compose_w = W - 2 * P - RIGHT_W - 8
    inner_x = P + 6
    inner_w = compose_w - 12
    index = len(c.items)  # khung Compose chèn vào đây để nằm dưới mọi thẻ bên trong
    api = _api_card(c, facts, inner_x, top + 7, inner_w)
    row_top = api.bottom + 24
    inf_w = inner_w - 90 - 8
    cw = (inf_w - 2 * 4 - 3 * 6) / 4
    texts = [facts_line(facts).get(t, t) for t, *_ in PIPELINE]
    ch = max(chip_height(t, cw, glyph_kind="wave", stars=p[3])
             for t, p in zip(texts, PIPELINE, strict=True))
    row_h = 15 + 3 * ch + 2 * 6 + 4
    store = Box(inner_x, row_top, 90, row_h)
    inference = Box(inner_x + 98, row_top, inf_w, row_h)
    compose = Box(P, top, compose_w, row_top + row_h + 15 - top)
    _store_card(c, facts, store)
    _inference_card(c, facts, inference)
    frame = Canvas(0, 0)
    frame.rect(compose.x, compose.y, compose.w, compose.h, fill="#FFFFFF", stroke="#5A8FCB",
               sw=0.8, rx=4, dash="3 2", box_id="compose")
    c.items[index:index] = frame.items
    c.boxes["compose"] = (compose.x, compose.y, compose.w, compose.h)
    baseline = compose.bottom - 4
    c.logo("docker", compose.x + 6, baseline - 7.4, 9)
    x = compose.x + 18
    x += c.text(x, baseline, "Docker Compose: ba dịch vụ api, inference, db", size=7.5,
                bold=True, box="compose") + 5
    tag(c, f"Mục {facts.sections['architecture']}–{facts.sections['store']}", x, baseline,
        "compose")
    right_x = P + compose_w + 8
    llm = _llm_card(c, facts, Box(right_x, top + 7, RIGHT_W, 0))
    disk = _disk_card(c, facts, right_x, row_top + row_h)
    return {"api": api, "store": store, "inference": inference, "compose": compose,
            "llm": llm, "disk": disk}


def _store_card(c: Canvas, facts: OverviewFacts, box: Box) -> None:
    lines = facts_line(facts)
    width = box.w - 8
    with c.group(data_node="store"):
        card(c, box, "store", "store", sw=0.8)
        glyph(c, "db", box.x + 4, box.y + 3.6)
        c.text(box.x + 15, box.y + 10.5, "Kho sự kiện", size=8, bold=True, box="store")
        y = box.y + 20
        y = body(c, box.x + 4, y, wrapped("PostgreSQL 16 + pgvector", width), "store",
                 bold=True)
        items = (lines["tables"], "Bảng bằng chứng nối mô tả với sự kiện",
                 "Lọc và xếp hạng vector (cosine) trong một câu SQL")
        for text in items:
            y = body(c, box.x + 4, y + 2.2, wrapped(text, width), "store")
        relation = ("Điều kiện: lớp, thời lượng, trước, sau, chồng nhau, nằm trong")
        rows = wrapped(relation, width - 14)
        body(c, box.x + 4, y + 2.2, rows, "store")
        star(c, 4, box.right - 13, y + 2.2 - BODY * 0.35)
        tag(c, f"Mục {facts.sections['store']}", box.x + 4, box.bottom - 3.5, "store")


def _llm_card(c: Canvas, facts: OverviewFacts, frame: Box) -> Box:
    lines = facts_line(facts)
    width = frame.w - 8
    blocks = [("chạy trên GPU của máy, ngoài Compose", False, False),
              (lines["llm"], True, False),
              ("Câu hỏi → bộ lọc JSON theo " + lines["schema"], False, False),
              ("Không chạy thì API trả 503, vẫn đặt bộ lọc bằng tay", False, True),
              (f"Mô tả bằng LLM chỉ dùng trong thí nghiệm (Mục {facts.sections['rq2']})", False,
               False)]
    rows = [(wrapped(t, width - (9 if s else 0), bold=b), b, s) for t, b, s in blocks]
    height = 15 + sum(len(r) * BODY * LEADING + 2.4 for r, _, _ in rows) + 2
    box = Box(frame.x, frame.y, frame.w, height)
    with c.group(data_node="llm"):
        card(c, box, "model", "llm", sw=0.8)
        c.logo("qwen", box.x + 4, box.y + 3.3, 8)
        c.text(box.x + 15, box.y + 10.5, "llama.cpp", size=8, bold=True, box="llm")
        y = box.y + 21
        for text_rows, bold, has_shield in rows:
            x = box.x + 4
            if has_shield:
                shield(c, x, y - 6.2)
                x += 9
            y = body(c, x, y, text_rows, "llm", bold=bold) + 2.4
    return box


def _disk_card(c: Canvas, facts: OverviewFacts, x: float, bottom: float) -> Box:
    width = RIGHT_W - 8
    text = (f"Trọng số {facts.folds} mô hình; tham số cSEBB, LBR, ngưỡng rào đón; "
            "BGE-M3 tải sẵn, chạy không cần mạng")
    rows = wrapped(text, width)
    height = 15 + len(rows) * BODY * LEADING + 4
    box = Box(x, bottom - height, RIGHT_W, height)
    with c.group(data_node="disk"):
        card(c, box, "offline", "disk", sw=0.8)
        glyph(c, "db", box.x + 4, box.y + 3.6)
        c.text(box.x + 15, box.y + 10.5, "Ổ đĩa, gắn chỉ đọc", size=8, bold=True, box="disk")
        body(c, box.x + 4, box.y + 20, rows, "disk")
    return box


# ------------------------------------------------------------------ vùng 3: ngoại tuyến
OFFLINE_ROWS = (  # (nhãn hàng, khóa mục, có mũi tên nối, [(chữ hoặc khóa, dấu đóng góp)])
    ("Dữ liệu", "data", True, (
        ("zenodo", ()), ("D0 kiểm tệp nén (MD5)", ()), ("D1 kiểm kê, trích log-mel", ()),
        ("D2 chuẩn hóa nhãn", ()), ("dedup", (3,)), ("split", ()))),
    ("Huấn luyện", "sed", True, (
        ("Frame-MobileNet tiền huấn luyện AudioSet", ()), ("folds", ()),
        ("Chọn ngưỡng, cSEBB trên dự đoán ngoài mẫu", (6,)),
        ("LBR: hai bộ cây tăng cường, học chéo lồng nhau", (5,)),
        ("Hệ cơ sở + LBR chính (báo cáo), LBR ứng dụng (minh họa)", ()))),
    ("Đánh giá", "results", False, (
        ("rq1", (3,)),
        ("Câu hỏi nghiên cứu 2: mô tả theo mẫu, LLM tự do, LLM có ngữ pháp GBNF", (1, 2)),
        ("Câu hỏi nghiên cứu 3: chỉ lọc, chỉ ngữ nghĩa, kết hợp, bổ sung", (4,)),
        ("Tập kiểm tra đo một lần, ghi sổ; khóa SHA-256", (6,)))),
)
ROW_TAGS = {"data": "Mục {data}", "sed": "Mục {sed}–{lbr}", "results": "Chương {results}"}
LABEL_W = 56.0


def _min_width(text: str, stars: tuple[int, ...], lines: int) -> float | None:
    """Bề rộng ô nhỏ nhất để chữ vừa `lines` dòng (không tách từ), hoặc None nếu không thể."""
    lead = _lead(stars, False)
    longest = max(text_width(word, BODY) for word in text.split())
    width = max(longest, 20.0) + 2 * PAD + lead
    while width < 400:
        if len(wrapped(text, width - 2 * PAD, indent=lead)) <= lines and not any(
                row.endswith("-") for row in wrapped(text, width - 2 * PAD, indent=lead)):
            return width
        width += 1.0
    return None


def _row_widths(texts: list[str], stars: list[tuple[int, ...]], area: float) -> list[float]:
    """Số dòng nhỏ nhất mà cả hàng vừa bề rộng; phần dư chia theo độ dài chữ."""
    for lines in range(1, 6):
        widths = [_min_width(t, s, lines) for t, s in zip(texts, stars, strict=True)]
        if None in widths or sum(widths) > area:
            continue
        extra = area - sum(widths)
        natural = [text_width(t, BODY) for t in texts]
        return [w + extra * n / sum(natural) for w, n in zip(widths, natural, strict=True)]
    raise ValueError(f"hàng ô không vừa {area:.0f} pt: {texts}")


def offline_zone(c: Canvas, facts: OverviewFacts, top: float) -> Box:
    lines = facts_line(facts)
    zone_x, zone_w = P, W - 2 * P
    area_x = zone_x + 6 + LABEL_W
    area_w = zone_x + zone_w - 6 - area_x
    layout = []
    y = top + 15.5
    for label, key, arrows, items in OFFLINE_ROWS:
        texts = [lines.get(t, t) for t, _ in items]
        stars = [s for _, s in items]
        gap = 9.0 if arrows else 5.0
        widths = _row_widths(texts, stars, area_w - gap * (len(items) - 1))
        height = max(22.0, *(chip_height(t, w, stars=s)
                               for t, w, s in zip(texts, widths, stars, strict=True)))
        layout.append((label, key, arrows, texts, stars, widths, gap, y, height))
        y += height + 5
    zone = Box(zone_x, top, zone_w, y - top + 1)
    with c.group(data_node="offline", data_flow="research"):
        card(c, zone, "offline", "z-offline", sw=0.8)
        baseline = top + 10.5
        width = c.text(zone_x + 6, baseline, "QUY TRÌNH NGHIÊN CỨU (NGOẠI TUYẾN, CHẠY MỘT LẦN)",
                       size=8, bold=True, box="z-offline")
        logo_row(c, (("pytorch", "PyTorch"), ("scikitlearn", "scikit-learn")),
                 zone_x + zone_w - 6, baseline, "z-offline")
        for row, (label, key, arrows, texts, stars, widths, gap, ry, height) in enumerate(layout):
            c.text(zone_x + 6, ry + 8.2, label, size=7.5, bold=True, box="z-offline")
            tag(c, ROW_TAGS[key].format(**facts.sections), zone_x + 6, ry + 18.5, "z-offline")
            x = area_x
            for index, (text, width, star_list) in enumerate(zip(texts, widths, stars,
                                                                 strict=True)):
                chip(c, Box(x, ry, width, height), text, "white", f"off-{row}-{index}",
                     stars=star_list, data_step=f"R{row + 1}")
                if arrows and index < len(texts) - 1:
                    mid = ry + height / 2
                    c.arrow(((x + width + 0.8, mid), (x + width + gap - 0.8, mid)),
                            color=MUTED, sw=0.6)
                x += width + gap
    return zone


def quality_strip(c: Canvas, top: float) -> Box:
    box = Box(P, top, W - 2 * P, 15)
    with c.group(data_node="quality"):
        card(c, box, "white", "quality")
        baseline = top + 10.2
        x = box.x + 6
        x += c.text(x, baseline, "Kiểm thử, tái lập:", size=BODY, bold=True, box="quality") + 6
        for slug, name in (("pytest", "pytest"), ("ruff", "ruff"), ("vitest", "Vitest")):
            c.logo(slug, x, baseline - 6.8, 7.5)
            x += 10
            x += c.text(x, baseline, name, size=BODY, box="quality") + 7
        rest = "Playwright + axe · Python · đối chiếu số liệu báo cáo · GitHub Actions"
        c.text(x, baseline, rest, size=BODY, fill=MUTED, box="quality")
    return box


def legend(c: Canvas, facts: OverviewFacts, top: float) -> float:
    c.rect(P, top, W - 2 * P, 25, box_id="legend")
    y1, y2 = top + 8.5, top + 19.5
    x = P + 2
    x += c.text(x, y1, "Chú giải:", size=BODY, bold=True, box="legend") + 5
    for kind, name in (("plain", "bước chung"), ("model", "mô hình"), ("store", "lưu trữ"),
                       ("offline", "ngoại tuyến")):
        fill, stroke = KIND[kind]
        c.rect(x, y1 - 6, 9, 7, fill=fill, stroke=stroke, sw=0.6, rx=1.5)
        x += 11.5
        x += c.text(x, y1, name, size=BODY, box="legend") + 7
    badge(c, "1", x + 5, y1 - 2.4, "upload", sample=True)
    x += 12
    x += c.text(x, y1, "luồng tải lên (1–7)", size=BODY, box="legend") + 7
    badge(c, "A", x + 5, y1 - 2.4, "query", sample=True)
    x += 12
    c.text(x, y1, "luồng hỏi đáp (A–G)", size=BODY, box="legend")
    x = P + 2
    c.arrow(((x, y2 - 2.4), (x + 16, y2 - 2.4)), color=LOCKED, dash="2.4 1.6")
    x += 19
    x += c.text(x, y2, "trọng số, tham số đã khóa", size=BODY, box="legend") + 8
    x += star(c, 5, x, y2 - 2.4) + 3
    x += c.text(x, y2, f"đóng góp, đánh số như {facts.contrib_table}", size=BODY,
                box="legend") + 8
    shield(c, x, y2 - 6.4)
    x += 9
    x += c.text(x, y2, "ràng buộc chống sai", size=BODY, box="legend") + 8
    width = tag(c, "Mục, Chương", x, y2, "legend")
    c.text(x + width + 4, y2, "nơi trình bày chi tiết", size=BODY, box="legend")
    return top + 25


# ------------------------------------------------------------------ luồng và khung ngoài
def flows(c: Canvas, ui: dict[str, Box], on: dict[str, Box], offline: Box) -> None:
    api, store, inference, llm, disk = (on[k] for k in ("api", "store", "inference", "llm",
                                                        "disk"))
    gap_mid = (ui["zone"].bottom + api.y) / 2
    top, bottom = ui["upload"].bottom, api.y
    downs = (("1", "upload", ui["upload"], 0.62, False, "tải tệp"),
             ("7", "upload", ui["upload"], 0.90, True, "kết quả"),
             ("A", "query", ui["filters"], 0.18, False, "câu hỏi"),
             ("C", "query", ui["filters"], 0.46, True, "thẻ lọc"),
             ("D", "query", ui["filters"], 0.84, False, "truy vấn"),
             ("G", "query", ui["answer"], 0.15, True, "câu trả lời, bằng chứng"))
    for label, flow, panel, at, up, text in downs:
        x = panel.x + at * panel.w
        points = ((x, bottom), (x, top)) if up else ((x, top), (x, bottom))
        flow_arrow(c, points, flow, label, (x, gap_mid), text=text,
                   text_at=(x + 7.5, gap_mid + 2.4))
    mid = (api.bottom + store.y) / 2
    inner = ((store.x + 12, "2", "upload", True, "mã băm"), (store.x + 48, "6", "upload", False,
                                                              "ghi"),
             (store.x + 72, "F", "query", True, "SQL"))
    for x, label, flow, both, text in inner:
        flow_arrow(c, ((x, api.bottom), (x, store.y)), flow, label, (x, mid), both=both,
                   text=text, text_at=(x + 7.5, mid + 2.4))
    for x, label, flow, up, both, text in (
            (inference.x + 30, "3", "upload", False, False, "tệp âm thanh"),
            (inference.x + 100, "5", "upload", True, False, "kết quả phân tích"),
            (inference.right - 40, "E", "query", False, True, "câu hỏi")):
        points = ((x, inference.y), (x, api.bottom)) if up else ((x, api.bottom), (x, inference.y))
        flow_arrow(c, points, flow, label, (x, mid), both=both, text=text,
                   text_at=(x + 7.5, mid + 2.4))
    y = api.y + 24
    flow_arrow(c, ((api.right, y), (llm.x, y)), "query", "B", ((api.right + llm.x) / 2, y),
               both=True)
    with c.group(data_flow="locked", class_="edge"):
        c.arrow(((disk.x, disk.y + disk.h / 2), (inference.right, disk.y + disk.h / 2)),
                color=LOCKED, dash="2.4 1.6", sw=0.9)
        c.arrow(((disk.cx, offline.y), (disk.cx, disk.bottom)), color=LOCKED, dash="2.4 1.6",
                sw=0.9)
        c.text(disk.cx - 5, (offline.y + disk.bottom) / 2 + 2.4, "đã khóa", size=BODY,
               italic=True, fill=LOCKED, anchor="end", data_free="1")


def draw(facts: OverviewFacts, thumbs: dict[str, str]) -> Canvas:
    c = Canvas(W, 0)
    glyph(c, "laptop", P, 4.6)
    c.text(P + 17, 11.2, "Máy cá nhân: mọi thành phần chạy tại chỗ, dữ liệu không rời máy",
           size=BODY, italic=True, fill=MUTED, box="frame")
    ui = ui_zone(c, facts, thumbs, top=16)
    online = online_zone(c, facts, top=ui["zone"].bottom + 26)
    offline = offline_zone(c, facts, top=online["compose"].bottom + 12)
    quality = quality_strip(c, offline.bottom + 3)
    flows(c, ui, online, offline)
    frame = Canvas(0, 0)
    frame.rect(2.5, 2.5, W - 5, quality.bottom + 4 - 2.5, stroke="#9AA3AD", sw=0.6, rx=5,
               box_id="frame")
    c.items[0:0] = frame.items
    c.boxes["frame"] = frame.boxes["frame"]
    c.height = legend(c, facts, quality.bottom + 6) + 1
    if c.height > MAX_HEIGHT_CM * CM:
        raise ValueError(f"hình cao {c.height / CM:.2f} cm, vượt {MAX_HEIGHT_CM} cm")
    return c


# ------------------------------------------------------------------ xuất tệp
def render(svg: Path, png: Path, pdf: Path, dpi: int) -> None:
    """PNG và PDF bằng Chromium; bộ kiểm bố cục chạy trong trang và trả mã lỗi nếu hỏng."""
    node = shutil.which("node")
    if node is None:
        raise SystemExit("cần Node.js và Playwright trong services/frontend để xuất ảnh")
    command = [node, "scripts/render_figure.mjs", str(svg), "--png", str(png), "--pdf", str(pdf),
               "--width-cm", "15.5", "--dpi", str(dpi)]
    subprocess.run(command, cwd=FRONTEND, check=True)
    from PIL import Image

    with Image.open(png) as image:  # ghi dpi vào tệp để Word đặt đúng khổ khi chèn
        image.load()
    image.save(png, dpi=(dpi, dpi), optimize=True)


def manifest(facts: OverviewFacts, canvas: Canvas, dpi: int) -> dict:
    from dataclasses import asdict

    from ml.provenance import git_state

    values = asdict(facts)
    values["routes"] = sorted("{} {} {}".format(*r) for r in facts.routes)
    return {
        "git": git_state(ROOT),
        "size_cm": [round(canvas.width / CM, 2), round(canvas.height / CM, 2)],
        "dpi": dpi,
        "thumbnails": {k: {"file": f"docs/demo_screenshots/{n}", "crop": list(c)}
                       for k, (n, c) in THUMBS.items()},
        "icons": "report/assets/tech_icons (Simple Icons 16.38.1, CC0)",
        "facts": values,
    }


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT_DIR)
    parser.add_argument("--html", type=Path, default=HTML_OUT)
    parser.add_argument("--dpi", type=int, default=400)
    parser.add_argument("--no-render", action="store_true", help="chỉ ghi SVG và HTML")
    args = parser.parse_args()
    from scripts.system_overview_html import build_html

    facts = collect()
    canvas = draw(facts, thumbnails())
    svg = canvas.to_svg(TITLE, DESCRIPTION)
    args.output.mkdir(parents=True, exist_ok=True)
    svg_path = args.output / f"{STEM}.svg"
    svg_path.write_text(svg, encoding="utf-8")
    args.html.write_text(build_html(svg, facts), encoding="utf-8")
    print(f"Đã ghi {svg_path} ({canvas.width / CM:.2f} × {canvas.height / CM:.2f} cm) "
          f"và {args.html}")
    if not args.no_render:
        render(svg_path, args.output / f"{STEM}.png", args.output / f"{STEM}.pdf", args.dpi)
        (args.output / f"{STEM}.json").write_text(
            json.dumps(manifest(facts, canvas, args.dpi), ensure_ascii=False, indent=2),
            encoding="utf-8")


if __name__ == "__main__":
    main()

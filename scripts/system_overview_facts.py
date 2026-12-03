"""Số liệu cho hình tổng quan hệ thống, đọc từ mã, cấu hình, manifest và nguồn báo cáo.

Không có con số nào trên hình được gõ tay: tham số phục vụ đọc từ manifest của hệ cơ sở, giới hạn
tải lên từ `services/common/audio.py`, bảng từ migration, bảng được ghi khi tải lên từ câu
INSERT của kho, điểm truy cập từ decorator FastAPI, số mục từ tiêu đề trong `report/gon_src`.
Mã đổi mà hình không đổi theo thì các hàm ở đây hoặc test báo lỗi.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
GON_SRC = ROOT / "report" / "gon_src"
STORE = ROOT / "ml" / "retrieval" / "store.py"
DEMO_UP = ROOT / "scripts" / "demo_up.ps1"
SERVICE_SOURCES = tuple(ROOT / p for p in (
    "services/api/app/main.py", "services/api/app/recordings.py",
    "services/api/app/retrieval.py", "services/inference/app/main.py"))


@dataclass(frozen=True)
class OverviewFacts:
    formats: str
    max_mb: int
    max_s: float
    folds: int
    window_s: float
    hop_s: float
    recipe: str
    llm: str
    llm_quant: str
    embedding_dim: int
    coarse_classes: int
    polyphonic_classes: int
    families: int
    predicates: tuple[str, ...]
    tables: tuple[str, ...]
    upload_tables: tuple[str, ...]
    datasec_files: int
    datased_files: int
    dup_groups: int
    dup_cross: int
    review_cross: int
    split_sed: tuple[int, int, int]
    routes: frozenset[tuple[str, str, str]]
    lbr_mode: str
    sections: dict[str, str]
    contrib_table: str


# Khóa → (tệp chương, đầu tiêu đề mục); None = cả chương.
SECTION_KEYS = {
    "data": ("03_du_lieu", "Quy trình chuẩn bị dữ liệu"),
    "classifier": ("04_phuong_phap", "Mô hình phân loại trên DataSEC"),
    "sed": ("04_phuong_phap", "Mô hình phát hiện sự kiện"),
    "lbr": ("04_phuong_phap", "Tinh chỉnh biên học được"),
    "caption": ("04_phuong_phap", "Sinh mô tả bám sát sự kiện"),
    "retrieval": ("04_phuong_phap", "Truy hồi và trả lời có bằng chứng"),
    "architecture": ("05_trien_khai", "Kiến trúc triển khai"),
    "flows": ("05_trien_khai", "Hai luồng xử lý chính"),
    "store": ("05_trien_khai", "Kho sự kiện"),
    "ui": ("05_trien_khai", "Giao diện người dùng"),
    "results": ("06_ket_qua", None),
    "rq1": ("06_ket_qua", "Câu hỏi nghiên cứu 1"),
    "rq2": ("06_ket_qua", "Câu hỏi nghiên cứu 2"),
    "rq3": ("06_ket_qua", "Câu hỏi nghiên cứu 3"),
}


def section_numbers(source: Path = GON_SRC) -> dict[str, str]:
    """'5.6' cho mục thứ 6 của chương 5, đánh số như Word (mỗi '## ' là một mục)."""
    out = {}
    for key, (stem, title) in SECTION_KEYS.items():
        chapter = int(stem.split("_")[0])
        if title is None:
            out[key] = str(chapter)
            continue
        headings = [line[3:].strip() for line in
                    (source / f"{stem}.md").read_text(encoding="utf-8").splitlines()
                    if line.startswith("## ")]
        matches = [i for i, h in enumerate(headings, start=1) if h.startswith(title)]
        if len(matches) != 1:
            raise KeyError(f"không tìm thấy đúng một mục '{title}' trong {stem}.md: {matches}")
        out[key] = f"{chapter}.{matches[0]}"
    return out


def table_number(stem: str, label: str, source: Path = GON_SRC) -> str:
    """Số bảng theo thứ tự chú thích `@@CAP:tbl:...@@` trong chương."""
    chapter = int(stem.split("_")[0])
    labels = re.findall(r"@@CAP:tbl:([\w-]+)\|", (source / f"{stem}.md").read_text("utf-8"))
    if label not in labels:
        raise KeyError(f"không có bảng {label} trong {stem}.md")
    return f"Bảng {chapter}.{labels.index(label) + 1}"


def upload_tables(store: Path = STORE) -> tuple[str, ...]:
    """Bảng được ghi khi lưu một bản ghi (câu INSERT của kho, trừ bảng quản lý migration)."""
    found = re.findall(r"INSERT INTO (\w+)", store.read_text(encoding="utf-8"))
    return tuple(dict.fromkeys(t for t in found if t != "schema_migrations"))


def service_routes() -> frozenset[tuple[str, str, str]]:
    from scripts.report_system_tables import routes

    out = set()
    for path in SERVICE_SOURCES:
        service = "inference" if "inference" in path.parts else "api"
        out.update((service, method, route) for method, route in routes(path))
    return frozenset(out)


def demo_lbr_mode(script: Path = DEMO_UP) -> str:
    """Điểm vận hành LBR của ứng dụng minh họa (mặc định trong docker-compose.yml)."""
    compose = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
    match = re.search(r"EARAG_SERVED_MODE:\s*\$\{EARAG_SERVED_MODE:-(\w+)\}", compose)
    if not match or "DefaultLbrRun" not in script.read_text(encoding="utf-8"):
        raise ValueError("không đọc được cấu hình LBR của ứng dụng minh họa")
    return match.group(1)


def _json(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def collect() -> OverviewFacts:
    from ml.class_families import load_class_families
    from ml.retrieval.embedding import DIMENSION
    from ml.retrieval.temporal import PREDICATES
    from ml.taxonomy import load_taxonomy
    from scripts.build_system_figures import MIGRATION, parse_schema, served_facts
    from services.common.audio import ALLOWED_SUFFIXES, MAX_BYTES, MAX_DURATION_S

    served = served_facts()
    llm = yaml.safe_load((ROOT / "ml/configs/caption_llm.yaml").read_text(encoding="utf-8"))
    quant = re.search(r"(Q\d_K_[A-Z]+|Q\d_\d|F16)", llm["model"]["file"])
    taxonomy = load_taxonomy(ROOT / "ml" / "configs" / "taxonomy.yaml")
    families = load_class_families(ROOT / "ml" / "configs" / "class_families.yaml", taxonomy)
    tables = tuple(t.name for t in parse_schema(MIGRATION.read_text(encoding="utf-8")))
    written = upload_tables()
    if not set(written) <= set(tables):
        raise KeyError(f"kho ghi vào bảng không có trong migration: {set(written) - set(tables)}")
    split = _json("data/splits/datased_polyphonic.frozen.json")["items"]
    dup = _json("data/manifests/duplicate_audit.json")
    return OverviewFacts(
        formats="/".join(s[1:].upper() for s in ALLOWED_SUFFIXES),
        max_mb=MAX_BYTES // 2**20,
        max_s=MAX_DURATION_S,
        folds=served.folds,
        window_s=served.window_s,
        hop_s=served.hop_s,
        recipe=served.recipe,
        llm=served.llm,
        llm_quant=quant.group(1) if quant else "",
        embedding_dim=DIMENSION,
        coarse_classes=len(taxonomy.class_ids),
        polyphonic_classes=len(taxonomy.polyphonic_class_ids),
        families=len(families.families),
        predicates=tuple(PREDICATES),
        tables=tables,
        upload_tables=written,
        datasec_files=_json("data/manifests/datasec_inventory_summary.json")["files"],
        datased_files=_json("data/manifests/datased_inventory_summary.json")["files"],
        dup_groups=dup["groups"],
        dup_cross=dup["cross_dataset_groups"],
        review_cross=dup["review_queue_cross_dataset"],
        split_sed=(split["train"], split["validation"], split["test"]),
        routes=service_routes(),
        lbr_mode=demo_lbr_mode(),
        sections=section_numbers(),
        contrib_table=table_number("01_gioi_thieu", "contrib"),
    )


def fmt(value: float) -> str:
    """Số kiểu Việt: dấu phẩy thập phân, dấu chấm phân nghìn."""
    if float(value).is_integer():
        return f"{int(value):,}".replace(",", ".")
    return f"{value:g}".replace(".", ",")

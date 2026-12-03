"""Số liệu cho hình chuỗi phép tính (Chương 4), đọc từ mã, cấu hình và manifest đang phục vụ.

Không con số nào trên hình được gõ tay: bộ tiền xử lý đọc từ `frame_mn_frontend()`, kích thước
nhúng và số bước từ hằng số của Frame-MobileNet, cửa sổ và trọng số từ manifest hệ cơ sở, tham số
cSEBB và LBR từ manifest LBR mà `demo_up.ps1` gắn vào ứng dụng, số chiều BGE-M3 và số kết quả
mặc định từ mã truy hồi. Cấu hình đổi mà hình không đổi theo thì hàm ở đây báo lỗi.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO_UP = ROOT / "scripts" / "demo_up.ps1"


@dataclass(frozen=True)
class ChainFacts:
    sample_rate: int
    n_fft: int
    win_length: int
    hop_length: int
    n_mels: int
    window_s: float
    hop_s: float
    triangle_floor: float
    folds: int
    seq_len: int
    embed_dim: int
    classes: int
    sebb_tau_s: float
    min_box_score: float
    lbr_window_s: float
    text_dim: int
    top_k: int

    @property
    def samples(self) -> int:
        return round(self.window_s * self.sample_rate)

    @property
    def frames(self) -> int:
        return round(self.samples / self.hop_length)

    @property
    def frame_ms(self) -> int:
        return round(1000 * self.hop_length / self.sample_rate)

    @property
    def step_ms(self) -> int:
        return round(1000 * self.window_s / self.seq_len)

    @property
    def upsample(self) -> int:
        return self.frames // self.seq_len


def served_lbr_run(script: Path = DEMO_UP) -> Path:
    """Thư mục LBR mà ứng dụng minh họa nạp (biến `$DefaultLbrRun` của demo_up.ps1)."""
    match = re.search(r'\$DefaultLbrRun\s*=\s*"([^"]+)"', script.read_text(encoding="utf-8"))
    if not match:
        raise ValueError(f"không đọc được $DefaultLbrRun trong {script}")
    return ROOT / match.group(1)


def _json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def collect() -> ChainFacts:
    from ml.evaluation.predictions import triangular_floor
    from ml.models.frame_mn_finetune import EMBED_DIM, SEQUENCE_LENGTH, frame_mn_frontend
    from ml.retrieval.embedding import DIMENSION
    from ml.taxonomy import load_taxonomy
    from scripts.build_system_figures import SERVED_RUN, served_facts
    from services.api.app.schemas import QueryRequest

    served = served_facts()
    mel = frame_mn_frontend()
    lbr = _json(served_lbr_run() / "manifest.json")["config"]
    postproc = _json(SERVED_RUN.parent / _json(SERVED_RUN)["config"]["postproc_name"])
    tau = float(postproc["selected"]["step_filter_s"])
    if float(lbr["sebb_params"]["step_filter_s"]) != tau:
        raise ValueError("LBR được học trên cSEBB khác với cSEBB của hệ đang phục vụ")
    floor = triangular_floor(served.weighting)
    if floor is None:
        raise ValueError(f"hình giả định trọng số tam giác, manifest ghi {served.weighting}")
    taxonomy = load_taxonomy(ROOT / "ml" / "configs" / "taxonomy.yaml")
    return ChainFacts(
        sample_rate=int(mel.sr), n_fft=int(mel.n_fft[0]), win_length=int(mel.win_length[0]),
        hop_length=int(mel.hopsize), n_mels=int(mel.n_mels),
        window_s=served.window_s, hop_s=served.hop_s, triangle_floor=floor, folds=served.folds,
        seq_len=SEQUENCE_LENGTH, embed_dim=EMBED_DIM,
        classes=len(taxonomy.polyphonic_class_ids),
        sebb_tau_s=tau, min_box_score=float(lbr["lbr_config"]["min_box_score"]),
        lbr_window_s=float(lbr["lbr_config"]["window_s"]),
        text_dim=DIMENSION, top_k=int(QueryRequest.model_fields["k"].default),
    )

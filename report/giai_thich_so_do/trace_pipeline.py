"""Lần vết chuỗi phục vụ (hệ cơ sở + LBR ứng dụng) trên bản ghi TRAIN cho tài liệu giải thích hình.

Dựng đúng như `ml.inference.engine.Engine` khi chạy `demo_up.ps1` (EARAG_SERVED_LBR = run LBR
ứng dụng, điểm `recall_first`), nhưng trên CPU, và ghi lại đầu ra của từng bước: số cửa sổ,
ma trận P, hộp cSEBB, hộp trước và sau LBR, dòng thời gian, hai mô tả, tài liệu d, vector e_r.
Bản ghi đầu tiên trong danh sách có thêm chi tiết (ghép cửa sổ tại một khung, δ của cSEBB,
đặc trưng LBR của một hộp). Chỉ nhận bản ghi tập huấn luyện; không chấm chỉ số nào.

    .venv/Scripts/python.exe report/giai_thich_so_do/trace_pipeline.py S-0574,S-0339,...
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from ml.captioning.grouped import GroupedTemplateCaptioner  # noqa: E402
from ml.captioning.lexicon import VI_LEXICON_CONFIG, CaptionLexicon  # noqa: E402
from ml.captioning.timeline import canonicalize_timeline  # noqa: E402
from ml.datasets.features import window_starts  # noqa: E402
from ml.evaluation.ensemble import average_predictions  # noqa: E402
from ml.inference.engine import DEFAULT_SERVED_POSTPROC, DEFAULT_SERVED_RUN  # noqa: E402
from ml.inference.pipeline import (  # noqa: E402
    audio_info,
    served_feature,
    served_waveform,
    serving_hedge_threshold,
)
from ml.inference.sed import SERVED_ID, ServedSed  # noqa: E402
from ml.postprocessing.boundary_refine import (  # noqa: E402
    Box,
    candidate_boxes,
    feature_matrices,
    matches_intersection,
    matches_primary,
)
from ml.postprocessing.calibration import window_weights  # noqa: E402
from ml.postprocessing.lbr_apply import (  # noqa: E402
    clip_events_to_duration,
    lbr_events,
    lbr_scored_boxes,
    load_lbr,
)
from ml.postprocessing.sebb import sebb_candidates  # noqa: E402
from ml.retrieval.document_builder import build_document  # noqa: E402
from ml.retrieval.embedding import Embedder  # noqa: E402
from ml.taxonomy import load_taxonomy  # noqa: E402
from scripts.operation_chain_facts import served_lbr_run  # noqa: E402

OUT = Path(__file__).resolve().parent / "out"
WAV = (ROOT / "data/raw/datased/extracted/DataSED - DataSED - Dataset for Sound Event Detection"
       " of environmental noise/SED_wav")
MODE = "recall_first"
DETAIL_FRAME_S = 18.0  # khung minh họa ghép cửa sổ: nằm trong hai cửa sổ của S-0574
DETAIL_CLASS = "cicadas_and_crickets"


def box_rows(boxes) -> list[dict]:
    return [{"class_id": b.class_id, "onset_s": float(b.onset_s), "offset_s": float(b.offset_s),
             "score": float(b.score)} for b in boxes]


def load_reference() -> tuple[dict[str, str], dict[str, list[dict]]]:
    split: dict[str, str] = {}
    with open(ROOT / "data/splits/datased_polyphonic.csv", encoding="utf-8") as fh:
        split = {row["recording_id"]: row["split"] for row in csv.DictReader(fh)}
    gt: dict[str, list[dict]] = {}
    with open(ROOT / "data/annotations/datased_polyphonic_events.csv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            gt.setdefault(row["recording_id"], []).append(
                {"class_id": row["class_id"], "onset_s": float(row["onset_s"]),
                 "offset_s": float(row["offset_s"])})
    return split, gt


def detail(sed: ServedSed, bundle: dict, wave: np.ndarray, total: int, P: np.ndarray,
           in_boxes: list[Box], x_on: np.ndarray, x_off: np.ndarray, refined, scores) -> dict:
    """Số minh họa cho bản ghi đầu: một khung ghép từ hai cửa sổ, δ của cSEBB, một hộp LBR."""
    fr = sed.config.frame_rate
    model = sed.members[0]
    x = torch.from_numpy(wave[:160000].astype(np.float32) / 32768.0)[None]
    with torch.inference_mode():
        mel, steps, logits = model.mel(x), model.embed(x), model(x)
    shapes = {"window": list(x.shape), "mel": list(mel.shape), "steps": list(steps.shape),
              "logits": list(logits.shape)}
    merged = average_predictions(sed.artifacts(wave, total_frames=total))
    k = sed.class_ids.index(DETAIL_CLASS)
    frame = round(DETAIL_FRAME_S * fr)
    weights = window_weights(sed.config.window_frames, sed.window_weighting)
    covering = []
    for w, start in enumerate(np.round(merged.frame_offsets_s * fr).astype(int)):
        tau = frame - int(start)
        if 0 <= tau < sed.config.window_frames:
            p_w = 1.0 / (1.0 + np.exp(-float(merged.logits[w, tau, k])))
            covering.append({"window": w, "start_s": float(start / fr), "tau": tau,
                             "omega": float(weights[tau]), "p_w": p_w})
    combined = (sum(c["omega"] * c["p_w"] for c in covering)
                / sum(c["omega"] for c in covering))
    box_index = next(i for i, b in enumerate(in_boxes) if b.class_id == DETAIL_CLASS
                     and abs(b.onset_s - DETAIL_FRAME_S) < 0.5)
    box = in_boxes[box_index]
    half = max(1, round(sed.sebb_params.step_filter_s / 2 * fr))
    on = round(box.onset_s * fr)
    curve = P[:, k]
    after, before = float(curve[on:on + half].mean()), float(curve[on - half:on].mean())
    cfg = bundle["config"]
    offsets = cfg.offsets_s
    row = x_on[box_index]
    n_meta, n_cls = 4, len(sed.class_ids)
    own = row[n_meta + n_cls:n_meta + n_cls + len(offsets)]
    pick = [0, 25, 50, 75, 100]
    d_on = float(bundle["refiner_on"].predict(x_on[box_index:box_index + 1])[0])
    d_off = float(bundle["refiner_off"].predict(x_off[box_index:box_index + 1])[0])
    return {
        "shapes": shapes, "mel_range": [float(mel.min()), float(mel.max())],
        "merge": {"frame": frame, "time_s": DETAIL_FRAME_S, "class_id": DETAIL_CLASS,
                  "covering": covering, "combined": float(combined), "P": float(P[frame, k])},
        "sebb_delta": {"box": box_rows([box])[0], "half_frames": half, "mean_after": after,
                       "mean_before": before, "delta": after - before,
                       "box_mean": float(curve[on:round(box.offset_s * fr)].mean())},
        "lbr_box": {"index": box_index, "x_on_dim": int(x_on.shape[1]),
                    "meta": [float(v) for v in row[:n_meta]],
                    "onehot_index": int(np.argmax(row[n_meta:n_meta + n_cls])),
                    "curve_at": {f"{offsets[i]:+.2f}": float(own[i]) for i in pick},
                    "other_len": int(len(row) - n_meta - n_cls - len(offsets)),
                    "delta_on": d_on, "delta_off": d_off,
                    "refined": box_rows([refined[box_index]])[0],
                    "rescore": float(scores[box_index])},
        "P_curves": {c: [round(float(v), 4) for v in P[:, sed.class_ids.index(c)]]
                     for c in ("birds", "cicadas_and_crickets")},
    }


def main() -> None:
    ids = sys.argv[1].split(",")
    tax = load_taxonomy(ROOT / "ml/configs/taxonomy.yaml")
    sed = ServedSed(ROOT / DEFAULT_SERVED_RUN, DEFAULT_SERVED_POSTPROC, tax, torch.device("cpu"))
    bundle = load_lbr(served_lbr_run(), class_ids=tax.polyphonic_class_ids)
    sed.enable_lbr(bundle, mode=MODE)
    hedge = serving_hedge_threshold()
    captioners = {
        "en": GroupedTemplateCaptioner(CaptionLexicon.from_taxonomy(tax), hedge),
        "vi": GroupedTemplateCaptioner(
            CaptionLexicon.from_taxonomy(tax, config=VI_LEXICON_CONFIG), hedge)}
    embedder = Embedder(device="cpu")
    split, gt = load_reference()
    fr = sed.config.frame_rate
    records, vectors = [], []
    for rid in ids:
        if split[rid] != "train":
            raise SystemExit(f"{rid} thuộc tập {split[rid]}: chỉ dùng tập huấn luyện")
        path = WAV / f"{rid}.wav"
        info = audio_info(path)
        total = served_feature(path, sed.config.feature_set).shape[1]
        wave = served_waveform(path)
        P = sed.probabilities(wave, total_frames=total)
        cands = sebb_candidates({SERVED_ID: P}, class_ids=sed.class_ids, frame_rate=fr,
                                params=sed.sebb_params)[SERVED_ID]
        b0 = [e for e in cands if e.score >= sed.sebb_threshold]
        in_boxes = candidate_boxes({SERVED_ID: P}, class_ids=sed.class_ids, frame_rate=fr,
                                   params=bundle["sebb_params"],
                                   min_score=bundle["config"].min_box_score)
        x_on, x_off = feature_matrices(in_boxes, {SERVED_ID: P}, class_ids=sed.class_ids,
                                       frame_rate=fr, config=bundle["config"])
        refined, scores = lbr_scored_boxes(bundle, {SERVED_ID: P}, frame_rate=fr)
        kept = lbr_events(bundle, refined, scores, point=MODE, recordings=[SERVED_ID])
        events = clip_events_to_duration(kept[SERVED_ID], P.shape[0] / fr)
        timeline = canonicalize_timeline(f"datased:{rid}", P.shape[0] / fr, events, tax,
                                         model_version=sed.model_version)
        captions = {lang: c.caption(timeline, language=lang) for lang, c in captioners.items()}
        doc = build_document(captions["en"]["text"] + "\n" + captions["vi"]["text"], timeline)
        vector = embedder.encode([doc["text"]])[0]
        vectors.append(vector)
        ref = {SERVED_ID: gt.get(rid, [])}
        b0_boxes = [Box(SERVED_ID, e.class_id, e.onset_s, e.offset_s, e.score) for e in b0]
        tl_boxes = [Box(SERVED_ID, e["class_id"], e["onset_s"], e["offset_s"], e["score"])
                    for e in timeline["events"]]
        record = {
            "recording_id": rid, "split": split[rid], "duration_s": info.duration_s,
            "sample_rate": info.sample_rate, "channels": info.channels,
            "samples_16k": int(wave.shape[0]), "label_frames": int(total),
            "window_starts_s": [s / fr for s in window_starts(
                total, sed.config.window_frames, sed.config.hop_frames)],
            "P_shape": list(P.shape),
            "P_max": {c: float(P[:, i].max()) for i, c in enumerate(sed.class_ids)},
            "csebb_count": len(cands), "b0_events": box_rows(b0), "lbr_in": box_rows(in_boxes),
            "x_on_shape": list(x_on.shape), "lbr_refined": box_rows(refined),
            "lbr_kept": [bool(s >= bundle["thresholds"][MODE]) for s in scores],
            "timeline": timeline, "captions": captions, "document": doc,
            "vector_norm": float(np.linalg.norm(vector)),
            "vector_head": [float(v) for v in vector[:4]], "gt": gt.get(rid, []),
            "b0_primary": [bool(v) for v in matches_primary(b0_boxes, ref)],
            "lbr_primary": [bool(v) for v in matches_primary(tl_boxes, ref)],
            "b0_intersection": [bool(v) for v in matches_intersection(b0_boxes, ref)],
            "lbr_intersection": [bool(v) for v in matches_intersection(tl_boxes, ref)],
        }
        if rid == ids[0]:
            record["detail"] = detail(sed, bundle, wave, total, P, in_boxes, x_on, x_off,
                                      refined, scores)
        records.append(record)
        print(rid, "b0", len(b0), "lbr", len(timeline["events"]), flush=True)
    meta = {"served_run": DEFAULT_SERVED_RUN.as_posix(), "postproc": DEFAULT_SERVED_POSTPROC,
            "lbr_run": served_lbr_run().relative_to(ROOT).as_posix(), "mode": MODE,
            "model_version": sed.model_version, "members": sed.member_ids,
            "frame_rate": fr, "window_frames": sed.config.window_frames,
            "hop_frames": sed.config.hop_frames, "window_weighting": sed.window_weighting,
            "sebb": {"tau_s": sed.sebb_params.step_filter_s, "merge_abs": sed.sebb_params.merge_abs,
                     "threshold_base": sed.sebb_threshold},
            "lbr": {"variant": bundle["variant"], "min_box_score": bundle["config"].min_box_score,
                    "thresholds": {k: float(v) for k, v in bundle["thresholds"].items()}},
            "hedge_threshold": hedge, "embedding_version": embedder.version, "device": "cpu"}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "trace.json").write_text(json.dumps({"meta": meta, "records": records},
                                               ensure_ascii=False, indent=1), encoding="utf-8")
    np.save(OUT / "doc_vectors.npy", np.stack(vectors))
    print("Đã ghi", OUT / "trace.json")


if __name__ == "__main__":
    main()

"""Ví dụ hỏi đáp cho tài liệu giải thích hình: kho nhỏ gồm các bản ghi đã lần vết.

Bộ hiểu câu hỏi chạy thật (Qwen3.5-9B qua llama.cpp ở cổng 8081, như `demo_up.ps1`), vector câu
hỏi là BGE-M3 thật. Kho không phải PostgreSQL: điều kiện F được kiểm bằng `satisfied` (cùng ngữ
nghĩa với câu SQL, có kiểm thử so hai cách) và xếp hạng bằng tích vô hướng của vector đã chuẩn
hóa (bằng 1 − khoảng cách cosin của pgvector). Câu trả lời do chính `ml.retrieval.answer` ghép.

    .venv/Scripts/python.exe report/giai_thich_so_do/qa_examples.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from ml.captioning.lexicon import VI_LEXICON_CONFIG, CaptionLexicon  # noqa: E402
from ml.retrieval import fusion  # noqa: E402
from ml.retrieval.answer import answer, unsupported_claims  # noqa: E402
from ml.retrieval.embedding import Embedder  # noqa: E402
from ml.retrieval.query_parser import QueryParser, filter_json_schema  # noqa: E402
from ml.retrieval.relevance import satisfied  # noqa: E402
from ml.taxonomy import load_taxonomy  # noqa: E402

OUT = Path(__file__).resolve().parent / "out"
K = 10
QUESTIONS = (
    ("vi", "Có tiếng chim trước tiếng còi xe không?"),
    ("vi", "Tìm bản ghi có cả tiếng chim và tiếng xe chạy qua."),
    ("vi", "Tiếng tàu hỏa kéo dài hơn 10 giây ở bản ghi nào?"),
    ("en", "Is there music playing while people are talking?"),
)


def main() -> None:
    data = json.loads((OUT / "trace.json").read_text(encoding="utf-8"))
    vectors = np.load(OUT / "doc_vectors.npy")
    rids = [r["timeline"]["recording_id"] for r in data["records"]]
    events = {r["timeline"]["recording_id"]: r["timeline"]["events"] for r in data["records"]}
    tax = load_taxonomy(ROOT / "ml/configs/taxonomy.yaml")
    en = CaptionLexicon.from_taxonomy(tax)
    vi = CaptionLexicon.from_taxonomy(tax, config=VI_LEXICON_CONFIG)
    labels = {c.class_id: c.source_label.lower() for c in tax.classes}
    parser_labels = {c: {"en": labels[c], "vi": vi.canonical_phrase(c)}
                     for c in tax.polyphonic_class_ids}
    parser = QueryParser.from_config(ROOT / "ml/configs/caption_llm.yaml", parser_labels)
    embedder = Embedder(device="cpu")
    body = parser.request_body(QUESTIONS[0][1], QUESTIONS[0][0])
    result = {
        "corpus": rids, "k": K, "embedding_version": embedder.version,
        "schema_variants": [list(v["properties"])
                            for v in filter_json_schema(parser.class_ids)["oneOf"]],
        "n_messages": len(body["messages"]), "system_prompt": body["messages"][0]["content"],
        "temperature": body["temperature"], "seed": body["seed"], "queries": []}
    for language, question in QUESTIONS:
        parsed = parser.parse(question, language)
        filters = parsed.filters.as_dict()
        u = embedder.encode([question])[0]
        sims = vectors @ u
        order = sorted(range(len(rids)), key=lambda i: (-float(sims[i]), rids[i]))
        vector_only = [rids[i] for i in order][:K]
        hybrid = [rids[i] for i in order if satisfied(events[rids[i]], filters)][:K]
        ranked = fusion.backfill(hybrid, vector_only, K)
        names = vi.canonical_phrase if language == "vi" else labels.__getitem__
        res = answer(question, filters, "backfill", ranked, events, language, names, K,
                     "parsed")
        result["queries"].append({
            "language": language, "question": question, "raw": parsed.raw, "filters": filters,
            "u_norm": float(np.linalg.norm(u)),
            "cosine": [[rids[i], float(sims[i])] for i in order],
            "satisfying": [r for r in rids if satisfied(events[r], filters)],
            "vector_only": vector_only, "hybrid": hybrid, "backfill": ranked,
            "answer": res["answer"], "evidence": res["evidence"],
            "tiers": [[d["recording_id"], d["tier"]] for d in res["documents"]],
            "unsupported": unsupported_claims(res, vi if language == "vi" else en)})
        print(question, "->", json.dumps(filters, ensure_ascii=False), flush=True)
    (OUT / "qa.json").write_text(json.dumps(result, ensure_ascii=False, indent=1),
                                 encoding="utf-8")
    print("Đã ghi", OUT / "qa.json")


if __name__ == "__main__":
    main()

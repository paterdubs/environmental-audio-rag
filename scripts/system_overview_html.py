"""Bản HTML tương tác của hình tổng quan: chọn luồng, đi từng bước, rê chuột xem chi tiết.

Dùng lại nguyên SVG của hình in (cùng số liệu, cùng bố cục), thêm lời giải thích từng bước: hình in
chỉ ghi từ khóa, còn bản này nói rõ mỗi bước làm gì, gọi điểm truy cập nào, nằm ở tệp mã nào. Tệp
tự chứa (ảnh nhúng dạng data URI, không tải gì từ mạng) để mở được trong phòng bảo vệ không có
Internet. Mọi điểm truy cập nhắc tới trong lời giải thích phải có trong mã (`facts.routes`).
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from html import escape

from scripts.system_overview_facts import OverviewFacts, fmt

PAGE_TITLE = "Tổng quan hệ thống"
TABLE_NAMES = {  # tên bảng trong migration → cách gọi trong báo cáo; bảng mới mà thiếu sẽ báo lỗi
    "recordings": "bản ghi", "events": "sự kiện", "event_subclass_predictions": "dự đoán lớp con",
    "captions": "mô tả", "caption_evidence": "bằng chứng của mô tả",
    "retrieval_documents": "tài liệu truy hồi", "runs": "lượt chạy",
}
ANALYSIS = ("u-logmel", "u-sed", "u-post", "u-timeline", "u-caption", "u-embed")


@dataclass(frozen=True)
class Step:
    flow: str
    label: str
    title: str
    text: str
    nodes: tuple[str, ...]
    endpoints: tuple[tuple[str, str, str], ...] = ()
    code: tuple[str, ...] = ()
    section: str = ""


def steps(facts: OverviewFacts) -> list[Step]:
    s = facts.sections
    names = ", ".join(TABLE_NAMES[t] for t in facts.upload_tables)
    train, dev, test = facts.split_sed
    rel = "trước, sau, chồng nhau, nằm trong"
    api = "api"
    out = [
        Step("upload", "1", "Tải tệp lên",
             "Người dùng kéo thả hoặc chọn một tệp âm thanh; giao diện gửi tệp tới dịch vụ API.",
             ("user", api), (("api", "POST", "/api/v1/audio/upload"),),
             ("services/frontend/src/components/UploadPanel.tsx",), f"Mục {s['flows']}"),
        Step("upload", "2", "Kiểm tra tệp và chống trùng",
             f"API nhận {facts.formats}, tối đa {facts.max_mb} MB và {fmt(facts.max_s)} s; tính "
             "mã băm SHA-256 rồi tra kho. Tệp đã có thì trả lại mã bản ghi cũ, không phân tích "
             "lại.", ("user", api, "store"), (),
             ("services/common/audio.py", "services/api/app/recordings.py"), f"Mục {s['flows']}"),
        Step("upload", "3", "Gửi sang dịch vụ suy luận",
             "API chuyển tệp sang dịch vụ suy luận; dịch vụ này là nơi duy nhất nạp PyTorch.",
             (api, "u-logmel"), (("inference", "POST", "/v1/analyze"),),
             ("services/api/app/inference.py",), f"Mục {s['architecture']}"),
        Step("upload", "4", "Phân tích âm thanh",
             f"Giải mã về đơn kênh 16 kHz, tính log-mel 128 dải (khung 10 ms); cửa sổ "
             f"{fmt(facts.window_s)} s, bước {fmt(facts.hop_s)} s, gộp theo trọng số tam giác; "
             f"{facts.folds} mô hình SED lấy trung bình xác suất {facts.polyphonic_classes} lớp; "
             "cSEBB tách hộp sự kiện; LBR ứng dụng dời biên và chấm lại từng hộp; sinh mô tả "
             "theo mẫu bằng tiếng Việt và tiếng Anh, có rào đón khi điểm thấp (không dùng mô "
             "hình ngôn ngữ); dựng tài liệu truy hồi và "
             f"vector BGE-M3 {facts.embedding_dim} chiều.",
             ANALYSIS, (), ("ml/inference/pipeline.py", "ml/inference/sed.py"),
             f"Mục {s['sed']}–{s['caption']}"),
        Step("upload", "5", "Trả kết quả phân tích",
             "Dịch vụ suy luận trả dòng thời gian, mô tả hai ngôn ngữ, tài liệu truy hồi và "
             "vector cho API.", ("u-embed", api), (), ("ml/inference/engine.py",),
             f"Mục {s['flows']}"),
        Step("upload", "6", "Ghi kho trong một giao dịch",
             f"API ghi {len(facts.upload_tables)} bảng ({names}) trong một giao dịch. Nếu suy "
             "luận hoặc ghi kho lỗi, API hoàn tác và xóa tệp vừa lưu, nên không có tệp âm "
             "thanh nào thiếu bản ghi.", (api, "store"), (),
             ("ml/retrieval/store.py", "db/migrations/001_event_store.sql"), f"Mục {s['store']}"),
        Step("upload", "7", "Hiển thị bản ghi",
             "Giao diện đọc bản ghi, dòng thời gian, mô tả và âm thanh. Bấm một sự kiện, một "
             "dòng mô tả hay một hàng trong bảng sự kiện đều phát đúng đoạn đó.",
             (api, "user"),
             (("api", "GET", "/api/v1/recordings/{recording_id}"),
              ("api", "GET", "/api/v1/recordings/{recording_id}/timeline"),
              ("api", "GET", "/api/v1/recordings/{recording_id}/caption"),
              ("api", "GET", "/api/v1/recordings/{recording_id}/audio")),
             ("services/frontend/src/components/RecordingView.tsx",), f"Mục {s['ui']}"),
        Step("query", "A", "Đặt câu hỏi",
             "Người dùng gõ câu hỏi bằng tiếng Việt hoặc tiếng Anh rồi bấm “Phân tích câu hỏi”.",
             ("user", api, "q-question"), (("api", "POST", "/api/v1/retrieval/parse"),),
             ("services/frontend/src/components/SearchPanel.tsx",), f"Mục {s['ui']}"),
        Step("query", "B", "Mô hình ngôn ngữ phân tích câu hỏi",
             f"API gọi llama.cpp ({facts.llm}) với lược đồ JSON gồm {facts.polyphonic_classes} "
             f"lớp và {len(facts.predicates)} quan hệ thời gian ({rel}). Nếu llama.cpp không "
             "chạy, API trả mã 503 và người dùng vẫn đặt bộ lọc bằng tay.",
             ("q-question", "q-llm"), (),
             ("ml/retrieval/query_parser.py",), f"Mục {s['retrieval']}"),
        Step("query", "C", "Bộ lọc hiện thành thẻ sửa được",
             "Bộ lọc hiện thành một câu ghép từ thẻ: lớp phải có, quan hệ thời gian, độ lệch, "
             "độ dài tối thiểu. Người dùng sửa chỗ hệ thống hiểu sai trước khi tìm; bộ lọc rỗng "
             "không được gửi.", ("q-llm", "q-filter", "user"), (),
             ("services/frontend/src/components/FilterBuilder.tsx",), f"Mục {s['ui']}"),
        Step("query", "D", "Chạy truy vấn",
             "Giao diện gửi bộ lọc và chế độ xếp hạng; mặc định là “Khớp trước, rồi gần nghĩa” "
             "(chế độ bổ sung).", ("user", api, "q-filter", "q-retrieval"),
             (("api", "POST", "/api/v1/retrieval/query"),), ("services/api/app/retrieval.py",),
             f"Mục {s['retrieval']}"),
        Step("query", "E", "Nhúng câu hỏi",
             f"API nhờ dịch vụ suy luận nhúng câu hỏi bằng BGE-M3 ({facts.embedding_dim} chiều).",
             (api, "u-embed"), (("inference", "POST", "/v1/embed"),),
             ("ml/retrieval/embedding.py",), f"Mục {s['retrieval']}"),
        Step("query", "F", "Lọc và xếp hạng trong một câu SQL",
             "Kho lọc cứng theo lớp, thời lượng và quan hệ thời gian, rồi xếp hạng theo khoảng "
             "cách cosine trong cùng một câu SQL. Chế độ bổ sung lấp chỗ còn trống bằng kết quả "
             "gần nghĩa.", ("q-retrieval", "store"), (),
             ("ml/retrieval/store.py", "ml/retrieval/temporal.py"), f"Mục {s['retrieval']}"),
        Step("query", "G", "Câu trả lời có bằng chứng",
             "Câu trả lời chỉ trích các bản ghi thỏa bộ lọc, kèm khoảng thời gian; bấm vào một "
             "khoảng để mở đúng bản ghi, tua tới đúng đoạn và phát. Kết quả gần nghĩa ghi riêng "
             "dưới nhãn “gần khớp, không thỏa bộ lọc”.", ("q-retrieval", "answer", api, "user"), (),
             ("ml/retrieval/answer.py", "services/frontend/src/components/AnswerView.tsx"),
             f"Mục {s['ui']}"),
        Step("research", "R1", "Chuẩn bị dữ liệu",
             f"Tải DataSEC ({fmt(facts.datasec_files)} đoạn) và DataSED "
             f"({fmt(facts.datased_files)} bản ghi) từ Zenodo. D0 kiểm tệp nén, D1 kiểm kê và "
             f"trích log-mel, D2 chuẩn hóa nhãn, D3 tìm trùng ba tầng ({facts.dup_groups} nhóm, "
             f"{facts.dup_cross} nhóm giữa hai bộ, {facts.review_cross} cặp nghe duyệt tay), D4 "
             f"chia tập {train}/{dev}/{test} và khóa bằng SHA-256.", ("t-data", "t-dedup"), (),
             ("ml/dataops/",), f"Mục {s['data']}"),
        Step("research", "R2", "Huấn luyện và chọn mô hình",
             f"Frame-MobileNet tiền huấn luyện trên AudioSet được tinh chỉnh {facts.folds} phần "
             "trên tập huấn luyện và phát triển. Ngưỡng và cSEBB chọn trên dự đoán ngoài mẫu. LBR "
             "gồm hai bộ cây tăng cường gradient (dời biên, chấm lại), học chéo lồng nhau. LBR "
             "chính cho số báo cáo; LBR ứng dụng ưu tiên độ phủ sự kiện, dùng cho ứng dụng.",
             ("t-model", "t-post"), (),
             ("ml/training/sed.py", "ml/postprocessing/boundary_refine.py"),
             f"Mục {s['sed']}–{s['lbr']}"),
        Step("research", "R3", "Đánh giá",
             f"Câu hỏi nghiên cứu 1: phân loại {facts.coarse_classes} lớp trên DataSEC rồi chuyển "
             "sang SED, so nhánh C với B. Câu hỏi nghiên cứu 2: mô tả theo mẫu, LLM tự do và LLM "
             "có ngữ pháp GBNF. Câu hỏi nghiên cứu 3: chỉ lọc, chỉ ngữ nghĩa, kết hợp và bổ sung. "
             "Tập kiểm tra chỉ đo một lần, mỗi lượt được ghi sổ.", ("t-eval",), (),
             ("ml/evaluation/",), f"Chương {s['results']}"),
        Step("research", "R4", "Gắn kết quả đã khóa vào ứng dụng",
             f"Trọng số {facts.folds} mô hình và tham số cSEBB, LBR, ngưỡng rào đón được khóa "
             "bằng SHA-256 rồi gắn chỉ đọc vào dịch vụ suy luận; BGE-M3 tải sẵn nên ứng dụng "
             "chạy không cần mạng.", ("t-model", "t-post", "u-sed", "u-post"), (),
             ("docker-compose.yml",), f"Mục {s['architecture']}"),
    ]
    known = facts.routes
    for step in out:
        for endpoint in step.endpoints:
            if endpoint not in known:
                raise KeyError(f"bước {step.label} nhắc điểm truy cập không có trong mã: "
                               f"{endpoint}")
    return out


NODE_INFO = {  # chi tiết khi rê chuột; số liệu chèn từ facts
    "user": ("Giao diện web", "React, TypeScript. Sóng âm, dòng thời gian theo {families} họ lớp, "
             "mô tả mỗi lớp một dòng, bảng sự kiện; bộ lọc hiện thành thẻ sửa được."),
    "api": ("Dịch vụ API (FastAPI)", "Điểm điều phối duy nhất; không nạp PyTorch (có kiểm thử "
            "chặn). Mọi phản hồi theo khuôn success, data, error, meta."),
    "store": ("Kho sự kiện", "PostgreSQL 16 + pgvector, {tables} bảng; chỉ mục vector cosine và "
              "chỉ mục theo lớp, thời điểm."),
    "answer": ("Câu trả lời", "Chỉ trích bản ghi thỏa bộ lọc, kèm khoảng thời gian bấm là nghe; "
               "kết quả gần nghĩa để riêng."),
    "u-logmel": ("Log-mel", "Đơn kênh 16 kHz, 128 dải mel, khung 10 ms; cửa sổ {window} s, bước "
                 "{hop} s."),
    "u-sed": ("SED", "{folds} mô hình Frame-MobileNet, mỗi phần dữ liệu một mô hình; lấy trung "
              "bình xác suất {classes} lớp."),
    "u-post": ("cSEBB và LBR", "cSEBB tách hộp sự kiện; LBR (cấu hình {lbr}) dời biên và chấm lại "
               "từng hộp."),
    "u-timeline": ("Dòng thời gian", "Danh sách sự kiện: lớp, thời điểm bắt đầu, kết thúc, điểm."),
    "u-caption": ("Mô tả", "Sinh theo mẫu từ dòng thời gian, tiếng Việt và tiếng Anh; lớp điểm "
                  "thấp được rào đón. Không dùng mô hình ngôn ngữ."),
    "u-embed": ("BGE-M3", "Nhúng tài liệu truy hồi (và câu hỏi) thành vector {dim} chiều."),
    "q-question": ("Câu hỏi", "Tiếng Việt hoặc tiếng Anh."),
    "q-llm": ("llama.cpp", "{llm} ({quant}) chạy trên GPU của máy; chỉ dùng để phân tích câu hỏi "
              "khi phục vụ, đầu ra bị ép theo lược đồ JSON."),
    "q-filter": ("Bộ lọc", "{classes} lớp và {predicates} quan hệ thời gian; người dùng sửa được "
                 "trước khi tìm."),
    "q-retrieval": ("Truy hồi lai", "Lọc cứng rồi xếp theo khoảng cách cosine trong một câu SQL; "
                    "chế độ bổ sung lấp chỗ trống bằng kết quả gần nghĩa."),
    "t-data": ("Dữ liệu", "DataSEC {datasec} đoạn, DataSED {datased} bản ghi, tải từ Zenodo."),
    "t-dedup": ("Tìm trùng, chia tập", "Tìm trùng ba tầng trong và giữa hai bộ; chia tập "
                "{split} rồi khóa bằng SHA-256."),
    "t-model": ("Frame-MobileNet", "Tiền huấn luyện trên AudioSet, tinh chỉnh {folds} phần."),
    "t-post": ("cSEBB và LBR", "Chọn trên dự đoán ngoài mẫu; LBR gồm hai bộ cây tăng cường "
               "gradient, học chéo lồng nhau."),
    "t-eval": ("Đánh giá", "Ba câu hỏi nghiên cứu; tập kiểm tra chỉ đo một lần, mỗi lượt được "
               "ghi sổ."),
}


def node_info(facts: OverviewFacts) -> dict[str, dict[str, str]]:
    values = {"families": facts.families, "folds": facts.folds, "tables": len(facts.tables),
              "llm": facts.llm, "quant": facts.llm_quant, "window": fmt(facts.window_s),
              "hop": fmt(facts.hop_s), "classes": facts.polyphonic_classes,
              "lbr": facts.lbr_mode, "dim": facts.embedding_dim,
              "predicates": len(facts.predicates), "datasec": fmt(facts.datasec_files),
              "datased": fmt(facts.datased_files), "split": "/".join(map(str, facts.split_sed))}
    return {key: {"title": title, "text": text.format(**values)}
            for key, (title, text) in NODE_INFO.items()}


FLOWS = (("all", "Toàn bộ"), ("upload", "Luồng tải lên 1–7"), ("query", "Luồng hỏi đáp A–G"),
         ("research", "Quy trình nghiên cứu"))


def build_html(svg: str, facts: OverviewFacts) -> str:
    data = {"steps": [step.__dict__ for step in steps(facts)], "nodes": node_info(facts)}
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    buttons = "".join(
        f'<button type="button" class="flow" data-flow="{key}" aria-pressed="false">'
        f"{escape(name)}</button>" for key, name in FLOWS)
    svg_body = svg[svg.index("<svg"):]
    return TEMPLATE.replace("{{TITLE}}", PAGE_TITLE).replace("{{BUTTONS}}", buttons) \
        .replace("{{SVG}}", svg_body).replace("{{DATA}}", payload)


TEMPLATE = """<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}</title>
<style>
:root { --ink:#1f2328; --muted:#57606a; --line:#d0d7de; --bg:#f6f7f9; --panel:#ffffff;
  --upload:#1565c0; --query:#ad1457; --research:#2e7d32; color-scheme: light; }
* { box-sizing: border-box; }
html, body { margin:0; background:var(--bg); color:var(--ink);
  font: 15px/1.5 "Segoe UI", system-ui, -apple-system, sans-serif; }
header { padding:16px 24px 8px; }
h1 { margin:0; font-size:22px; }
header p { margin:4px 0 0; color:var(--muted); max-width:70ch; }
.toolbar { display:flex; flex-wrap:wrap; gap:8px; align-items:center; padding:8px 24px 12px; }
.segmented { display:inline-flex; border:1px solid var(--line); border-radius:8px; overflow:hidden;
  background:var(--panel); }
.segmented button { border:0; background:none; padding:7px 12px; font:inherit; cursor:pointer;
  color:var(--ink); }
.segmented button + button { border-left:1px solid var(--line); }
.segmented button[aria-pressed="true"] { background:var(--ink); color:#fff; }
.stepper button { border:1px solid var(--line); background:var(--panel); border-radius:8px;
  padding:7px 12px; font:inherit; cursor:pointer; }
.stepper button:disabled { opacity:.45; cursor:default; }
button:focus-visible, [data-node]:focus-visible { outline:3px solid #0969da; outline-offset:2px; }
.hint { color:var(--muted); font-size:13px; }
main { display:grid; grid-template-columns:minmax(0,1fr); gap:16px; padding:0 24px 24px; }
@media (min-width: 1100px) { main { grid-template-columns:minmax(0,1fr) 340px; } }
.figure { background:#fff; border:1px solid var(--line); border-radius:10px; padding:8px; }
.figure svg { display:block; width:100%; height:auto; margin:0 auto; }
.figure.fit svg { max-height:calc(100vh - 150px); }
aside { background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:16px;
  align-self:start; position:sticky; top:12px; }
aside h2 { margin:0 0 4px; font-size:18px; display:flex; gap:8px; align-items:center; }
aside .tag { display:inline-block; font-size:12px; color:var(--muted); border:1px solid var(--line);
  border-radius:999px; padding:0 8px; font-style:italic; }
aside p { margin:8px 0; }
aside code { font: 13px Consolas, "Courier New", monospace; background:#f2f4f7; padding:1px 4px;
  border-radius:4px; word-break:break-all; }
aside ul { margin:6px 0; padding-left:18px; }
aside ul.steps { list-style:none; padding:0; display:grid; gap:6px; }
.mark { display:inline-grid; place-items:center; min-width:24px; height:24px; padding:0 4px;
  color:#fff; font-weight:700; font-size:13px; border-radius:50%; }
.mark.query { border-radius:5px; } .mark.research { border-radius:5px; background:var(--research); }
.mark.upload { background:var(--upload); } .mark.query { background:var(--query); }
.tip { position:fixed; z-index:10; max-width:300px; background:#1f2328; color:#fff;
  padding:8px 10px; border-radius:8px; font-size:13px; pointer-events:none; opacity:0;
  transition:opacity .12s; }
.tip strong { display:block; }
.tip.show { opacity:1; }
svg [data-node], svg .edge { transition: opacity .25s; }
svg .is-dim { opacity:.16; }
svg .is-on > rect[data-frame] { stroke:#1f2328; stroke-width:1.8; }
svg[data-active="upload"] .is-on > rect[data-frame] { stroke:var(--upload); }
svg[data-active="query"] .is-on > rect[data-frame] { stroke:var(--query); }
svg[data-active="research"] .is-on > rect[data-frame] { stroke:var(--research); }
svg .edge.is-on path { stroke-width:2.2; }
svg [data-node] { cursor:help; }
@media print { .toolbar, aside, header p { display:none; } main { display:block; padding:0; }
  .figure { border:0; } }
</style>
</head>
<body>
<header>
<h1>{{TITLE}}</h1>
<p>Bản tương tác của Hình 1.1. Chọn một luồng, rồi bấm “Bước sau” (hoặc phím →) để đi qua từng
bước; rê chuột hay dùng Tab trên một khối để xem chi tiết.</p>
</header>
<div class="toolbar">
<div class="segmented" role="group" aria-label="Chọn luồng">{{BUTTONS}}</div>
<div class="stepper" role="group" aria-label="Đi từng bước">
<button type="button" id="prev">← Bước trước</button>
<button type="button" id="next">Bước sau →</button>
<button type="button" id="play" aria-pressed="false">Tự chạy</button>
<button type="button" id="zoom" aria-pressed="false">Phóng to</button>
</div>
<span class="hint" id="counter" aria-live="polite"></span>
</div>
<main>
<div class="figure fit">{{SVG}}</div>
<aside id="panel" aria-live="polite"></aside>
</main>
<div class="tip" id="tip" role="tooltip"></div>
<script id="data" type="application/json">{{DATA}}</script>
<script>
(() => {
  const data = JSON.parse(document.getElementById("data").textContent);
  const svg = document.querySelector(".figure svg");
  const panel = document.getElementById("panel");
  const counter = document.getElementById("counter");
  const tip = document.getElementById("tip");
  const top = [...svg.querySelectorAll("[data-node]")].filter(
    (el) => !el.parentElement.closest("[data-node]"));
  const marks = [...svg.querySelectorAll(".edge")];
  let flow = "all";
  let index = -1;
  let timer = null;
  const list = () => (flow === "all" ? data.steps.filter((s) => s.flow !== "research")
    : data.steps.filter((s) => s.flow === flow));
  const kind = (s) => (s.flow === "upload" ? "upload" : s.flow === "query" ? "query" : "research");
  const entities = { "&": "&amp;", "<": "&lt;", ">": "&gt;" };
  const esc = (text) => text.replace(/[&<>]/g, (c) => entities[c]);

  function nodesOf(steps) { return new Set(steps.flatMap((s) => s.nodes)); }

  function paint() {
    const steps = list();
    const step = index >= 0 ? steps[index] : null;
    const active = step ? new Set(step.nodes) : flow === "all" ? null : nodesOf(steps);
    for (const el of top) {
      const on = !active || active.has(el.dataset.node);
      el.classList.toggle("is-dim", !on);
      el.classList.toggle("is-on", Boolean(step) && on);
    }
    for (const el of marks) {
      const f = el.dataset.flow;
      let on = flow === "all" || f === flow || (flow === "research" && f === "locked");
      if (step) {
        on = (f === step.flow && el.dataset.step.split(" ").includes(step.label))
          || (step.label === "R4" && f === "locked");
      }
      el.classList.toggle("is-dim", !on);
      el.classList.toggle("is-on", Boolean(step) && on);
    }
    svg.dataset.active = step ? kind(step) : flow;
    document.querySelectorAll(".flow").forEach((b) =>
      b.setAttribute("aria-pressed", String(b.dataset.flow === flow)));
    document.getElementById("prev").disabled = index <= 0;
    document.getElementById("next").disabled = index >= steps.length - 1;
    counter.textContent = step ? `Bước ${index + 1}/${steps.length}` : `${steps.length} bước`;
    panel.innerHTML = step ? describe(step) : overview(steps);
  }

  const service = (svc) => (svc === "api" ? "dịch vụ API" : "dịch vụ suy luận");
  function describe(step) {
    const endpoints = step.endpoints.map(([svc, method, path]) =>
      `<li><code>${method} ${esc(path)}</code> (${service(svc)})</li>`).join("");
    const code = step.code.map((c) => `<li><code>${esc(c)}</code></li>`).join("");
    return `<h2><span class="mark ${kind(step)}">${esc(step.label)}</span>${esc(step.title)}</h2>
      <span class="tag">${esc(step.section)}</span><p>${esc(step.text)}</p>
      ${endpoints ? `<p><strong>Điểm truy cập</strong></p><ul>${endpoints}</ul>` : ""}
      ${code ? `<p><strong>Mã nguồn</strong></p><ul>${code}</ul>` : ""}`;
  }

  function overview(steps) {
    const items = steps.map((s) =>
      `<li><span class="mark ${kind(s)}">${esc(s.label)}</span> ${esc(s.title)}</li>`).join("");
    return `<h2>${flow === "all" ? "Hai luồng thao tác" : "Các bước"}</h2>
      <p>Bấm “Bước sau” để đi lần lượt.</p><ul class="steps">${items}</ul>`;
  }

  function go(delta) {
    const n = list().length;
    index = Math.max(0, Math.min(n - 1, index + delta));
    paint();
  }
  function stop() { clearInterval(timer); timer = null;
    document.getElementById("play").setAttribute("aria-pressed", "false"); }

  document.querySelectorAll(".flow").forEach((b) => b.addEventListener("click", () => {
    flow = b.dataset.flow; index = -1; stop(); paint();
  }));
  document.getElementById("prev").addEventListener("click", () => { stop(); go(-1); });
  document.getElementById("next").addEventListener("click", () => { stop(); go(1); });
  document.getElementById("play").addEventListener("click", (e) => {
    if (timer) { stop(); return; }
    e.currentTarget.setAttribute("aria-pressed", "true");
    if (index >= list().length - 1) index = -1;
    go(1);
    timer = setInterval(() => {
      if (index >= list().length - 1) { stop(); return; }
      go(1);
    }, 2600);
  });
  document.getElementById("zoom").addEventListener("click", (e) => {
    const big = document.querySelector(".figure").classList.toggle("fit") === false;
    e.currentTarget.setAttribute("aria-pressed", String(big));
    e.currentTarget.textContent = big ? "Vừa màn hình" : "Phóng to";
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight") { stop(); go(1); }
    else if (e.key === "ArrowLeft") { stop(); go(-1); }
    else if (e.key === "Escape") { stop(); index = -1; paint(); }
  });

  for (const el of top) {
    const info = data.nodes[el.dataset.node];
    if (!info) continue;
    el.setAttribute("tabindex", "0");
    el.setAttribute("role", "img");
    el.setAttribute("aria-label", `${info.title}. ${info.text}`);
    const show = (x, y) => {
      tip.innerHTML = `<strong>${esc(info.title)}</strong>${esc(info.text)}`;
      tip.style.left = `${Math.min(x + 14, innerWidth - 320)}px`;
      tip.style.top = `${y + 14}px`;
      tip.classList.add("show");
    };
    el.addEventListener("mousemove", (e) => show(e.clientX, e.clientY));
    el.addEventListener("mouseleave", () => tip.classList.remove("show"));
    el.addEventListener("focus", () => {
      const r = el.getBoundingClientRect();
      show(r.left, r.top);
    });
    el.addEventListener("blur", () => tip.classList.remove("show"));
  }
  paint();
})();
</script>
</body>
</html>
"""

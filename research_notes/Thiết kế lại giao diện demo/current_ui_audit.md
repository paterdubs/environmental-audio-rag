# Current demo web UI: factual baseline for the redesign (code + artifact audit, 01/12/2026)

Scope: read-only audit of `services/frontend` (every file under `src/`, plus `scripts/`, `package.json`, `vite.config.ts`, `index.html`), the FastAPI routes the UI calls, contracts, the ADRs and docs about the demo, the thesis report sections that describe the UI, and the four screenshots in `docs/demo_screenshots/`. Nothing was run in a browser, and no Docker or npm command was run. Links are relative to this notes folder (`../../` = repo root). "Observation" means seen in code or in a screenshot; "Inference" means a conclusion drawn from reading the code that was not checked at runtime.

## Q1. What screens, panels and components exist, what does each show, and which user flows exist?

### Takeaway
The app is one page with no router: a header (StatusBar), a left rail (UploadPanel and RecordingList) and a main column (RecordingView or an empty-state card, then SearchPanel underneath). There are 7 components and about 1,018 lines of non-test TS/TSX. `SearchPanel.tsx` does **not** delegate to other files: all of the natural and manual query UI is packed into 47 very long lines, plus `lib/searchFilters.ts`. Only `recording`, `corpus`, `lang` and `t` are kept in the URL.

### Cited Findings
- **File inventory** (from `wc -l`): App.tsx 53, main.tsx 21, api/client.ts 68, api/types.ts 141, components/CaptionView.tsx 46, RecordingList.tsx 104, RecordingView.tsx 104, SearchPanel.tsx 47, StatusBar.tsx 66, Timeline.tsx 73, UploadPanel.tsx 68, lib/modelBadge.ts 59, lib/searchFilters.ts 13, lib/timeline.ts 75, lib/urlState.ts 48, lib/useTaxonomy.ts 32. Tests: client.test.ts 24, modelBadge.test.ts 63, searchFilters.test.ts 15, timeline.test.ts 65. Styles: tokens.css 53, app.css 616. Screenshot script 33 lines; index.html 12. — [services/frontend/src](../../services/frontend/src)
- **Page skeleton:** `.shell` > `StatusBar` > `main.layout` > `aside.rail` (UploadPanel, RecordingList) + `.main-column`. The main column shows RecordingView when `view.recording && taxonomy`. Otherwise it shows an empty-stage card ("Chọn hoặc tải lên một bản ghi", plus the hint "rê chuột lên một cụm từ để thấy sự kiện của nó"). SearchPanel always comes next. — [App.tsx:14-50](../../services/frontend/src/App.tsx)
- **Grid:** `grid-template-columns: minmax(250px, 300px) minmax(0, 1fr)`; a single column below 900 px. — [app.css:159-169](../../services/frontend/src/styles/app.css)
- **StatusBar** contains:
  - a CSS-drawn concentric-circle mark;
  - h1 "Sổ âm thanh môi trường" / "Environmental sound log", with the subtitle "Phát hiện sự kiện · mô tả có bằng chứng · truy vấn có trích dẫn";
  - a readiness pill "Sẵn sàng / Chưa sẵn sàng" with "CSDL ✓/✗ · Mô hình ✓/✗";
  - a raw `<code class="provenance">` showing `model_version` from `/health`;
  - a model badge built from `/models/status`;
  - a VI/EN segmented control.

  `/health` and `/models/status` are both polled every 15 s. — [StatusBar.tsx:12-66](../../services/frontend/src/components/StatusBar.tsx)
- **Model badge text** comes from `describeModel()`:
  - When `lbr_run` is set: "LBR V{n} · {điểm ưu tiên phát hiện | điểm F1} — cấu hình ứng dụng, không phải số chính" (demo=true).
  - Otherwise: "SED {B0|f2|basename} — hệ thống chính thức" when `official`, else "… — cấu hình demo, chưa phải hệ thống chính thức".

  — [modelBadge.ts:33-59](../../services/frontend/src/lib/modelBadge.ts)
- **UploadPanel:**
  - The whole dropzone is a `<button>`: a click opens a hidden `<input type=file accept=".wav,.flac,.ogg,.mp3">`, and a drop takes only `files[0]`.
  - Help text: "WAV, FLAC, OGG, MP3 · ≤ 50 MB · ≤ 10 phút".
  - Busy text: "Đang phân tích… (CPU có thể mất khoảng một phút)".
  - Also shows an error notice from ApiError, a duplicate notice when `meta.duplicate`, and "Đã xử lý trong X giây".

  On success it invalidates `["recordings"]` and opens the new recording, switching the corpus to `upload`. — [UploadPanel.tsx:7-66](../../services/frontend/src/components/UploadPanel.tsx); [App.tsx:18](../../services/frontend/src/App.tsx)
- **RecordingList:**
  - Title "Bản ghi" with the total count.
  - Tabs `role="tab"`: "Đã tải lên" / "Dev (benchmark)" / "Test (benchmark)", mapping to the corpora `upload` / `validation` / `test`.
  - A native `<select>` "Có lớp" listing the taxonomy labels.
  - `PAGE = 12`.
  - Each row is `<code>{recording_id.replace(/^upload:/, "↑ ").slice(0, 22)}</code>` plus the duration as `m:ss`.
  - A pager "← n / N →".

  The class filter and the page number are local React state and are not in the URL. — [RecordingList.tsx:9-104](../../services/frontend/src/components/RecordingList.tsx)
- **RecordingView:**
  - An eyebrow reading "Bản tải lên" or `DataSED · ${split}`.
  - h2 = the full `<code>{recording_id}</code>`.
  - Facts: Thời lượng / Sự kiện (event count) / Vị trí (playhead, in seconds).
  - A native `<audio controls preload="metadata">`, then Timeline, then CaptionView.
  - A footer "model_version … taxonomy_version …".

  — [RecordingView.tsx:52-104](../../services/frontend/src/components/RecordingView.tsx)
- **Timeline:**
  - One lane per class that occurs, in taxonomy order. — [timeline.ts:11-22](../../services/frontend/src/lib/timeline.ts)
  - 7 axis labels at `duration·i/6`, formatted to 1 decimal. — [Timeline.tsx:16,29-38](../../services/frontend/src/components/Timeline.tsx)
  - Lane label = swatch + VI/EN name, with `title={lane.classId}`. — (:41-44)
  - Bars are `<button>`s at least 3 px wide, coloured by class. The tooltip includes `score.toFixed(2)` but the aria-label leaves out the score. — (:46-63)
  - Hover/focus sets the active event, and a click calls `onSeek(onset)`.
  - With no events: "Hệ thống không phát hiện sự kiện nào vượt ngưỡng trong bản ghi này." — (:20-27)
- **CaptionView:**
  - Shows the caption in the current language (else the first caption) inside `<blockquote lang>`.
  - Each evidence span becomes a `<mark>` with only `onMouseEnter/Leave`; it cannot be focused or clicked.
  - figcaption: `<code>{captioner_version}</code> · {grounding_mode} · N trích dẫn tới sự kiện`.

  — [CaptionView.tsx:12-46](../../services/frontend/src/components/CaptionView.tsx)
- **SearchPanel** (all on one component) — [SearchPanel.tsx:19-47](../../services/frontend/src/components/SearchPanel.tsx):
  - h2 "Truy vấn tự nhiên" and a long helper paragraph (:33).
  - The question `<input class="question" maxLength=500>` has only a placeholder and no `<label>` (:35).
  - Two toggle buttons, "Câu hỏi" and "Bộ lọc thủ công" (:36).
  - Manual mode: a segmented control (Thứ tự thời gian / Cùng có mặt / Kéo dài) and native selects for class A, the predicate and class B, or "dài hơn N s" (:37-38).
  - Natural mode after parsing: chips for each class (swatch + ×), one temporal chip with an inline predicate `<select>` and ×, a duration chip "{class} ≥ {min}s ×", and the "Chạy truy vấn" button (:39).
  - A notice when every filter has been removed (:40).
  - A native mode `<select>` with options `backfill / hybrid / structured_only` (:41).
  - The submit button "Tìm" is rendered **only in manual mode** (:41).
  - Parse error and search error alerts (:43-44).
  - The answer block (:45) contains:
    - the answer paragraph;
    - an evidence `<ol>` of buttons (swatch, `<code>recording_id</code>`, class name, onset–offset) calling `onOpen(rid, onset)`;
    - a "Gần nghĩa nhưng không thoả bộ lọc…" list of `<code>recording_id</code>` + "gần khớp" calling `onOpen(rid, 0)`;
    - the line "Bộ lọc đã áp: `<code>{JSON.stringify(hard_filters)}</code>` · từ parser | do người dùng · corpus {corpus}".
- **Flows that exist** (all in code):
  1. Upload → synchronous analyse → open the recording.
  2. Browse by corpus tab, class filter and page → click → RecordingView.
  3. Play the audio; click a bar to seek; hovering a bar highlights the caption `<mark>` and vice versa.
  4. Natural query:
     - Type, then press **Enter**. The form `onSubmit` runs `parseQuestion` (:34, :27), which calls `/retrieval/parse`.
     - Edit the chips. They can only remove a class, change the predicate, or remove the temporal or duration filter. Adding a class, swapping a/b or editing `min_s` is not possible.
     - Press "Chạy truy vấn" to send `/retrieval/query` with `{question, filters: cleanFilters(...), mode, corpus: view.corpus, language, k: 10}` (:26).
  5. Parser failure → the `catch` calls `setNatural(false)` and the alert reads "Không hiểu được câu hỏi; hãy chọn bộ lọc thủ công." (:27, :43).
  6. Manual filters → "Tìm". An empty question becomes `"{nameA} · {nameB}"` (:26).
  7. Clicking evidence calls `update({recording, t})`, which writes `?recording=…&t=…` (App.tsx:46; [urlState.ts:23-31](../../services/frontend/src/lib/urlState.ts)).
  8. The VI/EN toggle writes `?lang=` and switches UI strings, class names and the caption language.
- **URL state:** `recording`, `corpus` (default `upload` is omitted), `lang` (default `vi`), and `t` (2 decimals). Every update is a `history.pushState`; there is a popstate listener. Question, filters, mode, list class filter and page are not in the URL. — [urlState.ts:4-48](../../services/frontend/src/lib/urlState.ts)
- **Search scope** is the corpus tab selected in the rail (`corpus={view.corpus}`, [App.tsx:43](../../services/frontend/src/App.tsx)). Inside the search panel it is visible only after a search, in the "corpus {corpus}" footer.
- **Number of results:** `k = 10` is fixed in the UI ([SearchPanel.tsx:26](../../services/frontend/src/components/SearchPanel.tsx)). The answer cites at most `MAX_CITED = 3` matched recordings. — [ml/retrieval/answer.py:21,75-82](../../ml/retrieval/answer.py)

### Inferences
- **Probable playback bug** (code reading, not run). `usePlayback` registers its `play`, `seeked` and `loadedmetadata` listeners in a `useEffect` with deps `[recordingId, seekTo]` ([RecordingView.tsx:19-50](../../services/frontend/src/components/RecordingView.tsx)).
  - On the first open of a recording that is not yet cached, the component renders the skeleton (:57), so `audio.current` is null and the effect bails out (:24).
  - When the data arrives the deps have not changed, so the effect does not re-run. Then the playhead and "Vị trí" would not follow playback, and a `?t=` seek coming from a citation would not be applied.
  - Changing only `t` for a recording that is already loaded fires no `loadedmetadata`, so it would not seek either.
  - Clicking a bar still seeks, because `seek()` writes `currentTime` directly (:45-48).
  - This needs a browser check before the redesign. Either way, the redesign should attach the player listeners to the element itself, for example through a callback ref.
- Clicking a bar only seeks; playback does not start, and nothing stops it at the offset. The DEMO script nonetheless says "bấm event để nghe" ([DEMO.md:52](../../docs/DEMO.md)).
- No component calls `scrollIntoView`, so clicking evidence at the bottom of a long page changes the recording view above without bringing it into view.
- After the VI/EN toggle, an existing answer stays in the language it was asked in, because it is a mutation result that is never re-requested.
- The hover link from caption to timeline is lossy. A grouped caption cites only the first event of each class (see Q2), so hovering the 2nd–nth bar of a class highlights nothing in the caption.

### Gaps
- None of these flows were exercised live, so the playback bug is unconfirmed.
- The contents of the demo DB (whether the validation and test corpora are present right now) were not inspected, because that needs Docker.

## Q2. Exactly what does the API return, and which useful fields are not shown?

### Takeaway
The API wraps every response in an envelope, and its detail endpoint already returns events with scores and captions with mention spans. However:
- no endpoint exposes a human-readable recording name (the original filename is never stored);
- there is no structured flag for hedged captions (the hedge exists only in the text);
- `documents[].score` is a rank, not a similarity;
- the list endpoint returns no per-recording class summary.

Showing friendly names or class chips in the list would need small backend changes.

### Cited Findings
- **Envelope** `{success, data, error:{code,message}, meta}`. — [services/common/envelope.py:10-19](../../services/common/envelope.py). The client turns `success:false` into `ApiError(status, code, message, meta)`. — [client.ts:15-38](../../services/frontend/src/api/client.ts)
- **`GET /health`** → `{status:"ready", database, inference, model_version}`. Otherwise it returns 503 `not_ready` with the components in `meta`, which StatusBar reads back. — [main.py:84-95](../../services/api/app/main.py); [StatusBar.tsx:15-23](../../services/frontend/src/components/StatusBar.tsx)
- **`GET /api/v1/taxonomy`** → `{version, sha256, classes:[{class_id, label_en, label_vi}]}` for the 21 polyphonic classes.
  - `label_en` is the dataset source label lowercased (`source_label.lower()`).
  - `label_vi` is the VI lexicon canonical phrase.
  - There is no short label.

  — [main.py:66-70,97-103](../../services/api/app/main.py)
- **`GET /api/v1/models/status`** → `Engine.info()`, which contains `model_version, members, served_run, official, postproc, threshold_mode, taxonomy_version, taxonomy_sha256, embedding_version, device, lbr_run, operating_point`, plus the API-side `api_taxonomy_sha256` and `taxonomy_consistent`. — [ml/inference/engine.py:100-109](../../ml/inference/engine.py); [main.py:105-112](../../services/api/app/main.py)
  - Enabling LBR forces `official = False`. — [engine.py:77-83](../../ml/inference/engine.py)
- **`POST /api/v1/audio/upload`** → 201 `{recording_id, timeline, captions}` with `meta.duplicate=false`; a duplicate SHA returns `{recording_id}` with `meta.duplicate=true`. — [recordings.py:51-84](../../services/api/app/recordings.py)
  - Error codes: 415 `unsupported_format`, 413 `too_large` (50 MB), 422 `undecodable`, 422 `bad_duration` (>600 s), 503 `inference_unavailable`, 500 `integrity`. — [services/common/audio.py:12-70](../../services/common/audio.py)
  - The call is synchronous (inference timeout 300 s, [services/api/app/inference.py:10](../../services/api/app/inference.py)). It returns no progress or job id.
- **Uploads have no human name.**
  - `recording_id = "upload:<uuid4>"` and `source_id = str(uid)`.
  - The original `file.filename` is used only for its suffix and is never persisted.

  — [recordings.py:55-77](../../services/api/app/recordings.py). The demo history is 20 TRAIN recordings (S-0053, S-0031, …) uploaded through this path, so their DataSED names are lost in the DB. — [demo_seed_20261123.md](../../docs/measurements/demo_seed_20261123.md)
- **`GET /api/v1/recordings?corpus=&class_id=&page=&limit≤100`** → a list of recordings with `meta {total, page, limit}`, ordered by `ingested_at DESC`. `class_id` filters on predicted events. — [recordings.py:87-96](../../services/api/app/recordings.py); [ml/retrieval/recordings.py:57-71](../../ml/retrieval/recordings.py)
  - Recording columns: `recording_id, source_dataset, source_id, duration_s, sample_rate, channels, sha256, split, ingested_at, audio_path`. — [ml/retrieval/recordings.py:16-17](../../ml/retrieval/recordings.py)
  - `captured_at` exists in the DB ([001_event_store.sql:14](../../db/migrations/001_event_store.sql)) and is required by [contracts/recording.schema.json](../../contracts/recording.schema.json), but it is **not** returned, and `Recording` in [types.ts:26-37](../../services/frontend/src/api/types.ts) does not have it.
- **`GET /api/v1/recordings/{id}`** → `{recording, events, captions, model_versions, taxonomy_versions}`. — [recordings.py:105-113](../../services/api/app/recordings.py)
  - Event fields: `event_id, class_id, onset_s, offset_s, score, provenance, model_version, taxonomy_version`. — [ml/retrieval/recordings.py:32-38](../../ml/retrieval/recordings.py)
  - Every stored event has `provenance='prediction'`. — [ml/retrieval/store.py:153-166](../../ml/retrieval/store.py)
  - With LBR, `model_version` is `<run>+<lbr run>:<mode>`. — [DEMO.md:130-131](../../docs/DEMO.md)
  - Caption fields: `caption_id, language, text, captioner_version, grounding_mode, evidence:[{event_id, mention_span:[start,end]}]`. — [ml/retrieval/recordings.py:41-54](../../ml/retrieval/recordings.py)
  - `grounding_mode` is constrained by the DB to `constrained | unconstrained`. — [001_event_store.sql:44-52](../../db/migrations/001_event_store.sql)
- **`GET /recordings/{id}/timeline`, `/caption` and `/audio`** exist ([recordings.py:116-142](../../services/api/app/recordings.py)). The UI uses only `/audio`, through `api.audioUrl`. Audio is a plain `FileResponse`: there is no waveform or peaks endpoint.
- **Two caption styles coexist:**
  - **Uploads** use `GroupedTemplateCaptioner` (`caption-grouped-v1.0`).
    - One clause per class, in order of first onset: "Phát hiện: {lớp}, {n} lần, {a}–{b} giây." or "Có thể có (độ tin cậy thấp): …". The EN forms are "Detected: …" and "Possible (low confidence): …".
    - The clauses are joined with a **single space**.
    - There is **one evidence item per clause, pointing at the first event of the class**, and its `mention_span` covers the whole clause.
    - Hedging applies when the class's highest event score is below θ = 0.4756.

    — [ml/captioning/grouped.py:18-71](../../ml/captioning/grouped.py); [ml/configs/serving_caption.yaml:2-5](../../ml/configs/serving_caption.yaml)
  - **The validation/test benchmark corpora** were captioned by `TemplateCaptioner`, one sentence per event. — [scripts/build_retrieval_index.py:75-80](../../scripts/build_retrieval_index.py)
- **`POST /api/v1/retrieval/parse`** `{question (1–500), language}` → `{filters, raw}`. Errors: 503 `query_parser_unavailable` (llama.cpp off) and 502 `query_parser_invalid`. — [retrieval.py:45-59](../../services/api/app/retrieval.py); [schemas.py:28-30](../../services/api/app/schemas.py)
- **`POST /api/v1/retrieval/query`** `{question, filters?, mode ∈ backfill|hybrid|structured_only (default backfill), corpus, language, k 1–50}`. `vector_only` is deliberately not offered to users. — [schemas.py:15-25](../../services/api/app/schemas.py)
  - Errors: 422 `unknown_class`, 503, 409 `embedding_version`. `meta = {corpus, embedding_version}`. — [retrieval.py:62-90](../../services/api/app/retrieval.py)
  - **`filters_source` is `"parsed"` only when `filters` is omitted** ([retrieval.py:65-72](../../services/api/app/retrieval.py)). The UI always sends filters, so the result always reads "do người dùng", even straight after parsing (screenshot 04 shows "· do người dùng · corpus upload").
- **Filters contract.** `classes_all` has 1–5 items. `temporal` is `{predicate: before|after|overlaps|within, a, b, tolerance_s 0–60}`. `duration` is `{class_id, min_s ∈ (0, 600]}`. At least one is required, and the model forbids extra keys. — [ml/retrieval/filters.py](../../ml/retrieval/filters.py)
- **Retrieval result** (generated deterministically by `answer()`) — [answer.py:22-33,65-93](../../ml/retrieval/answer.py):
  - `answer` text: a count sentence ("{n} trong {k} kết quả đầu thoả bộ lọc."), then up to 3 sentences "Trong {rid}, {class} ở {on}–{off} giây, sau đó …", then "Thêm {n} kết quả gần nghĩa nhưng không thoả bộ lọc: {rid, rid, …}." The near list contains **all** near ids.
  - `evidence[]` = `{recording_id, event_id, class_id, onset_s, offset_s}` for the top 3 matched recordings.
  - `filters_applied = {mode, hard_filters, k, language}`.
  - `documents[] = {recording_id, text: "", score: len(ranked) − i, tier: match|near}`. **The score is a rank-derived number, not a cosine similarity.**
- **Recording IDs in the answer text are load-bearing.** `unsupported_claims()` parses the answer text with the regex `(?:In|Trong) (?:datased|datasec|upload):…` and checks every time span against the evidence. This is the RQ3 unsupported-claim metric. — [answer.py:96-119](../../ml/retrieval/answer.py)
- **The DB holds per-recording summaries** (`retrieval_documents.class_ids`, `total_events`, `max_polyphony`) that no endpoint exposes. — [001_event_store.sql:61-69](../../db/migrations/001_event_store.sql)
- **Fields returned today but not shown, or shown only as raw text:**
  - Event `score`: only in a `title` tooltip ([Timeline.tsx:56](../../services/frontend/src/components/Timeline.tsx)); `provenance`; per-event `model_version`.
  - Recording `ingested_at`, `sample_rate`, `channels`, `sha256`.
  - Status `device` (e.g. "cpu"), `embedding_version`, `members`, `taxonomy_consistent`, `threshold_mode`, `postproc`.
  - The query's `meta.embedding_version`.
  - Caption mention spans are shown only as hover underlines.

### Inferences
- A friendly recording name needs a backend change: persist `file.filename`, a new column or a `source_label`. Ingested date + duration + class chips would be the cheapest identity available today. The date is already returned; the class chips would need a join on `events` or `retrieval_documents.class_ids` in `list_recordings`.
- A structured caption (one line per class with event count, hedge badge and score) can be rebuilt client-side from `events` + `score` + the hedge threshold. The threshold, however, is not exposed by the API, so either the threshold is added to `/models/status` or the hedge label is detected in the text.
- The redesign should render evidence from the structured `evidence[]` and `documents[]` rather than change `answer.py` wording, because the answer text format feeds a locked RQ3 metric.
- `documents[].score` must not be presented as a similarity or confidence.

### Gaps
- The response format of `/v1/analyze` beyond the fields the API forwards was not traced; it is irrelevant to the UI.
- I did not check whether `captured_at` is ever populated.

## Q3. What tests exist, what do they assert, and which behaviours must be preserved?

### Takeaway
The frontend has 14 Vitest cases in 4 files, all on pure functions and the API client, in a node environment. There are no component or DOM tests, and no Playwright test runs in CI; the Playwright script only takes screenshots. The behaviours that matter (no empty filter is ever sent, parser 503 → manual fallback, the official/demo badge read from status, the VI decimal comma, the caption-span safety) are documented in ADR-0037 and in an ad-hoc browser check from 03/10.

### Cited Findings
- **`package.json`** has scripts `test: vitest run` and `build: tsc -b && vite build`. There is no jsdom or Testing Library dependency. — [package.json:6-28](../../services/frontend/package.json)
- **`client.test.ts`** (2 tests):
  - Parse, then query: the second fetch body carries the edited `filters.classes_all: ["birds"]`.
  - The parser error is preserved as `{code: "query_parser_unavailable", status: 503}` for the manual fallback.

  — [client.test.ts:7-23](../../services/frontend/src/api/client.test.ts)
- **`searchFilters.test.ts`** (2 tests): `hasFilters({classes_all: []})` is false, and so is `{temporal: undefined, duration: undefined}`; a duration filter survives removal of the last class chip. — [searchFilters.test.ts](../../services/frontend/src/lib/searchFilters.test.ts); implementation [searchFilters.ts:3-13](../../services/frontend/src/lib/searchFilters.ts)
- **`modelBadge.test.ts`** (5 tests):
  - The LBR variant and operating point are named ("LBR V3", "ưu tiên phát hiện", "detection-first"), and the text never says "SED v2".
  - An untagged LBR run falls back to V2 / "điểm F1".
  - B0 is "official" only when the backend says so.
  - f2 is named from the served run.
  - An unknown run shows its basename.

  — [modelBadge.test.ts:18-63](../../services/frontend/src/lib/modelBadge.test.ts)
- **`timeline.test.ts`** (5 tests):
  - Lanes keep only the classes that occur, in taxonomy order, with events sorted.
  - `captionSegments` maps spans to event ids and skips overlapping or out-of-range spans without losing text.
  - Formatting: "12,3" in VI vs "12.3" in EN, `formatClock(125.9) = "2:05"`, and `percent` is clamped.
  - `classColor` gives 21 distinct strings. This tests string inequality, not perceptual distinctness.

  — [timeline.test.ts:17-65](../../services/frontend/src/lib/timeline.test.ts)
- **CI frontend job** (Node 24): `npm ci`, then `npm test`, then `npm run build`. — [.github/workflows/ci.yml:47-68](../../.github/workflows/ci.yml)
- **Python tests that touch the UI contract:**
  - `test_built_frontend_is_served_without_shadowing_the_api` (:135)
  - `test_models_status_exposes_served_run_and_official_flag` (:129)
  - `test_parse_endpoint_and_clear_failure_when_llm_is_down` (:110)
  - `test_taxonomy_endpoint_lists_the_21_sed_classes_with_both_names` (:122)
  - `test_upload_then_read_then_query_round_trip` (:184)

  — [tests/test_api_service.py](../../tests/test_api_service.py)
- **ADR-0037 decisions:**
  1. Natural question is the default mode: call `/retrieval/parse`, show class/predicate/duration chips that can be deleted or have their predicate changed, and only then call `/retrieval/query`.
  2. Parser or LLM failure: keep the question, report the error clearly, switch to manual filters, and never guess a filter.
  3. Evidence shows the recording, the VI class name from `/taxonomy`, onset/offset, and a button that opens the right recording at the right second. Timeline colours follow the taxonomy, and `class_id` is never translated in data.
  4. Read `/models/status`; `official=false` must show a demo label.
  5. New VI phrases go to a review list for the user and do not change the VI lexicon.

  — [ADR-0037:12-16](../../docs/decisions/ADR-0037-giao-dien-truy-van-tu-nhien-va-bang-chung.md)
- **The 03/10 browser check** recorded these checks: `empty_filters_query_disabled`, `no_empty_query_sent`, `empty_filters_message_has_correct_vietnamese`, `question_edit_clears_filters`, `question_edit_clears_answer`, `valid_birds_query_success`, `no_page_errors`.
  - Recorded limitation: the generic question "có những sự kiện gì trong âm thanh này?" is parsed as the first five taxonomy classes, because the parser receives no recording context and the schema requires non-empty filters.

  — [docs/measurements/demo_query_ui_fix_20261003.json](../../docs/measurements/demo_query_ui_fix_20261003.json). The script that produced this JSON is not in the repo: a grep found only references in CLAUDE.md, STATUS.md and the research notes.
- **Code that implements these behaviours:**
  - `runQuery` returns early when `!hasFilters`.
  - Editing the question clears `parsed`, the search result and the parse state.
  - The "Chạy truy vấn" button is disabled when there are no filters.

  — [SearchPanel.tsx:26,35,39-40](../../services/frontend/src/components/SearchPanel.tsx)

### Inferences
Behaviours a redesign must keep, with a test for each:
- (a) Never POST a filter object that `cleanFilters` reduces to empty (`classes_all: []` gives a 422 at the API, which requires `min_length=1` and at least one filter).
- (b) Editing the question clears stale chips and any stale answer.
- (c) A parser 503/502 → a visible error, the question kept, manual mode available, and no guessed filter.
- (d) Parsed filters are always shown and editable before the query.
- (e) The model badge is derived from `/models/status` (`official`, `lbr_run`, `operating_point`), never hard-coded.
- (f) Every evidence item opens recording + time.
- (g) Near matches stay visually and semantically separate from evidence, labelled "gần khớp, không thoả bộ lọc".
- (h) VI decimal comma.
- (i) The `captionSegments` text-preservation invariant.
- (j) Class names and colours come from the `/taxonomy` order, with no hard-coded class list.

The current suite cannot detect a regression in any component's rendering. Adding Testing Library or Playwright component tests would add dependencies, which affects the report tech table (see Q4).

### Gaps
- I did not run `npm test` (constraint: no installs or side effects), so the pass status is taken from CI configuration, not observed.

## Q4. What do DEMO.md, the ADRs and the thesis report say about the UI; which screenshots are embedded, how are they produced, and how are figures rebuilt?

### Takeaway
The report embeds three UI figures in both report versions:
- f03a: screenshots 01 and 02 stacked;
- 03-filter-chip, embedded directly;
- f03b: screenshot 04.

They come from a 33-line Playwright script at 1440×900 against `localhost:8088`, composed by `scripts/build_final_figures.py`. Two report sentences already describe a UI that differs from the code: "mỗi lớp một dòng" and "bấm 'Câu hỏi' để xem bộ lọc". A redesign must update the screenshots, the composed figures, the slides, the capture-script selectors and those sentences together.

### Cited Findings
- **DEMO.md:**
  - Spoken demo script, 0:00–9:00: upload → timeline → EN/VI and click an event to listen → natural question with chips → click a citation (open + seek) → grounding → switch off llama.cpp and use manual filters. — [DEMO.md:47-56](../../docs/DEMO.md)
  - Demo questions:
    - "Bản ghi nào có tiếng động cơ xe chạy không tải?"
    - "Which recordings contain both vehicle idling and horn?"
    - "Có tiếng động cơ xe chạy không tải trước tiếng còi xe không?"
    - "Which recordings have vehicle idling lasting longer than 44.89 seconds?"
    - "Bản ghi nào có tiếng còi xe?"

    — (:60-64)
  - Screenshots are "Ảnh fallback 1440×900", regenerated with `node scripts/capture_demo_screenshots.mjs` while Compose runs. — (:85-97)
  - Switching the LBR mode needs a restart: "công tắc trên giao diện chưa làm". — (:131-132)
- **ADR-0029 §8:**
  - The API image builds the frontend with Node and serves `dist` from FastAPI on a single origin, so there is no separate web container.
  - Port 8088, because 8000 is taken on the dev machine.
  - No authentication and no rate limit. The ADR says to bind to 127.0.0.1 and not to expose the app publicly.

  — [ADR-0029:77-101](../../docs/decisions/ADR-0029-inference-va-api-service.md). Compose publishes `"8088:8000"` with no host IP. — [docker-compose.yml:79-80](../../docker-compose.yml)
- **ADR-0035 §4:** `official=true` only for the locked configuration; any demo configuration reports `false`, and the UI must make that visible. — [ADR-0035:47-50,79-84](../../docs/decisions/ADR-0035-demo-phuc-vu-sed-v2-truoc-s8.md)
- **ADR-0049:**
  - Backfill = the hybrid results followed by vector-only results that do not satisfy the filters.
  - Tier 2 "phải được gắn nhãn 'gần khớp, không thỏa bộ lọc' khi hiển thị hay trả lời".
  - The answer must keep the two tiers separate so the unsupported-claim metric keeps its meaning.
  - Only 29–57% of the top-10 results satisfy the filters.

  — [ADR-0049:26-29,70-73,90](../../docs/decisions/ADR-0049-rq3-backfill.md)
- **ADR-0050:**
  - The served caption is grouped by class and hedged by score.
  - User-requested "notification style": "Mỗi lớp thành một dòng có nhãn đứng đầu".
  - "warning" and "cảnh báo" are forbidden G3 terms (no danger claims, ADR-0001).
  - The VI phrasing needs user approval.

  — [ADR-0050:57,75-89](../../docs/decisions/ADR-0050-template-gop-theo-lop-va-rao-don.md)
- **Report, concise version** (`report/gon_src/05_trien_khai.md`), section "Giao diện người dùng":
  - Text (:102): six parts (upload, list, timeline "bấm vào sự kiện để nghe đúng đoạn", bilingual caption with evidence, natural-question box, model status bar). "Mô tả hiển thị theo kiểu thông báo, **mỗi lớp một dòng**…"
  - Fig `demo1` (:104-108) = `report/gon_figures/f03a_demo_upload_timeline.png`, width 12 cm. Caption "Giao diện: thanh trạng thái, danh sách bản ghi, dòng thời gian và mô tả". Note "ảnh chụp giao diện ngày 24/11/2026; bản ghi … chỉ lấy từ tập huấn luyện".
  - Text (:110): "bấm 'Câu hỏi' để xem bộ lọc mà hệ thống hiểu được, sửa thẻ nếu cần, rồi mới chạy truy vấn".
  - Fig `demochip` (:112-116) = `docs/demo_screenshots/03-filter-chip.png`, width 14 cm, caption "Giao diện: bộ lọc hiện thành thẻ sửa được trước khi truy vấn".
  - Text (:118): clicking a citation opens the right recording and seeks; near matches are listed separately under "gần khớp".
  - Fig `demo2` (:120-124) = `report/gon_figures/f03b_demo_query_evidence.png`, width 13 cm, caption "Giao diện: câu hỏi tự nhiên thành bộ lọc, câu trả lời kèm bằng chứng", note on the question "Có tiếng chim trước tiếng còi xe không?" parsed as `before`.

  — [05_trien_khai.md:100-124](../../report/gon_src/05_trien_khai.md)
- **Other UI claims in the concise report:**
  - 20 TRAIN-only recordings "để ứng dụng minh họa không bao giờ hiển thị dữ liệu kiểm tra". — [05_trien_khai.md:138](../../report/gon_src/05_trien_khai.md)
  - The status flag is shown in the UI. — (:64)
  - The query flow with chips. — (:78)
  - VI is "cho giao diện". — [01_gioi_thieu.md:81](../../report/gon_src/01_gioi_thieu.md)
  - Chips exist because the parser makes mistakes. — [04_phuong_phap.md:139](../../report/gon_src/04_phuong_phap.md); [06_ket_qua.md:289](../../report/gon_src/06_ket_qua.md)
  - The UI uses the template caption. — [06_ket_qua.md:199](../../report/gon_src/06_ket_qua.md)
- **Main report** (`report/final_src/05_trien_khai.md`): the same three figures, from `report/final_figures/…`. It describes six parts, "mỗi lớp một dòng kiểu thông báo", and a badge reading "cấu hình ứng dụng, không phải số chính". The note says "Playwright, 1440×900, chụp trên LBR V3 ngày 24/11/2026". — [final_src/05_trien_khai.md:114-134](../../report/final_src/05_trien_khai.md)
- **Figure composition.** `demo_figures()` puts 01-start + 02-timeline into f03a (titles "Tải lên và danh sách bản ghi" / "Dòng thời gian và mô tả") and 04-rag-evidence into f03b ("Câu hỏi, bộ lọc đã hiểu, câu trả lời và bằng chứng"). Each screenshot gets 7.2 × 4.7 in at 300 dpi via matplotlib `imshow`, and the function raises if a PNG is missing. CLI: `--final-numbers` (required), `--output`, `--labels`. — [scripts/build_final_figures.py:109-150](../../scripts/build_final_figures.py). The `gon_figures/manifest.json` was built from `final_numbers_20261110.json` with `git.dirty: true`. — [report/gon_figures/manifest.json](../../report/gon_figures/manifest.json)
- **Other consumers of the screenshots:**
  - the defence slides use 04-rag-evidence.png ([scripts/build_final_slides.py:38,442](../../scripts/build_final_slides.py));
  - the mid-term slides ([scripts/midterm_slides/part_a.py:150](../../scripts/midterm_slides/part_a.py));
  - the older thesis figures ([scripts/build_thesis_figures.py:29](../../scripts/build_thesis_figures.py)).
- **Capture script** — [capture_demo_screenshots.mjs:9-32](../../services/frontend/scripts/capture_demo_screenshots.mjs):
  1. Headless Chromium with viewport `{width: 1440, height: 900}`, going to `http://localhost:8088`.
  2. `01-start.png` is the viewport.
  3. Clicks `ol.recordings button` `.first()` (the most recently ingested upload), waits for `section[aria-labelledby='timeline-title']`, then 500 ms, and saves `02-timeline.png`. That selector does not exist in the code (Timeline has no such id) and the error is swallowed by `.catch`.
  4. Fills `input.question` with "Có tiếng chim trước tiếng còi xe không?", presses Enter, waits for `.parsed-filters`, and takes an *element* screenshot of `section.panel.search` → `03-filter-chip.png`.
  5. Clicks `.parsed-filters button.primary`, waits for `.answer`, and takes an element screenshot → `04-rag-evidence.png`.

  The search is scoped to corpus `upload`, the default.
- **Screenshot dates.** The PNGs were last committed on 24/11 in `d140fce` ("chụp lại ảnh demo (backfill hai tầng, mô tả kiểu thông báo)"). The sizes are 01 = 111 KB, 02 = 157 KB, 03 = 29 KB, 04 = 167 KB. (Source: `git log -- docs/demo_screenshots/` and `ls`.)
- **Report build:**
  - The concise report is built with `scripts.build_midterm_report --source report/gon_src` into `report/Khoa_luan_environmental_audio_rag_ban_gon.{docx,pdf}`, with figure relabelling through `--labels` into `report/gon_figures/`. — [CLAUDE.md §3, 27/11 and 28/11 entries](../../CLAUDE.md)
  - `scripts.report_system_tables` reads `services/frontend/package.json` for the tech-stack table f15, which has rows for React ^19.3.0, TypeScript/Vite, TanStack Query, Vitest/Playwright. — [scripts/report_system_tables.py:30,208-210](../../scripts/report_system_tables.py); [report/final_tables/f15 rows 20-23](../../report/final_tables)
  - f15 also drives the logo figure `t01_tech_stack.png`. CLAUDE.md notes that f15 is shared by both report versions.
  - `scripts.report_workload` counts the TS/TSX lines in `services/frontend/src`. — [scripts/report_workload.py:46-47,72](../../scripts/report_workload.py)
- **The VI phrase review list** contains hard-coded UI phrases. Some are stale: "Demo — SED v2, chưa phải hệ thống chính thức", which the code no longer uses, and "CPU có thể mất khoảng một phút". — [scripts/report_vi_phrasing_review.py:14-19](../../scripts/report_vi_phrasing_review.py)

### Inferences
- **Report vs code mismatches today:**
  1. **"Mỗi lớp một dòng":** the grouped clauses are joined with a space and rendered inline in one `<blockquote>`. Screenshot 02 shows a single four-sentence paragraph.
  2. **"Bấm 'Câu hỏi' để xem bộ lọc":** "Câu hỏi" is a `type="button"` mode toggle; parsing happens on Enter, and natural mode has no submit button.
  3. **"không bao giờ hiển thị dữ liệu kiểm tra":** the rail has a "Test (benchmark)" tab that lists the `test` corpus (DataSED test split recordings with predictions), and the DB keeps validation/test across `-ResetHistory` ([DEMO.md:29-30](../../docs/DEMO.md)).
  4. **"20 bản ghi":** the list shows 32 in screenshots 01 and 02, because the latency-run uploads were added.
- A redesign can turn mismatches 1–3 into truths, by rendering clauses as lines, adding an explicit "Phân tích câu hỏi" button, and hiding or relabelling the test corpus. Otherwise the report text must change.
- Any redesign must:
  - keep or update the selectors `ol.recordings button`, `input.question`, `.parsed-filters`, `.parsed-filters button.primary`, `section.panel.search` and `.answer` in the capture script;
  - re-run `build_final_figures` for both `final_figures` and `gon_figures` (with `--labels`);
  - rebuild both DOCX/PDF files and the slides.
- At 12–13 cm print width, the 1440-px screenshot scales to about 0.083 mm/px, so a 12 px UI label prints at roughly 1 mm. The earlier review already flagged UI text in figures as too small ([research_notes/Đánh giá khóa luận audio RAG/noi_bo_he_thong.md:144](../Đánh%20giá%20khóa%20luận%20audio%20RAG/noi_bo_he_thong.md)). A narrower capture viewport, or element screenshots per panel, would print better.

### Gaps
- I did not open the built DOCX/PDF to read the exact figure numbers (Hình 5.x) assigned at build time.

## Q5. Concrete visual and UX problems in the four screenshots

### Takeaway
The main problems:
- raw machine identifiers are used as the user-facing identity everywhere (UUIDs, run ids, internal mode names, JSON);
- the caption is a 25 px run-on paragraph that is underlined throughout;
- the search answer repeats the same UUIDs three times;
- the timeline has truncated labels, ticks that are not round numbers, grid lines that do not line up with the ticks, and classes whose colours are hard to tell apart;
- controls are native and unstyled, and the main query action has no visible button.

### Cited Findings (observations; each names its screenshot)
- **01-start.png (1440×900 viewport)** — [01-start.png](../../docs/demo_screenshots/01-start.png):
  - The header strip shows a ~75-character monospace `sed_served_B0_20261107T175659Z+sed_lbr_B0v3_20261110T042337Z:recall_first`. Next to it is an orange-bordered badge with a full sentence ("LBR V3 · điểm ưu tiên phát hiện — cấu hình ứng dụng, không phải số chính"). The header plus a rule takes about 150 px of height.
  - The recording list shows only truncated UUID fragments (`↑ 616cdbf2-269f-4dc8-b`) and a duration. There is no date, no class summary and no event count, and seven rows are visible before the fold.
  - The corpus tabs wrap onto two rows, with "Test (benchmark)" alone on row 2; the VI UI uses the English word "benchmark".
  - The class filter is a bare native `<select>` ("— mọi lớp —").
  - The empty-stage card spends ~180 px on one instruction sentence. The search panel below has a 12 px faint helper paragraph spanning the whole width.
  - Primary-looking "Câu hỏi" (black) and "Bộ lọc thủ công", the latter in **unstyled default browser button chrome** with a grey square border (app.css only styles `.primary`, `.segmented`, `.tabs`, `.recordings`, `.pager`, `.evidence` and `.filter-chip` buttons; [app.css:39-47,553-571](../../services/frontend/src/styles/app.css)).
  - A lone native `<select>` showing "backfill", unlabelled and in English.
  - The lower-right half of the viewport is empty.
- **02-timeline.png** — [02-timeline.png](../../docs/demo_screenshots/02-timeline.png):
  - The recording title is the full `upload:616cdbf2-269f-4dc8-b7c4-359ba0ca89a0` in a ~22 px monospace font.
  - The native audio control sits as a separate bar above the timeline; there is no waveform.
  - The timeline axis labels "0,0 19,4 38,8 58,2 77,7 97,1 116,5" are not round numbers (duration/6) and have no unit.
  - The lane-track background grid draws a line every 10% (`repeating-linear-gradient(... transparent 1px 10%)`, [app.css:441](../../services/frontend/src/styles/app.css)), which does not line up with the ticks at 16.7%.
  - The lane label "âm thanh dạng xung giống tiếng s…" is cut off at the 13.5 rem label column.
  - Bars for `dog_barkings_and_howlings` (olive) and `voices` (olive-brown) are hard to tell apart.
  - The playhead is an orange glowing line at 0.
  - The "Vị trí 0,0 s" fact is in a large monospace font.
  - The caption is rendered at ~25.6 px (`--text-caption` clamp max 1.6 rem, [tokens.css:23](../../services/frontend/src/styles/tokens.css); [app.css:494-506](../../services/frontend/src/styles/app.css)) as one four-sentence paragraph ("Phát hiện: tiếng người nói, 4 lần, 0,0–114,2 giây. Phát hiện: …"). **Every** sentence is underlined, because each grouped clause is one mention span and the `<mark>` hairline underline is always on.
  - Below the caption, the jargon line "caption-grouped-v1.0 · constrained · 4 trích dẫn tới sự kiện".
  - A second copy of the 75-character model_version string in the footer, with "taxonomy_version 0.1".
  - The search panel starts at about y = 780 of 900, so it sits below the fold once a recording is open.
- **03-filter-chip.png** (element screenshot, 1056 px wide) — [03-filter-chip.png](../../docs/demo_screenshots/03-filter-chip.png):
  - The chip "tiếng chim [xảy ra trước ▾] tiếng còi xe ×" contains a raw native select with its arrow, inside a pill. The two class names in the temporal chip have no colour swatch (only `classes_all` chips get one, [SearchPanel.tsx:39](../../services/frontend/src/components/SearchPanel.tsx)), and the class names cannot be edited.
  - The "Chạy truy vấn" button sits beside the chips, while the mode select ("backfill") sits on its own row below, disconnected from the action.
  - The label "Bộ lọc đã hiểu — có thể sửa trước khi tìm:" is 12 px and faint.
- **04-rag-evidence.png** (element screenshot, 1056×1229) — [04-rag-evidence.png](../../docs/demo_screenshots/04-rag-evidence.png):
  - The answer paragraph (~20 px) contains **10 full UUIDs** inline: 2 matched and 8 near ("Thêm 8 kết quả gần nghĩa… upload:81a72ced-…, upload:4d903e5d-…, …").
  - The evidence list then repeats each matched UUID once per event: 4 rows for 2 recordings.
  - The near-match list then repeats all 8 UUIDs again, each with a faint "gần khớp" tag.
  - The last line shows raw JSON: `Bộ lọc đã áp: {"temporal":{"predicate":"before","a":"birds","b":"horn","tolerance_s":0}} · do người dùng · corpus upload`. English class ids are shown to the user, and "do người dùng" is misleading because the filters came from the parser.
  - There is no visual grouping by recording, no mini-timeline showing where the birds → horn evidence sits, and no indication of whether the chain satisfies "before" (it does: 23,1–25,0 then 65,3–68,9).
  - Bird evidence is dark green and horn is pink; the swatches are 0.7 rem.
- **Copy and number inconsistencies:**
  - The busy text promises "khoảng một phút". The measured CPU upload+analysis has a median of 3.89 s and a p95 of 11.96 s for 3.4–179.6 s audio. — [latency_lbrv3_20261123.md](../../docs/measurements/latency_lbrv3_20261123.md); [UploadPanel.tsx:48](../../services/frontend/src/components/UploadPanel.tsx)
  - The empty-stage text tells users to *hover* ("rê chuột lên một cụm từ"), which does not work on touch screens or with the keyboard. — [App.tsx:36](../../services/frontend/src/App.tsx)
- **In natural mode there is no visible submit control**, and "Câu hỏi" looks like one (`.primary` styling) but only toggles the mode. — [SearchPanel.tsx:36,41](../../services/frontend/src/components/SearchPanel.tsx)

### Inferences
These are opinions grounded in the observations above:
- The hierarchy is inverted: provenance strings and IDs get the largest monospace treatment, while what was detected (classes, counts, times) is small or buried in prose.
- The answer block is hard to scan because the near-miss list is a third copy of the same IDs.
- Answer and recording are never visible together: the capture script photographs them separately, and the page layout stacks them vertically.

### Gaps
- No screenshots exist of the EN mode, dark mode, the manual-filter form, a parser-failure state, an upload in progress, a duplicate upload, a recording with no events, or a narrow/mobile viewport. Their visual problems are inferred only from code.

## Q6. Design tokens, class colour mapping, responsiveness, dark mode, keyboard/ARIA, Vietnamese handling

### Takeaway
- The visual language is a warm "field-notebook" palette: oklch paper and ink with one amber signal colour, IBM Plex Sans/Mono, a dot-grid page background, 10 px panel radius and a soft shadow.
- Dark mode exists only through `prefers-color-scheme`; there is no toggle.
- The 21 class colours use golden-angle hues with three lightness steps. In light mode 14 of the 21 bar colours fall below 3:1 against the lane track. Faint 12 px text is about 3.3–3.5:1.
- Several ARIA patterns are half-implemented: tabs without panels, a radiogroup built from `aria-pressed` buttons, and hover-only caption links.

### Cited Findings
- **Tokens** (comment: "Field-notebook instrument: warm paper, ink, one amber signal colour for 'now'") — [tokens.css:1-53](../../services/frontend/src/styles/tokens.css):
  - Paper: `--paper oklch(96.5% .012 85)`, raised 98.5%, sunk 93%.
  - Ink: `--ink oklch(24% .02 60)`, soft 45%, faint 62%.
  - Rules: `--rule 86%`, `--rule-strong 72%`.
  - Signal: `--signal oklch(72% .17 62)`, `--signal-ink 38%`.
  - States: `--ok oklch(58% .12 150)`, `--warn oklch(62% .16 35)`, `--mark oklch(88% .09 85)`.
  - Fonts: `"IBM Plex Sans"` / `"IBM Plex Mono"`.
  - Type scale: xs 0.75 rem, sm 0.8125 rem, base clamp(0.9375–1 rem), lg clamp(1.125–1.3 rem), caption clamp(1.2–1.6 rem).
  - Spacing: 0.25 / 0.5 / 0.75 / 1.25 / 2 rem.
  - Radii: 3 px and 10 px. `--lane-label` 13.5 rem.
  - Shadows and easing: inset-highlight + soft drop shadow, `--duration-fast` 140 ms, ease-out-expo.
- **Dark mode** redefines the paper, ink, rule, signal and mark tokens under `@media (prefers-color-scheme: dark)` only. `--ok` and `--warn` are not redefined. There is no manual theme toggle and no `[data-theme]` hook. — [tokens.css:38-53](../../services/frontend/src/styles/tokens.css)
- **Body background** is a radial dot grid (18 px) over `--paper`, at a fixed `oklch(50% .02 70 / .08)` in both themes. — [app.css:7-16](../../services/frontend/src/styles/app.css)
- **Fonts** are bundled through `@fontsource`: Sans 400 and 600, Mono 400, version 5.3.0. The 400.css files include a `vietnamese` unicode-range subset. No CDN is used at runtime. — [main.tsx:1-3](../../services/frontend/src/main.tsx); `node_modules/@fontsource/ibm-plex-sans/400.css`
- **Class colours:**
  - `classColor(i) = oklch(L% 0.14 h)`, with `h = i·137.508 mod 360` and `L = [66, 54, 76][i mod 3]`, keyed by taxonomy index. — [timeline.ts:24-32](../../services/frontend/src/lib/timeline.ts); [useTaxonomy.ts:29](../../services/frontend/src/lib/useTaxonomy.ts)
  - Bars are drawn at `opacity: 0.82` and grow `scaleY(1.35)` with an ink outline on hover or active. — [app.css:445-463](../../services/frontend/src/styles/app.css)
  - The same colours are used in light and dark mode.
- **Computed mapping** (my run of `load_taxonomy` and the VI lexicon; the VI label length is the number of characters used as the lane label):

| i | class_id | label_vi (len) | colour |
|---|---|---|---|
| 0 | bells | tiếng chuông (12) | oklch(66% .14 0.0) |
| 1 | birds | tiếng chim (10) | oklch(54% .14 137.5) |
| 2 | cat_fights_and_moans | tiếng mèo kêu hoặc đánh nhau (28) | oklch(76% .14 275.0) |
| 3 | chicken_coop | tiếng gà trong chuồng (21) | oklch(66% .14 52.5) |
| 4 | cicadas_and_crickets | tiếng côn trùng như ve sầu hoặc dế (34) | oklch(54% .14 190.0) |
| 5 | crows_seagulls_magpies | tiếng chim kêu gắt như quạ, mòng biển hoặc chim ác là (53) | oklch(76% .14 327.5) |
| 6 | dog_barkings_and_howlings | tiếng chó sủa hoặc tru (22) | oklch(66% .14 105.0) |
| 7 | glass_breaking | tiếng kính vỡ (13) | oklch(54% .14 242.6) |
| 8 | horn | tiếng còi xe (12) | oklch(76% .14 20.1) |
| 9 | jet_aircrafts | tiếng máy bay phản lực (22) | oklch(66% .14 157.6) |
| 10 | lawn_mower_brush_cutter_olive_shaker | tiếng máy làm vườn như máy cắt cỏ hoặc máy phát cỏ (50) | oklch(54% .14 295.1) |
| 11 | music | tiếng nhạc (10) | oklch(76% .14 72.6) |
| 12 | propeller_aircrafts | tiếng máy bay cánh quạt hoặc trực thăng (39) | oklch(66% .14 210.1) |
| 13 | sirens_and_alarms | âm thanh giống còi hú hoặc chuông báo động (42) | oklch(54% .14 347.6) |
| 14 | thunder_fireworks_gunshot | âm thanh dạng xung giống tiếng sấm, pháo hoa hoặc tiếng súng (60) | oklch(76% .14 125.1) |
| 15 | train | tiếng tàu hỏa (13) | oklch(66% .14 262.6) |
| 16 | vacuum_cleaner_fan_hairdryer | tiếng thiết bị gia dụng như máy hút bụi, quạt hoặc máy sấy tóc (62) | oklch(54% .14 40.1) |
| 17 | vehicle_idling | tiếng động cơ xe chạy không tải (31) | oklch(76% .14 177.6) |
| 18 | vehicle_pass_by | tiếng xe chạy qua (17) | oklch(66% .14 315.1) |
| 19 | voices | tiếng người nói (15) | oklch(54% .14 92.7) |
| 20 | workshop | tiếng máy móc của xưởng hoặc công trình (39) | oklch(76% .14 230.2) |

  — sources: [ml/configs/taxonomy.yaml](../../ml/configs/taxonomy.yaml), VI lexicon via [main.py:65-70](../../services/api/app/main.py), formula in [timeline.ts:28-32](../../services/frontend/src/lib/timeline.ts). Taxonomy version 0.1.
- **EN labels** are the dataset source labels lowercased, so they are ungrammatical or plural-odd: "cat fight and moans", "dog barkings and howlings", "jet aircrafts", "lawn mower brush cutter and olive shaker". — [main.py:66](../../services/api/app/main.py)
- **Contrast.** I converted OKLCH to sRGB and applied the WCAG 2 formula (scratch script `contrast.py` in the session scratchpad; gamut-clipped, so approximate):
  - `--ink-faint` (used by `.muted`, `.small`, the axis, figcaptions, facts `dt`) on panel `--paper-raised` = **3.50:1**, on `--paper` 3.30:1, on `--paper-sunk` 2.97:1. All fail 4.5:1 for normal text, and these labels are usually 12 px.
  - `--ok` on raised = 3.89:1 and `--warn` 3.74:1, both used as small pill text.
  - `--ink-soft` 7.16:1, `--signal-ink` 9.92:1 and `--ink` 15.8:1 all pass.
  - Dark mode: faint 3.84 on raised, ok 4.06, warn 4.22.
  - Class bars against the light lane track (`--paper-sunk`, before the 0.82 opacity):
    - all 7 L76 classes (2, 5, 8, 11, 14, 17, 20) sit at 1.64–1.86:1;
    - all 7 L66 classes sit at 2.32–2.72:1;
    - only the L54 classes reach 3.59–4.45:1;
    - so **14 of 21 fall below the 3:1 non-text contrast guideline** (WCAG 1.4.11).
  - In dark mode the pattern flips: L54 classes 3.5–4.3:1, the others 5.7–9.5:1.
- **Hue neighbours** (|Δh| small, separated only by lightness):
  - bells 0.0 / horn 20.1 / sirens 347.6 / vacuum 40.1;
  - voices 92.7 / dog 105.0 / music 72.6;
  - thunder 125.1 / birds 137.5 / jet 157.6;
  - vehicle_idling 177.6 / cicadas 190.0 / propeller 210.1;
  - workshop 230.2 / glass 242.6 / train 262.6.

  The dog/voices pair is visibly confusable in 02-timeline.png. The test only checks that the 21 strings differ. — [timeline.test.ts:61-64](../../services/frontend/src/lib/timeline.test.ts)
- **Lane labels:** 9 of 21 VI labels are ≥ 31 characters, the longest 62. In the 13.5 rem column at `--text-sm` with `text-overflow: ellipsis`, they get cut off ([app.css:415-430](../../services/frontend/src/styles/app.css)). The `title` tooltip shows the English `class_id` (`thunder_fireworks_gunshot`), not the full VI label. — [Timeline.tsx:41](../../services/frontend/src/components/Timeline.tsx)
- **Responsiveness:**
  - Two breakpoints only: ≤900 px gives one column; ≤600 px sets `--lane-label` to 7 rem. — [app.css:165-169,480-484](../../services/frontend/src/styles/app.css)
  - `.shell` max-width 1440 px. The status bar is a wrapping flex row. — (:54-68)
  - There are no sticky elements. With one column, the upload panel and the list come before the recording, and the search sits at the very bottom.
  - Bars use percentage positioning with a 3 px minimum width. There is no zoom or scroll for long recordings (up to 600 s).
- **Motion:** `prefers-reduced-motion` disables all animation and transitions. — [app.css:609-616](../../services/frontend/src/styles/app.css). Existing motion: dropzone lift, busy pulse, skeleton shimmer, bar scale, primary lift.
- **Keyboard and ARIA:**
  - The corpus tabs use `role="tablist"`/`role="tab"`/`aria-selected` but have no `tabpanel`, no `aria-controls` and no arrow-key handling. — [RecordingList.tsx:42-57](../../services/frontend/src/components/RecordingList.tsx)
  - The filter-type control is `role="radiogroup"` whose children are buttons with `aria-pressed`, not `role="radio"`. — [SearchPanel.tsx:37](../../services/frontend/src/components/SearchPanel.tsx)
  - Caption `<mark>`s react only to the mouse and cannot be focused, so the caption → event link is mouse-only. — [CaptionView.tsx:23-30](../../services/frontend/src/components/CaptionView.tsx)
  - Timeline bars are focusable buttons with an aria-label, and focus mirrors hover (good). The score is missing from the aria-label, and the axis and playhead are `aria-hidden`. — [Timeline.tsx:47-63](../../services/frontend/src/components/Timeline.tsx)
  - The question input has no label. The mode select has `aria-label="mode"` and the chip predicate select has `aria-label="predicate"`, both in English. The pager buttons "←"/"→" have no aria-label. — [SearchPanel.tsx:35,39,41](../../services/frontend/src/components/SearchPanel.tsx); [RecordingList.tsx:91-98](../../services/frontend/src/components/RecordingList.tsx)
  - Live regions: `aria-live="polite"` on the parsed filters and the answer; `role="status"`/`role="alert"` on notices; `aria-busy` on the skeleton.
  - The focus ring is a global `:focus-visible` 2 px `--signal` outline, which is 2.48:1 on raised paper in light mode. — [app.css:48-51](../../services/frontend/src/styles/app.css)
- **Vietnamese handling:**
  - `<html lang="vi">` is static and is never updated when EN is chosen. — [index.html:2](../../services/frontend/index.html). The caption `<blockquote>` does carry its own `lang`. — [CaptionView.tsx:18](../../services/frontend/src/components/CaptionView.tsx)
  - VI numbers use a decimal comma (`formatSeconds`, [timeline.ts:39-43](../../services/frontend/src/lib/timeline.ts)), matching the VI captions and answers ([answer.py:60-62](../../ml/retrieval/answer.py)).
  - Strings are inline ternaries per component, with no message catalogue.
  - English leaks into the VI UI: "Dev (benchmark)", "Test (benchmark)", the mode options `backfill/hybrid/structured_only`, "corpus", "model_version", "taxonomy_version", the JSON keys of the filters, `class_id`s in tooltips, and the `captioner_version`/`grounding_mode` codes.
  - The VI and EN labels for the language buttons are `lang.toUpperCase()`. The aria-label is "Ngôn ngữ / Language". — [StatusBar.tsx:56-62](../../services/frontend/src/components/StatusBar.tsx)

### Inferences
- The warm-paper look plus IBM Plex is a coherent but dated "instrument" aesthetic. Low-contrast faint text, the dotted background, native controls and monospace-heavy headers are the likely reasons it reads as old-fashioned; that is an opinion.
- A redesign needs a class palette that is checked for contrast against the track in both themes, and for the confusable pairs, while keeping the colour derived from taxonomy order (ADR-0037 §3, no hard-coded list).
- There is a separate entity-colour scheme in the report charts (Paul Tol palette, CLAUDE.md 28/11 entry). Aligning UI and report colours is optional.

### Gaps
- Contrast was computed, not measured on rendered pixels.
- No automated accessibility tool (axe) was run.
- Dark mode was not seen in any screenshot.

## Q7. How is the frontend served and gated, and what constraints apply?

### Takeaway
- There is no nginx. The built SPA (`dist/`) is served by FastAPI `StaticFiles(html=True)` on the same origin as the API, inside the API Docker image on :8088 (Compose `--profile app`), or by `scripts.serve_demo` on :8010. The Vite dev server on :5173 proxies `/api` and `/health`.
- Gates: `npm test` + `npm run build` in CI, plus pytest's `test_built_frontend_is_served_without_shadowing_the_api`.
- The demo must work offline: fonts are bundled, models are local, there is no CDN, no auth, and it is local-only.

### Cited Findings
- **API image.** The multi-stage build is `node:24-slim`, then `npm ci`, then `npm run build`, then copy into `python:3.12-slim` at `services/frontend/dist`. — [services/api/Dockerfile:5-24](../../services/api/Dockerfile)
- **Mounting.** `FRONTEND_DIST` is mounted last at `/` so API routes win. — [main.py:38-45,114-116](../../services/api/app/main.py)
- **Compose** (`api`, profile `app`): `ports "8088:8000"`, `FRONTEND_DIST=/app/services/frontend/dist`, `EARAG_LLM_ENDPOINT=http://host.docker.internal:8081` (llama.cpp on the host). The inference container is CPU-only, with `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1`, and `EARAG_SERVED_LBR`/`EARAG_SERVED_MODE` set by environment variables. — [docker-compose.yml:33-83](../../docker-compose.yml)
- **Any UI change requires rebuilding the API image**: `docker compose --profile app up -d --build api`, or `demo_up.ps1`, which builds. — [DEMO.md:16-21,127-129](../../docs/DEMO.md)
- **`scripts.serve_demo`**: `--api-port 8010` by default; it builds the frontend only if `dist/index.html` is missing (it needs npm, otherwise the API runs without the UI). — [scripts/serve_demo.py:3,31,58-63](../../scripts/serve_demo.py)
- **Vite dev:** port 5173, with a proxy for `/api` and `/health` to `VITE_API_TARGET`, default `http://localhost:8010`. — [vite.config.ts:4-12](../../services/frontend/vite.config.ts)
- **Installed versions** (from node_modules): react 19.3.0, vite 8.3.1, @tanstack/react-query 5.103.2, vitest 5.0.2, typescript 7.0.2, @fontsource/ibm-plex-sans 5.3.0. Playwright ^1.63.0 is a devDependency. — [package.json](../../services/frontend/package.json)
- **TypeScript** is strict, with `noUnusedLocals`/`noUnusedParameters` and target ES2022. — [tsconfig.json](../../services/frontend/tsconfig.json)
- **QueryClient** defaults: `retry: 1`, `refetchOnWindowFocus: false`. — [main.tsx:13](../../services/frontend/src/main.tsx)
- **Offline:** "không tải model trong lúc trình bày"; Qwen is a local GGUF; the parser fallback is manual filters. — [DEMO.md:75-83](../../docs/DEMO.md). The fonts are local `@fontsource` packages ([main.tsx:1-3](../../services/frontend/src/main.tsx)).
- **Security posture:** no authentication and no rate limiting; local demo only. — [ADR-0029:99-101](../../docs/decisions/ADR-0029-inference-va-api-service.md); [report/gon_src/05_trien_khai.md:138](../../report/gon_src/05_trien_khai.md)
- **Domain constraints** that UI copy and visuals must respect:
  - No risk scores and no emergency or security claims. — [CLAUDE.md §4 "Không có risk score"](../../CLAUDE.md)
  - The G3 forbidden terms include "warning" and "cảnh báo". — [ADR-0050:86-87](../../docs/decisions/ADR-0050-template-gop-theo-lop-va-rao-don.md)
  - The demo shows only TRAIN-derived history. — [DEMO.md:42-45](../../docs/DEMO.md)
  - `class_id` is never translated in data. — [CLAUDE.md §5](../../CLAUDE.md)
- **The served system is visible to users.** By default it is B0 with LBR V3 `recall_first`, so `official=false`, and test recall/precision is 0.8203/0.7812 (B0 alone: 0.5351/0.9706). DEMO.md says to tell the audience that the demo prioritises detection. — [DEMO.md:111-118](../../docs/DEMO.md)
- **Processing time:** median 3.89 s, p95 11.96 s on CPU; combined query median 0.221 s. — [latency_lbrv3_20261123.md](../../docs/measurements/latency_lbrv3_20261123.md)
- **Report coupling:** the npm dependency list feeds the report tech table and logo figure; the frontend line count feeds the workload table (see Q4).

### Inferences
- New UI libraries must be bundled through npm, not loaded from a CDN, to keep the demo offline-safe. Each one also changes the report's tech table (f15 and t01, both report versions) and the workload numbers, so any additions should be few and deliberate.
- A component-test setup (jsdom or Testing Library) or a Playwright smoke test in CI would be new devDependencies with the same report coupling.
- Because upload is a synchronous POST with no progress or job id, a redesign can show only an indeterminate progress state. Realistic copy would say "a few seconds" rather than "about a minute".

### Gaps
- I did not verify whether the current `services/frontend/dist` matches `src` (a built `dist/` exists locally with `assets/` and `index.html`).
- I did not check whether port 8088 actually binds only to localhost on the demo machine.

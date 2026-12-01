import { useMutation } from "@tanstack/react-query";
import { type FormEvent, useEffect, useRef, useState } from "react";

import { api, ApiError } from "../api/client";
import type { Corpus, Filters, Language, Mode } from "../api/types";
import { describeFilters } from "../lib/filterEdit";
import { cleanFilters, hasFilters } from "../lib/searchFilters";
import type { TaxonomyView } from "../lib/useTaxonomy";
import { AnswerView, type OpenEvidence } from "./AnswerView";
import { FilterBuilder, type FilterSource } from "./FilterBuilder";
import { Icon } from "./Icon";

const SLOW_PARSE_S = 10;
const MODES: { id: Mode; vi: string; en: string; helpVi: string; helpEn: string }[] = [
  { id: "backfill", vi: "Khớp trước, rồi gần nghĩa", en: "Matches, then similar",
    helpVi: "Khuyến nghị. Bản ghi thỏa bộ lọc đứng trước; chỗ còn trống lấp bằng bản ghi gần nghĩa, liệt kê riêng.",
    helpEn: "Recommended. Recordings that satisfy the filter come first; similar ones fill the rest, listed separately." },
  { id: "hybrid", vi: "Kết hợp", en: "Hybrid",
    helpVi: "Chỉ bản ghi thỏa bộ lọc, xếp theo độ gần nghĩa với câu hỏi.",
    helpEn: "Only recordings that satisfy the filter, ranked by similarity to the question." },
  { id: "structured_only", vi: "Chỉ bộ lọc", en: "Filter only",
    helpVi: "Chỉ bản ghi thỏa bộ lọc, không dùng độ gần nghĩa.",
    helpEn: "Only recordings that satisfy the filter, without similarity ranking." },
];
const EXAMPLES = {
  vi: ["Có tiếng chim trước tiếng còi xe không?", "Bản ghi nào có cả tiếng người nói và tiếng nhạc?", "Bản ghi nào có tiếng xe chạy qua kéo dài hơn 10 giây?"],
  en: ["Were there birds before a car horn?", "Which recordings have both voices and music?", "Which recordings have a vehicle passing for more than 10 seconds?"],
};

type Props = { corpus: Corpus; language: Language; taxonomy: TaxonomyView; onOpen: OpenEvidence };

function useTicker(running: boolean): number {
  const [seconds, setSeconds] = useState(0);
  useEffect(() => {
    setSeconds(0);
    if (!running) return;
    const started = performance.now();
    const id = window.setInterval(() => setSeconds((performance.now() - started) / 1000), 500);
    return () => window.clearInterval(id);
  }, [running]);
  return seconds;
}

export function SearchPanel({ corpus, language, taxonomy, onOpen }: Props) {
  const vi = language === "vi";
  const [question, setQuestion] = useState("");
  const [filters, setFilters] = useState<Filters | null>(null);
  const [source, setSource] = useState<FilterSource>("manual");
  const [mode, setMode] = useState<Mode>("backfill");
  const [notice, setNotice] = useState<string | null>(null);
  const controller = useRef<AbortController | null>(null);
  const latest = useRef(0); // only the newest parse may write filters (an older reply arriving late is dropped)
  const parse = useMutation({
    mutationFn: (q: string) => {
      controller.current = new AbortController();
      return api.parse({ question: q, language }, controller.current.signal);
    },
  });
  const search = useMutation({ mutationFn: api.query });
  const waited = useTicker(parse.isPending);
  const currentMode = MODES.find((m) => m.id === mode) ?? MODES[0];

  const startParse = async (text: string) => {
    if (!text.trim()) return;
    controller.current?.abort();
    const id = ++latest.current;
    setFilters(null);
    setNotice(null);
    search.reset();
    try {
      const reply = await parse.mutateAsync(text.trim());
      if (id !== latest.current) return;
      const parsed = cleanFilters(reply.data.filters);
      setFilters(parsed);
      setSource(hasFilters(parsed) ? "parsed" : "manual");
      if (!hasFilters(parsed)) setNotice(vi ? "Không nhận ra điều kiện nào trong câu hỏi. Hãy tự đặt bộ lọc bên dưới." : "No condition was recognised. Set the filter yourself below.");
    } catch (error) {
      if (id !== latest.current || (error instanceof DOMException && error.name === "AbortError")) return;
      setFilters({}); // parser down or invalid: hand control back with an EMPTY manual filter (no guessing)
      setSource("manual");
    }
  };
  const submit = (event: FormEvent) => {
    event.preventDefault();
    void startParse(question);
  };
  const cancel = () => {
    latest.current += 1;
    controller.current?.abort();
    parse.reset();
  };
  const editQuestion = (text: string) => {
    setQuestion(text);
    cancel(); // always: a reply for the old question must not land on the new one (isPending may lag a render)
    if (source !== "manual") setFilters(null); // parsed chips belong to the old question
    setNotice(null);
    search.reset();
    parse.reset();
  };
  const editFilters = (next: Filters) => {
    setFilters(next);
    if (source === "parsed") setSource("edited");
    search.reset();
  };
  const run = () => {
    if (!filters || !hasFilters(filters)) return; // never send an empty filter (ADR-0037)
    const clean = cleanFilters(filters);
    const text = question.trim() || describeFilters(clean, (id) => taxonomy.name(id, language), language);
    search.mutate({ question: text, filters: clean, mode, corpus, language, k: 10 });
  };
  const canRun = filters !== null && hasFilters(filters) && !search.isPending;
  const parseError = parse.isError && !(parse.error instanceof DOMException) ? parse.error : null;

  return (
    <section className="search" aria-labelledby="search-title" data-capture="search">
      <div className="section-head">
        <h2 id="search-title">{vi ? "Hỏi kho âm thanh" : "Ask the archive"}</h2>
        <span className="scope-tag">{vi ? "Tìm trong" : "Searching"}: {corpus === "upload" ? (vi ? "Bản tải lên" : "Uploads") : vi ? "Tập phát triển" : "Development set"}</span>
      </div>
      <form className="ask" onSubmit={submit}>
        <label htmlFor="question" className="field-label">{vi ? "Câu hỏi bằng tiếng Việt hoặc tiếng Anh" : "Question in English or Vietnamese"}</label>
        <div className="ask-row">
          <input id="question" className="question" value={question} maxLength={500} autoComplete="off"
            placeholder={vi ? "Ví dụ: có tiếng chim trước tiếng còi xe không?" : "e.g. were there birds before a car horn?"}
            onChange={(e) => editQuestion(e.target.value)} />
          <div className="ask-actions">
            {parse.isPending ? (
              <button type="button" className="secondary" onClick={cancel}>{vi ? "Hủy" : "Cancel"}</button>
            ) : (
              <button type="submit" className="primary" disabled={!question.trim()}>
                <Icon name="spark" size={16} />{vi ? "Phân tích câu hỏi" : "Read question"}
              </button>
            )}
            {filters === null && !parse.isPending && (
              <button type="button" className="link manual-link" onClick={() => { setFilters({}); setSource("manual"); search.reset(); }}>
                {vi ? "Hoặc tự đặt bộ lọc" : "Or set the filter by hand"}
              </button>
            )}
          </div>
        </div>
        <p className="hint">
          {vi
            ? "Lọc được: lớp âm phải có, thứ tự trước/sau/chồng lên/nằm trong, độ dài tối thiểu. Không lọc được: giờ, địa điểm, độ to."
            : "Can filter: required sound classes, before/after/overlapping/during, minimum duration. Cannot filter: time of day, place, loudness."}
        </p>
        <div className="examples" aria-label={vi ? "Câu hỏi mẫu" : "Example questions"} role="group">
          {EXAMPLES[language].map((example) => (
            <button key={example} type="button" className="example" onClick={() => { editQuestion(example); void startParse(example); }}>{example}</button>
          ))}
        </div>
      </form>

      {parse.isPending && (
        <div className="parsing" role="status">
          <span className="spinner" />
          <span>{waited >= SLOW_PARSE_S
            ? (vi ? `Mô hình ngôn ngữ cục bộ đang xử lý… (đã ${Math.round(waited)} s)` : `The local language model is working… (${Math.round(waited)} s)`)
            : (vi ? "Đang đọc câu hỏi…" : "Reading the question…")}</span>
          {waited >= SLOW_PARSE_S && (
            <button type="button" className="link" onClick={() => { cancel(); setFilters({}); setSource("manual"); }}>{vi ? "Tự đặt bộ lọc" : "Set the filter myself"}</button>
          )}
        </div>
      )}
      {parseError && (
        <div className="notice is-error" role="alert">
          <p>{vi ? "Không đọc được câu hỏi — bộ phân tích đang tắt hoặc trả kết quả không hợp lệ. Câu hỏi được giữ nguyên; hãy tự đặt bộ lọc bên dưới." : "Could not read the question — the parser is off or returned an invalid result. Your question is kept; set the filter below."}</p>
          {parseError instanceof ApiError && <p className="mono-soft">{parseError.message}</p>}
          <button type="button" className="link" onClick={() => void startParse(question)}>{vi ? "Thử lại" : "Try again"}</button>
        </div>
      )}
      {notice && <p className="notice" role="status">{notice}</p>}

      {filters !== null && <FilterBuilder filters={filters} source={source} language={language} taxonomy={taxonomy} onChange={editFilters} />}

      {filters !== null && (
        <div className="run-area">
          <fieldset className="mode">
            <legend className="field-label">{vi ? "Cách xếp kết quả" : "How results are ranked"}</legend>
            <div className="segmented">
              {MODES.map((m) => (
                <label key={m.id} className="segment">
                  <input type="radio" name="mode" value={m.id} checked={mode === m.id} onChange={() => { setMode(m.id); search.reset(); }} />
                  <span>{vi ? m.vi : m.en}</span>
                </label>
              ))}
            </div>
            <p className="hint">{vi ? currentMode.helpVi : currentMode.helpEn}</p>
          </fieldset>
          <div className="run-row">
            <button type="button" className="primary run-button" disabled={!canRun} onClick={run} aria-describedby={canRun ? undefined : "run-reason"}>
              <Icon name="search" size={16} />{search.isPending ? (vi ? "Đang tìm…" : "Searching…") : vi ? "Tìm" : "Search"}
            </button>
            {!hasFilters(filters) && <span id="run-reason" className="hint">{vi ? "Cần ít nhất một điều kiện" : "Needs at least one condition"}</span>}
          </div>
        </div>
      )}

      {search.isError && (
        <div className="notice is-error" role="alert">
          <p>{search.error instanceof ApiError ? search.error.message : String(search.error)}</p>
          <button type="button" className="link" onClick={run}>{vi ? "Thử lại" : "Try again"}</button>
        </div>
      )}
      {search.data?.data && (
        <AnswerView result={search.data.data} mode={mode} modeLabel={vi ? currentMode.vi : currentMode.en} language={language} taxonomy={taxonomy} onOpen={onOpen} />
      )}
    </section>
  );
}

import { useQuery } from "@tanstack/react-query";

import { api } from "../api/client";
import type { AnswerEvidence, Filters, Language, Mode, RetrievalResult } from "../api/types";
import { buildAnswerView, type MatchCard, temporalGap } from "../lib/answerView";
import { describeFilters } from "../lib/filterEdit";
import { NEUTRAL_BAR } from "../lib/palette";
import { labelFromId, recordingTitle } from "../lib/recordingLabel";
import { formatClock, formatSeconds, percent } from "../lib/timeline";
import type { TaxonomyView } from "../lib/useTaxonomy";
import { Icon } from "./Icon";

export type OpenEvidence = (recordingId: string, seconds: number, play: boolean) => void;

type Props = {
  result: RetrievalResult;
  mode: Mode;
  modeLabel: string;
  language: Language;
  taxonomy: TaxonomyView;
  onOpen: OpenEvidence;
};

export function queriedClasses(filters: Filters): Set<string> {
  return new Set([
    ...(filters.classes_all ?? []),
    ...(filters.temporal ? [filters.temporal.a, filters.temporal.b] : []),
    ...(filters.duration ? [filters.duration.class_id] : []),
  ]);
}

function MiniTimeline({ recordingId, filters, card, taxonomy, language }: {
  recordingId: string; filters: Filters; card?: MatchCard; taxonomy: TaxonomyView; language: Language;
}) {
  const detail = useQuery({ queryKey: ["recording", recordingId], queryFn: () => api.recording(recordingId) });
  if (!detail.data) return <div className="mini-timeline is-loading" aria-hidden="true" />;
  const duration = detail.data.recording.duration_s;
  const wanted = queriedClasses(filters);
  const cited = new Set(card?.evidence.map((e) => e.event_id) ?? []);
  const gap = card ? temporalGap(card, filters) : null;
  const events = [...detail.data.events].sort((a, b) => Number(wanted.has(a.class_id)) - Number(wanted.has(b.class_id)));
  return (
    <div className="mini-timeline" aria-hidden="true">
      {events.map((e) => (
        <span key={e.event_id} className={`mini-bar ${wanted.has(e.class_id) ? "is-queried" : ""} ${cited.has(e.event_id) ? "is-cited" : ""}`}
          style={{ left: `${percent(e.onset_s, duration)}%`, width: `max(3px, ${percent(e.offset_s - e.onset_s, duration)}%)`,
            background: wanted.has(e.class_id) ? taxonomy.color(e.class_id) : NEUTRAL_BAR }} />
      ))}
      {gap && gap.gap > 0 && (
        <span className="mini-gap" style={{ left: `${percent(gap.from.offset_s, duration)}%`, width: `${percent(gap.gap, duration)}%` }}>
          <span className="mini-gap-label mono">+{formatSeconds(gap.gap, language)} s</span>
        </span>
      )}
    </div>
  );
}

function EvidenceChip({ item, taxonomy, language, onOpen, recordingLabel }: {
  item: AnswerEvidence; taxonomy: TaxonomyView; language: Language; onOpen: OpenEvidence; recordingLabel: string;
}) {
  const name = taxonomy.name(item.class_id, language);
  const span = `${formatSeconds(item.onset_s, language)}–${formatSeconds(item.offset_s, language)} s`;
  // Visible text stays inside the accessible name (WCAG 2.5.3): hidden words only add context.
  return (
    <button type="button" className="evidence-chip" onClick={() => onOpen(item.recording_id, item.onset_s, true)}>
      <Icon name="play" size={12} />
      <span className="visually-hidden">{language === "vi" ? "Phát " : "Play "}</span>
      <span className="dot" style={{ background: taxonomy.color(item.class_id) }} aria-hidden="true" />
      <span>{name}</span>
      <span className="mono">{span}</span>
      <span className="visually-hidden">{language === "vi" ? ` trong ${recordingLabel}` : ` in ${recordingLabel}`}</span>
    </button>
  );
}

function ResultCard({ card, filters, taxonomy, language, onOpen }: {
  card: MatchCard; filters: Filters; taxonomy: TaxonomyView; language: Language; onOpen: OpenEvidence;
}) {
  const vi = language === "vi";
  const detail = useQuery({ queryKey: ["recording", card.recordingId], queryFn: () => api.recording(card.recordingId) });
  const label = detail.data ? recordingTitle(detail.data.recording, language) : labelFromId(card.recordingId, language);
  return (
    <li className="result-card">
      <div className="result-head">
        <span className="match-badge">{vi ? "Khớp bộ lọc" : "Matches filter"}</span>
        <button type="button" className="result-title" onClick={() => onOpen(card.recordingId, card.evidence[0]?.onset_s ?? 0, false)}>
          {label}
        </button>
        {detail.data && <span className="result-meta mono">{formatClock(detail.data.recording.duration_s)}</span>}
      </div>
      <MiniTimeline recordingId={card.recordingId} filters={filters} card={card} taxonomy={taxonomy} language={language} />
      {card.evidence.length > 0 ? (
        <div className="evidence-chips">
          {card.evidence.map((item) => (
            <EvidenceChip key={`${item.event_id}-${item.onset_s}`} item={item} taxonomy={taxonomy} language={language} onOpen={onOpen} recordingLabel={label} />
          ))}
        </div>
      ) : (
        <p className="hint">{vi ? "Thỏa bộ lọc; câu trả lời chỉ trích dẫn ba bản ghi đầu." : "Satisfies the filter; the answer cites the first three recordings only."}</p>
      )}
    </li>
  );
}

function NearRow({ recordingId, filters, taxonomy, language, onOpen }: {
  recordingId: string; filters: Filters; taxonomy: TaxonomyView; language: Language; onOpen: OpenEvidence;
}) {
  const detail = useQuery({ queryKey: ["recording", recordingId], queryFn: () => api.recording(recordingId) });
  const label = detail.data ? recordingTitle(detail.data.recording, language) : labelFromId(recordingId, language);
  return (
    <li className="near-row">
      <button type="button" className="near-title" onClick={() => onOpen(recordingId, 0, false)}>{label}</button>
      <span className="near-badge">{language === "vi" ? "gần khớp, không thỏa bộ lọc" : "near match, does not satisfy the filter"}</span>
      <MiniTimeline recordingId={recordingId} filters={filters} taxonomy={taxonomy} language={language} />
    </li>
  );
}

export function AnswerView({ result, mode, modeLabel, language, taxonomy, onOpen }: Props) {
  const vi = language === "vi";
  const view = buildAnswerView(result);
  const filters = result.filters_applied.hard_filters;
  const n = view.matches.length;
  const m = view.near.length;
  const summary = n === 0
    ? vi ? "Không có bản ghi nào thỏa bộ lọc." : "No recording satisfies the filter."
    : vi ? `${n} bản ghi thỏa bộ lọc` : `${n} recording${n === 1 ? "" : "s"} satisfy the filter`;
  return (
    <div className="answer" data-capture="answer">
      <p className="answer-summary" role="status">
        <strong>{summary}</strong>
        {m > 0 && <span>{vi ? ` · ${m} bản ghi gần nghĩa được liệt kê riêng` : ` · ${m} near matches listed separately`}</span>}
      </p>
      <p className="answer-note">
        <Icon name="info" size={15} />
        <span>
          {vi
            ? `Câu trả lời được ghép tự động từ sự kiện đã phát hiện, không do mô hình ngôn ngữ viết. Bộ lọc: ${describeFilters(filters, (id) => taxonomy.name(id, language), language)}. Chế độ: ${modeLabel}.`
            : `The answer is assembled from detected events, not written by a language model. Filter: ${describeFilters(filters, (id) => taxonomy.name(id, language), language)}. Mode: ${modeLabel}.`}
        </span>
      </p>
      {n > 0 && (
        <ol className="result-list" data-mode={mode}>
          {view.matches.map((card) => <ResultCard key={card.recordingId} card={card} filters={filters} taxonomy={taxonomy} language={language} onOpen={onOpen} />)}
        </ol>
      )}
      {m > 0 && (
        <details className="near-block" open={n === 0}>
          <summary>{vi ? `Gần nghĩa nhưng không thỏa bộ lọc (${m}) — không được tính là câu trả lời` : `Near matches that do not satisfy the filter (${m}) — not part of the answer`}</summary>
          <ul className="near-list">
            {view.near.map((id) => <NearRow key={id} recordingId={id} filters={filters} taxonomy={taxonomy} language={language} onOpen={onOpen} />)}
          </ul>
        </details>
      )}
      <details className="raw-answer">
        <summary>{vi ? "Xem văn bản câu trả lời gốc" : "Show the original answer text"}</summary>
        <p className="mono-soft">{result.answer}</p>
      </details>
    </div>
  );
}

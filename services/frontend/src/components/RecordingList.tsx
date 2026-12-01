import { keepPreviousData, useQuery } from "@tanstack/react-query";
import { useState } from "react";

import { api } from "../api/client";
import type { Corpus, Language, Recording, RecordingSummary } from "../api/types";
import { formatStamp, isUpload, recordingTitle, shortTag } from "../lib/recordingLabel";
import { formatClock } from "../lib/timeline";
import type { TaxonomyView } from "../lib/useTaxonomy";

const CORPORA: { id: Corpus; vi: string; en: string }[] = [
  { id: "upload", vi: "Bản tải lên", en: "Uploads" },
  { id: "validation", vi: "Tập phát triển", en: "Development set" },
];
const PAGE = 12;

type Props = {
  corpus: Corpus;
  selected: string | null;
  language: Language;
  taxonomy: TaxonomyView | undefined;
  onCorpus: (corpus: Corpus) => void;
  onSelect: (id: string) => void;
};

function FamilyDots({ classIds, taxonomy }: { classIds: string[]; taxonomy: TaxonomyView | undefined }) {
  if (!taxonomy) return null;
  const families = [...new Set(classIds.map(taxonomy.family))];
  const order = taxonomy.families.map((f) => f.family_id);
  families.sort((a, b) => order.indexOf(a) - order.indexOf(b));
  return (
    <span className="family-dots" aria-hidden="true">
      {families.map((f) => (
        <span key={f} className="dot" style={{ background: taxonomy.familyColor(f) }} />
      ))}
    </span>
  );
}

function Row({ recording, summary, active, language, taxonomy, onSelect }: {
  recording: Recording;
  summary: RecordingSummary | undefined;
  active: boolean;
  language: Language;
  taxonomy: TaxonomyView | undefined;
  onSelect: (id: string) => void;
}) {
  const vi = language === "vi";
  const count = summary?.event_count;
  const upload = isUpload(recording.recording_id);
  const meta = [
    upload ? shortTag(recording.recording_id) : null,
    formatClock(recording.duration_s),
    count === undefined ? null : vi ? `${count} sự kiện` : `${count} event${count === 1 ? "" : "s"}`,
  ].filter(Boolean).join(" · ");
  return (
    <li>
      <button type="button" className="rec-row" aria-current={active ? "true" : undefined} onClick={() => onSelect(recording.recording_id)}>
        <span className="rec-title">{upload ? formatStamp(recording.ingested_at) || recordingTitle(recording, language) : recordingTitle(recording, language)}</span>
        <span className="rec-meta">{meta}</span>
        <FamilyDots classIds={summary?.class_ids ?? []} taxonomy={taxonomy} />
      </button>
    </li>
  );
}

export function RecordingList({ corpus, selected, language, taxonomy, onCorpus, onSelect }: Props) {
  const [classId, setClassId] = useState<string | null>(null);
  const [page, setPage] = useState(1);
  const list = useQuery({
    queryKey: ["recordings", corpus, classId, page],
    queryFn: () => api.recordings(corpus, classId, page, PAGE),
    placeholderData: keepPreviousData,
  });
  const total = Number(list.data?.meta.total ?? 0);
  const summaries = (list.data?.meta.summaries ?? {}) as Record<string, RecordingSummary>;
  const pages = Math.max(1, Math.ceil(total / PAGE));
  const vi = language === "vi";
  return (
    <section className="library" aria-labelledby="library-title">
      <div className="section-head">
        <h2 id="library-title">{vi ? "Bản ghi" : "Recordings"}</h2>
        <span className="count" aria-label={vi ? `${total} bản ghi` : `${total} recordings`}>{total}</span>
      </div>
      <div className="segmented" role="radiogroup" aria-label={vi ? "Nguồn bản ghi" : "Recording source"}>
        {CORPORA.map((c) => (
          <label key={c.id} className="segment">
            <input
              type="radio"
              name="corpus"
              value={c.id}
              checked={corpus === c.id}
              onChange={() => {
                setPage(1);
                onCorpus(c.id);
              }}
            />
            <span>{vi ? c.vi : c.en}</span>
          </label>
        ))}
      </div>
      <label className="field">
        <span className="field-label">{vi ? "Lọc theo lớp âm" : "Filter by sound class"}</span>
        <select
          value={classId ?? ""}
          onChange={(e) => {
            setPage(1);
            setClassId(e.target.value || null);
          }}
        >
          <option value="">{vi ? "Mọi lớp" : "Any class"}</option>
          {taxonomy?.classes.map((c) => (
            <option key={c.class_id} value={c.class_id}>{vi ? c.label_vi : c.label_en}</option>
          ))}
        </select>
      </label>
      {list.isError && <p className="notice is-error" role="alert">{String(list.error)}</p>}
      <ol className="rec-list" data-capture="recordings" aria-busy={list.isFetching}>
        {list.data?.data.map((r) => (
          <Row key={r.recording_id} recording={r} summary={summaries[r.recording_id]} active={selected === r.recording_id}
            language={language} taxonomy={taxonomy} onSelect={onSelect} />
        ))}
        {list.data && list.data.data.length === 0 && <li className="empty-row">{vi ? "Chưa có bản ghi nào." : "No recordings yet."}</li>}
      </ol>
      {pages > 1 && (
        <nav className="pager" aria-label={vi ? "Trang danh sách" : "List pages"}>
          <button type="button" className="ghost" disabled={page <= 1} onClick={() => setPage(page - 1)} aria-label={vi ? "Trang trước" : "Previous page"}>←</button>
          <span>{page} / {pages}</span>
          <button type="button" className="ghost" disabled={page >= pages} onClick={() => setPage(page + 1)} aria-label={vi ? "Trang sau" : "Next page"}>→</button>
        </nav>
      )}
    </section>
  );
}

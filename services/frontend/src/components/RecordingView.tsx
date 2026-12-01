import { useQuery } from "@tanstack/react-query";
import { type KeyboardEvent, useEffect, useRef, useState } from "react";

import { api } from "../api/client";
import type { Caption, Language, RecordingDetail, SedEvent } from "../api/types";
import type { CaptionLine } from "../lib/captionLines";
import { isUpload, recordingSource, recordingTitle, shortTag } from "../lib/recordingLabel";
import { adjacentEvent, formatClock } from "../lib/timeline";
import { usePlayback } from "../lib/usePlayback";
import type { TaxonomyView } from "../lib/useTaxonomy";
import { useWaveform } from "../lib/waveform";
import { CaptionView } from "./CaptionView";
import { EventTable } from "./EventTable";
import { PlayerBar } from "./PlayerBar";
import { Timeline } from "./Timeline";

export interface SeekRequest {
  recordingId: string;
  seconds: number;
  play: boolean;
  nonce: number;
}

type Props = { recordingId: string; seekRequest: SeekRequest | null; language: Language; taxonomy: TaxonomyView };

/** Hover/focus link between timeline, caption and table. The grouped captioner cites one event
 *  per class but its sentence covers every event of that class, so it links by class. */
type Active = { eventId: number; classId: string } | null;

function isGrouped(caption: Caption | undefined): boolean {
  return caption?.captioner_version.startsWith("caption-grouped") ?? false;
}

export function RecordingView({ recordingId, seekRequest, language, taxonomy }: Props) {
  const detail = useQuery({ queryKey: ["recording", recordingId], queryFn: () => api.recording(recordingId) });
  const waveform = useWaveform(api.audioUrl(recordingId));
  const playback = usePlayback();
  const [active, setActive] = useState<Active>(null);
  const applied = useRef<number | null>(null);
  const { ready, seek } = playback;

  useEffect(() => {
    if (!ready || !seekRequest || seekRequest.recordingId !== recordingId || applied.current === seekRequest.nonce) return;
    applied.current = seekRequest.nonce;
    seek(seekRequest.seconds, { play: seekRequest.play });
  }, [ready, seekRequest, recordingId, seek]);

  const vi = language === "vi";
  if (detail.isPending) return <section className="stage is-loading" aria-busy="true" aria-label={vi ? "Đang tải bản ghi" : "Loading recording"} />;
  if (detail.isError) return <section className="stage"><p className="notice is-error" role="alert">{String(detail.error)}</p></section>;
  return <Stage detail={detail.data} playback={playback} peaks={waveform.data} active={active} setActive={setActive} language={language} taxonomy={taxonomy} />;
}

function Stage({ detail, playback, peaks, active, setActive, language, taxonomy }: {
  detail: RecordingDetail; playback: ReturnType<typeof usePlayback>; peaks: number[] | undefined; active: Active;
  setActive: (a: Active) => void; language: Language; taxonomy: TaxonomyView;
}) {
  const { recording, events, captions, model_versions, taxonomy_versions } = detail;
  const vi = language === "vi";
  const caption = captions.find((c) => c.language === language) ?? captions[0];
  const grouped = isGrouped(caption);
  const byId = new Map(events.map((e) => [e.event_id, e]));
  const isActive = (e: SedEvent) => active !== null && (grouped ? e.class_id === active.classId : e.event_id === active.eventId);
  const lineEvents = (line: CaptionLine) => line.eventIds.flatMap((id) => (byId.has(id) ? [byId.get(id)!] : []));
  const hover = (e: SedEvent | null) => setActive(e ? { eventId: e.event_id, classId: e.class_id } : null);
  const playEvent = (e: SedEvent) => playback.seek(e.onset_s, { play: true, until: e.offset_s });
  const step = (direction: 1 | -1) => {
    const target = adjacentEvent(events, playback.time, direction);
    if (target) playback.seek(target.onset_s, { play: playback.playing });
  };
  const onKeyDown = (e: KeyboardEvent) => {
    if (!e.altKey || (e.key !== "ArrowLeft" && e.key !== "ArrowRight")) return;
    e.preventDefault();
    step(e.key === "ArrowRight" ? 1 : -1);
  };
  const classCount = new Set(events.map((e) => e.class_id)).size;
  return (
    <section className="stage" aria-labelledby="stage-title" onKeyDown={onKeyDown} data-capture="stage">
      <header className="stage-head">
        <div className="stage-title">
          <p className="eyebrow">{recordingSource(recording, language)}</p>
          <h1 id="stage-title">
            {recordingTitle(recording, language)}
            {isUpload(recording.recording_id) && <span className="id-tag mono" title={recording.recording_id}>{shortTag(recording.recording_id)}</span>}
          </h1>
        </div>
        <dl className="facts">
          <div><dt>{vi ? "Thời lượng" : "Duration"}</dt><dd className="mono">{formatClock(recording.duration_s)}</dd></div>
          <div><dt>{vi ? "Sự kiện" : "Events"}</dt><dd className="mono">{events.length}</dd></div>
          <div><dt>{vi ? "Lớp âm" : "Classes"}</dt><dd className="mono">{classCount}</dd></div>
        </dl>
      </header>
      <PlayerBar playback={playback} duration={recording.duration_s} language={language} onStep={step}
        canStep={{ previous: adjacentEvent(events, playback.time, -1) !== null, next: adjacentEvent(events, playback.time, 1) !== null }} />
      <audio ref={playback.ref} preload="metadata" src={api.audioUrl(recording.recording_id)} />
      <Timeline events={events} duration={recording.duration_s} currentTime={playback.time} peaks={peaks} language={language}
        taxonomy={taxonomy} isActive={isActive} onHover={hover} onPlayEvent={playEvent} onSeek={(s) => playback.seek(s)} />
      <div className="stage-body">
        <section aria-labelledby="caption-title" className="block">
          <h2 id="caption-title" className="block-title"><span className="block-no mono">01</span>{vi ? "Mô tả có bằng chứng" : "Grounded caption"}</h2>
          <CaptionView caption={caption} language={language}
            isLineActive={(line) => lineEvents(line).some(isActive)}
            onHoverLine={(line) => { const first = line ? lineEvents(line)[0] : undefined; hover(first ?? null); }}
            onPlayLine={(line) => { const first = lineEvents(line)[0]; if (first) playEvent(first); }} />
        </section>
        <section aria-labelledby="events-title" className="block">
          <h2 id="events-title" className="block-title"><span className="block-no mono">02</span>{vi ? `Danh sách sự kiện (${events.length})` : `Detected events (${events.length})`}</h2>
          <EventTable events={events} language={language} taxonomy={taxonomy} isActive={isActive} onHover={hover} onPlay={playEvent} />
        </section>
      </div>
      <details className="provenance">
        <summary>{vi ? "Chi tiết kỹ thuật của bản ghi" : "Recording technical details"}</summary>
        <dl>
          <div><dt>recording_id</dt><dd className="mono">{recording.recording_id}</dd></div>
          <div><dt>model_version</dt><dd className="mono">{model_versions.join(", ") || "—"}</dd></div>
          <div><dt>taxonomy_version</dt><dd className="mono">{taxonomy_versions.join(", ") || "—"}</dd></div>
          {caption && <div><dt>captioner</dt><dd className="mono">{caption.captioner_version} · {caption.grounding_mode}</dd></div>}
        </dl>
      </details>
    </section>
  );
}

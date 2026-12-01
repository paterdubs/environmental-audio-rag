import type { CSSProperties, MouseEvent } from "react";

import type { Language, SedEvent } from "../api/types";
import { buildLanes, formatScore, formatSeconds, formatTick, groupLanes, niceTicks, percent } from "../lib/timeline";
import type { TaxonomyView } from "../lib/useTaxonomy";
import { Waveform } from "./Waveform";

type Props = {
  events: SedEvent[];
  duration: number;
  currentTime: number;
  peaks: number[] | undefined;
  language: Language;
  taxonomy: TaxonomyView;
  isActive: (event: SedEvent) => boolean;
  onHover: (event: SedEvent | null) => void;
  onPlayEvent: (event: SedEvent) => void;
  onSeek: (seconds: number) => void;
};

/** Seek to the clicked x position (click alternative to dragging; WCAG 2.5.7). */
function seekFromClick(event: MouseEvent<HTMLElement>, duration: number, onSeek: (s: number) => void) {
  const box = event.currentTarget.getBoundingClientRect();
  if (box.width <= 0) return;
  onSeek(((event.clientX - box.left) / box.width) * duration);
}

function Bar({ event, duration, label, color, active, language, onHover, onPlay }: {
  event: SedEvent; duration: number; label: string; color: string; active: boolean; language: Language;
  onHover: (e: SedEvent | null) => void; onPlay: (e: SedEvent) => void;
}) {
  const span = `${formatSeconds(event.onset_s, language)}–${formatSeconds(event.offset_s, language)} s`;
  const score = `${language === "vi" ? "điểm" : "score"} ${formatScore(event.score, language)}`;
  const style = { left: `${percent(event.onset_s, duration)}%`, width: `max(6px, ${percent(event.offset_s - event.onset_s, duration)}%)`, "--bar": color } as CSSProperties;
  return (
    <button
      type="button"
      className={`bar ${active ? "is-active" : ""}`}
      style={style}
      title={`${label} · ${span} · ${score}`}
      aria-label={`${language === "vi" ? "Phát" : "Play"} ${label}, ${span}`}
      onMouseEnter={() => onHover(event)}
      onMouseLeave={() => onHover(null)}
      onFocus={() => onHover(event)}
      onBlur={() => onHover(null)}
      onClick={(e) => {
        e.stopPropagation();
        onPlay(event);
      }}
    />
  );
}

export function Timeline({ events, duration, currentTime, peaks, language, taxonomy, isActive, onHover, onPlayEvent, onSeek }: Props) {
  const vi = language === "vi";
  const groups = groupLanes(buildLanes(events, taxonomy.order), taxonomy.family, taxonomy.families.map((f) => f.family_id));
  const ticks = niceTicks(duration);
  const progress = duration > 0 ? currentTime / duration : 0;
  return (
    <div className="timeline" data-capture="timeline">
      <div className="tl-grid" role="group" aria-label={vi ? "Dòng thời gian sự kiện" : "Event timeline"}>
        <div className="tl-corner" aria-hidden="true" />
        <div className="tl-wave" onClick={(e) => seekFromClick(e, duration, onSeek)} aria-hidden="true">
          {peaks && peaks.length > 0 ? <Waveform peaks={peaks} progress={progress} /> : <div className="tl-wave-empty" />}
        </div>
        <div className="tl-corner" aria-hidden="true" />
        <div className="tl-ruler" onClick={(e) => seekFromClick(e, duration, onSeek)} aria-hidden="true">
          {ticks.map((t) => (
            <span key={t} style={{ left: `${percent(t, duration)}%` }}>{formatTick(t, duration)}</span>
          ))}
        </div>
        {groups.map((group) => (
          <FamilyRows key={group.familyId} group={group} duration={duration} language={language} taxonomy={taxonomy}
            isActive={isActive} onHover={onHover} onPlayEvent={onPlayEvent} onSeek={onSeek} />
        ))}
        <div className="tl-overlay" aria-hidden="true">
          {ticks.map((t) => <span key={t} className="tl-gridline" style={{ left: `${percent(t, duration)}%` }} />)}
          <span className="tl-playhead" style={{ left: `${percent(currentTime, duration)}%` }} />
        </div>
      </div>
      {groups.length === 0 && (
        <p className="notice" role="status">{vi ? "Hệ thống không phát hiện sự kiện nào vượt ngưỡng trong bản ghi này." : "No event above threshold was detected in this recording."}</p>
      )}
    </div>
  );
}

function FamilyRows({ group, duration, language, taxonomy, isActive, onHover, onPlayEvent, onSeek }: {
  group: ReturnType<typeof groupLanes>[number]; duration: number; language: Language; taxonomy: TaxonomyView;
  isActive: (e: SedEvent) => boolean; onHover: (e: SedEvent | null) => void; onPlayEvent: (e: SedEvent) => void; onSeek: (s: number) => void;
}) {
  return (
    <>
      <div className="tl-family">
        <span className="dot" style={{ background: taxonomy.familyColor(group.familyId) }} aria-hidden="true" />
        {taxonomy.familyName(group.familyId, language)}
      </div>
      <div className="tl-family-rule" aria-hidden="true" />
      {group.lanes.map((lane) => {
        const label = taxonomy.name(lane.classId, language);
        const color = taxonomy.color(lane.classId);
        return (
          <div className="tl-lane" key={lane.classId} style={{ display: "contents" }}>
            <div className="tl-label" title={label}>
              <span className="swatch" style={{ background: color }} aria-hidden="true" />
              <span className="tl-label-text">{label}</span>
            </div>
            <div className="tl-track" onClick={(e) => seekFromClick(e, duration, onSeek)}>
              {lane.events.map((event) => (
                <Bar key={event.event_id} event={event} duration={duration} label={label} color={color}
                  active={isActive(event)} language={language} onHover={onHover} onPlay={onPlayEvent} />
              ))}
            </div>
          </div>
        );
      })}
    </>
  );
}

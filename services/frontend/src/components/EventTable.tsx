import type { Language, SedEvent } from "../api/types";
import { formatScore, formatSeconds } from "../lib/timeline";
import type { TaxonomyView } from "../lib/useTaxonomy";
import { Icon } from "./Icon";

type Props = {
  events: SedEvent[];
  language: Language;
  taxonomy: TaxonomyView;
  isActive: (event: SedEvent) => boolean;
  onHover: (event: SedEvent | null) => void;
  onPlay: (event: SedEvent) => void;
};

/** Text equivalent of the timeline (and the larger target for its thin bars, WCAG 2.5.8). */
export function EventTable({ events, language, taxonomy, isActive, onHover, onPlay }: Props) {
  const vi = language === "vi";
  const sorted = [...events].sort((a, b) => a.onset_s - b.onset_s || a.event_id - b.event_id);
  if (sorted.length === 0) return null;
  const s = (value: number) => formatSeconds(value, language);
  return (
    <div className="table-wrap" data-capture="events">
      <table className="event-table">
        <caption className="visually-hidden">{vi ? "Danh sách sự kiện đã phát hiện" : "Detected events"}</caption>
        <thead>
          <tr>
            <th scope="col">{vi ? "Lớp âm" : "Sound class"}</th>
            <th scope="col" className="num">{vi ? "Bắt đầu (s)" : "Start (s)"}</th>
            <th scope="col" className="num">{vi ? "Kết thúc (s)" : "End (s)"}</th>
            <th scope="col" className="num col-length">{vi ? "Dài (s)" : "Length (s)"}</th>
            <th scope="col" className="num">{vi ? "Điểm" : "Score"}</th>
            <th scope="col"><span className="visually-hidden">{vi ? "Phát" : "Play"}</span></th>
          </tr>
        </thead>
        <tbody>
          {sorted.map((event) => {
            const name = taxonomy.name(event.class_id, language);
            return (
              <tr key={event.event_id} className={isActive(event) ? "is-active" : ""} onMouseEnter={() => onHover(event)} onMouseLeave={() => onHover(null)}>
                <th scope="row">
                  <span className="swatch" style={{ background: taxonomy.color(event.class_id) }} aria-hidden="true" />
                  {name}
                </th>
                <td className="num mono">{s(event.onset_s)}</td>
                <td className="num mono">{s(event.offset_s)}</td>
                <td className="num mono col-length">{s(event.offset_s - event.onset_s)}</td>
                <td className="num mono">{formatScore(event.score, language)}</td>
                <td>
                  <button type="button" className="ghost icon-button small" onClick={() => onPlay(event)}
                    onFocus={() => onHover(event)} onBlur={() => onHover(null)}
                    aria-label={`${vi ? "Phát" : "Play"} ${name} ${s(event.onset_s)}–${s(event.offset_s)} s`}>
                    <Icon name="play" size={14} />
                  </button>
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}

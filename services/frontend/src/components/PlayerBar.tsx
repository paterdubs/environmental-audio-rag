import type { Language } from "../api/types";
import { formatClock, spokenTime } from "../lib/timeline";
import type { Playback } from "../lib/usePlayback";
import { Icon } from "./Icon";

type Props = {
  playback: Playback;
  duration: number;
  language: Language;
  canStep: { previous: boolean; next: boolean };
  onStep: (direction: 1 | -1) => void;
};

/** Native range input as the seek slider: arrow keys, Page Up/Down and spoken values for free. */
export function PlayerBar({ playback, duration, language, canStep, onStep }: Props) {
  const vi = language === "vi";
  const total = duration || playback.duration;
  return (
    <div className="player" data-capture="player">
      <button
        type="button"
        className="play-button"
        onClick={playback.toggle}
        aria-label={playback.playing ? (vi ? "Tạm dừng" : "Pause") : vi ? "Phát" : "Play"}
      >
        <Icon name={playback.playing ? "pause" : "play"} size={20} />
      </button>
      <button type="button" className="ghost icon-button" disabled={!canStep.previous} onClick={() => onStep(-1)}
        aria-label={vi ? "Sự kiện trước (Alt + ←)" : "Previous event (Alt + ←)"} title={vi ? "Sự kiện trước · Alt + ←" : "Previous event · Alt + ←"}>
        <Icon name="prev" size={16} />
      </button>
      <button type="button" className="ghost icon-button" disabled={!canStep.next} onClick={() => onStep(1)}
        aria-label={vi ? "Sự kiện sau (Alt + →)" : "Next event (Alt + →)"} title={vi ? "Sự kiện sau · Alt + →" : "Next event · Alt + →"}>
        <Icon name="next" size={16} />
      </button>
      <span className="time mono" aria-hidden="true">
        {formatClock(playback.time)} <span className="time-total">/ {formatClock(total)}</span>
      </span>
      <input
        type="range"
        className="seek"
        min={0}
        max={Math.max(total, 0.1)}
        step={0.1}
        value={Math.min(playback.time, total || 0)}
        onChange={(e) => playback.seek(Number(e.target.value))}
        aria-label={vi ? "Vị trí phát" : "Playback position"}
        aria-valuetext={`${spokenTime(playback.time, language)} / ${spokenTime(total, language)}`}
      />
    </div>
  );
}

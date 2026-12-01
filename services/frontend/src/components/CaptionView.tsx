import type { Caption, Language } from "../api/types";
import { captionLines, type CaptionLine } from "../lib/captionLines";

type Props = {
  caption: Caption | undefined;
  language: Language;
  isLineActive: (line: CaptionLine) => boolean;
  onHoverLine: (line: CaptionLine | null) => void;
  onPlayLine: (line: CaptionLine) => void;
};

function LineText({ line }: { line: CaptionLine }) {
  return (
    <>
      {line.segments.map((segment, index) =>
        segment.eventId === null ? <span key={index}>{segment.text}</span> : <mark key={index}>{segment.text}</mark>,
      )}
    </>
  );
}

/** The caption, verbatim, one sentence per line; a grounded line plays the event it cites. */
export function CaptionView({ caption, language, isLineActive, onHoverLine, onPlayLine }: Props) {
  const vi = language === "vi";
  if (!caption) return <p className="notice">{vi ? "Chưa có mô tả cho bản ghi này." : "No caption for this recording yet."}</p>;
  const lines = captionLines(caption.text, caption.evidence);
  const grounded = caption.evidence.length > 0;
  return (
    <figure className="caption" data-capture="caption">
      <ol className="caption-lines" lang={caption.language}>
        {lines.map((line, index) => {
          const className = `caption-line ${line.hedged ? "is-hedged" : ""} ${isLineActive(line) ? "is-active" : ""}`;
          return (
            <li key={index}>
              {line.eventIds.length > 0 ? (
                <button type="button" className={className} onMouseEnter={() => onHoverLine(line)} onMouseLeave={() => onHoverLine(null)}
                  onFocus={() => onHoverLine(line)} onBlur={() => onHoverLine(null)} onClick={() => onPlayLine(line)}>
                  <LineText line={line} />
                </button>
              ) : (
                <p className={className}><LineText line={line} /></p>
              )}
            </li>
          );
        })}
      </ol>
      <figcaption>
        {grounded
          ? vi
            ? `${caption.evidence.length} trích dẫn tới sự kiện · bấm một dòng để nghe đúng đoạn đó`
            : `${caption.evidence.length} links to events · press a line to hear that passage`
          : vi
            ? "Không có sự kiện để mô tả"
            : "No event to describe"}
      </figcaption>
    </figure>
  );
}

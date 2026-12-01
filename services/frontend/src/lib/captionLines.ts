// Caption → one line per sentence. The grouped captioner writes one sentence per class, so this
// shows "one class per line" without touching the caption text (it is rendered verbatim).

import type { Evidence } from "../api/types";
import { captionSegments, type Segment } from "./timeline";

export interface CaptionLine {
  segments: Segment[];
  /** Evidence events mentioned on this line, in text order. */
  eventIds: number[];
  /** Line written by the hedging captioner ("Có thể có (độ tin cậy thấp)" / "Possible …"). */
  hedged: boolean;
}

const HEDGE_PREFIXES = ["Có thể có", "Possible"];

/** Sentence ends: after . ! ? followed by whitespace — "0.5 seconds" keeps its decimal point. */
function boundaries(text: string, spans: [number, number][]): number[] {
  const cuts: number[] = [];
  for (let i = 1; i < text.length; i += 1) {
    if (!".!?".includes(text[i - 1]) || !/\s/.test(text[i])) continue;
    if (spans.some(([start, end]) => i > start && i < end)) continue; // never split a mention
    cuts.push(i);
  }
  return cuts;
}

function sliceSegments(segments: Segment[], from: number, to: number): Segment[] {
  const out: Segment[] = [];
  let offset = 0;
  for (const segment of segments) {
    const start = Math.max(from, offset);
    const end = Math.min(to, offset + segment.text.length);
    if (start < end) out.push({ text: segment.text.slice(start - offset, end - offset), eventId: segment.eventId });
    offset += segment.text.length;
  }
  return out;
}

export function captionLines(text: string, evidence: Evidence[]): CaptionLine[] {
  const segments = captionSegments(text, evidence);
  const cuts = [0, ...boundaries(text, evidence.map((e) => e.mention_span)), text.length];
  const lines: CaptionLine[] = [];
  for (let i = 0; i + 1 < cuts.length; i += 1) {
    const part = sliceSegments(segments, cuts[i], cuts[i + 1]);
    const trimmed = trimLine(part);
    if (trimmed.length === 0) continue;
    const plain = trimmed.map((s) => s.text).join("");
    lines.push({
      segments: trimmed,
      eventIds: trimmed.flatMap((s) => (s.eventId === null ? [] : [s.eventId])),
      hedged: HEDGE_PREFIXES.some((prefix) => plain.startsWith(prefix)),
    });
  }
  return lines;
}

function trimLine(segments: Segment[]): Segment[] {
  const copy = segments.map((s) => ({ ...s }));
  while (copy.length && copy[0].eventId === null && copy[0].text.trim() === "") copy.shift();
  if (copy.length && copy[0].eventId === null) copy[0] = { ...copy[0], text: copy[0].text.trimStart() };
  const last = copy.length - 1;
  if (last >= 0 && copy[last].eventId === null) copy[last] = { ...copy[last], text: copy[last].text.trimEnd() };
  return copy.filter((s) => s.text.length > 0);
}

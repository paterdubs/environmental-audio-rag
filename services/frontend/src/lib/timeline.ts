// Pure helpers for the timeline and caption views — no React, unit-tested.

import type { Evidence, Language, SedEvent } from "../api/types";

export interface Lane {
  classId: string;
  events: SedEvent[];
}

/** One lane per class that actually occurs, in taxonomy order (never a hard-coded list). */
export function buildLanes(events: SedEvent[], classOrder: string[]): Lane[] {
  const byClass = new Map<string, SedEvent[]>();
  for (const event of events) {
    const list = byClass.get(event.class_id) ?? [];
    list.push(event);
    byClass.set(event.class_id, list);
  }
  const order = new Map(classOrder.map((id, index) => [id, index]));
  return [...byClass.entries()]
    .sort(([a], [b]) => (order.get(a) ?? Infinity) - (order.get(b) ?? Infinity) || a.localeCompare(b))
    .map(([classId, list]) => ({ classId, events: [...list].sort((x, y) => x.onset_s - y.onset_s) }));
}

export interface LaneGroup {
  familyId: string;
  lanes: Lane[];
}

/** Lanes grouped by display family, families in API order, lanes keep taxonomy order inside. */
export function groupLanes(lanes: Lane[], familyOf: (classId: string) => string, familyOrder: string[]): LaneGroup[] {
  const order = new Map(familyOrder.map((id, index) => [id, index]));
  const groups = new Map<string, Lane[]>();
  for (const lane of lanes) {
    const family = familyOf(lane.classId);
    groups.set(family, [...(groups.get(family) ?? []), lane]);
  }
  return [...groups.entries()]
    .sort(([a], [b]) => (order.get(a) ?? Infinity) - (order.get(b) ?? Infinity))
    .map(([familyId, members]) => ({ familyId, lanes: members }));
}

const TICK_STEPS = [1, 2, 5, 10, 15, 20, 30, 60, 120, 300, 600];

/** Round tick positions (0, 20, 40 … s) with at most `maxTicks` intervals; never the raw duration/6. */
export function niceTicks(duration: number, maxTicks = 7): number[] {
  if (!(duration > 0)) return [0];
  const step = TICK_STEPS.find((s) => duration / s <= maxTicks) ?? Math.ceil(duration / maxTicks / 60) * 60;
  return Array.from({ length: Math.floor(duration / step) + 1 }, (_, i) => i * step);
}

/** Tick label with its unit: "20 s" for short recordings, "1:20" once the recording passes a minute. */
export function formatTick(seconds: number, duration: number): string {
  return duration >= 60 ? formatClock(seconds) : `${Math.round(seconds)} s`;
}

/** The event to jump to from `time`: the next onset strictly after it, or the previous one before it. */
export function adjacentEvent(events: SedEvent[], time: number, direction: 1 | -1): SedEvent | null {
  const sorted = [...events].sort((a, b) => a.onset_s - b.onset_s || a.event_id - b.event_id);
  const epsilon = 0.05;
  if (direction === 1) return sorted.find((e) => e.onset_s > time + epsilon) ?? null;
  return [...sorted].reverse().find((e) => e.onset_s < time - epsilon) ?? null;
}

/** Spoken form for screen readers and the seek slider: "1 phút 05 giây" / "1 min 05 s". */
export function spokenTime(seconds: number, language: Language): string {
  const whole = Math.max(0, Math.round(seconds));
  const minutes = Math.floor(whole / 60);
  const rest = String(whole % 60).padStart(2, "0");
  if (language === "vi") return minutes > 0 ? `${minutes} phút ${rest} giây` : `${whole % 60} giây`;
  return minutes > 0 ? `${minutes} min ${rest} s` : `${whole % 60} s`;
}

export function percent(seconds: number, duration: number): number {
  if (duration <= 0) return 0;
  return Math.min(100, Math.max(0, (seconds / duration) * 100));
}

/** Seconds with one decimal; Vietnamese uses a decimal comma like the VI captions. */
export function formatSeconds(seconds: number, language: Language): string {
  const text = seconds.toFixed(1);
  return language === "vi" ? text.replace(".", ",") : text;
}

/** Detector score as "0,82" — a ranking score, never shown as a percentage (it is not calibrated). */
export function formatScore(score: number, language: Language): string {
  const text = score.toFixed(2);
  return language === "vi" ? text.replace(".", ",") : text;
}

export function formatClock(seconds: number): string {
  const whole = Math.max(0, Math.floor(seconds));
  const minutes = Math.floor(whole / 60);
  return `${minutes}:${String(whole % 60).padStart(2, "0")}`;
}

export interface Segment {
  text: string;
  eventId: number | null;
}

/**
 * Split a caption into plain text and mentions, each mention tied to the event it is
 * grounded in (caption_evidence.mention_span). Overlapping or out-of-range spans are
 * skipped rather than trusted.
 */
export function captionSegments(text: string, evidence: Evidence[]): Segment[] {
  const spans = [...evidence]
    .filter(({ mention_span: [start, end] }) => start >= 0 && end <= text.length && start < end)
    .sort((a, b) => a.mention_span[0] - b.mention_span[0]);
  const segments: Segment[] = [];
  let cursor = 0;
  for (const { event_id, mention_span: [start, end] } of spans) {
    if (start < cursor) continue;
    if (start > cursor) segments.push({ text: text.slice(cursor, start), eventId: null });
    segments.push({ text: text.slice(start, end), eventId: event_id });
    cursor = end;
  }
  if (cursor < text.length) segments.push({ text: text.slice(cursor), eventId: null });
  return segments;
}

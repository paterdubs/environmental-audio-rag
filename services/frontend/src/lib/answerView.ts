// Shapes the retrieval result for display. The API `answer` text is never rewritten (RQ3 reads
// it); cards are built from the structured `evidence` and `documents` fields instead.

import type { AnswerEvidence, Filters, RetrievalResult } from "../api/types";

export interface MatchCard {
  recordingId: string;
  evidence: AnswerEvidence[];
}

export interface AnswerView {
  matches: MatchCard[];
  near: string[];
}

/** Documents without a tier come from modes that only return filter hits, so they are matches. */
export function buildAnswerView(result: RetrievalResult): AnswerView {
  const evidenceBy = new Map<string, AnswerEvidence[]>();
  for (const item of result.evidence) {
    evidenceBy.set(item.recording_id, [...(evidenceBy.get(item.recording_id) ?? []), item]);
  }
  const matchIds = result.documents.filter((d) => d.tier !== "near").map((d) => d.recording_id);
  const cited = [...evidenceBy.keys()].filter((id) => !matchIds.includes(id));
  const ordered = [...new Set([...matchIds, ...cited])];
  return {
    matches: ordered.map((recordingId) => ({
      recordingId,
      evidence: [...(evidenceBy.get(recordingId) ?? [])].sort((a, b) => a.onset_s - b.onset_s),
    })),
    near: result.documents.filter((d) => d.tier === "near").map((d) => d.recording_id),
  };
}

export interface TemporalGap {
  from: AnswerEvidence;
  to: AnswerEvidence;
  /** Seconds between the end of the first event and the start of the second (negative = overlap). */
  gap: number;
}

/** For before/after filters: the pair of cited events that makes the relation visible. */
export function temporalGap(card: MatchCard, filters: Filters): TemporalGap | null {
  const rule = filters.temporal;
  if (!rule || (rule.predicate !== "before" && rule.predicate !== "after")) return null;
  const a = card.evidence.find((e) => e.class_id === rule.a);
  const b = card.evidence.find((e) => e.class_id === rule.b);
  if (!a || !b) return null;
  const [from, to] = rule.predicate === "before" ? [a, b] : [b, a];
  return { from, to, gap: to.onset_s - from.offset_s };
}

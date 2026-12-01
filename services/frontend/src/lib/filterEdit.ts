// Pure edits on the structured filter (ADR-0036/0037). Limits mirror ml/retrieval/filters.py:
// classes_all 1–5 classes, tolerance_s 0–60 (before/after only), min_s in (0, 600].

import type { Filters, Language, Temporal } from "../api/types";

export const MAX_CLASSES = 5;
export const MAX_TOLERANCE_S = 60;
export const MAX_MIN_S = 600;

export const PREDICATES: { id: Temporal["predicate"]; vi: string; en: string }[] = [
  { id: "before", vi: "xảy ra trước", en: "before" },
  { id: "after", vi: "xảy ra sau", en: "after" },
  { id: "overlaps", vi: "chồng lên", en: "overlapping" },
  { id: "within", vi: "nằm trong", en: "during" },
];

export function predicateLabel(id: Temporal["predicate"], language: Language): string {
  const entry = PREDICATES.find((p) => p.id === id);
  return entry ? entry[language] : id;
}

/** Tolerance only changes the result for before/after (ml/retrieval/temporal.py). */
export function usesTolerance(predicate: Temporal["predicate"]): boolean {
  return predicate === "before" || predicate === "after";
}

const clamp = (value: number, low: number, high: number) => Math.min(high, Math.max(low, value));

export function addClass(filters: Filters, classId: string): Filters {
  const current = filters.classes_all ?? [];
  if (current.includes(classId) || current.length >= MAX_CLASSES) return filters;
  return { ...filters, classes_all: [...current, classId] };
}

export function removeClass(filters: Filters, classId: string): Filters {
  const rest = (filters.classes_all ?? []).filter((c) => c !== classId);
  const { classes_all: _dropped, ...others } = filters;
  return rest.length ? { ...others, classes_all: rest } : others;
}

export function setTemporal(filters: Filters, patch: Partial<Temporal>, fallback: [string, string]): Filters {
  const base: Temporal = filters.temporal ?? { predicate: "before", a: fallback[0], b: fallback[1], tolerance_s: 0 };
  const next = { ...base, ...patch };
  return { ...filters, temporal: { ...next, tolerance_s: clamp(Number(next.tolerance_s) || 0, 0, MAX_TOLERANCE_S) } };
}

export function swapTemporal(filters: Filters): Filters {
  if (!filters.temporal) return filters;
  return { ...filters, temporal: { ...filters.temporal, a: filters.temporal.b, b: filters.temporal.a } };
}

export function removeTemporal(filters: Filters): Filters {
  const { temporal: _dropped, ...others } = filters;
  return others;
}

export function setDuration(filters: Filters, classId: string, minS: number): Filters {
  const value = Number.isFinite(minS) ? clamp(minS, 0.1, MAX_MIN_S) : 10;
  return { ...filters, duration: { class_id: classId, min_s: value } };
}

export function removeDuration(filters: Filters): Filters {
  const { duration: _dropped, ...others } = filters;
  return others;
}

/** The filter as one plain sentence, replacing the raw JSON the old UI printed. */
export function describeFilters(filters: Filters, name: (id: string) => string, language: Language): string {
  const vi = language === "vi";
  const parts: string[] = [];
  if (filters.classes_all?.length) {
    const list = filters.classes_all.map(name).join(vi ? ", " : ", ");
    parts.push(vi ? `có ${list}` : `contains ${list}`);
  }
  if (filters.temporal) {
    const t = filters.temporal;
    const slack = usesTolerance(t.predicate) && t.tolerance_s > 0 ? (vi ? ` (lệch tối đa ${t.tolerance_s} s)` : ` (up to ${t.tolerance_s} s slack)`) : "";
    parts.push(`${name(t.a)} ${predicateLabel(t.predicate, language)} ${name(t.b)}${slack}`);
  }
  if (filters.duration) {
    const d = filters.duration;
    parts.push(vi ? `${name(d.class_id)} kéo dài hơn ${d.min_s} s` : `${name(d.class_id)} longer than ${d.min_s} s`);
  }
  return parts.join(vi ? "; " : "; ");
}

import { describe, expect, it } from "vitest";

import type { RetrievalResult } from "../api/types";
import { buildAnswerView, temporalGap } from "./answerView";
import { addClass, describeFilters, removeClass, removeTemporal, setDuration, setTemporal, swapTemporal } from "./filterEdit";

const ev = (recording_id: string, class_id: string, onset_s: number, offset_s: number, event_id = onset_s) => ({
  recording_id, class_id, onset_s, offset_s, event_id,
});

const result: RetrievalResult = {
  question: "q",
  answer: "verbatim",
  evidence: [ev("upload:a", "horn", 65.3, 68.9), ev("upload:a", "birds", 23.1, 25.0), ev("upload:b", "birds", 0.6, 3.8)],
  filters_applied: { mode: "backfill", hard_filters: {}, k: 10, language: "vi" },
  filters_source: "user",
  documents: [
    { recording_id: "upload:a", score: 3, tier: "match" },
    { recording_id: "upload:b", score: 2, tier: "match" },
    { recording_id: "upload:c", score: 1, tier: "near" },
  ],
};

describe("buildAnswerView", () => {
  it("keeps matches and near misses apart and groups evidence per recording by onset", () => {
    const view = buildAnswerView(result);
    expect(view.matches.map((m) => m.recordingId)).toEqual(["upload:a", "upload:b"]);
    expect(view.matches[0].evidence.map((e) => e.class_id)).toEqual(["birds", "horn"]);
    expect(view.near).toEqual(["upload:c"]);
  });

  it("treats untiered documents as matches (hybrid / structured_only)", () => {
    const view = buildAnswerView({ ...result, documents: [{ recording_id: "upload:a", score: 1 }] });
    expect(view.matches.map((m) => m.recordingId)).toEqual(["upload:a", "upload:b"]);
    expect(view.near).toEqual([]);
  });
});

describe("temporalGap", () => {
  it("measures the gap that makes 'before' visible", () => {
    const card = buildAnswerView(result).matches[0];
    const gap = temporalGap(card, { temporal: { predicate: "before", a: "birds", b: "horn", tolerance_s: 0 } });
    expect(gap?.gap).toBeCloseTo(40.3, 5);
    expect(temporalGap(card, { classes_all: ["birds"] })).toBeNull();
  });
});

describe("filter edits", () => {
  const name = (id: string) => ({ birds: "tiếng chim", horn: "tiếng còi xe" })[id] ?? id;
  it("adds, removes and swaps without mutating, and drops empty parts", () => {
    const start = { classes_all: ["birds"] };
    const added = addClass(start, "horn");
    expect(start.classes_all).toEqual(["birds"]);
    expect(addClass(added, "horn")).toBe(added);
    expect(removeClass({ classes_all: ["birds"] }, "birds")).toEqual({});
    const temporal = setTemporal({}, { tolerance_s: 999 }, ["birds", "horn"]);
    expect(temporal.temporal).toEqual({ predicate: "before", a: "birds", b: "horn", tolerance_s: 60 });
    expect(swapTemporal(temporal).temporal?.a).toBe("horn");
    expect(removeTemporal(temporal)).toEqual({});
    expect(setDuration({}, "birds", 0).duration?.min_s).toBe(0.1);
  });

  it("describes the filter in words instead of JSON", () => {
    const filters = { temporal: { predicate: "before" as const, a: "birds", b: "horn", tolerance_s: 0 } };
    expect(describeFilters(filters, name, "vi")).toBe("tiếng chim xảy ra trước tiếng còi xe");
    expect(describeFilters({ duration: { class_id: "birds", min_s: 10 } }, name, "en")).toBe("tiếng chim longer than 10 s");
  });
});

import { describe, expect, it } from "vitest";

import type { SedEvent } from "../api/types";
import {
  adjacentEvent,
  buildLanes,
  captionSegments,
  formatClock,
  formatSeconds,
  formatTick,
  groupLanes,
  niceTicks,
  percent,
  spokenTime,
} from "./timeline";

const event = (event_id: number, class_id: string, onset_s: number, offset_s: number): SedEvent => ({
  event_id,
  class_id,
  onset_s,
  offset_s,
  score: 0.9,
  provenance: "prediction",
  model_version: "m",
  taxonomy_version: "0.1",
});

describe("buildLanes", () => {
  it("keeps only occurring classes, in taxonomy order, events sorted by onset", () => {
    const lanes = buildLanes([event(1, "horn", 5, 6), event(2, "birds", 3, 4), event(3, "horn", 1, 2)], [
      "bells",
      "birds",
      "horn",
    ]);
    expect(lanes.map((l) => l.classId)).toEqual(["birds", "horn"]);
    expect(lanes[1].events.map((e) => e.event_id)).toEqual([3, 1]);
  });
});

describe("captionSegments", () => {
  it("ties each mention to its evidence event and keeps the rest as plain text", () => {
    const text = "Birds from 1.0 to 2.0 seconds.";
    const segments = captionSegments(text, [{ event_id: 7, mention_span: [0, 5] }]);
    expect(segments).toEqual([
      { text: "Birds", eventId: 7 },
      { text: " from 1.0 to 2.0 seconds.", eventId: null },
    ]);
    expect(segments.map((s) => s.text).join("")).toBe(text);
  });

  it("skips spans that overlap or fall outside the text", () => {
    const segments = captionSegments("abcdef", [
      { event_id: 1, mention_span: [0, 3] },
      { event_id: 2, mention_span: [2, 4] },
      { event_id: 3, mention_span: [5, 99] },
    ]);
    expect(segments.filter((s) => s.eventId !== null).map((s) => s.eventId)).toEqual([1]);
    expect(segments.map((s) => s.text).join("")).toBe("abcdef");
  });
});

describe("formatting", () => {
  it("uses a decimal comma in Vietnamese and clamps percentages", () => {
    expect(formatSeconds(12.34, "vi")).toBe("12,3");
    expect(formatSeconds(12.34, "en")).toBe("12.3");
    expect(formatClock(125.9)).toBe("2:05");
    expect(percent(-1, 10)).toBe(0);
    expect(percent(20, 10)).toBe(100);
  });
});

describe("niceTicks", () => {
  it("uses round steps with units instead of duration / 6", () => {
    expect(niceTicks(116.5)).toEqual([0, 20, 40, 60, 80, 100]);
    expect(niceTicks(25)).toEqual([0, 5, 10, 15, 20, 25]);
    expect(niceTicks(600)).toEqual([0, 120, 240, 360, 480, 600]);
    expect(niceTicks(0)).toEqual([0]);
    expect(formatTick(20, 25)).toBe("20 s");
    expect(formatTick(80, 116.5)).toBe("1:20");
  });
});

describe("groupLanes", () => {
  it("groups lanes by family in API family order, keeping lane order inside", () => {
    const lanes = buildLanes([event(1, "horn", 5, 6), event(2, "birds", 3, 4), event(3, "voices", 1, 2)], [
      "birds",
      "horn",
      "voices",
    ]);
    const family = (id: string) => ({ birds: "animals", horn: "transport", voices: "people" })[id] ?? "other";
    const groups = groupLanes(lanes, family, ["animals", "people", "transport"]);
    expect(groups.map((g) => g.familyId)).toEqual(["animals", "people", "transport"]);
    expect(groups.flatMap((g) => g.lanes.map((l) => l.classId))).toEqual(["birds", "voices", "horn"]);
  });
});

describe("adjacentEvent and spokenTime", () => {
  const events = [event(1, "horn", 5, 6), event(2, "birds", 1, 2), event(3, "voices", 9, 12)];
  it("finds the next and previous onset relative to the playhead", () => {
    expect(adjacentEvent(events, 1, 1)?.event_id).toBe(1);
    expect(adjacentEvent(events, 5, -1)?.event_id).toBe(2);
    expect(adjacentEvent(events, 9, 1)).toBeNull();
    expect(adjacentEvent(events, 1, -1)).toBeNull();
  });
  it("speaks minutes and seconds in the interface language", () => {
    expect(spokenTime(65, "vi")).toBe("1 phút 05 giây");
    expect(spokenTime(42.4, "en")).toBe("42 s");
  });
});

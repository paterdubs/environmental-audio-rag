import { describe, expect, it } from "vitest";

import { captionLines } from "./captionLines";

describe("captionLines", () => {
  it("puts each grouped clause on its own line and keeps every character", () => {
    const a = "Phát hiện: tiếng người nói, 4 lần, 0,0–114,2 giây.";
    const b = "Có thể có (độ tin cậy thấp): tiếng chó sủa hoặc tru, 9,9–29,1 giây.";
    const text = `${a} ${b}`;
    const lines = captionLines(text, [
      { event_id: 1, mention_span: [0, a.length] },
      { event_id: 2, mention_span: [a.length + 1, text.length] },
    ]);
    expect(lines).toHaveLength(2);
    expect(lines.map((l) => l.eventIds)).toEqual([[1], [2]]);
    expect(lines.map((l) => l.hedged)).toEqual([false, true]);
    expect(lines.map((l) => l.segments.map((s) => s.text).join("")).join(" ")).toBe(text);
  });

  it("does not cut at a decimal point and keeps inline mentions of one sentence together", () => {
    const text = "Birds from 0.5 to 2.0 seconds, then a horn. Rain follows.";
    const lines = captionLines(text, [
      { event_id: 7, mention_span: [0, 5] },
      { event_id: 8, mention_span: [38, 42] },
    ]);
    expect(lines).toHaveLength(2);
    expect(lines[0].eventIds).toEqual([7, 8]);
    expect(lines[1].segments.map((s) => s.text).join("")).toBe("Rain follows.");
  });
});

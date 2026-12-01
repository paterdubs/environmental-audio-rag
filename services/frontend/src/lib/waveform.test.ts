import { describe, expect, it } from "vitest";

import { computePeaks } from "./waveform";

describe("computePeaks", () => {
  it("takes the loudest sample per bucket and normalises to 1", () => {
    const samples = new Float32Array([0, 0.1, -0.5, 0.2, 0, 0, 0.25, -0.05]);
    const peaks = computePeaks(samples, 4);
    expect(peaks).toHaveLength(4);
    expect(Math.max(...peaks)).toBeCloseTo(1, 6);
    expect(peaks[2]).toBe(0);
    expect(peaks[3]).toBeCloseTo(0.5 ** 0.7, 6);
  });

  it("returns silence unchanged and nothing for empty input", () => {
    expect(computePeaks(new Float32Array(10), 5)).toEqual([0, 0, 0, 0, 0]);
    expect(computePeaks(new Float32Array(0), 5)).toEqual([]);
  });
});

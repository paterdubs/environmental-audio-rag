import { describe, expect, it } from "vitest";

import type { Recording } from "../api/types";
import { labelFromId, recordingSource, recordingTitle, shortTag } from "./recordingLabel";

const recording = (id: string, extra: Partial<Recording> = {}): Recording => ({
  recording_id: id,
  source_dataset: id.split(":")[0],
  source_id: id.split(":")[1],
  duration_s: 10,
  sample_rate: 44100,
  channels: 1,
  sha256: "x",
  split: null,
  ingested_at: "2026-11-24T05:51:08Z",
  audio_path: null,
  ...extra,
});

describe("recording labels", () => {
  it("never headlines a raw UUID", () => {
    const upload = recording("upload:616cdbf2-269f-4dc8-b7c4-359ba0ca89a0");
    expect(shortTag(upload.recording_id)).toBe("#616c");
    expect(labelFromId(upload.recording_id, "vi")).toBe("Bản tải lên #616c");
    expect(recordingTitle(upload, "vi")).toMatch(/^Bản tải lên \d{2}\/11/);
    expect(recordingTitle(upload, "en")).not.toContain("616cdbf2");
  });

  it("uses the DataSED id and names the split in words", () => {
    const dev = recording("datased:S-0049", { split: "validation" });
    expect(recordingTitle(dev, "vi")).toBe("S-0049");
    expect(labelFromId(dev.recording_id, "en")).toBe("S-0049");
    expect(recordingSource(dev, "vi")).toBe("DataSED · tập phát triển");
  });
});

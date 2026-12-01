// Human-readable names for recordings. Machine ids (upload:<uuid>) stay available as a short
// tag and in the system details, but never as the headline.

import type { Language, Recording } from "../api/types";

const SHORT_HEX = 4;

/** "#616c" for an upload, "S-0049" for a DataSED recording, the raw id otherwise. */
export function shortTag(recordingId: string): string {
  const [source, rest = ""] = recordingId.split(":", 2);
  if (source === "upload") return `#${rest.slice(0, SHORT_HEX)}`;
  return rest || recordingId;
}

export function isUpload(recordingId: string): boolean {
  return recordingId.startsWith("upload:");
}

/** Label usable before the recording detail has loaded (only the id is known). */
export function labelFromId(recordingId: string, language: Language): string {
  if (isUpload(recordingId)) return `${language === "vi" ? "Bản tải lên" : "Upload"} ${shortTag(recordingId)}`;
  return shortTag(recordingId);
}

/** "24/11 12:51" in local time; built by hand because Intl's vi-VN form reads "12:51 24-11". */
export function formatStamp(iso: string): string {
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return "";
  const two = (n: number) => String(n).padStart(2, "0");
  return `${two(date.getDate())}/${two(date.getMonth() + 1)} ${two(date.getHours())}:${two(date.getMinutes())}`;
}

/** Headline for a loaded recording: "S-0049", or "Bản tải lên 24/11, 12:51". */
export function recordingTitle(recording: Recording, language: Language): string {
  if (!isUpload(recording.recording_id)) return recording.source_id || shortTag(recording.recording_id);
  const stamp = formatStamp(recording.ingested_at);
  return `${language === "vi" ? "Bản tải lên" : "Upload"}${stamp ? ` ${stamp}` : ""}`;
}

/** Where the recording comes from, in words. */
export function recordingSource(recording: Recording, language: Language): string {
  if (isUpload(recording.recording_id)) return language === "vi" ? "Bản tải lên" : "Uploaded recording";
  const split = recording.split === "validation" ? (language === "vi" ? "tập phát triển" : "development set") : recording.split ?? "";
  return `DataSED${split ? ` · ${split}` : ""}`;
}

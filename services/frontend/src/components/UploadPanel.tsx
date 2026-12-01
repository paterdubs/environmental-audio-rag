import { useMutation, useQueryClient } from "@tanstack/react-query";
import { useEffect, useRef, useState } from "react";

import { api, ApiError } from "../api/client";
import type { Language } from "../api/types";
import { Icon } from "./Icon";

const ACCEPT = ".wav,.flac,.ogg,.mp3";
const SLOW_AFTER_S = 10;

function useElapsed(running: boolean): number {
  const [seconds, setSeconds] = useState(0);
  useEffect(() => {
    if (!running) return;
    setSeconds(0);
    const started = performance.now();
    const id = window.setInterval(() => setSeconds((performance.now() - started) / 1000), 500);
    return () => window.clearInterval(id);
  }, [running]);
  return seconds;
}

export function UploadPanel({ language, onUploaded }: { language: Language; onUploaded: (id: string) => void }) {
  const input = useRef<HTMLInputElement>(null);
  const [dragging, setDragging] = useState(false);
  const [took, setTook] = useState<number | null>(null);
  const client = useQueryClient();
  const upload = useMutation({
    mutationFn: (file: File) => api.upload(file),
    onSuccess: ({ data }) => {
      client.invalidateQueries({ queryKey: ["recordings"] });
      onUploaded(data.recording_id);
    },
  });
  const elapsed = useElapsed(upload.isPending);
  const send = (file: File | undefined) => {
    if (!file) return;
    const started = performance.now();
    setTook(null);
    upload.mutate(file, { onSettled: () => setTook((performance.now() - started) / 1000) });
  };
  const vi = language === "vi";
  const busyText = vi
    ? `Đang phân tích… thường mất vài giây${elapsed >= SLOW_AFTER_S ? ` (đã ${Math.round(elapsed)} s)` : ""}`
    : `Analysing… usually a few seconds${elapsed >= SLOW_AFTER_S ? ` (${Math.round(elapsed)} s so far)` : ""}`;
  return (
    <section className="upload" aria-label={vi ? "Tải bản ghi lên" : "Upload a recording"}>
      <button
        type="button"
        className={`dropzone ${dragging ? "is-dragging" : ""}`}
        data-capture="upload"
        aria-busy={upload.isPending}
        onClick={() => input.current?.click()}
        onDragOver={(e) => {
          e.preventDefault();
          setDragging(true);
        }}
        onDragLeave={() => setDragging(false)}
        onDrop={(e) => {
          e.preventDefault();
          setDragging(false);
          send(e.dataTransfer.files[0]);
        }}
        disabled={upload.isPending}
      >
        <span className="dropzone-icon">{upload.isPending ? <span className="spinner" /> : <Icon name="upload" />}</span>
        <span className="dropzone-text">
          {upload.isPending ? (
            <strong role="status">{busyText}</strong>
          ) : (
            <>
              <strong>{vi ? "Tải bản ghi lên" : "Upload a recording"}</strong>
              <span>{vi ? "Kéo thả hoặc bấm để chọn" : "Drop or click to choose"} · WAV, FLAC, OGG, MP3 · ≤ 50 MB · ≤ 10 {vi ? "phút" : "min"}</span>
            </>
          )}
        </span>
      </button>
      <input ref={input} type="file" accept={ACCEPT} hidden onChange={(e) => send(e.target.files?.[0])} />
      {upload.isError && (
        <p className="notice is-error" role="alert">
          {upload.error instanceof ApiError ? upload.error.message : String(upload.error)}
        </p>
      )}
      {upload.isSuccess && upload.data.meta.duplicate === true && (
        <p className="notice" role="status">{vi ? "Tệp này đã có — đã mở bản ghi cũ." : "Already uploaded — opened the existing recording."}</p>
      )}
      {took !== null && upload.isSuccess && (
        <p className="hint" role="status">{vi ? `Đã xử lý trong ${took.toFixed(1).replace(".", ",")} giây.` : `Processed in ${took.toFixed(1)} seconds.`}</p>
      )}
    </section>
  );
}

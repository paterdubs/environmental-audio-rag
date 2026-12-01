import { useEffect, useState } from "react";

import type { Language } from "./api/types";
import { RecordingList } from "./components/RecordingList";
import { RecordingView, type SeekRequest } from "./components/RecordingView";
import { SearchPanel } from "./components/SearchPanel";
import { TopBar } from "./components/TopBar";
import { UploadPanel } from "./components/UploadPanel";
import { useTaxonomy } from "./lib/useTaxonomy";
import { useTheme } from "./lib/useTheme";
import { useViewState } from "./lib/urlState";

function EmptyStage({ language }: { language: Language }) {
  const vi = language === "vi";
  const steps = vi
    ? ["Chọn một bản ghi ở cột trái, hoặc tải tệp âm thanh lên.", "Xem dòng thời gian: mỗi làn là một lớp âm, màu theo họ lớp.", "Bấm một sự kiện, một dòng mô tả hay một trích dẫn để nghe đúng đoạn đó."]
    : ["Pick a recording on the left, or upload an audio file.", "Read the timeline: one lane per sound class, coloured by family.", "Press an event, a caption line or a citation to hear that passage."];
  return (
    <section className="stage is-empty" aria-labelledby="empty-title">
      <h1 id="empty-title">{vi ? "Chưa mở bản ghi nào" : "No recording open"}</h1>
      <ol className="steps">
        {steps.map((step, i) => (
          <li key={step}><span className="step-no mono">{String(i + 1).padStart(2, "0")}</span>{step}</li>
        ))}
      </ol>
    </section>
  );
}

export function App() {
  const [view, update] = useViewState();
  const [theme, toggleTheme] = useTheme();
  const taxonomy = useTaxonomy();
  const [seek, setSeek] = useState<SeekRequest | null>(() =>
    view.recording && view.t !== null ? { recordingId: view.recording, seconds: view.t, play: false, nonce: 0 } : null,
  );
  useEffect(() => {
    document.documentElement.lang = view.lang;
  }, [view.lang]);

  const open = (recordingId: string, seconds: number, play: boolean) => {
    update({ recording: recordingId, t: seconds });
    setSeek((current) => ({ recordingId, seconds, play, nonce: (current?.nonce ?? 0) + 1 }));
    document.getElementById("workspace")?.scrollIntoView({ block: "start", behavior: "smooth" });
  };

  return (
    <div className="app">
      <a className="skip-link" href="#workspace">{view.lang === "vi" ? "Bỏ qua tới bản ghi" : "Skip to recording"}</a>
      <TopBar language={view.lang} theme={theme} onLanguage={(lang) => update({ lang })} onTheme={toggleTheme} />
      <div className="shell">
        <aside className="rail" aria-label={view.lang === "vi" ? "Thư viện bản ghi" : "Recording library"}>
          <UploadPanel language={view.lang} onUploaded={(id) => { update({ recording: id, corpus: "upload", t: null }); setSeek(null); }} />
          <RecordingList corpus={view.corpus} selected={view.recording} language={view.lang} taxonomy={taxonomy}
            onCorpus={(corpus) => update({ corpus })} onSelect={(recording) => { update({ recording, t: null }); setSeek(null); }} />
        </aside>
        <main className="workspace" id="workspace" tabIndex={-1}>
          {view.recording && taxonomy ? (
            <RecordingView key={view.recording} recordingId={view.recording} seekRequest={seek} language={view.lang} taxonomy={taxonomy} />
          ) : (
            <EmptyStage language={view.lang} />
          )}
        </main>
        <aside className="query-column" aria-label={view.lang === "vi" ? "Hỏi đáp" : "Question answering"}>
          {taxonomy && <SearchPanel corpus={view.corpus} language={view.lang} taxonomy={taxonomy} onOpen={open} />}
        </aside>
      </div>
    </div>
  );
}

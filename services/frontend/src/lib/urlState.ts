import { useCallback, useEffect, useState } from "react";

import type { Corpus, Language } from "../api/types";

// Shareable state lives in the URL: which recording, which corpus, which language, seek target.
export interface ViewState {
  recording: string | null;
  /** Only the corpora the demo shows; `?corpus=test` falls back to uploads (ADR-0051). */
  corpus: Corpus;
  lang: Language;
  t: number | null; // seek target in seconds (from a search result)
}

export function parseViewState(search: string): ViewState {
  const params = new URLSearchParams(search);
  const t = params.get("t");
  return {
    recording: params.get("recording"),
    corpus: params.get("corpus") === "validation" ? "validation" : "upload",
    lang: params.get("lang") === "en" ? "en" : "vi",
    t: t !== null && t !== "" && Number.isFinite(Number(t)) ? Number(t) : null,
  };
}

export function serializeViewState(state: ViewState, keep: URLSearchParams = new URLSearchParams()): string {
  const params = new URLSearchParams();
  if (keep.get("capture") === "1") params.set("capture", "1");
  if (state.recording) params.set("recording", state.recording);
  if (state.corpus !== "upload") params.set("corpus", state.corpus);
  if (state.lang !== "vi") params.set("lang", state.lang);
  if (state.t !== null) params.set("t", state.t.toFixed(2));
  return params.toString();
}

export function useViewState(): [ViewState, (patch: Partial<ViewState>) => void] {
  const [state, setState] = useState<ViewState>(() => parseViewState(window.location.search));
  useEffect(() => {
    const onPop = () => setState(parseViewState(window.location.search));
    window.addEventListener("popstate", onPop);
    return () => window.removeEventListener("popstate", onPop);
  }, []);
  const update = useCallback((patch: Partial<ViewState>) => {
    setState((current) => {
      const next = { ...current, ...patch };
      const query = serializeViewState(next, new URLSearchParams(window.location.search));
      window.history.pushState(null, "", query ? `?${query}` : window.location.pathname);
      return next;
    });
  }, []);
  return [state, update];
}

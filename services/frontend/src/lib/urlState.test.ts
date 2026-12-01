import { describe, expect, it } from "vitest";

import { parseViewState, serializeViewState } from "./urlState";

describe("URL view state", () => {
  it("never opens the test corpus from a URL", () => {
    expect(parseViewState("?corpus=test").corpus).toBe("upload");
    expect(parseViewState("?corpus=validation").corpus).toBe("validation");
  });

  it("round-trips recording, language and seek target, keeping capture mode", () => {
    const state = parseViewState("?recording=datased%3AS-0009&lang=en&t=23.1");
    expect(state).toEqual({ recording: "datased:S-0009", corpus: "upload", lang: "en", t: 23.1 });
    const query = serializeViewState(state, new URLSearchParams("capture=1"));
    expect(new URLSearchParams(query).get("capture")).toBe("1");
    expect(parseViewState(`?${query}`)).toEqual(state);
    expect(parseViewState("?t=abc").t).toBeNull();
  });
});

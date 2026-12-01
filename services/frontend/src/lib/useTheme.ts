import { useCallback, useEffect, useState } from "react";

export type Theme = "light" | "dark";
const KEY = "earag-theme";

function systemTheme(): Theme {
  return window.matchMedia?.("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

function storedTheme(): Theme | null {
  try {
    const value = window.localStorage.getItem(KEY);
    return value === "light" || value === "dark" ? value : null;
  } catch {
    return null; // storage blocked (private window, capture runs): fall back to the system theme
  }
}

/** Capture mode (`?capture=1`) always renders the light theme so report figures print well. */
export function isCaptureMode(): boolean {
  return new URLSearchParams(window.location.search).get("capture") === "1";
}

export function useTheme(): [Theme, () => void] {
  const [theme, setTheme] = useState<Theme>(() => (isCaptureMode() ? "light" : storedTheme() ?? systemTheme()));
  useEffect(() => {
    document.documentElement.dataset.theme = theme;
  }, [theme]);
  const toggle = useCallback(() => {
    setTheme((current) => {
      const next: Theme = current === "dark" ? "light" : "dark";
      try {
        window.localStorage.setItem(KEY, next);
      } catch {
        // not persisted; the toggle still applies to this page
      }
      return next;
    });
  }, []);
  return [theme, toggle];
}

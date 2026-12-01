import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";

import { contrast, type Oklch, TRACK } from "./palette";

// Reads the real token file, so a token edit that breaks WCAG contrast fails the build.
const css = readFileSync(new URL("../styles/tokens.css", import.meta.url), "utf8");

function token(name: string): { light: Oklch; dark: Oklch } {
  const number = "([\\d.]+)";
  const color = `oklch\\(${number} ${number} ${number}\\)`;
  const match = new RegExp(`--${name}: light-dark\\(${color}, ${color}\\)`).exec(css);
  if (!match) throw new Error(`token --${name} not found as light-dark(oklch, oklch)`);
  const [l1, c1, h1, l2, c2, h2] = match.slice(1).map(Number);
  return { light: { l: l1, c: c1, h: h1 }, dark: { l: l2, c: c2, h: h2 } };
}

const pairs: [string, string, number][] = [
  // [foreground, background, minimum ratio]
  ["ink", "surface", 7],
  ["ink-2", "surface", 4.5],
  ["ink-3", "surface", 4.5],
  ["ink-3", "bg", 4.5],
  ["ink-3", "surface-2", 4.5],
  ["accent", "surface", 4.5],
  ["accent", "bg", 4.5],
  ["demo", "demo-soft", 4.5],
  ["ok", "ok-soft", 4.5],
  ["error", "error-soft", 4.5],
  ["line-strong", "surface", 3],
  ["on-accent", "accent", 4.5],
];

describe("design tokens", () => {
  it.each(pairs)("--%s on --%s reaches %s:1 in both themes", (fg, bg, minimum) => {
    const f = token(fg);
    const b = token(bg);
    expect(contrast(f.light, b.light)).toBeGreaterThanOrEqual(minimum);
    expect(contrast(f.dark, b.dark)).toBeGreaterThanOrEqual(minimum);
  });

  it("keeps --track identical to the palette's track", () => {
    expect(token("track")).toEqual(TRACK);
  });
});

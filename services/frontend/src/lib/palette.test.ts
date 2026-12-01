import { describe, expect, it } from "vitest";

import { contrast, familyColor, familyShade, FAMILY_SLOTS, SHADE_SLOTS, TRACK } from "./palette";

describe("family palette", () => {
  it("keeps every bar colour at 3:1 or more against its lane track, in both themes (WCAG 1.4.11)", () => {
    for (let family = 0; family < FAMILY_SLOTS; family += 1) {
      for (let shade = 0; shade < SHADE_SLOTS; shade += 1) {
        const { light, dark } = familyShade(family, shade);
        expect(contrast(light, TRACK.light), `light ${family}/${shade}`).toBeGreaterThanOrEqual(3);
        expect(contrast(dark, TRACK.dark), `dark ${family}/${shade}`).toBeGreaterThanOrEqual(3);
      }
    }
  });

  it("emits one light-dark() pair per class and distinct colours inside a family", () => {
    const inFamily = Array.from({ length: 6 }, (_, k) => familyColor(0, k));
    expect(new Set(inFamily).size).toBe(6);
    expect(inFamily[0]).toMatch(/^light-dark\(oklch\(.+\), oklch\(.+\)\)$/);
  });

  it("matches the reference contrast of black on white", () => {
    expect(contrast({ l: 0, c: 0, h: 0 }, { l: 1, c: 0, h: 0 })).toBeCloseTo(21, 0);
  });
});

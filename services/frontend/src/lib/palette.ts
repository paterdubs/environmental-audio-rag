// Data colours (ADR-0051). Colour encodes the class FAMILY; the lane label carries the class.
// Families get hues in the order the API lists them; classes inside a family step lightness.
// Every colour is a CSS `light-dark()` pair so one inline style serves both themes.

export interface Oklch {
  l: number;
  c: number;
  h: number;
}

/** Base colour per family position (light theme, dark theme). Blue (~255) is left to the UI accent. */
const FAMILY_BASES: { light: Oklch; dark: Oklch }[] = [
  { light: { l: 0.55, c: 0.13, h: 150 }, dark: { l: 0.74, c: 0.14, h: 150 } }, // green
  { light: { l: 0.52, c: 0.15, h: 312 }, dark: { l: 0.74, c: 0.13, h: 312 } }, // violet
  { light: { l: 0.56, c: 0.1, h: 205 }, dark: { l: 0.76, c: 0.1, h: 205 } }, // teal
  { light: { l: 0.56, c: 0.11, h: 70 }, dark: { l: 0.78, c: 0.12, h: 78 } }, // ochre
  { light: { l: 0.54, c: 0.16, h: 355 }, dark: { l: 0.74, c: 0.14, h: 355 } }, // rose
];

/** Lightness steps for the k-th class inside a family; kept inside the 3:1 band of both tracks. */
const SHADE_STEPS = [0, 0.055, -0.065, 0.025, -0.035, -0.085];

/** Lane track colours the bars sit on (must match --track in tokens.css). */
export const TRACK = { light: { l: 0.955, c: 0.006, h: 250 }, dark: { l: 0.255, c: 0.01, h: 250 } };
export const NEUTRAL_BAR = "light-dark(oklch(0.72 0.01 250), oklch(0.46 0.01 250))";

export function shadeOf(base: Oklch, index: number): Oklch {
  return { ...base, l: base.l + SHADE_STEPS[index % SHADE_STEPS.length] };
}

export function familyShade(familyIndex: number, classIndex: number): { light: Oklch; dark: Oklch } {
  const base = FAMILY_BASES[((familyIndex % FAMILY_BASES.length) + FAMILY_BASES.length) % FAMILY_BASES.length];
  return { light: shadeOf(base.light, classIndex), dark: shadeOf(base.dark, classIndex) };
}

export function oklchCss({ l, c, h }: Oklch): string {
  return `oklch(${l.toFixed(3)} ${c.toFixed(3)} ${h.toFixed(1)})`;
}

export function familyColor(familyIndex: number, classIndex: number): string {
  const { light, dark } = familyShade(familyIndex, classIndex);
  return `light-dark(${oklchCss(light)}, ${oklchCss(dark)})`;
}

export const FAMILY_SLOTS = FAMILY_BASES.length;
export const SHADE_SLOTS = SHADE_STEPS.length;

/** OKLCH → linear sRGB (Björn Ottosson's OKLab matrices), clamped to the gamut. */
export function toLinearSrgb({ l, c, h }: Oklch): [number, number, number] {
  const a = c * Math.cos((h * Math.PI) / 180);
  const b = c * Math.sin((h * Math.PI) / 180);
  const l_ = (l + 0.3963377774 * a + 0.2158037573 * b) ** 3;
  const m_ = (l - 0.1055613458 * a - 0.0638541728 * b) ** 3;
  const s_ = (l - 0.0894841775 * a - 1.291485548 * b) ** 3;
  const clamp = (v: number) => Math.min(1, Math.max(0, v));
  return [
    clamp(4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_),
    clamp(-1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_),
    clamp(-0.0041960863 * l_ - 0.7034186147 * m_ + 1.707614701 * s_),
  ];
}

export function luminance(color: Oklch): number {
  const [r, g, b] = toLinearSrgb(color);
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

/** WCAG 2.x contrast ratio between two colours. */
export function contrast(x: Oklch, y: Oklch): number {
  const [hi, lo] = [luminance(x), luminance(y)].sort((p, q) => q - p);
  return (hi + 0.05) / (lo + 0.05);
}

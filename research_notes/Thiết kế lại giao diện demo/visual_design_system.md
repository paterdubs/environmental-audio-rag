# Visual design direction and implementation stack for the "Sổ âm thanh môi trường" demo (research as of 1 Dec 2026)

Scope: a small React 19.3 / Vite 8 / TypeScript 7 / TanStack Query 5 app. It uses plain CSS (`tokens.css` with 53 lines and `app.css` with 616 lines), runs offline in Docker, and needs Vietnamese diacritics. Screenshots go into an A4 Word report at a figure width of about 15.5 cm.
Method note: versions, licenses and release dates were read directly from the npm registry and the Fontsource API on 2026-12-01. Font metrics, OpenType features and glyph coverage were measured with fontTools on the Fontsource-served `.woff` files. Contrast and palette numbers were computed in this session with a small OKLCH→sRGB script using the WCAG 2.x relative-luminance formula. Anything marked "computed" is my own calculation from those inputs, not a quoted claim.

## 1. Which style direction fits a credible, pleasant scientific/monitoring tool, and what makes reference products look modern?

### Takeaway
The best-documented modern pattern is a calm, neutral "instrument" UI. It uses perceptually uniform color (LCH/OKLCH), a small number of semantic scales, very little accent color, elevation expressed through surface lightness rather than heavy shadows, a dense but aligned chrome, and one carefully chosen sans family. For a printed thesis figure, the strongest option is a light, cool-neutral "field-logbook instrument". It keeps a logbook identity through typography and grid, not through beige paper. Data color should be the only saturated element.

### Cited Findings
- Linear's 2024 redesign moved theme generation from HSL to LCH because LCH is perceptually uniform. Each theme is now generated from three variables (base color, accent color, contrast) instead of 98 hand-set variables. The same generator produces light and dark themes, and the contrast variable gives high-contrast themes for accessibility — [Linear, "How we redesigned the Linear UI (part II)", 2024-03-28](https://linear.app/now/how-we-redesigned-the-linear-ui)
- Linear deliberately reduced the accent color (blue) in its color calculations "for a more neutral and timeless appearance". It made text and neutral icons darker in light mode and lighter in dark mode for contrast, and explored the design mostly with opacities of black and white — [Linear](https://linear.app/now/how-we-redesigned-the-linear-ui)
- Linear uses Inter Display for headings and Inter for all other text. It also worked on the "inverted L-shape" global chrome around the main view, aligning sidebar and tab labels, icons and buttons to reduce visual noise and increase navigation density. Elevation (background, panels, dialogs) is handled by surface levels in the LCH system — [Linear](https://linear.app/now/how-we-redesigned-the-linear-ui)
- Vercel's Geist system uses 10-step scales (100–1000) with fixed jobs: 100–300 for component backgrounds (default/hover/active), 400–600 for borders (default/hover/active), 700–800 for high-contrast backgrounds, and 900–1000 for secondary and primary text and icons. It also has two app backgrounds (background-100 is the default, background-200 is used sparingly) and P3 colors on capable displays — [Vercel Geist Colors](https://vercel.com/geist/colors)
- Radix Colors uses 12 steps: 1–2 for app and subtle backgrounds, 3/4/5 for component normal/hover/pressed, 6/7/8 for borders (8 also for focus rings), 9/10 for solid fills and their hover, and 11/12 for low- and high-contrast text. Steps 11 and 12 are guaranteed to reach APCA Lc 60 and Lc 90 on step 2 — [Radix Colors, Understanding the scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
- Hobday's visual design rules include:
  - use near-black/near-white instead of pure black/white;
  - "saturate your neutrals" slightly, and keep them all warm or all cool;
  - container borders must contrast with both the container and the background;
  - keep container/background brightness difference within about 7% in light UIs and 12% in dark UIs;
  - don't stack two hard divides next to each other;
  - don't mix depth techniques;
  - don't use shadows in dark interfaces;
  - nest corner radii (inner = outer − gap);
  - lower the contrast of icons paired with text;
  - use two typefaces at most;
  - body text ≥ 16px

  — [Anthony Hobday, Visual design rules you can safely follow every time](https://anthonyhobday.com/sideprojects/saferules/)
- The current app tokens describe themselves as "Field-notebook instrument: warm paper, ink, one amber signal colour". The palette is already OKLCH (paper `oklch(96.5% 0.012 85)`, ink `oklch(24% 0.02 60)`), the radii are 3px/10px, and the warm-tinted shadow is `--shadow-raised` — [services/frontend/src/styles/tokens.css](../../services/frontend/src/styles/tokens.css)

### Inferences
- What reads as "old-fashioned" in the current UI is probably the combination of a hue-85 warm beige page, black buttons and a warm shadow. The technology is not the cause: the tokens are already OKLCH. A redesign can keep the token architecture and change the values and the hierarchy.
- Three candidate directions:
  1. **Neutral instrument panel**, like Linear and Vercel. It uses a cool near-white, one accent hue reserved for "interactive/selected", surface steps instead of shadows, and a dense left rail. It is the most credible and the easiest to make accessible. The risk is looking like a generic SaaS dashboard unless the timeline is the visual hero.
  2. **Swiss/editorial logbook**. A strict grid, a large typographic caption ("grounded caption" set like a pull quote), numbered sections, and strong rules instead of cards. It is the most distinctive, it prints best, and it fits "sổ" (logbook). It needs typographic discipline.
  3. **Soft bento dashboard**. Rounded tinted cards in a mosaic. It looks friendly, but it is closest to the owner's banned "uniform card grid" and wastes the horizontal space the timeline needs.
- Recommended hybrid of 1 and 2:
  - light theme first (because of the print requirement), on a cool near-white page with a slightly lighter raised surface;
  - one blue accent with semantic meaning only (focus, selection, primary action);
  - data colors from the class-family palette;
  - the timeline and spectrogram-like lanes as the hero element;
  - the caption set large with timestamps in mono;
  - borders kept to one hierarchy level (Hobday: no double divides, no mixed depth).

### Gaps
- Observable, Raycast and Arc were suggested as references but were not fetched in this session. No verified statements about their design systems are included.
- I found no authoritative 2026 "design trends" source. Trend articles found by search were low-quality aggregators and were not used.

## 2. Typography: free fonts with full Vietnamese support via @fontsource, numerals, pairings, sizes

### Takeaway
Every shortlisted family except Geist Sans (`geist-sans`) and Instrument Sans ships a `vietnamese` subset on Fontsource under OFL-1.1. The current IBM Plex Sans/Mono already supports Vietnamese, so the font is not why the UI looks old. Two measured details decide the pairing. First, Be Vietnam Pro and Lexend have proportional digits and no `tnum` feature in the served files, so timestamps would jitter. Second, most families let stacked Vietnamese capitals (Ế, Ỗ, Ự) rise above the font's hhea ascender, which can make them clip in tight `overflow:hidden` cells. Inter Variable + JetBrains Mono Variable is the safest modern pairing. Be Vietnam Pro + JetBrains Mono is the "local identity" option, provided all numbers are set in the mono.

### Cited Findings
- Fontsource API (all OFL-1.1) subsets, read 2026-12-01:

  | Family | Subsets (Vietnamese marked) | Variable |
  |---|---|---|
  | [Inter](https://api.fontsource.org/v1/fonts/inter) | cyrillic(-ext), greek(-ext), latin(-ext), **vietnamese** | yes |
  | [Be Vietnam Pro](https://api.fontsource.org/v1/fonts/be-vietnam-pro) | latin, latin-ext, **vietnamese** | no (static, 100–900 + italics) |
  | [IBM Plex Sans](https://api.fontsource.org/v1/fonts/ibm-plex-sans) | …, **vietnamese** | yes (wght 100–700, wdth 75–100) |
  | [IBM Plex Mono](https://api.fontsource.org/v1/fonts/ibm-plex-mono) | …, **vietnamese** | no |
  | [JetBrains Mono](https://api.fontsource.org/v1/fonts/jetbrains-mono) | …, **vietnamese** | yes (wght 100–800) |
  | [Plus Jakarta Sans](https://api.fontsource.org/v1/fonts/plus-jakarta-sans) | **vietnamese** | yes |
  | [Manrope](https://api.fontsource.org/v1/fonts/manrope) | **vietnamese** | yes (no italics) |
  | [Lexend](https://api.fontsource.org/v1/fonts/lexend) | **vietnamese** | yes |
  | [Public Sans](https://api.fontsource.org/v1/fonts/public-sans) | **vietnamese** | yes |
  | [Source Sans 3](https://api.fontsource.org/v1/fonts/source-sans-3) | **vietnamese** | yes |
  | [Geist](https://api.fontsource.org/v1/fonts/geist) | **vietnamese** | yes |
  | [Geist Mono](https://api.fontsource.org/v1/fonts/geist-mono) | **vietnamese** | yes |
  | [Roboto Mono](https://api.fontsource.org/v1/fonts/roboto-mono) | **vietnamese** | yes |
  | [Space Grotesk](https://api.fontsource.org/v1/fonts/space-grotesk) | **vietnamese** | yes |
  | [Inter Tight](https://api.fontsource.org/v1/fonts/inter-tight) | **vietnamese** | yes |

- **No Vietnamese subset:** [Geist Sans (`geist-sans` id)](https://api.fontsource.org/v1/fonts/geist-sans) is latin only, [Instrument Sans](https://api.fontsource.org/v1/fonts/instrument-sans) is latin + latin-ext, and [Fira Code](https://api.fontsource.org/v1/fonts/fira-code) has no vietnamese.
- Inter's variable axes on Fontsource are ital 0–1, **opsz 14–32**, and wght 100–900. The optical-size axis gives the "Inter Display" look at large sizes inside one family. IBM Plex Sans has wght 100–700 and wdth 75–100. JetBrains Mono has wght 100–800 — [Fontsource variable API: inter](https://api.fontsource.org/v1/variable/inter), [ibm-plex-sans](https://api.fontsource.org/v1/variable/ibm-plex-sans), [jetbrains-mono](https://api.fontsource.org/v1/variable/jetbrains-mono)
- npm packages, all 5.3.0 and OFL-1.1: [`@fontsource-variable/inter`](https://registry.npmjs.org/@fontsource-variable/inter/latest), [`@fontsource/be-vietnam-pro`](https://registry.npmjs.org/@fontsource/be-vietnam-pro/latest), [`@fontsource-variable/jetbrains-mono`](https://registry.npmjs.org/@fontsource-variable/jetbrains-mono/latest), [`@fontsource-variable/ibm-plex-sans`](https://registry.npmjs.org/@fontsource-variable/ibm-plex-sans/latest). The app currently depends on `@fontsource/ibm-plex-sans` and `@fontsource/ibm-plex-mono` ^5.3.0 — [services/frontend/package.json](../../services/frontend/package.json)
- Fontsource CSS uses `unicode-range`, so the browser downloads only the subset files a page's characters need. Static weights are imported per file (`import "@fontsource/open-sans/300.css"`), and variable fonts are imported with `import "@fontsource-variable/open-sans"` — [Fontsource install docs](https://fontsource.org/docs/getting-started/install)
- Manual subset imports are "not available for variable fonts". Fontsource recommends relying on `unicode-range` instead of hand-picking subsets — [Fontsource subsets docs](https://fontsource.org/docs/getting-started/subsets)
- **Glyph coverage, computed with fontTools on the Fontsource `.woff` files for Inter, Be Vietnam Pro, IBM Plex Sans and JetBrains Mono.** Ă/ă, Đ/đ, Ơ/ơ, Ư/ư, ₫ and the whole U+1EA0–1EF9 block live in the `vietnamese` subset file, not in `latin`. Vietnamese text therefore needs both the latin and vietnamese files. The default import plus `unicode-range` handles this automatically — [Fontsource CDN files, e.g. inter vietnamese-400](https://cdn.jsdelivr.net/fontsource/fonts/inter@latest/vietnamese-400-normal.woff)
- Measured metrics and numeral features of the regular (400) weight. Columns:
  - **Stack/em**: the highest point of stacked Vietnamese capitals Ế/Ỗ/Ẫ/Ự, in em.
  - **hhea asc**: the font's hhea ascender, in em.
  - **Default digits**: whether 0–9 share one advance width without any feature.
  - **`tnum` in served file**: whether the Fontsource file has the tabular-figures feature.

  Source files are the [Fontsource CDN latin/vietnamese 400 woff files](https://cdn.jsdelivr.net/fontsource/fonts/be-vietnam-pro@latest/latin-400-normal.woff); all values computed.

  | Family | x-height/em | Stack/em | hhea asc | Default digits | `tnum` in served file |
  |---|---|---|---|---|---|
  | Inter | **0.546** | 1.105 | 0.969 | proportional | **yes** |
  | Be Vietnam Pro | 0.530 | **1.147** | 1.000 | proportional | **no** |
  | IBM Plex Sans | 0.516 | 1.061 | 1.025 | **tabular** | no (not needed) |
  | Plus Jakarta Sans | 0.536 | **1.179** | 1.038 | proportional | yes |
  | Manrope | 0.540 | 1.081 | 1.066 | proportional | yes |
  | Geist | 0.530 | 1.038 | 1.005 | proportional | yes |
  | Lexend | 0.525 | 1.051 | 1.000 | proportional | **no** |
  | Public Sans | 0.517 | 1.042 | 0.950 | proportional | yes |
  | Source Sans 3 | 0.486 | 0.943 | 1.024 | **tabular** | no (not needed) |
  | JetBrains Mono | 0.550 | 1.020 | 1.020 | monospace | n/a |
  | IBM Plex Mono | 0.516 | 1.075 | 1.025 | monospace | n/a |

- The Fontsource/Google-served Inter file exposes only `calt, dnom, frac, numr, pnum, tnum` (plus `aalt`/`ccmp`/`locl`). Inter's stylistic sets and character variants (e.g. slashed zero, `ss01`, `cv*`) are **absent** from the served file (computed) — [Fontsource CDN inter latin-400](https://cdn.jsdelivr.net/fontsource/fonts/inter@latest/latin-400-normal.woff)
- Vietnamese stacks two diacritics. Google's font guide treats stacked marks as a special case for adjustment. Type designers on TypeDrawers note that many fonts let Vietnamese accents rise above the font's ascender metrics, and that setting Vietnamese usually needs extra leading — [Google Fonts guide: diacritics](https://googlefonts.github.io/gf-guide/diacritics.html); [TypeDrawers discussion](https://typedrawers.com/discussion/comment/29420). These are forum and guide statements, not measured norms.
- Hobday: use at most two typefaces, keep body text at 16px or more, and lower letter spacing and line height for large text while raising them for small text — [Hobday](https://anthonyhobday.com/sideprojects/saferules/)
- Linear pairs Inter Display for headings with Inter for UI — [Linear](https://linear.app/now/how-we-redesigned-the-linear-ui)

### Inferences
- **Option A, recommended: Inter Variable (UI, with opsz for headings) + JetBrains Mono Variable (ids, timestamps, numeric columns).** Reasons:
  - Inter has the highest x-height in the shortlist (0.546), which helps legibility when screenshots are scaled down.
  - Its `tnum` feature works for numbers set in the sans.
  - Its opsz axis gives a display cut at large sizes within one family.
  - Both fonts are variable, so each is one file per subset.
  - Caveat: Inter is the most common UI font. Distinctiveness must come from layout, scale contrast and color, not from the font.
- **Option B, local identity: Be Vietnam Pro (static) + JetBrains Mono.**
  - Be Vietnam Pro has proportional digits and no `tnum` in the served file, so `font-variant-numeric: tabular-nums` has no effect. Every timestamp, duration and score must use the mono.
  - Its stacked capitals reach 1.147 em, so headings need line-height of about 1.25 or more.
  - It ships as static weights, so each weight is a separate import.
- **Option C, minimal change: keep IBM Plex Sans (switch to the variable package) + IBM Plex Mono.** Digits are tabular by default and the wdth axis allows condensed labels in the 13.5 rem timeline label column. This option is the least "new".
- Geist (`geist` id) supports Vietnamese and has tnum, but it is the visual signature of Vercel and shadcn. Avoid it if the goal is "not template-looking". Plus Jakarta Sans has the tallest Vietnamese stacks (1.179 em) of the set.
- Practical CSS for all options:
  - `font-variant-numeric: tabular-nums` on time and score columns. This works for Inter, Manrope, Geist, Public Sans and Plus Jakarta Sans; Plex Sans and Source Sans 3 are already tabular.
  - Truncated single-line cells (`overflow:hidden; text-overflow:ellipsis`) with line-height below about 1.3 can clip Ễ/Ỗ in every font where Stack/em exceeds hhea asc (all except Source Sans 3 and JetBrains Mono). Give those cells line-height of 1.35 or more, or `padding-block`.
- Suggested scale at 1440×900:
  - 16 px body;
  - 14 px secondary text and table cells;
  - 12–13 px only for overlines and meta;
  - 20–24 px section titles;
  - about 28–32 px for the "caption" pull quote (Inter opsz is automatic with `font-optical-sizing:auto`).
  - The mono should sit 1 px smaller than the sans at the same role, because JetBrains Mono's x-height is 0.550.

### Gaps
- I did not verify Be Vietnam Pro's authorship or design history from a primary source.
- I did not check whether the full upstream Inter release (not the Fontsource/Google file) keeps `ss01`/`zero`/`cv*`. Self-hosting the upstream rsms/inter files would be needed to use them, and their license and packaging were not checked.
- Italic Vietnamese coverage and all weights other than 400 were not measured. The assumption that they match is unverified.

## 3. Color: OKLCH tokens, light/dark themes, semantic colors, contrast checking, and a 21-class categorical palette

### Takeaway
OKLCH, `light-dark()` and relative color syntax are all safe to use in a late-2026 Chromium/Firefox/Safari target. The current palette has measurable contrast failures:
- `--ink-faint` 3.30:1;
- `--signal` 2.34:1;
- `--rule-strong` 2.25:1 on the light paper.

Twenty-one categories cannot be made mutually distinct by color. Paul Tol puts the practical limit at nine, and my computed palette had near-identical pairs across families. Since the timeline already gives each class its own labelled lane, color should encode the **class family** (5–6 hues). Class identity comes from the lane label, optionally reinforced by a family icon.

### Cited Findings
- **Browser support for OKLCH:**
  - caniuse "LCH and Lab color values": Chrome/Edge 111, Safari 15, Firefox 113, about 95.3% global — [caniuse data](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/css-lch-lab.json)
  - MDN BCD lists `oklch()` for Chrome 111, Firefox 113, Safari 15.4 — [MDN BCD css/types/color](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/color.json)
- `light-dark()`: Chrome 123, Firefox 120, Safari 17.5; standard track, not experimental — [MDN BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/color.json)
- Relative color syntax: Chrome 131, Firefox 133, Safari 18, about 88.5% global — [caniuse data](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/css-relative-colors.json)
- Evil Martians, 2025-09-17, on OKLCH:
  - L is perceived lightness, so a hue change (e.g. an error variant) is less likely to break contrast;
  - palettes can be generated from fixed L/C formulas;
  - hover states can come from relative colors, e.g. `oklch(from var(--accent) calc(l + 0.1) c h)` (use numbers, since `%` doesn't work inside `calc()`);
  - caveats: gamut clipping can shift hue in Chrome/Safari, each hue has its own max chroma, and "Just OKLCH is not enough" for contrast, so check with APCA or WCAG;
  - tools: oklch.com, Huetone, culori, Color.js

  — [Evil Martians, OKLCH in CSS](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)
- Paul Tol's qualitative schemes:
  - bright: 7 colors;
  - high-contrast: 3;
  - vibrant: 7;
  - muted: 9 plus grey;
  - medium-contrast: 6;
  - dark: 11;
  - light: 9 (for filled cells, not lines);
  - pale: 7 (backgrounds behind black text).

  He suggests switching away from qualitative schemes "for more than nine distinct colours". Alternatives include banded schemes (12/16/20, not interpolated) and giving similar data types similar colors, or pale and bright versions of one hue. Yellow/green, blue/violet and cyan/pink/grey are the most problematic pairs for colour-blind readers. Hex values: bright #4477AA #EE6677 #228833 #CCBB44 #66CCEE #AA3377 #BBBBBB; muted #CC6677 #332288 #DDCC77 #117733 #88CCEE #882255 #44AA99 #999933 #AA4499 — [Paul Tol, Colour schemes](https://sronpersonalpages.nl/~pault/)
- IBM Carbon's categorical palette has 14 colors that must be applied in a fixed order chosen to maximize contrast between neighbors. The page gives no guidance for more categories and does not state a background-contrast requirement — [Carbon data-viz palettes](https://carbondesignsystem.com/data-visualization/color-palettes/)
- Nature's figure guide recommends an accessible palette (Wong 2011), checking combinations under a colour-blindness filter, and **avoiding coloured text**: use keylines or colored boxes with black text in legends — [Nature research figure guide](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/)
- The current class colors use golden-angle hues by taxonomy index (`hue = index × 137.508`, `oklch(L% 0.14 hue)` with lightness alternating over three steps). Related classes (birds vs crows/seagulls) therefore get unrelated hues — [services/frontend/src/lib/timeline.ts](../../services/frontend/src/lib/timeline.ts)
- **Computed WCAG contrast of current light tokens on `--paper` `oklch(96.5% .012 85)`:**

  | Token | Contrast | Verdict |
  |---|---|---|
  | ink | 14.91 | |
  | ink-soft | 6.75 | |
  | ink-faint | **3.30** | fails 4.5:1 for body text |
  | rule | 1.38 | |
  | rule-strong | **2.25** | fails 3:1 if used as a control boundary |
  | signal | **2.34** | fails 3:1 as a non-text indicator |
  | signal-ink | 9.36 | |
  | ok | 3.67 | |
  | warn | 3.53 | |

  On the dark theme, ink-faint is 4.22 and rule-strong 2.33. Token values from [tokens.css](../../services/frontend/src/styles/tokens.css); ratio formula per [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (1.4.3 and 1.4.11 thresholds 4.5:1 and 3:1; not re-fetched this session).
- **Computed proposal, neutrals and semantics.** Light values are on `oklch(0.985 0.004 250)`; dark values are on `oklch(0.205 0.010 250)`.

  Light theme:

  | Role | Value | Hex | Contrast |
  |---|---|---|---|
  | text-1 | `oklch(.21 .012 250)` | #14191e | 16.96 |
  | text-2 | `oklch(.45 .012 250)` | #50565c | 7.12 |
  | text-3 (minimum for small text) | `oklch(.54 .012 250)` | #6a6f76 | 4.84 |
  | border-strong / control outline | `oklch(.62 .01 250)` | #82878c | 3.49 |
  | decorative border | `oklch(.80 .008 250)` | #babec3 | 1.79 (non-essential lines only) |
  | accent | `oklch(.52 .17 255)` | #0267c7 | 5.36 |
  | ok | `oklch(.52 .13 150)` | #1d7d3e | 4.97 |
  | warn | `oklch(.56 .14 65)` | #a56205 | 4.61 |
  | error | `oklch(.53 .19 27)` | #c22826 | 5.58 |

  Dark theme:

  | Role | Value | Hex | Contrast |
  |---|---|---|---|
  | text-1 | `oklch(.95 .006 250)` | | 15.48 |
  | text-2 | `oklch(.76 .01 250)` | | 8.35 |
  | text-3 | `oklch(.66 .01 250)` | | 5.76 |
  | border-strong | `oklch(.50 .01 250)` | | 2.99 (raise to about .52 to clear 3:1) |
  | accent | `oklch(.72 .14 255)` | | 7.21 |
  | ok | `oklch(.75 .15 150)` | | 8.53 |
  | warn | `oklch(.80 .14 75)` | | 9.41 |
  | error | `oklch(.70 .17 25)` | | 6.21 |

  These are my own computations, not from a cited palette.
- **Computed family palette experiment.** I assigned 21 classes to 5 families:
  - biophony 6 at hue 150;
  - human 2 at hue 320;
  - transport 6 at hue 250;
  - machinery 3 at hue 70;
  - signals/impulsive 4 at hue 25.

  Members got hue offsets of ±7–35° and L alternating 0.52/0.58/0.66, at C 0.16 gamut-mapped. Results:
  - L 0.52–0.58 swatches reached 3.0–5.7:1 on both the light and the dark background above. L 0.66 swatches fell to 2.8–3.2:1 on the light background.
  - Within-family minimum ΔE_OK was 0.073–0.111.
  - **Cross-family collisions:** lawn_mower (machinery, h 48) vs thunder_fireworks_gunshot (signals, h 52) gave ΔE_OK = 0.015. Under simulated deuteranopia (Machado 2009 matrix) the closest pair fell to 0.002, effectively identical.

  This confirms that 21 hue-distinct colors are not achievable (computed; script in session scratchpad).

### Inferences
- Token architecture:
  - Keep OKLCH and define tokens once with `light-dark()`, e.g. `--surface-1: light-dark(oklch(.985 .004 250), oklch(.205 .01 250))`.
  - Let `:root{color-scheme: light dark}` follow the OS, and let a toggle set `:root[data-theme=dark]{color-scheme: dark}` (and vice versa) so `light-dark()` follows the choice.
  - Persist the choice in `localStorage` inside try/catch.
  - Use relative colors (`oklch(from var(--accent) calc(l - .06) c h)`) for hover/active instead of separate tokens.
- Structure neutrals like Radix/Geist: 2 app backgrounds, 3 component-state backgrounds, 3 border strengths, 2–3 text levels. Use a single cool hue (250) with very low chroma (0.004–0.012), and don't mix warm and cool neutrals (Hobday).
- Semantic colors with fixed meanings:
  - accent = interactive/selected;
  - ok = processing done / model official;
  - warn = demo or unofficial model;
  - error;
  - an "exact match" vs "near miss" pair for RAG results.

  Exact match should be a solid accent-family badge with a text label ("khớp"). Near miss should be an outlined/hatched badge with its own label ("gần khớp"). Never rely on hue alone.
- Class colors:
  - Color = family (5–6 hues, one per family, roughly Tol "muted/bright"-like spacing). Within a family, vary L in 2–3 steps.
  - Keep event bars at L of about 0.52–0.60 so one set passes 3:1 on both themes (computed). In the dark theme, add a 1px lighter top edge if needed.
  - Lane labels (text in ink color, not colored text, per Nature's guidance) carry the class identity.
  - In legends, use colored swatches plus black text.
- Verify every token pair automatically:
  - a unit test that parses `tokens.css` and asserts the WCAG ratio using culori 4.0.2 MIT ([npm](https://registry.npmjs.org/culori/latest)) or colorjs.io 0.7.1 MIT ([npm](https://registry.npmjs.org/colorjs.io/latest));
  - axe for the rendered page (Q8).

### Gaps
- APCA values for the proposed tokens were not computed. apcach 0.6.4 MIT is available on [npm](https://registry.npmjs.org/apcach/latest) if APCA reporting is wanted.
- The family grouping (biophony/human/transport/machinery/signals) is my proposal. It is not taken from the project taxonomy, which has no family field ([ml/configs/taxonomy.yaml](../../ml/configs/taxonomy.yaml)). The project owner must approve it.
- I could not reach Paul Tol's old URL (personal.sron.nl). The cited page is the moved site.

## 4. Component approach: hand-rolled CSS vs headless primitives vs shadcn/ui + Tailwind v4

### Takeaway
For a small app with about 600 lines of CSS and an explicit "no template look" rule, the best fit is to keep hand-rolled CSS with tokens. Add one headless library only for the widgets whose accessibility is hard to hand-roll: Popover/Tooltip, ComboBox/Select for the 21-class filter, removable filter chips (TagGroup), and Toast. In late 2026 the credible headless choices are Base UI 1.x (now shadcn's default base) and React Aria Components (strongest documented accessibility testing). Radix is still supported but no longer the default. shadcn + Tailwind v4 would mean rewriting all CSS into the exact look the owner wants to avoid.

### Cited Findings
- **Versions and licenses** from the npm registry on 2026-12-01; gzip sizes are whole-package figures from Bundlephobia (not tree-shaken).

  | Package | Latest | Published | License | Gzip (whole package) |
  |---|---|---|---|---|
  | `radix-ui` | 1.8.1 | 2026-10-12 | MIT | — |
  | `@radix-ui/react-tabs` | 1.2.1 | | MIT | 8.9 kB |
  | `@radix-ui/react-popover` | 1.3.1 | | MIT | 23.5 kB |
  | `@base-ui/react` | 1.9.0 | 2026-10-09 (1.0.0 on 2025-12-11) | MIT | 166 kB |
  | `react-aria-components` | 1.22.1 | 2026-10-09 (1.0.0 on 2023-12-20) | Apache-2.0 | 279 kB |
  | `@ark-ui/react` | 5.40.1 | | MIT | 298 kB |
  | `shadcn` CLI | 4.23.1 | | MIT | — |
  | `tailwindcss` | 4.3.5 | 2026-11-06 (4.0.0 on 2025-01-21) | MIT | — |
  | `sonner` (toast) | 2.0.8 | | MIT | 9.4 kB |
  | `cmdk` (command palette) | 1.1.1 | | MIT | 16.7 kB |

  Sources: [radix-ui](https://registry.npmjs.org/radix-ui), [@base-ui/react](https://registry.npmjs.org/@base-ui/react), [react-aria-components](https://registry.npmjs.org/react-aria-components), [@ark-ui/react](https://registry.npmjs.org/@ark-ui/react/latest), [shadcn](https://registry.npmjs.org/shadcn/latest), [tailwindcss](https://registry.npmjs.org/tailwindcss), [sonner](https://registry.npmjs.org/sonner/latest), [cmdk](https://registry.npmjs.org/cmdk/latest); sizes via [Bundlephobia API](https://bundlephobia.com/api/size?package=react-aria-components@1.22.1).
- The old package name `@base-ui-components/react` stopped at 1.0.0-rc.0 and the library moved to `@base-ui/react` — [npm](https://registry.npmjs.org/@base-ui-components/react/latest)
- shadcn/ui changelog, July 2026:
  - "Base UI is the default component library in shadcn/ui".
  - "Radix is not being deprecated", and new components ship for both libraries.
  - `-b radix` keeps the Radix path, and "You do not need to migrate".

  — [shadcn changelog 2026-07 Base UI default](https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default). A separate July 2026 entry adds React Aria as a first-class base. This is known from the search result title [2026-07-react-aria](https://ui.shadcn.com/docs/changelog/2026-07-react-aria) only; the page was not fetched.
- Base UI styling:
  - components are unstyled and ship no CSS;
  - `className` can be a function of state;
  - state is exposed as data attributes (e.g. `data-checked`, `data-highlighted`, `data-pressed`, `data-starting-style`/`data-ending-style` for enter/exit animation);
  - CSS variables such as `--available-height` and `--anchor-width` on popups;
  - works with plain CSS, CSS Modules, Tailwind or CSS-in-JS.

  The styling page makes no accessibility claims — [Base UI styling handbook](https://base-ui.com/react/handbook/styling)
- React Aria:
  - "style-free out of the box";
  - over 50 components;
  - semantics and keyboard behavior follow the W3C ARIA Authoring Practices;
  - tested with many screen readers and devices;
  - adaptive interactions (no sticky hover on touch, press cancel on drag-off, long press, typeahead);
  - data attributes such as `data-pressed`/`data-selected`;
  - a Tailwind plugin for states;
  - i18n in 30+ languages with RTL. Vietnamese is not named.

  — [React Aria](https://react-aria.adobe.com/)
- A third-party write-up and the npm data both place Base UI 1.0 in December 2025. A DEV Community post says February 2026, which conflicts with npm (`1.0.0` published 2025-12-11) — [search summary of OpenReplay/DEV posts](https://blog.openreplay.com/shadcn-ui-radix-base-ui-switch/); [npm time data](https://registry.npmjs.org/@base-ui/react)

### Inferences
- **Hand-rolled + tokens (keep):**
  - zero dependency cost, total visual control, nothing to fight;
  - but Popover, Combobox, Tooltip and Toast need APG-correct keyboard, focus and ARIA behavior, which is easy to get subtly wrong.

  Good for: layout, buttons, upload dropzone, timeline, recording list, tabs (simple enough to hand-roll with roving tabindex).
- **Add React Aria Components (preferred if accessibility evidence matters for the thesis):** use `ComboBox` (class filter), `TagGroup` (removable chips, replacing the current filter chips), `Tooltip` (event hover on the timeline), `Popover`, `ToggleButtonGroup` (EN/VI, theme), and `Dialog` (event detail). Import per component. The 279 kB whole-package figure is not what ships after tree-shaking, but the real per-component cost was not measured.
- **Base UI alternative:** a similar set, with a smaller dependency count (5 deps vs RAC's 8, per npm) and current momentum (shadcn default). Its accessibility claims were not verified in this session.
- **Radix:** still fine and the smallest per primitive (Tabs 8.9 kB, Popover 23.5 kB gz), but no longer where the shadcn ecosystem's attention is.
- **Ark UI:** the largest whole-package size. It brings Zag state machines, which this app does not need.
- **shadcn/ui + Tailwind v4:** fast to build, but its default look is the "generic template" the owner bans. It would also replace the existing token CSS. It works offline (code is copied at build time), but this is not recommended here.
- **Widgets worth adding:** ComboBox/Select (filter of 21 classes with VI labels), TagGroup or chips, Tooltip (event details on bars), Toast (upload/analysis finished, via a polite live region), and ToggleGroup (theme, caption language). Dialog/Drawer only for mobile rail. A command palette (cmdk) is optional, because search already has a visible input.
- All candidates are npm packages bundled by Vite at build time, so the offline Docker constraint has no effect on the choice.

### Gaps
- I did not measure tree-shaken bundle sizes for single components (e.g. RAC ComboBox alone, Base UI Popover alone). A local `vite build` with each candidate would settle it.
- I did not verify whether RAC's built-in strings include Vietnamese (e.g. "Remove" on tags, "Show suggestions" on ComboBox). If not, they must be passed as `aria-label`s.

## 5. Icons: lucide-react vs Phosphor vs Tabler, and per-sound-class icons

### Takeaway
lucide-react is the most actively maintained choice. It is ISC licensed, at 1.85.0 published the day of research, with 2,169 icons. Tabler has the widest coverage (5,525 outline icons, MIT) and is the only set with lawn-mower and wind-turbine glyphs. Phosphor's React package has not been published since May 2025. No set covers all 21 classes cleanly. Several classes are merged ("thunder/fireworks/gunshot", "lawn mower/brush cutter/olive shaker"), and an icon showing one member would assert a subclass the system did not detect. Use ~5–6 family icons, plus at most a few unambiguous class icons.

### Cited Findings
- `lucide-react` 1.85.0, ISC, published 2026-12-01; 1.0.0 was published 2026-03-23 — [npm](https://registry.npmjs.org/lucide-react). The lucide-static 1.85.0 tag list has 2,169 icon names — [lucide-static tags.json](https://unpkg.com/lucide-static@latest/tags.json)
- `@phosphor-icons/react` 2.1.10, MIT, last published 2025-05-22; `@phosphor-icons/core` 2.1.1 has 1,512 regular icons — [npm](https://registry.npmjs.org/@phosphor-icons/react); [jsDelivr listing](https://data.jsdelivr.com/v1/packages/npm/@phosphor-icons/core@2.1.1?structure=flat)
- `@tabler/icons-react` 3.54.0, MIT; `@tabler/icons` 3.54.0 has 5,525 outline icons — [npm](https://registry.npmjs.org/@tabler/icons-react/latest); [jsDelivr listing](https://data.jsdelivr.com/v1/packages/npm/@tabler/icons@3.54.0?structure=flat)
- Name availability, checked against the three lists above; a dash means no match was found.

  | Class | Lucide | Phosphor | Tabler |
  |---|---|---|---|
  | bells | bell-ring | bell-ringing | bell-ringing |
  | birds | bird | bird | — (feather only) |
  | crows/seagulls/magpies | bird, feather | bird, feather | feather |
  | chicken_coop | egg (no chicken) | egg | egg |
  | cicadas_and_crickets | bug | cricket, bug | cricket, bug |
  | dog | dog, paw-print | dog | dog, paw |
  | cat | cat | cat | cat |
  | glass_breaking | glass-water, wine-off (no "shatter") | pint-glass | glass-off |
  | horn | megaphone | megaphone | speakerphone |
  | jet_aircrafts | plane | airplane | plane |
  | propeller_aircrafts | helicopter | drone (no helicopter) | helicopter, propeller |
  | lawn_mower/brush_cutter/olive_shaker | — | — | lawn-mower |
  | music | eighth-notes / half-note (no plain "music") | music-notes | music |
  | sirens_and_alarms | siren | siren | alarm, urgent (no siren) |
  | thunder/fireworks/gunshot | cloud-lightning, zap, party-popper | lightning, cloud-lightning | cloud-storm, bolt |
  | train | train-front | train | train |
  | vacuum/fan/hairdryer | fan | fan, hair-dryer | car-fan, propeller (no plain fan) |
  | vehicle_idling / pass_by | car, car-front, engine | car, car-profile | car |
  | voices | speech, mic-vocal | user-sound, microphone | voice, microphone |
  | wind_turbine (not in the 21 polyphonic classes) | wind | windmill | building-wind-turbine, windmill |
  | workshop | hammer, drill, anvil | hammer, wrench | hammer-drill, tools |

- The project rules forbid splitting the merged classes `sirens_and_alarms` and `thunder_fireworks_gunshot` by guesswork, and forbid captions that name subclasses as fact — [CLAUDE.md §5](../../CLAUDE.md)
- Hobday: lower the contrast of icons paired with text — [Hobday](https://anthonyhobday.com/sideprojects/saferules/)

### Inferences
- Use lucide-react for UI chrome icons (upload, search, play, timeline, sun/moon, chevrons). It has 0 deps and is tree-shaken per named import.
- For classes, prefer **family icons**: bird for biophony, speech/audio-lines for human, car for transport, fan/hammer for machinery, siren for signals. Use them in the lane label column at 16px with reduced contrast. Avoid per-class glyphs for merged classes. A gun or firework icon on `thunder_fireworks_gunshot`, or a lawn mower on the mower/cutter/shaker class, would make a claim the model cannot support.
- Do not mix icon sets. If Tabler's lawn-mower or wind-turbine is really needed, copying the single SVG (MIT) inline is cleaner than adding a second icon library.

### Gaps
- Exact per-icon byte sizes and the visual stroke consistency between sets were not measured.
- Lucide's apparent removal or rename of `music` was inferred from the 1.85.0 tag list only; the changelog was not read.

## 6. Motion: CSS vs Motion (motion.dev), View Transitions, skeletons/stagger, reduced motion

### Takeaway
This app needs only a few motions:
- panel and list enter;
- timeline bar reveal;
- skeletons while analysis runs;
- a theme cross-fade;
- detail transitions.

CSS transitions and animations plus React 19.3's `ViewTransition`, which is exported in the stable 19.3.1 build, cover all of these at zero added dependency cost. Single-document View Transitions are supported in all major engines (Firefox since 144). Motion 14.x is MIT and capable, but costs at least 43 kB for the full `motion` component, or about 5 kB + 24 kB with `LazyMotion`/`domAnimation`. Only adopt it for layout animations. Every path must honour `prefers-reduced-motion`; React's `ViewTransition` does not do this automatically.

### Cited Findings
- `motion` 14.14.0, MIT, published 2026-11-13. Major versions 12.0.0 (2025-01-20), 13.0.0 (2026-08-05) and 14.0.0 (2026-10-02). `framer-motion` is published in lockstep at 14.14.0 — [npm motion](https://registry.npmjs.org/motion); [npm framer-motion](https://registry.npmjs.org/framer-motion/latest)
- Motion bundle sizes per its docs:
  - the full `motion` component can't be tree-shaken below 43 kB;
  - `LazyMotion` + `m` is just over 5 kB initially;
  - `domAnimation` adds 24 kB and `domMax` 38 kB;
  - `useAnimate` mini is about 3.3 kB ("exclusively uses WAAPI for hardware accelerated animations"), hybrid 23 kB;
  - `useReducedMotion` is about 1 kB.

  — [Motion: Reduce bundle size](https://motion.dev/docs/react-reduce-bundle-size). Bundlephobia reports 64.3 kB gz for the whole package — [Bundlephobia](https://bundlephobia.com/api/size?package=motion@14.14.0)
- `MotionConfig reducedMotion="user"` follows the OS setting and disables transform and layout animations while keeping opacity and color. `"always"` and `"never"` override it. `useReducedMotion` enables custom fallbacks such as swapping movement for fades — [Motion accessibility](https://motion.dev/docs/react-accessibility)
- View Transitions API (single document): Chrome/Edge 111, Safari 18, Firefox 144, about 93.2% global. Cross-document is Chrome 126, Safari 18.2, not yet in Firefox — [caniuse view-transitions](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/view-transitions.json); [caniuse cross-document](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/cross-document-view-transitions.json)
- React 19.3.1's production build exports `ViewTransition`, `addTransitionType` and `Activity` as plain names, without an `unstable_` prefix (checked in the bundle) — [unpkg react@19.3.1 cjs/react.production.js](https://unpkg.com/react@19.3.1/cjs/react.production.js)
- React docs on `<ViewTransition>`:
  - it animates only updates inside `startTransition`, Suspense reveals, or `useDeferredValue`;
  - `enter`/`exit`/`update`/`share` props take "auto", "none", or class names;
  - React calls `startViewTransition` itself;
  - React does **not** disable animations for reduced-motion users, so a `prefers-reduced-motion` query is needed.

  — [react.dev ViewTransition](https://react.dev/reference/react/ViewTransition). The page itself does not state stability; the stable export above is from the bundle check.

### Inferences
- The owner's brief and global rules require animating only compositor-friendly properties: transform, opacity, clip-path, and filter sparingly. Width/height/top/left/margin must not be animated, and motion must clarify flow. This constraint comes from the brief, not from an external source. The vocabulary below respects it.
- Recommended motion vocabulary in pure CSS, using `--duration-fast: 140ms` / `--duration: 220ms` and the existing `--ease-out: cubic-bezier(.16,1,.3,1)`:
  - **Event bars reveal:** `clip-path: inset(0 100% 0 0)` → `inset(0)`, staggered per lane with `animation-delay: calc(var(--i) * 30ms)` and capped at about 8 steps. Clip-path is compositor-friendly and reads as "time sweeping left to right", which fits a timeline.
  - **Skeleton** while `analyze` runs: a shimmer done with `transform: translateX` on a pseudo-element, not with `background-position`. Pair it with `role="status"` text ("Đang phân tích…").
  - **Theme toggle and recording switch:** wrap in `startTransition` under `<ViewTransition>` for a cross-fade. Browsers without support simply skip the animation.
  - **Search results:** fade or translate on enter (≤ 8 px). Keep the result count in a live region.
- Reduced motion:
  - `@media (prefers-reduced-motion: reduce)` sets durations to about 0.01 ms for transforms, keeps opacity fades, and disables `::view-transition-*` animations.
  - Skeletons become a static tint.
- Only adopt Motion if shared-element or layout animation (e.g. a result card expanding into the recording view) becomes a requirement. In that case use `LazyMotion` + `m` + `domAnimation` (about 29 kB) with `MotionConfig reducedMotion="user"`.

### Gaps
- `@starting-style` (CSS entry animations) support was not checked in this session.
- Interplay between TanStack Query's suspense or non-suspense mode and `ViewTransition` triggers was not tested.
- I found no external source in this session for "animate only compositor-friendly properties"; it is stated here as the owner's own rule.

## 7. Layout for a 1440×900 demo, responsive to about 375 px

### Takeaway
Use an "inverted-L" app shell, the pattern Linear documents:
- a persistent left rail with the recordings library and an upload button;
- a slim top bar holding a global search input (with ⌘K focus as a shortcut), the model/status badge and the theme/language toggles;
- a main workspace for the selected recording: header, then timeline (hero), then grounded caption, with a search-results pane as a switchable split or tab.

Use container queries rather than viewport breakpoints for the panes. Below about 760 px the rail becomes a drawer and the timeline scrolls horizontally with sticky lane labels.

### Cited Findings
- Linear concentrated its redesign on the global "inverted L-shape" chrome around the main view: sidebar, tabs and headers aligned to reduce noise. It also used split and fullscreen display modes and side panels for metadata — [Linear](https://linear.app/now/how-we-redesigned-the-linear-ui)
- CSS Container Queries (size): Chrome 106, Firefox 110, Safari 16, about 96% global. `:has()`: Chrome 105, Firefox 121, Safari 15.4. CSS nesting: Chrome 120, Firefox 117, Safari 17.2. `text-wrap: balance`: Chrome 130, Firefox 121, Safari 17.5 — [caniuse container-queries](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/css-container-queries.json); [has](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/css-has.json); [nesting](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/css-nesting.json); [text-wrap-balance](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/css-text-wrap-balance.json)
- The current timeline reserves a lane-label column of 13.5 rem (`--lane-label`) and renders one lane per class, with a color swatch per lane — [tokens.css](../../services/frontend/src/styles/tokens.css); [Timeline.tsx](../../services/frontend/src/components/Timeline.tsx)
- The current component set is UploadPanel, RecordingList, RecordingView, Timeline, CaptionView, SearchPanel and StatusBar — [services/frontend/src/components/](../../services/frontend/src/components/)
- Hobday: if using a horizontal grid, use 12 columns, and make outer padding at least as large as inner padding — [Hobday](https://anthonyhobday.com/sideprojects/saferules/)

### Inferences
- Desktop grid at 1440 px:
  - rail 280–300 px (search box for the library, a recordings list with mono ids plus duration and event count, an upload drop target at the top);
  - workspace about 1100 px.
  - Inside the workspace: a recording header (name, duration, analyzed time, official/demo model badge), the timeline with a time ruler, playhead synced to the audio element and lanes, a caption card (EN/VI toggle, evidence spans linking to timeline segments), then "Tìm trong kho lưu trữ" as a second tab or a right split (about 420 px) showing ranked results with exact-match / near-miss badges and time spans.
- Search is a core RAG feature, so keep a visible search field. ⌘K should only focus it, not hide it in a modal palette.
- 375 px behavior:
  - the rail moves into a Drawer (Dialog) opened from the top bar;
  - the lane label column shrinks to about 7 rem with icon + truncated label (keep line-height ≥ 1.35 for diacritics);
  - the timeline track scrolls horizontally inside its container with `position: sticky` labels;
  - search results stack under the caption.
- Use `@container` on workspace panes so the same component adapts whether it sits in the right split or full width.

### Gaps
- No user testing or analytics exist to choose between the split view and tabs. This is a judgment call.
- Raycast, Arc and Observable shell patterns were not verified, because their sources were not fetched.

## 8. Accessibility checklist (WCAG 2.2 AA) and automated verification

### Takeaway
The app-relevant WCAG 2.2 AA items:
- 1.4.3 / 1.4.11 contrast (4.5:1 text, 3:1 UI and graphics);
- 2.4.7 focus visible, plus 2.4.11 Focus Not Obscured (new in 2.2);
- 2.5.8 target size, 24×24 CSS px or spaced;
- 2.5.7 dragging alternatives (timeline scrubbing and upload drag-drop need click equivalents);
- 4.1.3 status messages for async results (upload, analysis, search result counts) via `role="status"`/`alert`.

Automate with `@axe-core/playwright` 4.14.1 using WCAG A/AA tags. Add a token-contrast unit test and manual keyboard and screen-reader passes, because axe catches only part of the issues.

### Cited Findings
- New in WCAG 2.2:
  - 2.4.11 Focus Not Obscured (Minimum), AA;
  - 2.4.12 (Enhanced), AAA;
  - 2.4.13 Focus Appearance, AAA (minimum size and 3:1 change contrast);
  - 2.5.7 Dragging Movements, AA (single-pointer alternative);
  - 2.5.8 Target Size (Minimum), AA;
  - 3.2.6 Consistent Help, A;
  - 3.3.7 Redundant Entry, A;
  - 3.3.8 Accessible Authentication (Minimum), AA;
  - 4.1.1 Parsing removed as obsolete.

  — [W3C, What's new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
- 2.5.8: targets at least 24×24 CSS px. Smaller targets pass if 24 px-diameter circles centered on them don't intersect other targets or circles. Other exceptions: equivalent control, inline in text, user-agent control, essential — [Understanding 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- 4.1.3 Status Messages (AA):
  - status must be programmatically determinable without receiving focus;
  - examples: "18 results returned", "No results returned", "Searching…", progress and busy indicators, inline error text, success confirmations;
  - techniques: `role="status"` (ARIA22) for results and success, `role="alert"` (ARIA19) for errors, and `role="log"` or live regions for progress (ARIA23/ARIA25);
  - avoid `assertive` / `alert` for non-urgent content.

  — [Understanding 4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
- Playwright + axe:
  - `new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze()`;
  - `include()` to scope, after opening revealed UI and waiting for it;
  - `exclude()` (skips descendants and all rules, so avoid it on big components) and `disableRules()` for known issues;
  - shared configuration through a `base.extend()` fixture;
  - attach the full JSON results;
  - snapshot only rule-id + selector fingerprints;
  - "Automated accessibility tests can detect some common accessibility problems", so pair them with manual testing.

  — [Playwright accessibility testing](https://playwright.dev/docs/accessibility-testing)
- `@axe-core/playwright` 4.14.1 and `axe-core` 4.14.1 are licensed MPL-2.0 — [npm](https://registry.npmjs.org/@axe-core/playwright/latest); [npm axe-core](https://registry.npmjs.org/axe-core/latest). The frontend already has `playwright` ^1.63.0 as a dev dependency — [package.json](../../services/frontend/package.json)
- Measured current contrast failures (Q3): ink-faint 3.30:1, signal 2.34:1, rule-strong 2.25:1 on the light paper — computed from [tokens.css](../../services/frontend/src/styles/tokens.css).

### Inferences
- Checklist for this app:
  - (a) Every interactive element is reachable and operable by keyboard: the rail list (arrow keys, Enter), timeline events (Tab to each bar or roving focus; Enter seeks audio), caption evidence links, filter chips (Backspace/Delete removes), and the upload dropzone (a real `<button>` / `<input type=file>`, not drag-only, per 2.5.7).
  - (b) A visible focus ring of 2px, `outline` in accent with 2px offset and ≥ 3:1 against adjacent surfaces. Sticky top bar and drawers must not cover the focused item (2.4.11); add `scroll-padding-top` equal to the top bar height.
  - (c) Targets ≥ 24 px, including timeline event bars. Short events can be visually thin but need a ≥ 24 px hit area via padding or a pseudo-element, or the 24 px spacing exception.
  - (d) Live regions:
    - upload/analysis progress uses `role="status"` with step text;
    - search uses "N kết quả" in `role="status"`;
    - errors use `role="alert"`;
    - toasts render into a polite region.
  - (e) Color is never the only cue: exact/near-match badges carry text, and event bars have lane labels.
  - (f) `lang="vi"` on the page and `lang="en"` on English captions, so screen readers switch pronunciation.
  - (g) `prefers-reduced-motion` handled as in Q6.
  - (h) Both themes pass the token contrast tests.
- Verification pipeline: Vitest test asserting token contrast (culori/colorjs) → Playwright E2E running axe on 4–5 states (empty, recording loaded, search results, error, dark theme) → manual NVDA + keyboard pass recorded in the thesis appendix.

### Gaps
- The WCAG 1.4.3 / 1.4.11 / 2.4.7 numeric thresholds are cited from the standard but were not re-fetched in this session.
- No source was found that specifies how axe's rule tags cover WCAG 2.2-only criteria (e.g. whether a `wcag22aa` tag exists in axe 4.14). This should be checked in the axe-core docs before configuring tags.

## 9. Screenshots for print: theme, font sizes, lines that survive scaling to 15.5 cm on A4

### Takeaway
A full 1440 px-wide screenshot scaled to 15.5 cm makes 1 CSS px about 0.31 pt. 16px body text then prints at about 4.9 pt, and 12–13 px meta text at about 3.7–4.0 pt, which is below Nature's 5 pt floor for figure text. Use the **light theme**. Capture **cropped panels or a narrower viewport** (≤ 1280 px) at **deviceScaleFactor 2**. Avoid low-contrast greys and 1px hairlines as the only separators, and prefer surface fills.

### Cited Findings
- Nature's figure specification:
  - text 5–7 pt ("maximum text size for all other text is 7-pt and the minimum is 5-pt"), panel labels 8 pt bold;
  - accessible palette, contrast checked under a colour-blindness filter;
  - avoid coloured text, using keylines or colored boxes with black text in legends.

  — [Nature research figure guide](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/)
- The project's printed charts are drawn at 15.5 cm width in Times New Roman with decimal commas, so screenshots will sit next to them in the same report — [CLAUDE.md §3, 28/11 entry](../../CLAUDE.md)
- The current type tokens are `--text-xs` 0.75 rem (12 px), `--text-sm` 0.8125 rem (13 px) and `--text-base` 15–16 px — [tokens.css](../../services/frontend/src/styles/tokens.css)

### Inferences
- **Computed scaling** (1 pt = 0.3528 mm; figure width 155 mm):

  | Captured width | pt per CSS px | 12 px text | 13 px | 14 px | 16 px |
  |---|---|---|---|---|---|
  | 1440 px | 0.305 | 3.7 pt | 4.0 pt | 4.3 pt | 4.9 pt |
  | 1280 px | 0.343 | 4.1 pt | 4.5 pt | 4.8 pt | 5.5 pt |
  | 1024 px | 0.429 | 5.1 pt | 5.6 pt | 6.0 pt | 6.9 pt |
  | 900 px (cropped panel) | 0.488 | 5.9 pt | 6.3 pt | 6.8 pt | 7.8 pt |

  A 1px line at 1440 px becomes about 0.108 mm (0.31 pt).
- Recommendations for report figures:
  1. Light theme only, since dark UI screenshots print as heavy ink blocks and lose grey steps.
  2. Use one full-app overview figure at 1280×800, accepting about 5.5 pt body text as an "overview" figure. Use detail figures cropped to a single panel (timeline, caption, search results) at ≤ 900 px wide so text lands at 6–8 pt.
  3. Set Playwright `deviceScaleFactor: 2` so glyphs and diacritics stay crisp after Word downsampling.
  4. Minimum UI text in captured regions is 13 px. Secondary text should be at least text-3, around 4.8:1 (computed proposal), not lighter.
  5. Separate regions with surface fills (ΔL ≈ 0.015–0.03) plus at most one border level. Avoid relying on decorative 1.79:1 hairlines, which will likely vanish in print. This is an inference: no printer-test source was found.
  6. Event bars use mid-lightness family colors (L ≈ 0.52–0.60) with ink-colored labels outside the bars, matching Nature's "no coloured text" advice.
  7. Optionally add a `?print=1` or `data-capture` mode that bumps `--text-*` by about 1 step and hides interactive chrome (toasts, hover states) for deterministic screenshots.

### Gaps
- I found no authoritative minimum line weight for printed hairlines in this session. The 0.31 pt figure is computed, and whether a light-grey 0.31 pt line survives the user's printer is untested.
- No print test of actual screenshots was performed. The thesis report's own figure-text convention (e.g. a minimum pt size required by the faculty template) was not checked against the faculty's style guide in this session.

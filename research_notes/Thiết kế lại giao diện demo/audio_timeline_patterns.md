# UI/UX patterns for visualizing sound event detection (SED) results: event timelines, waveforms, spectrograms, playback sync

Research date: 2026-12-01. Library facts (versions, licenses, release dates, bundle sizes) were read from the npm registry with `npm view`, and from the npm tarballs unpacked into a scratch folder (type definitions, README, dist files). The gzip sizes are my own measurement (`gzip -9` of the shipped dist file). They are approximate and not bundlephobia numbers. Web sources were fetched on the same day unless marked "search snippet only".

Project baseline (read from the repo, not from the web): `services/frontend/src/components/Timeline.tsx` (73 lines) already draws one lane per class, with a colour swatch (`taxonomy.color`), a `title` tooltip holding onset–offset and score, a `role="group"` wrapper, and an `aria-hidden` playhead layer. Dependencies are React 19.3, TanStack Query and IBM Plex fonts, with no UI or audio library. The 21 SED classes are the `polyphonic` entries of `ml/configs/taxonomy.yaml`; `wind_turbine` is the only non-polyphonic class. The report charts already use a Paul Tol palette with double encoding (`scripts/gon_chart_style.py`).

## Q1. How do established tools present polyphonic labelled events over time, and what do they do well?

### Takeaway
Mature tools share one skeleton:
- an audio pane (waveform and/or spectrogram);
- annotation layers on the same time axis, either overlaid on the pane or as lanes or tracks below it;
- an overview or navigator for long files;
- a tabular list of the same annotations, where clicking a row seeks or plays.

sed_vis (the DCASE visualizer) is the closest precedent for this thesis. It has a zoom selector, a spectrogram or waveform pane and an event roll; you click an event to play it, an indicator follows playback, and a "publication mode" exists for figures. No tool I checked documents overlap stacking inside a single class lane. Overlap between classes is handled by giving each class or layer its own row.

### Cited Findings
- **sed_vis** (Toni Heittola, TUT-ARG):
  - Python/matplotlib toolbox that shows an **event roll** for reference annotations and/or system output, alongside the audio signal.
  - Several named event lists (e.g. reference vs. system) can be shown together.
  - The interactive window has three panels: a **selector for zooming**, a **spectrogram or time-domain view**, and the **event roll**.
  - **Clicking an event plays it back**, and an **indicator bar follows the events during playback**.
  - Options: show only selected labels; merge events separated by a small gap.
  - **"Publication mode"** removes the playback buttons, tightens the layout, enlarges fonts and saves SVG.
  - Also has a `VideoGenerator` for SED/tagging/captioning demo videos.
  - MIT licence. The page shows 84 commits and no release dates, so maintenance status is unclear.
  - Source: [sed_vis GitHub](https://github.com/TUT-ARG/sed_vis)
- **Audacity label tracks** ([Audacity manual – Label Tracks](https://manual.audacityteam.org/man/label_tracks.html)):
  - Label tracks sit as separate tracks aligned with the audio.
  - Point labels have a circle handle. Region labels have chevron handles and a central drag-bar; "a point label is just a region label with the same start and end".
  - Keyboard: **Tab / Shift+Tab** open the next/previous label; **Alt+Right/Left** move the cursor or selection to the next/previous label, and during playback they **restart playback at that label**.
  - A **Label Editor** shows the labels as a table where "each row represents a single individual label", which is a tabular equivalent of the track.
  - The manual does not describe how overlapping labels are drawn.
- **Sonic Visualiser** ([reference manual 4.1](https://sonicvisualiser.org/doc/reference/4.1/en)):
  - Layers are "stacked on top of one another like layers in a graphics application", e.g. a spectrogram at the back with annotation layers drawn over it.
  - Layers on a pane **share the time-axis zoom and alignment** but may have different y scales.
  - A small **overview waveform** sits at the bottom. Dragging it scrolls all panes **without moving the playback position**; double-clicking it **jumps playback** to that point.
  - Time Instants can be drawn as bars or as "Segmentation", which shades the gaps between instants in alternating shades.
  - Follow-playback modes: **Page** (the pane pages when the cursor reaches its edge), **Scroll** (scrolls continuously), or neither.
  - The manual does not explain how overlapping regions are drawn.
- **Label Studio Audio tag** ([Label Studio docs – Audio](https://labelstud.io/tags/audio)):
  - Shows a waveform, plus an optional spectrogram (`spectrogram`, default `false`).
  - Zoom `defaultzoom` 1–1500; speed `defaultspeed` 0.5–2; a single `hotkey` for play/pause.
  - `splitchannels` draws channels separately; the docs warn it "requires more memory".
  - Regions are stored with start/end, a channel number and labels.
  - The docs do not describe region colours or overlap stacking.
- **BirdNET-Go** ([BirdNET-Go GitHub](https://github.com/tphakala/birdnet-go)):
  - Svelte 5 + TypeScript PWA with a customizable dashboard and a "Currently Hearing" card.
  - Detection review runs "on one page with species correction, alternate predictions, keyboard shortcuts".
  - Other features: "detection heatmaps", live spectrograms for active streams, and per-classifier confidence values in the Detection Details view.
  - Licence CC BY-NC-SA 4.0.
- **Raven (Cornell)**:
  - Raven **selection tables** are spreadsheets of the time (and frequency) locations of sounds, saved as .txt ([Rraven vignette, CRAN](https://cran.r-project.org/web/packages/Rraven/vignettes/Rraven.html)).
  - In Raven Expedition, a popup text field annotates a committed selection, and a "Wave and Spectrogram View" button shows the sound inside a selected event box ([Cornell – Getting started with Raven Expedition](https://www.birds.cornell.edu/ccb/getting-started-with-raven-expedition), search snippet only).
  - Cornell says it will eventually stop selling and supporting Raven Pro in favour of the Workbench apps ([Cornell Raven page](https://www.birds.cornell.edu/ccb/raven-pro), search snippet only; a direct fetch returned HTTP 403).
- **CrowdCurio Audio Annotator** (MIT): a browser annotation tool with invisible, spectrogram and waveform modes, built for the Cartwright et al. study ([audio-annotator GitHub](https://github.com/CrowdCurio/audio-annotator), via search).
- **Commercial noise-monitoring portals** (search snippets only; vendor marketing and workshop papers, not verified in depth):
  - Munisense marks noise events on the level graph, with hover details; events are labelled or unlabelled ([Munisense help](https://munisense.zendesk.com/hc/en-us/articles/11226417445916)).
  - SiteHive's "Explain Events" dialog shows the audio clip plus classifier labels, each with a confidence % ([SiteHive help](https://help.sitehive.co/articles/124490-audio-classifier)).
  - A 2023 paper uses a bottom interactive timeline showing when the pointed event occurs ([SCITEPRESS 2023](https://www.scitepress.org/Papers/2023/118953/118953.pdf)).
  - Soft dB offers histograms, spectral analysis and audio playback ([Soft dB](https://www.softdb.com/monitoring/web-platform/)).
- **Peaks.js** (BBC/Chris Needham): two coordinated views, a **zoomview** and an **overview**; "point or segment markers"; "mouse, touch, scroll wheel, and keyboard interaction" (README in the [peaks.js 4.0.0 npm package](https://www.npmjs.com/package/peaks.js)).

### Inferences
- The proven layout for this demo is a **stacked, shared-x-axis column** (top to bottom):
  1. compact overview strip, covering the whole recording, with a viewport box;
  2. detail pane with the waveform, plus an optional spectrogram toggle;
  3. **one lane per class that actually occurs** (sorted by family, then by first onset);
  4. time ruler;
  5. event table.
  This merges sed_vis (event roll under the signal), Sonic Visualiser (shared zoom, overview at the bottom) and Audacity (labels as tracks plus a label editor table).
- Overlap within one class is rare in DataSED polyphonic labels, but it does occur in predictions before merging. A lane can draw overlapping same-class boxes as semi-transparent fills with distinct outlines; with merged boxes, a lane-per-class layout makes cross-class overlap legible without any stacking.
- Lane labels should be full Vietnamese class names on the left, in a fixed-width gutter with wrap or ellipsis plus a tooltip. Never shrink them to "tiny truncated labels". A family header row (e.g. "Giao thông") can save width.
- Borrow sed_vis's **publication mode** as a "Chế độ in / ảnh chụp" toggle: hide the controls, enlarge fonts, show every label in full, use a light theme and fixed 1440 px width. This targets the A4 thesis screenshots.
- Borrow the Audacity/Sonic Visualiser interaction set:
  - click an event to seek (and optionally play just that event);
  - double-click the overview to jump;
  - Alt+←/→ (or `[` / `]`) to jump to the previous/next event;
  - a follow-playback mode of "page" rather than continuous scroll (calmer, and better for reduced motion).

### Gaps
- Praat TextGrid tiers, ELAN tiers, iZotope RX spectral view, Edge Impulse data acquisition, DCASE baseline plots, Descript/Otter and YouTube chapters were **not researched** in this session; no verified claims about them are included.
- Sonic Visualiser's and Audacity's rendering of overlapping regions within one layer is undocumented in the pages read.
- The current Raven Pro version is unknown (the Cornell page returned 403).
- BirdNET-Go's heatmap layout is not described in its README.

## Q2. Waveform vs spectrogram vs both: which is more informative for environmental sounds, for lay viewers vs experts? How do tools render a compact overview plus a detailed lane view?

### Takeaway
The best empirical evidence (Cartwright et al., CSCW 2017) found that **spectrogram views led non-expert crowd workers to better annotations in less time** than waveforms or no visualization. A spectrogram is therefore not "experts only". The waveform remains the familiar navigation and overview affordance. The established pattern is a waveform overview or minimap plus a detail pane in which a spectrogram can be toggled on, with annotation lanes on the same time axis.

### Cited Findings
- Cartwright, Seals, Salamon, Williams, Mikloska, MacConnell, Law, Bello, Nov, "Seeing Sound: Investigating the Effects of Visualizations and Complexity on Crowdsourced Audio Annotations", PACM HCI 1 (CSCW), 2017, DOI 10.1145/3134664.
  - It compared waveform, spectrogram and no-visualization conditions.
  - Participants with spectrogram aids "produce higher quality annotations in less time than with waveform visualizations or without a sound visualization aid".
  - More complex scenes produced lower annotator agreement.
  - Sources: [SONYC/NYU page](https://wp.nyu.edu/sonyc/?p=465); [Crossref record](https://api.crossref.org/works/10.1145%2F3134664). Findings were taken from the abstract via search, not from the full PDF.
- sed_vis lets the user pick a **spectrogram or time-domain** pane above the event roll ([sed_vis](https://github.com/TUT-ARG/sed_vis)).
- Label Studio defaults to a waveform, with an optional auto-displayed spectrogram ([Label Studio Audio](https://labelstud.io/tags/audio)).
- Sonic Visualiser overlays annotation layers on a spectrogram in the same pane and keeps a small overview waveform at the bottom ([SV manual 4.1](https://sonicvisualiser.org/doc/reference/4.1/en)).
- Peaks.js is built around **zoomview + overview** ([peaks.js npm README](https://www.npmjs.com/package/peaks.js)).
- wavesurfer.js 8.1.1 Spectrogram plugin options (from `dist/spectrogram-setup.d.ts` in the [npm package](https://www.npmjs.com/package/wavesurfer.js)):
  - frequency `scale` of `'linear' | 'logarithmic' | 'mel' | 'bark' | 'erb'`;
  - `colorMap` of `'gray' | 'igray' | 'roseus'` or a custom array;
  - `frequencyMin`/`frequencyMax`, `gainDB`/`rangeDB`, `labels`;
  - `useWebWorker` for the FFT (default false);
  - `rendering: 'full' | 'windowed'`, where windowed gives "constant memory regardless of audio length";
  - `frequenciesDataUrl`, which loads a **pre-computed** spectrogram as JSON `Uint8Array[][]` (full mode only);
  - `maxCanvasWidth`, default 30000.
- wavesurfer.js 8.1.1 Minimap plugin draws a small overview waveform with an overlay of the visible region (`overlayColor`) and emits click/drag/seeking events (`dist/plugins/minimap.d.ts` in the [npm package](https://www.npmjs.com/package/wavesurfer.js)).

### Inferences
- For a lay audience (thesis committee, demo viewers):
  - **Default view:** waveform plus labelled class lanes, because the waveform makes loud transients and silence readable at a glance and the lanes carry the semantics.
  - **"Phổ tần (spectrogram)" toggle:** use a mel scale (it matches the model's log-mel input) and a grayscale colormap. Gray avoids clashing with the 21 categorical class colours and prints well in a greyscale A4 report.
  - For expert or committee questions ("does the model see this?"), the spectrogram is the evidence view.
- Serve the spectrogram from the backend instead of computing the FFT in the browser:
  - the inference service already computes log-mel features;
  - exporting that same matrix as `Uint8Array[][]` JSON (or a PNG strip) through `frequenciesDataUrl` shows exactly "what the model saw";
  - it avoids client FFT cost for 10-minute files, and keeps the thesis argument honest (no different STFT parameters than the model used).
- Overview plus detail for 10 s – 10 min recordings:
  - **Recordings ≤ ~60 s:** a single full-width pane is enough, so hide the overview.
  - **Longer recordings:** show the minimap/overview strip and an *event density* row (all events in neutral grey, or family-coloured ticks) so users can spot busy regions before zooming.

### Gaps
- I found no study specifically comparing waveform vs spectrogram for **viewing or understanding** detection results, as opposed to annotating them; the Cartwright result is about annotation quality.
- No source quantifies expert vs. lay preference beyond that study.

## Q3. Libraries: versions, licences, bundle size, maintenance; and client-side peaks for files up to 10 min / 50 MB

### Takeaway
**wavesurfer.js 8.1.1** (BSD-3-Clause, released 2026-11-24, very active: v8.0.0 on 2026-09-23 and 8 releases since) is the best fit:
- small core (~15 KB gzip) with opt-in plugins (Regions, Timeline, Hover, Zoom, Minimap, Spectrogram);
- an official React wrapper, **@wavesurfer/react 1.0.14** (BSD-3-Clause, React 19 supported);
- accepts **pre-computed peaks + duration**, which avoids decoding large files.

Peaks.js 4.0.0 is capable (overview + zoomview, keyboard, segments), but it is **LGPL-3.0**, heavier, needs Konva < 10, and has not released since 2025-08-30.

Class lanes, the event table and caption linking are best **hand-rolled in React DOM/SVG** on top of wavesurfer's time state. Neither library provides per-class lanes or ARIA.

### Cited Findings
**Library catalogue** (npm registry via `npm view`, 2026-12-01; gzip sizes measured locally from the npm tarballs' dist files):

| Package | Version (date) | Licence | Size | Notes |
|---|---|---|---|---|
| [wavesurfer.js](https://www.npmjs.com/package/wavesurfer.js) | 8.1.1 (2026-11-24); 8.0.0 2026-09-23; 7.0.0 2023-07-10 | BSD-3-Clause | core `wavesurfer.esm.js` 54.5 KB raw / **15.4 KB gz** | Plugins below; TypeScript types included |
| ↳ Regions plugin | same | BSD-3 | 23.0 KB / **7.3 KB gz** | — |
| ↳ Timeline plugin | same | BSD-3 | 8.7 KB / **3.4 KB gz** | — |
| ↳ Hover plugin | same | BSD-3 | 6.9 KB / **2.7 KB gz** | — |
| ↳ Zoom plugin | same | BSD-3 | 6.9 KB / **2.5 KB gz** | — |
| ↳ Minimap plugin | same | BSD-3 | 57.3 KB / **16.2 KB gz** | Bundles its own copy of core helpers |
| ↳ Spectrogram plugin | same | BSD-3 | 64.0 KB / **22.9 KB gz** | — |
| [@wavesurfer/react](https://www.npmjs.com/package/@wavesurfer/react) | 1.0.14 (modified 2026-10-30) | BSD-3-Clause | 13.7 KB unpacked | Peer `react ^18.2 \|\| ^19`, `wavesurfer.js >=7.7.14`. Exports `WavesurferPlayer`, `useWavesurfer` (`isReady`, `isPlaying`, `currentTime`) |
| [wavesurfer-react](https://www.npmjs.com/package/wavesurfer-react) (community) | 3.0.5 (2026-02-16) | MIT | — | Peer `wavesurfer.js ^7` only, so **not compatible with v8** |
| [peaks.js](https://www.npmjs.com/package/peaks.js) | 4.0.0 (2025-08-30); previous 3.4.2 2024-08 | **LGPL-3.0** | `peaks.min.js` standalone 266.6 KB / **68.0 KB gz**; `peaks.ext.min.js` (external deps) 111.7 KB / 23.7 KB gz, plus Konva and waveform-data | Peer `konva >=8.3.14 <10`, `waveform-data >=4.5.2 <5`. Repo moved to Codeberg (`codeberg.org/chrisn/peaks.js`) |
| [waveform-data](https://www.npmjs.com/package/waveform-data) | 4.5.2 (2025-06-07) | LGPL-3.0 | 279 KB unpacked | — |
| [konva](https://www.npmjs.com/package/konva) | 10.12.0 (2026-11-30) | MIT | — | Peaks.js peer range excludes v10, so Konva 9.x would have to be pinned |
| [react-aria](https://www.npmjs.com/package/react-aria) | 3.53.1 (2026-10-09) | Apache-2.0 | 15.7 MB unpacked | gzip size of the used hooks not measured |

**wavesurfer.js 8.1.1 API facts** (from `dist/wavesurfer.d.ts`, `dist/plugins/*.d.ts` and the README in the npm tarball; [repo](https://github.com/katspaugh/wavesurfer.js)):
- Options include:
  - `peaks?: Array<Float32Array|number[]>` ("Pre-computed audio data") and `duration?: number`;
  - `backend?: 'WebAudio'|'MediaElement'` ("defaults to MediaElement");
  - `media?: HTMLMediaElement` to reuse an existing `<audio>`;
  - `sampleRate` ("Decoding sample rate. Doesn't affect the playback. Defaults to 8000");
  - `dragToSeek`, `autoScroll`, `autoCenter`, `minPxPerSec`, `normalize`, `cspNonce`;
  - `exportPeaks({channels,maxLength,precision})`.
- The decoder runs `new AudioContext({ sampleRate })` and then `decodeAudioData`, so the decoded buffer is at 8 kHz by default (`dist/decoder.js`).
- README FAQ, "Does wavesurfer support large files?": "large clips may fail to decode due to memory constraints. We recommend using pre-decoded peaks for large files", e.g. generated with [audiowaveform](https://codeberg.org/chrisn/audiowaveform). Streaming is supported only with pre-decoded peaks and duration ([predecoded example](https://wavesurfer.xyz/examples/?predecoded.js)).
- Regions plugin, v8:
  - per-region `start`, `end`, `color`, `content` (string or HTMLElement), `drag`/`resize` flags, `channelIdx`, `minLength`;
  - events `region-clicked`, `region-in`/`region-out` (playback enters/leaves a region), `region-created`/`region-updated`, `play`, `over`/`leave`;
  - **new label stacking**: overlapping region labels are moved down (`computeLabelMargins`), on by default and switchable per region;
  - regions are drawn in a **single band over the waveform**, with no lanes.
- Timeline plugin options: `timeInterval`, `primaryLabelInterval`, `secondaryLabelInterval`, `formatTimeCallback(seconds)` (custom/Vietnamese formatting), `container` (can be mounted anywhere), `style`.
- v8 adds a "reactive" API (stores and event streams) in addition to `wavesurfer.on(...)` (README "Advanced / reactive API").
- CSS styling uses `::part(cursor)` and `::part(region)` selectors (README "CSS styling").
- **No built-in accessibility hooks:** grepping the shipped `wavesurfer.esm.js` and every plugin `.esm.js` for `aria-`, `role`, `tabindex`/`tabIndex` and `keydown` found **0 occurrences**. Keyboard and ARIA must be supplied by the app. This is a local inspection of the npm package and could miss dynamically built attribute names, but none were found.

**Peaks.js** (README in the [npm package](https://www.npmjs.com/package/peaks.js)):
- uses HTML canvas at different zoom levels;
- offers "mouse, touch, scroll wheel, and keyboard interaction" and "point or segment marker annotations";
- recommends pre-computing waveform data with audiowaveform, in binary `.dat` (smaller than JSON, including after gzip/Brotli) or JSON;
- the UMD standalone builds do not support custom markers.

### Inferences
- **Memory arithmetic** for client-side decoding (Float32, 4 bytes/sample):

  | 10-minute recording | Decoded size |
  |---|---|
  | wavesurfer default 8 kHz, mono | 600 s × 8000 × 4 B ≈ **19.2 MB** |
  | wavesurfer default 8 kHz, stereo | ≈ 38.4 MB |
  | Full-rate 44.1 kHz, mono | ≈ **106 MB** |
  | Full-rate 44.1 kHz, stereo | ≈ 212 MB |

  Add the fetched file bytes (up to 50 MB) held during decode. At 8 kHz this is workable on desktop. Whether browsers transiently allocate a full-rate buffer before resampling to the 8 kHz context is not documented in the sources read (see Gaps). Playback stays on the `<audio>` element (MediaElement backend), so it streams and does not depend on the decoded buffer.
- **Most robust and offline-friendly approach:** compute peaks once on the server when a recording is uploaded, because the backend already decodes audio for SED. Store e.g. ~2,000–8,000 min/max pairs per recording as JSON or binary and pass `peaks` + `duration` to wavesurfer. Rendering is then instant and independent of file size, the same peaks feed the A4 print view, and no runtime CDN is involved (all packages bundled by Vite; the `unpkg` snippets in the README are optional).
- **Suggested dependency set:**
  - `wavesurfer.js` core + Timeline + Hover + `@wavesurfer/react` ≈ **22 KB gz** (core 15.4 + timeline 3.4 + hover 2.7; the wrapper is tiny). Add Regions only if events are overlaid on the waveform itself (+7.3 KB gz).
  - Load Spectrogram (+22.9 KB gz) and Minimap (+16.2 KB gz) with a **dynamic `import()`** only when toggled or when the duration exceeds ~60 s.
  - Everything is BSD-3/MIT-compatible; avoid LGPL Peaks.js unless its keyboard and segment features justify the licence and the Konva pin.
- **Lanes:** render class lanes as React DOM (absolutely positioned buttons) or SVG, using the same `x = t / duration × width` mapping (or wavesurfer's scroll and zoom state when zoomed), and drive highlight from `currentTime` (`useWavesurfer`) or `timeupdate`. This keeps Vietnamese labels as real DOM text (selectable, screen-readable, in the Plex webfont), which canvas text would not be.
- **Spectrogram worker:** if `useWebWorker` is enabled, check that Vite bundles `dist/plugins/spectrogram-worker.js` correctly for the offline Docker image. Not verified.

### Gaps
- Exact tree-shaken production sizes after Vite bundling were not measured (dist-file gzip only).
- I did not verify whether `decodeAudioData` in Chromium or Firefox allocates a full-rate intermediate buffer before resampling to an 8 kHz context.
- react-aria's per-hook bundle cost was not measured.
- I did not check whether IBM Plex Sans (via @fontsource) ships a Vietnamese subset; the existing UI suggests it renders, but this was not verified here.
- No GitHub issue or bug triage data was collected for wavesurfer.js v8 (only release cadence).

## Q4. Linking caption text and the timeline (hover highlights both ways, click seeks): precedents

### Takeaway
Interactive transcripts are a mature, accessible pattern. Able Player and Hyperaudio Lite both attach start/end (or start/duration) times to text spans, highlight the active span during playback, seek on click, and handle keyboard and auto-scroll explicitly. The same mechanics map directly onto grounded caption phrases linked to event IDs.

### Cited Findings
- **Able Player** (accessible HTML5 media player) ([Able Player GitHub](https://github.com/ableplayer/ableplayer)):
  - builds an **interactive transcript** automatically from WebVTT chapters, captions and descriptions; manual transcripts use `data-start`/`data-end` (seconds) on clickable segments;
  - **highlights the current text** during playback (on by default, can be turned off in Preferences);
  - **clicking anywhere in the transcript starts playback at that point**;
  - keyboard navigation of the transcript is **off by default because it adds many tab stops**; when enabled, users Tab through segments and press Enter to play from one;
  - player shortcuts are p/space, r, f and s, with Alt+Ctrl modifiers by default;
  - the latest version string visible is a 5.1.0 beta; funding is acknowledged "until 2025", so maintenance status is uncertain.
- **Hyperaudio Lite** (MIT) ([Hyperaudio Lite GitHub](https://github.com/hyperaudio/hyperaudio-lite)):
  - words carry `data-m` (start, ms) and `data-d` (duration, ms); headings can carry `data-m` for chapters;
  - the active word gets an `.active` class; clicking seeks (`playOnClick`, `doubleClick` options);
  - **keyboard: Enter/Space on words that have `tabindex="0"`**;
  - `autoScroll` (default true) can be disabled or paused/resumed;
  - **"Users with reduced-motion settings get an instant jump instead of animated scrolling"**.
- wavesurfer Regions emits `region-in`/`region-out` when playback enters or leaves a region, and `over`/`leave` on mouse hover. These are usable hooks to drive caption highlighting from the waveform side (`dist/plugins/regions.d.ts`, [npm package](https://www.npmjs.com/package/wavesurfer.js)).

### Inferences
- **Data model:** each caption phrase is rendered as `<button class="cap-ref" data-event-ids="e3 e7" data-start="12.4" data-end="15.1">`. The grounded captioner already knows which events a phrase came from (G1–G3 evidence), so the link is exact rather than fuzzy matching.
- **Two-way sync:**
  - hover or focus on a phrase → add `is-linked` to the matching lane bars and table rows (outline plus raised opacity), and show a translucent time band across the waveform;
  - hover or focus on an event bar → highlight its phrase(s);
  - click or Enter → seek to onset (optionally play just onset→offset, like sed_vis click-to-play);
  - during playback, phrases whose events are active get `aria-current="true"`-style styling (karaoke pattern).
- **Keyboard:** follow Able Player's lesson. Captions are short, so every phrase can be a focusable button. For the event table, use one tab stop plus arrow-key row movement (roving tabindex) rather than dozens of tab stops.
- **Motion:** respect `prefers-reduced-motion`. No animated auto-scroll of lanes or transcript, and instant highlight changes (as Hyperaudio does).
- **Tooltip content:** class name (VI), onset–offset, duration, plus the caption phrase. Do not depend on hover alone: the same information must be in the event table.

### Gaps
- Descript, Otter, YouTube chapters and Spotify/Apple podcast transcripts were not fetched, so their exact interaction details are not verified here.
- No usability study on caption↔timeline linking for audio event captions specifically was found.

## Q5. Colour for 21 categorical classes: palettes, grouping into families, colour-blind safety, legend design

### Takeaway
No reputable palette offers 21 mutually distinguishable categorical colours:
- Carbon's categorical palette stops at **14**;
- Paul Tol's qualitative schemes stop at **9** (11 for "dark"), and he advises (mis)using banded or sequential schemes beyond nine, preferring fewer colours.

Recommended approach:
- group the 21 classes into **~5–6 families**, one hue family each with 2–6 tints/shades;
- **always pair colour with a text label**, plus an icon or pattern where space allows;
- reserve red/orange for the alarm and impulsive family, because alert palettes give those hues "danger/warning" meanings.

### Cited Findings
- **IBM Carbon** ([Carbon – Color palettes](https://carbondesignsystem.com/data-visualization/color-palettes/)):
  - the categorical palette has **14 colours** in a fixed order that maximizes contrast between neighbours ("should be applied in sequence strictly"): Purple 70, Cyan 50, Teal 70, Magenta 70, Red 50, Red 90, Green 60, Blue 80, Magenta 50, Yellow 50, Teal 50, Cyan 90, Orange 70, Purple 50;
  - values differ between light and dark themes;
  - a separate alert palette assigns red = danger/error, orange = serious warning, yellow = warning, green = success;
  - the page gives no maximum category count and no advice for more categories than colours.
- **Paul Tol** ([Paul Tol's notes](https://sronpersonalpages.nl/~pault/); the old `personal.sron.nl` domain did not resolve):
  - qualitative schemes: Bright 7, High-contrast 3, Vibrant 7, **Muted 9** (`#CC6677 #332288 #DDCC77 #117733 #88CCEE #882255 #44AA99 #999933 #AA4499`, bad data `#DDDDDD`), Medium-contrast 6, Dark 11 (less distinct), **Light 9** (`#77AADD #EE8866 #EEDD88 #FFAABB #99DDFF #44BB99 #BBCC33 #AAAA00 #DDDDDD`, intended for filling labelled cells);
  - "For more than nine distinct colours, a sequential colour scheme can be (mis)used" (banded 12/16/20 or discrete rainbow), but these become less distinct as the count grows;
  - colour-blind simulations cover red-blind and green-blind vision only.
- BirdNET-Go offers selectable colour schemes ([BirdNET-Go](https://github.com/tphakala/birdnet-go)); its per-species colour handling is not described.

### Inferences
- **A family grouping for the 21 polyphonic classes** (a design proposal; class IDs from `ml/configs/taxonomy.yaml`; merged classes kept intact, never split):

  | Family (VI) | Count | Classes | Hue |
  |---|---|---|---|
  | Động vật – thiên nhiên | 6 | `birds`, `crows_seagulls_magpies`, `chicken_coop`, `cicadas_and_crickets`, `dog_barkings_and_howlings`, `cat_fights_and_moans` | greens/teals |
  | Con người | 3 | `voices`, `music`, `bells` | purples/magentas |
  | Giao thông | 6 | `vehicle_pass_by`, `vehicle_idling`, `horn`, `train`, `jet_aircrafts`, `propeller_aircrafts` | blues/cyans |
  | Máy móc – gia dụng | 3 | `lawn_mower_brush_cutter_olive_shaker`, `vacuum_cleaner_fan_hairdryer`, `workshop` | browns/olives/yellows |
  | Cảnh báo – âm xung | 3 | `sirens_and_alarms`, `thunder_fireworks_gunshot`, `glass_breaking` | reds/oranges |

  Within a family, vary lightness enough to clear 3:1 against the lane background, and separate same-family classes further with the **lane label text** (the primary cue), small **icons** (bundled SVG, no CDN), and optionally **patterns** (hatching) for the print/greyscale mode. Check family membership against `docs/taxonomy.md` before adoption.
- **Consistency with the printed report:** reuse the Tol-derived family hues from `scripts/gon_chart_style.py` (or define the family palette once as CSS tokens and export it to the Python chart style), so UI screenshots and report charts use the same colours per class family.
- **Legend:** with lane-per-class, the lane label *is* the legend. Add a compact family legend (5 chips) above the lanes and in the print mode. In overlay views (e.g. events drawn on the waveform), show the class name on hover/focus and in the table, never colour alone (WCAG 1.4.1 Use of Color; standard WCAG 2.x criterion, not re-fetched this session).
- **Dark mode:** Carbon notes that categorical values differ per theme. Define light and dark tokens separately and validate with a colour-blindness simulator before freezing.

### Gaps
- No palette was validated numerically here: no ΔE or CVD simulation was run on the proposed family tints.
- Carbon's page did not state a maximum category count or colour-blind guidance.
- I did not locate an authoritative design-system rule on grouping >14 categories into hue families. The family approach is an inference from Tol's and Carbon's limits.

## Q6. Accessibility of timelines and media players: keyboard seeking, ARIA, textual equivalent, WCAG 2.2, reduced motion

### Takeaway
Treat the visual timeline as a **supplement to an accessible core**: an ARIA slider seek control with spoken time values, a real **event table** (the text equivalent, and the WCAG 2.5.8 "equivalent control elsewhere" for tiny event bars), keyboard shortcuts for next/previous event, click alternatives for every drag (WCAG 2.5.7), and reduced-motion handling. Neither wavesurfer.js nor its plugins ship ARIA or keyboard support, so the app must add it.

### Cited Findings
- **WCAG 2.2** (W3C Recommendation, published 5 Oct 2023) adds nine success criteria ([W3C – What's new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)). Relevant ones:
  - **2.4.11 Focus Not Obscured (Minimum, AA):** a focused element must not be completely hidden by author content;
  - **2.4.13 Focus Appearance (AAA):** 3:1 contrast for focus indicators;
  - **2.5.7 Dragging Movements (AA):** any drag function must also work with a single-pointer click unless dragging is essential;
  - **2.5.8 Target Size (Minimum, AA):** **24×24 CSS px**, with exceptions for spacing, **an equivalent control elsewhere on the page**, or inline targets.
- **WAI-ARIA APG Media Seek Slider** ([APG slider-seek example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-seek/)):
  - thumb with `role="slider"`, `tabindex="0"`, `aria-valuemin/max/now`, `aria-labelledby`;
  - **`aria-valuetext` converts seconds to minutes and seconds** (243 → "4 minutes, 3 seconds");
  - the maximum is omitted on value changes to reduce verbosity;
  - keys: arrows = 1 step, **Page Up/Down = 15 steps**, Home/End = min/max;
  - the current time is shown next to the thumb for magnification users;
  - test on touch screen readers.
- Audacity keyboard model: Tab cycles labels; Alt+←/→ jumps to the previous/next label and restarts playback there ([Audacity manual](https://manual.audacityteam.org/man/label_tracks.html)).
- Able Player: all controls keyboard-accessible and labelled; transcript keyboard navigation is opt-in to avoid excessive tab stops ([Able Player](https://github.com/ableplayer/ableplayer)).
- Hyperaudio Lite: reduced-motion users get an instant jump instead of animated scrolling ([Hyperaudio Lite](https://github.com/hyperaudio/hyperaudio-lite)).
- wavesurfer.js 8.1.1 dist contains no `aria-`/`role`/`tabindex`/`keydown` strings (local inspection of the [npm package](https://www.npmjs.com/package/wavesurfer.js)). wavesurfer has a `dragToSeek` option and the Minimap has drag events, so both are drag interactions that must have click equivalents.

### Inferences
- **Seek control:** a native `<input type="range">` (free keyboard support) or a custom slider following APG.
  - `aria-valuetext` in Vietnamese, e.g. "1 phút 05 giây trên 3 phút 20 giây" on focus, and "1 phút 05 giây" while the value changes.
  - Steps: 1 s on arrows, 15 s on Page Up/Down (APG ratio).
  - Never rely on dragging the waveform: click-to-seek already satisfies 2.5.7.
- **Event bars:**
  - make them `<button>`s with `aria-label="Chó sủa, 12,4 đến 15,1 giây"`, or mark them presentational and point keyboard and AT users to the table;
  - a 0.3 s event in a 10-minute recording is < 1 px wide at 1,000 px, so bars must get a minimum rendered width (e.g. 4–6 px visual) and rely on the table as the 2.5.8 "equivalent control";
  - Alt+←/→ (or `[`/`]`) jumps to the previous/next event onset.
- **Event table** (`<table>` with caption "Danh sách sự kiện phát hiện"):
  - columns: lớp, bắt đầu, kết thúc, thời lượng, điểm (if shown), and a "Phát đoạn" button;
  - sortable by onset; rows linked to the lanes and caption;
  - this is the textual equivalent of the chart and also prints well.
- **Focus:** visible focus rings ≥ 3:1. Do not let a sticky player bar cover focused rows (2.4.11): use `scroll-margin` / `scroll-padding`.
- **Live updates:** do not announce `currentTime` continuously. Use a polite live region only for discrete changes (e.g. "Đang phát: Còi báo động"), or rely on table/caption `aria-current`.
- **Reduced motion:** disable `autoScroll`/`autoCenter` and smooth scrolling under `prefers-reduced-motion: reduce`; use page-wise follow (Sonic Visualiser "Page" mode) instead.

### Gaps
- I found no published accessibility audit of wavesurfer.js v8 or Peaks.js keyboard behaviour; the Peaks.js README only claims "keyboard interaction".
- WCAG 1.4.1 (Use of Color) and 1.4.11 (Non-text Contrast 3:1) are cited from general knowledge, not re-fetched this session.

## Q7. Patterns for showing model confidence/uncertainty on events (informational only)

### Takeaway
Monitoring and bioacoustics tools mostly show confidence as a **number next to the label** (BirdNET-Go per-model confidence values; SiteHive "%" per label) rather than as heavy visual encoding. For a thesis demo, a subtle secondary cue (opacity or a small bar) is acceptable only if the score's meaning is stated, because the project's SED scores are post-processed and rescored, not calibrated probabilities.

### Cited Findings
- BirdNET-Go's Detection Details show "per-classifier match results and confidence values", with per-model thresholds ([BirdNET-Go](https://github.com/tphakala/birdnet-go)).
- SiteHive "Explain Events": each classifier label has a % that "is the confidence that the SiteHive Audio Classifier has that that sound is present" ([SiteHive help](https://help.sitehive.co/articles/124490-audio-classifier), search snippet only).
- Munisense shows labelled vs. unlabelled events (unrecognized sounds or peaks only) on the level graph ([Munisense help](https://munisense.zendesk.com/hc/en-us/articles/11226417445916), search snippet only).
- The current demo already exposes `event.score.toFixed(2)` in the bar tooltip (repo `Timeline.tsx`; not a web source).

### Inferences
- **Recommended encoding:** keep the bar fill solid for legibility and readable class colour, and show the score in the tooltip and table as "điểm 0,82" (Vietnamese decimal comma), **not as "%"**. If a visual cue is wanted, use a thin inner bar or a 2-level opacity (≥ θ high vs. near-θ), and explain it in the legend ("độ tin cậy mô hình — chỉ tham khảo").
- **Avoid hatching for confidence** if hatching is already used for greyscale family distinction in print mode, so one visual channel does not carry two meanings.
- **Do not imply calibration.** The thesis has a calibration (định cỡ) analysis, and LBR rescorer outputs are ranking scores. The UI wording should match whatever the report says about score calibration.

### Gaps
- No design-system or HCI source on encoding uncertainty specifically for audio event timelines was found or fetched in this session. Opacity/hatching recommendations are inference, not evidence.

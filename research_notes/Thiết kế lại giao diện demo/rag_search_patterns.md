# UI/UX patterns for NL→filter search and cited RAG answers over a time-based audio event archive

Research date: 01/12/2026. Scope: interaction and visual patterns (with precedents and evidence) for (a) natural-language questions parsed into editable structured filters and (b) presenting templated RAG answers with citations and time-anchored evidence, applied to the React 19 + Vite demo. Dates are given for each source where known; material from before 2024 is marked **[older]**. Many product descriptions come from third-party teardowns rather than official docs, and each such case is labelled.

---

## 1. How do products show citations and evidence for generated answers, and what does research say about trust and over-reliance?

### Takeaway
Current practice converges on three layers: a **marker next to the claim** (number or source chip), a **preview on hover or click** (title, excerpt, supporting passage), and a **deep link to the exact spot** in the source (NotebookLM, Acrobat, Granola). The research is consistent and somewhat uncomfortable: citations raise trust **even when they are random or wrong**, people rarely click them, and trust drops when they do check. The design goal is therefore to make checking cheap and visible, not to make answers look more authoritative.

### Cited Findings

**Pattern libraries and guidelines**
- Shape of AI lists four citation variants: **inline highlights** (Adobe Acrobat cites passages in a summary panel so users can jump to the source text), **direct quotations** (Granola quotes transcript segments behind each takeaway), **multi-source references** (Perplexity inline citations with title + favicon), and **lightweight links** (Copy.ai lists full URLs at the end). — [Shape of AI: Citations](https://shapeof.ai/patterns/citations)
- Shape of AI design considerations: "Point to exact passages, timestamps, or assets for specific factual claims"; inline cues suit sentence-level claims, while panels or drawers suit long-form exploration ("Consistency matters more than polish"); support both quick and deep checks with a **hover preview plus a click-through**; "Make gaps visible… Empty states maintain trust, filler content erodes it"; keep metadata scannable and short; let users rescope (filter or remove sources) without restarting. — [Shape of AI: Citations](https://shapeof.ai/patterns/citations)
- Shape of AI warns that citations make AI seem more authoritative, which "can backfire, since summaries are susceptible to hallucinations or misrepresentations". It recommends deep-linking to the relevant part of a source or pulling quotes into the summary. — [Shape of AI: Citations](https://shapeof.ai/patterns/citations)
- NN/g (Megan Chan, "Explainable AI in Chat Interfaces", 12 Dec 2025): "people rarely click citation links", so "it's easy for users to overtrust AI outputs simply because they appear well-cited". Recommendations: "Place sources directly next to the specific claim or sentence they support"; link to the specific supporting passage; use descriptive link text (the title, not "Source"); make citations visible and prominent; use neutral wording such as "This answer is based on the following source"; pair disclaimers with an action and place them near the input, not in footers. — [NN/g: Explainable AI in Chat Interfaces](https://www.nngroup.com/articles/explainable-ai/)
- NN/g also says step-by-step reasoning displays are "rationalizations generated after the fact" and advises relying on sources plus plain statements of limitations instead. — [NN/g](https://www.nngroup.com/articles/explainable-ai/)
- Microsoft HAX guidelines (Amershi et al., CHI 2019) **[older, still the standard reference]**: G1 "Make clear what the system can do", G2 "Make clear how well the system can do what it can do", G9 "Support efficient correction", G10 "Scope services when in doubt", G11 "Make clear why the system did what it did", G17 "Provide global controls". — [Microsoft Research: Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design/)

**Research on trust and verifiability**
- Ding et al., "Citations and Trust in LLM Generated Responses" (AAAI 2025). Live experiment with 0, 1 or 5 citations that were either relevant or random. Trust rose significantly when citations were present, **even when they were random**, and fell significantly when participants **checked** them. The abstract page gives no sample size or effect sizes. — [arXiv 2501.01303](https://arxiv.org/abs/2501.01303)
- Li & Aral, "Human Trust in AI Search: A Large-Scale Experiment" (arXiv preprint, Apr 2025; ~12,000 queries, US-representative sample). Reference links and citations "significantly increase trust in GenAI" even when the links are incorrect or hallucinated. **Uncertainty highlighting** made users "less willing to trust and share" at both high and low confidence. Users who trust more click more and spend less time evaluating. — [arXiv 2504.06435](https://arxiv.org/abs/2504.06435)
- He & Liu, "Not All Transparency Is Equal" (CHIIR 2026; 394 crowd participants). Compared collapsible lists, hover cards, footer lists and aligned sidebars. High-visibility designs produced "substantially more hovering", but "clicking remained infrequent across all conditions". Effects on UX and perception were limited, and only the sidebar increased agreement change (persuasion). Source presentation alone may not boost engagement. — [arXiv 2512.12207](https://arxiv.org/abs/2512.12207)
- Liu, Zhang & Liang, "Evaluating Verifiability in Generative Search Engines" (Findings of EMNLP 2023) **[older]**: across Bing Chat, NeevaAI, Perplexity and YouChat, only 51.5% of generated sentences were fully supported by citations and 74.5% of citations supported their sentence. Fluent answers create a "facade of trustworthiness". — [arXiv 2304.09848](https://arxiv.org/abs/2304.09848)
- Narayanan Venkit et al., "Search Engines in an AI Era: The False Promise of Factual and Verifiable Source-Cited Responses" (FAccT 2025; 21 participants). Limitations users reported: citations that don't support the claim (21/21), claims without citations (18/21), unclear source selection (15/21), more sources listed than used (13/21), inability to filter or remove sources (17/21), verification adds work (14/21), and **numbered citation formats unfamiliar to many users (12/21)**. Participant quote: "I'll just see that there is a source. That's it. I don't verify it." Relevant recommendations: #11 clearly distinguish source-derived from model-generated content; #14 interactive citations (hover or click to reveal the supporting text); #15 localize citations to specific sentences or passages; #8 every listed source is actually cited; #16 give no answer when the information cannot be found. — [arXiv 2410.22349](https://arxiv.org/html/2410.22349v1) (only the first ~100k of 170k characters were read)

**Product precedents**
- **Perplexity** (teardown updated 15 Jun 2026): inline markers are now **publisher domain chips with counts** ("northjersey +3") at the end of claims, not numbers. Clicking a chip opens an in-place popover (favicon, domain, headline, excerpt) with "1/2" paging for multi-source claims. A "10 sources" favicon stack sits in the action bar next to share and copy and opens a right-hand panel of source cards. "Check sources" verifies evidence for a highlighted span, and thumbs-down offers a separate **"Wrong sources"** reason. — [AI UX Playground: Perplexity citations](https://aiuxplayground.com/teardowns/perplexity/citations). Contradicted by another teardown that describes numbered markers expanding "from light hover to full source browser" ([ai-design-patterns: Perplexity](https://ai-design-patterns.pages.dev/teardowns/perplexity/how-output-and-refinement-work)), so the current form is uncertain.
- **NotebookLM**: Google's help says clicking the citation number in a chat response or saved note takes you to the original quote in the source. — [Google NotebookLM Help](https://support.google.com/notebooklm/answer/16179559?hl=en); [Google blog](https://blog.google/technology/ai/notebooklm-goes-global-support-for-websites-slides-fact-check/). A hover preview of the quoted text is reported only in a third-party guide. — [AI.Edge NotebookLM guide (PDF)](https://www.adventuresincre.com/wp-content/uploads/2025/07/NotebookLM-Quide-for-AI.Edge-Users-2025.pdf)
- **Consensus Meter**: classifies the top 20 results as yes/no/possibly, shows every underlying result below the meter with its classification tag, and uses "extracted word-for-word quotes from papers" rather than generated text. It publishes its error rate ("incorrectly classify results 10% of the time"), does not force a prediction when unsure, and states limitations such as partial coverage. — [Consensus: Meter guardrails](https://consensus.app/home/blog/consensus-meter/). The page carries conflicting dates (metadata Nov 2026, body says launch "February 1st, 2023"). Meter 2.0 adds per-position nuance because the original counted a case report the same as a systematic review. — [Consensus: Meter 2.0](https://consensus.app/home/blog/new-consensus-meter/)
- **Google AI Overviews / AI Mode**: a May 2026 update reportedly moved links beside the text they support and added hover previews; before that, citations sat in a grouped list at the bottom "where they were easy to skip". — [Bulldog Reporter / Agility PR](https://www.agilitypr.com/pr-news/seo-website/your-name-is-now-a-search-ranking-signal-how-a-design-change-to-citations-inside-ai-overviews-should-shift-content-strategy/). Google also tested bottom source icons that reveal the full list on hover ([Search Engine Roundtable](https://seroundtable.com/google-ai-overview-source-icons-bottom-42519.html)) and rolled out new in-overview links from Aug 2025 ([Search Engine Land](https://searchengineland.com/google-rolling-out-new-ai-overview-links-and-organized-search-results-447205)). The official Search Engine Land article on the May 2026 update returned 403, so these details are secondary and the reports conflict.
- An off-the-shelf React precedent exists: a shadcn/ui "inline citation" component with Perplexity-style hover previews. — [shadcn.io: Inline citation](https://www.shadcn.io/ai/inline-citation) (seen in search results only)

### Inferences
- The demo's answer is **templated from structured events**, not generated by an LLM. That is a strong trust asset, and the UI should say it plainly (Venkit #11: separate source-derived from generated content). A small label such as "Câu trả lời ghép từ sự kiện đã phát hiện — không do LLM viết" makes the generation mode explicit.
- Replace inline UUIDs with **short human labels plus a numbered or chip marker**, e.g. "Bản ghi ③ · S-0049", linked to an evidence card. Keep the UUID in the card (monospace, copyable) for verifiability. This applies NN/g's "descriptive link text" and Shape of AI's "keep metadata scannable".
- Venkit found numbered markers unfamiliar to 12/21 users, and Perplexity reportedly moved to named chips. For lay demo viewers, a **named chip** ("S-0049 · 23,1 s") may beat a bare "[1]". A hybrid works too: number plus short label.
- Since people rarely click (NN/g, He & Liu), put the **key evidence inline**: time spans visible in the answer sentence and a mini-timeline inside each card. Checking should not require opening anything.
- Li & Aral's result on uncertainty highlighting argues against decorative confidence colours on the answer. Show **detector scores only inside the evidence card**, with a one-line meaning, rather than as a global badge.
- Add a "Sai bằng chứng?" ("wrong evidence") feedback affordance only if it will be used. Otherwise a visible "how this answer was built" disclosure is enough for a demo.

### Gaps
- I did not verify ChatGPT search, Bing Copilot, Kagi Assistant, Elicit or Glean from primary sources. One teardown exists for ChatGPT citations ([aiuxplayground](https://www.aiuxplayground.com/teardowns/chatgpt/citations)) but I did not fetch it, and Elicit's sentence-level table citations appeared only in a third-party comparison ([CASRAI](https://casrai.org/compare/elicit-vs-consensus)).
- No effect sizes for Ding et al. (abstract only). He & Liu's abstract does not report verification accuracy or trust calibration.
- I found no study on citation UI for **audio or time-anchored** evidence specifically.

---

## 2. How should time-anchored evidence be shown (timestamp chips that seek media, per-result mini-timelines)?

### Takeaway
"Click a timestamp, jump playback to that moment" is an established convention across meeting, podcast and video tools, and it was patented early as markers on a duration-scaled timeline. For an audio event archive, the natural evidence unit is a **time-span chip that seeks the player**, plus a **compact per-recording timeline** showing where the matching events sit, so the before/after relation is visible at a glance.

### Cited Findings
- Shape of AI explicitly names "timestamps on video transcripts" as a citation context and says to point to "exact passages, timestamps, or assets" for factual claims. — [Shape of AI: Citations](https://shapeof.ai/patterns/citations)
- tl;dv: typing a keyword in the transcript highlights every mention, and clicking a moment starts the recording there. — [tl;dv help: transcript search](https://intercom.help/tldv/en/articles/5946343-how-to-use-transcript-search)
- AssemblyAI's guidance for transcript search UIs: show enough surrounding context that a hit is interpretable, and make the timestamp itself clickable. — [AssemblyAI: transcript search](https://www.assemblyai.com/blog/transcript-search) (vendor blog)
- Counter-example: a Microsoft Stream user reported that clicking a transcript search result opened the video without seeking to the matching point. Users noticed and complained, which suggests the seek is an expected behaviour. — [Microsoft Tech Community](https://techcommunity.microsoft.com/discussions/microsoftstreamonsharepoint/is-the-ability-to-search-transcriptions-to-find-the-actual-time-instant-of-the-m/3679123)
- Patent US 7,680,853, "Clickable snippets in audio/video search results" **[older]**: markers placed on "a timeline that represents the duration of the audio signal", each marker a query-term match, with marker height set from the match score. — [USPTO report: 7680853](https://uspto.report/patent/grant/7680853)
- Waveform players: clicking anywhere on the waveform jumps there, and timestamped comments appear as markers along it. — [Producer Dashboard docs](https://producer-dashboard-docs.pages.dev/audio-player/waveform-interactions). Milestone XProtect's search timeline shows event markers, and "multiple markers appear in the same search timeline" when results are combined. — [Milestone docs](https://doc.milestonesys.com/2025R1/en-US/standard_features/sf_sc/sf_investigate/current/sc_searchadditioninfopreviewfromsearchr.htm)
- VoxSum (Hugging Face Space) adds a timeline where each utterance is a coloured segment: click seeks, hover previews speaker and text. This is a small-React-scale precedent. — [VoxSum commit](https://huggingface.co/spaces/Luigi/VoxSum/commit/2ba9463473bf83453dcb8e32dd7fabecb29d1eab)

### Inferences
- **Evidence card per recording**, applied to the demo:
  - Header: human label (e.g. "S-0049", or upload filename + date) and duration; the UUID goes in a secondary copyable row.
  - A **mini-timeline**: a 0…duration bar with coloured segments for the two queried classes (class A = colour 1, class B = colour 2). Other detected events appear faint grey, and the gap or overlap between the two matched events is drawn as a bracket labelled "+40,3 s". This turns the temporal predicate into something visible rather than just asserted.
  - **Time-span chips** ("chim 23,1–25,0 s", "còi xe 65,3–68,9 s"). Clicking one loads the recording in the shared player and seeks to the onset, ideally with a small pre-roll of about 1 s.
  - The answer sentence uses the same chips, so the text and the evidence list share one interaction.
- Plain `<audio>` plus `currentTime` is enough. A full waveform library such as wavesurfer.js is optional. A CSS or SVG bar with absolutely positioned segments meets the "no heavy dependencies" constraint.
- Keyboard and screen readers: each chip should be a `<button>` with an accessible name such as "Phát chim từ 23,1 giây trong bản ghi S-0049", not just "23.1–25.0".

### Gaps
- I did not verify YouTube chapters / key moments, Snipd, Descript, Otter or Fireflies from primary docs; the transcript-jump evidence above comes from tl;dv, AssemblyAI and Streamlabs-like vendors.
- I found no usability research on per-result mini-timelines for **sound-event** retrieval specifically.

---

## 3. Natural-language → structured filter UIs: presenting "we understood…", letting users fix it, and a sentence-like temporal builder

### Takeaway
The common loop is **parse → show the interpretation as editable chips or pills → edit any single chip without losing the rest → keep manual filters available**. Recent implementations (Linear AI filter, Langfuse "Ask AI" June 2026) ground the parser in the real field vocabulary, **drop invented fields**, and let follow-up prompts refine existing pills. Pattern libraries add two rules the demo currently breaks: show what was **ignored or dropped**, and ask or offer alternatives when the parse is ambiguous. Sentence-style ("Mad Libs") builders read naturally but have documented accessibility and translation costs.

### Cited Findings
- Natural Language Filter pattern: free text becomes editable chips ("red sneakers under 80 dollars" → color, category, max price). "Each chip should delete or open a control without clearing the whole query." For ambiguity: "Ask a clarifying chip or show multiple interpretations before applying hard filters." Anti-patterns: "Silent wrong chips with no way to edit one facet", "No show of removed or ignored parts of the query", misread units, and replacing manual filters for power users. Skip it for "Locales where parser quality is unproven". Listed in-the-wild examples: Airbnb, Amazon, Etsy, Booking.com. — [AI UX Playground: NL filter](https://aiuxplayground.com/pattern/nl-filter) (the product examples are not verified by me)
- Linear AI filters (changelog 1 Jun 2023) **[older]**: describe issues in a few words and filters are applied using AI. Requests can be chained, any field from the regular filter menu can be used, and the changelog admits results can be unpredictable and suggests rephrasing. — [Linear changelog](https://linear.app/changelog/2023-06-01-ai-filters). A design teardown praises showing the current input next to the "AI Filter" label and a skeleton loading state while parsing. — [Obvio: Linear AI filter](https://obviostudio.substack.com/p/linear-ai-filter)
- Langfuse "Ask AI" filter (beta, 26 Jun 2026): a button beside the search bar turns a plain-language request into **editable pills** in the same filter grammar as the manual bar. Each request is grounded with a snapshot of the real columns, values and metadata keys. "Any column it tries to invent is dropped before the query runs" (the page does not say whether the user is told). Follow-ups refine existing pills ("also only errors", "drop the latency one"), changes go through the same path as manual filtering, and **browser back undoes** them. Loading and error states are not documented. — [Langfuse changelog](https://langfuse.com/changelog/2026-06-26-ask-ai-filter-search-bar)
- Vercel's Geist filter bar takes an optional `ai` callback for NL filter suggestions on top of the manual bar. — [Vercel Geist: Filter params](https://vercel.com/geist/filter-params) (search snippet only)
- Squirro: term chips are edited by clicking and retyping, facet chips can be removed on hover, and clicking between chips inserts a new editable chip. — [Squirro docs: chips](https://docs.squirro.com/en/latest/technical/search/features/chips.html)
- Recruiterflow: clicking Edit on a chip opens a chat panel with that filter in edit mode, so users can fix a filter in natural language without knowing which field to change. — [Recruiterflow help](https://help.recruiterflow.com/en/articles/15596924-editing-and-refining-your-search-after-results-load)
- Google Vertex AI Search turns a query into filters plus a leftover text query, and warns that NL query understanding "increases latency". — [Google Cloud: Filter with natural-language understanding](https://cloud.google.com/generative-ai-app-builder/docs/natural-language-queries) (search snippet)
- HAX G9 "Support efficient correction" (Word's editable auto-generated alt text is Microsoft's example) and G10 "Scope services when in doubt" (Word AutoReplace offers several options when unsure). — [Microsoft Research](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design/); [search summary of HAX examples](https://www.microsoft.com/research/blog/guidelines-for-human-ai-interaction-design/)
- Sentence ("Mad Libs") forms **[older, ~2009]**: Luke Wroblewski reported A/B tests at Vast.com where a fill-in-the-sentence form raised conversion 25–40%. Commenters note it is a single, confounded result, and another test (Patrick McKenzie) saw conversion drop. — [Konigi summary of LukeW](https://mac.konigi.com/blog/mad-libs-style-form-increases-conversion-25-40)
- Adrian Roselli's accessibility testing (2021) **[older]**: screen-reader browse mode gives a "muddied sentence"; in forms mode "Each field needs to stand on its own"; magnifier users missed wrapped labels; inline radios confounded users; users with dyslexia "generally hated" it; automated translation of the fragments around fields is incomprehensible, so each language needs copywriting. Recommendations: meaningful accessible names out of context (`aria-labelledby` with multiple IDs), avoid long lines and reflow scrollbars (WCAG 1.4.10), use selects instead of inline radios, a clear error list referencing fields, and test in NVDA browse and forms modes. — [Adrian Roselli: Sentence Forms (not Mad Libs)](https://adrianroselli.com/2021/08/sentence-forms-not-mad-libs.html)

### Inferences
- **"Chúng tôi hiểu câu hỏi là:" panel** above the results, rendered as one readable sentence built from chips, e.g.
  `Tìm bản ghi có [chim ▾] [trước ▾] [còi xe ▾] trong vòng [— s ▾]` + `· Lớp bất kỳ: [+]` + `· Độ dài: [+]`.
  Each bracket is a real control. The relation chip uses a `<select>` with before / after / overlaps / within, because Roselli advises against inline radios. Every control needs an accessible name that stands alone ("Lớp thứ nhất của quan hệ thời gian: chim").
- Hedge against Roselli's findings by keeping the sentence **short and on one line**, with a compact "chip list" layout at narrow widths. For VI/EN, write each language's sentence template separately instead of translating fragments. Vietnamese and English word order around "trước"/"before" happens to align, but "trong vòng N giây" vs "within N s" needs separate templates.
- **Show provenance of each chip.** Parser-filled chips get a small sparkle or "AI" tag; user-edited chips lose it. After an edit, show "Bộ lọc đã sửa tay". This addresses HAX G11 (why the system did what it did) and makes clear which constraints came from the LLM.
- **Show dropped or ignored parts**: if the parser returns unknown classes or the question contains phrases with no mapping (e.g. "ban đêm" / "at night" when there is no time-of-day field), list them as "Không dùng được: 'ban đêm' (hệ thống không lọc theo giờ trong ngày)". This makes the system's limits concrete (HAX G1/G2) instead of silently dropping them like Langfuse does.
- **Ambiguity**: when the parser output fails schema validation or yields two candidate classes for one term, offer the candidates as choice chips ("'còi' = còi xe / còi báo động?"), following HAX G10, instead of picking one silently.
- **Undo**: mirror Langfuse by putting the parsed filter in the URL (search params), so back/forward undo edits and results are shareable. This matches the project's own web rule that filters belong in the URL.
- **Parse and run are separate steps**: show the chips first and let the user press "Tìm" (search). Optionally auto-run once on the first parse, but never auto-run after a parse failure.

### Gaps
- I did not verify GitHub search qualifiers, Notion database filters, Kibana KQL, Google Flights, Airbnb or Booking NL search from primary docs, so I cannot cite them as precedents beyond the pattern library's list.
- I found no published research on UIs for **temporal relations between two entities** (Allen-style before/after/overlaps). The sentence-builder recommendation is extrapolated from the sentence-form and chip evidence above.

---

## 4. Distinguishing exact matches from near misses / related results without misleading users

### Takeaway
Established search practice labels substitutions explicitly. It names the original query and the relaxed query actually used ("We don't have X, maybe you are interested in Y"; Google's "Showing results for" vs "Did you mean"), and sometimes **strikes through the unmatched terms** (Amazon). Dead-end zero-results pages are still common in e-commerce, and Baymard treats them as a failure. For "backfill", the near misses must be visually and verbally separated from exact hits and must **say which constraint they fail**.

### Cited Findings
- Baymard (published 4 Feb 2019, updated 18 Feb 2025): "nearly 50% of sites fail to provide users with effective ways to recover from a search that yields no results". Recommended recovery elements include related categories and alternative queries; showing "the top 3–5 products for each alternate query"; and, if only one alternate query returns results, applying it automatically **with a notice explaining the change**. Search tips alone are not enough because users rarely read them. — [Baymard: No results page](https://baymard.com/blog/no-results-page)
- Baymard's benchmark summary: 68% of e-commerce sites have a "No Results Page" that is essentially a dead end offering little more than generic search tips. — [Baymard research article](https://baymard.com/research-articles/no-results-page) (search snippet; the percentage differs from the ~50% in the blog, likely a different benchmark year)
- Empathy partial-results guidance: tell users there were no exact matches, clearly show the original query, and show the alternative query used. Example copy: "We don't have 'chickpea veggie burgers', maybe you are interested in… 'veggie burgers'". — [Empathy docs: Partial results](https://docs.empathy.co/understand-empathy-platform/search-features/partial-results-overview.html)
- Google distinguishes "Did you mean" (user chooses) from "Showing results for" (system substituted, with an option to search the original). Amazon returns partial matches and **strikes through the terms that didn't match**, guiding reformulation. — [UX Magazine: Designing search, staying on track](https://uxmag.com/articles/designing-search-staying-on-track) (per search summary; I did not open the article)
- Luigi's Box returns both the original and rewritten query in the API so the UI can render "Showing results for X instead of Y". — [Luigi's Box docs](https://docs.luigisbox.com/search/guides/features-overview.md)
- Algolia's relaxation mechanisms (`removeWordsIfNoResults`, optional words, OR matching, fallback "set of related but less relevant results") show that backend relaxation is standard. Its docs give **no UI guidance** on telling users that results were relaxed. — [Algolia: Empty or insufficient results](https://www.algolia.com/doc/guides/managing-results/optimize-search-results/empty-or-insufficient-results)
- PAIR guidebook: when no result is possible, explain why and suggest a next step. Offer the "closest reasonable option" like a good waiter, and use "did you mean" checks. — [Google PAIR: Errors + Graceful Failure](https://pair.withgoogle.com/chapter/errors-failing/)
- Venkit et al. recommendation #16: give no answer when the information cannot be found, rather than padding. — [arXiv 2410.22349](https://arxiv.org/html/2410.22349v1)
- Shape of AI: "Empty states maintain trust, filler content erodes it." — [Shape of AI: Citations](https://shapeof.ai/patterns/citations)

### Inferences
- **Two clearly separated sections**, never interleaved:
  1. **"Khớp bộ lọc (N)"**: exact hits, solid cards, used by the answer text.
  2. **"Gần giống nhưng KHÔNG thỏa bộ lọc (M)"**: muted cards (dashed border or lower contrast) with a persistent badge "Không thỏa: …". This section is collapsed by default when N > 0, and expanded with an explanatory header when N = 0.
- Each near-miss card states **which constraint failed**, using Amazon-style strike-through applied to the filter sentence: "~~chim trước còi xe~~ — có chim và còi xe nhưng chim xuất hiện **sau**", or "~~còi xe~~ không phát hiện". This is only possible if the backend returns, or the UI can compute, a per-constraint satisfied/unsatisfied flag; worth checking the API.
- The **answer text must cite only exact hits**. If N = 0, the answer should say so first ("Không có bản ghi nào thỏa 'chim trước còi xe'."), following Venkit #16, then point to the near-miss section ("Có M bản ghi gần giống — xem bên dưới"), following Empathy and Baymard. Never phrase near misses as answers.
- Since the mode is called "backfill", the UI copy should avoid the internal term. Use "bổ sung bản ghi gần giống" with a one-line tooltip.

### Gaps
- I found no study measuring whether users confuse "related" results with exact matches in AI or RAG answers. The guidance above comes from e-commerce and query-rewrite practice.
- I did not read Baymard's premium findings, which hold most of the detailed evidence.

---

## 5. Error, empty and loading states for AI parsing (LLM offline, nothing parsed, zero results, slow responses)

### Takeaway
Graceful degradation means three things: say specifically what failed and what still works, **return control to the user** (manual filters), and never block the stable path on the AI path (PAIR, HAX G9/G17). For waits, NN/g's thresholds give a simple rule: nothing under 1 s, a local skeleton or spinner for 1–10 s, and a progress indicator plus cancel beyond 10 s. Evidence that skeletons "feel faster" is mixed.

### Cited Findings
- PAIR error types: context errors, **failstates** (be specific about what the system can't do) and background errors. Guidance: tell users specifically what the system needs instead of a bare error; when no result is possible, explain why and suggest a next step; **return control to the user** with enough situational awareness to continue; "preserve habits" by putting unpredictable AI output in a designated area so users can revert to a stable interaction; keep messages humble and plain ("human, not machine"). — [Google PAIR: Errors + Graceful Failure](https://pair.withgoogle.com/chapter/errors-failing/) (no version date on the page)
- HAX G9 "Support efficient correction", G10 "Scope services when in doubt", G17 "Provide global controls". — [Microsoft Research](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design/)
- NN/g "Skeleton Screens 101" (Tankala, 4 Jun 2023, reviewed 2 Sep 2026):
  - **Under 1 s**: no indicator.
  - **Under 10 s**: a skeleton or spinner; a spinner suits a single module, a skeleton suits a full-page load.
  - **Over 10 s**: a progress bar with a time estimate.
  - Avoid shimmer that distracts or harms accessibility, and frame-only skeletons.
  - Skeletons "do not replace performance-optimization efforts".
  — [NN/g: Skeleton screens](https://www.nngroup.com/articles/skeleton-screens/)
- Viget's small study ran against its own hypothesis: the spinner group rated their wait more positively and perceived shorter waits than the skeleton group. — [Viget: A Bone to Pick with Skeleton Screens](https://viget.com/articles/a-bone-to-pick-with-skeleton-screens) (search summary; small sample). This conflicts with the common claim that skeletons feel faster.
- NN/g: percent-done indicators are the most informative wait feedback for longer delays. — [NN/g: Progress indicators](https://nngroup.com/articles/progress-indicators) (search snippet)
- Linear's AI filter uses a skeleton state while the parse is in flight and tells users to rephrase when results are off. — [Obvio teardown](https://obviostudio.substack.com/p/linear-ai-filter); [Linear changelog](https://linear.app/changelog/2023-06-01-ai-filters)
- NN/g: place limitation messages and disclaimers near the input box with an attached action, not in footers. — [NN/g](https://www.nngroup.com/articles/explainable-ai/)
- The NL-filter pattern says not to replace manual filters for power users. — [AI UX Playground](https://aiuxplayground.com/pattern/nl-filter)

### Inferences
State table for the demo (copy in VI, with EN in the toggle):

| State | Trigger | UI |
|---|---|---|
| Idle | — | Input with 2–3 example questions as clickable chips (HAX G1: shows what the system can do). Manual "Thêm bộ lọc" always visible. |
| Parsing (<1 s) | `/retrieval/parse` pending | No indicator; disable the "Hiểu câu hỏi" button only. |
| Parsing (1–10 s) | still pending | Inline skeleton of the chip sentence in the "Chúng tôi hiểu…" panel, with a **Hủy** button (AbortController). The rest of the page stays usable. |
| Parsing (>10 s) | slow local LLM | Text "Mô hình cục bộ đang xử lý… (đã 12 s)" + Hủy + "Nhập bộ lọc thủ công". |
| Parser offline (HTTP 503) | LLM server down | Non-blocking banner at the input: "Bộ hiểu câu hỏi (LLM cục bộ) đang tắt. Bạn vẫn có thể chọn bộ lọc thủ công." with a button that opens the manual builder, pre-filled with any classes the client can match by keyword, marked as unconfirmed. Retry is available. No red error page. |
| Nothing parsed | Valid response, empty filter | "Không nhận ra lớp âm thanh nào trong câu hỏi." + list of supported classes (chip picker) + the original question kept in the input. The search button stays disabled with a reason tooltip, since an empty filter must not be sent. |
| Zero exact hits | Retrieval returns 0 exact | The answer states it, then the near-miss section expands (§4). Suggest relaxing a specific chip: "Bỏ ràng buộc 'trong vòng 10 s'?" as one-click relaxations (Baymard: alternative queries). |
| Retrieval error | 5xx | Keep the chips and the last results, show the error inline with Retry. |

- Preserve the user's typed question in every failure state; never clear it.
- The search button's disabled state needs a visible reason ("Cần ít nhất một bộ lọc"), not just greyed-out styling.

### Gaps
- I did not research LLM streaming or token-progress UIs, since the answer here is templated and appears all at once.
- I did not find primary sources on cancellation patterns ("Stop generating") beyond general practice.

---

## 6. Explaining retrieval modes to lay users (segmented control vs advanced settings)

### Takeaway
With 4 short, mutually exclusive options that apply immediately, a **segmented control** (or a visible radio group) beats a bare `<select>`. Design systems cap segmented controls at about 2–5 text options, and NN/g criticises dropdowns for very few options when space allows. Because the modes are a research comparison rather than a lay-user need, the precedents support defaulting to the recommended mode and putting the comparison in an "Advanced" disclosure.

### Cited Findings
- NN/g's dropdown article cites USWDS: use radio buttons for fewer than 7 items, and criticises a dropdown used for only 3 options when there was screen space. Visible options spare users from hunting. — [NN/g: Dropdowns](https://nngroup.com/articles/dropdown-list)
- GitHub Primer: segmented controls are for 2–5 text-labelled choices (or up to 6 icon-only); beyond that use radios or a dropdown. They should only change a value, not navigate or toggle content visibility (use tabs for that). — [Primer: Segmented control](https://primer-2c7fa6ab7d-26441320.drafts.github.io/components/segmented-control) (a drafts URL of the Primer docs)
- ServiceTitan Anvil: radios usually need a submit, so segmented controls suit selections that affect the UI immediately. — [Anvil: Segmented control](https://anvil.servicetitan.com/web/components/segmented-control)
- HAX G2 "Make clear how well the system can do what it can do", G17 "Provide global controls". — [Microsoft Research](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design/)
- Shape of AI: let users rescope sources and filters without restarting. — [Shape of AI: Citations](https://shapeof.ai/patterns/citations)

### Inferences
- Use a segmented control **"Chế độ tìm"** with 4 options and plain-language labels, each with a one-line helper under the control that changes with the selection (not a hover-only tooltip, which fails on touch and keyboard):
  - **Theo bộ lọc**: "Chỉ bản ghi thỏa đúng điều kiện."
  - **Theo ý nghĩa**: "Xếp theo độ giống câu hỏi, không kiểm điều kiện."
  - **Kết hợp**: "Lọc đúng điều kiện rồi xếp theo ý nghĩa."
  - **Kết hợp + gần giống** (backfill, recommended or default): "Bản ghi khớp trước, sau đó bản ghi gần giống (ghi rõ là không thỏa)."
- In the semantic-only mode, results do **not** satisfy the filter by construction, so the answer text should warn: "Chế độ này không kiểm điều kiện thời gian". This applies the §4 labelling to the whole result set.
- Since the demo audience includes a thesis committee comparing modes, keep the control visible (not buried) but default it to the recommended mode and mark that option "Khuyến nghị".

### Gaps
- I found no NN/g article dedicated to segmented controls. The guidance comes from design systems, which are practitioner sources.
- I found no research on explaining **retrieval** modes (lexical, semantic, hybrid) to lay users.

---

## 7. Bilingual (VI/EN) toggles and labels

### Takeaway
For a two-language toggle, the authoritative pattern (US Web Design System) is a header button labelled with the **other language's name in that language** ("English" on the VI page, "Tiếng Việt" on the EN page), with no flags, correct `lang` attributes, and no auto-switching by locale.

### Cited Findings
- USWDS "Select a language — two languages": label options in the native language; "Do not use flags or country codes to indicate languages"; place the toggle top right, in the header so it stays visible, as a standalone element not combined with navigation; set `<html lang>` and tag the button text's language (`<span lang="es">Español</span>`); don't create dead ends; "Avoid auto-redirecting language based on detecting location or browser settings". — [Digital.gov USWDS: two languages](https://designsystem.digital.gov/patterns/select-a-language/two-languages/)
- Practitioner guides agree that flags represent countries, not languages, recommend native-script names, and suggest `aria-current` for the active language. — [Smashing Magazine: Language selector UX](https://smashingmagazine.com/2022/05/designing-better-language-selector) (2022, snippet only); [Localize: why flags are bad](https://localizejs.com/articles/why-using-flag-icons-can-confuse-your-users)
- Sentence-style forms need per-language copywriting, because automated translation of the fragments around fields breaks. — [Adrian Roselli](https://adrianroselli.com/2021/08/sentence-forms-not-mad-libs.html)
- The NL-filter pattern warns against NL parsing in "Locales where parser quality is unproven". — [AI UX Playground](https://aiuxplayground.com/pattern/nl-filter)

### Inferences
- Use a header toggle reading **"English"** or **"Tiếng Việt"**, with `lang` set on the root and on the label span.
- Separate **UI language** from **question language**: the parser accepts both regardless of the toggle. Don't auto-switch UI language from the question's language (USWDS's no-auto-redirect principle).
- Class names in chips: show the localized display label ("chim" / "birds"), with the canonical `class_id` (`birds`) available in a tooltip or the evidence card. This matches the project rule of never translating `class_id` while keeping lay labels.
- The project's evaluation history (validation only) reports parser exact-match accuracy of 0.855 on template questions and 0.925 on paraphrases. The bilingual parser is good but not perfect, which justifies always-editable chips. This figure comes from the project's own measurements (CLAUDE.md log, `query_parser_20260928`), not from external research.
- Number formatting: Vietnamese uses a decimal comma ("23,1 s"). Format time spans with `Intl.NumberFormat('vi-VN')` / `('en')` according to the UI language.

### Gaps
- I found no research specific to bilingual **AI search** UIs (e.g. answers in one language and evidence in another).

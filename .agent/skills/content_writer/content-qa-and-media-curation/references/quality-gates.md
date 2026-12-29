# Quality Gates & Pre-Flight Checklists

This reference defines the strict, non-negotiable verification criteria that every marketing asset must pass before advancing to delivery. Synchronized with [`AGENTS.md`](../../../../../AGENTS.md) and [`GEMINI.md`](../../../../../GEMINI.md).

---

## 1. Universal Workflow & Architecture Gates

* [ ] **Folder Structure Compliance**: All assets for a given sprint and week reside in `Sprint-[XX]/Week-[YY]/` (e.g., `Sprint-01/Week-04/`, `Sprint-09/Week-04/`).
* [ ] **All 5 Deliverable Files Present**: `video-script.md`, `blog-post.md`, `email-blast.html`, `email-blast.md`, `social-media-carousel.md`.
* [ ] **Three-Brand Alignment Gate (`BRD-01`)**:
  - Sprints 01–02 → **Ofia.ng** (`https://www.ofia.ng`), *The Ofia Commerce Brief*, legal entity **Ofia Enterprise Growth**, author `@Grace Jude`.
  - Sprints 03–06 → **ResultsPro.ng** (`https://www.resultspro.ng`), *The ResultsPro Institutional Dispatch*, legal entity **ResultsPro Educational Support**, author `@Ifeanyi Felix`.
  - Sprints 07–08 → **ComplianceHub.ng** (`https://www.compliancehub.ng`), *The ComplianceHub Regulatory Brief*, legal entity **ComplianceHub Regulatory Technologies Limited**, author `@Ifeanyi Felix`.
* [ ] **Anti-Fluff Enforcement (`VOX-01`)**: Zero occurrences of banned buzzwords (*revolutionize, seamless, seamlessly, game-changer, delve into, in today's fast-paced digital world, supercharge, unlock the power of, tapestry, beacon*).
* [ ] **Sprint Product Positioning (`PRD-01`)** & **Screen Route Fidelity (`SLG-01`)**: Accurately pitches the designated sprint product and authentic routes in [`brand-and-sprint-matrix.md`](../../content-lead-orchestrator/references/brand-and-sprint-matrix.md).
* [ ] **Blog Featured Image Prompt Gate (`IMG-01`)**: Every `blog-post.md` includes the 3D Disney Pixar visual prompt block right below the Hero provocative question.
* [ ] **Real News, Correlated Photojournalism, Zero AI Images & Zero Logos Gate (`IMG-02`)**: Verified Nigerian institutional, corporate, architectural, fashion, education, and approved Nigerian media domains only (`wsrv.nl` + `referrerpolicy="no-referrer"`, HTTP-200 verified), strictly on-topic to the sprint industry (zero off-topic sports/crime/filler), zero amateur Wikimedia Commons tourist/roadside/lagoon snapshots, zero AI-generated images, zero Unsplash/Pexels/Shutterstock, zero isolated logos/crests/badges/maps/posters, exact source article URLs.
* [ ] **Zero Image Repetition Gate (`IMG-03`)**: Strictly zero URL-decoded image URL OR filename basename reuse across the entire repository or between a week's blog and email.
* [ ] **Blog Visual Allocation & Write-First 3rd-Level Reference Gate (`IMG-04`)**: Minimum **4 visually inspected, landscape or square (`width >= height`) `wsrv.nl` photos** per blog post in `max-width: 540px; max-height: 390px; object-fit: cover; border-radius: 8px;` containers + real-sourced HTML/CSS data chart (zero portrait images, zero HTML Before-and-After boxes, zero raw route/API slugs, zero irrelevant news detours or politician photos).
* [ ] **Mandatory Narrative Image Integration Gate (`IMG-05`)**: Every Hero photo, inline blog figure, Email Cover Story photo, Curated Brief thumbnail (all 3), and Industry News Spotlight photo is explicitly cited in surrounding prose in BOTH `.md` and `.html`.
* [ ] **Named-Person Photojournalism Identification Gate (`IMG-06`)**: Whenever a photo depicts an identifiable, named individual, BOTH `alt` AND the visible `<p>` caption beneath the image explicitly state full name and title/role. Every editorial image in `email-blast.html` includes a visible `<p>` caption matching `email-blast.md`.
* [ ] **Slot-Brief Visual Fit Gate (`IMG-07`)**: Every embedded image has an explicit Visual Slot Brief written during drafting, was sourced via targeted web search for that slot, and passed visual inspection (`read_file`) confirming it genuinely depicts the brief (zero amateur Wikimedia Commons tourist/roadside/lagoon snapshots, zero event-backdrop crowds, zero cheque-handover stages, zero watermarks, zero mismatched informal stalls).
* [ ] **HTML Email Architecture Parity Gate (`EML-01`)**: 100% `.md` ↔ `.html` parity across all 10 sections.
* [ ] **Native Markdown Tables Gate (`TAB-01`)**: Native GFM tables only; zero ASCII box art or fenced code block tables.
* [ ] **Zero Calculations & Rich Industry Citations Gate (`CALC-00`)**: Strictly zero `$$`, `calculating`, `calculation`, `calculations`, `the math showing`, `mathematics`, or algebraic formulas (even in HTML comments).
* [ ] **Execution Hygiene Gate (`EXEC-01`)**: Zero shell/Python scripts for editing deliverables; clean Unicode; zero `&lt;`/`&gt;`/`&rarr;`/`&middot;`/`&amp;` in `.md`; zero `<code>` tags or backticked module names in prose; zero `file:///`; zero `[BLOG LINK]`.

---

## 2. Format-Specific Quality Gates

### 2.1 Video Script Gate (`video-script.md`)
* **V-01**: 600–650 spoken words (~4:00–4:30 runtime at 140 WPM).
* **V-02**: Dual-track Talking Head (TH) and Drama Skit separation.
* **V-03**: Pattern interrupt hook in first 10 seconds.
* **V-04**: Scene 1 (High) → Scene 2 (Crash) → Scene 3 (Rewind).
* **V-05**: Split-screen contrast between manual and automated workflows.
* **V-06**: Concrete Naira/time operational metrics (zero `$$` equations).
* **V-07**: Product close with live brand CTA URL.
* **V-08**: Casting guidance, SFX cues, and 60-second vertical cutdown.

### 2.2 Bookmarkable Blog Post Gate (`blog-post.md`)
* **B-01**: Sec 0 & 1 (H1, `@Grace Jude` for Ofia.ng or `@Ifeanyi Felix` for ResultsPro/ComplianceHub, 2-sentence question excerpt, Hero photo + bold question + `IMG-01` prompt + persona story with 3 micro-failures).
* **B-02**: Sec 2 (Industry context, practitioner Case Study, Market Opportunity + real-sourced HTML/CSS Data Chart; zero distracting news/politician filler).
* **B-03**: Sec 3 (4 parallel 1-sentence operational disconnects; no HTML Before-and-After box; zero calculations).
* **B-04**: Sec 4 (10 numbered fixes with 2–3 inline photos, each ending with `**Why it matters:**`).
* **B-05**: Sec 6 (unique inline photo + persona tie-back + 6 clean module bullets).
* **B-06**: Sec 5 (8-row, 3-column native GFM comparison table).
* **B-07**: Sec 7 & 8 (narrative closure + `Ready to Connect Your...?` CTA + 2-sentence epigram + `#tags`).
* **B-08**: 1,500–2,400 prose words, cohesive story, minimum 4 visually inspected high-caliber `wsrv.nl` photos + real-sourced data chart cited in prose, zero raw route slugs.

### 2.3 Cold Outreach & Responsive Email Newsletter Gate (`email-blast.html` & `email-blast.md`)
* **E-01**: Brand publication identity, edition #, date, read time, live domain link.
* **E-02**: 3 `at {{company}}` subject lines + Preview Text + 3-touch Cold Outreach (Days 1, 4, 8) + `Dear {{first_name|Valued Partner}},`.
* **E-03**: Lead Cover Story + unique photo cited in prose + pull-quote + persona callout.
* **E-04**: Section 5 Curated Intelligence Briefs (exactly 3 compact 2-column `width="90"` (`90×70px`) horizontal cards with visible `<p>` captions across all 8 sprints; **no embedded stat bar charts in emails**).
* **E-05**: Industry News Spotlight in BOTH `.md` AND `.html` (`height: 180px; object-fit: cover; border-radius: 0px !important;`).
* **E-06**: Zero-radius primary CTA button to live HTTPS blog URL.
* **E-07**: Product Spotlight, Founding Offer & brand author signature (`— Grace Jude` for Ofia.ng; `— Ifeanyi Felix` for ResultsPro/ComplianceHub).
* **E-08**: Inline CSS, 600px classic Archive-2026 Light Executive card (`box-shadow: 0 4px 20px rgba(0,0,0,0.04);`, `32px` padding), secondary brand-accent CTA button in tinted Product Spotlight, centered footer with physical address, 4 merge tags (`{{name}}`, `{{email}}`, `{{company}}`, `{{unsubscribe_url}}`), and `0` `<code>` tags.
* **E-09**: Official Cloudinary logos (44×44px header, 22×22px footer).
* **E-10**: Local `Dropa-Regular.woff2` `@font-face` (`url('Dropa-Regular.woff2')`, `url('../../Dropa-Regular.woff2')` — never `cdn.ofia.ng/fonts`).
* **E-11**: Strict brand palette & `border-radius: 0px !important;`.
* **E-12**: Light Executive UI (zero `#0F172A`, `#000000`, `#1E293B` background blocks).
* **E-13**: Sync `content-data.js` and `content-data.json` via `sync-hub.sh`.

### 2.4 Social Media Omnichannel Pack Gate (`social-media-carousel.md`)
* **S-01**: LinkedIn long, short, 6–8 slide carousel, poll, first comment.
* **S-02**: X 7-tweet thread + standalone post `< 280` chars.
* **S-03**: Facebook operator narrative + live CTA.
* **S-04**: Instagram carousel caption + Threads post `< 500` chars.
* **S-05**: Live HTTPS CTAs, zero `[BLOG LINK]`, zero `file:///`, zero HTML entities.

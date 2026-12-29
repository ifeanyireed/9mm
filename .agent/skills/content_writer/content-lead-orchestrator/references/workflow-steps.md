# Sequential Multi-Agent Production & Re-Evaluation Workflow

This reference defines the Phase 0–5 workflow for producing or re-evaluating the 5-file weekly marketing suite across all **8 Sprints × 12 Campaigns (96 Weeks)** and **3 Brands**.

> **Execution Rule (`EXEC-01`)**: Perform all reading and editing with native file tools (`read_file`, `write_file`, `edit_file`) and coordinated subagents—**strictly zero shell/Python scripts** to edit deliverables or deduplication files.

---

## Phase 0: Sprint Routing & Lead Context

1. **Route Brand, Palette, Logo, Author & Legal Entity**: Consult [`brand-and-sprint-matrix.md`](./brand-and-sprint-matrix.md) for Ofia.ng (Sprints 01–02, `@Grace Jude`), ResultsPro.ng (Sprints 03–06, `@Ifeanyi Felix`), or ComplianceHub.ng (Sprints 07–08, `@Ifeanyi Felix`).
2. **Ingest Calendar, Lead Friction & Sprint Persona**: Read `CALENDAR_DATA` and the matching lead tab in [`9MMP.html`](../../../../../9MMP.html) alongside the sprint persona and statutory/operational thesis.
3. **Verify Directory**: Ensure `Sprint-[XX]/Week-[YY]/` exists.

---

## Phase 1: Video Script Production (`video-script.md`)

Use `video-script-writer` to draft the 6-part dual-track Talking Head + Drama Skit (~600–650 spoken words, ~4:15 runtime at 140 WPM) covering Cold Open → Scene 1 (The High) → Scene 2 (The Crash + Split-Screen) → TH Operational Economics (zero `$$` equations) → Scene 3 (The Rewind) → TH Close + 60-second vertical cutdown, using clean executive module names (zero raw route slugs).

---

## Phase 2: Long-Form Blog Post Production (`blog-post.md`) — Write First → Slot Visual Brief → Targeted Search

1. Use `blog-editorial-writer` to write the 8-Section Cohesive Story Blueprint (~1,500–2,400 prose words) anchored in one relatable Nigerian persona, with `IMG-01` 3D Disney Pixar prompt, real-sourced HTML/CSS Data Chart (plain `&`, zero `CALC-00`), 10 numbered fixes (`**Why it matters:**`), 8-row 3-column GFM comparison table + Practical Tool Review, and 6 clean module bullets.
2. During writing, author an explicit **Visual Slot Brief** for each image slot (`min 4` slots), then run targeted web searches per slot, verify `pixelWidth >= pixelHeight` (`sips`), inspect every candidate via `read_file` against its slot brief, and embed globally unique `wsrv.nl` photos (`max-width: 540px; max-height: 390px; object-fit: cover; border-radius: 8px;`) explicitly cited in prose.

---

## Phase 3: Cold Outreach & Responsive Email Blast (`email-blast.md` & `email-blast.html`)

Use `email-campaign-writer` to draft full-parity `.md` and `.html` files with 3 `at {{company}}` subject lines, 3-touch cold outreach (Days 1, 4, 8), `Dear {{first_name|Valued Partner}},`, Cover Story, 3 Curated Intelligence Briefs, Industry News Spotlight (180px image, zero calculations), 5 slot-matched landscape/square (`width >= height`) photos with visible `<p>` captions, Light Executive UI (`border-radius: 0px !important;`), live HTTPS Blog CTA button, Product Spotlight + Founding Offer, brand author signature (`— Grace Jude` or `— Ifeanyi Felix`), and official legal entity footer.

---

## Phase 4: Omnichannel Social Media Pack (`social-media-carousel.md`)

Use `social-carousel-writer` to draft LinkedIn (long, short, 6–8 slide carousel, poll, first comment), X (7-tweet thread + <280 char post), Facebook, and Instagram + Threads (<500 chars) with live HTTPS CTAs, clean executive module names, and clean Unicode.

---

## Phase 5: Cross-Asset QA, Content Hub Sync & Progress Logging

1. **Run QA Audit**: Verify all deliverables against `content-qa-and-media-curation` (`ERRORS: 0`, including `IMG-07` slot-brief visual fit).
2. **Update Progress Tracker**: Update [`AGENT/Progress-Tracker.md`](../../../../../AGENT/Progress-Tracker.md) natively via `edit_file`.
3. **Sync Content Hub**: Run `bash /Volumes/ReedBreedCC/9mm/sync-hub.sh` to refresh `content-data.js`, `content-data.json`, `contenthub.html`, and `index.html`.

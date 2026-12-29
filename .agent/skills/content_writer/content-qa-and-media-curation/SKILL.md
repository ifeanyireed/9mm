---
name: content-qa-and-media-curation
description: >-
  Audits weekly content suites and curates verified, globally deduplicated Nigerian
  photojournalism using Slot-First Visual Briefs and targeted web search. Use when
  verifying IMG-01 through IMG-07 (including visual fit against slot briefs and
  named-person identification), checking wsrv.nl HTTP-200 status and URL-decoded global
  uniqueness, enforcing CALC-00, VOX-01, and EXEC-01, and running pre-flight QA gates
  before syncing the Content Hub.
---

# Content QA & Media Curation

Enforces all repository-wide media, deduplication, anti-fluff, zero-calculation, and HTML parity standards documented in [`quality-gates.md`](./references/quality-gates.md).

## Slot-First Media Curation & Visual Fit Rules (`IMG-01`–`IMG-07`)

1. **Slot-First Visual Brief → Targeted Web Search (`IMG-07`)**: Never dump generic category images first and bend prose around them. For every visual slot (`min 4` in `blog-post.md`, `5` in `email-blast.*`), read/write the section first, define a **Visual Slot Brief** (subject/action, modern setting/mood, strict disqualifiers), and then run a **targeted web search** (`search_web` targeting crisp, real, publicly available Nigerian/African corporate, institutional, architectural, fashion, education, and verified news media photography) specifically for that slot's best fit. **Zero amateur Wikimedia Commons tourist/roadside/lagoon snapshots, Unsplash, Pexels, Shutterstock, or AI-generated images anywhere.**
2. **Visual Fit Disqualifiers & Landscape/Square Gate (`width >= height`)**: Download candidate thumbnails (`w=800`) to `/tmp` or brain scratch, check `pixelWidth >= pixelHeight` via `sips`, and visually inspect EVERY selected photo via `read_file` (`MediaResolution: "low"`) directly against its Visual Slot Brief—immediately rejecting:
   - Any vertical portrait photo (`height > width`),
   - Amateur Wikimedia Commons tourist/roadside/lagoon snapshots,
   - Event-backdrop group lineups or cheque-handover stage ceremonies,
   - Photographer watermarks or phone camera banner overlays,
   - Informal roadside stalls when the story is about modern offices/studios,
   - Isolated corporate logos, crests, badges, maps, cartoons, or AI illustrations,
   - Politician/monarch portraits inside blog posts.
3. **Proxy Wrapping & Live HTTP-200 Verification**: Wrap every editorial image with `https://wsrv.nl/?url=SOURCE_IMAGE_URL&w=800&output=jpg` plus `referrerpolicy="no-referrer"`, and verify live `HTTP 200`. All embedded HTML/CSS data charts belong in `blog-post.md` only (skipped in `email-blast.*`) and must cite real publicly sourced data (plain `&` in `.md`, never `&amp;`).
4. **Zero Global Image Repetition (`IMG-03`)**: Check **URL-decoded** `urllib.parse.unquote(url)` AND **image filename basename** across every `Sprint-*/Week-*/*` and `Archive-2026-12Sprints/Sprint-*/Week-*/*` file in the repository. No editorial photo may ever be used twice across any blog or email.
5. **Write-First Visual Reference Rule (`IMG-04` / `IMG-05`)**: In `blog-post.md`, write the argument first and embed a **minimum of 4 visually inspected, slot-matched `wsrv.nl` photos** as 3rd-level visual references supporting discussed points + a real-sourced HTML/CSS data chart (zero HTML Before-and-After boxes, zero raw route/API slugs or code backticks, zero irrelevant news detours or politician portraits). Curated related news & photos remain valid inside `email-blast.*` (without embedded stat bar charts). Every embedded visual must be cited in surrounding prose with a contextual caption.
6. **Named-Person Identification (`IMG-06`)**: Whenever a photo depicts an identifiable, named individual, BOTH the `alt` attribute AND the visible `<p>` caption beneath the image (in `blog-post.md`, `email-blast.md`, and `email-blast.html`) MUST state their full name and title/role.

## Critical Hygiene Gates

* **`CALC-00` (Zero Calculations)**: Strictly zero `$$`, `calculating`, `calculation`, `calculations`, `the math showing`, `mathematics`, or algebraic formulas—**not even inside HTML comments** (write `<!-- Industry News Spotlight -->`).
* **`VOX-01` (Anti-Fluff)**: Zero `revolutionize`, `seamless`, `seamlessly`, `game-changer`, `delve into`, `in today's fast-paced digital world`, `supercharge`, `unlock the power of`, `tapestry`, `beacon`.
* **`EXEC-01` (Native Editing Only)**: Never use shell/Python scripts to write or edit deliverables; use `write_file`/`edit_file` natively, and use Python strictly for read-only QA audits.
* **Clean Markdown & Light UI**: Zero `&lt;`/`&gt;`/`&rarr;`/`&middot;`/`&amp;` in `.md`, zero `<code>` tags or raw route slugs in prose, zero `file:///` links, zero `[BLOG LINK]` placeholders, and zero dark `#0F172A`/`#000000`/`#1E293B` backgrounds in `email-blast.html`.

## References
* [Quality Gates & Pre-Flight Checklists](./references/quality-gates.md) — Complete `V-01`–`V-08`, `B-01`–`B-08`, `E-01`–`E-13`, `S-01`–`S-05`, and `IMG-01`–`IMG-07` gate tables.

## Validation
- Run a read-only Python QA audit verifying `ERRORS: 0` across all 5 files per sprint and 0 URL-decoded image collisions across the entire repository, followed by `bash /Volumes/ReedBreedCC/9mm/sync-hub.sh`.

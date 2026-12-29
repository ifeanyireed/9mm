---
name: blog-editorial-writer
description: >-
  Writes Stream 1 long-form editorial blog posts (blog-post.md) using the 8-Section
  Cohesive Story Blueprint and Slot-First Visual Brief workflow. Use when drafting or
  re-evaluating a weekly sprint blog post with relatable Nigerian personas, slot-matched
  landscape/square photographs, real-sourced HTML/CSS data charts, 10 practical fixes,
  an 8-row 3-column GFM comparison table + Practical Tool Review, 6 module bullets,
  and the IMG-01 3D Disney Pixar featured image prompt.
---

# Blog Editorial Writer

Produces `Sprint-[XX]/Week-[YY]/blog-post.md` (~1,500–2,400 prose words) reading as **one complete, useful story** from start to finish in warm, clear, mobile-friendly 1–2 sentence paragraphs.

## Slot-First Visual Brief Workflow (Mandatory During Writing)

1. **Write the complete blog narrative first** using clean executive module names (zero raw route/API slugs or code backticks).
2. **Author a Visual Slot Brief for every image slot** (`Slot 1` Hero, `Slot 2` Market/Case Study, `Slot 3` & `Slot 4` Practical Fixes / Product Bridge):
   - Specify exact subject & action proving/clarifying that paragraph, modern Nigerian/African setting & mood, and disqualifiers (zero event-backdrop crowds, zero cheque-handover ceremonies, zero informal roadside stalls for modern studios/offices, zero watermarks, zero isolated logos/seals, zero AI illustrations, zero politician/monarch headshots, zero portrait orientation `height > width`).
3. **Run targeted web searches per slot** (`search_web` targeting crisp, real, publicly available Nigerian/African corporate, architectural, institutional, fashion, education, and verified news media photography — banning amateur Wikimedia Commons tourist/roadside/lagoon snapshots, Unsplash, Pexels, Shutterstock, AI illustrations, and `techpoint.africa` which 404s on `wsrv.nl`) to find the single best-fitting real landscape/square (`width >= height`) photo for that specific slot.
4. **Verify HTTP 200, `pixelWidth >= pixelHeight` (`sips`), and inspect via `read_file`** directly against the Visual Slot Brief before embedding. Reject and re-search any weak fit.

## Mandatory 8-Section Blueprint

1. **Sec 0 — Header, Meta Hook, Hero & `IMG-01`**:
   - H1 Title (`Why ...: 10 Ways to ...` or `[Problem]: 10 Ways to ...`), metadata (`@Grace Jude` for Ofia.ng Sprints 01–02; `@Ifeanyi Felix` for ResultsPro.ng Sprints 03–06 and ComplianceHub.ng Sprints 07–08), 2-sentence question-led excerpt.
   - Embedded Hero Cover Image (`max-width: 540px; max-height: 390px; object-fit: cover;`, `border-radius: 8px`, `wsrv.nl`, `referrerpolicy="no-referrer"`) followed immediately by a single-sentence bold provocative question.
   - `IMG-01` 3D Disney Pixar Featured Image Prompt block using [`pixar-character-guide.md`](./references/pixar-character-guide.md).
2. **Sec 1 — Opening Persona Story (`The Busy [Business/Institution] That Was...`)**:
   - Open on a busy day at the Nigerian persona's location (explicitly citing the Hero photo above), pivot with *"But [Name] has a problem."*, walk through 3 everyday micro-failures, and close with *"What it lacks is a connected [system]."*
3. **Sec 2 — Industry Context, Case Study & Real-Sourced Data Chart**:
   - Present concrete sector reality (Practitioner Case Study + Market Opportunity) backed by a slot-matched landscape/square photo and an **Embedded Light-Executive HTML/CSS Data Chart** citing real publicly available sourced data (use plain `&`, never `&amp;`).
4. **Sec 3 — Core Diagnosis**: Revisit the persona and stack **4 parallel 1-sentence operational disconnects** across departments (no HTML Before-and-After box).
5. **Sec 4 — 10 Practical Fixes (`10 Ways to...`)**:
   - Numbered `1`–`10` with **2–3 unique slot-matched inline photos** interspersed and cited in prose.
   - Each item strictly follows: Action-Verb Heading → Friction/Scenario → Connected Solution → `**Why it matters:** [1-sentence operational benefit].`
6. **Sec 5 — 3-Column Comparison Table & Practical Tool Review**: Clean **8-row, 3-column** native GFM table (`Business activity` | `Disconnected [operations]` | `Connected [operations]`) paired with a **Practical Tool Review Scorecard** comparing common Nigerian operator stacks and showing specifically how our platform outperforms them.
7. **Sec 6 — Product Bridge**: Persona tie-back + *"Depending on the configured modules, [businesses/institutions] can use the platform to support:"* + **6 clean plain-English module bullets**.
8. **Sec 7 & 8 — Narrative Closure, CTA & Tags**: Close the persona's arc, add `Ready to Connect Your...?` CTA with live product URL, memorable **2-sentence epigram**, and `#tags`.

## Centered Non-Full-Width Image Container

```html
<div style="max-width: 540px; margin: 20px auto; text-align: center;">
  <img src="https://wsrv.nl/?url=SOURCE_IMAGE_URL&w=800&output=jpg" alt="Descriptive contextual alt text" referrerpolicy="no-referrer" loading="lazy" style="max-width: 540px; width: 100%; height: auto; max-height: 390px; object-fit: cover; border-radius: 8px; border: 1px solid #E2E8F0; display: block; margin: 0 auto;" />
  <p style="font-size: 13px; color: #64748B; margin-top: 8px; line-height: 1.5; font-style: italic; text-align: left;">Contextual journalistic caption explaining what the photo shows and how it connects to this section. (Photo: Publication)</p>
</div>
```

## Validation
- Confirm **Slot-First Visual Briefs** matched to **minimum 4 visually inspected, landscape or square (`width >= height`) `wsrv.nl` photos** + real-sourced HTML/CSS Data Chart, zero portrait images, zero HTML Before-and-After box, zero raw route/API slugs or code backticks, zero irrelevant news/politician photos, zero reuse in `email-blast.*`, `IMG-01` prompt block, `IMG-06` full name + role in `alt` and `<p>` captions if a named individual is shown, `10` `**Why it matters:**` lines, `8`-row GFM table + Practical Tool Review, `6` module bullets, and zero `CALC-00`/`VOX-01`/`&amp;` HTML-entity violations.

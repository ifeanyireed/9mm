---
name: email-campaign-writer
description: >-
  Produces Stream 2 cold outreach sequences and responsive 600px Light Executive HTML
  newsletters (email-blast.md and email-blast.html) with 100% parity. Use when
  creating or updating weekly email campaigns with 3 at {{company}} subject lines,
  3-touch cold outreach (Days 1/4/8), Cloudinary logos, Cover Story, 3 Curated
  Intelligence Briefs, Industry News Spotlight (180px image, zero calculations),
  visible captions under all 5 editorial images, and CAN-SPAM footers.
---

# Email Campaign Writer

Produces paired `Sprint-[XX]/Week-[YY]/email-blast.md` and `email-blast.html` deliverables with 100% content and link parity across all 10 required sections.

## Brand Styling Tokens

| Brand (Sprints) | Publication Title | Cloudinary Logo (`44px` header / `22px` footer) | Palette | Legal Entity |
| :--- | :--- | :--- | :--- | :--- |
| **Ofia** (01–02) | *The Ofia Commerce Brief* | `https://res.cloudinary.com/iqwyufpt/image/upload/v1795139974/9mm/ofia_logo.svg` | `#2A6BE0` / `#EF8B3C` / `#FAF9F6` | **Ofia Enterprise Growth** |
| **ResultsPro** (03–06) | *The ResultsPro Institutional Dispatch* | `https://res.cloudinary.com/iqwyufpt/image/upload/v1795139977/9mm/resultspro_logo.png` | `#1A48B6` / `#FE0B10` / `#EFF6FF` | **ResultsPro Educational Support** |
| **ComplianceHub** (07–08) | *The ComplianceHub Regulatory Brief* | `https://res.cloudinary.com/iqwyufpt/image/upload/v1795139981/9mm/compliancehub_logo.png` | `#064E3B` / `#D97706` / `#D1FAE5` | **ComplianceHub Regulatory Technologies Limited** |

## Mandatory 10-Section Architecture

1. **Subject Line Matrix** (`email-blast.md`): 3 angles (Pain Hook, Curiosity/Warning Hook, Metric/SLA Hook) — **all 3 incorporating `at {{company}}`** — plus Preview Text.
2. **3-Touch Cold Outreach Sequence** (`email-blast.md`): Days 1, 4, and 8 with `{{first_name}}`, `{{company}}`, `{{email}}`, `{{unsubscribe_url}}`, and CAN-SPAM footers.
3. **Top Utility Bar & Executive Masthead**: Edition number, date, read time, live domain link, and **3-line Executive Masthead** (`44×44px` Cloudinary logo + uppercase accent eyebrow + bold `20px` brand-colored `<h1>` + `12px` subtitle, with `border-bottom: 3px solid <accent>`).
4. **Editor's Opening Letter**: Standardized greeting `Dear {{first_name|Valued Partner}},` in both `.md` and `.html`.
5. **Lead News Cover Story**: Define a Visual Slot Brief, then search for an exact on-topic Nigerian news article + unique landscape/square (`width >= height`) `wsrv.nl` photo (`height: 220px; object-fit: cover;`, `referrerpolicy="no-referrer"`) visually inspected against the brief and explicitly cited in prose, visible `<p>` caption, journalistic dateline (`<strong>CITY</strong> —`), pull-quote, `Read full story...` link, and tinted `► WHAT THIS MEANS FOR [PERSONA]:` callout.
6. **Section 5: Curated Industry Intelligence & 3-Pillar Briefs (Mandatory on All Brands)**: Exactly **3 compact 2-column horizontal cards** (`border: 1px solid #E2E8F0; padding: 12px; margin-bottom: 20px;`; left `width="90"` cell holding `90×70px` `object-fit: cover` thumbnail + visible caption `<p>` below thumbnail; right cell holding uppercase colored `Intelligence Brief` kicker, numbered `<h3>` link, concise operational takeaway citing the thumbnail, and `Read full story...` link) structured as **1. Practitioner Case Study**, **2. Market Opportunity**, and **3. Practical Tool Review**. **Skip HTML/CSS stat bar charts in emails** (keep real-sourced data charts in `blog-post.md` only). Every thumbnail must be a unique slot-matched publicly sourced `wsrv.nl` photo (`width >= height`, visually inspected, zero amateur Wikimedia Commons tourist/roadside/lagoon snapshots, zero AI-generated images, zero event-backdrop/cheque-handover filler).
7. **Industry News Spotlight (Mandatory in BOTH `.md` AND `.html`)**: 4th real event, unique `wsrv.nl` photo (`width: 100%; height: 180px; object-fit: cover; border-radius: 0px !important;`) + visible `<p>` caption cited in prose, Why It Matters, and clickable source link. **Zero calculations or `<!-- ... (Zero Calculations) -->` comments.**
8. **Primary Call to Action**: Zero-radius bulletproof button linking to the **live HTTPS blog post URL** (never `file:///`), plus `11px` helper subline below.
9. **Product Spotlight & Founding Offer**: Tinted band (`#F8F7F3` for Ofia, `#EFF6FF` for ResultsPro, `#FAF9F6` for ComplianceHub) with sprint-specific positioning box (clean executive module names, zero `<code>` tags or raw route slugs), founding offer callout, **secondary brand-accent CTA button**, and brand author signature (`— Grace Jude` for Ofia.ng; `— Ifeanyi Felix` for ResultsPro.ng & ComplianceHub.ng).
10. **Centered Light Executive Footer**: **22×22px Cloudinary logo** inline beside the official legal entity, copyright, physical address, and all 4 merge tags (`{{name}}`, `{{email}}`, `{{company}}`, `{{unsubscribe_url}}`).

## HTML & Caption Rules
- **Classic Archive-2026 Light Executive UI**: Hidden preheader `<div>`, `#FAF9F6` outer wrapper, 600px `#FFFFFF` main card with `box-shadow: 0 4px 20px rgba(0,0,0,0.04);` and `1px solid #E7E4DC` (or `#E2E8F0` for ResultsPro), `32px` horizontal padding, inline CSS, local `Dropa` (`url('Dropa-Regular.woff2') format('woff2'), url('../../Dropa-Regular.woff2') format('woff2')`) `@font-face` (never `cdn.ofia.ng/fonts/...`), strict `border-radius: 0px !important;`, and **zero dark `#0F172A`, `#000000`, or `#1E293B` backgrounds**.
- **Visible `<p>` Captions**: Every one of the 5 editorial images in `email-blast.html` MUST have a visible `<p>` journalistic caption directly beneath `<img>` / `</a>` (including inside the `width="90"` cell for Brief cards) matching `email-blast.md`, with `IMG-06` full name + role for any identifiable named person.

## Validation
- Verify 100% `.md` ↔ `.html` parity, **0 embedded stat bar charts in emails**, 5 unique slot-matched landscape/square (`width >= height`) `wsrv.nl` images (never reused from `blog-post.md`, 0 amateur Wikimedia snapshots), `5/5` `<p>` captions in `.html`, `width="90"` 2-column Brief cards, `2` Cloudinary logos, `0` dark backgrounds, `0` `<code>`/backticked module clutter, `0` HTML entities in `.md`, and `0` `CALC-00`/`VOX-01` hits.

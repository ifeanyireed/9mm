# 9MM Content Production & Email Campaign Agent Guidelines

This document is the **master repository-wide compliance & execution standard** for all **96 weekly deliverables (8 Sprints × 12 Monthly Campaigns = 480 master files)** across **3 Brands** (**Ofia.ng**, **ResultsPro.ng / Scholars.ng**, and **ComplianceHub.ng**), aligned with the 2027 Mission Plan (`Jan–Dec 2027`). Legacy 2026 12-sprint drafts (980 files) are preserved in [`Archive-2026-12Sprints/`](file:///Volumes/ReedBreedCC/9mm/Archive-2026-12Sprints/). It works in lockstep with the modular skills inside [`.agent/skills/content_writer/`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/) (registered in [`.agent/skills.json`](file:///Volumes/ReedBreedCC/9mm/.agent/skills.json)), [`AGENT/Progress-Tracker.md`](file:///Volumes/ReedBreedCC/9mm/AGENT/Progress-Tracker.md), and [`GEMINI.md`](file:///Volumes/ReedBreedCC/9mm/GEMINI.md).

---

## 1. Zero Unsplash, Zero Logos & Zero Image Repetition Policy
* **Absolute Ban on Stock, AI-Generated & Amateur Tourist Photography**: Never use Unsplash (`images.unsplash.com`), Pexels, Shutterstock, AI-generated images, amateur Wikimedia Commons tourist/roadside/lagoon snapshots, or unrealistic generic stock photography in any email blast, blog post, social media pack, or video script. Every image must be 100% real, crisp, publicly available Nigerian/African corporate, institutional, architectural, fashion, education, or verified news photography.
* **Absolute Ban on Isolated Logos, Crests, Badges, Maps & Promo Posters**: No editorial or news image in any blog post or email blast may be an isolated corporate logo (e.g., `Smile-ID.png`, `lsef-logo`, `british-council.png`), school crest, institutional shield, agency badge, static signboard, graphic map, or promotional ad poster. Every visual asset must be **authentic, real-world Nigerian/African photojournalism** depicting real people, retail floors, warehouses, classrooms, exam halls, boardrooms, or field operations. *(Official Cloudinary brand logos are exempt solely as brand masthead/footer identifiers.)*
* **Zero Image Repetition (No Duplicate Images Anywhere)**: NO NEWS/EDITORIAL IMAGE MAY BE USED TWICE across any email blast or blog post in the entire repository (across both `Sprint-01`..`Sprint-08` and `Archive-2026-12Sprints/`). Every single Hero cover, inline blog figure, email cover story, Curated Brief thumbnail, and Industry Spotlight must feature a distinct, authentic, live Nigerian/African news photo.
* **Approved Image Domains**: All news visual assets, featured thumbnails, and editorial headers must come exclusively from verified Nigerian and African business, technology, education, and governance news portals:
  - **Punch Nigeria**: `https://cdn.punchng.com/...` / `https://punchng.com/...`
  - **Nairametrics**: `https://cdn.nairametrics.com/...` / `https://media.nairametrics.com/...` / `https://nairametrics.com/...`
  - **TechCabal**: `https://techcabal.com/...`
  - **BusinessDay Nigeria**: `https://cdn.businessday.ng/...` / `https://businessday.ng/...`
  - **Daily Trust**: `https://dailytrust.com/...`
  - **Techpoint Africa**: `https://techpoint.africa/...`
  - **Paystack Engineering**: `https://paystack.com/...`
* **Live HTTP 200 Verification & Proxy Wrapping**: Every image URL must be live (HTTP 200) and wrapped with `https://wsrv.nl/?url=...&w=800&output=jpg` plus `referrerpolicy="no-referrer"` to prevent CDN 403 hotlink blocks.

---

## 2. Standardized Email Campaign Architecture (All 96 Deliverables: 8 Sprints × 12 Campaigns)
Weeks 01 to 12 across all 8 sprints must match the exact depth, comprehensive structure, visual polish, and `.md` ↔ `.html` parity:

1. **Subject Line Matrix**: 3 high-converting angles (Pain Hook, Curiosity/Warning Hook, Metric/SLA Hook) — **all 3 incorporating `at {{company}}`** — plus Preview Text.
2. **Cold Outreach Sequence**: **3 distinct touchpoints (Days 1, 4, 8)** (Pain Hook → Warning Signs/Risk → Case Study Proof/Value Offer) with dynamic personalization tokens (`{{first_name}}`, `{{company}}`, `{{email}}`, `{{unsubscribe_url}}`) and CAN-SPAM compliant footers.
3. **Top Utility Bar & Executive Masthead**: Edition number, date, read time, live domain link, and **44×44px official Cloudinary brand logo** aligned side-by-side with the publication title in a 2-column table row (never standing alone on its own line).
4. **Editor's Opening Letter**: Standardized greeting format: `**Dear {{first_name|Valued Partner}},**` in `.md` and `<p>Dear {{first_name|Valued Partner}},</p>` in `.html`.
5. **Lead News Cover Story**:
   - Clickable Markdown/HTML headline: `**HEADLINE: [Headline](URL)**` linking to a real, verifiable Nigerian news article (never bare homepages or mismatched slugs).
   - Actively embedded unique verified Nigerian news image (`<img src="https://wsrv.nl/?url=...&w=800&output=jpg" alt="..." referrerpolicy="no-referrer" style="width: 100%; height: auto; border-radius: 0px !important; display: block;" />`) — **never raw text bullets** (`* **Featured Image**: URL`).
   - Source attribution: `* **Source**: Publication · [Read Full Story →](URL)`.
   - Hard-hitting investigative news lead explicitly referencing the photo, connecting real events to the sprint thesis.
   - Executive pull-quote block.
   - `> **► WHAT THIS MEANS FOR [PERSONA]:**` callout box tailored to the sprint's exact audience (e.g., `SOCIAL RETAIL FOUNDERS`, `SUPPLY CHAIN & LOGISTICS DIRECTORS`, `PROPRIETORS & REGISTRARS`, `COMMISSIONERS & PERMANENT SECRETARIES`, `MANAGING DIRECTORS & COMPANY SECRETARIES`).
6. **Section 5: Curated Industry Intelligence & 5-Pillar Briefs (MANDATORY ON ALL CAMPAIGNS)**:
   - Exactly **3 compact 2-column horizontal Brief cards** (`width="90"` left cell with `90×70px` `object-fit: cover` thumbnail + visible `<p>` caption beneath; right cell with `Intelligence Brief` kicker, numbered `<h3>` link, concise operational takeaway citing the thumbnail, and `Read full story...` link) across ALL 8 sprints (Ofia.ng Sprints 01–02, ResultsPro.ng Sprints 03–06, ComplianceHub.ng Sprints 07–08), structured across **Brief 1 (Practitioner Case Study)**, **Brief 2 (Market Opportunity)**, and **Brief 3 (Practical Tool Review)**. **Skip HTML/CSS stat bar charts in emails** (keep real-sourced data charts in `blog-post.md` only).
   - Each brief includes: clickable headline (`* **1. [Headline](URL)**`), actively embedded unique authentic Nigerian news or real entrepreneur/practice photo (`wsrv.nl` + `referrerpolicy="no-referrer"`), source attribution (`Publication · [Read Full Story →](URL)` or `Practice Case Study / Tool Benchmark`), and concise operational analysis explicitly referencing the visual.
7. **Industry News Spotlight (Zero Calculations — Mandatory in BOTH `.md` AND `.html`)**:
   - Prominent container featuring a **4th noteworthy industry event**, its unique actively embedded article image (`width: 100%; height: 180px; object-fit: cover; border-radius: 0px !important;`), executive summary explicitly referencing the photo, operational takeaway ("Why It Matters"), and direct clickable source link.
   - **Strictly zero calculation sections, cost formulas, or worked math equations** in email copies.
8. **Primary Call to Action**: Prominent zero-radius bulletproof button (`border-radius: 0px !important;`) directing readers to the **live HTTPS URL of the complete blog post teardown** (never `file:///` local paths).
9. **Product Spotlight & Founding Offer**: Sprint-specific product positioning box, founder/partner offer callout, and brand author signature (`— Grace Jude` for Ofia.ng; `— Ifeanyi Felix` for ResultsPro.ng & ComplianceHub.ng, plus brand title).
10. **Centered Light Executive Footer**: **22×22px official Cloudinary brand logo** inline beside the official legal entity and physical address, plus personalization unsubscribe tags (`{{name}}`, `{{email}}`, `{{company}}`, `{{unsubscribe_url}}`).
* **Classic Archive-2026 Email Visual & UI Rules**: Hidden preheader `<div>`, `#FAF9F6` outer wrapper, 600px `#FFFFFF` card (`box-shadow: 0 4px 20px rgba(0,0,0,0.04);`, `32px` padding), inline CSS, local `Dropa` (`url('Dropa-Regular.woff2') format('woff2'), url('../../Dropa-Regular.woff2') format('woff2')`) `@font-face` (never `cdn.ofia.ng/fonts`), 3-line Executive Masthead with `3px` accent border, secondary brand-accent CTA button in tinted Product Spotlight, strict **zero corner radius (`border-radius: 0px !important;`)**, **Light Executive UI** (strictly no dark `#0F172A` / `#000000` / `#1E293B` background blocks), and `0` `<code>` tags. Exact brand hex palettes are defined in [`brand-and-sprint-matrix.md`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/content-lead-orchestrator/references/brand-and-sprint-matrix.md).

---

## 3. Blog Post Image & Visual Reference Policy (Write-First → Slot Visual Brief → Targeted Web Search)
* **Write First, Describe Slot, Then Search**: Never pull a generic pool of images upfront or bend prose around scraped news. Follow the 4-step **Slot-First Visual Brief** workflow:
  1. Write the complete, cohesive blog argument first.
  2. At each visual slot (`min 4` in `blog-post.md`, `5` in `email-blast.*`), write an explicit **Visual Slot Brief** specifying: (a) exact subject and action that proves or clarifies that paragraph, (b) modern setting and mood matching the persona's real Nigerian/African environment, and (c) strict disqualifiers (zero event-backdrop group photos, zero cheque-handover ceremonies, zero informal roadside stalls when writing about modern studios/offices, zero photographer watermarks, zero isolated logos/crests/maps, zero AI illustrations, zero politician/monarch headshots in blogs, zero portrait orientation `height > width`).
  3. Run a targeted web search specifically for THAT slot's best fit (`search_web` targeting crisp, real, publicly available Nigerian/African corporate, architectural, institutional, fashion, education, and verified news media photography — banning amateur Wikimedia Commons tourist/roadside/lagoon snapshots and `techpoint.africa`).
  4. Download via `wsrv.nl`, verify HTTP 200 and `pixelWidth >= pixelHeight` (`sips`), and visually inspect via `read_file` **directly against the Visual Slot Brief**. Reject any candidate that fails to match the brief and refine the search.
* **Images Are 3rd-Level Arguments (Visual References Only)**: Every blog visual must directly clarify, prove, or anchor a point already being argued in that section. If a section does not need an image, omit it.
* **Strict Blog vs. Email Rule**:
  - **Blog Posts (`blog-post.md`)**: **Zero irrelevant news detours, zero politician/president/governor portraits** (unless the blog specifically analyzes a policy they enacted affecting the reader), **zero raw route/API slugs or code backticks** (translate every codebase feature into plain executive module names), and **no HTML Before-and-After workflow boxes**. Use a **minimum of 4 visually inspected, executive-caliber landscape/square (`width >= height`) photographs** (`wsrv.nl` + `referrerpolicy="no-referrer"`, `max-width: 540px; max-height: 390px; object-fit: cover; border-radius: 8px;`) matched to explicit Slot Briefs, plus **clean real-sourced HTML/CSS Data Charts** (citing NBS, World Bank, PwC, JAMB, WAEC, NUC, FIRS, BPP, etc. — zero `$$` equations, zero `CALC-00` violations, and plain `&` instead of `&amp;` in `.md`) and **native GFM Comparison & Practical Tool Review tables**.
  - **Email Newsletters (`email-blast.md` & `email-blast.html`)**: Curated related industry news & photos belong in the newsletter's Cover Story, Curated Briefs, and Industry Spotlight—still strictly on-topic, visually inspected, and high-caliber (zero AI graphics, zero logos, zero low-grade snapshots).
* **Active HTML/Markdown Embedding**: Never use raw text bullets for images (avoid `* **Featured Image**: URL`). Always wrap with `wsrv.nl` and `referrerpolicy="no-referrer"` in a centered, non-full-width container:
  ```html
  <div style="max-width: 540px; margin: 20px auto; text-align: center;">
    <img src="https://wsrv.nl/?url=SOURCE_IMAGE_URL&w=800&output=jpg" alt="Descriptive contextual alt text" referrerpolicy="no-referrer" loading="lazy" style="max-width: 540px; width: 100%; height: auto; max-height: 390px; object-fit: cover; border-radius: 8px; border: 1px solid #E2E8F0; display: block; margin: 0 auto;" />
    <p style="font-size: 13px; color: #64748B; margin-top: 8px; line-height: 1.5; font-style: italic; text-align: left;">Contextual journalistic caption explaining what the photo shows and how it connects to this section. (Photo: Publication)</p>
  </div>
  ```
* **Blog Images Must Not Be Full Width & Zero Portrait Images (`width >= height`)**: Always constrain blog images to compact 3/4-width editorial dimensions (`max-width: 540px; max-height: 390px; object-fit: cover;`, centered, `border-radius: 8px`) so they never dominate desktop screens. Every editorial photograph across BOTH `blog-post.md` and `email-blast.*` MUST be **landscape or square (`width >= height`)**—never tall vertical portrait photos (`height > width`). *(Note: `border-radius: 0px !important;` applies strictly to HTML email templates; blog editorial photos use `border-radius: 8px`.)*
* **Zero Image Repetition**: Every blog image must be globally unique across all 120 weeks and never reused inside the same week's email blast.

---

## 4. Mandatory Narrative Image Integration (Images Must Never Stand Alone)
* **Strict Integration Rule**: Visual assets must **NEVER stand alone** as unreferenced decorations.
* **Explicit Narrative Mention**: Every single image—including Blog Hero covers, all Section 2 report photos, Section 4/6 inline photos, Newsletter Cover Stories, Curated Briefs (all 3 items), and Industry News Spotlights—must be **explicitly mentioned in the surrounding narration** in BOTH `.md` and `.html` editions.
  - Cite the visual directly (e.g., *"As illustrated in Nairametrics' coverage (featured photo above)..."*, *"As pictured inside the Lagos warehousing facility above..."*, *"As documented in Punch Nigeria's report above..."*).
  - Use the image to **buttress a key operational argument**, support **empirical metrics or sector statistics**, or highlight a **real-world regulatory/industry case study**.
* **Descriptive Contextual Captions & Alt Text**:
  - Never use generic labels or bare article headlines as `alt` text or captions (avoid *"Figure 1: Field investigations"* or *"Photo: Instagram"*).
  - Every caption and `alt` attribute must explain **what the photo depicts AND how it directly connects to the operational context and business lesson of that section**.
* **Mandatory Named-Person Photojournalism Identification (`IMG-06`)**:
  - Whenever an embedded photo depicts an identifiable, named individual (e.g., governors, ministers, presidents, regulators, agency heads, founders, executives, or academics), BOTH the `alt` attribute AND the visible `<p>` caption beneath the image MUST explicitly state the person's full name and title/role (e.g., *"Lagos State Governor Babajide Sanwo-Olu announcing..."* — never vague placeholders like *"Lagos State leadership..."* or *"Federal leadership..."*).
  - Every editorial/portrait photo in `email-blast.html` must include a visible caption `<p>` line beneath the image matching `email-blast.md`.
  - For all future weeks (Weeks 13–36), prefer authentic scene/action photojournalism over standalone portrait headshots whenever available.

---

## 5. Three-Brand Segregation, Design Identity & Author Personas
* **Sprints 01 to 02**: **Ofia.ng**
  - **Domain**: `https://www.ofia.ng`
  - **Publication**: *The Ofia Commerce Brief*
  - **Cloudinary Logo**: `https://res.cloudinary.com/iqwyufpt/image/upload/v1795139974/9mm/ofia_logo.svg` (44px header / 22px footer)
  - **Palette**: Signal Blue (`#2A6BE0` / `#0069ff`), Ember Gold (`#EF8B3C`), Neutral Canvas (`#FAF9F6`), Deep Ink (`#14151F`)
  - **Legal Entity**: **Ofia Enterprise Growth**
  - **Author**: `@Grace Jude` (Head of Commerce Editorial, Ofia.ng)
  - **Themes**: Ofia ERP across 12 industries (S1) and Ofia Storefront across 12 verticals (S2).
* **Sprints 03 to 06**: **ResultsPro.ng / Scholars.ng**
  - **Domain**: `https://www.resultspro.ng`
  - **Publication**: *The ResultsPro Institutional Dispatch*
  - **Cloudinary Logo**: `https://res.cloudinary.com/iqwyufpt/image/upload/v1795139977/9mm/resultspro_logo.png` (44px header / 22px footer)
  - **Palette**: Corporate Royal Blue (`#1A48B6` / `#0F3282`), Signature Red (`#FE0B10`), Soft Blue Surface (`#EFF6FF`), Deep Ink (`#111827`)
  - **Legal Entity**: **ResultsPro Educational Support**
  - **Author**: `@Ifeanyi Felix` (Head of Institutional Governance / Public Sector Strategy, ResultsPro.ng)
  - **Themes**: ResultsPro & CampusPro 21 submodules for schools (S3), Families & Tutors (`TutorsPro`, `ClassroomPro`, `PuzzlePro`, `ExamsPro`) (S4), Coaches & Academies (`CoursesPro`) (S5), Universities & Ministries of Education (`UniversityPro` & `StatePro`) (S6).
* **Sprints 07 to 08**: **ComplianceHub.ng**
  - **Domain**: `https://www.compliancehub.ng`
  - **Publication**: *The ComplianceHub Regulatory Brief*
  - **Cloudinary Logo**: `https://res.cloudinary.com/iqwyufpt/image/upload/v1795139981/9mm/compliancehub_logo.png` (44px header / 22px footer)
  - **Palette**: Sovereign Emerald (`#064E3B`), Regulatory Gold (`#D97706`), Mint Highlight (`#D1FAE5`), Warm Ivory Canvas (`#FAF9F6`), Deep Ink (`#14151F`)
  - **Legal Entity**: **ComplianceHub Regulatory Technologies Limited** (Abuja & Victoria Island, Lagos, Nigeria)
  - **Author**: `@Ifeanyi Felix` (Head of Regulatory Affairs & Corporate Compliance, ComplianceHub.ng)
  - **Themes**: ComplianceHub across 12 Nigerian industry verticals (S7) and all 12 specialized ComplianceHub modules (`HubCalendar`–`HubVendors`) (S8).

---

## 6. Quality Control, Anti-Fluff & Execution Protocol
* **No Blind Batch Writing**: Refactor and inspect one file at a time or use coordinated subagents for granular quality control. Never replace rich, specific editorial prose with generic template boilerplate.
* **Strictly Zero Scripts**: Never run shell/Python scripts or automated scripts to edit deliverables or deduplication files. Perform all reading and editing using native file editing tools.
* **Zero Calculations / Math Blocks Across All Streams**: Strictly zero `$$...$$` LaTeX blocks, algebraic formulas, or worked math equations in blog posts, emails, video scripts, or social packs. Use concrete operational benchmarks (Naira figures, hours lost, verified survey stats) and rich industry reporting instead.
* **Anti-Fluff Enforcement (`VOX-01`)**: Zero banned buzzwords (*revolutionize, seamless, game-changer, delve into, in today's fast-paced digital world, supercharge, unlock the power of, tapestry, beacon*).
* **Clean Formatting & Links**: Native GitHub Flavored Markdown tables only (zero ASCII box art, zero fenced code block tables); clean Unicode (`₦`, `%`, `—`, `•`, `→`, `<` — never raw HTML entities like `&lt;` or `&rarr;` in Markdown files); all links fully qualified HTTPS (zero `file:///` paths and zero unresolved `[BLOG LINK]` placeholders).

---

## 7. Granular Content & Visual Curation Protocol (Laser-Precision Execution)
* **Sub-Agent Copy Reading & Evaluation**: For each edition (all 5 deliverables), read closely to identify the sprint's exact operational bottleneck, Nigerian persona, and core thesis.
* **Worthy & Deduplicated Story Verification**:
  - Check existing stories, news citations, and case studies in the copy.
  - **If authentic, worthy, and deduplicated**: Retrieve that story's live Nigerian news photo (HTTP 200), embed via `wsrv.nl` with `referrerpolicy="no-referrer"`, and hyperlink the exact article URL.
  - **If broken, off-topic, generic, logo/banner, or duplicated elsewhere**: Replace with an authentic, deduplicated, topic-specific Nigerian news story + live photojournalism + exact article URL.
* **Global Deduplication Registry**: Maintain absolute repository-wide deduplication. Every editorial visual asset must appear in exactly one place across all 120 weeks.

---

## 8. Mandatory Content Hub Synchronization (`content-data.js` & `content-data.json`)
* **Always Sync After An Update**: Whenever any deliverable (`blog-post.md`, `email-blast.html`, `email-blast.md`, `video-script.md`, or `social-media-carousel.md`) is modified or curated, ALWAYS synchronize the updated file content, titles, word counts, and visual assets into [`content-data.js`](file:///Volumes/ReedBreedCC/9mm/content-data.js) and [`content-data.json`](file:///Volumes/ReedBreedCC/9mm/content-data.json).
* **Zero Stale Cache in Content Hub**: [`contenthub.html`](file:///Volumes/ReedBreedCC/9mm/contenthub.html) runs locally via `file:///` and reads directly from `content-data.js` (replacing the deprecated `INITIAL_FALLBACK_FILES` inline array).

---

## 9. Master Blog Post Writing Style & 8-Section Cohesive Story Blueprint (Live Ofia.ng Editorial Standard)
* **Core Goal — One Cohesive Story from Start to Finish**: Every blog post (~1,500–2,400 words) must read as **one complete, useful story** from start to finish—never like disconnected briefs stitched together.
* **Tone**: Warm, clear, calm, credible, and simple. Easy to read on a phone (1–2 sentence paragraphs with generous whitespace).
* **Strict Rules for News & Story Curation**:
  - **The Relevance Test**: Every curated story must help the reader solve the problem, make a decision, or understand the topic better. Never include a story merely because it is trending.
  - Explain in **1–2 sentences** why each story matters to the persona (*"Why does this matter to [Name]?"* or *"For [Name], this highlights..."*).
* **Mandatory 8-Section Blog Structure**:
  1. **Section 0 — Header, Meta Hook, Hero Question & 3D Visual Prompt (`IMG-01`)**:
     - H1 Title format: `Why [Target Audience] Struggle to [Goal]: 10 Ways to [Bridge the Gap / Solve It]` (or `[Problem]: 10 Ways to [Solve It]`).
     - Metadata bullets (Sprint & Week, Author `@Grace Jude` for Ofia.ng or `@Ifeanyi Felix` for ResultsPro.ng & ComplianceHub.ng, Read Time, Platform/Brand).
     - 2-sentence meta excerpt starting with a direct question.
     - Embedded Hero Image (`max-width: 720px`, `wsrv.nl`, `referrerpolicy="no-referrer"`, `border-radius: 8px`) followed immediately by a **single-sentence bold provocative question**.
     - **3D Disney Pixar Featured Image Prompt Block (`IMG-01`)**:
       `> **VISUAL FOR BLOG FEATURED IMAGE (IMG-01):**`
       `> *3D Disney Pixar style animation. Netflix-grade cinematic lighting with screen glow on faces, UHD 8k, stylized technology. [Sprint-specific Nigerian persona & setting]...*`
  2. **Section 1 — The Relatable Opening Persona Story (`The Busy [Business/Institution] That Was...`)**:
     - Open on a busy day at the persona's real Nigerian location (explicitly citing the Hero photo above), then pivot with: *"But [Name] has a problem."*
     - Walk through **3 concrete everyday micro-failures**.
     - Close with the core thesis: *"Her business has [strengths]. What it lacks is a connected [system]."*
  3. **Section 2 — Industry Context, Case Study & Real-Sourced Data Chart**:
     - Ground the persona's problem in concrete sector reality using a **Practitioner Case Study**, **Market Opportunity**, and an **Embedded Light-Executive HTML/CSS Data Chart** citing real Nigerian sourced data (plain `&`, zero `CALC-00` violations).
     - Embed a slot-matched landscape/square photograph (`width >= height`, zero politician/monarch headshots, zero unrelated news detours) explicitly cited in surrounding prose.
  4. **Section 3 — The Core Diagnosis (`The Real Problem: Your [Channels/Departments] Are Competing Instead of Working Together`)**:
     - Revisit the persona (*"Consider [Name]'s business again."*).
     - Stack **4 parallel 1-sentence operational disconnects** across departments.
     - Define the unified solution simply and transition into the 10 practical ways.
  5. **Section 4 — The 10 Practical Fixes (`10 Ways to [Solve the Problem]`)**:
     - Numbered `1` to `10`, with **2–3 unique inline images interspersed** (e.g., at #1, #3, #5), each explicitly cited in prose.
     - Every single item (`1`–`10`) strictly follows the **4-part micro-template**:
       1. **Action-Verb Heading**
       2. **The Current Friction / Mini-Scenario** (2–3 short paragraphs)
       3. **The Connected Solution** (2–3 short paragraphs)
       4. **Bold Closing Takeaway**: `**Why it matters:** [1-sentence operational benefit].`
  6. **Section 5 — 3-Column Comparison Table & Practical Tool Review**:
     - A clean **8-row, 3-column native Markdown table**: `Business activity` | `Disconnected [operations]` | `Connected [operations]`, paired with a **Practical Tool Review** scorecard comparing common operator stacks and showing how the platform outperforms them.
  7. **Section 6 — The Product Bridge (`How [Ofia / ResultsPro / ComplianceHub] Helps Bring Your Operations Together`)**:
     - Include a unique inline image (explicitly cited in prose) and reconnect to the persona.
     - Introduce the sprint's designated product with *"Depending on the configured modules, businesses/institutions can use the platform to support:"* followed by **6 clean module bullets**.
  8. **Section 7 & 8 — Narrative Closure, Direct CTA & Tags**:
     - **Narrative Closure**: Close the persona's realization arc.
     - **Closing CTA (`Ready to Connect Your...?`)**: Address operators directly, include the live product link, end with a memorable **2-sentence epigram**, and append relevant `#tags`.

---

## 10. Modular Agent Skills Cross-Reference ([`.agent/skills/`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/))
All modular skills are registered in [`.agent/skills.json`](file:///Volumes/ReedBreedCC/9mm/.agent/skills.json) and organized by discipline:

* **Content Writer Skills ([`.agent/skills/content_writer/`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/))**:
  * [`content-lead-orchestrator`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/content-lead-orchestrator/SKILL.md) — Multi-agent swarm orchestration, 3-brand routing, [`brand-and-sprint-matrix.md`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/content-lead-orchestrator/references/brand-and-sprint-matrix.md), and [`workflow-steps.md`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/content-lead-orchestrator/references/workflow-steps.md).
  * [`blog-editorial-writer`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/blog-editorial-writer/SKILL.md) — Stream 1 8-Section Cohesive Story Blueprint and [`pixar-character-guide.md`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/blog-editorial-writer/references/pixar-character-guide.md).
  * [`email-campaign-writer`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/email-campaign-writer/SKILL.md) — Stream 2 3-touch cold outreach and Light Executive HTML/Markdown newsletter parity.
  * [`video-script-writer`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/video-script-writer/SKILL.md) — Stream 3 dual-track Talking Head + Drama Skit scripts.
  * [`social-carousel-writer`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/social-carousel-writer/SKILL.md) — Stream 4 omnichannel LinkedIn, X, Facebook, Instagram, and Threads packs.
  * [`content-qa-and-media-curation`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/content-qa-and-media-curation/SKILL.md) — Photojournalism curation, global URL-decoded deduplication, `IMG-01`–`IMG-06`, `CALC-00`, `VOX-01`, and [`quality-gates.md`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/content_writer/content-qa-and-media-curation/references/quality-gates.md).
* **Technical Writer Skills ([`.agent/skills/technical_writer/`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/technical_writer/))**:
  * [`README.md`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/technical_writer/README.md) — Directory structure, canonical product repo roots (`ofia_ng`, `compliancehub_ng`, `resultspro-suite`), and skill overview.
  * [`demo-script-orchestrator`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/technical_writer/demo-script-orchestrator/SKILL.md) — End-to-end 16:9 landscape product demo orchestration, brand/repo routing, and course continuity.
  * [`demo-narrative-writer`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/technical_writer/demo-narrative-writer/SKILL.md) — 4-part spoken monologue (Underdog Case Study, Pros & Cons, Repo-Grounded Demo, User How-to Tutorials) and repo inspection protocol.
  * [`demo-storyboard-and-production`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/technical_writer/demo-storyboard-and-production/SKILL.md) — Progressive 4-frame shot plan (`[A-HEAD]` ≤ 10s, `[B-MGFX]`, `[C-IMG]`, `[D-SCR]`), `#00B140` green-screen slots (`GS-FULL`/`GS-INSET`), and production manifests.
  * [`demo-qa-and-repo-verifier`](file:///Volumes/ReedBreedCC/9mm/.agent/skills/technical_writer/demo-qa-and-repo-verifier/SKILL.md) — Pre-flight codebase fidelity, shot-timing, green-screen, and repository quality-gate auditor.
* **Live Sprint Ledger**:
  * [`AGENT/Progress-Tracker.md`](file:///Volumes/ReedBreedCC/9mm/AGENT/Progress-Tracker.md) — 12-sprint execution & re-evaluation ledger.

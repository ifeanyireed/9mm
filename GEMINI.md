# Content Production Rules & Media Guidelines

## 1. Absolute Ban on Unsplash, Generic Stock & AI-Generated Imagery
- **ZERO Unsplash, ZERO AI-Generated Images & ZERO Amateur Tourist Snapshots**: Never use Unsplash, `images.unsplash.com`, AI-generated images, amateur Wikimedia Commons tourist/roadside/lagoon snapshots, stock photography, or unrealistic generic imagery anywhere in email copies, newsletters, or blog posts. Every visual must be 100% real, crisp, publicly available Nigerian/African corporate, institutional, architectural, fashion, education, or verified news photography.
- All news references, images, and links must be sourced exclusively from genuine Nigerian and African business, technology, education, and governance publications:
  - **Punch Nigeria**: `https://cdn.punchng.com/...` / `https://punchng.com/...`
  - **Nairametrics**: `https://cdn.nairametrics.com/...` / `https://nairametrics.com/...`
  - **TechCabal**: `https://techcabal.com/...`
  - **BusinessDay Nigeria**: `https://businessday.ng/...`
  - **Daily Trust**: `https://dailytrust.com/...`
  - **Techpoint Africa**: `https://techpoint.africa/...`
  - **Paystack Engineering**: `https://paystack.com/...`

## 2. Absolute Ban on Isolated Logos, Crests, Badges & Signboards
- **NO Standalone Logos or Badges**: No image across any blog post, email blast, newsletter, or outreach copy may be merely a company logo, school crest, institutional shield, agency badge, coat of arms, or static signboard.
- **Authentic Photojournalism Required**: Every visual asset must feature authentic, real-world Nigerian photojournalism depicting:
  - Students taking CBT or WAEC/NECO exams in actual halls
  - Teachers and administrators in training workshops or school assemblies
  - Real classroom instruction, campus grounds, laboratory facilities, and ICT infrastructure
  - Commercial retail stores, merchants, logistics hubs, dispatch riders, and warehousing operations
  - Government policy stakeholder summits and SUBEB administrative assemblies
- When citing institutions (such as WAEC, JAMB, Chrisland Schools, TRCN, NUT, or state SUBEB boards), never display their isolated logo graphic. Instead, depict genuine photojournalistic coverage of their students, workshops, exam centers, or field operations.

## 3. Write-First → Slot Visual Brief → Targeted Web Search Doctrine
- **Write First, Describe Slot, Then Search**: Write the complete blog narrative and operational argument first. At each visual slot (`min 4` in `blog-post.md`, `5` in `email-blast.*`), write an explicit **Visual Slot Brief** specifying: (1) exact subject & action proving/clarifying that section, (2) modern setting & mood matching the persona's real Nigerian/African context, and (3) disqualifiers (zero amateur Wikimedia Commons tourist/roadside/lagoon snapshots, zero event-backdrop group photos, zero cheque-handover ceremonies, zero informal roadside stalls for modern studios/offices, zero watermarks, zero isolated logos/crests/maps, zero AI illustrations, zero politician portraits in blogs, zero portrait orientation `height > width`). Then run a targeted web search specifically for THAT slot's best fit and visually inspect every candidate via `read_file` against the slot brief before embedding.
- **Blog Posts (`blog-post.md`)**: Zero irrelevant news detours, zero politician/president/governor portraits (unless the post analyzes a specific policy they enacted), zero raw route/API slugs or code backticks (use natural executive module names), and no HTML Before-and-After workflow boxes. Embed a **minimum of 4 visually inspected, executive-caliber landscape/square (`width >= height`) photographs** (`wsrv.nl` + `referrerpolicy="no-referrer"`) as 3rd-level visual references supporting discussed points, paired with a **Real-Sourced HTML/CSS Data Chart** (plain `&` in `.md`) and **native GFM Comparison & Tool Review tables**.
- **Email Newsletters (`email-blast.*`)**: Follow the pure classic Archive-2026 Light Executive layout (`width="90"` `90×70px` horizontal Brief cards with visible `<p>` captions, **no embedded HTML/CSS stat bar charts in emails** — keep data charts in `blog-post.md` only). Curated related industry news & photos belong in the newsletter's Cover Story, Curated Briefs, and Industry Spotlight—still visually inspected and high-caliber (zero AI graphics, zero logos, zero low-grade snapshots, zero `<code>` tags).
- Every visual asset must be actively cited in the surrounding prose and paired with a contextual caption.
- Every image must be tied to empirical arguments, sector statistics, or concrete regulatory developments.
- Blog images must be formatted in compact 3/4-width centered containers (`max-width: 540px; margin: 20px auto; text-align: center;`, `max-height: 390px; object-fit: cover;`) with descriptive journalistic captions and image proxy wrapping (`https://wsrv.nl/?url=...` with `referrerpolicy="no-referrer"`). **Zero Portrait Images**: Every embedded photograph in both blogs and emails MUST be landscape or square (`width >= height`)—never vertical portrait images.
- **Mandatory Named-Person Photojournalism Identification (`IMG-06`)**: Whenever an embedded photo depicts an identifiable, named individual (e.g., governors, ministers, presidents, regulators, agency heads, founders, executives, or academics), BOTH the `alt` attribute AND the visible `<p>` caption beneath the image (in both blog posts and `email-blast.html` / `email-blast.md`) MUST explicitly state the person's full name and title/role—never vague placeholders like *"Lagos State leadership"* or *"Federal leadership"*. For future weeks (Weeks 13–36), prefer authentic scene/action photojournalism over standalone portrait headshots whenever available.

## 4. Curated Industry Intelligence Briefs (Section 5) — Mandatory on All Campaigns
- Mandatory across all 96 email campaigns (Ofia.ng Sprints 01–02, ResultsPro.ng Sprints 03–06, and ComplianceHub.ng Sprints 07–08).
- Each campaign must feature exactly 3 numbered briefs with clickable headlines, verified Nigerian news images, source publication links, and operational takeaways.

## 5. Brand Segregation & Identity Guidelines
- **Sprints 01–02 (Ofia.ng)**: Ofia ERP across 12 Nigerian industries (S1) and Ofia Storefront across 12 verticals (S2). Domain `https://www.ofia.ng`, author `@Grace Jude` (Head of Commerce Editorial, Ofia.ng).
- **Sprints 03–06 (ResultsPro.ng / Scholars.ng)**: ResultsPro & CampusPro 21 submodules for schools (S3), Families & Tutors (`TutorsPro`, `ClassroomPro`, `PuzzlePro`, `ExamsPro`) (S4), Coaches & Academies (`CoursesPro`) (S5), Universities & Ministries of Education (`UniversityPro` & `StatePro`) (S6). Domain `https://www.resultspro.ng`, author `@Ifeanyi Felix` (Head of Institutional Governance / Public Sector Strategy, ResultsPro.ng).
- **Sprints 07–08 (ComplianceHub.ng)**: ComplianceHub across 12 Nigerian industry verticals (S7) and all 12 specialized ComplianceHub modules (`HubCalendar`–`HubVendors`) (S8). Domain `https://www.compliancehub.ng`, author `@Ifeanyi Felix` (Head of Regulatory Affairs & Corporate Compliance, ComplianceHub.ng).

## 6. Master Blog Post Writing Style & 8-Section Cohesive Story Blueprint
- **One Cohesive Story from Start to Finish**: Write in warm, clear, simple 1–2 sentence paragraphs anchored around a single Nigerian persona (e.g., *Chioma*, *Bayo*, *Chuka*, *Funke*) so the entire blog reads as one complete, useful story.
- **Section 1 (Opening Persona Story)**: Hero Cover Image + 1-sentence provocative question $\rightarrow$ Busy day at the persona's Nigerian business $\rightarrow$ *"But [Name] has a problem"* $\rightarrow$ 3 everyday micro-failures $\rightarrow$ *"Her business has customers, products and locations. What it lacks is a connected system."*
- **Section 2 (Industry Context, Case Study & Real-Sourced Data Chart)**: Ground the persona's problem in concrete sector reality using a practitioner Case Study, Market Opportunity, and an **Embedded Light-Executive HTML/CSS Data Chart** citing real Nigerian sourced data (no distracting unrelated news or politician photos).
- **Section 3 (Core Diagnosis)**: Revisit the persona and stack 4 parallel 1-sentence operational disconnects across departments (no HTML Before-and-After box).
- **Section 4 (10 Practical Fixes)**: Numbered `1` to `10` with inline practice/site photos interspersed. Every item strictly follows: (a) Action-Verb Heading, (b) Current Friction / Mini-Scenario, (c) Connected Solution, and (d) `**Why it matters:** [1-sentence operational benefit].`
- **Section 5 (Comparison Table & Practical Tool Review)**: Clean 8-row, 3-column Markdown table (`Business activity` | `Disconnected [operations]` | `Connected [operations]`) paired with a **Practical Tool Review** comparing common stacks (e.g., Excel + WhatsApp, generic Kanban + Accounting, foreign enterprise suites) and showing specifically where our platform outperforms them.
- **Section 6 (Product Bridge)**: Inline image + persona tie-back + *"Depending on the configured modules, businesses can use the platform to support:"* + 6 clean module bullets.
- **Section 7 & 8 (Narrative Closure, Direct CTA & Tags)**: Close the persona's realization, follow with `Ready to Connect Your...?` CTA, direct product link, memorable 2-sentence epigram, and `#tags`.

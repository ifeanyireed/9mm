# Four-Part Product Demo Narrative Blueprint

Every product demo monologue must flow as one cohesive story—from human problem, to operating principles, to live software navigation, to everyday user troubleshooting—so individual monthly demos compile cleanly into a multi-module course.

## Natural Expression Markers (`EXP-01`)

Place **1–3 concise, teleprompter-ready square-bracket markers (`[...]`)** inside every shot's `Narrator Monologue` across Parts 1–4, right before the phrase or beat they direct. Markers are **excluded from spoken word-count and WPM metrics** and must never contain `VOX-01` banned words:
* **Tone & Delivery**: `[warm, conversational]`, `[intrigued]`, `[sober, measured]`, `[emphatic]`, `[firm]`, `[reassuring]`, `[encouraging]`, `[brisk, instructional]`, `[clear, guiding]`, `[curious]`, `[reflective]`, `[confident]`
* **Pacing & Breath**: `[beat]`, `[pause 0.5s]`, `[pause 1.0s]`, `[breath]`, `[slow down]`
* **On-Camera / Vocal Expression**: `[warm smile]`, `[slight smile]`, `[slight lean-in]`, `[direct eye contact]`, `[nodding slightly]`

Part 2 (`BP-01`–`BP-12`) must still preserve **strictly 2 grammatical sentences per item** after stripping `[...]` markers.

---

## Part 1: Case Study — Real Historical Underdog Narration (`HIST-01`, ~4:00–4:30 / ~560–630 Words)

Tell a **real, verifiable historical underdog story**—an actual historical event, megaproject, or documented real-world organization facing tight constraints, political/market pressure, or operational chaos. **Fictional personas, invented companies, and Sprint-borrowed stories are strictly forbidden (`HIST-01`, `ISO-01`).**

**ComplianceHub.ng Geographic Scope (`HIST-NG`)**: For all **ComplianceHub.ng** product demo scripts, source Part 1 historical case studies **strictly from Nigeria** (real, publicly documented Nigerian regulatory, statutory enforcement, corporate governance, or sector-compliance events). ComplianceHub.ng monthly scripts form a **Nigerian Industry-Specific Compliance Series**: each edition must thoroughly teach the target sector's exact Nigerian statutory authorities, laws, headcount/turnover triggers, deadlines, and penalties (Parts 1–2) before demonstrating **only** the applicable ComplianceHub workflows and distinguishing direct filings from `HubDocs` external-license tracking (Parts 3–4).

### Mandatory 5-Beat Arc (Direct Open at `00:00`)
0. **Direct Story Open**: Launch straight into Beat 1 at `00:00` (`SHOT-001`). Never open with `"Welcome to Module..."` and never speak the word `"Module"` anywhere in the narration.
1. **The Real Underdog & Constraint**: Introduce the real historical person or organization, exact year/place, and documented constraint (anchor for `[C-IMG]` archival/editorial spotlight).
2. **Rising Stakes**: Show documented momentum—competition won, rapid scale, or public mandate.
3. **The Breaking Point**: One specific, documented historical failure caused by missing controls (e.g., premature build before design freeze, manual inventory blind spots, unlogged changes). State verified historical figures/dates—**zero `CALC-00` equations**.
4. **The Turning Point Insight & Bridge to Part 2**: State the structural lesson and **explicitly introduce the Pros & Cons section** before listing the first best practice.

---

## Part 2: Pros & Cons — Grammatical 2-Sentence Best Practices (~4:30–5:00 / ~630–700 Words)

Always open Part 2 with an explicit spoken **industry best-practices** introduction tailored to the target audience—never say the internal label *"pros and cons"* aloud (e.g., *"Let's walk through some essential industry best practices for [Target Audience] today: the habits that drive predictable results, and the safeguards that stop costly failures."*).

Present **5 to 6 balanced Pro/Con pairs** (**10–12 total items**, numbered `BP-01` through `BP-12`).

### Strict Spoken Rules (`PROCON-01`, `PROCON-02`)
* **Zero Spoken Labels**: Never say `"First, the Pro:"`, `"Second, the Con:"`, or `"Pair Pro X and Con Y:"` aloud. Visual `PRO`/`CON` badges belong strictly on `[B-MGFX]` graphics.
* **No Ungrammatical `"do"`**: Never write `"To achieve X, do [noun phrase]"`. Use a direct, grammatical imperative verb.
* **Strictly 2 Sentences Per Item**:
  - **Sentence 1 (Benefit/Risk Hook + Imperative Action)**:
    - **PRO (`BP-XX [PRO]`)**: *"To achieve **[specific, measurable benefit]**, **[imperative verb + concrete best practice]**."*
    - **CON (`BP-XX [CON]`)**: *"To avoid **[specific failure, leakage, or risk]**, **[imperative verb + concrete preventive safeguard]**."*
  - **Sentence 2 (The Reason)**: One clear follow-up sentence stating *why* that practice works or prevents the failure.

*Example (`PRO`)*: *"To achieve faster external coordination without exposing internal ledgers, issue scoped collaborator portal links for each project. Keeping external contractors inside a single-project workspace protects studio financials while speeding up RFI and submittal approvals."*

---

## Part 3: Product Demos — Repo-Grounded Walkthrough (~8:00–9:00 / ~1,120–1,260 Words)

Open with a clear bridge from Part 2 (*"Those principles only stick if your software enforces them automatically. Let's open the platform and see exactly where each one lives."*).

### Mandatory 4-Beat Pattern Per Module
For each demonstrated module/page verified in the target repo (`/Volumes/ReedBreedCC/ofia_ng`, `/Volumes/ReedBreedCC/compliancehub_ng`, or `/Volumes/ReedBreedCC/resultspro-suite`):
1. **Part 2 Callback**: Name the exact `BP-XX` item(s) this screen solves.
2. **Exact Navigation Path**: In spoken narration, guide the viewer using natural human UI labels (*"In the left sidebar, click **Point of Sale**"* or *"open the **Drawing Register** tab"*). **Never speak raw URL/code routes (`/erp/...`, `/modules/...`, `[id]`, `[token]`) aloud**—record exact routes strictly in the Coverage Matrix, Shot Metadata, and Screen Recording Capture Sheet.
3. **Step-by-Step UI Action**: Narrate the exact tabs, search bars, filters, toggles, and action buttons verified in code.
4. **Visible Confirmation State**: Describe what changes on screen (toast alert, status badge, updated ledger row) so the screen-capture editor knows the exact end-frame.

### Mandatory Part 2 → Part 3 Coverage Matrix
Include this table in Section 1 of `demo-script.md` (target **≥ 80%–100%** of Part 2 items mapped to live software modules; any purely human/organizational policy item must be explicitly marked `Process Complement`):

| BP-ID | Type | Best Practice Hook | Target Module & Route | Exact UI Path / Controls | Repo Source File | Demo Shot IDs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BP-01` | `PRO` | To achieve... | `...` (`/route`) | Sidebar → Tab → Button | `<repo>/path/to/file` | `SHOT-009`–`SHOT-011` |

---

## Part 4: Tutorials — User "How-to" FAQ Narration (~4:30–5:30 / ~630–770 Words)

Bridge naturally from Part 3 (*"Once your team uses these screens every day, practical questions always come up. Let's answer each one right inside the app."*).

### Generating Authentic "How-to" Questions
Generate **9 to 10 realistic user questions** grounded in actual edge cases discovered during repo inspection:
1. **Permissions & Roles**: *"How do I restrict a cashier or staff member from..."*
2. **Filtering & Search**: *"How do I quickly find a specific record when..."*
3. **Mistake Recovery / Reversals**: *"How do I void, edit, or reverse an entry if..."*
4. **Bulk Actions or Exports**: *"How do I export or batch-process..."*
5. **Edge-Case Validation / Alerts**: *"What do I do if the system flags or blocks..."*

### Spoken Q&A Pattern (4 Beats)
1. **User Question**: Read the exact *"How do I...?"* question aloud (paired with a `[B-MGFX]` question card).
2. **Direct Answer**: Give a 1-sentence direct answer immediately.
3. **Click-by-Click Narration**: Guide the user through the exact repo UI controls (`[D-SCR]`).
4. **Guardrail / Pro-Tip**: One short sentence warning of a common pitfall or permission requirement.

### Closing Sequence
1. **Module Mastery Recap**: 1–2 sentences summarizing what the viewer can now execute.
2. **Course Next-Module Bridge**: 1 sentence previewing `Module N+1`.
3. **Time-Bound Campaign CTA**: Wrapped in `[COURSE-CUT-IN]` and `[COURSE-CUT-OUT]` per `course-continuity-spec.md`.

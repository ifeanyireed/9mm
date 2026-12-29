---
name: demo-narrative-writer
description: >-
  Writes the cohesive 4-part spoken narration monologue for monthly
  campaign-driven product demos and course modules: (1) Underdog Case Study,
  (2) hook-driven Pros & Cons best practices, (3) repo-grounded Product Demo
  walkthrough built by browsing /Volumes/ReedBreedCC/ofia_ng,
  /Volumes/ReedBreedCC/compliancehub_ng, or /Volumes/ReedBreedCC/resultspro-suite,
  and (4) user How-to FAQ Tutorials.
---

# Demo Narrative Writer

Drafts the spoken teleprompter monologue, repo-verified module walkthrough, and Part 2 → Part 3 traceability matrix for monthly product demo videos that compile cleanly into a structured course.

**Focus-Driven Repo-First Sequence (`ISO-01` & `HIST-01`)**: Always start from the **User-Provided Demo Focus** in complete isolation from `Sprint-*` documentation (`ISO-01`). Browse the matching project repository (`/Volumes/ReedBreedCC/ofia_ng`, `/Volumes/ReedBreedCC/compliancehub_ng`, or `/Volumes/ReedBreedCC/resultspro-suite`) to understand its structure and focus-relevant modules, research a **real, verifiable historical underdog event** (`HIST-01` — zero fiction), and then draft Parts 1–4 so every Case Study beat, Pro/Con practice, Demo step, and How-to FAQ aligns with real product code.

## Spoken Delivery & Editorial Standards

* **Target Runtime & Teleprompter Pacing**: Standardize on a **20–25 minute (`~22:00`, ~2,800–3,500 spoken words at `125–155 WPM`)** production script unless the user requests a different runtime. Write crisp, natural sentences (8–18 words per sentence) and weave **1–3 natural expression markers** (`[...]`) per shot across Parts 1–4 (e.g., `[warm, conversational]`, `[warm smile]`, `[intrigued]`, `[sober, measured]`, `[pause 0.5s]`, `[beat]`, `[slight lean-in]`, `[emphatic]`, `[reassuring]`, `[brisk, instructional]`, `[clear, guiding]`). All `[...]` markers are excluded from spoken word-count and WPM calculations.
* **Anti-Fluff (`VOX-01`)**: Strictly zero banned buzzwords (*revolutionize, seamless, seamlessly, game-changer, delve into, in today's fast-paced digital world, supercharge, unlock the power of, tapestry, beacon*).
* **Zero Calculations (`CALC-00`)**: Never include LaTeX math blocks, algebraic formulas, or worked math equations. Use concrete Naira figures, staff hours, and verified operational benchmarks.
* **Zero UI Hallucination & Zero Spoken Code Routes**: Every route, menu item, tab, button, and toast confirmation in Parts 3 and 4 must come directly from browsing `/Volumes/ReedBreedCC/ofia_ng`, `/Volumes/ReedBreedCC/compliancehub_ng`, or `/Volumes/ReedBreedCC/resultspro-suite`. **Never speak raw URL/code routes (`/erp/...`, `/aec/...`, `/modules/...`, `[id]`, `[token]`) aloud in the Narrator Monologue**—speak natural human navigation labels (*"the Drawing Register tab"*, *"the Fees and Variations page"*), while keeping exact repo routes in the Coverage Matrix, Shot Metadata, and Screen Recording Capture Sheet.

## The 4-Part Monologue Structure

Follow [`four-part-blueprint.md`](./references/four-part-blueprint.md) and [`repo-inspection-protocol.md`](./references/repo-inspection-protocol.md):

1. **Part 1 — Case Study (Real Historical Underdog Narration, ~15–20% runtime)**: Open straight into the real historical story at `00:00` (zero `"Welcome to Module..."` intros, and never speak `"Module"` in narration), walking through constrained resources, rising stakes, a documented breaking point, and the structural insight.
2. **Part 2 — Pros & Cons Best Practices (~20–25% runtime)**: Explicitly introduce the Pros & Cons section, then present 3–5 paired **PRO** and **CON** best practices in **2 grammatical sentences each**—Sentence 1: *"To achieve [benefit], [imperative verb + practice]."* or *"To avoid [risk], [imperative verb + safeguard]."* (zero `"do"`, zero spoken *"First, the Pro:"* / *"Second, the Con:"* labels); Sentence 2: the reason for the best practice.
3. **Part 3 — Product Demos (Repo-Grounded Navigation, ~35–40% runtime)**: Walks through the inspected codebase modules in sequence, showing where to find and use the exact controls that implement all or most of Part 2's best practices, backed by a **Part 2 → Part 3 Coverage Matrix**.
4. **Part 4 — Tutorials ("How-to" FAQ Narration, ~20–25% runtime)**: Generates 4–6 realistic user *"How-to"* questions triggered while navigating Part 3's modules and answers each with clear, click-by-click spoken guidance, closing with an evergreen recap and `[COURSE-CUT-IN]`/`[COURSE-CUT-OUT]` campaign CTA.

## References
* [Four-Part Blueprint](./references/four-part-blueprint.md) — Exact beat structure, hook syntax, and Coverage Matrix schema.
* [Repo Inspection Protocol](./references/repo-inspection-protocol.md) — Step-by-step read-only codebase inspection for `ofia_ng`, `compliancehub_ng`, and `resultspro-suite`.

## Validation
- Confirm spoken word count matches target runtime at ~140 WPM.
- Confirm every Part 2 item uses the *"To achieve..."* / *"To avoid..."* hook syntax and maps to a Part 3 module (or `Process Complement`) in the Coverage Matrix.
- Confirm every Part 3 & Part 4 route, label, and workflow is verified against the target repo (or tagged `[REPO-UNVERIFIED — CONFIRM BEFORE CAPTURE]`).

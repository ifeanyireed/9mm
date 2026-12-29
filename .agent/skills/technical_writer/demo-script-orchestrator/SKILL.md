---
name: demo-script-orchestrator
description: >-
  Orchestrates monthly campaign-driven, course-ready 16:9 landscape product demo
  video scripts across the 4-part structure (Real Historical Underdog Case
  Study, Pros & Cons Best Practices, Repo-Grounded Product Demo, and User How-to
  Tutorials), browsing /Volumes/ReedBreedCC/ofia_ng,
  /Volumes/ReedBreedCC/compliancehub_ng, or /Volumes/ReedBreedCC/resultspro-suite
  in strict isolation from Sprint documentation and coordinating
  demo-narrative-writer, demo-storyboard-and-production, and
  demo-qa-and-repo-verifier for editor and motion-graphics animator handoff.
---

# Demo Script Orchestrator

Coordinates end-to-end production of monthly campaign-driven, course-compilable **16:9 landscape** product demo video scripts (`demo-script.md`) for video editors, motion-graphics animators, and screen-capture engineers.

## Strict Isolation & Non-Fiction Mandate (`ISO-01` & `HIST-01`)

1. **`ISO-01` — Total Isolation from Sprint Documentation**:
   - **NEVER** read, cite, or reuse personas, theses, or copy from `Sprint-01`..`Sprint-12`, `9MMP.html`, `AGENT/Progress-Tracker.md`, or `.agent/skills/content_writer/`.
   - Technical Writer scripts rely strictly on: (a) the **User-Provided Demo Focus**, (b) direct inspection of the target product codebase, (c) independent verified historical research, and (d) the self-contained brand visual tokens below.
2. **`HIST-01` — Real Historical Events Only (Zero Fiction)**:
   - Every Part 1 Case Study must depict a **real, verifiable historical event** or documented real-world project/organization told in an underdog narration style—with real names, real dates, verified figures, and cited public sources. Fictional personas and invented companies are strictly forbidden.

## Core Architecture

Every script produced under this suite follows four non-negotiable pillars:

1. **4-Part Narrative Flow**:
   - **Part 1 — Case Study**: Open straight into a real historical underdog story at `00:00` (`HIST-01` — zero `"Welcome to Module..."` intros, and never speak the word `"Module"` in narration).
   - **Part 2 — Pros & Cons Best Practices**: Explicitly introduce the Pros & Cons section, then state each habit in **2 grammatical sentences** (*"To achieve [benefit], [imperative verb + practice]. [Reason]."* / *"To avoid [risk], [imperative verb + safeguard]. [Reason]."* — zero `"First, the Pro"`, zero ungrammatical `"do"`).
   - **Part 3 — Product Demos**: Live walkthrough grounded in the actual target codebase, mapping Part 2 best practices to real modules, routes, and UI actions.
   - **Part 4 — Tutorials**: User-perspective *"How-to"* FAQ questions answered through clear, click-by-click narration.
2. **4 Progressive Landscape Frame Types (16:9 Only — Zero Vertical Framing)**:
   - **`[A-HEAD]`**: Human narrator head shot (**strictly ≤ 10.0 seconds per continuous shot**).
   - **`[B-MGFX]`**: Motion graphic animation with infographics, callouts, and kinetic concepts.
   - **`[C-IMG]`**: Spotlight image frame showing a real historical/editorial place, person, or item referenced in the narration.
   - **`[D-SCR]`**: Clean `1920×1080` screen recording of the exact repo pages and modules demonstrated.
3. **Green-Screen Compositing Slots (`#00B140`)**: Any unavailable full-screen (`GS-FULL`) or non-full-screen (`GS-INSET`) image, head shot, or screen recording is reserved with exact pixel coordinates and Z-index metadata for post-production embedding.
4. **Course-Compilation Continuity**: Scripts include module metadata, inter-module bridges, LMS summary/quiz notes, and `[COURSE-CUT-IN]`/`[COURSE-CUT-OUT]` splice markers around time-sensitive monthly campaign offers.

## Three-Brand Visual Tokens & Canonical Project Repository Routing

Route each campaign strictly by **Brand** and **User-Provided Demo Focus** (never by Sprint folder), and browse its local project repository before writing Part 3 or Part 4:

| Brand & Domain | Legal Entity & Typography | Palette | Canonical Project Repository |
| :--- | :--- | :--- | :--- |
| **Ofia.ng** (`https://www.ofia.ng`) | Ofia Enterprise Growth · `Dropa` | Studio Ochre & Walnut (`#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0`, sampled from `Woman_recording_software_product…_ca882dcd_2K.jpg`) | `/Volumes/ReedBreedCC/ofia_ng` |
| **ResultsPro.ng** (`https://www.resultspro.ng`) | ResultsPro Educational Support · `Dropa` | `#1A48B6` / `#FE0B10` / `#EFF6FF` | `/Volumes/ReedBreedCC/resultspro-suite` |
| **ComplianceHub.ng** (`https://www.compliancehub.ng`) | ComplianceHub Regulatory Technologies Limited · `Dropa` | `#064E3B` / `#D97706` / `#D1FAE5` | `/Volumes/ReedBreedCC/compliancehub_ng` |

## 5-Phase Execution Workflow

Follow [`workflow-pipeline.md`](./references/workflow-pipeline.md) and [`course-continuity-spec.md`](./references/course-continuity-spec.md):

1. **Phase 0 — Demo Focus Intake, Brand Routing & Module Positioning**: Confirm the **User-Provided Demo Focus** (required), target brand, campaign month, target runtime, and course module position (`Module N-1` → `Module N` → `Module N+1`).
2. **Phase 1 — Focus-Driven Repo Reconnaissance & Historical Research**:
   - **1A (Codebase)**: Guided by the user's Demo Focus, browse the matched repository (`/Volumes/ReedBreedCC/ofia_ng`, `/Volumes/ReedBreedCC/resultspro-suite`, or `/Volumes/ReedBreedCC/compliancehub_ng`) using `demo-narrative-writer` (`repo-inspection-protocol.md`) to inventory real modules, routes, navigation labels, controls, and permission rules.
   - **1B (Historical Case Study)**: Research and verify a real historical underdog event (`HIST-01`) directly relevant to the Demo Focus, recording dates, names, outcomes, and public sources.
3. **Phase 2 — 4-Part Monologue & Traceability**: Draft the cohesive spoken narration and Part 2 → Part 3 Coverage Matrix via `demo-narrative-writer`.
4. **Phase 3 — 16:9 Shot Plan & Production Handoff**: Map every narration beat to progressive `[A-HEAD]` (≤ 10s), `[B-MGFX]`, `[C-IMG]`, and `[D-SCR]` shots, green-screen slots, and editor/animator manifests via `demo-storyboard-and-production`.
5. **Phase 4 & 5 — QA Audit, Native Delivery & Content Hub Sync**: Run `demo-qa-and-repo-verifier` (`ERRORS: 0` required), write the final deliverable natively (`EXEC-01`) to `Campaign-Demos/<Brand>/Month-[MM]-[slug]/demo-script.md`, and run `bash /Volumes/ReedBreedCC/9mm/sync-hub.sh` so the script renders on `contenthub.html` under **Stream 5: Product Demo Script**.

## References
* [Workflow Pipeline](./references/workflow-pipeline.md) — Phase 0–5 orchestration, `ISO-01` isolation, `HIST-01` research, and handoff sequence.
* [Course Continuity Spec](./references/course-continuity-spec.md) — Module metadata, bridges, `[COURSE-CUT]` markers, and LMS packaging.

## Validation
- Confirm zero references to `Sprint-*`, `9MMP.html`, `Progress-Tracker.md`, or `content_writer` sprint personas (`ISO-01`).
- Confirm Part 1 depicts a real, documented historical event with cited sources (`HIST-01`).
- Confirm the target repository was inspected (or inaccessible paths are flagged `[REPO-UNVERIFIED — CONFIRM BEFORE CAPTURE]` without fabricated UI).
- Confirm `demo-qa-and-repo-verifier` reports `ERRORS: 0` across all 4 parts, 16:9 landscape shot pacing, `≤ 10s` `[A-HEAD]` cap, `#00B140` green-screen manifests, course continuity markers, and `HUB-01`.

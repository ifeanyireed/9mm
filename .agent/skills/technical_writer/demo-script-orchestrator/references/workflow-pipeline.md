# Demo Script Orchestration Pipeline (Phases 0–5)

This pipeline governs end-to-end creation of a monthly campaign-driven, course-ready 16:9 product demo video script.

> **Execution & Isolation Rules (`EXEC-01`, `ISO-01`, `HIST-01`)**:
> - Write and edit all deliverables natively with `write_file` and `edit_file` (`EXEC-01`).
> - Operate in strict isolation from `Sprint-01`..`Sprint-12`, `9MMP.html`, `AGENT/Progress-Tracker.md`, and `content_writer` sprint personas/theses (`ISO-01`).
> - Ground Part 1 exclusively in real, verifiable historical events (`HIST-01`).

---

## Phase 0: User Demo Focus Intake, Brand Tokens & Module Positioning

1. **Capture the User-Provided Demo Focus** (always provided by the user—e.g., target module, workflow, or capability; prompt for it if omitted). This focus drives all repository browsing, historical research, and script structure.
2. Identify the active **Brand** and **Canonical Project Repository**:
   - **Ofia.ng** → `/Volumes/ReedBreedCC/ofia_ng` (Studio Ochre & Walnut: `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · `Dropa`)
   - **ResultsPro.ng** → `/Volumes/ReedBreedCC/resultspro-suite` (`#1A48B6` / `#FE0B10` / `#EFF6FF` · `Dropa`)
   - **ComplianceHub.ng** → `/Volumes/ReedBreedCC/compliancehub_ng` (`#064E3B` / `#D97706` / `#D1FAE5` · `Dropa`)
3. Define the **Course Module Position** (`Module N of M`, `Module N-1` recap, `Module N+1` preview, and 3–5 learning outcomes) per [`course-continuity-spec.md`](./course-continuity-spec.md).

---

## Phase 1: Focus-Driven Project Repo Reconnaissance & Historical Research

### 1A. Target Project Repository Inspection
Invoke `demo-narrative-writer` following [`repo-inspection-protocol.md`](../../demo-narrative-writer/references/repo-inspection-protocol.md):
1. Anchor exploration to the user's **Demo Focus** and browse the target repository directory (`/Volumes/ReedBreedCC/ofia_ng`, `/Volumes/ReedBreedCC/resultspro-suite`, or `/Volumes/ReedBreedCC/compliancehub_ng`) to understand the project structure and locate focus-relevant modules.
2. Extract real route paths, navigation hierarchy, page titles, button/tab labels, form fields, toast confirmations, and permission/validation constraints so Parts 1–4 align with the real codebase architecture.
3. Build the **Repo Feature Inventory** table with exact file paths.
4. If the target repository is not readable in the current workspace sandbox, stop and ask the user to grant read access or mount the directory rather than inventing UI details; if a planned feature does not yet exist in code, tag it `[REPO-UNVERIFIED — CONFIRM BEFORE CAPTURE]`.

### 1B. Real Historical Case Study Research (`HIST-01`)
1. Search public historical records for a **real, verifiable historical event, megaproject, or documented company story** (never fiction) that illustrates the exact operational failure solved by the target module.
2. Verify real names, dates, documented costs/timelines, and public sources so every claim in Part 1 is factual.

---

## Phase 2: 4-Part Narrative Monologue & Traceability Matrix

Using `demo-narrative-writer` and [`four-part-blueprint.md`](../../demo-narrative-writer/references/four-part-blueprint.md):
1. Draft **Part 1 (Real Historical Underdog Case Study)** opening straight into the story at `00:00` (zero `"Welcome to Module..."`, zero spoken `"Module"`), with verified dates, names, and documented stakes (zero `CALC-00` equations, zero fiction) and natural visual anchors.
2. Draft **Part 2 (Pros & Cons Best Practices)** starting with an explicit Pros & Cons section introduction, then stating each item in **2 grammatical sentences**—Sentence 1: *"To achieve/avoid [outcome], [imperative verb + practice]."* (zero `"do"`, zero spoken *"First, the Pro:"* / *"Second, the Con:"* labels) + Sentence 2: the reason.
3. Draft **Part 3 (Product Demos)** walking through verified repo modules and completing the **Part 2 → Part 3 Coverage Matrix** (targeting ≥ 80%–100% coverage of Part 2 items).
4. Draft **Part 4 (Tutorials)** with 4–6 realistic user *"How-to"* questions tied to the demonstrated modules, followed by the Module Mastery Recap, Next-Module Bridge, and `[COURSE-CUT]` campaign CTA.

---

## Phase 3: 16:9 Landscape Progressive Shot Plan & Handoff Manifests

Using `demo-storyboard-and-production`:
1. Break the narration into numbered sequential shots (`SHOT-001`, `SHOT-002`, ...) strictly in **16:9 Landscape (`1920×1080`)**.
2. Assign progressive frame types (`[A-HEAD]`, `[B-MGFX]`, `[C-IMG]`, `[D-SCR]`), enforcing the **hard 10.0-second cap** on every `[A-HEAD]` shot.
3. Attach complete **Editor/Animator Metadata** to every shot (timecode, duration, visual description, audio/SFX, on-screen text, repo route/cursor cues, and green-screen status).
4. Specify exact `#00B140` **`GS-FULL`** (`1920×1080`) or **`GS-INSET`** (`X, Y, W, H` + Z-Index) placeholders for every asset not yet captured.
5. Compile **Section 3 Master Production Handoff Manifests** (Pending Green-Screen Slots, Screen Recording Capture Sheet, Motion Graphics Pack, Image Spotlight Log, and LMS Packaging Notes).

---

## Phase 4: Pre-Flight QA & Codebase Fidelity Audit

Run `demo-qa-and-repo-verifier` against [`demo-quality-gates.md`](../../demo-qa-and-repo-verifier/references/demo-quality-gates.md):
- Verify `ERRORS: 0` across `HIST-01`, `ISO-01`, `DEMO-01`–`DEMO-04`, `REPO-01`–`REPO-04`, `SHOT-01`–`SHOT-07`, `GS-01`–`GS-04`, `CRS-01`–`CRS-04`, `HUB-01`, `VOX-01`, `CALC-00`, `IMG-02`, and `IMG-06`.

---

## Phase 5: Native Delivery & Content Hub Sync

1. Save the verified script natively via `write_file` to `Campaign-Demos/<Brand>/Month-[MM]-[slug]/demo-script.md` (strictly outside `Sprint-*` directories).
2. Run `bash /Volumes/ReedBreedCC/9mm/sync-hub.sh` so `generate_hub_data.py` indexes `demo-script.md` into `content-data.js` and `content-data.json` under `demo-<brand>` and **Stream 5: Product Demo Script**, making it immediately viewable and copyable on `contenthub.html` (and `index.html`).
3. Report the production summary (total runtime, shot counts by type, green-screen slot count, repo verification status, historical sources verified, and Content Hub sync count).

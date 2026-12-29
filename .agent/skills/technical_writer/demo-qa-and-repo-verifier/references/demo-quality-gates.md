# Demo Script Quality Gates & Pre-Flight Checklist

Every monthly campaign-driven, course-ready product demo script (`demo-script.md`) must pass all gates below (`ERRORS: 0`) before editor and animator handoff.

---

## 1. Historical Non-Fiction, Sprint Isolation & 4-Part Narrative Gates (`HIST-01`, `ISO-01`, `DEMO-01`–`DEMO-04`)

* [ ] **`HIST-01` (Real Historical Case Study — Zero Fiction)**: Part 1 depicts a real, verifiable historical event, megaproject, or documented organization with real names, dates, documented outcomes, and cited public sources. Fictional personas and invented companies are strictly forbidden.
* [ ] **`ISO-01` (Strict Sprint Isolation)**: Zero references to `Sprint-01`..`Sprint-12`, `9MMP.html`, `Progress-Tracker.md`, or `content_writer` sprint personas/theses; saved strictly under `Campaign-Demos/<Brand>/Month-[MM]-[slug]/demo-script.md`.
* [ ] **`DEMO-01` (Part 1 — Direct Historical Open & Zero Spoken "Module")**: Opens straight into Part 1's real historical story at `00:00` (zero `"Welcome to Module..."` intros), contains **zero** spoken occurrences of `"Module"` in narrator monologues, and walks through underdog/constraint, stakes, breaking point (zero `CALC-00` equations), and insight.
* [ ] **`DEMO-02` (Part 2 — Explicit Best-Practices Intro & 2-Sentence Grammatical Pros/Cons)**: Includes an explicit spoken industry best-practices introduction tailored to the target audience (no internal `"pros and cons"` label spoken aloud); zero spoken `"First, the Pro"` / `"Second, the Con"` labels; zero ungrammatical `", do "` constructions; every Pro/Con stated in **strictly 2 natural sentences** (Sentence 1: *"To achieve/avoid [outcome], [imperative verb + practice]."* + Sentence 2: clear reason).
* [ ] **`DEMO-03` (Part 3 — Best Practice Coverage)**: Demonstrates all or most (≥ 80%–100%) Part 2 items in live software modules via the **Part 2 → Part 3 Coverage Matrix**; any human-policy item is explicitly tagged `Process Complement`.
* [ ] **`DEMO-04` (Part 4 — User "How-to" Tutorials)**: Includes 9–10 realistic user *"How-to"* questions (for a standard 20–25 minute script) triggered while navigating Part 3's modules, answered in crisp, click-by-click spoken narration.

---

## 2. Codebase Grounding & Repo Verification Gates (`REPO-01`–`REPO-04`)

* [ ] **`REPO-01` (Canonical Repo & Focus Alignment)**: Metadata header and Feature Inventory point to the matching repository (`/Volumes/ReedBreedCC/ofia_ng` for Ofia.ng, `/Volumes/ReedBreedCC/compliancehub_ng` for ComplianceHub.ng, or `/Volumes/ReedBreedCC/resultspro-suite` for ResultsPro.ng), and the inspected modules/routes directly serve the **User-Provided Demo Focus** and reflect the repository's actual structure.
* [ ] **`REPO-02` (Zero UI Hallucination)**: Every route, sidebar label, tab, button, field, and toast confirmation in Parts 3 and 4 is traced to a verified repo file path (or explicitly flagged `[REPO-UNVERIFIED — CONFIRM BEFORE CAPTURE]`).
* [ ] **`REPO-03` (Seed Data & Capture Hygiene)**: Screen Recording Capture Sheet (Section 3.2) specifies non-PII Nigerian seed data and clean browser pre-states.
* [ ] **`REPO-04` (RBAC & Error Realism)**: Part 4 tutorials reflect real permission guards and validation rules found in the codebase.

---

## 3. 16:9 Landscape & Shot Pacing Gates (`SHOT-01`–`SHOT-07`)

* [ ] **`SHOT-01` (16:9 Landscape Only)**: 100% of shots specify `16:9 Landscape` (`1920×1080`). Zero vertical (`9:16`) framing or social cutdowns.
* [ ] **`SHOT-02` (`[A-HEAD]` Hard 10-Second Cap)**: **Zero** continuous `[A-HEAD]` human narrator shots exceed `10.0 seconds`.
* [ ] **`SHOT-03` (Progressive 4-Frame Flow)**: Uses all 4 frame types (`[A-HEAD]`, `[B-MGFX]`, `[C-IMG]`, `[D-SCR]`) progressively; no more than 2 consecutive shots of the same type without a visual reset.
* [ ] **`SHOT-04` (20–25 Minute Runtime, Teleprompter Pacing & Zero Spoken Code Routes)**: Standard production scripts target **`20:00–25:00`** (`1,200s–1,500s`, ~2,800–3,500 spoken words at `130–150 WPM`, `140 WPM` baseline) unless otherwise requested, and **zero** raw URL/code routes (`/erp/...`, `/aec/...`, `/modules/...`, `[id]`, `[token]`) appear inside any `**Narrator Monologue:**` blockquote (routes belong exclusively in metadata tables and capture sheets).
* [ ] **`SHOT-05` (Complete Shot Metadata)**: Every shot includes `Shot ID`, `Frame Type`, `Timecode`, `Duration`, `16:9 Landscape`, `Visual/Motion Spec`, `On-Screen Text`, `Audio/SFX`, and `Green-Screen Slot` status.
* [ ] **`SHOT-06` (`[D-SCR]` Directed Motion)**: Every screen recording shot specifies exact route, cursor waypoints, and `130%–160%` zoom focus on small UI targets.
* [ ] **`SHOT-07` (`[B-MGFX]` Kinetic Density)**: On-screen motion graphic text stays `≤ 12` simultaneous words with visual state changes every `3–5s`.

---

## 4. Green-Screen Compositing Gates (`GS-01`–`GS-04`)

* [ ] **`GS-01` (Exact Chroma Key)**: All green-screen slots specify pure `#00B140` (`RGB 0, 177, 64`), flat unshaded fill, `0px` feather.
* [ ] **`GS-02` (`GS-FULL` vs. `GS-INSET` Bounds)**: `GS-FULL` uses `X:0, Y:0, W:1920, H:1080`; `GS-INSET` uses a named 16:9 preset (`INSET-BROWSER-CENTER`, `INSET-SPLIT-LEFT-65`, `INSET-SPLIT-RIGHT-65`, `INSET-SPOTLIGHT-CARD`, `INSET-PIP-NARRATOR`) with exact `X, Y, W, H` coordinates.
* [ ] **`GS-03` (5-Layer Z-Index Clarity)**: Lower-thirds, arrows, and zoom rings sit on `Z-3` without occluding the `#00B140` matte (`Z-2`), and shadows/chrome sit on `Z-1`.
* [ ] **`GS-04` (Manifest 1:1 Parity)**: Every shot marked `GS-FULL` or `GS-INSET` has a matching row in Section 3.1 Pending Green-Screen Slots Manifest.

---

## 5. Course Continuity Gates (`CRS-01`–`CRS-04`)

* [ ] **`CRS-01` (Course Metadata Header)**: Includes Course Title, Module `#`, Prerequisites, 3–5 Learning Outcomes, Target Repo, and Runtime.
* [ ] **`CRS-02` (Evergreen Spoken Bridges)**: Course metadata and LMS notes live in Section 0 and Section 3.5; spoken narration never mentions `"Module"` and uses natural topic bridges instead.
* [ ] **`CRS-03` (Evergreen Splice Markers)**: Time-sensitive campaign CTAs are wrapped in `[COURSE-CUT-IN]` and `[COURSE-CUT-OUT]` without breaking surrounding narration flow.
* [ ] **`CRS-04` (LMS Packaging Appendix)**: Section 3.5 includes splice timestamps, 3–5 lesson summary bullets, and a 3-question comprehension check.

---

## 6. Repository Alignment Gates

* [ ] **`BRD-01`**: Brand palette (for Ofia: Studio Ochre & Walnut `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` from `Woman_recording_software_product…_ca882dcd_2K.jpg`), typography (`Dropa`), legal entity, and `@Ifeanyi Felix` persona match the active brand.
* [ ] **`EXP-01` (Natural Expression Markers)**: Every shot's `Narrator Monologue` across Parts 1–4 includes `1–3` concise teleprompter expression/pacing markers (`[...]`), excluded when computing spoken word count and WPM.
* [ ] **`VOX-01`**: Zero banned buzzwords (*revolutionize, seamless, seamlessly, game-changer, delve into, in today's fast-paced digital world, supercharge, unlock the power of, tapestry, beacon*).
* [ ] **`CALC-00`**: Zero LaTeX math blocks, algebraic formulas, or worked math equations.
* [ ] **`IMG-02` & `IMG-06`**: Zero Unsplash/stock/isolated logos in `[C-IMG]` spotlights; full name + role lower-third for any named individual.
* [ ] **`EXEC-01`**: Script authored and edited natively (`write_file` / `edit_file`), never via shell/Python scripts.
* [ ] **`HUB-01` (Content Hub Sync)**: Script is saved as `Campaign-Demos/<Brand>/Month-[MM]-[slug]/demo-script.md` (isolated from `Sprint-*` directories, mapping to `demo-<brand>`) and `bash /Volumes/ReedBreedCC/9mm/sync-hub.sh` completes cleanly so the script appears on `contenthub.html` under **Stream 5: Product Demo Script**.

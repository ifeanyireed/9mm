---
name: demo-qa-and-repo-verifier
description: >-
  Audits monthly campaign-driven product demo scripts for codebase accuracy
  against /Volumes/ReedBreedCC/ofia_ng, /Volumes/ReedBreedCC/compliancehub_ng,
  and /Volumes/ReedBreedCC/resultspro-suite, 4-part narrative completeness, 16:9
  landscape shot pacing (<=10s head shots), #00B140 green-screen placeholder
  specs, course continuity, and repository media/editorial rules before editor
  and animator handoff.
---

# Demo QA & Repo Verifier

Performs the mandatory pre-flight audit on every `demo-script.md` before handoff to video editors, motion-graphics animators, and screen-capture engineers.

## Audit Procedure

Evaluate every deliverable against [`demo-quality-gates.md`](./references/demo-quality-gates.md):

1. **Historical Non-Fiction & Sprint Isolation Gate (`HIST-01` & `ISO-01`)**: Confirm Part 1 uses a real, verifiable historical event with cited public sources (zero fiction), and confirm zero references to `Sprint-*`, `9MMP.html`, `Progress-Tracker.md`, or `content_writer` sprint personas.
2. **4-Part Narrative, Direct Open & Pros/Cons Grammar Gate (`DEMO-01`–`DEMO-04`)**: Confirm Part 1 opens straight into the real historical story at `00:00` with zero spoken `"Module"` mentions; confirm Part 2 explicitly introduces Pros & Cons and states every item in **2 grammatical sentences** (*"To achieve/avoid..., [imperative verb + practice]. [Reason]."* — zero `"First, the Pro"` / `"Second, the Con"` and zero ungrammatical `"do"`); confirm Part 3 (Product Demo) and Part 4 (4–6 user *"How-to"* Q&As) flow cohesively.
2. **Codebase Fidelity Gate (`REPO-01`–`REPO-04`)**: Verify every route, menu label, button, tab, and confirmation toast against `/Volumes/ReedBreedCC/ofia_ng`, `/Volumes/ReedBreedCC/compliancehub_ng`, or `/Volumes/ReedBreedCC/resultspro-suite`, and confirm Part 2 → Part 3 Coverage Matrix traceability (≥ 80%–100% or `Process Complement` / `[REPO-UNVERIFIED — CONFIRM BEFORE CAPTURE]`).
3. **16:9 Landscape & Shot Pacing Gate (`SHOT-01`–`SHOT-07`)**:
   - Confirm **100% `16:9 Landscape`** (`1920×1080`) with zero vertical (`9:16`) framing.
   - Confirm **every `[A-HEAD]` shot is `≤ 10.0 seconds`**.
   - Confirm progressive `[A-HEAD]` / `[B-MGFX]` / `[C-IMG]` / `[D-SCR]` rotation and complete editor/animator metadata on every shot.
4. **Green-Screen Compositing Gate (`GS-01`–`GS-04`)**: Confirm `#00B140` chroma key, exact `GS-FULL` (`1920×1080`) or `GS-INSET` (`X, Y, W, H` + Z-Index) specs, and 1:1 parity with Section 3.1 Pending Green-Screen Slots Manifest.
5. **Course Continuity Gate (`CRS-01`–`CRS-04`)**: Confirm Course Metadata Header, Opening/Closing Bridges, `[COURSE-CUT-IN]`/`[COURSE-CUT-OUT]` splice markers, and LMS summary + 3-question quiz.
6. **Repository & Content Hub Standards Gate**: Confirm `BRD-01`, `VOX-01` (zero banned buzzwords), `CALC-00` (zero LaTeX equations), `IMG-02` (zero Unsplash/stock/isolated logos), `IMG-06` (full name + role for named individuals), `EXEC-01` (native editing only), and `HUB-01` (saved to `Campaign-Demos/.../demo-script.md` or `Sprint-[XX]/Week-[YY]/demo-script.md` and synced via `bash /Volumes/ReedBreedCC/9mm/sync-hub.sh` for `contenthub.html`).

## Pass/Fail Report Format

```markdown
## Demo Script QA Report
- **Target File**: `<path/to/demo-script.md>`
- **Target Repo**: `/Volumes/ReedBreedCC/ofia_ng` | `/Volumes/ReedBreedCC/compliancehub_ng` | `/Volumes/ReedBreedCC/resultspro-suite`
- **Status**: `PASS (ERRORS: 0)` | `FAIL (ERRORS: N)`
- **Shot Summary**: Total Runtime `[MM:SS]` | `[A-HEAD]` max `[X.Xs]` | Pending GS Slots `[N]`
- **Findings**: [None, or exact Shot ID + Gate ID + required fix]
```

## References
* [Demo Quality Gates](./references/demo-quality-gates.md) — Complete `DEMO`, `REPO`, `SHOT`, `GS`, `CRS`, and repo-alignment checklist.

## Validation
- Do not sign off for editor/animator handoff until `ERRORS: 0` is achieved.

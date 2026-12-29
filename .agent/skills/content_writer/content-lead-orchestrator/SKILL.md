---
name: content-lead-orchestrator
description: >-
  Orchestrates multi-brand, multi-sprint weekly content production across Ofia.ng
  (Sprints 01–02), ResultsPro.ng / Scholars.ng (Sprints 03–06), and ComplianceHub.ng
  (Sprints 07–08) aligned with the 2027 Mission Plan (12 monthly campaigns). Use when
  producing or re-evaluating a sprint/week batch, routing brands, coordinating the four
  stream specialists, syncing content-data.js/json via sync-hub.sh, and updating
  AGENT/Progress-Tracker.md.
---

# Content Lead Orchestrator

Coordinates end-to-end production and re-evaluation of the 5-file weekly marketing suite across all **8 Sprints × 12 Campaigns (96 Weeks)** and **3 Brands** in strict alignment with [`AGENTS.md`](../../../../AGENTS.md) and [`GEMINI.md`](../../../../GEMINI.md).

## Three-Brand Routing Summary

| Sprints | Brand & Domain | Publication Identity | Official Legal Entity | Palette |
| :--- | :--- | :--- | :--- | :--- |
| **01–02** | **Ofia.ng** (`https://www.ofia.ng`) | *The Ofia Commerce Brief* | **Ofia Enterprise Growth** | `#2A6BE0` / `#EF8B3C` / `#FAF9F6` |
| **03–06** | **ResultsPro.ng** (`https://www.resultspro.ng`) | *The ResultsPro Institutional Dispatch* | **ResultsPro Educational Support** | `#1A48B6` / `#FE0B10` / `#EFF6FF` |
| **07–08** | **ComplianceHub.ng** (`https://www.compliancehub.ng`) | *The ComplianceHub Regulatory Brief* | **ComplianceHub Regulatory Technologies Limited** | `#064E3B` / `#D97706` / `#D1FAE5` |

## Weekly Deliverable Layout

Every sprint/week batch lives in `Sprint-[XX]/Week-[YY]/` and contains 5 files across 4 streams:

1. `blog-post.md` — Stream 1 (use `blog-editorial-writer`)
2. `email-blast.md` & `email-blast.html` — Stream 2 (use `email-campaign-writer`)
3. `video-script.md` — Stream 3 (use `video-script-writer`)
4. `social-media-carousel.md` — Stream 4 (use `social-carousel-writer`)

## Execution Workflow

1. **Route Brand & Ingest Context**: Read [`brand-and-sprint-matrix.md`](./references/brand-and-sprint-matrix.md), [`workflow-steps.md`](./references/workflow-steps.md), and `CALENDAR_DATA` in [`9MMP.html`](../../../../9MMP.html) for the target sprint and week.
2. **Write First & Author Slot Visual Briefs**: Draft the narrative and operational arguments first using clean executive module names (zero raw route slugs or code backticks), defining an explicit **Visual Slot Brief** for every image slot (`min 4` blog + `5` email).
3. **Curate Slot-Matched Unique Visuals**: Use `content-qa-and-media-curation` (`IMG-01`–`IMG-07`) to run targeted web searches per Visual Slot Brief, verify `width >= height` (`sips`), inspect every photo via `read_file` against its slot brief, and confirm zero URL-decoded collisions across the repository.
4. **Delegate Stream Production**: Produce all 5 deliverables natively via `write_file`/`edit_file` (`EXEC-01`: never run shell/Python scripts to write or edit deliverables).
4. **Update Ledger & Sync Content Hub**:
   - Record completion natively in [`AGENT/Progress-Tracker.md`](../../../../AGENT/Progress-Tracker.md).
   - Run `bash /Volumes/ReedBreedCC/9mm/sync-hub.sh` to refresh `content-data.js`, `content-data.json`, `contenthub.html`, and `index.html`.
5. **Run Pre-Flight QA**: Verify all gates via `content-qa-and-media-curation` before reporting completion.

## References
* [Brand & Sprint Matrix](./references/brand-and-sprint-matrix.md) — 3-brand tokens, 12-sprint product/route anchors, core theses, and `VOX-01` vocabulary rules.
* [Sequential Workflow Steps](./references/workflow-steps.md) — Phase 0–5 production and re-evaluation steps.
* [Progress Tracker](../../../../AGENT/Progress-Tracker.md) — Live 12-sprint execution ledger.

## Validation
- Confirm all 5 files exist in `Sprint-[XX]/Week-[YY]/` with matching brand identity, routes, and legal entity.
- Confirm `sync-hub.sh` completes with the expected deliverable count and `ERRORS: 0` from the read-only QA audit.

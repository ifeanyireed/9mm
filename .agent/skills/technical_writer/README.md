# Technical Writer Skills

This directory holds modular technical-writing skills for the repository. It is already registered in [`.agent/skills.json`](../../skills.json), so any new `<skill-name>/SKILL.md` package placed here will be automatically discovered via Antigravity progressive disclosure.

## Active Product Demo Video Script Skills

These four modular skills produce monthly campaign-driven, course-ready **16:9 landscape** product demo scripts grounded in our live product repositories:

* **[`demo-script-orchestrator`](./demo-script-orchestrator/SKILL.md)** — Coordinates the 5-phase demo pipeline, brand routing, course continuity (`[COURSE-CUT]` markers, LMS notes), and editor/animator handoff.
* **[`demo-narrative-writer`](./demo-narrative-writer/SKILL.md)** — Drafts the 4-part spoken monologue (Underdog Case Study, *"To achieve / To avoid"* Pros & Cons, Repo-Grounded Product Demo, and User *"How-to"* Tutorials) and Part 2 → Part 3 Coverage Matrix.
* **[`demo-storyboard-and-production`](./demo-storyboard-and-production/SKILL.md)** — Converts the narration into a progressive 16:9 shot plan (`[A-HEAD]` ≤ 10s, `[B-MGFX]`, `[C-IMG]`, `[D-SCR]`), complete shot metadata, and `#00B140` `GS-FULL` / `GS-INSET` green-screen manifests.
* **[`demo-qa-and-repo-verifier`](./demo-qa-and-repo-verifier/SKILL.md)** — Audits codebase accuracy, 4-part flow, `≤ 10s` head-shot limits, 16:9 landscape compliance, green-screen parity, and `VOX-01` / `CALC-00` / `IMG-02` / `IMG-06` gates (`ERRORS: 0`).

### Canonical Project Repositories, Isolation & Content Hub Output
* **Ofia.ng**: `/Volumes/ReedBreedCC/ofia_ng`
* **ComplianceHub.ng**: `/Volumes/ReedBreedCC/compliancehub_ng`
* **ResultsPro.ng**: `/Volumes/ReedBreedCC/resultspro-suite`
* **Strict Isolation & Non-Fiction (`ISO-01`, `HIST-01`)**: Technical Writer scripts operate in complete isolation from `Sprint-01`..`Sprint-12` documentation and use **real historical events only** (never fictional personas) for Part 1 Case Studies.
* **Content Hub Output**: Save each finished script to `Campaign-Demos/<Brand>/Month-[MM]-[slug]/demo-script.md` and run `bash /Volumes/ReedBreedCC/9mm/sync-hub.sh` to publish it to `contenthub.html` under **Stream 5: Product Demo Script**.

## Skill Package Layout

```text
.agent/skills/technical_writer/<skill-name>/
├── SKILL.md          # Required: YAML frontmatter + step-by-step instructions
├── references/       # Optional: style guides, schemas, or API conventions
├── examples/         # Optional: reference docs and templates
├── resources/        # Optional: reusable boilerplate or snippets
└── scripts/          # Optional: validation or doc-generation helpers
```

## `SKILL.md` Starter Template

```markdown
---
name: my-technical-skill
description: >-
  Describes what this skill does and when the agent should activate it,
  written in third person.
---

# My Technical Skill

## Purpose
Explain the documentation artifact, audience, and scope.

## Workflow
1. Step one...
2. Step two...

## Validation
- Verify accuracy against source code, schemas, or CLI output.
```

## Suggested Future Skills
* `api-reference-writer` — OpenAPI / REST / webhook endpoint documentation with request/response examples.
* `architecture-adr-writer` — Architecture Decision Records (ADRs) and system design specs with Mermaid diagrams.
* `runbook-and-sop-writer` — Operational runbooks, incident playbooks, and deployment procedures.
* `release-notes-writer` — User-facing changelogs, migration guides, and breaking-change notices.
* `sdk-tutorial-writer` — Quickstarts, integration guides, and runnable code walkthroughs.

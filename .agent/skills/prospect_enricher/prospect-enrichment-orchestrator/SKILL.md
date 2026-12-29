---
name: prospect-enrichment-orchestrator
description: >-
  Orchestrates end-to-end Nigerian B2B prospect discovery, zero-credit website
  crawling, budget-capped Apify contact enrichment, and MX-verified export across
  ComplianceHub.ng, Ofia.ng, and ResultsPro.ng. Use when building or enriching
  targeted Nigerian company and decision-maker contact lists with Apify key
  rotation and strict provenance tracking.
---

# Prospect Enrichment Orchestrator

Coordinates the 5-phase B2B prospect discovery, enrichment, and QA pipeline to produce verified, deduplicated Nigerian company and decision-maker contact lists under `Prospects/<campaign-slug>/`.

## Core Mandates (`DATA-01` & Isolation)

1. **`DATA-01` — Zero Fabrication**: Never invent, guess, or extrapolate emails (no `first.last@domain` guessing), contact names, phone numbers, or company records. Every row must trace to a live webpage URL, public directory listing, or Apify dataset/run ID.
2. **Strict Isolation from Content Production**: Never modify `Sprint-01`..`Sprint-08`, `content-data.js`, `content-data.json`, or `sync-hub.sh`. Store all prospect files strictly inside `Prospects/<campaign-slug>/`.
3. **Zero Hardcoded Secrets**: Never write an `APIFY_TOKEN` into any `.md`, `.py`, `.json`, or tracked file. Load tokens from CLI `--token`, environment variable `APIFY_TOKEN`, or a gitignored `.env` file.

## Three-Brand Vertical Routing

| Brand | Target Verticals | Primary Decision-Maker Roles |
| :--- | :--- | :--- |
| **ComplianceHub.ng** | Architecture, Construction & Engineering (AEC), Real Estate Developers, Oil & Gas, Manufacturing, Financial/Regulated Corporates | Principal Architect, Managing Partner, Managing Director, Project Director, Chief Engineer, Quantity Surveyor, Company Secretary, Head of Compliance |
| **Ofia.ng** | Omnichannel Retail, Wholesale Distributors, FMCG, Logistics & Commercial Market Dispatch Operators | Founder, Managing Director, Head of Operations, Supply Chain Manager, Fleet/Dispatch Manager, E-Commerce Lead |
| **ResultsPro.ng** | K-12 Private Schools, Tertiary Campuses, Coaching Academies, EdTech & State Ministries/SUBEB | Proprietor, Principal, Registrar, Bursar, Director of Studies, ICT Coordinator, Vice Chancellor, Permanent Secretary |

## 5-Phase Execution Workflow

1. **Phase 0 — Target Vertical Intake, Key Pre-Flight & Workspace Init**:
   - Confirm target vertical, Nigerian geography, target contact count, contact-type preference (named decision-makers vs. firm-level emails), and campaign slug (`Prospects/<campaign-slug>/`).
   - Run the `/v2/users/me/limits` pre-flight check via `curl` (see [`apify-actor-playbook.md`](./references/apify-actor-playbook.md)) to verify active plan, `maxMonthlyUsageUsd`, and `monthlyUsageUsd`.
   - Load vertical search templates and city tiers from [`nigeria-vertical-playbooks.md`](./references/nigeria-vertical-playbooks.md).
2. **Phase 1 — Multi-Tier Discovery & Seeding**:
   - Invoke `prospect-discovery-and-seeding` to build `Prospects/<campaign-slug>/seed_firms.jsonl` using Tier 0 ($0 directories), Tier 1 (`code_crafter~leads-finder` / `compass~crawler-google-places`), and Tier 2 (paginated `apify~google-search-scraper`).
3. **Phase 2 — Zero-Credit First → Apify Contact Enrichment**:
   - Invoke `apify-contact-enrichment` to crawl known firm websites directly at `$0` via `curl` first, then run budget-capped Apify batches for remaining gaps with per-batch checkpointing (`state.json`, `enriched.jsonl`).
4. **Phase 3 — QA Verification, MX Validation & Dual Export**:
   - Invoke `prospect-qa-and-export` to enforce `DATA-01`, `DEDUP-01`, `EMAIL-01` (DNS MX check), and `SCHEMA-01`, outputting `prospects_master.csv`, `prospects_outreach.csv`, `prospects_outreach.md`, `quarantined_invalid_mx.csv`, and `qa_report.md`.
5. **Phase 4 — Quota-Exhaustion & Key-Rotation Handoff**:
   - When remaining Apify credit drops below `$0.15` or Apify returns HTTP `402`, stop cleanly after saving `state.json` and `enriched.jsonl`.
   - Report exact counts (unique valid emails so far, named contacts vs. firm-only, USD spent on current key, remaining gap to target) and provide the exact one-line `--resume` command for the next `APIFY_TOKEN`.

## References
* [Apify Actor Playbook](./references/apify-actor-playbook.md) — Verified FREE-tier actor pricing, macOS `curl` transport rule, token precedence, and pre-flight checks.
* [Nigeria Vertical Playbooks](./references/nigeria-vertical-playbooks.md) — Nigerian city tiers, AEC/Commerce/Education sub-sectors, target roles, and public directories.

## Validation
- Confirm `/v2/users/me/limits` was checked before spending any Apify credits.
- Confirm `Prospects/<campaign-slug>/state.json` and `qa_report.md` exist with `ERRORS: 0` from `prospect-qa-and-export`.
- Confirm zero `APIFY_TOKEN` secrets appear in any non-`.env` file.

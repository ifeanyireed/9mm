# Prospect Enricher Skills

This directory holds the modular B2B prospect discovery, Apify enrichment, and QA/export skills for Nigerian target markets. It is registered in [`.agent/skills.json`](../../skills.json), so any `<skill-name>/SKILL.md` package placed here is automatically discovered via Antigravity progressive disclosure.

## Active `prospect_enricher` Skills

* **[`prospect-enrichment-orchestrator`](./prospect-enrichment-orchestrator/SKILL.md)** — Coordinates the 5-phase B2B prospect pipeline, brand routing, Apify budget/quota pre-flight checks, and `$5` free-tier key-rotation checkpoints.
* **[`prospect-discovery-and-seeding`](./prospect-discovery-and-seeding/SKILL.md)** — Builds a deduplicated, provenance-tagged Nigerian firm & decision-maker seed universe (`seed_firms.jsonl`) across Tier 0 ($0 public directories), Tier 1 (Leads Finder / Google Places), and Tier 2 (paginated Google X-Ray).
* **[`apify-contact-enrichment`](./apify-contact-enrichment/SKILL.md)** — Runs the **Zero-Credit First → Apify Second** enrichment waterfall (direct `curl` website crawl before paid Apify actor runs) with batch checkpointing and clean HTTP `402` / low-balance handoff.
* **[`prospect-qa-and-export`](./prospect-qa-and-export/SKILL.md)** — Enforces `DATA-01`, `DEDUP-01`, `EMAIL-01` (DNS MX check), and `SCHEMA-01` before exporting `prospects_master.csv`, `prospects_outreach.csv`, `prospects_outreach.md`, and `qa_report.md`.

## Isolation, Provenance & Output Layout

* **Strict Isolation from Content Production**: `prospect_enricher` workflows operate in complete isolation from `Sprint-01`..`Sprint-08`, `content-data.js`, `content-data.json`, and `sync-hub.sh`. Never mix prospect datasets into editorial sprint directories.
* **Default Output Directory**: Save all campaign artifacts under `Prospects/<campaign-slug>/` (`seed_firms.jsonl`, `enriched.jsonl`, `state.json`, `prospects_master.csv`, `prospects_outreach.csv`, `prospects_outreach.md`, `quarantined_invalid_mx.csv`, `qa_report.md`).
* **`DATA-01` Zero-Fabrication Mandate**: Never invent, guess, or pattern-synthesize company names, contact names, emails, or phone numbers. Every record must carry a verifiable `source` URL or Apify run/dataset reference.
* **Multi-Key `$5` Free-Tier Rotation**: Every Apify batch checks `/v2/users/me/limits` first, enforces a `$0.15` safety floor, checkpoints `state.json` + `enriched.jsonl` after every batch, and stops cleanly on low balance or HTTP `402` with a one-line `--resume` command for the next `APIFY_TOKEN`.

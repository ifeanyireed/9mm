---
name: prospect-qa-and-export
description: >-
  Validates, deduplicates, runs cached DNS MX deliverability checks, and exports
  enriched Nigerian B2B prospects into dual CSV and Markdown outreach formats plus
  a QA summary report. Use after discovery or Apify enrichment batches to
  produce clean, outreach-ready prospect files.
---

# Prospect QA & Export

Audits `Prospects/<campaign-slug>/enriched.jsonl` and produces clean, verified, deduplicated exports with `ERRORS: 0` before delivery.

## Mandatory QA Gates (`ERRORS: 0` Required)

1. **`DATA-01` Provenance Gate**:
   - Every record must have a non-empty `source` (live URL, public directory entry, or Apify `actor | run:<id>`).
   - Reject any row with an empty `email`, synthetic pattern, or unverified origin.
2. **`DEDUP-01` Deduplication Gate**:
   - Deduplicate case-insensitively by normalized `email`.
   - When the same `email` appears across multiple sources, merge and retain the richest non-empty values for `contact_name`, `company_name`, `role`, `phone`, `linkedin`, `subsector`, `city`, `state`, and `website`.
3. **`EMAIL-01` Syntax & DNS MX Deliverability Gate**:
   - Enforce strict email syntax (`user@domain.tld`) and run all [`extraction-and-cleaning-rules.md`](../apify-contact-enrichment/references/extraction-and-cleaning-rules.md) blocklists.
   - Perform a cached per-domain DNS MX lookup via `dig +short MX <domain>` (with fallback `dig +short A <domain>` only if MX is empty, marking `mx_valid` as `true` or `false`).
   - Quarantine any record with `mx_valid == false` into `Prospects/<campaign-slug>/quarantined_invalid_mx.csv` so bounce-prone domains never enter outreach exports.
4. **`SCHEMA-01` Dual Export Gate**:
   Generate all four deliverables inside `Prospects/<campaign-slug>/`:
   - **`prospects_master.csv`**: Full verified dataset (`email,company_name,contact_name,role,phone,linkedin,subsector,city,state,website,source,mx_valid`).
   - **`prospects_outreach.csv`**: Clean outreach-ready CSV (`email,company_name,contact_name,phone,linkedin,role,subsector,city`).
   - **`prospects_outreach.md`**: Clean GitHub Flavored Markdown summary + pipe-delimited table matching the repository's outreach convention (zero HTML entities like `&amp;`, clickable `[contact_name](linkedin)` links when available).
   - **`qa_report.md`**: Summary metrics including:
     - Total unique `mx_valid` emails vs. target count (e.g., `5,000`)
     - Named-contact fill rate (`contact_name` non-empty) vs. firm-only emails
     - Breakdown by `subsector` and `city` / `state`
     - Quarantined invalid-MX count
     - Total Apify USD spent across rotated keys and remaining gap to target

## Validation
- Confirm `prospects_master.csv` and `prospects_outreach.csv` have identical row counts and zero duplicate `email` values.
- Confirm zero `mx_valid == false` rows appear in `prospects_master.csv` or `prospects_outreach.csv`.
- Confirm `qa_report.md` reports `ERRORS: 0`.

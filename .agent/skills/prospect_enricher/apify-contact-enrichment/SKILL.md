---
name: apify-contact-enrichment
description: >-
  Enriches seeded Nigerian B2B firms with verified emails, decision-maker names,
  roles, phone numbers, and LinkedIn profiles using zero-credit direct curl
  website crawling first and budget-capped Apify batches second. Use when
  extracting contact details, checkpointing progress, or rotating $5 Apify keys.
---

# Apify Contact Enrichment

Enriches `Prospects/<campaign-slug>/seed_firms.jsonl` into `Prospects/<campaign-slug>/enriched.jsonl` using a **Zero-Credit First → Apify Second** waterfall, with per-batch checkpointing for `$5` Apify free-tier key rotation.

## Mandatory Transport & Extraction Rules

* **macOS `curl` Transport**: Use `subprocess.run(["curl", "-sS", ...])` for all HTTP requests (both Apify API calls and direct website HTML fetching). Never rely on Python `urllib.request` for HTTPS in this environment.
* **Extraction & Cleaning Standard**: Follow every regex, blocklist, Nigerian phone normalizer, and LinkedIn ranking rule in [`extraction-and-cleaning-rules.md`](./references/extraction-and-cleaning-rules.md).

## Step 1 — Zero-Credit Direct Website Crawl ($0)

Before spending any Apify credits on a firm that has a `website`:
1. Fetch the homepage and common contact/leadership paths (`/contact`, `/contact-us`, `/about`, `/about-us`, `/team`, `/our-team`, `/leadership`, `/management`) using `curl -sSL --max-time 10 --max-redirs 3`.
2. Extract:
   - Valid business emails (filtering out `sentry`, `wixpress`, image filenames, `noreply@`, and placeholder prefixes).
   - Nigerian phone numbers (`+234...` / `070...` / `080...` / `081...` / `090...` / `091...`).
   - Named principals/directors when listed alongside titles (`Principal Architect`, `Managing Director`, `Partner`, etc.), plus company/executive LinkedIn URLs.
3. Write enriched rows immediately to `enriched.jsonl` with `source` set to the exact crawled URL.

## Step 2 — Budget-Capped Apify Enrichment (Remaining Gaps)

For firms still missing an `email` or `contact_name` after Step 1:
1. **Pre-Flight Check**: Call `GET /v2/users/me/limits?token=...` via `curl`. Abort cleanly before starting a batch if `remaining_usd < 0.15`.
2. **Batch Execution** (default `--batch-size 25` to `50`):
   - **Option A (Bulk People + Email)**: `code_crafter~leads-finder` (if accessible on current plan) for named Nigerian AEC decision-makers + emails.
   - **Option B (Targeted LinkedIn + Official Contact)**: `apify~google-search-scraper` (`countryCode: "ng"`) running:
     - LinkedIn query: `site:linkedin.com/in/ "<clean_name>" <ROLE_FILTER> "Nigeria"`
     - Contact query: `<clean_name> <city> official email contact Nigeria`
   - Prefer `ng.linkedin.com/in/` profiles over generic or foreign-subdomain profiles.
3. **Checkpoint After Every Batch**:
   - Append/merge results into `enriched.jsonl`.
   - Update `state.json` with `processed_firm_ids`, `unique_valid_emails`, `named_contacts`, `batches_completed`, `keys_used` (hashed/masked label only — never the raw token), and `estimated_usd_spent`.

## Step 3 — Clean Quota-Exhaustion & Key-Rotation Handoff

If `/v2/users/me/limits` reports `remaining_usd < 0.15` OR Apify returns HTTP `402`:
1. Save `state.json` and `enriched.jsonl` immediately (never lose completed batches).
2. Print a concise status summary:
   - Total seed firms processed vs. remaining
   - Unique valid emails collected so far (named contacts vs. firm-only)
   - USD spent on the exhausted key
3. Print the exact `--resume` command so the user can drop in their next `$5` `APIFY_TOKEN` and continue seamlessly from the last checkpoint without re-querying already-enriched firms.

## Validation
- Confirm `state.json` and `enriched.jsonl` are updated after every batch.
- Confirm zero already-enriched firms are re-queried on `--resume`.
- Confirm every extracted email passes [`extraction-and-cleaning-rules.md`](./references/extraction-and-cleaning-rules.md).

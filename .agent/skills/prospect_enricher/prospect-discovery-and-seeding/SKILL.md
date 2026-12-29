---
name: prospect-discovery-and-seeding
description: >-
  Builds a deduplicated, provenance-tagged Nigerian B2B firm and decision-maker
  seed list (seed_firms.jsonl) using zero-credit public directories, Apify Leads
  Finder, Google Places geo-grids, and paginated Google X-Ray queries. Use when
  discovering target firms in a Nigerian vertical before contact enrichment.
---

# Prospect Discovery & Seeding

Builds `Prospects/<campaign-slug>/seed_firms.jsonl` from real, verifiable Nigerian sources while minimizing Apify credit burn.

## Seed Record Schema (`seed_firms.jsonl`)

Append one JSON object per line, tagged with provenance (`DATA-01`):

```json
{
  "firm_id": "AEC-0001",
  "company_name": "Example Engineering Nigeria Limited",
  "clean_name": "Example Engineering Nigeria",
  "subsector": "Civil & Structural Engineering",
  "city": "Lagos",
  "state": "Lagos State",
  "website": "https://example.com.ng",
  "domain": "example.com.ng",
  "phone": "+234...",
  "email": "",
  "contact_name": "",
  "role": "",
  "linkedin": "",
  "source": "compass~crawler-google-places | run:<id>"
}
```

## 3-Tier Discovery Waterfall

1. **Tier 0 ($0 Credits — Always Run First)**:
   - Check existing workspace datasets (if relevant to the vertical) without duplicating content-production files.
   - Fetch public Nigerian professional registries and business directories (`ARCON`, `NIA`, `COREN`, `NIQS`, `FOCI`, `businesslist.com.ng`, `finelib.com`, `connectnigeria.com`) via macOS `curl` in Python, respecting rate limits (`1–2s` delay between pages).
2. **Tier 1 (High-Yield Apify Actors)**:
   - **Named B2B Leads**: If permitted on the active Apify token, run `code_crafter~leads-finder` scoped to `Nigeria` + target industry keywords/titles (test with 25 records first to verify yield and cost).
   - **Geo-Grid Firm Discovery**: Run `compass~crawler-google-places` across `(subsector × Nigerian city)` pairs from [`nigeria-vertical-playbooks.md`](../prospect-enrichment-orchestrator/references/nigeria-vertical-playbooks.md). Request website + phone (`contact-details-scraped` only when helpful); **never** enable the `$0.10`/lead `lead-scraped` add-on.
3. **Tier 2 (Paginated Google X-Ray)**:
   - Run `apify~google-search-scraper` with `countryCode: "ng"`, `resultsPerPage: 100`, `maxPagesPerQuery: 3-5` to harvest 100 results per `$0.0045` page instead of 3 results per query.
   - Target Nigerian firm websites, `/contact` pages, and `site:ng.linkedin.com/in/` decision-maker profiles.

## Normalization & Deduplication Rules

* **Company Name Cleaning** (adapted from `/Volumes/ReedBreedCC/nccas/run_apify.py`):
  - Strip parenthetical notes, trailing legal suffixes (`Plc`, `Limited`, `Ltd`, `LLC`, `Corporation`, `Enterprises`, `Nig`), trailing punctuation, and trailing connectors (`of`, `in`, `at`, `and`, `the`, `for`, `&`). Keep raw `company_name` if the cleaned string is `<= 2` characters.
* **Domain Normalization**:
  - Extract lowercase root domain without `www.` (e.g., `https://www.firm.com.ng/contact` → `firm.com.ng`).
  - Deduplicate seed firms by `(domain)` when present, otherwise by `(normalized_clean_name, city)`.
* **Dry-Run Cost Estimate**:
  - Always support `--dry-run` to print total planned queries/places and estimated USD cost before calling Apify.

## Validation
- Confirm every record in `seed_firms.jsonl` has a non-empty `company_name` and `source`.
- Confirm zero duplicate `(domain)` or `(clean_name, city)` entries exist in `seed_firms.jsonl`.

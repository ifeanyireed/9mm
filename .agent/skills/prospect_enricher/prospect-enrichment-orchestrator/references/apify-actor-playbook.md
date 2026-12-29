# Apify Actor Playbook & macOS Transport Rules

## 1. Verified macOS Environment & Transport Rule

In this workspace's Homebrew Python 3.14 environment:
- Third-party packages (`requests`, `certifi`, `bs4`, `httpx`, `apify_client`) are **not** installed.
- Python's built-in `urllib.request` fails against HTTPS endpoints with `ssl.SSLCertVerificationError: unable to get local issuer certificate`.

**Mandatory Transport Rule**: Use macOS system `curl` via `subprocess.run` (with `--retry 3 --retry-delay 2` and explicit `--max-time`) for **all** Apify REST API calls and direct website HTML fetching. Use only Python standard library modules (`json`, `csv`, `re`, `os`, `argparse`, `subprocess`, `time`, `html`, `urllib.parse`).

---

## 2. Token Precedence & Pre-Flight Balance Check

Load `APIFY_TOKEN` in this strict order:
1. Explicit CLI flag (`--token`)
2. Process environment variable (`APIFY_TOKEN`)
3. Workspace `.env` (`/Volumes/ReedBreedCC/9mm/.env`)
4. Legacy fallback (`/Volumes/ReedBreedCC/nccas/.env`) — only when explicitly requested by the user

Before launching **any** Apify actor run (and before each batch when running in a loop), query both endpoints via `curl`:
- `GET https://api.apify.com/v2/users/me?token=$APIFY_TOKEN` → confirm `username` and `plan.id` (e.g., `FREE`).
- `GET https://api.apify.com/v2/users/me/limits?token=$APIFY_TOKEN` → compute:
  - `limit_usd = data["limits"]["maxMonthlyUsageUsd"]`
  - `used_usd = data["current"]["monthlyUsageUsd"]`
  - `remaining_usd = limit_usd - used_usd`

**Safety Buffer**: Stop cleanly before starting a new batch if `remaining_usd < 0.15` (or if Apify returns HTTP `402 Payment Required`).

---

## 3. Verified Apify FREE-Tier Actor Pricing & Selection

All four actors below use `PAY_PER_EVENT` pricing. Exact FREE-tier event prices verified via `GET /v2/acts/<actorId>`:

| Actor ID | Verified FREE-Tier Pricing | Best Use Case | Cost & Pitfall Notes |
| :--- | :--- | :--- | :--- |
| `apify~google-search-scraper` | `$0.00005` actor start + `$0.0045` / `search-page-scraped` (`countryCode: "ng"`) | Primary Nigerian AEC & B2B X-Ray discovery (`resultsPerPage: 100`, `maxPagesPerQuery: 3-5`) + LinkedIn/email harvesting | **Primary Apify Actor**: Harvests up to 100 organic results per `$0.0045` page; pair with `$0` `businesslist.com.ng` seeding and `$0` direct `curl` website crawling. |
| `peakydev~leads-scraper-ppe` | `$0.005` actor start + `$0.001` / `result-item` (`LIMITED_PERMISSIONS`) | Non-Nigerian or supplemental B2B leads | **Sparse Nigerian coverage** (only ~15 AEC leads in Nigeria); always run `countOnly: true` before spending. |
| `code_crafter~leads-finder` | `$0.02` actor start + `$0.002` / `lead-fetched` (`FULL_PERMISSIONS`) | Alternative B2B leads actor when explicitly approved in Apify Console | Requires manual browser approval (`full-permission-actor-not-approved` HTTP 403 until approved). |
| `compass~crawler-google-places` | `$0.00005` actor start + `$0.004` / `place-scraped` + `$0.002` / `contact-details-scraped` | Discovering Nigerian AEC/commercial firms by category × city + capturing websites & phones | **Do NOT enable** the `lead-scraped` add-on (`$0.10` / lead). Crawl captured websites at `$0` using `curl` first. |
| `vdrmota~contact-info-scraper` | Pay-per-event (`pages-scraped`, `actor-start-gb`) | Fallback only for JS-rendered firm websites that return empty HTML via `curl` | Run only on high-value firms that failed direct `curl` extraction. |

---

## 4. Recommended Cost-Optimal Strategy on `$5` Free-Tier Keys

1. **Tier 0 ($0)**: Seed from public Nigerian directories/registries and workspace files; crawl every known firm website directly via `curl`.
2. **Tier 1 (High-Yield Named Leads)**: Run `code_crafter~leads-finder` (if permitted on the free key) or paginated `apify~google-search-scraper` X-Ray (`resultsPerPage: 100`) targeting Nigerian AEC roles + public emails.
3. **Tier 2 (Geo-Grid Firm Discovery)**: Run `compass~crawler-google-places` across Nigerian sub-sectors × cities (without the `$0.10` lead add-on), then immediately run `$0` `curl` website crawling on all discovered websites.
4. **Tier 3 (Targeted Gap-Fill)**: Run batched `apify~google-search-scraper` queries (modeled on `run_apify.py`) only for remaining high-priority firms missing an email or named contact.

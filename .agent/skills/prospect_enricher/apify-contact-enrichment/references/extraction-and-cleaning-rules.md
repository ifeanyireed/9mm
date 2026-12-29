# Contact Extraction, Cleaning & Ranking Rules

Ported and hardened from `/Volumes/ReedBreedCC/nccas/run_apify.py` for Nigerian B2B prospect pipelines.

---

## 1. Email Extraction & Cleaning

1. **Regex**: `[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+` (also decode `mailto:` links and HTML-obfuscated `&#64;` / `[at]` only when clearly present on a firm's official page).
2. **Prefix & Suffix Sanitization**:
   - Strip leading `Email:`, `E-mail:`, `contact:`, `CONTACTS` artifacts.
   - Strip trailing `.html`, `.php`, `.aspx`, `Read`, `Readmore`, and trailing punctuation (`.,;:\t\n\r`).
   - Repair concatenated TLD + trailing word artifacts (e.g., `info@firm.com.ngReadmore` → `info@firm.com.ng`).
3. **Strict Blocklists**:
   - **Ignored Domains/Substrings**: `sentry`, `wixpress`, `example`, `domain.com`, `company.com`, `visascheduling`, `nigeriaphonebook`, `eximpedia`, `gulfyp`, `all.biz`, `semfirms`, `tip-offs.com`, `ethics-line`, `cloudns`, `fixmail`.
   - **Ignored Asset Extensions**: `.png`, `.jpg`, `.jpeg`, `.gif`, `.svg`, `.webp`, `.css`, `.js`, `.woff`, `.woff2`.
   - **Ignored Local-Part Prefixes**: `first.last`, `first_last`, `firstname.lastname`, `firstname`, `lastname`, `jane.doe`, `john.doe`, `jsmith`, `user`, `yourname`, `example`, `noreply`, `no-reply`, `donotreply`, `mailer-daemon`, `postmaster`.
4. **Domain Preference & Nigerian SME Policy**:
   - When multiple valid emails are found for a firm, **prefer** the email whose domain matches the firm's official website or slug (`clean_name` prefix).
   - **Do NOT discard** `gmail.com`, `yahoo.com`, or `outlook.com` when the email is explicitly published on the firm's own website, Google Business profile, or official Nigerian directory listing (many Nigerian architecture studios and contractors operate on `@gmail.com`). Flag `is_free_webmail: true` in metadata rather than dropping a valid reachable contact; only block free webmail when it belongs to an unrelated third-party aggregator.

---

## 2. Nigerian Phone Extraction & Normalization

* **Regex**: `(?:\+?234[\s.-]?(?:\(0\))?[\s.-]?\d{1,4}[\s.-]?\d{3,4}[\s.-]?\d{3,4}|0[789][01]\d{8}|01[\s.-]?\d{7})`
* Reject dummy sequences (`000`, `111`, `1234`) and strings shorter than 9 digits.
* Normalize `080...` / `081...` / `070...` / `090...` / `091...` to `+234...` when exporting `prospects_master.csv`.

---

## 3. LinkedIn Profile Ranking & Name Parsing

Rank organic `linkedin.com/in/` results in strict preference order:
1. `ng.linkedin.com/in/` (explicit Nigerian LinkedIn profile)
2. `linkedin.com/in/` where title/description mentions `nigeria` and the URL has no foreign country subdomain (`uk.`, `in.`, `us.`, etc.)
3. Any `linkedin.com/in/` mentioning `nigeria`
4. Any `linkedin.com/in/` matching the firm name (flag for review if location is ambiguous)

**Title Parsing (`parse_serp_title`)**:
- Strip trailing `[-|] LinkedIn.*`.
- Split on `" - "` (or `" – "`): `parts[0]` is `contact_name`, `parts[1]` is `role`.
- Reject non-person titles containing `overview`, `about`, `jobs`, `careers`, `hiring`.
- Strip parenthetical credentials/notes from `contact_name`.

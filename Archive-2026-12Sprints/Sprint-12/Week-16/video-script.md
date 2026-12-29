# 🎬 Video Script: Skit: The DevOps Lead Who Found Unencrypted Customer Backups in Public Buckets

* **Brand:** ComplianceHub.ng (`https://www.compliancehub.ng`)
* **Sprint & Week:** Sprint 12 · Week 16 (BOFU — Decision: Engineering Architecture, Encryption-at-Rest & Automated DSAR Pipelines)
* **Format:** Dual-Track Talking Head + Skit (16:9 YouTube / LinkedIn + 60s Vertical Cutdown)
* **Target Runtime:** ~3 minutes 45 seconds (~625 spoken words)
* **Lead Persona:** Damilola Bakare (Principal DevOps & Backend Engineering Lead, Lagos B2B Payments & Health-Tech Scaleup)
* **Host:** Ifeanyi Felix (Head of Regulatory Affairs & Corporate Compliance, ComplianceHub.ng)

---

## Casting, Wardrobe & Audio Design

* **Ifeanyi Felix (Host):** Tailored charcoal blazer over emerald-accented shirt, calm authoritative delivery in a sunlit Victoria Island studio.
* **Damilola Bakare (Principal DevOps & Backend Lead):** Dark emerald crewneck sweater, sharp technical presence in a Yaba Lagos engineering war room with dual terminal monitors.
* **Legal Counsel (Skit Cameo):** Crisp white shirt, holding a bound 22-page privacy policy document.
* **SFX & Music Cue:** Subtle synth pulse (`-22 dB`); mechanical keyboard clicks; sharp red terminal alarm chime on `BUCKET ACL: PUBLIC-READ`; clean emerald deployment chime on KMS lock and DSAR pipeline pass.

---

## Track A & B: Full Dual-Track Script (~625 Spoken Words)

### [0:00–0:10] THE 10-SECOND HOOK
**VISUAL:** Split screen. Left: Polished 22-page privacy policy PDF stamped `NDPA 2023 READY`. Right: Terminal screen flashing `WARN: pg_dump_2027_02_21.sql · UNENCRYPTED · PUBLIC BUCKET`.
**SFX:** Sharp terminal alarm chime.
**IFEANYI (ON CAM):**
Your legal team published a twenty-two-page privacy policy on your website, yet your nightly PostgreSQL customer dumps are sitting unencrypted in a misconfigured cloud bucket. Under Nigeria's Data Protection Act 2023, real privacy compliance lives in production code, not Word documents—and one leaked backup can trigger a ten-million-naira fine or two percent of annual turnover.

### [0:10–0:45] THE HIGH (Fast Shipping & Polished Legal Copy)
**VISUAL:** B-roll of Yaba engineering team shipping code, fintech payment dashboards climbing, and Legal Counsel handing Damilola a bound 22-page privacy policy.
**DAMILOLA (TALKING HEAD):**
I lead DevOps and backend engineering for a fast-growing B2B payments and health-tech scaleup in Lagos. Every week our transaction volume was climbing, new enterprise merchants were onboarding onto our rails, and our product team was shipping new features every sprint. We were days away from signing a major commercial bank integration alongside our Nigeria Data Protection Commission Data Controller of Major Importance review. Our external legal counsel had just published a polished twenty-two-page privacy notice promising bank-grade encryption, strict retention limits, and instant data deletion. On paper, our governance posture looked spotless, and leadership assumed we were completely audit-ready.

### [0:45–1:30] THE CRASH (The Pre-Audit Cloud Sweep Exposes Three Gaps)
**VISUAL:** Skit cut: Damilola opens his terminal at 10:15 p.m. Camera zooms on `aws s3api` output showing unencrypted `pg_dump` files, zero lifecycle TTL rules, and a Slack channel full of manual SQL deletion tickets.
**SFX:** Low tension synth pulse.
**DAMILOLA (TALKING HEAD):**
Then at ten-fifteen on a Wednesday night, I ran a pre-audit sweep across our cloud infrastructure—and my stomach dropped. First, our nightly forty-gigabyte PostgreSQL customer dumps, holding Bank Verification Numbers, National Identification Numbers, and sensitive clinic claims, were syncing unencrypted into a misconfigured cloud storage bucket with permissive read rules. Second, when I inspected our database schemas and object storage lifecycle policies, there were zero retention Time-to-Live rules anywhere in production; three-year-old expired onboarding selfies and abandoned KYC drafts sat right next to active user tables. Third, our DSAR deletion workflow was completely manual—whenever a user requested erasure, engineers ran ad-hoc SQL queries across four microservices while deleted rows survived inside old snapshots.

### [1:30–2:15] THE REWIND & SPLIT-SCREEN CONTRAST
**VISUAL:** Fast rewind (`<< 2x`). Split screen:
* **Left (Legal-Copy-Only Stack):** Unencrypted `pg_dump` backups, zero retention TTLs, manual SQL deletion tickets, production dumps on laptops.
* **Right (Engineering-Led NDPA 2023 Stack):** KMS-encrypted backups, automated S3/Postgres TTLs, event-driven DSAR APIs, synthetic staging data.
**IFEANYI (TALKING HEAD):**
Under the Nigeria Data Protection Act 2023, a single unencrypted breach or ignored erasure request can trigger a ten-million-naira fine or two percent of your company's annual gross revenue. Paper privacy policies cannot encrypt a cloud bucket, block production dumps from reaching developer laptops, scrub BVN and NIN payloads from application logs, or purge expired rows automatically. Every promise your legal team makes to customers, commercial bank partners, and NDPC auditors must be enforced directly in infrastructure-as-code, database schemas, and microservice APIs. When legal copy and backend architecture live in separate worlds, every product release creates new statutory liability.

### [2:15–3:05] THE SYSTEM IN ACTION (Shipping Code-Level NDPA 2023 Controls)
**VISUAL:** Screen-capture walkthrough of Damilola's CI/CD pipeline and ComplianceHub HubPrivacy dashboard:
1. Terraform guardrail locks customer-managed KMS encryption and blocks public ACLs on all backup buckets.
2. Automated lifecycle TTL jobs purge expired KYC records at 30 days; synthetic seed data replaces production dumps in staging.
3. Event-driven DSAR endpoint emits signed erasure events across microservices and logs completion inside HubPrivacy.
**DAMILOLA (TALKING HEAD):**
We turned every legal promise into production code and wired our telemetry into ComplianceHub HubPrivacy. Within two weeks, every backup bucket was locked with customer-managed KMS encryption and automated CI/CD guardrails, scheduled TTL jobs cleared three years of expired KYC data, deterministic synthetic seed data replaced production dumps in staging, and our new event-driven DSAR deletion API handled erasure requests across every microservice automatically. We also gated third-party webhooks behind signed Data Processing Agreements and wired cloud audit logs to a seventy-two-hour breach playbook. We passed both the enterprise bank security review and our NDPC DCMI audit without a single critical finding.

### [3:05–3:45] THE CALL TO ACTION
**VISUAL:** Damilola smiling in the Yaba war room; cut to Ifeanyi in studio with clean lower-third URLs: `compliancehub.ng/modules/hubprivacy` and `compliancehub.ng/onboarding?module=hubprivacy`.
**IFEANYI (ON CAM):**
Legal copy tells customers what you promise. Production code proves what you actually protect. Map your data flows, verify your retention schedules, and lock your NDPA 2023 engineering controls at compliancehub.ng/modules/hubprivacy, or start your onboarding today at compliancehub.ng/onboarding?module=hubprivacy.

---

## 60-Second Vertical Cutdown (Reels / TikTok / YouTube Shorts)

* **[0:00–0:08] Hook:** "Your legal team published a 22-page privacy policy—so why are unencrypted PostgreSQL customer dumps sitting in a cloud bucket?"
* **[0:08–0:25] The Crash:** "Lagos Principal DevOps Lead Damilola Bakare ran a pre-audit sweep before a bank integration and found unencrypted BVN backups, zero retention TTLs, and manual SQL deletion scripts—exposing his scaleup to ₦10M or 2% turnover NDPC fines."
* **[0:25–0:45] The Fix:** "He locked KMS encryption on every backup bucket, automated 30-day KYC TTLs, replaced staging dumps with synthetic data, and shipped an event-driven DSAR deletion API wired into ComplianceHub HubPrivacy."
* **[0:45–0:60] CTA:** "Turn NDPA 2023 into production engineering controls at compliancehub.ng/modules/hubprivacy."

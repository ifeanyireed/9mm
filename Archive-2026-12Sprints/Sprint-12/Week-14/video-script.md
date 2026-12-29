# 🎬 Video Script: Code Demo: Catching Unmasked Customer Fields Inside a Live GitHub Pull Request

* **Sprint & Week**: Sprint 12 · Week 14 (MOFU — Consideration)
* **Format**: Dual-Track Talking Head + Live Code Demo (3:30 Long-Form + 60-Second Vertical Cutdown)
* **Host**: Ifeanyi Felix (Head of Regulatory Affairs & Corporate Compliance, ComplianceHub.ng)
* **Target Persona**: Fintech CTOs, VPs of Engineering, CISOs & Data Protection Officers (NDPA 2023)
* **Target Spoken Word Count**: ~620 words

---

## 1. Production & Casting Notes

* **Set & Wardrobe**: Clean Lagos tech-office backdrop with subtle Sovereign Emerald (`#064E3B`) and Regulatory Gold (`#D97706`) lighting accents; smart-casual blazer.
* **Screen Capture Specs**: 1080p crisp dark-mode IDE / GitHub Pull Request view paired with ComplianceHub HubPrivacy status check panel.
* **SFX & Audio Cues**:
  * `00:00` — Crisp mechanical keyboard click + subtle sub-bass thump on the "RED PR BLOCKED" alert.
  * `01:15` — Notification chime (`Ping!`) as the static policy portal shows a false green badge.
  * `02:10` — Clean terminal success chime when the encrypted migration passes HubPrivacy CI/CD.

---

## 2. Full Dual-Track Script (Talking Head + Code Demo)

| Timestamp | Visual / Screen Action | Spoken Narration (Ifeanyi Felix) |
| :--- | :--- | :--- |
| **00:00 – 00:12** | **HOOK:** Tight close-up on host. Cut immediately to a split-screen: a green "NDPA Compliant" dashboard badge on the left vs. a SQL file `bvn_raw VARCHAR(11)` merging in GitHub on the right. | Your NDPA policy portal says you're 100% compliant. So why did an unencrypted BVN column just ship to production in a Friday pull request? |
| **00:12 – 00:45** | **THE HIGH:** B-roll of a Lagos fintech engineering team shipping fast. Green checkmarks flying across Jira and Slack. | Meet Seyi Ogunleye, VP of Engineering at a fast-growing Lagos payments and credit fintech. His team ships forty pull requests a week across twelve microservices. Legal has signed all the NDPA 2023 policy templates. Staff completed their annual privacy training. On paper, everything looks spotless. |
| **00:45 – 01:25** | **THE CRASH:** Screen zooms into a post-incident audit alert. A `borrower_kyc` migration shows `nin_lookup_payload` in plaintext, plus a Sentry error log dumping customer phone numbers. | Then came the Thursday afternoon audit. A routine security scan uncovered an unencrypted `bvn_raw` column sitting in production for three sprints. Worse, a staging update was logging full customer NINs and home addresses in plaintext. When a borrower filed a Data Subject Access Request, Seyi's engineers burned nineteen hours grepping across twelve repositories because no live data map existed. Under NDPA 2023, one unencrypted leak exposes a fintech to ₦10 million in statutory penalties—plus a mandatory 72-hour NDPC breach report. |
| **01:25 – 01:55** | **THE REWIND & SPLIT-SCREEN CONTRAST:** Screen rewinds to the original GitHub PR. Left side: "Static Policy Portal (Manual PDFs, Quarterly Spreadsheets)". Right side: "ComplianceHub HubPrivacy CI/CD Scanner". | Let's rewind that pull request. Why did a green compliance portal miss a live database leak? Because static portals only track uploaded PDFs. They never read your SQL migrations, your TypeORM models, or your logger calls. Real privacy engineering lives inside GitHub, where code actually ships. |
| **01:55 – 02:55** | **LIVE CODE DEMO (4 CI/CD CHECKS):** Screen capture of a live GitHub PR. `HubPrivacy Check` runs in 30 seconds and blocks the merge with 4 inline annotations. | Watch what happens when we run **ComplianceHub HubPrivacy** on Seyi's exact pull request. **Check one:** our SQL migration scanner parses the diff and flags `bvn_raw` immediately because it lacks field-level encryption. **Check two:** our AST linter catches an unredacted `logger.info` call dumping customer phone numbers before it hits CloudWatch. **Check three:** HubPrivacy scans `package.json` and flags a new US-hosted analytics SDK for NDPA cross-border transfer review. **Check four:** the moment the developer fixes the encryption annotation and pushes again, HubPrivacy passes the PR in thirty seconds and auto-updates the company's live Record of Processing Activities—zero Slack chasing, zero manual spreadsheets. |
| **02:55 – 03:30** | **CTA & CLOSE:** Host back on camera. Lower-third graphic displays `compliancehub.ng/modules/hubprivacy` and `compliancehub.ng/onboarding?module=hubprivacy`. | Your policy portal tells regulators what you intend to protect. Your CI/CD pipeline proves what you actually enforce in production. Ready to stress-test your GitHub repositories against NDPA 2023? Visit **compliancehub.ng/modules/hubprivacy** or run a live repository scan today at **compliancehub.ng/onboarding?module=hubprivacy**. |

---

## 3. 60-Second Vertical Cutdown (Reels / TikTok / YouTube Shorts)

* **00:00 – 00:08 (Hook)**: "Your NDPA portal is green—so why did an unencrypted BVN column just ship in a Friday pull request?" *(Split screen: Green dashboard vs. `bvn_raw` SQL diff)*
* **00:08 – 00:25 (The Gap)**: "Static compliance portals only hold PDFs and quarterly spreadsheets. They never read your PostgreSQL migrations, your logger calls, or your new third-party SDKs. One unencrypted leak under NDPA 2023 means ₦10 million in statutory risk and 19-hour DSAR repo hunts."
* **00:25 – 00:48 (The Demo)**: "Watch **ComplianceHub HubPrivacy** inside GitHub Actions: in 30 seconds, it blocks unencrypted `bvn` and `nin` columns, catches plaintext KYC logs, flags unapproved cross-border SDKs, and auto-updates your live RoPA."
* **00:48 – 01:00 (CTA)**: "Stop trusting static checklists. Stress-test your GitHub pipeline at **compliancehub.ng/modules/hubprivacy**."

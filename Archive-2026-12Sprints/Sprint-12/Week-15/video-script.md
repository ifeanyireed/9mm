# 🎬 Video Script: Architecture Debrief: Three Silent Leaks Found Across 200 Nigerian Apps

* **Brand:** ComplianceHub.ng (`https://www.compliancehub.ng`)
* **Sprint & Week:** Sprint 12 · Week 15 (TOFU — Awareness: NDPA 2023 & NDPC DCMI Readiness)
* **Format:** Dual-Track Talking Head + Architecture Debrief (16:9 YouTube / LinkedIn + 60s Vertical Cutdown)
* **Target Runtime:** ~3 minutes 45 seconds (~625 spoken words)
* **Lead Persona:** Tunde Balogun (VP of Engineering & acting Data Protection Officer, 850,000-user Yaba Consumer Fintech)
* **Host:** Ifeanyi Felix (Head of Regulatory Affairs & Corporate Compliance, ComplianceHub.ng)

---

## Casting, Wardrobe & Audio Design

* **Ifeanyi Felix (Host):** Tailored charcoal blazer over emerald-accented shirt, calm authoritative delivery in a sunlit Victoria Island studio.
* **Tunde Balogun (VP of Engineering & acting DPO):** Clean dark crew-neck under an olive overshirt, sharp technical presence in a Yaba engineering workspace.
* **SFX & Music Cue:** Crisp packet-sniffer telemetry pings; subtle minimalist synth pulse (`-22 dB`); sharp amber alert tone on outbound PII leak detection; clean emerald chime on CI/CD gate pass.

---

## Track A & B: Full Dual-Track Script (~625 Spoken Words)

### [0:00–0:10] THE 10-SECOND HOOK
**VISUAL:** Split screen. Left: Clean backend server diagram with green padlocks. Right: Live mobile packet-sniffer console flashing red outbound requests: `POST /track -> nin_raw, phone_hash, imei -> overseas-analytics.io`.
**SFX:** Sharp alert tone.
**IFEANYI (ON CAM):**
Your backend databases are encrypted, and your API keys are rotated—so why did 74% of 200 audited Nigerian apps silently leak user PII through third-party SDKs?

### [0:10–0:45] THE HIGH (Clean Servers, Growing User Base)
**VISUAL:** B-roll of Yaba tech hub developers shipping code, followed by Tunde Balogun reviewing green deployment pipelines and user-growth charts reaching 850,000 borrowers.
**TUNDE (TALKING HEAD):**
We serve 850,000 Nigerian users on our consumer lending app out of Yaba. On the server side, our architecture is tight: encrypted Postgres clusters, short-lived JWTs, and strict role-based access. Every sprint shipped fast, and our growth team plugged in analytics, attribution, and crash-reporting SDKs so we could measure onboarding conversion.

### [0:45–1:30] THE CRASH (The Pre-Audit Packet Inspection)
**VISUAL:** Screen-capture of a network proxy intercepting mobile app launch traffic before login, revealing unconsented device IDs and raw KYC failure payloads.
**SFX:** Low tension pulse.
**TUNDE (TALKING HEAD):**
Then we ran a pre-audit packet inspection ahead of our NDPC Data Controller of Major Importance filing. What we saw shook the whole team. First, an attribution SDK added eighteen months ago was firing hashed phone numbers and IMEIs on app launch before the user tapped consent. Second, a crash-reporting library was capturing full HTTP error payloads whenever KYC timed out—exporting raw NIN and BVN strings to offshore logs. Worse, our legal privacy policy listed five processors while fourteen SDKs were actually compiled inside the binary.

### [1:30–2:15] THE REWIND & SPLIT-SCREEN CONTRAST
**VISUAL:** Fast rewind (`<< 2x`). Split screen:
* **Left (Unmanaged Mobile Binary):** Pre-consent SDK launch, unmasked KYC crash payloads, static annual spreadsheets, ₦10 million+ NDPA enforcement exposure.
* **Right (ComplianceHub HubPrivacy):** CI/CD binary SDK gate, runtime consent-gated initializers, deterministic PII scrubbing, live RoPA ledger.
**IFEANYI (TALKING HEAD):**
Across two hundred Nigerian app audits, 74% failed for the exact same reason: backend security never inspects what third-party SDKs do on the handset. Under the NDPA 2023, silent SDK telemetry and unmapped offshore transfers are direct statutory violations.

### [2:15–3:05] THE SYSTEM IN ACTION (Architecture Debrief)
**VISUAL:** Clean architecture diagram and ComplianceHub HubPrivacy dashboard walkthrough:
1. CI/CD build step scans `.apk` and `.ipa` manifests and blocks an unvetted ad-network dependency.
2. Runtime Consent Management wrapper holds analytics initializers until explicit user opt-in.
3. Live Record of Processing Activities (RoPA) links all fourteen SDKs to signed DPAs and Part VIII transfer records.
**TUNDE (TALKING HEAD):**
We wired ComplianceHub HubPrivacy directly into our release pipeline. Now, any pull request that adds an unapproved SDK fails the build automatically. Our crash logs scrub NIN and BVN strings deterministically before leaving the phone, and our Record of Processing Activities updates itself whenever dependencies change. What used to take three weeks of manual screenshots before an audit now sits ready in one vault.

### [3:05–3:45] THE CALL TO ACTION
**VISUAL:** Tunde in Yaba workspace; cut to Ifeanyi in studio with clean lower-third URLs: `compliancehub.ng/modules/hubprivacy` and `compliancehub.ng/onboarding?module=hubprivacy`.
**IFEANYI (TALKING HEAD):**
Your backend firewalls protect your database—make sure your third-party SDKs aren't leaking user trust. Audit your mobile SDK footprint today at compliancehub.ng/modules/hubprivacy, or start your guided workspace at compliancehub.ng/onboarding?module=hubprivacy.

---

## 60-Second Vertical Cutdown (Reels / TikTok / YouTube Shorts)

* **[0:00–0:08] Hook:** "74% of 200 audited Nigerian apps were silently leaking user PII through third-party SDKs—even with encrypted backends."
* **[0:08–0:25] The Crash:** "Yaba VP of Engineering Tunde Balogun ran a packet check on his 850,000-user lending app ahead of an NDPC DCMI audit. An old attribution SDK was firing phone hashes before consent, and crash logs were exporting raw NIN payloads offshore."
* **[0:25–0:45] The Fix:** "He integrated ComplianceHub HubPrivacy: automated CI/CD binary scanning, runtime consent-gated SDKs, PII log scrubbing, and a live RoPA synced to every build."
* **[0:45–0:60] CTA:** "Inspect your app's SDK exposure before the NDPC does at compliancehub.ng/modules/hubprivacy."

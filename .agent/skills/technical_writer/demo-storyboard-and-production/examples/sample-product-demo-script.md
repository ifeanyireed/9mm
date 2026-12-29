# Unified Retail POS & Shift Reconciliation — Monthly Campaign Demo & Course Module 04

> **Illustrative Reference Sample**: This example demonstrates the exact formatting, 16:9 landscape shot pacing (`[A-HEAD] ≤ 10.0s`), `#00B140` green-screen compositing metadata, real historical underdog storytelling (`HIST-01`), strict Sprint isolation (`ISO-01`), and 4-part structure required by the `technical_writer` demo-script skill suite. When executing a live production run, browse `/Volumes/ReedBreedCC/ofia_ng` directly to verify component-level labels.

## 0. Course & Production Metadata

| Field | Value |
| :--- | :--- |
| **Course Title** | Ofia Omnichannel Retail Mastery |
| **Brand / Track** | Ofia.ng (Studio Ochre & Walnut Palette: `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · `Dropa`) |
| **Visual Reference** | `Woman_recording_software_product…_ca882dcd_2K.jpg` (`2688×1512`, Grace Jude studio look) |
| **Expression Marker Key** | `[tone]`, `[pacing]`, `[on-camera]` cues inline in monologues (excluded from spoken WPM) |
| **Module Number** | Module 04 of 04 |
| **Campaign Month & Demo Focus** | Month 04 — Unified Retail POS & Shift Reconciliation |
| **Historical Case Study (`HIST-01`)** | Sam Walton & Wal-Mart Discount City (Rogers, Arkansas, July 2, 1962) vs. Sears & Kmart; 1983 UPC Barcode POS Sync (Encyclopaedia Britannica, Harvard Business School, CIO) |
| **Prerequisites** | Module 03: Niche Marketplace & Escrow Settlement |
| **Learning Outcomes** | 1. Process multi-tender POS checkouts · 2. Sync walk-in sales with live inventory · 3. Reconcile end-of-shift cashier totals · 4. Resolve shift-close discrepancies |
| **Format & Aspect Ratio** | 16:9 Landscape Only (`1920×1080`, 30fps master / 60fps UI capture) |
| **Target Runtime & Word Count** | `02:35` (`155s`, ~358 spoken words at ~139 WPM — condensed reference sample) |
| **Target Project Repo** | `/Volumes/ReedBreedCC/ofia_ng` |
| **Repo Branch / Snapshot** | `main` *(Illustrative route anchors; verify live repo before capture)* |
| **Presenter** | Grace Jude (Enterprise Growth Lead) |
| **Author & Status** | `@Ifeanyi Felix` · Reference Example |

---

## 1. Repo Feature Inventory & Part 2 → Part 3 Traceability Matrix

### 1.1 Repo Feature Inventory
| Module / Feature | Route | UI Labels & Controls | Repo Source Status |
| :--- | :--- | :--- | :--- |
| SmartPOS Register | `/erp/admin/pos` | `Point of Sale` → Product Search → `Multi-Tender` (`Cash` / `Card` / `Transfer`) → `Complete Sale` | Illustrative route anchor (`[REPO-UNVERIFIED — CONFIRM BEFORE CAPTURE]`) |
| Live Inventory Sync | `/erp/admin/inventory` | `Inventory` → SKU Stock Table → `Auto-Deducted` status badge | Illustrative route anchor (`[REPO-UNVERIFIED — CONFIRM BEFORE CAPTURE]`) |
| Shift Reconciliation | `/erp/accountant/reconcile` | `Accountant` → `Reconcile` → `Close Shift` → `Variance Summary` banner | Illustrative route anchor (`[REPO-UNVERIFIED — CONFIRM BEFORE CAPTURE]`) |

### 1.2 Part 2 (Pros & Cons) → Part 3 (Product Demo) Coverage Matrix
| BP-ID | Type | Best Practice Hook | Target Module & Route | Exact UI Path | Repo Source | Demo Shot IDs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BP-01` | `PRO` | To achieve instant stock accuracy across walk-in and online buyers, process every counter checkout on a unified POS register. | SmartPOS (`/erp/admin/pos`) & Inventory (`/erp/admin/inventory`) | `Point of Sale` → `Complete Sale` → `Inventory` | `/Volumes/ReedBreedCC/ofia_ng` | `SHOT-007`–`SHOT-009` |
| `BP-02` | `CON` | To avoid end-of-day cash leakage and transfer disputes, log split tenders before handing over a receipt. | SmartPOS (`/erp/admin/pos`) & Reconcile (`/erp/accountant/reconcile`) | `Multi-Tender` → `Reconcile` → `Close Shift` | `/Volumes/ReedBreedCC/ofia_ng` | `SHOT-008`, `SHOT-010` |

---

## 2. Shot-by-Shot 16:9 Landscape AV Production Script

### Part 1: Case Study (Direct Open — Real Historical Underdog Narration)
#### `SHOT-001` | `[A-HEAD]` | `00:00–00:08` (`8.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[warm, conversational] On July 2, 1962, Sam Walton opened the first Wal-Mart Discount City in small-town Rogers, Arkansas—[slight lean-in] going up against retail giants Sears and Kmart."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU, eye-line to lens, studio backdrop (`8.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Lower-third (`00:01–00:05`): `Grace Jude — Enterprise Growth Lead` |
| **On-Screen Text** | `Historical Case Study: Rogers, Arkansas (1962)` |
| **Audio / SFX** | Clean VO (`-14 LUFS`), soft percussive bed (`-24 dB`) |
| **Green-Screen Slot** | `GS-FULL-001` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) · `Z-2` Matte, `Z-3` Lower-Third |

#### `SHOT-002` | `[C-IMG]` | `00:08–00:18` (`10.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[intrigued] While legacy department stores expanded slowly in major cities, Walton focused on underserved rural towns [beat] within a single day's drive of his distribution center."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Archival photo of Sam Walton outside the 1962 Rogers, Arkansas store; right-hand card displays `July 2, 1962 · Rogers, Arkansas` |
| **On-Screen Text** | `July 2, 1962 · Rogers, Arkansas` |
| **Audio / SFX** | Subtle archival ambiance (`-28 dB`), narrator VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-001` · `#00B140` (`X:120, Y:150, W:1024, H:576`) · `Z-1` Card Chrome, `Z-3` Location Tag |

#### `SHOT-003` | `[B-MGFX]` | `00:18–00:31` (`13.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[sober, measured] Early discount stores struggled with stockouts and slow manual reorders. [pause 0.5s] [emphatic] By 1983, Walmart wired UPC barcode scanners at every register directly to warehouse inventory—outpacing Sears and Kmart."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 animated timeline (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `00:18`: Manual stock ledger; `00:23`: `1983 UPC Barcode POS`; `00:27`: Live POS → Warehouse Inventory Sync |
| **On-Screen Text** | `1983 · Barcode POS Sync Outpaced Retail Giants` |
| **Audio / SFX** | Barcode beep SFX (`00:23`), subtle chime (`00:27`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-004` | `[A-HEAD]` | `00:31–00:39` (`8.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] Walton didn't outspend Sears in real estate. [warm, conversational] Let's walk through some essential industry best practices for retail operators today."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU, slight lean-in for emphasis (`8.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut from `[B-MGFX]`; no lower-third |
| **On-Screen Text** | `Industry Best Practices: Retail POS Control` |
| **Audio / SFX** | VO (`-14 LUFS`), music bed lifts slightly at `00:38` |
| **Green-Screen Slot** | `GS-FULL-002` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

---

### Part 2: Pros & Cons Best Practices
#### `SHOT-005` | `[B-MGFX]` | `00:39–00:56` (`17.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve instant stock accuracy across walk-in and online buyers, process every counter checkout on a unified POS register. [reassuring] Syncing every scan to your live shelf count prevents staff from overselling items that already left the store."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-01 [PRO]` in `#482B17` Deep Espresso badge with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Card slides from left (`00:39`); animated POS → Inventory sync arrow (`00:48`) |
| **On-Screen Text** | `PRO · Unified POS Checkout → Live Stock Sync` |
| **Audio / SFX** | Clean whoosh (`00:39`), crisp positive chime (`00:48`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-006` | `[B-MGFX]` | `00:56–01:13` (`17.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid end-of-day cash leakage and transfer disputes, log split tenders before handing over a receipt. [slow down] Guessing which customer paid by transfer versus card at closing time is how store margins quietly vanish."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-02 [CON]` in `#A95912` Burnt Ochre warning badge on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Card flips cleanly (`00:56`); three tender pills (`Cash`, `Card`, `Transfer`) lock into place (`01:04`) |
| **On-Screen Text** | `CON · Avoid Leakage → Log Split Tenders First` |
| **Audio / SFX** | Soft card flip (`00:56`), triple lock click (`01:04`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

---

### Part 3: Product Demos (Repo-Grounded Walkthrough)
#### `SHOT-007` | `[A-HEAD]` | `01:13–01:21` (`8.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[encouraging] Let's open Ofia and wire both habits into your daily counter workflow."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU bridge (`8.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | J-cut audio into `[D-SCR]` at `01:20.5` |
| **On-Screen Text** | `Live Demo: Ofia SmartPOS` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-003` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-008` | `[D-SCR]` | `01:21–01:41` (`20.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] In the left sidebar, click Point of Sale. [beat] Scan or pick the item, choose Multi-Tender to split Cash and Bank Transfer, and click Complete Sale. Watch the confirmation toast lock in the order."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Cursor clicks `Point of Sale` (`01:23`), selects SKU (`01:28`), toggles `Multi-Tender` (`01:32`), `145%` zoom on `Complete Sale` & toast (`01:36`) |
| **On-Screen Text** | `Route: /erp/admin/pos · BP-01 & BP-02` |
| **Audio / SFX** | Subtle cursor click SFX (`01:23`, `01:32`, `01:36`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-002` · `#00B140` (`X:160, Y:110, W:1600, H:900`) · `Z-1` Browser Frame, `Z-3` Zoom Ring |

#### `SHOT-009` | `[D-SCR]` | `01:41–01:55` (`14.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Jump to Inventory—that same headphone SKU dropped by one unit immediately. [confident] And at closing, open Accountant, then Reconcile, and click Close Shift to verify every tender matches."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Right panel (`X:1272..1848`) lists `1. Stock Auto-Deducted` & `2. Shift Reconciled`; `150%` zoom on `Close Shift` (`01:50`) |
| **On-Screen Text** | `Routes: /erp/admin/inventory · /erp/accountant/reconcile` |
| **Audio / SFX** | Verification chime (`01:53`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-003` · `#00B140` (`X:72, Y:162, W:1152, H:648`) · `Z-3` Right-Side Checklist |

---

### Part 4: Tutorials ("How-to" FAQ Narration)
#### `SHOT-010` | `[B-MGFX]` | `01:55–02:03` (`8.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] How do I handle a customer who wants to pay half in cash and half by bank transfer?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 01`) |
| **Visual / Motion Spec** | Crisp question card centered in Title-Safe with `Q1` badge |
| **On-Screen Text** | `How do I split Cash and Bank Transfer on one receipt?` |
| **Audio / SFX** | Soft pop SFX (`01:55`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-011` | `[D-SCR]` | `02:03–02:18` (`15.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Select Multi-Tender right before checkout on the Point of Sale screen. [beat] Enter the exact cash received first, add the bank transfer reference in the second row, and the register balances the total automatically—never split one order into two separate receipts."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Left panel summarizes `Step 1: Multi-Tender → Step 2: Cash + Transfer Ref`; `140%` zoom on tender balance bar |
| **On-Screen Text** | `FAQ 01 · Multi-Tender Split` |
| **Audio / SFX** | Click SFX (`02:05`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-004` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

---

### Course Closing Bridge & Campaign CTA
#### `SHOT-012` | `[A-HEAD]` | `02:18–02:27` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[warm smile] You can now run unified POS checkouts, live stock deductions, and clean shift closes across every retail counter."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU closing (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Subtle course completion badge top-right (`Z-3`) |
| **On-Screen Text** | `Course Complete · Module 04 of 04` |
| **Audio / SFX** | Warm closing chord (`-22 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-004` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

`[COURSE-CUT-IN: Monthly Campaign Offer]`
#### `SHOT-013` | `[B-MGFX]` | `02:27–02:35` (`8.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[encouraging] Claim your April retail onboarding session today at ofia.ng/book."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` End-card CTA (`#482B17` Deep Espresso base, `#F5A804` Warm Amber highlight, `#FAF6F0` typography) |
| **Visual / Motion Spec** | Ofia logo + live URL `https://www.ofia.ng/book` |
| **On-Screen Text** | `https://www.ofia.ng/book` |
| **Audio / SFX** | Outro resolve (`-20 dB`) |
| **Green-Screen Slot** | None (`Asset Ready`) |
`[COURSE-CUT-OUT: End Evergreen Trim]`

---

## 3. Master Production Handoff Manifests

### 3.1 Pending Green-Screen Slots Manifest
| Slot ID | Shot ID | Timecode | Mode | Preset & Coordinates (`1920×1080`) | Z-Stack & Notes | Asset Owner |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `GS-FULL-001` | `SHOT-001` | `00:00–00:08` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140`; `Z-3` Lower-Third | Studio / Talent |
| `GS-INSET-001` | `SHOT-002` | `00:08–00:18` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-FULL-002` | `SHOT-004` | `00:31–00:39` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-FULL-003` | `SHOT-007` | `01:13–01:21` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-002` | `SHOT-008` | `01:21–01:41` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Ring | Screen Capture |
| `GS-INSET-003` | `SHOT-009` | `01:41–01:55` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Checklist | Screen Capture |
| `GS-INSET-004` | `SHOT-011` | `02:03–02:18` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Step List | Screen Capture |
| `GS-FULL-004` | `SHOT-012` | `02:18–02:27` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140`; `Z-3` Course Badge | Studio / Talent |

### 3.2 Screen Recording Capture Sheet (`1920×1080`, 60fps)
| Capture ID | Shot IDs | Route | Seed Data & Pre-State | Cursor Waypoints & Zoom Cues |
| :--- | :--- | :--- | :--- | :--- |
| `CAP-01` | `SHOT-008`, `SHOT-011` | `/erp/admin/pos` | `Ikeja Showroom`, SKU `HP-ANC-400` (12 units in stock) | Click `Point of Sale` → Select SKU → `Multi-Tender` → `Complete Sale` (`145%` zoom) |
| `CAP-02` | `SHOT-009` | `/erp/admin/inventory`, `/erp/accountant/reconcile` | SKU `HP-ANC-400` now 11 units; open cashier shift | Show updated stock → Navigate `Accountant` → `Reconcile` → `Close Shift` (`150%` zoom) |

### 3.3 Motion Graphics & Infographic Pack (`16:9` `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · `Dropa`)
| MGFX ID | Shot ID | Duration | Visual Layout & Kinetic Text |
| :--- | :--- | :--- | :--- |
| `MGFX-01` | `SHOT-003` | `13.0s` | Timeline: `1983 · Barcode POS Sync Outpaced Retail Giants` |
| `MGFX-02` | `SHOT-005` | `17.0s` | `PRO · Unified POS Checkout → Live Stock Sync` |
| `MGFX-03` | `SHOT-006` | `17.0s` | `CON · Avoid Leakage → Log Split Tenders First` |
| `MGFX-04` | `SHOT-010` | `8.0s` | `FAQ 01` Question Card |
| `MGFX-05` | `SHOT-013` | `8.0s` | End-card CTA (`https://www.ofia.ng/book`) |

### 3.4 Image Spotlight Curated Asset Log (`IMG-02`, `IMG-06`)
| Asset ID | Shot ID | Subject & Caption | Status |
| :--- | :--- | :--- | :--- |
| `IMG-SPOT-01` | `SHOT-002` | Archival photograph of Sam Walton outside the first Wal-Mart Discount City in Rogers, Arkansas (July 2, 1962) | Pending → `GS-INSET-001` |

### 3.5 Course Compilation & LMS Packaging Notes
* **Course Splice Timestamp**: Trim `[COURSE-CUT-IN]` to `[COURSE-CUT-OUT]` (`SHOT-013`, `02:27–02:35`).
* **LMS Lesson Summary**:
  - Process multi-tender walk-in sales from `/erp/admin/pos` to keep online and offline inventory synchronized.
  - Log split Cash, Card, and Bank Transfer tenders before issuing receipts to prevent end-of-day variance.
  - Close cashier shifts cleanly from `/erp/accountant/reconcile`.
* **Comprehension Check (3 Questions)**:
  1. Which Ofia route processes walk-in multi-tender checkouts? — **Answer:** `/erp/admin/pos`
  2. Why should cashiers log split tenders before handing over a receipt? — **Answer:** To prevent end-of-day cash leakage and unverified transfer disputes.
  3. Where do accountants finalize and verify end-of-shift totals? — **Answer:** `/erp/accountant/reconcile` (`Close Shift`)

# 🎬 Video Script: "From Disconnected POS to Unified Omnichannel"

* **Sprint & Week**: Sprint 04 (Omnichannel Retail) · Week 11 (Live Product Walkthrough & Real-Time Till Syncing)
* **Topic**: From disconnected POS to unified omnichannel: Watching an online order update the physical till instantly
* **Format**: Dual-Track Talking Head (TH) + Drama Skit (DRAMA) + Live Screen-Recording Walkthrough
* **Target Runtime**: ~4:15 (~625 spoken words at 140 WPM)
* **Cast**: Host (@Ifeanyi Felix), Funke (Multi-Branch Showroom & Supermarket Operator, Victoria Island & Ikeja), Chidi (Victoria Island Till Cashier), Bola (Rival Supermarket Manager in Ikeja)
* **Brand in the Skit**: Funke's Fresh & Home Mart (Victoria Island & Ikeja, Lagos)
* **Product Pitched**: **Ofia POS Terminal & Enterprise ERP** (`/erp/admin/pos`, `/erp/accountant/ledger`, `/erp/accountant/reconcile`, `https://www.ofia.ng/products`)

---

## Technical & Casting Notes
* **Visual Style**: Crisp editorial contrast. High-key studio lighting for the host with clean UI overlays, paired with a split-screen walkthrough showing Funke's calm Victoria Island showroom and Ikeja supermarket syncing in real time against Bola's chaotic Ikeja till counter.
* **Casting**:
  * **Host (@Ifeanyi Felix)**: Sharp, grounded retail systems strategist in a structured navy blazer over a crisp white crew-neck tee.
  * **Funke**: Poised, decisive retail operator, 35, managing both her Victoria Island showroom and Ikeja supermarket from a single tablet.
  * **Chidi**: Alert, calm Victoria Island cashier operating the Ofia POS terminal.
  * **Bola**: Flustered rival supermarket manager in Ikeja, surrounded by loose bank POS slips, handwritten stock notebooks, and ringing customer calls.
* **Sound Design**: Steady percussive synth pulse under TH segments. Chaotic overlapping till beeps, paper tearing, and phone chatter in Bola's store, contrasting with crisp barcode scans, instant digital chime alerts, and clean keyboard clicks during the Ofia screen-recording walkthrough.

---

## Dual-Track Master Production Script

### [0:00 – 0:25] Cold Open: The Two-Second Stock Collision (TH)
**[VISUAL]**: IFEANYI standing center-frame in a clean studio. Behind him, two glowing retail nodes—*Victoria Island Showroom* and *Online Storefront*—pulse independently until a red warning light flashes between them.

**IFEANYI (Host)**:
"Every multi-branch retailer in Lagos knows this exact nightmare. A walk-in shopper picks up the last blender at your Victoria Island showroom while, at the exact same second, an online buyer pays for that same unit from your website. When your physical till and your online store do not share one live database, you sell inventory twice, trigger refund battles, and spend every night reconciling disconnected bank POS slips by hand. Today, I am walking you through how a unified omnichannel till processes an in-store POS sale and an online order simultaneously without a single manual update."

---

### [0:25 – 1:15] Scene 1: The Split-Screen Till Test (DRAMA + SCREEN RECORDING)
**[VISUAL: SPLIT-SCREEN CONTRAST]**:
* *LEFT (Bola's Store, Ikeja)*: Paper receipts piled beside three standalone bank POS machines. Bola yells across the aisle while holding a spreadsheet printout.
* *RIGHT (Funke's Showroom, Victoria Island)*: Clean checkout counter. Chidi scans a barcode on `/erp/admin/pos` while Funke watches the live inventory counter on her tablet.

**BOLA** *(frantically flipping through a ledger book)*:
"Hold on, madam! Somebody just paid online for the last air fryer, and you already tapped your card on my POS! Let me call our online desk to confirm if Ikeja still has one left!"

**FUNKE** *(calmly watching her screen)*:
"Chidi, we have a walk-in buyer checking out two espresso machines at Counter One. Let us watch what happens when an online order hits the exact same SKU at the exact same moment."

**[SCREEN RECORDING OVERLAY — `/erp/admin/pos` & Online Storefront]**:
* Cursor clicks **Complete POS Sale (2 units)** on `/erp/admin/pos` at Victoria Island.
* Simultaneously, an incoming online order for **1 unit** arrives from a buyer in Lekki.
* Available stock counter drops instantly from `5` to `2` across both Victoria Island and the web storefront.

**CHIDI** *(glancing at the terminal)*:
"Done. Walk-in receipt printed, card settlement logged, and the online order just reserved unit three for Ikeja dispatch."

---

### [1:15 – 2:30] Scene 2: Inside the Unified Ledger & Reconciliation Engine (SCREEN WALKTHROUGH)
**[VISUAL]**: Full-screen capture of **Ofia POS Terminal & Enterprise ERP** moving cleanly from `/erp/admin/pos` into `/erp/accountant/ledger` and `/erp/accountant/reconcile`.

**IFEANYI (Host, V.O.)**:
"Watch closely at what just happened behind the counter. On `/erp/admin/pos`, Chidi did not open a separate banking app or scribble an invoice number into a notebook. The terminal accepted the card tap, deducted two units from the Victoria Island bin, and posted the journal entry straight into `/erp/accountant/ledger`."

**[VISUAL]**: Screen zooms into `/erp/accountant/ledger`, highlighting two rows stamped seconds apart:
* `POS-VI-8842 · Walk-In Card Settlement · ₦420,000 · Cleared`
* `WEB-LK-8843 · Online Transfer Webhook · ₦210,000 · Cleared`

**IFEANYI (Host, V.O.)**:
"Now look at `/erp/accountant/reconcile`. Instead of matching forty crumpled paper slips against bank alerts at 10:00 PM, every cash, card, transfer, and online checkout transaction lands in one reconciled settlement queue. Physical till totals and online payouts match down to the last kobo."

**FUNKE** *(smiling at Chidi)*:
"Six months ago, closing Victoria Island and Ikeja took us three hours every night. Now our accounts balance before we lock the front door."

**[SFX]**: Crisp confirmation chime as the daily reconciliation badge turns green: `100% Matched`.

---

### [2:30 – 3:20] TH Segment: Why Disconnected Channels Bleed Margin (TH)
**[VISUAL]**: IFEANYI steps forward as three operational metrics appear beside him: *Real-Time Stock Sync*, *Zero Double-Selling*, *Instant Ledger Close*.

**IFEANYI (Host)**:
"When retail directors run separate software for their showroom POS, their supermarket aisles, and their online catalog, every branch becomes a blind spot. Staff guess what is in stock, accountants chase missing POS settlements across three banks, and loyal walk-in shoppers never appear in your digital customer history. Connecting `/erp/admin/pos`, `/erp/accountant/ledger`, and `/erp/accountant/reconcile` turns every physical counter and digital cart into one synchronized engine."

---

### [3:20 – 4:00] Scene 3: The Ikeja Evening Close (DRAMA)
**[VISUAL]**: 8:30 PM at Funke's Ikeja supermarket. Funke checks her tablet while staff lock the shutters calmly.

**CHIDI** *(on a quick video check-in from Victoria Island)*:
"Boss, Victoria Island shift closed. Zero stock variance, and all online pickups from today are packed for morning riders."

**FUNKE** *(tapping Approve Shift Close on `/erp/accountant/reconcile`)*:
"Ikeja is balanced too. Both branches, one live system, home by nine."

---

### [4:00 – 4:15] TH Close: Connect Your Tills Today (TH)
**[VISUAL]**: IFEANYI center-frame with clean end-card overlays:
* `• /erp/admin/pos · Live Till & Online Sync`
* `• /erp/accountant/ledger & /reconcile`
* `• ofia.ng/products`

**IFEANYI (Host)**:
"Your showroom and your online store should never compete for the same inventory. Deploy Ofia POS Terminal and Enterprise ERP to sync every physical till, online order, and daily settlement in real time. Visit ofia.ng/products today and see the live walkthrough."

---

## 60-Second Short-Form Cutdown (TikTok / Instagram Reels / YouTube Shorts)
* **0:00 - 0:08 (Hook)**: "Watch what happens when a walk-in shopper and an online buyer purchase the same item at the exact same second."
* **0:08 - 0:25 (Split Screen)**: Rival manager yelling over double-sold air fryers and crumpled POS slips vs Funke's Victoria Island till syncing with an online order in real time.
* **0:25 - 0:45 (Screen Walkthrough)**: Host: "On Ofia POS, one sale updates `/erp/admin/pos`, locks inventory across Victoria Island and Ikeja, and clears straight into `/erp/accountant/ledger` and `/erp/accountant/reconcile`."
* **0:45 - 0:60 (Product CTA)**: "Stop reconciling paper slips at midnight. Unify your tills at ofia.ng/products. Link in bio."

# The Fashion & Apparel Vertical in Ofia Storefronts — Monthly Campaign Demo & Course Module 02

## 0. Course & Production Metadata

| Field | Value |
| :--- | :--- |
| **Course Title** | Ofia Storefront Product Mastery |
| **Brand / Track** | Ofia.ng (Studio Ochre & Walnut Palette: `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · `Dropa`) |
| **Visual Reference** | `Woman_recording_software_product…_ca882dcd_2K.jpg` (`2688×1512`, Grace Jude studio look) |
| **Expression Marker Key** | `[tone]`, `[pacing]`, `[on-camera]` cues inline in monologues (excluded from spoken WPM) |
| **Module Number** | Module 02 |
| **Campaign Month & Demo Focus** | Month 02 — The Fashion & Apparel Vertical in Ofia Storefronts |
| **Historical Case Study (`HIST-01`)** | Gymshark (2012–2015) — Ben Francis's Garage Launch & Black Friday 2015 £100,000 Storefront Crash (Public Historical Record: Shopify, Gymshark, 1st Formations) |
| **Prerequisites** | None (Foundational Storefront Vertical) |
| **Learning Outcomes** | 1. Showcase seasonal drops and filterable apparel catalogs with print, color, and size swatches · 2. Eliminate sizing guesswork with the Atelier Size Guide, fit notes, and Bespoke Cut anatomical measurement capture · 3. Save reusable customer measurement presets, favorite pieces, and multiple delivery addresses in the Customer Account & Order Portal · 4. Convert lookbook inspiration into bespoke tailoring consultations and express checkout orders · 5. Protect high-ticket fashion purchases with Escrow Partner Custody, real-time dispatch tracking, and buyer release/dispute controls |
| **Format & Aspect Ratio** | 16:9 Landscape Only (`1920×1080`, 30fps master / 60fps UI capture) |
| **Target Runtime & Word Count** | `22:00` (`1,320.0s`, ~3,050 spoken words at ~139 WPM) |
| **Target Project Repo** | `/Volumes/ReedBreedCC/ofia_ng` |
| **Repo Branch / Snapshot** | `dev` (`082bbe0b`) |
| **Presenter** | Grace Jude (Enterprise Growth Lead) |
| **Author & Status** | `@Ifeanyi Felix` · Ready for Production |

---

## 1. Repo Feature Inventory & Part 2 → Part 3 Traceability Matrix

### 1.1 Verified Repo Feature Inventory (`/Volumes/ReedBreedCC/ofia_ng/ofia_storefront`)

| Module / Feature | Route | Exact UI Labels & Controls | Repo Source File |
| :--- | :--- | :--- | :--- |
| **Fashion Storefront Homepage & Nav** | `/fashion` | Top nav (`Home`, `Collection Catalog`, `Bespoke Tailoring`, `Bespoke Fitting`), Sidebar (`Book Fitting Atelier`), `Featured Collection Drops`, `Schedule Bespoke Fitting` / `Explore Capsule Catalog`, category blocks (`Linen Tunics`, `Kaftans & Agbada`, `Leather Sandals & Bags`, `Custom Sizing`) | `ofia_storefront/src/app/fashion/FashionStorefrontView.tsx`, `ofia_storefront/src/components/common/StoreHeader.tsx`, `ofia_storefront/src/components/common/StickySidebarNav.tsx` |
| **Collection Catalog & Filters** | `/fashion/catalog` | Collection filter, Size filter (`All` + garment sizes), Sort dropdown, print swatches (`fashionMeta.prints`), color swatches (`fashionMeta.colors`) | `ofia_storefront/src/app/fashion/catalog/page.tsx` |
| **The Haute Couture Lookbook** | `/fashion/lookbook` | Editorial lookbook showcase linking directly to `/fashion/product/[id]` and `/fashion/custom-tailoring` (`Bespoke Tailoring`) | `ofia_storefront/src/app/fashion/lookbook/page.tsx` |
| **Garment Detail & Bespoke Cut** | `/fashion/product/[id]` | `In Stock & Ready`, print/color/size selectors, `Size Guide` (`Atelier Size Guide`), `Garment Craftsmanship & Details` (Fit & Care), `Save Piece` / `Saved to Profile`, `Bespoke Cut` 6 required dimensions (`Chest`, `Waist`, `Hips`, `Shoulder`, `Sleeve Length`, `Garment Length` + optional `Neck` & fit notes), `Save Preset to Profile`, `Saved Profile Presets`, `Enter Bespoke Measurements` → `Add to Bag` | `ofia_storefront/src/app/fashion/product/[id]/page.tsx` |
| **Bespoke Fitting & Tailoring** | `/fashion/custom-tailoring` | 4-step reservation: `1. Select Service Type` (`Bespoke Measurement & Master Tailoring Consultation`, `Express Garment Alterations & Rapid Hemming`), `2. Tailoring Specifications & Fit Preference`, `3. Date & Appointment Window`, `4. Client Contact Information` → `Confirm Fitting Reservation` | `ofia_storefront/src/app/fashion/custom-tailoring/page.tsx` |
| **Express Checkout & Escrow** | `/checkout` | `1 Customer Contact`, `2 Delivery Address`, `3 Payment Method` (Wallet Credit toggle, Standard Payment via Paystack, `Protected Payment (Escrow Partner Custody)` with Escrow Protection Fee & terms checkbox) | `ofia_storefront/src/app/checkout/page.tsx` |
| **Customer Account & Order Portal** | `/account` | `Personal & Contact Profile` (`Save Changes`), `Saved Bespoke Measurement Presets` (view/delete), `Saved Storefront Pieces`, `Saved Delivery Addresses` (`Save Address`), `Live Order History & Telemetry` (`Refresh Orders`, `Escrow Vault Protected`), `Bookings, Fittings & Appointments` | `ofia_storefront/src/app/account/page.tsx` |
| **Store Info & Policies** | `/info?vertical=fashion` | Storefront policies, `Free Exchanges`, dispatch SLA & care standards | `ofia_storefront/src/app/info/page.tsx`, `ofia_storefront/src/components/common/StoreFooter.tsx` |
| **Live Dispatch & Escrow Tracking** | `/order-tracking` | `Track Order`, `Real-Time Dispatch Timeline`, `Protected Payment · Escrow Partner Custody`, `Confirm Delivery Receipt & Authorize Release`, `Report a Problem / Open Dispute` → `Submit Dispute & Freeze Release` | `ofia_storefront/src/app/order-tracking/page.tsx` |

### 1.2 Part 2 (Industry Best Practices) → Part 3 (Product Demo) Coverage Matrix

| BP-ID | Type | Best Practice Hook | Target Module & Route | Exact UI Path / Controls | Repo Source File | Demo Shot IDs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BP-01` | `PRO` | To achieve higher conversion on seasonal drops, showcase ready-to-wear lines through filterable catalogs with visual print, color, and size swatches. | Collection Catalog (`/fashion`, `/fashion/catalog`) | `Explore Capsule Catalog` → `Collection Catalog` → Size & Collection filters + swatch cards | `ofia_storefront/src/app/fashion/catalog/page.tsx` | `SHOT-024`–`SHOT-025` |
| `BP-02` | `CON` | To avoid costly sizing returns and exchange disputes, pair every garment page with a structured size guide, fit notes, and care instructions. | Garment Product Detail (`/fashion/product/[id]`) | `Size Guide` (`Atelier Size Guide`) → `Garment Craftsmanship & Details` | `ofia_storefront/src/app/fashion/product/[id]/page.tsx` | `SHOT-027` |
| `BP-03` | `PRO` | To achieve effortless repeat orders from custom-fit clients, capture required anatomical measurements at checkout and save them as reusable profile presets. | Bespoke Cut & Presets (`/fashion/product/[id]`, `/account`) | `Bespoke Cut` → 6 dimensions → `Save Preset to Profile` → `Saved Bespoke Measurement Presets` | `ofia_storefront/src/app/fashion/product/[id]/page.tsx`, `ofia_storefront/src/app/account/page.tsx` | `SHOT-029`–`SHOT-030` |
| `BP-04` | `CON` | To avoid editorial traffic bouncing without buying, connect lookbook photography directly to live garment pages and fitting reservations. | The Haute Couture Lookbook (`/fashion/lookbook`) | `The Haute Couture Lookbook` → piece detail link / `Bespoke Tailoring` link | `ofia_storefront/src/app/fashion/lookbook/page.tsx` | `SHOT-032` |
| `BP-05` | `PRO` | To achieve higher average order value from high-ticket clients, offer online scheduling for master tailoring consultations and rapid alterations. | Bespoke Tailoring (`/fashion/custom-tailoring`) | `Bespoke Tailoring` → 4-step form → `Confirm Fitting Reservation` | `ofia_storefront/src/app/fashion/custom-tailoring/page.tsx` | `SHOT-033` |
| `BP-06` | `CON` | To avoid checkout abandonment during peak drops, streamline express checkout with saved delivery addresses, wallet credits, and instant online payment. | Express Checkout (`/checkout`, `/account`) | `Express Checkout` → `Saved Delivery Addresses` + Wallet Credit + Paystack | `ofia_storefront/src/app/checkout/page.tsx` | `SHOT-035` |
| `BP-07` | `PRO` | To achieve immediate buyer confidence with first-time luxury shoppers, enable protected escrow custody alongside standard payment. | Protected Payment (`/checkout`) | `3 Payment Method` → `Protected Payment (Escrow Partner Custody)` → Accept terms | `ofia_storefront/src/app/checkout/page.tsx` | `SHOT-036` |
| `BP-08` | `CON` | To avoid delivery disputes and endless status messages, provide live dispatch tracking with built-in delivery confirmation and escrow dispute controls. | Order Tracking (`/order-tracking`) | `Track Order` → `Real-Time Dispatch Timeline` → `Confirm Delivery Receipt & Authorize Release` / `Submit Dispute & Freeze Release` | `ofia_storefront/src/app/order-tracking/page.tsx` | `SHOT-043`–`SHOT-044` |
| `BP-09` | `PRO` | To achieve higher repeat purchase frequency across collections, let shoppers bookmark favorite pieces and manage multiple delivery addresses in one account portal. | Customer Account Portal (`/account`, `/fashion/product/[id]`) | `Save Piece` → `Saved Storefront Pieces` & `Saved Delivery Addresses` (`Save Address`) | `ofia_storefront/src/app/account/page.tsx` | `SHOT-038`–`SHOT-040` |
| `BP-10` | `CON` | To avoid pre-purchase hesitation on premium garments, publish transparent exchange policies, dispatch timelines, and fitting records in one accessible storefront hub. | Store Policies & Account (`/info?vertical=fashion`, `/account`) | `Store Information & Policies` (`Free Exchanges`) → `Bookings, Fittings & Appointments` | `ofia_storefront/src/app/info/page.tsx`, `ofia_storefront/src/app/account/page.tsx` | `SHOT-041` |

---

## 2. Shot-by-Shot 16:9 Landscape AV Production Script

### Part 1: Case Study — Real Historical Underdog Narration (`Gymshark, 2012–2015`)
#### `SHOT-001` | `[A-HEAD]` | `00:00–00:10` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[warm, conversational] In 2012, nineteen-year-old university student and pizza delivery driver Ben Francis [slight lean-in] started sewing and screen-printing fitted gym apparel inside his mother's garage in the United Kingdom."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU, eye-line to lens, studio backdrop (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Lower-third (`00:01–00:05`, `#482B17` Deep Espresso bar with `#F5A804` Warm Amber accent & `#FAF6F0` text): `Grace Jude — Enterprise Growth Lead` inside Title-Safe |
| **On-Screen Text** | `Historical Case Study: Gymshark (2012)` |
| **Audio / SFX** | Clean VO (`-14 LUFS`), crisp upbeat pulse bed (`-24 dB`) |
| **Green-Screen Slot** | `GS-FULL-001` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) · `Z-2` Matte, `Z-3` Lower-Third |

#### `SHOT-002` | `[C-IMG]` | `00:10–00:34` (`24.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[intrigued] Francis began by dropshipping fitness supplements after long university shifts, then taught himself to operate a sewing machine and screen printer. [beat] Working late nights in that cramped UK garage, he cut and stitched tapered bodybuilding tops that legacy sportswear brands were ignoring—turning a tiny side project with almost zero capital into the fast-growing challenger label Gymshark. Every early parcel was packed by hand between classes while he listened closely to gym-goers asking for better cuts."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Archival photograph of Gymshark founder Ben Francis in his early UK garage workshop; right card displays `2012 · UK Garage Workshop · Self-Taught Sewing & Screen Printing` |
| **On-Screen Text** | `2012 · From Garage Workshop to Challenger Brand` |
| **Audio / SFX** | Subtle sewing-machine texture (`-28 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-001` · `#00B140` (`X:120, Y:150, W:1024, H:576`) · `Z-1` Card Chrome, `Z-3` Historical Date Tag |

#### `SHOT-003` | `[B-MGFX]` | `00:34–01:02` (`28.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[encouraging] By partnering early with fitness creators and athletes on social media, Gymshark's seasonal apparel drops caught fire across the United Kingdom and Europe. [pause 0.5s] To keep pace with surging viral demand, the young company poured hundreds of thousands of dollars into building, customizing, and maintaining a heavy custom Magento storefront that looked impressive on quiet weekdays."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 animated traffic-spike diagram (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `00:34`: Creator traffic arrows converge on custom storefront; `00:48`: Investment meter climbs (`Custom Magento Build`) |
| **On-Screen Text** | `Viral Social Drops → Custom Storefront Build` |
| **Audio / SFX** | Rising synth swell (`00:36–01:00`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-004` | `[C-IMG]` | `01:02–01:30` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[warm, conversational] On the surface, the brand looked unstoppable heading into November 2015. [beat] Thousands of eager fitness shoppers waited up late for Black Friday discounts, refreshing their browsers at midnight with payment cards in hand—ready to buy out entire seasonal collections and limited colorways within minutes of the drop going live. Social engagement was sky-high, and every metric pointed toward a record-breaking weekend for the young team."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Editorial photograph of Gymshark apparel drop operations; right card displays `Nov 2015 · Peak Black Friday Demand` |
| **On-Screen Text** | `Black Friday 2015 · Peak Shopper Demand` |
| **Audio / SFX** | Anticipation pulse (`-24 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-002` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-005` | `[B-MGFX]` | `01:30–01:58` (`28.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[sober, measured] Then the servers buckled under peak traffic. [slow down] On the single biggest shopping day of the year, Gymshark's custom website crashed completely offline for roughly eight straight hours while thousands of buyers stared at error screens. That outage directly cost the business an estimated one hundred thousand pounds in lost sales, frustrated loyal supporters, and damaged hard-won customer trust. [beat] Worse still, Ben Francis had to apologize publicly to buyers who stayed awake only to watch checkout fail."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 animated outage impact card (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `01:30`: Server load spikes red; `01:42`: `8 Hours Offline`; `01:50`: `-£100,000 Lost Sales` |
| **On-Screen Text** | `Black Friday 2015 · 8 Hours Offline · £100,000 Lost` |
| **Audio / SFX** | Low alert tone (`01:36`), drop tone (`01:48`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-006` | `[A-HEAD]` | `01:58–02:08` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] That Black Friday disaster taught Francis a permanent lesson: [emphatic] social hype means nothing if your storefront cannot handle checkout under pressure."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean studio cut; no lower-third |
| **On-Screen Text** | `2015 Lesson · Storefront Infrastructure Matters` |
| **Audio / SFX** | VO (`-14 LUFS`), low pulse (`-24 dB`) |
| **Green-Screen Slot** | `GS-FULL-002` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-007` | `[C-IMG]` | `02:08–02:34` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[confident] Rather than patching a fragile custom build, Gymshark replatformed onto resilient cloud storefront infrastructure—Shopify Plus—specifically engineered to absorb massive flash-sale spikes without manual server intervention. [reassuring] They paired that technical stability with clear size guides, effortless mobile checkout, reliable stock indicators, and transparent order tracking for every global shipment. Shoppers could finally browse drops on mobile, check sizing without guessing, and complete payment in seconds."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Editorial photograph of Gymshark global fulfillment and studio operations; right card displays `Replatformed · Flash-Sale Ready` |
| **On-Screen Text** | `Resilient Storefront Architecture Built for Scale` |
| **Audio / SFX** | Uplifting chord (`-24 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-003` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-008` | `[B-MGFX]` | `02:34–03:00` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[encouraging] With a storefront engineered for high-concurrency drops, Gymshark scaled into a global multi-channel powerhouse, eventually surpassing a one-billion-pound valuation and flagship retail presence. [beat] What separated the garage startup that survived from hundreds of promising labels that stalled was dependable digital retail execution behind every viral collection. Hype brings shoppers through the door once, but reliable storefront infrastructure turns them into lifelong repeat buyers."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 growth recovery chart (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `02:34`: `2015 Crash (-£100k)` pivots to `Cloud Replatform`; `02:48`: Scale curve climbs past `£1B+ Valuation` |
| **On-Screen Text** | `From Garage Drops to £1B+ Global Scale` |
| **Audio / SFX** | Ascending chime (`02:48`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-009` | `[C-IMG]` | `03:00–03:24` (`24.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[warm, conversational] Independent fashion labels and bespoke ateliers face those same storefront bottlenecks every single week. [beat] Shoppers ask for prices in direct messages, hesitate over unfamiliar sizing charts, abandon clunky checkout forms on mobile, or worry about paying upfront for custom-tailored garments without formal delivery protection or clear return policies. Every unanswered message or slow checkout step quietly hands ready-to-buy customers to a competitor."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Real-world fashion boutique showroom and tailoring rack; right card displays `Common Atelier Bottlenecks` |
| **On-Screen Text** | `Why Fashion Brands Lose Drop Momentum` |
| **Audio / SFX** | Ambient boutique texture (`-26 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-004` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-010` | `[B-MGFX]` | `03:24–04:00` (`36.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[sober, measured] When a brand relies on scattered chat threads instead of a purpose-built fashion storefront, four leaks compound fast. [beat] Ready-to-wear sizes sell out unannounced while staff reply manually. Custom measurements get lost inside voice notes. Editorial lookbooks generate likes without purchases. [emphatic] And first-time buyers walk away quietly because they cannot verify delivery protection before paying."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 four-leak breakdown (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | Four cards (`Unannounced Stockouts`, `Lost Measurements`, `Unshoppable Lookbooks`, `Trust Hesitation`) highlight sequentially |
| **On-Screen Text** | `Four Storefront Leaks That Stall Fashion Brands` |
| **Audio / SFX** | Four subtle alert pings (`03:32`, `03:39`, `03:46`, `03:53`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-011` | `[A-HEAD]` | `04:00–04:10` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] Gymshark didn't lack demand—their early storefront couldn't carry their growth. [warm smile] Let's walk through some essential industry best practices for Fashion Brands and Atelier Founders today: the habits that convert browsers into loyal buyers, and the safeguards that protect trust on every drop."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU, slight lean-in (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut from `[B-MGFX]` into studio narrator; lower-third banner: `Industry Best Practices: Fashion & Apparel` |
| **On-Screen Text** | `Industry Best Practices: Fashion & Apparel` |
| **Audio / SFX** | Music bed shifts to confident rhythmic pulse (`-22 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-003` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) · `Z-2` Matte, `Z-3` Title Banner |

---

### Part 2: Industry Best Practices — Fashion Brands & Atelier Founders
#### `SHOT-012` | `[B-MGFX]` | `04:10–04:36` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve higher conversion on seasonal capsule drops, showcase ready-to-wear lines through filterable digital catalogs with live visual print, color, and size swatches. [beat] Letting shoppers filter immediately by their exact size, collection, and fabric eliminates endless direct-message price inquiries and captures impulse buyers while launch excitement is highest."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-01 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Swatch pills (`Print`, `Color`, `Size`) snap into a filterable garment grid (`04:10–04:36`) |
| **On-Screen Text** | `PRO · Filterable Swatches & Seasonal Drops` |
| **Audio / SFX** | Crisp UI slide (`04:10`), chime (`04:24`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-013` | `[B-MGFX]` | `04:36–05:02` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid costly sizing returns and time-consuming exchange disputes after delivery, pair every garment page with a structured size guide, fit notes, and clear fabric care instructions. [reassuring] Detailed chest, waist, shoulder, and drape specifications give first-time buyers immediate confidence before they tap add to bag."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-02 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Size table + Fit & Care badge lock onto garment card (`04:49`) |
| **On-Screen Text** | `CON · Stop Returns → Size Guide & Fit Notes` |
| **Audio / SFX** | Stamp SFX (`04:49`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-014` | `[A-HEAD]` | `05:02–05:11` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] Ready-to-wear conversion starts with clarity. [emphatic] Bespoke retention starts with remembering every client's exact anatomical fit."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU narrator punch (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut audio into `SHOT-015` at `05:10.5` |
| **On-Screen Text** | None |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-004` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-015` | `[B-MGFX]` | `05:11–05:37` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve effortless repeat orders from loyal custom-fit clients, capture all required anatomical measurements right at checkout and save them as reusable profile presets. [reassuring] Returning clients can then reorder new kaftans, tunics, or tailored suits in one click without pulling out a measuring tape or messaging a tailor again."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-03 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Six measurement pills (`Chest`, `Waist`, `Hips`, `Shoulder`, `Sleeve`, `Length`) save into `Preset: My Senator Fit` (`05:24`) |
| **On-Screen Text** | `PRO · Saved Bespoke Measurement Presets` |
| **Audio / SFX** | Save chime (`05:24`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-016` | `[B-MGFX]` | `05:37–06:03` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid editorial social traffic bouncing without buying, connect every seasonal lookbook photograph directly to live garment detail pages and online fitting reservations. [beat] Turning campaign visuals into shoppable entry points captures high-intent buyers on mobile while style inspiration and drop excitement are at their peak."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-04 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Editorial lookbook frame links directly to `Product Detail` and `Bespoke Tailoring` buttons (`05:50`) |
| **On-Screen Text** | `CON · Shoppable Lookbooks → Zero Dead Ends` |
| **Audio / SFX** | Click SFX (`05:50`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-017` | `[C-IMG]` | `06:03–06:30` (`27.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[warm, conversational] To achieve higher average order value from discerning high-ticket clients, offer convenient online scheduling for master tailoring consultations and rapid garment alterations. [encouraging] Letting busy VIP shoppers book an atelier or valet fitting online converts casual lookbook browsers into profitable, long-term bespoke commissions."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Authentic fashion atelier fitting session with tailor and fabric swatches; right card displays `BP-05 [PRO]: Online Fitting Reservations` |
| **On-Screen Text** | `PRO · Online Bespoke Fitting & Alterations` |
| **Audio / SFX** | VO (`-14 LUFS`), ambient bed (`-24 dB`) |
| **Green-Screen Slot** | `GS-INSET-005` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-018` | `[B-MGFX]` | `06:30–06:56` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid painful checkout abandonment during peak capsule drops, streamline express checkout with saved delivery addresses, instant wallet credits, and fast online payment. [beat] Removing repetitive address typing on mobile keeps high-demand seasonal releases moving cleanly from shopping bag to confirmed order without drop-off."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-06 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Three-step express flow: `Saved Address → Wallet Credit → Paystack Instant Pay` (`06:43`) |
| **On-Screen Text** | `CON · Express Checkout Stops Drop-Off` |
| **Audio / SFX** | Payment chime (`06:43`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-019` | `[B-MGFX]` | `06:56–07:22` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve immediate buyer confidence with hesitant first-time luxury shoppers, enable protected escrow custody right alongside standard online payment options. [reassuring] Holding funds safely with an approved escrow partner until delivery verification removes the fear of paying upfront for high-value, custom-tailored garments."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-07 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Shield icon wraps `Protected Payment (Escrow Partner Custody)` until buyer delivery confirmation (`07:09`) |
| **On-Screen Text** | `PRO · Protected Escrow Buyer Confidence` |
| **Audio / SFX** | Shield chime (`07:09`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-020` | `[C-IMG]` | `07:22–07:49` (`27.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] To avoid stressful delivery disputes and endless support status messages, provide live dispatch tracking with built-in delivery confirmation and escrow dispute controls. [reassuring] Transparent courier milestones keep both the atelier and the shopper aligned from workshop dispatch all the way to doorstep handover."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Fashion brand packaging and courier dispatch handoff; right card displays `BP-08 [CON]: Live Dispatch + Escrow Controls` |
| **On-Screen Text** | `CON · Live Tracking & Escrow Dispute Controls` |
| **Audio / SFX** | Dispatch chime (`07:35`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-006` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-021` | `[B-MGFX]` | `07:49–08:15` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve higher repeat purchase frequency across seasonal collections, let shoppers bookmark favorite pieces and manage multiple delivery addresses in one clean account portal. [encouraging] Saving wishlist items alongside home, office, or gift addresses turns occasional holiday buyers into loyal, year-round repeat customers."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-09 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Account portal card highlights `Saved Storefront Pieces` + `Saved Delivery Addresses` (`08:02`) |
| **On-Screen Text** | `PRO · Saved Pieces & Multi-Address Portal` |
| **Audio / SFX** | Bookmark chime (`08:02`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-022` | `[B-MGFX]` | `08:15–08:40` (`25.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid pre-purchase hesitation on premium ready-to-wear and bespoke garments, publish transparent exchange policies, dispatch timelines, and fitting records in one accessible storefront hub. [reassuring] Giving shoppers clear visibility into free exchanges and confirmed appointment dates builds lasting brand credibility before checkout."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-10 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Store Policy & Account hub displays `Free Exchanges` badge + `Bookings, Fittings & Appointments` (`08:27`) |
| **On-Screen Text** | `CON · Transparent Policies & Booking Hub` |
| **Audio / SFX** | Verify chime (`08:27`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-023` | `[A-HEAD]` | `08:40–08:50` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[encouraging] Now let's open the Fashion Storefront in Ofia and walk click by click through every single shopper journey and atelier workflow from discovery to delivery."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU bridge (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | J-cut audio into `SHOT-024` at `08:49.5` |
| **On-Screen Text** | `Live Walkthrough: Ofia Fashion Storefront` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-005` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

---

### Part 3: Product Demos — Repo-Grounded Walkthrough (`/Volumes/ReedBreedCC/ofia_ng`)
#### `SHOT-024` | `[D-SCR]` | `08:50–09:16` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] On the Fashion Storefront homepage, shoppers immediately see Featured Collection Drops alongside clear top navigation for Home, Collection Catalog, and Bespoke Tailoring. [beat] Category blocks highlight Linen Tunics, Kaftans and Agbada, Leather Sandals and Bags, and Custom Sizing—with prominent quick links to Schedule Bespoke Fitting or Explore Capsule Catalog so first-time visitors never feel lost."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/fashion`: Sweep top nav (`08:54`) → Scroll `Featured Collection Drops` & category blocks (`09:04`) → `135%` zoom on `Explore Capsule Catalog` (`09:12`) |
| **On-Screen Text** | `BP-01 · Fashion Storefront Homepage` |
| **Audio / SFX** | Cursor hover/click (`09:12`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-007` · `#00B140` (`X:160, Y:110, W:1600, H:900`) · `Z-1` Browser Chrome, `Z-3` Zoom Callout |

#### `SHOT-025` | `[D-SCR]` | `09:16–09:44` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Click Explore Capsule Catalog to enter the Collection Catalog directly from the hero banner. [clear, guiding] Shoppers filter ready-to-wear releases by collection, garment size, and sort order without waiting hours for a sales representative to reply in direct messages. Each garment card displays live print swatches, color options, transparent Naira pricing, and available sizes right on the grid. That means mobile visitors move from browsing to selecting their exact piece in seconds."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/fashion/catalog`: Filter by Size (`09:22`) → Filter by Collection (`09:30`) → `145%` zoom on print & color swatches (`09:38`) |
| **On-Screen Text** | `BP-01 · Collection Catalog & Swatches` |
| **Audio / SFX** | Clicks (`09:22`, `09:30`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-008` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-026` | `[B-MGFX]` | `09:44–09:54` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Now let's open a garment detail page [beat] to see how Ofia eliminates sizing guesswork and captures exact custom tailoring measurements."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`BP-02 & BP-03`) |
| **Visual / Motion Spec** | `Garment Detail → Atelier Size Guide → Bespoke Cut Presets` |
| **On-Screen Text** | `Garment Detail & Bespoke Cut` |
| **Audio / SFX** | Soft whoosh (`09:44`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-027` | `[D-SCR]` | `09:54–10:20` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] On any garment page, shoppers see In Stock and Ready status immediately, select their preferred print and color swatch, and open the Atelier Size Guide for exact dimension tables. [reassuring] Below that, Garment Craftsmanship and Details presents fit, fabric, and care instructions clearly, while Save Piece bookmarks the garment directly to their personal account for later checkout. Giving buyers every measurement and care detail upfront cuts pre-sale support questions dramatically."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/fashion/product/[id]`: Click `Size Guide` (`10:01`, `145%` zoom) → Scroll to `Garment Craftsmanship & Details` (`10:10`) → Click `Save Piece` (`10:16`) |
| **On-Screen Text** | `BP-02 & BP-09 · Size Guide & Save Piece` |
| **Audio / SFX** | Clicks (`10:01`, `10:16`), bookmark chime (`10:17`) |
| **Green-Screen Slot** | `GS-INSET-009` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-028` | `[B-MGFX]` | `10:20–10:30` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[reassuring] And when a shopper wants a custom tailored fit instead of standard ready-to-wear sizing, [confident] Bespoke Cut handles every anatomical dimension cleanly."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`Bespoke Cut 6-Field Capture`) |
| **Visual / Motion Spec** | Six measurement badges (`Chest`, `Waist`, `Hips`, `Shoulder`, `Sleeve`, `Length`) animate into a preset card |
| **On-Screen Text** | `Bespoke Cut · 6 Required Dimensions` |
| **Audio / SFX** | Clean whoosh (`10:20`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-029` | `[D-SCR]` | `10:30–10:58` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Select Bespoke Cut to open the anatomical measurement form right on the product page. [clear, guiding] Shoppers enter six required dimensions—Chest, Waist, Hips, Shoulder, Sleeve Length, and Garment Length—plus optional neck and fit notes for the master tailor. Name the preset, click Save Preset to Profile, and tap Add to Bag once every required field is complete and validated."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/fashion/product/[id]`: Select `Bespoke Cut` (`10:34`) → Fill 6 measurements (`10:42`) → `Save Preset to Profile` (`10:50`, `145%` zoom) → `Add to Bag` (`10:55`) |
| **On-Screen Text** | `BP-03 · Bespoke Cut & Save Preset` |
| **Audio / SFX** | Clicks (`10:34`, `10:50`, `10:55`), bag chime (`10:56`) |
| **Green-Screen Slot** | `GS-INSET-010` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-030` | `[D-SCR]` | `10:58–11:24` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] When that same client returns for another garment weeks or months later, their Saved Profile Presets bar sits right inside the Bespoke Cut form. [confident] One click on My Senator Fit populates all six anatomical measurements and fit notes instantly—turning custom tailoring from a slow, error-prone back-and-forth into a smooth ten-second repeat checkout."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/fashion/product/[id]`: `150%` zoom on `Saved Profile Presets` (`11:04`) → Click `My Senator Fit` pill (`11:10`) → Fields auto-fill (`11:16`) |
| **On-Screen Text** | `BP-03 · One-Click Saved Preset Reload` |
| **Audio / SFX** | Click (`11:10`), auto-fill chime (`11:12`) |
| **Green-Screen Slot** | `GS-INSET-011` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-031` | `[A-HEAD]` | `11:24–11:33` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[encouraging] Next, let's see how seasonal lookbook inspiration [beat] turns directly into online atelier fitting reservations and fast express checkout."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut into `SHOT-032` at `11:32.5` |
| **On-Screen Text** | `Editorial to Atelier Booking` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-006` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-032` | `[D-SCR]` | `11:33–12:01` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Open The Haute Couture Lookbook directly from the sticky sidebar navigation. [beat] Every seasonal editorial frame—such as Harmattan Silk Nocturne Ensemble or The Lagos Riviera Linen Silhouette—links straight to the exact garment detail page or into Bespoke Tailoring, ensuring high-intent campaign traffic from Instagram or TikTok converts into real orders instead of hitting a dead end."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/fashion/lookbook`: Scroll editorial looks (`11:38–11:48`) → `145%` zoom on direct product & `Bespoke Tailoring` links (`11:54`) |
| **On-Screen Text** | `BP-04 · The Haute Couture Lookbook` |
| **Audio / SFX** | Click (`11:54`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-012` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-033` | `[D-SCR]` | `12:01–12:27` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] On Bespoke Tailoring, clients follow a clean four-step booking flow from initial selection to confirmed appointment. [clear, guiding] They choose Bespoke Measurement and Master Tailoring Consultation or Express Garment Alterations and Rapid Hemming, add fabric and lapel notes, select an appointment window, enter their contact details, and click Confirm Fitting Reservation."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/fashion/custom-tailoring`: Step 1 service (`12:06`) → Step 2 fit specs (`12:12`) → Step 3 date (`12:17`) → `Confirm Fitting Reservation` (`12:23`, `145%` zoom) |
| **On-Screen Text** | `BP-05 · 4-Step Fitting Reservation` |
| **Audio / SFX** | Clicks (`12:06`, `12:23`), booking chime (`12:25`) |
| **Green-Screen Slot** | `GS-INSET-013` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-034` | `[B-MGFX]` | `12:27–12:37` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Now let's move into Express Checkout, [beat] where shoppers choose effortlessly between instant standard payment and protected escrow custody."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`BP-06 & BP-07 · Checkout & Escrow`) |
| **Visual / Motion Spec** | `Express Checkout → Wallet Credit + Paystack OR Protected Payment (Escrow)` |
| **On-Screen Text** | `Next: Express Checkout & Protected Escrow` |
| **Audio / SFX** | Clean whoosh (`12:27`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-035` | `[D-SCR]` | `12:37–13:05` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] In Express Checkout, Customer Contact and Delivery Address auto-populate cleanly for signed-in shoppers so nothing gets retyped on mobile. [brisk, instructional] Under Payment Method, shoppers can toggle Wallet Credit to apply available store balance, review the live Order Summary on the right, and complete standard online payment through Paystack in just a few verified clicks. Fast, friction-free payment keeps drop conversion high even during peak launch traffic."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/checkout`: Step 1 & 2 pre-filled (`12:42`) → Toggle `Wallet Credit` (`12:51`, `140%` zoom) → Highlight `Order Summary` & Paystack checkout button (`13:00`) |
| **On-Screen Text** | `BP-06 · Express Checkout & Wallet Credit` |
| **Audio / SFX** | Toggle click (`12:51`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-014` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-036` | `[D-SCR]` | `13:05–13:31` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] For high-ticket bespoke orders or first-time buyers, shoppers select Protected Payment under Escrow Partner Custody right below standard checkout. [clear, guiding] Ofia displays the exact Escrow Protection Fee transparently before payment, asks the buyer to accept the escrow protection terms, and secures funds with an approved escrow partner until verified delivery is confirmed. Both the atelier and the customer gain complete peace of mind before cutting a single yard of fabric."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/checkout`: Select `Protected Payment (Escrow Partner Custody)` (`13:11`) → `145%` zoom on `Escrow Protection Fee` & terms checkbox (`13:22`) |
| **On-Screen Text** | `BP-07 · Protected Payment (Escrow Custody)` |
| **Audio / SFX** | Click (`13:11`), shield chime (`13:25`) |
| **Green-Screen Slot** | `GS-INSET-015` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-037` | `[B-MGFX]` | `13:31–13:41` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Once an order is placed, every measurement preset, saved piece, fitting appointment, [beat] and live tracking update lives inside one portal."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`Customer Account & Tracking`) |
| **Visual / Motion Spec** | `Customer Account Portal` + `Store Policies` + `Live Dispatch Tracking` |
| **On-Screen Text** | `Next: Customer Portal & Live Tracking` |
| **Audio / SFX** | Soft whoosh (`13:31`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-038` | `[D-SCR]` | `13:41–14:11` (`30.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Open the Customer Account and Order Portal to manage every saved preference in one central hub. [beat] At the top, shoppers update their Personal and Contact Profile with Save Changes, review or delete Saved Bespoke Measurement Presets, and revisit Saved Storefront Pieces—clicking any bookmarked garment to jump straight back to its product page and shopping bag."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/account`: `Save Changes` (`13:46`) → `140%` zoom on `Saved Bespoke Measurement Presets` (`13:55`) → `Saved Storefront Pieces` (`14:04`) |
| **On-Screen Text** | `BP-03 & BP-09 · Customer Account Portal` |
| **Audio / SFX** | Clicks (`13:46`, `13:55`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-016` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-039` | `[A-HEAD]` | `14:11–14:20` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] Below saved presets and favorite pieces, [clear, guiding] the same account portal tracks every saved delivery address, past order, and atelier fitting."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut into `SHOT-040` at `14:19.5` |
| **On-Screen Text** | `Addresses, Orders & Fitting History` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-007` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-040` | `[D-SCR]` | `14:20–14:50` (`30.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Scroll down to Saved Delivery Addresses to add home, office, or destination addresses with Save Address for faster future orders. [beat] Below that, Live Order History and Telemetry lists every purchase—highlighting Escrow Vault Protected badges and a Refresh Orders button—followed by Bookings, Fittings and Appointments for upcoming atelier visits and styling consultations. Every touchpoint stays organized in one clean dashboard for returning clients."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/account`: `Save Address` (`14:26`) → `Live Order History & Telemetry` & `Escrow Vault Protected` (`14:37`, `145%` zoom) → `Bookings, Fittings & Appointments` (`14:46`) |
| **On-Screen Text** | `BP-09 & BP-10 · Addresses, Orders & Bookings` |
| **Audio / SFX** | Clicks (`14:26`, `14:37`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-017` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-041` | `[D-SCR]` | `14:50–15:18` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] Shoppers can also open Store Information and Policies from the storefront footer at any time during their browsing session. [beat] Presenting Free Exchanges, courier delivery timelines, and garment care standards clearly alongside atelier contact details answers common pre-purchase questions before hesitant buyers ever reach out to support or abandon their shopping cart."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/info?vertical=fashion`: Click `Store Information & Policies` in footer (`14:54`) → `140%` zoom on `Free Exchanges` & dispatch policy (`15:08`) |
| **On-Screen Text** | `BP-10 · Store Information & Policies` |
| **Audio / SFX** | Click (`14:54`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-018` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-042` | `[B-MGFX]` | `15:18–15:28` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] Finally, let's inspect Live Dispatch Tracking—[beat] where buyers verify delivery in person and authorize or freeze escrow payouts."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`Live Dispatch & Escrow Release`) |
| **Visual / Motion Spec** | `Track Order → Real-Time Dispatch Timeline → Authorize Release OR Freeze Dispute` |
| **On-Screen Text** | `Live Dispatch & Escrow Controls` |
| **Audio / SFX** | Soft whoosh (`15:18`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-043` | `[D-SCR]` | `15:28–15:54` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] On Live Dispatch Tracking, entering an order reference—such as OFIA-2026-9021—and clicking Track Order opens the Real-Time Dispatch Timeline immediately. [reassuring] For escrow orders, funds remain safeguarded by the escrow partner until the shopper inspects the delivered garment in person, confirms the fit, and clicks Confirm Delivery Receipt and Authorize Release."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/order-tracking`: `Track Order` (`15:33`) → `Real-Time Dispatch Timeline` (`15:40`) → `145%` zoom on `Confirm Delivery Receipt & Authorize Release` (`15:49`) |
| **On-Screen Text** | `BP-08 · Live Dispatch & Escrow Release` |
| **Audio / SFX** | Clicks (`15:33`, `15:49`), release chime (`15:51`) |
| **Green-Screen Slot** | `GS-INSET-019` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-044` | `[D-SCR]` | `15:54–16:22` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] And if an item arrives damaged or does not match specifications, clicking Report a Problem opens the Protected Payment Dispute form right on the tracking page. [clear, guiding] The shopper selects the mismatch reason, enters a clear description with order context and supporting photos, and clicks Submit Dispute and Freeze Release—pausing merchant settlement immediately until resolved."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/order-tracking`: Click `Report a Problem / Open Dispute` (`16:00`) → Select reason & describe issue (`16:09`) → `145%` zoom on `Submit Dispute & Freeze Release` (`16:17`) |
| **On-Screen Text** | `BP-08 · Submit Dispute & Freeze Release` |
| **Audio / SFX** | Clicks (`16:00`, `16:17`), lock chime (`16:19`) |
| **Green-Screen Slot** | `GS-INSET-020` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-045` | `[B-MGFX]` | `16:22–16:50` (`28.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] Every step of the fashion journey works together cleanly in one storefront: [beat] filterable drops drive discovery, size guides and Bespoke Cut prevent costly returns, lookbooks feed online fittings, and express checkout plus escrow tracking protect buyer trust from first click to verified delivery."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 Closed-Loop Fashion Diagram (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | Circular 6-node loop lights up clockwise (`Catalog → Size/Bespoke → Lookbook/Fittings → Checkout/Escrow → Account → Dispatch Tracking`) |
| **On-Screen Text** | `One Connected Storefront Loop for Fashion Brands` |
| **Audio / SFX** | Ascending resolve chime (`16:24–16:46`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

---

### Part 4: Tutorials — User "How-to" FAQ Narration
#### `SHOT-046` | `[B-MGFX]` | `16:50–16:57` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Once shoppers and atelier teams use the storefront daily, ten practical questions come up. [curious] First: How do I order a garment tailored to my exact body measurements?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 01`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q1` badge |
| **On-Screen Text** | `Q1: How do I order with Bespoke Cut measurements?` |
| **Audio / SFX** | Soft pop SFX (`16:51`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-047` | `[D-SCR]` | `16:57–17:19` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] On any garment page, choose Bespoke Cut instead of a standard ready-to-wear size. [brisk, instructional] Enter all six required measurements—Chest, Waist, Hips, Shoulder, Sleeve Length, and Garment Length—plus optional collar or fit notes, and the Add to Bag button unlocks immediately so your atelier receives exact anatomical dimensions alongside the customer's order."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/fashion/product/[id]`: Click `Bespoke Cut` (`17:00`, `145%` zoom) → Fill 6 fields → `Add to Bag` activates (`17:14`) |
| **On-Screen Text** | `FAQ 01 · Bespoke Cut Measurements` |
| **Audio / SFX** | Clicks (`17:00`, `17:14`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-021` · `#00B140` (`X:696, Y:162, W:1152, H:648`) · `Z-3` Left Steps |

#### `SHOT-048` | `[B-MGFX]` | `17:19–17:26` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Second: How do returning clients avoid retyping those six measurements on their next order?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 02`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q2` badge |
| **On-Screen Text** | `Q2: How do I save and reuse measurement presets?` |
| **Audio / SFX** | Soft pop SFX (`17:19`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-049` | `[D-SCR]` | `17:26–17:48` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] Name your fit—such as My Senator Fit—and click Save Preset to Profile right inside the Bespoke Cut form before adding to bag. [clear, guiding] Next time you shop, click that saved preset pill under Saved Profile Presets to auto-fill all six measurement fields instantly, or delete outdated presets inside your Customer Account portal."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/fashion/product/[id]` & `/account`: Type `My Senator Fit` → `Save Preset to Profile` (`17:32`, `145%` zoom) → Show `Saved Profile Presets` pill (`17:41`) |
| **On-Screen Text** | `FAQ 02 · Save Preset to Profile` |
| **Audio / SFX** | Save chime (`17:32`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-022` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-050` | `[B-MGFX]` | `17:48–17:55` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Third: How does a client book an in-person atelier fitting or quick garment alteration?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 03`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q3` badge |
| **On-Screen Text** | `Q3: How do I book a fitting or alteration online?` |
| **Audio / SFX** | Soft pop SFX (`17:48`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-051` | `[D-SCR]` | `17:55–18:17` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Click Bespoke Tailoring in the top navigation bar, or Book Fitting Atelier in the sticky sidebar. [brisk, instructional] Choose either Bespoke Measurement and Master Tailoring Consultation or Express Garment Alterations, select your preferred date and time window, add your styling and contact notes, and click Confirm Fitting Reservation to lock your atelier slot."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/fashion/custom-tailoring`: Click `Bespoke Tailoring` (`17:58`) → Pick service & date (`18:06`) → `Confirm Fitting Reservation` (`18:13`, `140%` zoom) |
| **On-Screen Text** | `FAQ 03 · Confirm Fitting Reservation` |
| **Audio / SFX** | Clicks (`17:58`, `18:13`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-023` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-052` | `[B-MGFX]` | `18:17–18:24` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Fourth: How do buyers combine store wallet credit with protected escrow payment at checkout?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 04`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q4` badge |
| **On-Screen Text** | `Q4: How do I combine Wallet Credit with Escrow Custody?` |
| **Audio / SFX** | Soft pop SFX (`18:17`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-053` | `[D-SCR]` | `18:24–18:46` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Under Payment Method at Express Checkout, toggle Wallet Credit first to apply your available store balance automatically against the order subtotal. [reassuring] Then select Protected Payment under Escrow Partner Custody, review the calculated protection fee, and tick the escrow terms checkbox before completing your protected order with total confidence."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/checkout`: Toggle `Wallet Credit` (`18:28`) → Select `Protected Payment (Escrow Partner Custody)` (`18:35`) → Tick escrow terms (`18:42`, `145%` zoom) |
| **On-Screen Text** | `FAQ 04 · Wallet Credit + Escrow Custody` |
| **Audio / SFX** | Clicks (`18:28`, `18:35`, `18:42`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-024` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-054` | `[B-MGFX]` | `18:46–18:53` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Fifth: How does a buyer authorize escrow payout once their garment arrives in perfect condition?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 05`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q5` badge |
| **On-Screen Text** | `Q5: How do I authorize escrow release on delivery?` |
| **Audio / SFX** | Soft pop SFX (`18:46`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-055` | `[D-SCR]` | `18:53–19:15` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Open Live Dispatch Tracking and search your order reference number. [reassuring] Verify that the Real-Time Dispatch Timeline shows delivery complete, then inspect your garment carefully for fit and finish before clicking Confirm Delivery Receipt and Authorize Release—Ofia immediately instructs the escrow partner to settle the merchant."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/order-tracking`: `Track Order` (`18:57`) → `150%` zoom on `Confirm Delivery Receipt & Authorize Release` (`19:07`) |
| **On-Screen Text** | `FAQ 05 · Authorize Escrow Release` |
| **Audio / SFX** | Click (`19:07`), release chime (`19:11`) |
| **Green-Screen Slot** | `GS-INSET-025` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-056` | `[B-MGFX]` | `19:15–19:22` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Sixth: What if a delivered garment is damaged or mis-sized and I need to pause escrow payout?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 06`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q6` badge |
| **On-Screen Text** | `Q6: How do I freeze escrow payout in a dispute?` |
| **Audio / SFX** | Soft pop SFX (`19:15`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-057` | `[D-SCR]` | `19:22–19:44` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] Right beside the release button on Live Dispatch Tracking, click Report a Problem or Open Dispute. [clear, guiding] Select the mismatch reason, describe the issue clearly for the escrow dispute desk with order details, and click Submit Dispute and Freeze Release to lock the funds safely until the issue is resolved."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/order-tracking`: Click `Report a Problem / Open Dispute` (`19:27`) → Fill reason & notes (`19:34`) → `150%` zoom on `Submit Dispute & Freeze Release` (`19:40`) |
| **On-Screen Text** | `FAQ 06 · Freeze Escrow Dispute` |
| **Audio / SFX** | Clicks (`19:27`, `19:40`), lock chime (`19:42`) |
| **Green-Screen Slot** | `GS-INSET-026` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-058` | `[B-MGFX]` | `19:44–19:51` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Seventh: How do shoppers bookmark garments they love across collections and revisit them later?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 07`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q7` badge |
| **On-Screen Text** | `Q7: How do I save & revisit favorite fashion pieces?` |
| **Audio / SFX** | Soft pop SFX (`19:44`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-059` | `[D-SCR]` | `19:51–20:13` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[warm, conversational] On any garment page, click Save Piece so the button updates immediately to Saved to Profile. [reassuring] Whenever you open your Customer Account and Order Portal later, every bookmarked garment appears under Saved Storefront Pieces with a one-click link straight back to its product page, swatches, and checkout."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/fashion/product/[id]` → `/account`: Click `Save Piece` (`19:55`) → Open `Saved Storefront Pieces` (`20:04`, `145%` zoom) |
| **On-Screen Text** | `FAQ 07 · Saved Storefront Pieces` |
| **Audio / SFX** | Clicks (`19:55`, `20:04`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-027` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-060` | `[B-MGFX]` | `20:13–20:20` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Eighth: How do clients save multiple delivery locations like home, office, or gift addresses?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 08`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q8` badge |
| **On-Screen Text** | `Q8: How do I manage multiple delivery addresses?` |
| **Audio / SFX** | Soft pop SFX (`20:13`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-061` | `[D-SCR]` | `20:20–20:42` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Inside the Customer Account and Order Portal, scroll down to Saved Delivery Addresses. [brisk, instructional] Enter a clear label—such as Home, Office, or Beach House—fill the street, state, and city under New Destination Address, and click Save Address so that location appears automatically at Express Checkout."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/account`: Fill `New Destination Address` (`20:26`) → Click `Save Address` (`20:35`, `145%` zoom) |
| **On-Screen Text** | `FAQ 08 · Saved Delivery Addresses` |
| **Audio / SFX** | Click (`20:35`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-028` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-062` | `[B-MGFX]` | `20:42–20:49` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Ninth: How can shoppers narrow down a large seasonal catalog by their exact size and fabric print?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 09`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q9` badge |
| **On-Screen Text** | `Q9: How do I filter drops by size, collection & print?` |
| **Audio / SFX** | Soft pop SFX (`20:42`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-063` | `[D-SCR]` | `20:49–21:11` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] On the Collection Catalog page, use the Size filter dropdown and Collection filter inside the top toolbar. [encouraging] Cards update immediately to display matching garments, complete with print swatches, color indicators, pricing, and available sizes so buyers spot their exact fit and order in seconds."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/fashion/catalog`: Filter Size + Collection (`20:54`) → `145%` zoom on filtered product card swatches (`21:03`) |
| **On-Screen Text** | `FAQ 09 · Catalog Size & Print Filters` |
| **Audio / SFX** | Filter clicks (`20:54`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-029` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-064` | `[B-MGFX]` | `21:11–21:18` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] And tenth: Where do clients verify their upcoming fitting appointments, live order updates, and exchange policies?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 10`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q10` badge |
| **On-Screen Text** | `Q10: Where do I check fittings, orders & exchange policies?` |
| **Audio / SFX** | Soft pop SFX (`21:11`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-065` | `[D-SCR]` | `21:18–21:40` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] Inside the Customer Account and Order Portal, click Refresh Orders under Live Order History and Telemetry, or scroll to Bookings, Fittings and Appointments for confirmed atelier dates. [clear, guiding] For return, sizing, and exchange rules, open Store Information and Policies from the storefront footer at any time."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/account` → `/info?vertical=fashion`: Click `Refresh Orders` (`21:22`) → Show `Bookings, Fittings & Appointments` (`21:29`) → Show `Free Exchanges` (`21:36`, `140%` zoom) |
| **On-Screen Text** | `FAQ 10 · Orders, Fittings & Exchange Policies` |
| **Audio / SFX** | Clicks (`21:22`, `21:36`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-030` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

---

### Closing Bridge & Campaign CTA
#### `SHOT-066` | `[A-HEAD]` | `21:40–21:50` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[warm smile] You now have a complete blueprint for filterable fashion drops, saved bespoke presets, online fittings, and escrow-protected delivery. [encouraging] Join us next time as we explore another vertical inside Ofia Storefronts."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU closing (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean closing title card top-right (`Z-3`): `Ofia Storefronts · Fashion & Apparel` |
| **On-Screen Text** | `Ofia Storefronts · Built for Modern Fashion Brands` |
| **Audio / SFX** | Warm closing chord (`-22 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-008` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

`[COURSE-CUT-IN: Monthly Campaign Offer]`
#### `SHOT-067` | `[B-MGFX]` | `21:50–22:00` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] Launch your Fashion and Apparel storefront walkthrough today at ofia.ng/book."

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
| `GS-FULL-001` | `SHOT-001` | `00:00–00:10` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140`; `Z-3` Lower-Third | Studio / Talent |
| `GS-INSET-001` | `SHOT-002` | `00:10–00:34` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140`; `Z-3` Historical Date Tag | Media Curation |
| `GS-INSET-002` | `SHOT-004` | `01:02–01:30` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-FULL-002` | `SHOT-006` | `01:58–02:08` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-003` | `SHOT-007` | `02:08–02:34` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-INSET-004` | `SHOT-009` | `03:00–03:24` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-FULL-003` | `SHOT-011` | `04:00–04:10` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140`; `Z-3` Title Banner | Studio / Talent |
| `GS-FULL-004` | `SHOT-014` | `05:02–05:11` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-005` | `SHOT-017` | `06:03–06:30` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-INSET-006` | `SHOT-020` | `07:22–07:49` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-FULL-005` | `SHOT-023` | `08:40–08:50` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-007` | `SHOT-024` | `08:50–09:16` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-008` | `SHOT-025` | `09:16–09:44` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-009` | `SHOT-027` | `09:54–10:20` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Steps | Screen Capture |
| `GS-INSET-010` | `SHOT-029` | `10:30–10:58` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-011` | `SHOT-030` | `10:58–11:24` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Checklist | Screen Capture |
| `GS-FULL-006` | `SHOT-031` | `11:24–11:33` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-012` | `SHOT-032` | `11:33–12:01` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-013` | `SHOT-033` | `12:01–12:27` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Steps | Screen Capture |
| `GS-INSET-014` | `SHOT-035` | `12:37–13:05` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-015` | `SHOT-036` | `13:05–13:31` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Checklist | Screen Capture |
| `GS-INSET-016` | `SHOT-038` | `13:41–14:11` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-FULL-007` | `SHOT-039` | `14:11–14:20` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-017` | `SHOT-040` | `14:20–14:50` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Step List | Screen Capture |
| `GS-INSET-018` | `SHOT-041` | `14:50–15:18` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-019` | `SHOT-043` | `15:28–15:54` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Timeline | Screen Capture |
| `GS-INSET-020` | `SHOT-044` | `15:54–16:22` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-021` | `SHOT-047` | `16:57–17:19` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Steps | Screen Capture |
| `GS-INSET-022` | `SHOT-049` | `17:26–17:48` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-023` | `SHOT-051` | `17:55–18:17` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Callout | Screen Capture |
| `GS-INSET-024` | `SHOT-053` | `18:24–18:46` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Escrow Flow | Screen Capture |
| `GS-INSET-025` | `SHOT-055` | `18:53–19:15` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-026` | `SHOT-057` | `19:22–19:44` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-027` | `SHOT-059` | `19:51–20:13` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Steps | Screen Capture |
| `GS-INSET-028` | `SHOT-061` | `20:20–20:42` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Steps | Screen Capture |
| `GS-INSET-029` | `SHOT-063` | `20:49–21:11` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-030` | `SHOT-065` | `21:18–21:40` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Checklist | Screen Capture |
| `GS-FULL-008` | `SHOT-066` | `21:40–21:50` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140`; `Z-3` Closing Badge | Studio / Talent |

### 3.2 Screen Recording Capture Sheet (`1920×1080`, 60fps)
| Capture ID | Shot IDs | Route | Seed Data & Pre-State | Cursor Waypoints & Zoom Cues |
| :--- | :--- | :--- | :--- | :--- |
| `CAP-01` | `SHOT-024`, `SHOT-025`, `SHOT-063` | `/fashion`, `/fashion/catalog` | Tenant `fashion-atelier-demo`, categories `Linen Tunics` & `Kaftans & Agbada` | Scroll homepage → Click `Explore Capsule Catalog` → Filter by Size & Collection (`145%` zoom on swatches) |
| `CAP-02` | `SHOT-027`, `SHOT-029`, `SHOT-030`, `SHOT-047`, `SHOT-049`, `SHOT-059` | `/fashion/product/[id]` | Garment `Lagos Riviera Linen Tunic`, preset `My Senator Fit` | Open `Size Guide` → `Save Piece` → Select `Bespoke Cut` → Fill 6 measurements → `Save Preset to Profile` (`145%` zoom) → Click `Saved Profile Presets` → `Add to Bag` |
| `CAP-03` | `SHOT-032`, `SHOT-033`, `SHOT-051` | `/fashion/lookbook`, `/fashion/custom-tailoring` | Look `Harmattan Silk Nocturne Ensemble` | Open Lookbook → Click `Bespoke Tailoring` → Complete 4-step form → `Confirm Fitting Reservation` (`145%` zoom) |
| `CAP-04` | `SHOT-035`, `SHOT-036`, `SHOT-053` | `/checkout` | Signed-in shopper with saved address & wallet credit | Fill/verify address → Toggle `Wallet Credit` → Select `Protected Payment (Escrow Partner Custody)` → Accept terms (`145%` zoom) |
| `CAP-05` | `SHOT-038`, `SHOT-040`, `SHOT-041`, `SHOT-059`, `SHOT-061`, `SHOT-065` | `/account`, `/info?vertical=fashion` | Saved preset `My Senator Fit`, saved piece, order `OFIA-2026-9021` | Zoom `140%` on `Saved Bespoke Measurement Presets` & `Saved Storefront Pieces` → `Save Address` → `Refresh Orders` → Open `/info?vertical=fashion` (`Free Exchanges`) |
| `CAP-06` | `SHOT-043`, `SHOT-044`, `SHOT-055`, `SHOT-057` | `/order-tracking` | Escrow-protected order `OFIA-2026-9021` (`HELD`) | `Track Order` → `Real-Time Dispatch Timeline` → Zoom `150%` on `Confirm Delivery Receipt & Authorize Release` → Click `Report a Problem / Open Dispute` → `Submit Dispute & Freeze Release` |

### 3.3 Motion Graphics & Infographic Pack (`16:9` `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · `Dropa`)
| MGFX ID | Shot ID | Duration | Visual Layout & Kinetic Text (≤ 12 words) |
| :--- | :--- | :--- | :--- |
| `MGFX-01` | `SHOT-003` | `28.0s` | Traffic chart: `Viral Social Drops → Custom Storefront Build` |
| `MGFX-02` | `SHOT-005` | `28.0s` | Outage card: `Black Friday 2015 · 8 Hours Offline · £100,000 Lost` |
| `MGFX-03` | `SHOT-008` | `26.0s` | Recovery curve: `From Garage Drops to £1B+ Global Scale` |
| `MGFX-04` | `SHOT-010` | `36.0s` | Four cards: `Four Storefront Leaks That Stall Fashion Brands` |
| `MGFX-05` | `SHOT-012` | `26.0s` | `PRO · Filterable Swatches & Seasonal Drops` |
| `MGFX-06` | `SHOT-013` | `26.0s` | `CON · Stop Returns → Size Guide & Fit Notes` |
| `MGFX-07` | `SHOT-015` | `26.0s` | `PRO · Saved Bespoke Measurement Presets` |
| `MGFX-08` | `SHOT-016` | `26.0s` | `CON · Shoppable Lookbooks → Zero Dead Ends` |
| `MGFX-09` | `SHOT-018` | `26.0s` | `CON · Express Checkout Stops Drop-Off` |
| `MGFX-10` | `SHOT-019` | `26.0s` | `PRO · Protected Escrow Buyer Confidence` |
| `MGFX-11` | `SHOT-021` | `26.0s` | `PRO · Saved Pieces & Multi-Address Portal` |
| `MGFX-12` | `SHOT-022` | `25.0s` | `CON · Transparent Policies & Booking Hub` |
| `MGFX-13` | `SHOT-026` | `10.0s` | `Garment Detail & Bespoke Cut` |
| `MGFX-14` | `SHOT-028` | `10.0s` | `Bespoke Cut · 6 Required Dimensions` |
| `MGFX-15` | `SHOT-034` | `10.0s` | `Next: Express Checkout & Protected Escrow` |
| `MGFX-16` | `SHOT-037` | `10.0s` | `Next: Customer Portal & Live Tracking` |
| `MGFX-17` | `SHOT-042` | `10.0s` | `Live Dispatch & Escrow Controls` |
| `MGFX-18` | `SHOT-045` | `28.0s` | Closed-loop diagram: `One Connected Storefront Loop for Fashion Brands` |
| `MGFX-19` | `SHOT-046` | `7.0s` | `Q1: How do I order with Bespoke Cut measurements?` |
| `MGFX-20` | `SHOT-048` | `7.0s` | `Q2: How do I save and reuse measurement presets?` |
| `MGFX-21` | `SHOT-050` | `7.0s` | `Q3: How do I book a fitting or alteration online?` |
| `MGFX-22` | `SHOT-052` | `7.0s` | `Q4: How do I combine Wallet Credit with Escrow Custody?` |
| `MGFX-23` | `SHOT-054` | `7.0s` | `Q5: How do I authorize escrow release on delivery?` |
| `MGFX-24` | `SHOT-056` | `7.0s` | `Q6: How do I freeze escrow payout in a dispute?` |
| `MGFX-25` | `SHOT-058` | `7.0s` | `Q7: How do I save & revisit favorite fashion pieces?` |
| `MGFX-26` | `SHOT-060` | `7.0s` | `Q8: How do I manage multiple delivery addresses?` |
| `MGFX-27` | `SHOT-062` | `7.0s` | `Q9: How do I filter drops by size, collection & print?` |
| `MGFX-28` | `SHOT-064` | `7.0s` | `Q10: Where do I check fittings, orders & exchange policies?` |
| `MGFX-29` | `SHOT-067` | `10.0s` | End-card CTA: `https://www.ofia.ng/book` |

### 3.4 Image Spotlight Curated Asset Log (`IMG-02`, `IMG-06`)
| Asset ID | Shot ID | Subject & Caption Brief (Zero Unsplash / Zero Logos) | Status |
| :--- | :--- | :--- | :--- |
| `IMG-SPOT-01` | `SHOT-002` | Archival photograph of Gymshark founder Ben Francis working in his 2012 UK garage workshop (`2012 · UK Garage Workshop`) | Pending → `GS-INSET-001` |
| `IMG-SPOT-02` | `SHOT-004` | Editorial photograph of Gymshark apparel drop operations (`Black Friday 2015 · Peak Shopper Demand`) | Pending → `GS-INSET-002` |
| `IMG-SPOT-03` | `SHOT-007` | Editorial photograph of Gymshark global fulfillment and studio operations (`Resilient Storefront Architecture Built for Scale`) | Pending → `GS-INSET-003` |
| `IMG-SPOT-04` | `SHOT-009` | Real-world fashion boutique showroom and tailoring rack (`Why Fashion Brands Lose Drop Momentum`) | Pending → `GS-INSET-004` |
| `IMG-SPOT-05` | `SHOT-017` | Real-world bespoke fashion atelier fitting session with tailor and fabric swatches (`PRO · Online Bespoke Fitting & Alterations`) | Pending → `GS-INSET-005` |
| `IMG-SPOT-06` | `SHOT-020` | Real-world fashion parcel packaging and courier dispatch handoff (`CON · Live Tracking & Escrow Dispute Controls`) | Pending → `GS-INSET-006` |

### 3.5 Course Compilation & LMS Packaging Notes
* **Evergreen Course Splice**: Trim `[COURSE-CUT-IN]` to `[COURSE-CUT-OUT]` (`SHOT-067`, `21:50–22:00`).
* **LMS Lesson Summary**:
  - Showcase seasonal fashion drops with filterable size, collection, print, and color swatches on `/fashion` and `/fashion/catalog`.
  - Pair every garment with the `Atelier Size Guide`, fit/care notes, and 6-field `Bespoke Cut` anatomical measurement capture on `/fashion/product/[id]`.
  - Convert editorial traffic via `The Haute Couture Lookbook` (`/fashion/lookbook`) and 4-step online fitting reservations (`/fashion/custom-tailoring`).
  - Protect high-ticket orders through `Protected Payment (Escrow Partner Custody)` (`/checkout`), saved presets/pieces/addresses (`/account`), transparent policies (`/info?vertical=fashion`), and live delivery confirmation/dispute controls (`/order-tracking`).
* **Comprehension Check (3 Questions)**:
  1. How many required anatomical dimensions must a shopper enter for `Bespoke Cut` on a fashion product page? — **Answer:** Six (`Chest`, `Waist`, `Hips`, `Shoulder`, `Sleeve Length`, and `Garment Length`)
  2. Where can returning shoppers view or delete their saved measurement presets? — **Answer:** `Saved Bespoke Measurement Presets` inside the Customer Account & Order Portal (`/account`)
  3. Which two escrow actions are available to a buyer on the live tracking page? — **Answer:** `Confirm Delivery Receipt & Authorize Release` and `Report a Problem / Open Dispute` (`Submit Dispute & Freeze Release`)

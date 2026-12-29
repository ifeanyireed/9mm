# Brand & Sprint Matrix (8-Sprint × 12-Campaign 2027 Mission Plan)

This reference provides the 3-brand design tokens, 8-sprint product & route anchors grounded in `/Volumes/ReedBreedCC/ofia_ng`, `/Volumes/ReedBreedCC/resultspro-suite`, and `/Volumes/ReedBreedCC/compliancehub_ng`, sprint-by-sprint 2027 Mission Plan theses, and approved/banned vocabulary (`VOX-01`).

---

## 1. Three-Brand Strategic Architecture & Voice Matrix

Agents must strictly align tone, vocabulary, design tokens, and product positioning with the active sprint.

| BRAND 1: OFIA (`ofia_ng`, ₦65M Mission)<br>*Sprints 01–02* | BRAND 2: RESULTSPRO / SCHOLARS (`resultspro-suite`, ₦30M Mission)<br>*Sprints 03–06* | BRAND 3: COMPLIANCEHUB (`compliancehub_ng`, ₦5M Mission)<br>*Sprints 07–08* |
| :--- | :--- | :--- |
| • **Sprint 01**: Ofia ERP for Different Industries | • **Sprint 03**: ResultsPro for Schools (`ResultsPro` + 21 `CampusPro` Submodules) | • **Sprint 07**: ComplianceHub for Different Industry Verticals |
| • **Sprint 02**: Ofia Storefront for Different Verticals | • **Sprint 04**: ResultsPro for Families & Tutors (`TutorsPro`, `ClassroomPro`, `PuzzlePro`, `ExamsPro`) | • **Sprint 08**: ComplianceHub 12 Specialized Modules (`HubCalendar`–`HubVendors`) |
| | • **Sprint 05**: ResultsPro for Coaches & Academies (`CoursesPro`) | |
| | • **Sprint 06**: ResultsPro for Universities & Ministries (`UniversityPro`, `StatePro [NEW]`) | |

### 1.1 Brand 1: Ofia (`https://www.ofia.ng`) — Sprints 01 to 02
* **Core Identity**: Multi-industry ERP operating system and verticalized digital storefront/escrow infrastructure for Nigerian SMEs, specialty merchants, distributors, and enterprise groups.
* **Tone & Voice**: Commercial, tactical, empathetic to operator bottlenecks, grounded in daily Nigerian trading realities, cash velocity, and margin protection.
* **Publication Identity for Email**: *The Ofia Commerce Brief*
* **Official Legal Entity**: **Ofia Enterprise Growth**
* **Author Persona**: `@Grace Jude` (Head of Commerce Editorial, Ofia.ng)
* **Official Cloudinary Logo**: `https://res.cloudinary.com/iqwyufpt/image/upload/v1795139974/9mm/ofia_logo.svg` (Header: 44×44px; Footer: 22×22px).
* **Brand Typography**: `Dropa` (`Dropa-Regular.woff2`) via `@font-face`.
* **Design Palette**: Signal Blue (`#2A6BE0` / `#0069ff`), Ember Gold (`#EF8B3C`), Neutral Canvas (`#FAF9F6`), Deep Ink (`#14151F`).
* **Email Card/Button Radius**: Strict `border-radius: 0px !important;`. *(Blog editorial images use `max-width: 540px; max-height: 390px; object-fit: cover; border-radius: 8px;`.)*

### 1.2 Brand 2: ResultsPro / Scholars (`https://www.resultspro.ng`) — Sprints 03 to 06
* **Core Identity**: Unified education ecosystem spanning K-12 campus ERP (`ResultsPro` + 21 `CampusPro` submodules), family & tutor learning (`ClassroomPro`, `TutorsPro`, `PuzzlePro`, `ExamsPro`), coach monetization (`CoursesPro`), tertiary academic governance (`UniversityPro`), and state-level education oversight (`StatePro [NEW]`).
* **Tone & Voice**: Institutional authority, academic rigor, parent-trusted clarity, data-driven, uncompromising on audit trails and student outcomes.
* **Publication Identity for Email**: *The ResultsPro Institutional Dispatch*
* **Official Legal Entity**: **ResultsPro Educational Support**
* **Author Persona**: `@Ifeanyi Felix` (Head of Institutional Governance / Public Sector Strategy, ResultsPro.ng)
* **Official Cloudinary Logo**: `https://res.cloudinary.com/iqwyufpt/image/upload/v1795139977/9mm/resultspro_logo.png` (Header: 44×44px; Footer: 22×22px).
* **Brand Typography**: `Dropa` (`Dropa-Regular.woff2`) via `@font-face`.
* **Design Palette**: Corporate Royal Blue (`#1A48B6` / `#0F3282`), Signature Red (`#FE0B10`), Soft Blue Surface (`#EFF6FF`), Deep Ink (`#111827`).
* **Email Card/Button Radius**: Strict `border-radius: 0px !important;`.

### 1.3 Brand 3: ComplianceHub (`https://www.compliancehub.ng`) — Sprints 07 to 08
* **Core Identity**: Enterprise corporate governance, statutory compliance automation, sector-specific regulatory controls, and 12 specialized compliance modules (`HubCalendar`, `HubDocs`, `HubDue`, `HubPeople`, `HubAudit`, `HubPrivacy`, `HubAML`, `HubAcademy`, `HubAlerts`, `HubReport`, `HubNotify`, `HubVendors`).
* **Tone & Voice**: Calm executive authority, legally exact (citing CAMA 2020, PRA 2014, ITF Act, MLA 2022, NDPA 2023), practical boardroom governance, audit-ready precision.
* **Publication Identity for Email**: *The ComplianceHub Regulatory Brief*
* **Official Legal Entity**: **ComplianceHub Regulatory Technologies Limited** (Abuja & Victoria Island, Lagos, Nigeria)
* **Author Persona**: `@Ifeanyi Felix` (Head of Regulatory Affairs & Corporate Compliance, ComplianceHub.ng)
* **Official Cloudinary Logo**: `https://res.cloudinary.com/iqwyufpt/image/upload/v1795139981/9mm/compliancehub_logo.png` (Header: 44×44px; Footer: 22×22px).
* **Brand Typography**: `Dropa` (`Dropa-Regular.woff2`) via `@font-face`.
* **Design Palette**: Sovereign Emerald (`#064E3B`), Regulatory Gold (`#D97706`), Mint Highlight (`#D1FAE5`), Warm Ivory Canvas (`#FAF9F6`), Deep Ink (`#14151F`).
* **Email Card/Button Radius**: Strict `border-radius: 0px !important;`.

---

## 2. Master 8-Sprint Product Matrix & Repo-Grounded Route Anchors

| Sprint ID & Brand | Focus | Target Audience | Authentic Repo Routes & Modules |
| :--- | :--- | :--- | :--- |
| **Sprint 01** (Ofia) | **Ofia ERP for Different Industries** | 12 industry operators (AEC Practice, Retail, Logistics, Healthcare, Real Estate, Hospitality, Auto, Manufacturing, Finance, Construction, Agro-Processing, Conglomerates) | `ofia_ng/ofia_erp`: `/erp/admin/aec/projects`, `/erp/admin/aec/drawings`, `/erp/admin/aec/fees`, `/erp/admin/aec/site`, `/erp/admin/aec/ipcs`, `/erp/admin/aec/utilization`, `/erp/admin/aec/consultants`, `/erp/admin/aec/compliance`, `/erp/employee/aec`, `/erp/client`, `/aec/verify/[qrToken]`, `/aec/collaborate/[token]`, `/erp/accountant/retainers`, `/erp/admin/shop/*`, `/erp/admin/crm`, `/erp/admin/hr`, `/erp/accountant/ledger` |
| **Sprint 02** (Ofia) | **Ofia Storefront for Different Verticals** | 12 merchant verticals (`fashion`, `gadgets`, `food`, `beauty`, `home-living`, `cars`, `pharmacy`, `property`, `hardware`, `dispatch`, `retail`, Agro/Seasonal) | `ofia_ng/ofia_storefront`: `/<vertical>`, `/search`, `/account`, `/checkout` (Protected Escrow), `/order-confirmed`, `SRV-*` booking flows |
| **Sprint 03** (ResultsPro) | **ResultsPro for Schools (`ResultsPro` + 21 `CampusPro` Submodules)** | School Proprietors, Principals, Bursars, Academic & Campus Ops Heads | `resultspro-suite`: `/resultspro`, `/campuspro`, `/admin/campus-os/academic`, `/attendance`, `/staff`, `/students`, `/parents`, `/financials`, `/library`, `/inventory`, `/transportation`, `/admission`, `/messaging`, `/clinic`, `/hostel`, `/security`, `/discipline`, `/cafeteria`, `/co-curricular`, `/facilities`, `/alumni`, `/mobile-app`, `/voice-ai` |
| **Sprint 04** (ResultsPro) | **ResultsPro for Families & Tutors** | Parents, K-12 & Exam Students, Independent Tutors, Coaching Centres | `resultspro-suite`: `/classroompro` (`/syllabus`, `/notes`, `/flashcards`, `/quizzes`, `/offline`, `/voice-tutor`, `/parent`), `/tutorspro`, `/puzzlepro`, `/examspro`, `/ads/ican` |
| **Sprint 05** (ResultsPro) | **ResultsPro for Coaches & Academies** | Course Creators, Bootcamps, Vocational Academies, Corporate L&D Trainers | `resultspro-suite/coursespro`: `/coursespro`, cohort curriculum, Paystack checkout, media storage, automated capstone grading, learner analytics, embedded ExamsPro & certificates |
| **Sprint 06** (ResultsPro) | **ResultsPro for Universities & Ministries of Education** | Vice-Chancellors, Registrars, Senate Chairs, State Education Commissioners, SUBEB Chairs | `UniversityPro` (admissions, course registration, CA/exam audit, Senate locks, verifiable transcripts, graduation clearance) & `StatePro [NEW]` (EMIS census, biometric teacher audit, SUBEB/UBEC grant ledger, unified exams, donor dashboards, Commissioner Command Center) |
| **Sprint 07** (ComplianceHub) | **ComplianceHub for Different Industry Verticals** | MDs, CFOs, Compliance Officers across 12 Nigerian regulated sectors | `compliancehub_ng/web_app`: `/solutions`, `/pricing`, FinTech, DNFBPs, Logistics, Healthcare/HMOs, AEC Contractors, Real Estate, Retail/FMCG, Education, Auto Dealers, Manufacturing, Agro-Export, Conglomerates |
| **Sprint 08** (ComplianceHub) | **ComplianceHub 12 Specialized Modules** | Company Secretaries, DPOs, AML Officers, HR & Procurement Leads | `compliancehub_ng/web_app`: `/modules`, `HubCalendar`, `HubDocs`, `HubDue`, `HubPeople`, `HubAudit`, `HubPrivacy`, `HubAML`, `HubAcademy`, `HubAlerts`, `HubReport`, `HubNotify`, `HubVendors` |

---

## 3. Strict Hygiene, Zero-Calculation (`CALC-00`) & Anti-Fluff (`VOX-01`)

* **`CALC-00` (Zero Calculations)**: Strictly zero `$$`, `calculating`, `calculation`, `calculations`, `the math showing`, `mathematics`, or algebraic formulas across all 4 streams (even inside HTML comments). Use concrete Naira figures, hours saved, and verified Nigerian operational benchmarks.
* **`VOX-01` (Banned Buzzwords — Zero Tolerance)**: `revolutionize`, `seamless`, `seamlessly`, `game-changer`, `delve into`, `in today's fast-paced digital world`, `supercharge`, `unlock the power of`, `tapestry`, `beacon`.
* **Approved Vocabulary**:
  - **Ofia**: *SKUs, variants, bin cards, waybills, pro-forma quotes, ePOD, double-entry general ledger, Protected Escrow, Paystack/Nomba settlement, service booking (`SRV-*`)*
  - **ResultsPro**: *CA gradebooks, AI handwritten marksheets, CampusOS submodules, virtual accounts, NERDC syllabus, CBT drills, Senate locks, verifiable transcripts, biometric attendance, EMIS*
  - **ComplianceHub**: *CAMA 2020, CAC CRP, Statutory Quad (FIRS TCC, PenCom, ITF, NSITF), BPP IRR, MLA 2022, DNFBP, SCUML, NFIU goAML, NDPA 2023, DCMI, RoPA, DPA*

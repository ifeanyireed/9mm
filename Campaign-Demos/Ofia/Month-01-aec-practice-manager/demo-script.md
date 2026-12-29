# AEC Practice Manager in Ofia ERP — Monthly Campaign Demo & Course Module 01

## 0. Course & Production Metadata

| Field | Value |
| :--- | :--- |
| **Course Title** | Ofia ERP Product Mastery |
| **Brand / Track** | Ofia.ng (Studio Ochre & Walnut Palette: `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · `Dropa`) |
| **Visual Reference** | `Woman_recording_software_product…_ca882dcd_2K.jpg` (`2688×1512`, Grace Jude studio look) |
| **Expression Marker Key** | `[tone]`, `[pacing]`, `[on-camera]` cues inline in monologues (excluded from spoken WPM) |
| **Module Number** | Module 01 |
| **Campaign Month & Demo Focus** | Month 01 — AEC Practice Manager Module in Ofia ERP |
| **Historical Case Study (`HIST-01`)** | Sydney Opera House (1957–1973) — Jørn Utzon & Ove Arup & Partners (Public Historical Record: Sydney Opera House Trust, V&A, Arup Archives, ArchDaily) |
| **Prerequisites** | None (Foundational) |
| **Learning Outcomes** | 1. Initialize RIBA or Engineering stage-gated projects from brief or won CRM deals · 2. Enforce CDE drawing revision control with QR-verified AFC transmittals · 3. Automate FIRS 7.5% VAT + 5% WHT fee milestones, Variation Orders, and AR invoice sync · 4. Track project-coded timesheets, site supervision logs, and two-step QS-certified contractor IPCs · 5. Coordinate external contractors via magic-link portals while enforcing LASPPPA/LASBCA/ARCON/COREN compliance and branded PDF exports |
| **Format & Aspect Ratio** | 16:9 Landscape Only (`1920×1080`, 30fps master / 60fps UI capture) |
| **Target Runtime & Word Count** | `22:00` (`1,320.0s`, ~3,050 spoken words at ~139 WPM) |
| **Target Project Repo** | `/Volumes/ReedBreedCC/ofia_ng` |
| **Repo Branch / Snapshot** | `dev` (`082bbe0b`) |
| **Presenter** | Grace Jude (Enterprise Growth Lead) |
| **Author & Status** | `@Ifeanyi Felix` · Ready for Production |

---

## 1. Repo Feature Inventory & Part 2 → Part 3 Traceability Matrix

### 1.1 Verified Repo Feature Inventory (`/Volumes/ReedBreedCC/ofia_ng/ofia_erp`)

| Module / Feature | Route | Exact UI Labels & Controls | Repo Source File |
| :--- | :--- | :--- | :--- |
| **Studio Overview** | `/erp/admin/aec` | Sidebar `AEC Practice Manager` (`AEC`) → Tab `Studio Overview` → `Recent Studio Projects` → `View all projects →` | `ofia_erp/src/components/erp/ErpAdminShell.tsx`, `ofia_erp/src/app/erp/admin/aec/page.tsx` |
| **Projects & Stage Gates** | `/erp/admin/aec/projects`, `/erp/admin/aec/projects/[id]` | Tab `Projects & Stages` (`RIBA`) → `Convert CRM Deal` (`deal_...`) / `New Project` → `Create Project & Seed Stages` (`RIBA Plan of Work (Stages 0–7)`, `Engineering Consultancy (Phases 1–5)`, `% of Construction Cost (ARCON/COREN)` / `Lump Sum Fixed Fee` / `Time & Materials` / `Monthly Retainer`) → `Approve Stage` → `Generate Collaborator Link` | `ofia_erp/src/app/erp/admin/aec/projects/page.tsx`, `ofia_erp/src/app/erp/admin/aec/projects/[id]/page.tsx` |
| **Drawing Register (CDE-Lite)** | `/erp/admin/aec/drawings`, `/aec/verify/[qrToken]` | Tab `Drawing Register` (`CDE`) → `Add to Drawing Register` (`Drawing No. (e.g. ARC-GF-101)`, `Rev (P01 / C01)`, `Cloudinary PDF/DWG URL`) → `Issue AFC` → `Verify QR` → `Issue Formal Drawing Transmittal` → `Issue Transmittal` → `exportTransmittalPdf` | `ofia_erp/src/app/erp/admin/aec/drawings/page.tsx`, `ofia_erp/src/app/aec/verify/[qrToken]/page.tsx` |
| **Fees & Variations** | `/erp/admin/aec/fees` | Tab `Fees & Variations` (`VAT/WHT`) → `Add Fee Milestone (FIRS 7.5% VAT + 5% WHT)` (`Add Milestone`, `Export Fee PDF`, `Push to Invoice` via `/api/erp/aec/fees/[id]/sync-invoice`) → `Variation Orders (Scope Changes)` (`Log VO`, `Approve VO`, `exportVariationOrderPdf`) | `ofia_erp/src/app/erp/admin/aec/fees/page.tsx` |
| **Timesheets & Project P&L** | `/erp/admin/aec/utilization`, `/erp/employee/aec` | Tab `Timesheets & P&L` → `Real-Time Project P&L` (`exportStudioPnlPdf`) → `Project Timesheets` (`Log Hours`, approve checkmark) → `Reimbursable Site & Project Expenses` (`Site Travel`, `A1/A0 Plotting`, `Site Survey`, `Concrete/Soil Lab Test`, `Permit Processing` → `Log Expense` → `AP`); Employee `Project Timesheets` (`/erp/employee/aec` → `Submit Hours`, `My Logged Hours`) | `ofia_erp/src/app/erp/admin/aec/utilization/page.tsx`, `ofia_erp/src/app/erp/employee/aec/page.tsx` |
| **Site Supervision** | `/erp/admin/aec/site` | Tab `Site Supervision` (`RFIs`) → 5 inner tabs (`Site Reports`, `RFIs`, `Submittals`, `AI / EI`, `Snag List`) → `Log` + `exportSiteReportPdf`, `Log RFI`, `Log Submittal`, `Issue AI/EI`, `Log Snag` | `ofia_erp/src/app/erp/admin/aec/site/page.tsx` |
| **Contractor IPCs** | `/erp/admin/aec/ipcs` | Tab `Contractor IPCs` (`QS`) → `Log Contractor Valuation` (`Submit`) → `QS Verify` → `Certify IPC` (Gross Cumulative Valuation, Retention Deducted, Net Payable) → `exportIpcCertificatePdf` | `ofia_erp/src/app/erp/admin/aec/ipcs/page.tsx` |
| **Sub-Consultants & Portal** | `/erp/admin/aec/consultants`, `/aec/collaborate/[token]` | Tab `Sub-Consultants` → `Add Sub-Consultant` → `Log Sub-Consultant Bill` → `Verify` (deliverable gate) → `Push AP`; External Portal (`Submit RFI`, `Send Submittal`, `Claim IPC`) | `ofia_erp/src/app/erp/admin/aec/consultants/page.tsx`, `ofia_erp/src/app/aec/collaborate/[token]/page.tsx` |
| **Permits & Seals** | `/erp/admin/aec/compliance` | Tab `Permits & Seals` → `Project Statutory Approvals (LASPPPA / LASBCA / FCDA)` (`Register Permit`) → `ARCON / COREN / NSE / NIQS & PII Register` (`Add License / PII` with License/Policy No. & Seal/Stamp Code) | `ofia_erp/src/app/erp/admin/aec/compliance/page.tsx` |
| **Role-Based Access (RBAC)** | Middleware & Shell | `admin`/`md`/`general_manager`/`manager` or `assignedPages: ["aec"]` → all `/erp/admin/aec/*`; `accountant` → `/fees`, `/ipcs`, `/consultants`, `/utilization`; `employee` → `/erp/employee/aec` | `ofia_erp/src/middleware.ts`, `ofia_erp/src/components/erp/ErpAdminShell.tsx` |

### 1.2 Part 2 (Industry Best Practices) → Part 3 (Product Demo) Coverage Matrix

| BP-ID | Type | Best Practice Hook | Target Module & Route | Exact UI Path / Controls | Repo Source File | Demo Shot IDs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BP-01` | `PRO` | To achieve predictable delivery from brief to handover, organize every project around RIBA Stages 0–7 or Engineering Phases 1–5. | Projects & Stages (`/erp/admin/aec/projects`, `/projects/[id]`) | `Projects & Stages` → `New Project` → `Create Project & Seed Stages` → `Approve Stage` | `ofia_erp/src/app/erp/admin/aec/projects/page.tsx` | `SHOT-026`–`SHOT-027` |
| `BP-02` | `CON` | To avoid costly site rework from outdated drawings, enforce centralized revision control with QR-verified AFC transmittals. | Drawing Register (`/erp/admin/aec/drawings`, `/aec/verify/[qrToken]`) | `Drawing Register` → `Add to Drawing Register` → `Issue AFC` → `Issue Transmittal` / `Verify QR` | `ofia_erp/src/app/erp/admin/aec/drawings/page.tsx` | `SHOT-028`–`SHOT-030` |
| `BP-03` | `PRO` | To achieve predictable cashflow with zero FIRS tax surprises, automate milestone fee schedules with 7.5% VAT and 5% WHT synced to AR. | Fees & Variations (`/erp/admin/aec/fees`) | `Fees & Variations` → `Add Milestone` → `Push to Invoice` | `ofia_erp/src/app/erp/admin/aec/fees/page.tsx` | `SHOT-031` |
| `BP-04` | `CON` | To avoid absorbing millions in unbilled scope creep, log and approve formal Variation Orders before releasing revised drawings. | Fees & Variations (`/erp/admin/aec/fees`) | `Variation Orders (Scope Changes)` → `Log VO` → `Approve VO` | `ofia_erp/src/app/erp/admin/aec/fees/page.tsx` | `SHOT-032`–`SHOT-033` |
| `BP-05` | `PRO` | To achieve live studio profitability visibility, capture daily project-coded timesheets and reimbursable expenses tied to real-time P&L. | Timesheets & P&L (`/erp/admin/aec/utilization`, `/erp/employee/aec`) | `Timesheets & P&L` → `Log Hours` / `Log Expense` → `AP` → `Real-Time Project P&L` | `ofia_erp/src/app/erp/admin/aec/utilization/page.tsx` | `SHOT-035`–`SHOT-036` |
| `BP-06` | `CON` | To avoid contractor overpayment and chat-thread site disputes, maintain structured site supervision logs and two-step QS-verified IPCs. | Site Supervision (`/erp/admin/aec/site`), Contractor IPCs (`/erp/admin/aec/ipcs`) | `Site Supervision` (`RFIs`, `AI / EI`, `Snag List`) → `Contractor IPCs` → `QS Verify` → `Certify IPC` | `ofia_erp/src/app/erp/admin/aec/ipcs/page.tsx` | `SHOT-037`–`SHOT-040` |
| `BP-07` | `PRO` | To achieve faster external coordination without exposing internal ledgers, issue scoped collaborator portal links and deliverable-gated sub-consultant bills. | Sub-Consultants (`/erp/admin/aec/consultants`), Portal (`/aec/collaborate/[token]`) | `Generate Collaborator Link` → `Sub-Consultants` → `Verify` → `Push AP` | `ofia_erp/src/app/erp/admin/aec/consultants/page.tsx` | `SHOT-041`–`SHOT-043` |
| `BP-08` | `CON` | To avoid LASBCA site seal-offs and tender disqualification, centralize statutory permit tracking and ARCON/COREN/PII expiry registers. | Permits & Seals (`/erp/admin/aec/compliance`) | `Permits & Seals` → `Register Permit` → `Add License / PII` | `ofia_erp/src/app/erp/admin/aec/compliance/page.tsx` | `SHOT-044` |
| `BP-09` | `PRO` | To achieve faster client and auditor sign-offs, generate branded audit-ready PDF exports across fee proposals, transmittals, site reports, P&L, and IPCs. | PDF Export Suite (`aec-pdf.ts` across `/fees`, `/drawings`, `/site`, `/utilization`, `/ipcs`) | `Export Fee PDF` / `exportTransmittalPdf` / `exportVariationOrderPdf` / `exportSiteReportPdf` / `exportStudioPnlPdf` / `exportIpcCertificatePdf` | `ofia_erp/src/lib/aec-pdf.ts` | `SHOT-030`, `SHOT-031`, `SHOT-033`, `SHOT-038`, `SHOT-040`, `SHOT-056` |
| `BP-10` | `CON` | To avoid unauthorized fee edits or payroll exposure, enforce role-based workspace boundaries across studio staff, accountants, and partners. | RBAC Middleware & Employee Timesheets (`/erp/employee/aec`, `middleware.ts`) | Role routing: `employee` → `/erp/employee/aec`; `accountant` → `/fees`, `/ipcs`, `/consultants`, `/utilization`; `admin`/`md` → all 9 tabs | `ofia_erp/src/middleware.ts` | `SHOT-052` |

---

## 2. Shot-by-Shot 16:9 Landscape AV Production Script

### Part 1: Case Study — Real Historical Underdog Narration (`Sydney Opera House, 1957–1973`)
#### `SHOT-001` | `[A-HEAD]` | `00:00–00:10` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[warm, conversational] In January 1957, a relatively unknown thirty-eight-year-old Danish architect named Jørn Utzon [slight lean-in] beat two hundred and thirty-three international entries to design the Sydney Opera House."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU, eye-line to lens, studio backdrop (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Lower-third (`00:01–00:05`, `#482B17` Deep Espresso bar with `#F5A804` Warm Amber accent & `#FAF6F0` text): `Grace Jude — Enterprise Growth Lead` inside Title-Safe |
| **On-Screen Text** | `Historical Case Study: Sydney Opera House (1957)` |
| **Audio / SFX** | Clean VO (`-14 LUFS`), crisp architectural pulse bed (`-24 dB`) |
| **Green-Screen Slot** | `GS-FULL-001` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) · `Z-2` Matte, `Z-3` Lower-Third |

#### `SHOT-002` | `[C-IMG]` | `00:10–00:34` (`24.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[intrigued] Utzon was a quiet underdog competing against some of the most established architectural practices in the world. [beat] His winning submission was an expressive conceptual sketch of white, gravity-defying sail-like shells resting on a monumental podium at Bennelong Point. The preliminary budget sat at three-point-five million pounds—roughly seven million Australian dollars—with an ambitious completion date of January 26, 1963, leaving almost no margin for structural trial and error."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Archival photograph of Danish architect Jørn Utzon with his 1957 Bennelong Point concept model; right card displays `Jan 1957 · 233 Entries · AU$7M Estimate · Target: Jan 26, 1963` |
| **On-Screen Text** | `Jan 1957 · AU$7M Estimate · Target: Jan 1963` |
| **Audio / SFX** | Subtle archival ambiance (`-28 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-001` · `#00B140` (`X:120, Y:150, W:1024, H:576`) · `Z-1` Card Chrome, `Z-3` Historical Date Tag |

#### `SHOT-003` | `[B-MGFX]` | `00:34–01:02` (`28.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[sober, measured] There was one monumental problem beneath the applause: nobody on earth knew how to structurally engineer or cast those curved concrete shells yet. [pause 0.5s] Even so, New South Wales Premier Joseph Cahill feared a change in government might cancel the project altogether. [emphatic] So he ordered Stage One podium construction to begin prematurely on March 2, 1959—long before Stage Two roof engineering had been solved or signed off."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 animated timeline (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `00:34`: `Stage I Foundations` starts March 2, 1959; `00:48`: `Stage II Roof Engineering` flashes `UNSOLVED` amber alert |
| **On-Screen Text** | `March 2, 1959 · Built Before Design Freeze` |
| **Audio / SFX** | Timeline tick (`00:37`), warning tone (`00:49`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-004` | `[C-IMG]` | `01:02–01:30` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reflective] Between 1957 and 1961, pioneering structural engineers at Ove Arup and Partners wrestled with those freeform curves, evaluating roughly twelve different roof geometries including parabolas, ellipsoids, and ribs. [beat] Then in 1961, Utzon and engineer Peter Rice achieved a mathematical breakthrough: every single concrete shell could be carved cleanly as uniform sections of one single sphere."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Archival construction photograph of Ove Arup & Partners engineers inspecting spherical precast ribs at Bennelong Point; right card displays `1957–1961 · 12 Roof Iterations · Spherical Solution` |
| **On-Screen Text** | `Ove Arup & Partners · 12 Roof Revisions` |
| **Audio / SFX** | Low tension drone (`-26 dB`), subtle chime (`01:18`) |
| **Green-Screen Slot** | `GS-INSET-002` · `#00B140` (`X:120, Y:150, W:1024, H:576`) · `Z-1` Card Chrome, `Z-3` Metric Callout |

#### `SHOT-005` | `[B-MGFX]` | `01:30–01:58` (`28.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] That spherical geometry allowed standard on-site molds to mass-produce two thousand one hundred and ninety-four precast concrete ribs, later clad in over one million Swedish ceramic tiles. [sober, measured] Yet because construction had started backwards before the roof was frozen, massive sections of the already-poured Stage One podium foundations had to be demolished and re-poured from scratch at huge expense."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 animated structural rework diagram (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `01:30`: `2,194 Precast Elements` + `1M+ Ceramic Tiles`; `01:44`: `Stage I Podium` highlights `DEMOLISHED & RE-POURED` |
| **On-Screen Text** | `2,194 Precast Ribs · Podium Demolished & Rebuilt` |
| **Audio / SFX** | Structural thud (`01:45`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-006` | `[A-HEAD]` | `01:58–02:08` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] As design changes compounded and costs climbed, a newly elected New South Wales government under Premier Robert Askin [firm] clashed directly with Utzon over budgets, schedules, and studio control."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean studio cut; no lower-third |
| **On-Screen Text** | `1966 · Fee Dispute & Commercial Fallout` |
| **Audio / SFX** | VO (`-14 LUFS`), low pulse (`-24 dB`) |
| **Green-Screen Slot** | `GS-FULL-002` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-007` | `[C-IMG]` | `02:08–02:34` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[sober, measured] The government withheld Utzon's fee payments until he could no longer pay his own staff. [slow down] In February 1966, a frustrated Utzon resigned and left Australia, vowing never to return—never once seeing the finished building. [beat] A local Australian team led by Peter Hall, Lionel Todd, and David Littlemore stepped in to complete Stage Three interiors and acoustics."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Archival photograph of Sydney Opera House under Stage III interior construction; right card displays `Feb 1966: Fees Withheld · Utzon Resigns` |
| **On-Screen Text** | `Feb 1966 · Utzon Resigns After Fees Withheld` |
| **Audio / SFX** | Somber chord (`-26 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-003` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-008` | `[B-MGFX]` | `02:34–03:00` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[emphatic] When Queen Elizabeth the Second officially opened the Sydney Opera House on October 20, 1973, the project arrived ten full years behind schedule. [slow down] The final construction bill surged to one hundred and two million Australian dollars—fourteen times the original seven-million-dollar estimate, paid off through a state-run lottery—after repeated redesigns, unpriced variations, and Stage One demolition forced taxpayers to absorb decades of preventable rework."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 animated cost-escalation chart (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `02:34`: `Oct 20, 1973 · 10 Years Late`; `02:46`: Bar climbs `AU$7M → AU$102M (14×)` |
| **On-Screen Text** | `AU$7M → AU$102M · 10 Years Late` |
| **Audio / SFX** | Counter ticks (`02:47`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-009` | `[C-IMG]` | `03:00–03:24` (`24.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reflective] Today, the Sydney Opera House stands as a UNESCO World Heritage masterpiece of twentieth-century architecture, admired by millions of visitors every year. [sober, measured] Yet in engineering and project management textbooks, it remains the classic warning against starting construction without stage gates, drawing freezes, formal variation orders, and protected fee schedules that keep design ambition aligned with commercial reality."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Real-world photograph of the completed Sydney Opera House at Bennelong Point; right card displays `UNESCO Heritage · Textbook Governance Lesson` |
| **On-Screen Text** | `Architectural Masterpiece · Governance Warning` |
| **Audio / SFX** | Warm resolve pad (`-24 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-004` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-010` | `[B-MGFX]` | `03:24–04:00` (`36.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Every modern architecture, engineering, and construction practice faces smaller versions of that exact trap every single week. [beat] A client asks for a structural tweak over a late-night chat message. A site engineer prints an outdated sheet from last Tuesday's folder. Staff forget to log revision hours across three competing deadlines. [emphatic] And before the quarter ends, healthy design fees quietly vanish into unbilled rework, delayed milestone invoices, and painful margin write-offs."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 animated practice-leakage breakdown (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `03:24`: Four leakage cards (`Chat Scope Tweaks`, `Outdated Prints`, `Unlogged Hours`, `Unbilled Rework`) highlight sequentially |
| **On-Screen Text** | `Modern Studio Leaks Mirror Megaproject Traps` |
| **Audio / SFX** | Four subtle alert pings (`03:32`, `03:39`, `03:45`, `03:52`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-011` | `[A-HEAD]` | `04:00–04:10` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] Utzon didn't lack brilliance—the project lacked operational controls. [warm smile] Let's walk through some essential industry best practices for Architects and Construction Contractors today: the habits that protect delivery, and the safeguards that stop costly leaks."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU, slight lean-in (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut from `[B-MGFX]` into studio narrator; lower-third banner: `Industry Best Practices: Architects & Contractors` |
| **On-Screen Text** | `Industry Best Practices: Architects & Contractors` |
| **Audio / SFX** | Music bed shifts to confident rhythmic pulse (`-22 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-003` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) · `Z-2` Matte, `Z-3` Title Banner |

---

### Part 2: Industry Best Practices — Architects & Construction Contractors
#### `SHOT-012` | `[B-MGFX]` | `04:10–04:36` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve predictable delivery from brief to handover, organize every project around RIBA Stages zero to seven or Engineering Phases one to five. [beat] Locking formal sign-off gates between concept, spatial coordination, technical design, and construction prevents teams from pouring concrete before engineering drawings are frozen."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-01 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Horizontal stage-gate stepper (`Stage 0 → Stage 7`) locks green ticks sequentially (`04:10–04:36`) |
| **On-Screen Text** | `PRO · Stage-Gated RIBA / Engineering Setup` |
| **Audio / SFX** | Crisp UI slide (`04:10`), gate-lock chime (`04:24`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-013` | `[B-MGFX]` | `04:36–05:02` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid costly site rework from outdated drawings, enforce centralized revision control with QR-verified Approved For Construction transmittals. [clear, guiding] One quick scan on site confirms immediately whether a printed sheet is the active construction revision or has already been superseded."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-02 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | `Rev P01` fades to `SUPERSEDED`; QR badge stamps `AFC VERIFIED · C01` (`04:49`) |
| **On-Screen Text** | `CON · Avoid Rework → QR-Verified AFC` |
| **Audio / SFX** | Stamp SFX (`04:49`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-014` | `[A-HEAD]` | `05:02–05:11` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] Technical discipline protects your drawings. [emphatic] Commercial discipline protects your studio payroll, taxes, and working capital."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU narrator punch (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut audio into `SHOT-015` at `05:10.5` |
| **On-Screen Text** | None |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-004` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-015` | `[B-MGFX]` | `05:11–05:37` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve predictable cashflow with zero FIRS tax surprises, automate milestone fee schedules with seven-point-five percent VAT and five percent WHT synced straight to Accounts Receivable. [reassuring] Syncing tax-compliant fee notes directly into your accounting ledger eliminates manual re-keying and late client collections."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-03 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Fee Milestone card splits cleanly into `Base Fee`, `+7.5% VAT`, `-5% WHT`, and arrows into `AR Invoice` (`05:24`) |
| **On-Screen Text** | `PRO · Milestone Fees + VAT/WHT → AR Sync` |
| **Audio / SFX** | Sync chime (`05:24`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-016` | `[B-MGFX]` | `05:37–06:03` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid absorbing millions in unbilled scope creep, log and approve formal Variation Orders before releasing revised drawings. [emphatic] Capturing both the fee delta and the schedule impact in days upfront ensures every client-requested change protects your studio margin."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-04 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Scope-change icon triggers `Log VO → Approve VO` gate before drawing release (`05:50`) |
| **On-Screen Text** | `CON · Stop Scope Creep → Formal VO First` |
| **Audio / SFX** | Gate lock click (`05:50`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-017` | `[C-IMG]` | `06:03–06:30` (`27.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[warm, conversational] To achieve live studio profitability visibility, capture daily project-coded timesheets and reimbursable expenses tied to real-time P&L. [beat] Tracking every drafting hour, A1 plot, site survey, and concrete lab test against project budgets reveals margin erosion weeks before quarter-end."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Architects and civil engineers collaborating over drawings and laptops; right card displays `BP-05 [PRO]: Timesheets + Expenses → Live P&L` |
| **On-Screen Text** | `PRO · Project-Coded Hours & Expenses` |
| **Audio / SFX** | VO (`-14 LUFS`), ambient bed (`-24 dB`) |
| **Green-Screen Slot** | `GS-INSET-005` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-018` | `[B-MGFX]` | `06:30–06:56` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid contractor overpayment and chat-thread site disputes, maintain structured site supervision logs and two-step QS-verified Interim Payment Certificates. [reassuring] Automated retention, advance recovery, and prior-certification deductions protect client funds on every single valuation."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-06 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Two-step pipeline: `Submitted → QS Verify → Certify IPC` with retention badge (`06:43`) |
| **On-Screen Text** | `CON · Two-Step QS-Verified IPCs` |
| **Audio / SFX** | Double verification tick (`06:43`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-019` | `[B-MGFX]` | `06:56–07:22` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve faster external coordination without exposing internal ledgers, issue scoped collaborator portal links and deliverable-gated sub-consultant bills. [beat] Keeping main contractors inside a single-project portal speeds up RFIs and submittals while keeping your studio P&L completely private."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-07 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Magic-link portal icon routes contractor RFIs and IPCs into project scope while locking internal P&L (`07:09`) |
| **On-Screen Text** | `PRO · Scoped External Collaborator Portals` |
| **Audio / SFX** | Portal lock chime (`07:09`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-020` | `[C-IMG]` | `07:22–07:49` (`27.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] To avoid LASBCA site seal-offs and tender disqualification, centralize statutory permit tracking and ARCON, COREN, and PII expiry registers. [reassuring] Monitoring municipal approvals and professional seals in one shared compliance ledger prevents costly stop-work orders."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Active building site inspection with stamped compliance documentation; right card displays `BP-08 [CON]: LASPPPA / LASBCA / ARCON / COREN` |
| **On-Screen Text** | `CON · Centralized Permits & Seals` |
| **Audio / SFX** | Shield chime (`07:35`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-006` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-021` | `[B-MGFX]` | `07:49–08:15` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve faster client and auditor sign-offs, generate branded audit-ready PDF exports across fee proposals, transmittals, site reports, P&L, and IPCs. [reassuring] Standardized, verifiable documentation builds immediate confidence with institutional developers and quantity surveying teams."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-09 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Six PDF document badges (`Fee Proposal`, `VO`, `Transmittal`, `Site Report`, `Studio P&L`, `IPC Certificate`) fan cleanly (`08:02`) |
| **On-Screen Text** | `PRO · 6 Branded Audit-Ready PDF Exports` |
| **Audio / SFX** | Export chime (`08:02`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-022` | `[B-MGFX]` | `08:15–08:40` (`25.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid unauthorized fee edits or payroll exposure, enforce role-based workspace boundaries across studio staff, accountants, and partners. [beat] Restricting every team member to the exact operational screens they need keeps financial governance airtight across the practice."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-10 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Three role lanes (`Employee → Timesheets`, `Accountant → Fees/IPCs/P&L`, `Partner → Full Studio`) lock cleanly (`08:27`) |
| **On-Screen Text** | `CON · Role-Based Workspace Governance` |
| **Audio / SFX** | Lock chime (`08:27`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-023` | `[A-HEAD]` | `08:40–08:50` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[encouraging] Now let's open Ofia ERP and walk click by click through every single screen inside the AEC Practice Manager."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU bridge (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | J-cut audio into `SHOT-024` at `08:49.5` |
| **On-Screen Text** | `Live Walkthrough: Ofia AEC Practice Manager` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-005` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

---

### Part 3: Product Demos — Repo-Grounded Walkthrough (`/Volumes/ReedBreedCC/ofia_ng`)
#### `SHOT-024` | `[D-SCR]` | `08:50–09:16` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] In the left navigation sidebar, click AEC Practice Manager. [beat] You land directly on Studio Overview, which gives Principal Partners an executive snapshot of active projects, open RFIs, pending variations, and uncertified valuations, along with quick links to Recent Studio Projects. Across the top, nine dedicated tabs organize the entire lifecycle from Projects and Stages all the way to Permits and Seals."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec`: Click `AEC Practice Manager` in sidebar (`08:53`), sweep across 9 sub-nav tabs (`09:02`), `135%` zoom on `Recent Studio Projects` & `View all projects →` (`09:10`) |
| **On-Screen Text** | `Route: /erp/admin/aec · Studio Overview` |
| **Audio / SFX** | Cursor click (`08:53`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-007` · `#00B140` (`X:160, Y:110, W:1600, H:900`) · `Z-1` Browser Chrome, `Z-3` Zoom Callout |

#### `SHOT-025` | `[D-SCR]` | `09:16–09:44` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Open the Projects and Stages tab and click New Project to launch a structured workspace. [clear, guiding] Enter the project title, client organization, and site location, then choose either RIBA Plan of Work Stages zero to seven for architectural commissions or Engineering Consultancy Phases one to five for civil and MEP work. Pick your fee model—such as ARCON or COREN percentage of construction cost, lump sum, time and materials, or monthly retainer—and click Create Project and Seed Stages."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/projects`: `New Project` (`09:19`) → Select `RIBA Plan of Work (Stages 0–7)` (`09:28`) → Select `% of Construction Cost (ARCON/COREN)` (`09:35`) → `Create Project & Seed Stages` (`09:41`, `145%` zoom) |
| **On-Screen Text** | `BP-01 · /erp/admin/aec/projects` |
| **Audio / SFX** | Clicks (`09:19`, `09:41`), confirmation chime (`09:42`) |
| **Green-Screen Slot** | `GS-INSET-008` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-026` | `[B-MGFX]` | `09:44–09:54` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[reassuring] Every seeded stage becomes a formal sign-off gate inside the project workspace—[beat] alongside scoped external collaborator invites."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Stage-Gate & Portal Bridge (`Approve Stage + Collaborator Link`) |
| **Visual / Motion Spec** | Stage-gate timeline connects directly to external collaborator invite card |
| **On-Screen Text** | `Stage-Gate Sign-Off & Collaborator Invites` |
| **Audio / SFX** | Soft whoosh (`09:44`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-027` | `[D-SCR]` | `09:54–10:20` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Click into any project workspace to view Stage-Gate Delivery and Sign-Off across every seeded phase. [confident] When a deliverable package is complete and reviewed, the lead partner clicks Approve Stage to unlock the next phase cleanly while preserving a timestamped audit trail. Below that, under External Contractor and Sub-Consultant Portal Link, you can generate a scoped invite token for main contractors or partner consultants in seconds."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/projects/[id]`: `145%` zoom on `Approve Stage` (`10:02`) → Scroll to `External Contractor / Sub-Consultant Portal Link` → `Generate Collaborator Link` (`10:15`) |
| **On-Screen Text** | `BP-01 & BP-07 · /erp/admin/aec/projects/[id]` |
| **Audio / SFX** | Clicks (`10:02`, `10:15`), gate chime (`10:04`) |
| **Green-Screen Slot** | `GS-INSET-009` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-028` | `[B-MGFX]` | `10:20–10:30` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] Next, let's lock down drawing revisions inside the register [beat] so outdated sheets never reach the construction site or trigger costly rework."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`BP-02 · Drawing Register CDE-Lite`) |
| **Visual / Motion Spec** | Animated blueprint grid with `Register → Issue AFC → QR Verify → Transmittal PDF` flow |
| **On-Screen Text** | `Next: Drawing Register (CDE-Lite)` |
| **Audio / SFX** | Clean whoosh (`10:20`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-029` | `[D-SCR]` | `10:30–10:58` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Click the Drawing Register tab to open your studio's single source of truth for technical sheets. [clear, guiding] Enter the drawing number—such as ARC-GF-101—along with the sheet title, discipline, revision code, and file link, then click Add to Drawing Register. Once internal technical review passes, click Issue AFC to stamp the sheet Approved For Construction and generate a live Verify QR link."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/drawings`: Fill `Register Drawing / Sheet` → `Add to Drawing Register` (`10:42`) → Click `Issue AFC` (`10:51`, `150%` zoom on `Verify QR`) |
| **On-Screen Text** | `BP-02 · /erp/admin/aec/drawings` |
| **Audio / SFX** | Clicks (`10:42`, `10:51`), stamp chime (`10:53`) |
| **Green-Screen Slot** | `GS-INSET-010` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-030` | `[D-SCR]` | `10:58–11:24` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Right below the register, open Issue Formal Drawing Transmittal to document every external handover. [beat] Select the recipient name, email, and transmittal purpose—such as For Construction, For Approval, or For Comment—and click Issue Transmittal. Ofia logs the official audit trail with timestamps and lets you export a branded Transmittal PDF immediately for your project archive."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/drawings`: Select `For Construction (AFC)` (`11:06`) → Click `Issue Transmittal` (`11:14`) → `exportTransmittalPdf` (`11:20`, `145%` zoom) |
| **On-Screen Text** | `BP-02 & BP-09 · Formal Drawing Transmittal` |
| **Audio / SFX** | Click (`11:14`), PDF export chime (`11:21`) |
| **Green-Screen Slot** | `GS-INSET-011` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-031` | `[A-HEAD]` | `11:24–11:33` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] With drawings under strict revision control, [warm, conversational] let's open Fees and Variations to protect studio cashflow and stop unbilled scope creep."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut into `SHOT-032` at `11:32.5` |
| **On-Screen Text** | `Commercial Control: Fees & Variations` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-006` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-032` | `[D-SCR]` | `11:33–12:01` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Open the Fees and Variations tab to manage commercial billing from concept through completion. [clear, guiding] Under Add Fee Milestone, enter the stage label and base fee in Naira, then click Add Milestone—Ofia automatically computes seven-point-five percent FIRS VAT and five percent WHT without manual spreadsheet formulas. Click Push to Invoice to sync that milestone straight into Accounting Accounts Receivable, or click Export Fee PDF for client sign-off."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/fees`: `Add Milestone` (`11:41`) → `145%` zoom on `VAT / WHT` columns & `Push to Invoice` (`11:50`) → `Export Fee PDF` (`11:57`) |
| **On-Screen Text** | `BP-03 & BP-09 · /erp/admin/aec/fees` |
| **Audio / SFX** | Clicks (`11:41`, `11:50`), invoice sync ping (`11:52`) |
| **Green-Screen Slot** | `GS-INSET-012` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-033` | `[D-SCR]` | `12:01–12:27` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Just below fee milestones sits Variation Orders for capturing client-requested scope changes before work begins. [beat] Enter the variation title—such as Additional Penthouse Floor—along with the fee delta and schedule impact in days, then click Log VO. Once the principal partner clicks Approve VO, you can export a formal Variation Order PDF for written client approval before studio drafting begins."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/fees`: `Log VO` (`12:12`) → `145%` zoom on `Approve VO` (`12:19`) → `exportVariationOrderPdf` (`12:24`) |
| **On-Screen Text** | `BP-04 & BP-09 · Variation Orders` |
| **Audio / SFX** | Clicks (`12:12`, `12:19`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-013` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-034` | `[B-MGFX]` | `12:27–12:37` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[encouraging] Next, let's connect daily studio hours and site expenses [beat] directly into real-time project profitability."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`BP-05 · Timesheets & Project P&L`) |
| **Visual / Motion Spec** | `Timesheets + Reimbursable Expenses → Real-Time Project P&L` |
| **On-Screen Text** | `Next: Timesheets & Real-Time P&L` |
| **Audio / SFX** | Clean whoosh (`12:27`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-035` | `[D-SCR]` | `12:37–13:05` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Open Timesheets and P&L to inspect studio capacity and project margins in real time. [confident] At the top, Real-Time Project P&L compares billed fees against staff time costs and reimbursable expenses per project, complete with a Studio P&L PDF export for partner reviews. Below it, under Project Timesheets, staff log hours by deliverable task and managers approve them with a single checkmark."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/utilization`: `140%` zoom on `Real-Time Project P&L` & `exportStudioPnlPdf` (`12:44`) → `Log Hours` & approve checkmark (`12:57`) |
| **On-Screen Text** | `BP-05 & BP-09 · /erp/admin/aec/utilization` |
| **Audio / SFX** | Clicks (`12:44`, `12:57`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-014` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-036` | `[D-SCR]` | `13:05–13:31` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Beside timesheets, Reimbursable Site and Project Expenses tracks real field costs—Site Travel, A1 and A0 Plotting, Site Survey, Concrete or Soil Lab Tests, and Permit Processing—so nothing gets absorbed silently. [clear, guiding] Enter the receipt description and amount, click Log Expense, and finance clicks AP to push that approved reimbursement straight into Accounts Payable."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/utilization`: Open category dropdown (`13:11`) → `Log Expense` (`13:21`) → `145%` zoom on `AP` button (`13:27`) |
| **On-Screen Text** | `BP-05 · Reimbursable Expenses → AP` |
| **Audio / SFX** | Clicks (`13:21`, `13:27`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-015` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-037` | `[B-MGFX]` | `13:31–13:41` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Now let's step onto the active construction site [beat] and inspect how Ofia manages field logs and contractor valuations."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`BP-06 · Site Supervision & Contractor IPCs`) |
| **Visual / Motion Spec** | Split graphic: `5 Site Logs (RFIs, Submittals, AI/EI, Snags)` → `2-Step IPC Certification` |
| **On-Screen Text** | `Next: Site Supervision & Contractor IPCs` |
| **Audio / SFX** | Soft whoosh (`13:31`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-038` | `[D-SCR]` | `13:41–14:11` (`30.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Open Site Supervision to work across five dedicated field tabs: Site Reports, RFIs, Submittals, AI and EI, and Snag List. [beat] Each site inspection logs headcount, weather conditions, and a downloadable Site Report PDF, while every technical query, shop drawing submittal, Architect or Engineer Instruction, and handover defect snag stays permanently indexed by project code and date."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/site`: Sweep all 5 inner tabs (`13:44–13:54`) → `Log` Site Report & `exportSiteReportPdf` (`13:59`, `140%` zoom) → Show `Snag List` (`14:07`) |
| **On-Screen Text** | `BP-06 & BP-09 · /erp/admin/aec/site` |
| **Audio / SFX** | Tab clicks (`13:45–13:54`), PDF chime (`14:01`) |
| **Green-Screen Slot** | `GS-INSET-016` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-039` | `[A-HEAD]` | `14:11–14:20` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] When a main contractor submits a valuation claim, [firm] Ofia replaces messy spreadsheet math with a strict two-step certification workbench."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut into `SHOT-040` at `14:19.5` |
| **On-Screen Text** | `QS Certification: Contractor IPCs` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-007` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-040` | `[D-SCR]` | `14:20–14:50` (`30.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Open Contractor IPCs to review incoming payment claims without spreadsheet errors. [clear, guiding] Log the main contractor name, gross cumulative valuation, and previously certified amount, then click Submit—Ofia automatically calculates retention deducted, advance recovery, VAT, WHT, and net payable. Next, the quantity surveyor clicks QS Verify, the lead consultant clicks Certify IPC, and you export the signed IPC Certificate PDF for payment."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/ipcs`: `Submit` (`14:29`) → `145%` zoom on `QS Verify` (`14:38`) → `Certify IPC` (`14:43`) → `exportIpcCertificatePdf` (`14:47`) |
| **On-Screen Text** | `BP-06 & BP-09 · /erp/admin/aec/ipcs` |
| **Audio / SFX** | Clicks (`14:38`, `14:43`), certification chime (`14:45`) |
| **Green-Screen Slot** | `GS-INSET-017` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-041` | `[D-SCR]` | `14:50–15:18` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Now open Sub-Consultants to coordinate external engineering and surveying partners cleanly. [beat] Here, you onboard structural, MEP, quantity surveying, or geotechnical partner firms with their agreed consortium fee and scope. Whenever a partner logs a bill tied to a deliverable milestone, a technical lead clicks Verify first—and only then can finance click Push AP to move it into Accounts Payable."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/consultants`: `Add Sub-Consultant` (`14:56`) → `Log Sub-Consultant Bill` (`15:04`) → `150%` zoom on `Verify` & `Push AP` (`15:12`) |
| **On-Screen Text** | `BP-07 · /erp/admin/aec/consultants` |
| **Audio / SFX** | Clicks (`15:04`, `15:12`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-018` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-042` | `[B-MGFX]` | `15:18–15:28` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Let's also see what external contractors experience inside their scoped portal—[beat] and how your firm tracks statutory compliance."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`External Portal & Statutory Permits`) |
| **Visual / Motion Spec** | Split graphic: `Collaborator Portal` + `Permits & Seals` |
| **On-Screen Text** | `External Portal & Statutory Compliance` |
| **Audio / SFX** | Soft whoosh (`15:18`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-043` | `[D-SCR]` | `15:28–15:54` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] When an external contractor opens their magic-link workspace, they see only that single project. [reassuring] They can Submit RFI, Send Submittal for shop drawings and material samples, or Claim IPC directly for QS verification—without ever touching your internal studio P&L or other client projects."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/aec/collaborate/[token]`: `Submit RFI` (`15:35`) → `Send Submittal` (`15:42`) → `Claim IPC` (`15:48`, `145%` zoom) |
| **On-Screen Text** | `BP-07 · Scoped Collaborator Portal` |
| **Audio / SFX** | Clicks (`15:35`, `15:48`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-019` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-044` | `[D-SCR]` | `15:54–16:22` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] Finally, open Permits and Seals to keep statutory approvals and professional credentials audit-ready across every commission. [clear, guiding] At the top, Project Statutory Approvals tracks LASPPPA, LASBCA, or FCDA building permits with reference numbers and expiry dates. Below it, your ARCON, COREN, NSE, NIQS, and Professional Indemnity Insurance register logs every partner's license number, seal code, and renewal date."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/compliance`: `Register Permit` (`16:02`) → Scroll to `ARCON / COREN / NSE / NIQS & PII Register` → `Add License / PII` (`16:14`, `145%` zoom) |
| **On-Screen Text** | `BP-08 · /erp/admin/aec/compliance` |
| **Audio / SFX** | Clicks (`16:02`, `16:14`), shield chime (`16:19`) |
| **Green-Screen Slot** | `GS-INSET-020` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-045` | `[B-MGFX]` | `16:22–16:50` (`28.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] Notice how every piece connects in one closed loop: [beat] stage gates govern drawings, drawings govern site logs and variations, variations feed milestone billing, and timesheets plus expenses reveal live project profitability—backed by statutory compliance and partner seal tracking from day one to final handover."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 Closed-Loop System Diagram (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | Circular 6-node loop lights up clockwise (`Stages → CDE → Site/IPCs → Fees/VOs → P&L → Permits & Seals`) |
| **On-Screen Text** | `One Connected Operating Loop for AEC Studios` |
| **Audio / SFX** | Subtle ascending chime (`16:24–16:46`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

---

### Part 4: Tutorials — User "How-to" FAQ Narration
#### `SHOT-046` | `[B-MGFX]` | `16:50–16:57` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Once your studio uses these screens every day, ten practical questions always come up. [curious] First: How do I convert a won CRM deal into an AEC project without retyping client details?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 01`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q1` badge |
| **On-Screen Text** | `Q1: How do I convert a won CRM deal into a project?` |
| **Audio / SFX** | Soft pop SFX (`16:51`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-047` | `[D-SCR]` | `16:57–17:19` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] On the Projects and Stages page, click the secondary button Convert CRM Deal instead of New Project. [beat] Paste the Deal ID, choose your RIBA or Engineering stage template and fee model, and click Create Project and Seed Stages—your client name, brief, and contract value carry over automatically without retyping."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/projects`: Click `Convert CRM Deal` (`17:00`, `145%` zoom) → Enter `deal_...` → `Create Project & Seed Stages` (`17:13`) |
| **On-Screen Text** | `FAQ 01 · Convert CRM Deal` |
| **Audio / SFX** | Clicks (`17:00`, `17:13`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-021` · `#00B140` (`X:696, Y:162, W:1152, H:648`) · `Z-3` Left Steps |

#### `SHOT-048` | `[B-MGFX]` | `17:19–17:26` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Second: How do site engineers verify that a printed drawing sheet is the latest Approved For Construction version?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 02`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q2` badge |
| **On-Screen Text** | `Q2: How do I verify a printed drawing's AFC status on site?` |
| **Audio / SFX** | Soft pop SFX (`17:19`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-049` | `[D-SCR]` | `17:26–17:48` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] Every AFC sheet stamped in the Drawing Register generates a unique, public Verify QR link tied directly to that exact revision. [clear, guiding] Scanning that code on site with any smartphone opens a live verification card showing the drawing number, revision code, and AFC status—so site supervisors confirm sheet currency in seconds with no ERP login required."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/aec/verify/[qrToken]`: Click `Verify QR` (`17:29`) → Public verification card loads (`145%` zoom on `AFC` badge & revision `C01`, `17:39`) |
| **On-Screen Text** | `FAQ 02 · Public QR Drawing Verification` |
| **Audio / SFX** | Verification chime (`17:39`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-022` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-050` | `[B-MGFX]` | `17:48–17:55` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Third: How do external contractors submit RFIs or IPC claims without seeing my studio's private P&L?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 03`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q3` badge |
| **On-Screen Text** | `Q3: How do contractors collaborate without full ERP access?` |
| **Audio / SFX** | Soft pop SFX (`17:48`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-051` | `[D-SCR]` | `17:55–18:17` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Inside any project workspace, enter the partner firm name and email and click Generate Collaborator Link to create a scoped invite token. [reassuring] External contractors open that private portal link and can only Submit RFI, Send Submittal, or Claim IPC for that single project—keeping your internal studio ledgers and other client accounts completely hidden."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/projects/[id]` → `/aec/collaborate/[token]`: `Generate Collaborator Link` (`17:59`) → Collaborator Portal (`18:07`, `140%` zoom on `Submit RFI` / `Claim IPC`) |
| **On-Screen Text** | `FAQ 03 · Scoped External Collaborator Portal` |
| **Audio / SFX** | Link copy click (`18:01`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-023` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-052` | `[B-MGFX]` | `18:17–18:24` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Fourth: How do I let junior architects log billable hours without giving them access to partner fees or P&L?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 04`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q4` badge |
| **On-Screen Text** | `Q4: How do staff log hours without seeing studio P&L?` |
| **Audio / SFX** | Soft pop SFX (`18:17`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-053` | `[D-SCR]` | `18:24–18:46` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Staff with the employee role land directly on their own Project Timesheets view, where they only see assigned projects, Submit Hours, and My Logged Hours without commercial clutter. [firm] Meanwhile, studio accountants access Fees, IPCs, Consultants, and Utilization—keeping role boundaries tight across every project and protecting sensitive partner margin data."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/employee/aec`: Show `Submit Hours` & `My Logged Hours` (`18:28`); left panel shows RBAC matrix (`Employee` vs `Accountant` vs `Partner`) |
| **On-Screen Text** | `FAQ 04 · Role-Based Timesheets & Access` |
| **Audio / SFX** | Click (`18:32`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-024` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-054` | `[B-MGFX]` | `18:46–18:53` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Fifth: How do I prevent accounts from paying a sub-consultant before their engineering deliverable is verified?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 05`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q5` badge |
| **On-Screen Text** | `Q5: How do I gate sub-consultant bills on deliverables?` |
| **Audio / SFX** | Soft pop SFX (`18:46`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-055` | `[D-SCR]` | `18:53–19:15` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] On the Sub-Consultants page, every logged partner bill requires an explicit deliverable milestone before submission. [clear, guiding] A technical lead clicks Verify first to confirm the engineering or survey deliverable landed cleanly, and only then does finance unlock Push AP to post the bill into Accounts Payable for scheduled settlement."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/consultants`: `150%` zoom on `Verify` button (`19:00`) → `Push AP` button (`19:08`) |
| **On-Screen Text** | `FAQ 05 · Verify → Push AP` |
| **Audio / SFX** | Two-step click (`19:00`, `19:08`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-025` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-056` | `[B-MGFX]` | `19:15–19:22` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Sixth: How do I export clean, client-ready PDF documents for proposals, transmittals, site reports, and IPCs?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 06`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q6` badge |
| **On-Screen Text** | `Q6: How do I export branded AEC PDF documents?` |
| **Audio / SFX** | Soft pop SFX (`19:15`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-057` | `[D-SCR]` | `19:22–19:44` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] Every commercial and field register includes a direct PDF export button—[brisk, instructional] Export Fee PDF, Variation Order PDF, Transmittal PDF, Site Report PDF, Studio P&L PDF, and IPC Certificate PDF—formatted cleanly with project codes, approval timestamps, and full tax breakdowns ready for immediate client or contractor sign-off."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Montage of `Export Fee PDF` (`/fees`), `exportTransmittalPdf` (`/drawings`), and `exportIpcCertificatePdf` (`/ipcs`) (`145%` zoom) |
| **On-Screen Text** | `FAQ 06 · 6 Built-In AEC PDF Exports` |
| **Audio / SFX** | Export chime (`19:33`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-026` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-058` | `[B-MGFX]` | `19:44–19:51` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Seventh: How do I track reimbursable site expenses like A1 plotting or soil lab tests without losing receipts?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 07`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q7` badge |
| **On-Screen Text** | `Q7: How do I log & sync reimbursable site expenses?` |
| **Audio / SFX** | Soft pop SFX (`19:44`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-059` | `[D-SCR]` | `19:51–20:13` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Under Reimbursable Site and Project Expenses on the Timesheets and P&L page, pick the expense type—such as A1/A0 Plotting or Concrete/Soil Lab Test—[beat] enter the receipt description and exact Naira amount, click Log Expense, and then click AP to sync that approved reimbursement straight into Accounts Payable."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/utilization`: Select `A1/A0 Plotting` (`19:56`) → `Log Expense` (`20:04`) → `AP` (`20:09`, `145%` zoom) |
| **On-Screen Text** | `FAQ 07 · Reimbursable Expenses → AP` |
| **Audio / SFX** | Clicks (`20:04`, `20:09`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-027` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-060` | `[B-MGFX]` | `20:13–20:20` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Eighth: How do I choose the right stage framework and fee model when setting up a new project?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 08`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q8` badge |
| **On-Screen Text** | `Q8: RIBA Stages vs Engineering Phases & Fee Models` |
| **Audio / SFX** | Soft pop SFX (`20:13`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-061` | `[D-SCR]` | `20:20–20:42` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] In the New Project modal on Projects and Stages, pick RIBA Plan of Work Stages zero to seven for building architecture, or Engineering Consultancy Phases one to five for civil and MEP briefs. [confident] Then match your commercial contract to ARCON or COREN percentage of construction cost, Lump Sum Fixed Fee, Time and Materials, or Monthly Retainer."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/projects`: Open `New Project` → Show stage template & fee model dropdowns (`20:24–20:38`, `145%` zoom) |
| **On-Screen Text** | `FAQ 08 · Stage Frameworks & Fee Models` |
| **Audio / SFX** | Dropdown clicks (`20:26`, `20:34`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-028` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-062` | `[B-MGFX]` | `20:42–20:49` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Ninth: How do I keep RFIs, submittals, instructions, and snag defects organized across multiple active sites?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 09`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q9` badge |
| **On-Screen Text** | `Q9: How do I organize RFIs, Submittals, AI/EI & Snags?` |
| **Audio / SFX** | Soft pop SFX (`20:42`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-063` | `[D-SCR]` | `20:49–21:11` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Use the project selector at the top of Site Supervision to filter every register by project code across active sites. [clear, guiding] Log technical queries under RFIs, shop drawings under Submittals, formal site directives under AI and EI, and handover defects under Snag List—every entry stays timestamped, assigned, and searchable."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/site`: Select project (`20:52`) → Switch across `RFIs`, `Submittals`, `AI / EI`, `Snag List` (`20:57–21:08`, `140%` zoom) |
| **On-Screen Text** | `FAQ 09 · Project-Filtered Site Registers` |
| **Audio / SFX** | Tab clicks (`20:57–21:08`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-029` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-064` | `[B-MGFX]` | `21:11–21:18` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] And tenth: How do I monitor LASPPPA or LASBCA site permits alongside partner ARCON, COREN, and PII renewals?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 10`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q10` badge |
| **On-Screen Text** | `Q10: How do I track Permits, Seals & PII Renewals?` |
| **Audio / SFX** | Soft pop SFX (`21:11`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-065` | `[D-SCR]` | `21:18–21:40` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] On the Permits and Seals page, register each building permit with its issuing authority—such as LASPPPA, LASBCA, or FCDA—alongside its reference number and expiry date. [reassuring] Right below, log every ARCON, COREN, NSE, NIQS, or PII policy number and seal code so studio renewals never slip past deadline."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/erp/admin/aec/compliance`: `Register Permit` (`21:22`) → `Add License / PII` (`21:31`, `145%` zoom on seal code & expiry) |
| **On-Screen Text** | `FAQ 10 · Statutory Permits & Seals` |
| **Audio / SFX** | Clicks (`21:22`, `21:31`), shield chime (`21:37`) |
| **Green-Screen Slot** | `GS-INSET-030` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

---

### Closing Bridge & Campaign CTA
#### `SHOT-066` | `[A-HEAD]` | `21:40–21:50` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[warm smile] You now have a complete blueprint for stage-gated AEC projects, QR-verified drawings, VAT and WHT billing, and live studio P&L. [encouraging] Join us next time as we break down another core workflow inside Ofia."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU closing (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean closing title card top-right (`Z-3`): `Ofia ERP · AEC Practice Manager` |
| **On-Screen Text** | `Ofia ERP · Built for Profitable AEC Practices` |
| **Audio / SFX** | Warm closing chord (`-22 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-008` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

`[COURSE-CUT-IN: Monthly Campaign Offer]`
#### `SHOT-067` | `[B-MGFX]` | `21:50–22:00` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] Book your live AEC Practice Manager walkthrough today at ofia.ng/book."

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
| `GS-INSET-002` | `SHOT-004` | `01:02–01:30` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140`; `Z-3` Metric Callout | Media Curation |
| `GS-FULL-002` | `SHOT-006` | `01:58–02:08` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-003` | `SHOT-007` | `02:08–02:34` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140`; `Z-3` Resignation Tag | Media Curation |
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
| `GS-INSET-019` | `SHOT-043` | `15:28–15:54` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Portal Scope | Screen Capture |
| `GS-INSET-020` | `SHOT-044` | `15:54–16:22` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-021` | `SHOT-047` | `16:57–17:19` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Steps | Screen Capture |
| `GS-INSET-022` | `SHOT-049` | `17:26–17:48` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-023` | `SHOT-051` | `17:55–18:17` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Callout | Screen Capture |
| `GS-INSET-024` | `SHOT-053` | `18:24–18:46` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left RBAC Matrix | Screen Capture |
| `GS-INSET-025` | `SHOT-055` | `18:53–19:15` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-026` | `SHOT-057` | `19:22–19:44` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-027` | `SHOT-059` | `19:51–20:13` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Steps | Screen Capture |
| `GS-INSET-028` | `SHOT-061` | `20:20–20:42` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Matrix | Screen Capture |
| `GS-INSET-029` | `SHOT-063` | `20:49–21:11` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-030` | `SHOT-065` | `21:18–21:40` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Checklist | Screen Capture |
| `GS-FULL-008` | `SHOT-066` | `21:40–21:50` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140`; `Z-3` Closing Badge | Studio / Talent |

### 3.2 Screen Recording Capture Sheet (`1920×1080`, 60fps)
| Capture ID | Shot IDs | Route | Seed Data & Pre-State | Cursor Waypoints & Zoom Cues |
| :--- | :--- | :--- | :--- | :--- |
| `CAP-01` | `SHOT-024` | `/erp/admin/aec` | Tenant `coastal-arch-demo`, 3 active AEC projects | Click `AEC Practice Manager` → Sweep 9 top tabs → Zoom `135%` on `Recent Studio Projects` |
| `CAP-02` | `SHOT-025`, `SHOT-027`, `SHOT-047`, `SHOT-051`, `SHOT-061` | `/erp/admin/aec/projects`, `/erp/admin/aec/projects/[id]` | Project `Harbour Mixed-Use Tower`; CRM deal `deal_harbour_01` | `New Project` → `RIBA Plan of Work (Stages 0–7)` → `Create Project & Seed Stages` → `Approve Stage` (`145%` zoom) → `Convert CRM Deal` → `Generate Collaborator Link` |
| `CAP-03` | `SHOT-029`, `SHOT-030`, `SHOT-049`, `SHOT-057` | `/erp/admin/aec/drawings`, `/aec/verify/[qrToken]` | Drawing `ARC-GF-101` Rev `C01` | `Add to Drawing Register` → `Issue AFC` (`150%` zoom) → `Verify QR` → `Issue Transmittal` → `exportTransmittalPdf` |
| `CAP-04` | `SHOT-032`, `SHOT-033`, `SHOT-057` | `/erp/admin/aec/fees` | Milestone `Stage 3 Technical Design` (`₦12,500,000`), VO `Additional Penthouse Floor` | `Add Milestone` → Zoom `145%` on `VAT/WHT` & `Push to Invoice` → `Export Fee PDF` → `Log VO` → `Approve VO` |
| `CAP-05` | `SHOT-035`, `SHOT-036`, `SHOT-053`, `SHOT-059` | `/erp/admin/aec/utilization`, `/erp/employee/aec` | Staff timesheet entries + `A1/A0 Plotting` expense | Zoom `140%` on `Real-Time Project P&L` → `exportStudioPnlPdf` → Approve timesheet → `Log Expense` → `AP`; switch to `/erp/employee/aec` (`Submit Hours`, `My Logged Hours`) |
| `CAP-06` | `SHOT-038`, `SHOT-040`, `SHOT-057`, `SHOT-063` | `/erp/admin/aec/site`, `/erp/admin/aec/ipcs` | Main Contractor `Apex Civil Ltd`, IPC `#04` (`submitted`) | Click 5 tabs on `/site` → `exportSiteReportPdf` → Open `/ipcs` → Zoom `145%` on `QS Verify` → `Certify IPC` → `exportIpcCertificatePdf` |
| `CAP-07` | `SHOT-041`, `SHOT-043`, `SHOT-044`, `SHOT-055`, `SHOT-065` | `/erp/admin/aec/consultants`, `/erp/admin/aec/compliance`, `/aec/collaborate/[token]` | Sub-Consultant `Prime MEP Associates`; LASPPPA permit + ARCON seal | Zoom `150%` on `Verify` → `Push AP`; switch to `/compliance` (`Register Permit`, `Add License / PII`); open `/aec/collaborate/[token]` (`Submit RFI`, `Send Submittal`, `Claim IPC`) |

### 3.3 Motion Graphics & Infographic Pack (`16:9` `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · `Dropa`)
| MGFX ID | Shot ID | Duration | Visual Layout & Kinetic Text (≤ 12 words) |
| :--- | :--- | :--- | :--- |
| `MGFX-01` | `SHOT-003` | `28.0s` | Timeline: `March 2, 1959 · Built Before Design Freeze` |
| `MGFX-02` | `SHOT-005` | `28.0s` | Rework diagram: `2,194 Precast Ribs · Podium Demolished & Rebuilt` |
| `MGFX-03` | `SHOT-008` | `26.0s` | Cost chart: `AU$7M → AU$102M · 10 Years Late` |
| `MGFX-04` | `SHOT-010` | `36.0s` | Four leakage cards: `Modern Studio Leaks Mirror Megaproject Traps` |
| `MGFX-05` | `SHOT-012` | `26.0s` | `PRO · Stage-Gated RIBA / Engineering Setup` |
| `MGFX-06` | `SHOT-013` | `26.0s` | `CON · Avoid Rework → QR-Verified AFC` |
| `MGFX-07` | `SHOT-015` | `26.0s` | `PRO · Milestone Fees + VAT/WHT → AR Sync` |
| `MGFX-08` | `SHOT-016` | `26.0s` | `CON · Stop Scope Creep → Formal VO First` |
| `MGFX-09` | `SHOT-018` | `26.0s` | `CON · Two-Step QS-Verified IPCs` |
| `MGFX-10` | `SHOT-019` | `26.0s` | `PRO · Scoped External Collaborator Portals` |
| `MGFX-11` | `SHOT-021` | `26.0s` | `PRO · 6 Branded Audit-Ready PDF Exports` |
| `MGFX-12` | `SHOT-022` | `25.0s` | `CON · Role-Based Workspace Governance` |
| `MGFX-13` | `SHOT-026` | `10.0s` | `Stage-Gate Sign-Off & Collaborator Invites` |
| `MGFX-14` | `SHOT-028` | `10.0s` | `Next: Drawing Register (CDE-Lite)` |
| `MGFX-15` | `SHOT-034` | `10.0s` | `Next: Timesheets & Real-Time P&L` |
| `MGFX-16` | `SHOT-037` | `10.0s` | `Next: Site Supervision & Contractor IPCs` |
| `MGFX-17` | `SHOT-042` | `10.0s` | `External Portal & Statutory Compliance` |
| `MGFX-18` | `SHOT-045` | `28.0s` | Closed-loop diagram: `One Connected Operating Loop for AEC Studios` |
| `MGFX-19` | `SHOT-046` | `7.0s` | `Q1: How do I convert a won CRM deal into a project?` |
| `MGFX-20` | `SHOT-048` | `7.0s` | `Q2: How do I verify a printed drawing's AFC status on site?` |
| `MGFX-21` | `SHOT-050` | `7.0s` | `Q3: How do contractors collaborate without full ERP access?` |
| `MGFX-22` | `SHOT-052` | `7.0s` | `Q4: How do staff log hours without seeing studio P&L?` |
| `MGFX-23` | `SHOT-054` | `7.0s` | `Q5: How do I gate sub-consultant bills on deliverables?` |
| `MGFX-24` | `SHOT-056` | `7.0s` | `Q6: How do I export branded AEC PDF documents?` |
| `MGFX-25` | `SHOT-058` | `7.0s` | `Q7: How do I log & sync reimbursable site expenses?` |
| `MGFX-26` | `SHOT-060` | `7.0s` | `Q8: RIBA Stages vs Engineering Phases & Fee Models` |
| `MGFX-27` | `SHOT-062` | `7.0s` | `Q9: How do I organize RFIs, Submittals, AI/EI & Snags?` |
| `MGFX-28` | `SHOT-064` | `7.0s` | `Q10: How do I track Permits, Seals & PII Renewals?` |
| `MGFX-29` | `SHOT-067` | `10.0s` | End-card CTA: `https://www.ofia.ng/book` |

### 3.4 Image Spotlight Curated Asset Log (`IMG-02`, `IMG-06`)
| Asset ID | Shot ID | Subject & Caption Brief (Zero Unsplash / Zero Logos) | Status |
| :--- | :--- | :--- | :--- |
| `IMG-SPOT-01` | `SHOT-002` | Archival photograph of Danish architect Jørn Utzon with his 1957 Sydney Opera House concept model (`Jan 1957 · AU$7M Estimate · Target: Jan 1963`) | Pending → `GS-INSET-001` |
| `IMG-SPOT-02` | `SHOT-004` | Archival photograph of Ove Arup & Partners engineers inspecting spherical precast concrete roof ribs at Bennelong Point (`Ove Arup & Partners · 12 Roof Revisions`) | Pending → `GS-INSET-002` |
| `IMG-SPOT-03` | `SHOT-007` | Archival photograph of Sydney Opera House Stage III interior construction after Utzon's resignation (`Feb 1966 · Utzon Resigns After Fees Withheld`) | Pending → `GS-INSET-003` |
| `IMG-SPOT-04` | `SHOT-009` | Real-world photograph of the completed Sydney Opera House at Bennelong Point (`UNESCO Heritage · Textbook Governance Lesson`) | Pending → `GS-INSET-004` |
| `IMG-SPOT-05` | `SHOT-017` | Real-world architectural and engineering studio team collaborating over drawings and laptops (`PRO · Project-Coded Hours & Expenses`) | Pending → `GS-INSET-005` |
| `IMG-SPOT-06` | `SHOT-020` | Real-world construction site compliance inspection with stamped statutory approvals (`CON · Centralized Permits & Seals`) | Pending → `GS-INSET-006` |

### 3.5 Course Compilation & LMS Packaging Notes
* **Evergreen Course Splice**: Trim `[COURSE-CUT-IN]` to `[COURSE-CUT-OUT]` (`SHOT-067`, `21:50–22:00`).
* **LMS Lesson Summary**:
  - Seed RIBA or Engineering project stages from scratch or directly from won CRM deals on `/erp/admin/aec/projects`.
  - Lock site drawings behind `Issue AFC`, QR verification (`/aec/verify/[qrToken]`), and formal PDF transmittals.
  - Automate FIRS 7.5% VAT and 5% WHT fee schedules, Variation Orders, and AR invoice sync on `/erp/admin/aec/fees`.
  - Enforce real-time studio P&L, reimbursable expenses to AP, two-step QS-verified IPCs, scoped collaborator links, LASPPPA/LASBCA/ARCON/COREN compliance, and 6 branded PDF exports.
* **Comprehension Check (3 Questions)**:
  1. Which Ofia AEC action generates a public QR verification link for site teams? — **Answer:** `Issue AFC` on `/erp/admin/aec/drawings`
  2. What two-step sequence certifies a contractor valuation on `/erp/admin/aec/ipcs`? — **Answer:** `QS Verify` followed by `Certify IPC`
  3. Which button must be clicked before finance can `Push AP` on a sub-consultant bill? — **Answer:** `Verify` (deliverable gate on `/erp/admin/aec/consultants`)

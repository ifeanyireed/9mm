# ResultsPro & CampusPro: Complete Digital School Operating System — Monthly Campaign Demo & Course Module 01

## 0. Course & Production Metadata

| Field | Value |
| :--- | :--- |
| **Course Title** | ResultsPro & CampusPro School OS Mastery |
| **Brand / Track** | ResultsPro.ng (Studio Ochre & Walnut Palette: `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · `Dropa`) |
| **Visual Reference** | `Woman_recording_software_product…_ca882dcd_2K.jpg` (`2688×1512`, Grace Jude studio look) |
| **Expression Marker Key** | `[tone]`, `[pacing]`, `[on-camera]` cues inline in monologues (excluded from spoken WPM) |
| **Module Number** | Module 01 |
| **Campaign Month & Demo Focus** | Month 01 — Complete Digital School Operating System (School Proprietors & Administrators): Results Processing, Academic Administration, School Oversight & All 21 CampusPro Submodules |
| **Historical Case Study (`HIST-01`)** | Marva Collins & Westside Preparatory School (Chicago, 1975–2008) — $5,000 Teacher Pension Launch, Four Initial Students, 1979 CBS *60 Minutes* Acclaim & 2008 Closure (Public Historical Record: Encyclopaedia Britannica, Time, BlackPast) |
| **Prerequisites** | None (Foundational School Operating System) |
| **Learning Outcomes** | 1. Unify multi-campus school oversight from Principal Pulse and the Multi-Campus Switcher · 2. Operate all 21 CampusPro administrative submodules across academics, bursary, safety, student welfare, and Voice AI · 3. Process exam scores end-to-end with ResultsPro Marksheet OCR, Result Audit, AI Remarks, Official Broadsheets, and Scratch Card PINs · 4. Sync official CampusPro exam ledgers directly with ResultsPro and parent/student/teacher portals |
| **Format & Aspect Ratio** | 16:9 Landscape Only (`1920×1080`, 30fps master / 60fps UI capture) |
| **Target Runtime & Word Count** | `23:40` (`1,420.0s`, ~3,100 spoken words at ~131 WPM) |
| **Target Project Repo** | `/Volumes/ReedBreedCC/resultspro-suite` |
| **Repo Branch / Snapshot** | `dev` (`1c90da12`) |
| **Presenter** | Grace Jude (Enterprise Growth Lead) |
| **Author & Status** | `@Ifeanyi Felix` · Ready for Production |

---

## 1. Repo Feature Inventory & Part 2 → Part 3 Traceability Matrix

### 1.1 Verified Repo Feature Inventory (`/Volumes/ReedBreedCC/resultspro-suite`)

| Module / Feature | Route | Exact UI Labels & Controls | Repo Source File |
| :--- | :--- | :--- | :--- |
| **Principal Pulse & Multi-Campus Switcher** | `/admin`, `/admin/pulse`, `/admin/campus-os` | Executive KPIs (Revenue MTD, Enrollment, Academic Health, Parent Logins, Staff Availability, Bursary Collection), Multi-Campus Switcher (`All Campuses` or branch), `CampusBranchModal` (`create`/`edit`/`promote primary`/`delete`) | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/layout.tsx`, `CampusBranchModal.tsx` |
| **01 · Academic Operations Hub** | `/admin/campus-os/academic` | Sub-tabs `overview`, `session` (`AcademicSessionManager`), `classes` (`ClassManager`), `subjects` (`SubjectManager`, `Export CSV`), `assigned-tutors` (`TutorAssignmentManager`), `timetable` (`TimetableManager`, `Auto-Generate Timetable`, `Print Timetable`) | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/academic/page.tsx`, `service_campuspro/handlers/classes.go`, `subjects.go`, `timetable.go` |
| **02 · Attendance & Biometrics** | `/admin/campus-os/attendance` | Sub-tabs `live`, `staff`, `students`, `biometrics`; gate turnstile clock-in/out, punctuality policy modal, parent SMS arrival/departure alerts | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/attendance/page.tsx`, `AttendanceManager.tsx`, `service_campuspro/handlers/attendance.go` |
| **03 · Staff & Faculty HR** | `/admin/campus-os/staff` | Filters (`cadre`, `department`, `status`, `search`), onboard/edit/remove staff, teaching credentials & payroll readiness | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/staff/page.tsx`, `StaffManager.tsx`, `service_campuspro/handlers/staff.go` |
| **04 · Students Directory & Roster** | `/admin/campus-os/students` | Filterable roster (`class`, `arm`, `search`), enroll/unenroll students into class arms, permanent digital dossiers | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/students/page.tsx`, `StudentManager.tsx`, `service_campuspro/handlers/classes.go` |
| **05 · Parents & Guardians CRM** | `/admin/campus-os/parents` | Filters (`fee_status`, `relationship_type`, `status`), `Linked Student Wards` modal, `PTA Broadcast`, `Export Directory CSV` | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/parents/page.tsx`, `ParentManager.tsx`, `service_campuspro/handlers/parents.go` |
| **06 · Financials & Institutional Bursary** | `/admin/campus-os/financials` | Sub-tabs `overview`, `structures`, `invoices`, `payments`, `debtors`; `Bulk Generate Class Arm Invoices`, `Record Payment`, `Print Official Bursary Receipt & Exam Gate Clearance Card`, Voice AI fee-reminder trigger | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/financials/page.tsx`, `FinancialsManager.tsx`, `service_campuspro/handlers/financials.go` |
| **07 · Library & Media Resource Center** | `/admin/campus-os/library` | Sub-tabs `catalog`, `circulation`; ISBN cataloging, student/staff book loans, overdue tracking, student reservations | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/library/page.tsx`, `LibraryManager.tsx`, `service_campuspro/handlers/campus_ops.go` |
| **08 · Inventory & Procurement** | `/admin/campus-os/inventory` | Sub-tabs `overview`, `catalog`, `movements`, `procurement`, `vendors`; SKU stock movements, `Purchase Orders`, supplier registry, teacher supply requisitions | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/inventory/page.tsx`, `InventoryManager.tsx`, `service_campuspro/handlers/inventory.go` |
| **09 · Transportation & Fleet** | `/admin/campus-os/transportation` | Sub-tabs `routes`, `manifest`; bus route corridors, pupil rider manifests, live GPS parent proximity alerts | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/transportation/page.tsx`, `TransportManager.tsx`, `service_campuspro/handlers/transport.go` |
| **10 · Admissions & Enrollment Pipeline** | `/admin/campus-os/admission` | Sub-tabs `overview`, `inquiries`, `applications`, `tours_cbt`, `pipeline`; inquiry → tour → CBT score → `Issue Offer` → `Enroll Student`, Voice AI follow-up | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/admission/page.tsx`, `AdmissionsManager.tsx`, `service_campuspro/handlers/admissions.go` |
| **11 · Messaging & Circulars** | `/admin/campus-os/messaging` | Sub-tabs `broadcasts`, `compose`, `inbox`; `PORTAL`/`SMS`/`EMAIL`/`PUSH` broadcasts with dynamic merge tags, 2-way inbox | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/messaging/page.tsx`, `MessagingManager.tsx`, `service_campuspro/handlers/campus_ops.go` |
| **12 · Clinic & Infirmary** | `/admin/campus-os/clinic` | Sub-tabs `overview`, `visits`, `passports`, `medications`; triage intake, medical passports, Medication Administration Record (MAR), `Print Clinical Consultation Slip` | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/clinic/page.tsx`, `ClinicManager.tsx`, `service_campuspro/handlers/clinic.go` |
| **13 · Hostel & Exeat** | `/admin/campus-os/hostel` | Sub-tabs `overview`, `allocations`, `exeats`, `rollcalls`; bed allocations, `Approve Exeat`, `Gate Checkout/Checkin`, `Print Official Digital Exeat Gate Pass` | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/hostel/page.tsx`, `HostelManager.tsx`, `service_campuspro/handlers/hostel.go` |
| **14 · Security & Gate Safeguarding** | `/admin/campus-os/security` | Sub-tabs `overview`, `visitors`, `pickups`, `incidents`; `Print Visitor Campus Badge`, dynamic authorized pickup PIN, perimeter incident logs | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/security/page.tsx`, `SecurityManager.tsx`, `service_campuspro/handlers/security.go` |
| **15 · Discipline & Pastoral Care** | `/admin/campus-os/discipline` | Sub-tabs `overview`, `demerits`, `merits`, `counseling`; merit/demerit points, `Print Disciplinary Notice Voucher`, confidential pastoral dossiers | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/discipline/page.tsx`, `DisciplineManager.tsx`, `service_campuspro/handlers/discipline.go` |
| **16 · Cafeteria & Cashless Tuck Shop** | `/admin/campus-os/cafeteria` | Sub-tabs `overview`, `wallets`, `pos_sales`, `menus`; RFID tap-to-pay POS, parent top-up, daily spend caps, dietary allergen guards | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/cafeteria/page.tsx`, `CafeteriaManager.tsx`, `service_campuspro/handlers/cafeteria.go` |
| **17 · Co-Curricular, Clubs & Houses** | `/admin/campus-os/co-curricular` | Sub-tabs `overview`, `houses`, `clubs`, `fixtures`; inter-house points leaderboard, club registrations, sports fixtures & medal tallies | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/co-curricular/page.tsx`, `CoCurricularManager.tsx`, `service_campuspro/handlers/cocurricular.go` |
| **18 · Facilities & Venue Reservations** | `/admin/campus-os/facilities` | Sub-tabs `overview`, `venues`, `bookings`, `equipment`; clash-free auditorium/lab booking, `Print Facility Reservation Permit` | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/facilities/page.tsx`, `FacilitiesManager.tsx`, `service_campuspro/handlers/facilities.go` |
| **19 · Alumni Relations & Credentials** | `/admin/campus-os/alumni` | Sub-tabs `overview`, `directory`, `transcripts`, `verifications`; graduating directories, `Transcript Dispatch Clearance`, cryptographic QR verification | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/alumni/page.tsx`, `AlumniManager.tsx`, `service_campuspro/handlers/alumni.go` |
| **20 · Mobile App Accounts & Provisioning** | `/admin/campus-os/mobile-app` | Role filter pills (`All`, `Parent`, `Teacher`, `Driver`, `Admin`), auto-generated `MOB-{PRN\|TCH\|STD\|DRV\|ADM}-*` IDs & invite deep-links | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/mobile-app/page.tsx`, `service_campuspro/handlers/campus_ops.go` |
| **21 · Voice AI Command Center** | `/admin/campus-os/voice-ai` | Sub-tabs `agents`, `knowledge`, `campaigns`, `numbers`, `logs`, `billing`; 5 Scholars templates, `Live Call Demo Simulator`, `Sync CampusPRO`, WAT quiet hours (`08:00–19:00`), 4-digit Parent Pickup PIN | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/voice-ai/page.tsx`, `VoiceAIManager.tsx`, `service_campuspro/handlers/voice_tools.go` |
| **ResultsPRO ↔ CampusPRO Engine** | `/admin/results`, `/dashboard/admin/*`, `/dashboard/broadsheet`, `/dashboard/scratch-cards`, `/check` | 7-tab `SpecialistAppContainer` (`intelligence`, `marksheet-ocr`, `audit`, `comments`, `broadsheet`, `scratch-batches`, `validator`), `/api/v1/campus/exam-scores/sync`, `CampusProContext` live branch/roster/subject sync, role portals | `resultspro/src/context/CampusProContext.tsx`, `resultspro/src/components/ai/*.tsx`, `service_campuspro/handlers/exam_scores.go` |

### 1.2 Part 2 (Industry Best Practices) → Part 3 (Product Demo) Coverage Matrix

| BP-ID | Type | Best Practice Hook | Target Workspace & Route | Exact UI Path / Controls | Repo Source File | Demo Shot IDs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BP-01` | `PRO` | To achieve instant multi-campus oversight without chasing weekly spreadsheets, unify every branch under one live command hub. | Principal Pulse & CampusOS Switcher (`/admin/pulse`, `/admin/campus-os`) | Multi-Campus Switcher → `CampusBranchModal` → Executive KPIs | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/layout.tsx` | `SHOT-024` |
| `BP-02` | `CON` | To avoid timetable clashes and unallocated classes at resumption, build academic sessions, subjects, and bell schedules in one connected engine. | Academic Operations Hub (`/admin/campus-os/academic`) | `Session` → `Classes` → `Subjects` → `Assigned Tutors` → `Auto-Generate Timetable` | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/academic/page.tsx` | `SHOT-025` |
| `BP-03` | `PRO` | To achieve higher termly fee collection with zero bank-teller guesswork, automate class-arm invoicing and Paystack reconciliation. | Financials & Institutional Bursary (`/admin/campus-os/financials`) | `Structures` → `Bulk Generate Class Arm Invoices` → `Record Payment` → `Print Receipt` | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/financials/page.tsx` | `SHOT-030` |
| `BP-04` | `CON` | To avoid losing prospective families between inquiry and resumption, run admissions through a tracked stage pipeline from CBT to enrollment. | Admissions & Pipeline (`/admin/campus-os/admission`) | `Inquiries` → `Tours & CBT` → `Issue Offer` → `Enroll Student` | `scholars_ng/web_app/src/app/(portal)/admin/campus-os/admission/page.tsx` | `SHOT-031` |
| `BP-05` | `PRO` | To achieve verifiable campus safety from gate to dormitory, enforce biometric arrival logs, digital exeat QR passes, and pickup PINs. | Attendance, Hostel & Security (`/admin/campus-os/attendance`, `/hostel`, `/security`) | `Biometric Gates` → `Approve Exeat` → `Authorized Pickup PIN` | `AttendanceManager.tsx`, `HostelManager.tsx`, `SecurityManager.tsx` | `SHOT-027`, `SHOT-036`, `SHOT-037` |
| `BP-06` | `CON` | To avoid silent inventory leakage, sick-bay blind spots, and cash tuck-shop disputes, digitize procurement, clinic MAR logs, and RFID wallets. | Inventory, Clinic & Cafeteria (`/admin/campus-os/inventory`, `/clinic`, `/cafeteria`) | `Purchase Orders` → `Medical Passports & MAR` → `RFID POS & Allergen Guards` | `InventoryManager.tsx`, `ClinicManager.tsx`, `CafeteriaManager.tsx` | `SHOT-033`, `SHOT-036`, `SHOT-039` |
| `BP-07` | `PRO` | To achieve faster parent communication and zero missed fee follow-ups, connect multi-ward directories to SMS broadcasts and Voice AI assistants. | Parents, Messaging, Mobile & Voice AI (`/admin/campus-os/parents`, `/messaging`, `/mobile-app`, `/voice-ai`) | `Linked Wards` → `Broadcast` → `MOB-* Invites` → `Voice AI Campaigns` | `ParentManager.tsx`, `MessagingManager.tsx`, `VoiceAIManager.tsx` | `SHOT-028`, `SHOT-034`, `SHOT-042` |
| `BP-08` | `CON` | To avoid weeks of manual score transcription and calculation errors, scan marksheets with OCR and audit anomalies against biometric logs. | ResultsPro OCR & Result Audit (`/admin/results`, `/dashboard/admin/ocr`, `/audit`) | `Marksheet OCR` → `Sync to CampusPRO` → `Result Audit` | `MarksheetScannerView.tsx`, `ResultAuditView.tsx` | `SHOT-045`, `SHOT-047` |
| `BP-09` | `PRO` | To achieve personalized report cards at scale, pair AI teacher remark drafting with official broadsheets and PIN-protected result checking. | AI Remarks, Broadsheets & Scratch Cards (`/dashboard/admin/comments`, `/broadsheet`, `/scratch-cards`, `/check`) | `AI Remarks` → `Broadsheets` → `Scratch Card Batches` → `PIN Checker` | `TeacherCommentStudio.tsx`, `OfficialBroadsheetPreviewView.tsx`, `ScratchCardBatchManagerView.tsx` | `SHOT-048`, `SHOT-050` |
| `BP-10` | `CON` | To avoid credential fraud and disconnected alumni records after graduation, issue QR-verified transcripts and unified portal access for every stakeholder. | Alumni, Facilities, Co-Curricular & Role Portals (`/admin/campus-os/alumni`, `/facilities`, `/co-curricular`) | `Transcript Dispatch` → `QR Credential Verification` → Role Portals | `AlumniManager.tsx`, `FacilitiesManager.tsx`, `CoCurricularManager.tsx` | `SHOT-039`, `SHOT-040`, `SHOT-050` |

---

## 2. Shot-by-Shot 16:9 Landscape AV Production Script

### Part 1: Case Study — Real Historical Underdog Narration (`Marva Collins & Westside Preparatory School, 1975–2008`)
#### `SHOT-001` | `[A-HEAD]` | `00:00–00:10` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[warm, conversational] In 1975, a veteran Chicago teacher named Marva Collins walked away from a failing public district [slight lean-in] and withdrew five thousand dollars from her pension to start her own school."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU, eye-line to lens, studio backdrop (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Lower-third (`00:01–00:05`, `#482B17` Deep Espresso bar with `#F5A804` Warm Amber accent & `#FAF6F0` text): `Grace Jude — Enterprise Growth Lead` inside Title-Safe |
| **On-Screen Text** | `Historical Case Study: Westside Preparatory School (1975)` |
| **Audio / SFX** | Clean VO (`-14 LUFS`), warm academic pulse bed (`-24 dB`) |
| **Green-Screen Slot** | `GS-FULL-001` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) · `Z-2` Matte, `Z-3` Lower-Third |

#### `SHOT-002` | `[C-IMG]` | `00:10–00:34` (`24.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[intrigued] After fourteen years in Chicago public classrooms, Collins refused to accept that neighborhood children were uneducable. [beat] She opened Westside Preparatory School on the second floor of her family's brownstone in Garfield Park—starting with discarded textbooks, borrowed chairs, and just four students, including her own children. Neighbors watched skeptically as she turned a cramped residential room into an intense, structured learning sanctuary."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Archival photograph of educator Marva Collins teaching students in her Chicago brownstone classroom; right card displays `1975 · Garfield Park, Chicago · $5,000 Pension · 4 Students` |
| **On-Screen Text** | `1975 · $5,000 Pension · 4 Initial Students` |
| **Audio / SFX** | Subtle classroom ambiance (`-28 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-001` · `#00B140` (`X:120, Y:150, W:1024, H:576`) · `Z-1` Card Chrome, `Z-3` Historical Date Tag |

#### `SHOT-003` | `[B-MGFX]` | `00:34–01:00` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] Many of those children had been written off as learning disabled by larger schools. [pause 0.5s] Yet Collins ran Westside Prep on a strict, repeatable system: daily phonics drills, Socratic questioning, classical literature like Shakespeare and Tolstoy, and relentless individual tracking so no child could slip through the cracks. Every student's reading progress and daily participation were reviewed personally before dismissal."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 animated instructional-system diagram (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `00:34`: Four core pillars (`Phonics Mastery`, `Socratic Dialogue`, `Classic Literature`, `Daily Student Tracking`) lock into place sequentially |
| **On-Screen Text** | `Structured Academic Rigor + Individual Tracking` |
| **Audio / SFX** | Subtle UI clicks (`00:42–00:54`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-004` | `[C-IMG]` | `01:00–01:26` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[encouraging] Within months, students who had been labeled unteachable were reading years ahead of grade level. [beat] In 1979, CBS *60 Minutes* correspondent Morley Safer profiled Westside Prep on national television, sparking hundreds of enrollment requests and transforming a tiny brownstone classroom into a national benchmark for school turnaround. Parents across the country suddenly demanded the same accountability and academic rigor for their own children."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Archival photograph of Marva Collins at Westside Preparatory School during national media coverage; right card displays `1979 · CBS 60 Minutes Feature · National Turnaround Benchmark` |
| **On-Screen Text** | `1979 · CBS 60 Minutes Spotlight` |
| **Audio / SFX** | Uplifting chord (`-24 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-002` · `#00B140` (`X:120, Y:150, W:1024, H:576`) · `Z-1` Card Chrome, `Z-3` Milestone Tag |

#### `SHOT-005` | `[B-MGFX]` | `01:26–01:52` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[sober, measured] Collins went on to train thousands of principals and teachers nationwide through her training center, and twice turned down cabinet-level offers to stay close to her classrooms. [beat] Yet running an independent school manually without institutional infrastructure carries a hidden vulnerability that grows heavier every single term. When enrollment pressure, tuition collection, and compliance all depend on manual paperwork, even the strongest academic vision faces constant operational strain."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 animated school-scaling pressure graphic (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | `01:26`: `Pedagogical Excellence` rises; `01:40`: `Manual Administration, Enrollment & Bursary Pressure` flashes amber warning |
| **On-Screen Text** | `Great Teaching Still Needs Institutional Systems` |
| **Audio / SFX** | Low tension pulse (`01:40`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-006` | `[A-HEAD]` | `01:52–02:02` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] For more than three decades, Westside Prep proved what high expectations can unlock—[slow down] before rising costs and declining enrollment forced the school to close in 2008."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean studio cut; no lower-third |
| **On-Screen Text** | `2008 · Three Decades of Impact, Manual Fragility` |
| **Audio / SFX** | Somber resolve chord (`-26 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-002` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-007` | `[C-IMG]` | `02:02–02:28` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reflective] Every school proprietor and administrator today stands on that exact same crossroads. [beat] You can recruit passionate teachers and promise parents elite standards, yet if admissions, bursary collection, gate security, and termly results still run on paper ledgers and scattered spreadsheets, growth slowly turns into administrative burnout. Before long, school leaders spend more hours chasing missing records than shaping classroom instruction."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Authentic real-world photograph of Nigerian school administrators and teachers reviewing academic records in a school office; right card displays `Modern School Leadership Challenge` |
| **On-Screen Text** | `Academic Vision vs Administrative Overload` |
| **Audio / SFX** | Subtle office ambiance (`-26 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-003` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-008` | `[B-MGFX]` | `02:28–02:54` (`26.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[sober, measured] Look at what happens across an average school term when campus operations and results processing live in separate silos. [beat] Teachers spend three weeks after exams adding scores by hand. Bursars chase unverified bank transfers. Security guards sign paper gate books. And proprietors fly blind across multiple branches until the term is already over and revenue leaks are permanent."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 four-silo leakage breakdown (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | Four cards (`3-Week Manual Results`, `Unverified Fee Transfers`, `Paper Gate Logs`, `Multi-Branch Blind Spots`) highlight sequentially |
| **On-Screen Text** | `Four Operational Silos That Drain School Margins` |
| **Audio / SFX** | Four subtle alert pings (`02:34`, `02:40`, `02:45`, `02:50`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-009` | `[C-IMG]` | `02:54–03:18` (`24.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[confident] Marva Collins proved that disciplined systems turn struggling classrooms into standout institutions. [encouraging] When that same discipline is backed by one unified digital school operating system, your teachers teach, your bursars collect cleanly, your campuses stay safe, and verified report cards reach parents in hours instead of weeks across every single branch."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Authentic real-world photograph of Nigerian students in uniform engaged in a well-organized classroom; right card displays `Unified School Operating System` |
| **On-Screen Text** | `From Paper Friction to Connected School OS` |
| **Audio / SFX** | Warm resolve pad (`-24 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-004` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-010` | `[B-MGFX]` | `03:18–03:50` (`32.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[clear, guiding] That is the exact role of CampusPro and ResultsPro working together as one connected school operating system. [beat] CampusPro runs daily school administration across twenty-one specialized workspaces—from timetables and biometric gates to bursary, clinic, hostel, transport, and Voice AI—while ResultsPro automates marksheet scanning, anomaly auditing, AI teacher remarks, broadsheets, and parent result checking from the exact same live roster without duplicate data entry."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 CampusPro + ResultsPro dual-engine overview (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | Left engine (`CampusPro · 21 Campus Workspaces`) syncs live roster and exam scores directly into Right engine (`ResultsPro · OCR, Audit, Broadsheets & PINs`) |
| **On-Screen Text** | `CampusPro (21 Workspaces) + ResultsPro (Exam Engine)` |
| **Audio / SFX** | Sync chime (`03:36`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-011` | `[A-HEAD]` | `03:50–04:00` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] Before we tour every workspace live, [warm smile] let's walk through some essential industry best practices for School Proprietors and Administrators today: the habits that scale excellence, and the safeguards that stop institutional leaks."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU, slight lean-in (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut from `[B-MGFX]` into studio narrator; lower-third banner: `Industry Best Practices: Proprietors & Administrators` |
| **On-Screen Text** | `Industry Best Practices: Proprietors & Administrators` |
| **Audio / SFX** | Music bed shifts to confident rhythmic pulse (`-22 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-003` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) · `Z-2` Matte, `Z-3` Title Banner |

---

### Part 2: Industry Best Practices — School Proprietors & Administrators
#### `SHOT-012` | `[B-MGFX]` | `04:00–04:24` (`24.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve instant multi-campus oversight without chasing weekly spreadsheets, unify every branch under one live executive command hub with a persistent campus switcher. [reassuring] Comparing enrollment, revenue, staff availability, and academic health side by side lets proprietors spot campus bottlenecks early instead of waiting for end-of-term board meetings."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-01 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Multi-campus KPI cards (`Lekki`, `Ikeja`, `Abuja`) lock into unified Principal Pulse bar (`04:00–04:24`) |
| **On-Screen Text** | `PRO · Unified Multi-Campus Command Hub` |
| **Audio / SFX** | Crisp UI slide (`04:00`), chime (`04:12`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-013` | `[B-MGFX]` | `04:24–04:48` (`24.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid timetable clashes and unallocated classes at resumption, build academic sessions, class arms, subject rubrics, and bell schedules inside one connected academic engine. [beat] Locking tutor-to-subject allocations and automated clash checks before day one ensures every classroom starts teaching on schedule without double-booked teachers or missing rooms."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-02 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Timetable grid resolves red conflict pills into green clash-free slots (`04:36`) |
| **On-Screen Text** | `CON · Zero Timetable Clashes at Resumption` |
| **Audio / SFX** | Lock click SFX (`04:36`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-014` | `[A-HEAD]` | `04:48–04:57` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] Academic structure sets the pace. [emphatic] Clean bursary cashflow and admissions pipelines keep the school financially resilient."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU narrator punch (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut audio into `SHOT-015` at `04:56.5` |
| **On-Screen Text** | None |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-004` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-015` | `[B-MGFX]` | `04:57–05:21` (`24.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve higher termly fee collection with zero bank-teller guesswork, automate class-arm invoicing, Paystack reconciliation, and exam clearance cards in one bursary ledger. [reassuring] Generating itemized bills per class and boarding tier eliminates manual receipt errors while giving proprietors real-time visibility into debtor aging and collected revenue."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-03 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Flow: `Fee Structure → Bulk Class Invoices → Paystack Settlement → Exam Clearance Card` (`05:09`) |
| **On-Screen Text** | `PRO · Automated Bursary & Bank Reconciliation` |
| **Audio / SFX** | Sync chime (`05:09`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-016` | `[B-MGFX]` | `05:21–05:45` (`24.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid losing prospective families between initial inquiry and resumption day, run admissions through a tracked stage pipeline from campus tour to enrollment. [beat] Logging entrance test scores, provisional offer letters, and acceptance fees in one pipeline prevents qualified applicants from slipping away to competing schools."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-04 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Five-stage admissions funnel: `Inquiry → Application → Tour & CBT → Offer → Enrolled` (`05:33`) |
| **On-Screen Text** | `CON · Stop Lead Leakage → Tracked Admissions` |
| **Audio / SFX** | Pipeline tick (`05:33`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-017` | `[C-IMG]` | `05:45–06:10` (`25.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] To achieve verifiable campus safety from the front gate to the boarding house, enforce biometric arrival logs, QR-coded digital exeat passes, and dynamic guardian pickup codes. [confident] Replacing paper gate booklets with live SMS arrival alerts and single-use dismissal verification protects every child and gives parents immediate peace of mind."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Authentic real-world photograph of Nigerian school campus gate and student check-in supervision; right card displays `BP-05 [PRO]: Biometric Gates + Digital Exeat + Pickup PINs` |
| **On-Screen Text** | `PRO · Gate Safeguarding & Digital Exeat` |
| **Audio / SFX** | Shield chime (`05:57`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-005` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-018` | `[B-MGFX]` | `06:10–06:34` (`24.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid silent store leakage, sick-bay blind spots, and cash tuck-shop disputes, digitize procurement requisitions, clinical medical passports, and RFID cashless wallets. [beat] Tracking lab supplies, medication administration records, daily spending limits, and food allergies in one system safeguards student welfare while stopping unrecorded stock shrinkage."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-06 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Three cards (`Procurement POs`, `Clinic MAR & Allergies`, `Cashless RFID Tuck Shop`) lock into welfare grid (`06:22`) |
| **On-Screen Text** | `CON · Welfare, Stock & Cashless Controls` |
| **Audio / SFX** | Verify tick (`06:22`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-019` | `[B-MGFX]` | `06:34–06:58` (`24.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] To achieve faster parent communication and zero missed fee follow-ups, connect multi-ward guardian directories to bulk broadcasts, mobile app invites, and Voice AI assistants. [encouraging] Letting families manage every child from one login while automated calls handle admissions inquiries and fee reminders saves your front desk dozens of hours weekly."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-07 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Multi-ward parent hub fans out to `SMS/Email Broadcast`, `Mobile App`, and `Voice AI Staff` (`06:46`) |
| **On-Screen Text** | `PRO · Multi-Ward Parents + Voice AI Outreach` |
| **Audio / SFX** | Broadcast chime (`06:46`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-020` | `[C-IMG]` | `06:58–07:23` (`25.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] To avoid weeks of manual score transcription and embarrassing calculation errors, scan handwritten marksheets with OCR and audit every anomaly against biometric attendance logs. [emphatic] Flagging missing continuous assessments, rubric overflows, and absent-day exam scores before broadsheets are published protects institutional credibility with parents and examiners."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[C-IMG]` inside `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`), Ken Burns `100% → 105%` |
| **Visual / Motion Spec** | Authentic real-world photograph of teachers reviewing exam scripts and marksheets in a Nigerian staffroom; right card displays `BP-08 [CON]: OCR Capture + Automated Result Audit` |
| **On-Screen Text** | `CON · Marksheet OCR + Biometric Result Audit` |
| **Audio / SFX** | Scan chime (`07:10`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-006` · `#00B140` (`X:120, Y:150, W:1024, H:576`) |

#### `SHOT-021` | `[B-MGFX]` | `07:23–07:47` (`24.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] To achieve personalized report cards at scale without burning out your faculty, pair AI-assisted teacher remark drafting with official broadsheets and PIN-protected result lookup. [reassuring] Generating tailored, tone-checked remarks alongside verifiable scratch-card batches turns result week from a three-week bottleneck into a smooth one-day release."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-09 [PRO]` in `#482B17` Deep Espresso with `#F5A804` Warm Amber accent on `#FAF6F0`) |
| **Visual / Motion Spec** | Pipeline: `AI Remarks → Official Broadsheet → Scratch Card Batch → Parent PIN Lookup` (`07:35`) |
| **On-Screen Text** | `PRO · AI Remarks + Broadsheets + PIN Lookup` |
| **Audio / SFX** | Export chime (`07:35`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-022` | `[B-MGFX]` | `07:47–08:10` (`23.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[firm] To avoid credential fraud and disconnected alumni records after graduation, issue QR-verified digital transcripts and role-scoped portals across administrators, teachers, parents, and students. [reassuring] Keeping campus facilities, co-curricular houses, and alumni credentials inside one unified archive protects your school's reputation long after students graduate."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` 16:9 Infographic Card (`BP-10 [CON]` in `#A95912` Burnt Ochre on `#FAF6F0` with `#E5CFAA` panel) |
| **Visual / Motion Spec** | Alumni QR verification badge + 4 role portal cards (`Admin`, `Teacher`, `Parent`, `Student`) lock cleanly (`07:58`) |
| **On-Screen Text** | `CON · QR Transcripts & Role-Scoped Portals` |
| **Audio / SFX** | Lock chime (`07:58`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-023` | `[A-HEAD]` | `08:10–08:20` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[encouraging] Now let's open the live platform and walk click by click through Principal Pulse, all twenty-one CampusPro workspaces, and ResultsPro."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU bridge (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | J-cut audio into `SHOT-024` at `08:19.5` |
| **On-Screen Text** | `Live Walkthrough: CampusPro + ResultsPro` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-005` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

---

### Part 3: Product Demos — Repo-Grounded Walkthrough (`/Volumes/ReedBreedCC/resultspro-suite`)
#### `SHOT-024` | `[D-SCR]` | `08:20–08:46` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Start on Principal Pulse, the proprietor's executive overview. [beat] At a glance, you see Revenue Month-to-Date, Total Enrollment, Academic Health, Parent Logins, Staff Availability, and Bursary Collection. Using the Multi-Campus Switcher at the top, you can inspect all campuses combined, filter down to one branch, or open the Campus Sites window to create, edit, or promote a primary campus in seconds."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Routes `/admin/pulse` & `/admin/campus-os`: Sweep KPI cards (`08:24`) → Open Multi-Campus Switcher (`08:33`) → Open `CampusBranchModal` (`135%` zoom, `08:40`) |
| **On-Screen Text** | `BP-01 · Principal Pulse & Multi-Campus Switcher` |
| **Audio / SFX** | Clicks (`08:33`, `08:40`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-007` · `#00B140` (`X:160, Y:110, W:1600, H:900`) · `Z-1` Browser Chrome, `Z-3` Zoom Callout |

#### `SHOT-025` | `[D-SCR]` | `08:46–09:14` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] First in the CampusPro horizontal bar is Academic Operations. [clear, guiding] Inside Session, you activate the current academic session, term dates, and assessment windows. Under Classes and Subjects, you create class arms, set CA and Exam weights, and export subject CSVs. Then under Assigned Tutors and Timetable, you map teachers to arms and click Auto-Generate Timetable to build a clash-free schedule ready to print for every classroom and teacher."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/admin/campus-os/academic`: Sweep `session`, `classes`, `subjects`, `assigned-tutors`, `timetable` (`08:49–09:04`) → `145%` zoom on `Auto-Generate Timetable` & `Print Timetable` (`09:08`) |
| **On-Screen Text** | `01 · Academic Operations Hub (BP-02)` |
| **Audio / SFX** | Tab clicks (`08:51–09:04`), generate chime (`09:10`) |
| **Green-Screen Slot** | `GS-INSET-008` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-026` | `[B-MGFX]` | `09:14–09:24` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] With academic structure locked, [beat] let's inspect biometric attendance, staff HR, student dossiers, and multi-ward family records."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`Workspaces 02–05: People & Attendance`) |
| **Visual / Motion Spec** | Four badge pills (`Attendance`, `Staff HR`, `Students`, `Parents`) slide cleanly into view |
| **On-Screen Text** | `Workspaces 02–05 · People & Attendance` |
| **Audio / SFX** | Soft whoosh (`09:14`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-027` | `[D-SCR]` | `09:24–09:52` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Workspace two is Attendance and Biometrics, featuring Live, Staff, Students, and Biometrics tabs. [beat] Turnstile and RFID check-ins log automatically, punctuality policies enforce late thresholds, and parent SMS arrival alerts fire on tap-in. Right beside it, workspace three is Staff and Faculty HR, where administrators filter by cadre or department, onboard teachers, and track payroll readiness across every campus branch."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/attendance` → `/staff`: Show `live` & `biometrics` (`09:28`) → Switch to `Staff` & filter by `TEACHING` cadre (`09:42`, `140%` zoom) |
| **On-Screen Text** | `02 Attendance & 03 Staff HR (BP-05)` |
| **Audio / SFX** | Clicks (`09:28`, `09:42`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-009` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-028` | `[D-SCR]` | `09:52–10:20` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Workspace four is Students Directory, your central source of enrollment truth across every class and arm. [clear, guiding] Administrators enroll or promote learners cleanly and maintain permanent digital dossiers. Next, workspace five is Parents and Guardians CRM, where you link multiple siblings to one household login using Linked Student Wards, filter by fee status, send PTA broadcasts, and export the directory for administrative follow-ups."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/students` → `/parents`: Filter arm roster (`09:56`) → Switch to `Parents`, open `Linked Student Wards` & `Export Directory CSV` (`10:11`, `145%` zoom) |
| **On-Screen Text** | `04 Students & 05 Parents CRM (BP-07)` |
| **Audio / SFX** | Clicks (`09:56`, `10:11`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-010` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-029` | `[A-HEAD]` | `10:20–10:29` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] Now let's follow the revenue engine—[emphatic] from termly tuition invoicing inside Financials to converting new families inside Admission."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut into `SHOT-030` at `10:28.5` |
| **On-Screen Text** | `Revenue & Enrollment: Bursary & Admissions` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-006` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-030` | `[D-SCR]` | `10:29–10:57` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Workspace six is Financials and Institutional Bursary, organized into Overview, Structures, Invoices, Payments, and Debtors. [brisk, instructional] Define fee tariffs by class, click Bulk Generate Class Arm Invoices, record cash or Paystack settlements, and print Official Bursary Receipts or Exam Gate Clearance Cards. You can even launch automated Voice AI fee reminders straight from the Debtors list to accelerate overdue termly collections."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/admin/campus-os/financials`: Click `Bulk Generate Class Arm Invoices` (`10:37`) → `Record Payment` & `Print Exam Gate Clearance Card` (`10:47`, `145%` zoom) → Show Voice AI trigger (`10:53`) |
| **On-Screen Text** | `06 · Financials & Bursary Engine (BP-03)` |
| **Audio / SFX** | Clicks (`10:37`, `10:47`), receipt chime (`10:50`) |
| **Green-Screen Slot** | `GS-INSET-011` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-031` | `[D-SCR]` | `10:57–11:23` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Jumping ahead to workspace ten, Admission manages your entire applicant funnel across Overview, Inquiries, Applications, Tours and CBT, and Pipeline. [beat] Log walk-in or website inquiries, schedule campus tours, record entrance exam scores, click Issue Offer to print a provisional letter, and click Enroll Student to move paid applicants straight into the active class roster with zero manual retyping."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/admin/campus-os/admission`: Sweep `inquiries` → `tours_cbt` (`11:05`) → `145%` zoom on `Issue Offer` & `Enroll Student` (`11:16`) |
| **On-Screen Text** | `10 · Admissions & Pipeline (BP-04)` |
| **Audio / SFX** | Clicks (`11:05`, `11:16`), offer chime (`11:18`) |
| **Green-Screen Slot** | `GS-INSET-012` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-032` | `[B-MGFX]` | `11:23–11:33` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Next, let's walk through daily campus logistics—[beat] covering library circulation, store inventory, bus fleets, and parent messaging."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`Workspaces 07, 08, 09 & 11`) |
| **Visual / Motion Spec** | Four badges (`Library`, `Inventory`, `Transportation`, `Messaging`) animate across `#FAF6F0` |
| **On-Screen Text** | `Workspaces 07–09 & 11 · Campus Logistics` |
| **Audio / SFX** | Clean whoosh (`11:23`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-033` | `[D-SCR]` | `11:33–12:01` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Workspace seven is Library and Media Resource Center, split into Catalog and Circulation so librarians track ISBN books, student loans, and digital reservations. [clear, guiding] Beside it, workspace eight is Inventory and Procurement, with tabs for Overview, Catalog, Movements, Procurement, and Vendors—letting storekeepers log stock issuances, approve teacher supply requisitions, manage supplier records, and print Purchase Orders for central store audits."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/library` → `/inventory`: Issue book loan (`11:38`) → Switch to `Inventory`, approve PO & `Print PO Voucher` (`11:53`, `145%` zoom) |
| **On-Screen Text** | `07 Library & 08 Inventory Control (BP-06)` |
| **Audio / SFX** | Clicks (`11:38`, `11:53`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-013` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-034` | `[D-SCR]` | `12:01–12:29` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Workspace nine is Transportation and Fleet, where transport officers manage Routes and Rider Manifests, while parents view live GPS proximity alerts. [encouraging] Then workspace eleven is Messaging and Circulars, uniting Broadcasts, Compose, and a two-way Inbox—so you dispatch targeted SMS, email, portal, or push notices with dynamic merge tags in seconds and track every delivery receipt cleanly."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/transportation` → `/messaging`: Show `routes` & `manifest` (`12:06`) → Switch to `Messaging`, insert merge tag & dispatch (`12:21`, `145%` zoom) |
| **On-Screen Text** | `09 Transportation & 11 Messaging (BP-07)` |
| **Audio / SFX** | Clicks (`12:06`, `12:21`), send chime (`12:24`) |
| **Green-Screen Slot** | `GS-INSET-014` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-035` | `[A-HEAD]` | `12:29–12:38` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[firm] Now let's look at the four safeguarding workspaces every proprietor needs: [beat] Clinic, Hostel and Exeat, Gate Security, and Discipline."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut into `SHOT-036` at `12:37.5` |
| **On-Screen Text** | `Workspaces 12–15 · Student Welfare & Safety` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-007` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-036` | `[D-SCR]` | `12:38–13:06` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] Workspace twelve is Clinic and Infirmary, covering Visits, Medical Passports, and Medications so school nurses check blood groups and allergies, log treatments, and print Clinical Consultation Slips. [clear, guiding] Workspace thirteen is Hostel and Exeat—managing bed allocations, nightly roll-calls, and parent-approved exeats that generate a scannable QR Official Digital Exeat Gate Pass for verifiable gate sign-out."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/clinic` → `/hostel`: Show `passports` & `medications` (`12:43`) → Switch to `Hostel`, click `Approve Exeat` & `Print Gate Pass` (`12:59`, `145%` zoom) |
| **On-Screen Text** | `12 Clinic & 13 Hostel & Exeat (BP-05, BP-06)` |
| **Audio / SFX** | Clicks (`12:43`, `12:59`), QR pass chime (`13:01`) |
| **Green-Screen Slot** | `GS-INSET-015` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-037` | `[D-SCR]` | `13:06–13:34` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] Workspace fourteen is Security and Gate Safeguarding across Visitors, Authorized Pickups, and Incidents—printing photo visitor badges and enforcing guardian pickup codes before dismissal. [sober, measured] Beside it, workspace fifteen is Discipline and Pastoral Care, balancing positive house merits against codified demerits, printable disciplinary notices, and confidential counseling dossiers."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/security` → `/discipline`: Check-in visitor & `Print Visitor Badge` (`13:12`) → Switch to `Discipline`, award merit & view `counseling` (`13:26`, `140%` zoom) |
| **On-Screen Text** | `14 Security & 15 Discipline (BP-05)` |
| **Audio / SFX** | Clicks (`13:12`, `13:26`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-016` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-038` | `[B-MGFX]` | `13:34–13:44` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] Next, let's tour campus life, venue bookings, alumni credentials, [beat] mobile provisioning, and Scholars Voice AI."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`Workspaces 16–21`) |
| **Visual / Motion Spec** | Six pills (`Cafeteria`, `Co-Curricular`, `Facilities`, `Alumni`, `Mobile App`, `Voice AI`) reveal cleanly |
| **On-Screen Text** | `Workspaces 16–21 · Campus Life & Voice AI` |
| **Audio / SFX** | Soft whoosh (`13:34`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-039` | `[D-SCR]` | `13:44–14:12` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Workspace sixteen is Cafeteria and Cashless Tuck Shop—giving students RFID tap-to-pay wallets with parent remote top-ups, daily spending caps, allergen guards, and weekly menus. [encouraging] Right next to it, workspace seventeen is Co-Curricular, Clubs and Houses, tracking live inter-house points leaderboards, club registrations, and sports fixture medal tallies across every termly competition."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/cafeteria` → `/co-curricular`: Show `wallets` & `pos_sales` (`13:49`) → Switch to `Co-Curricular`, award house points (`14:04`, `145%` zoom) |
| **On-Screen Text** | `16 Cafeteria & 17 Co-Curricular (BP-06, BP-10)` |
| **Audio / SFX** | POS tap chime (`13:52`), clicks (`14:04`) |
| **Green-Screen Slot** | `GS-INSET-017` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-040` | `[D-SCR]` | `14:12–14:40` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Workspace eighteen is Facilities and Venue Reservations, preventing double-booked auditoriums, science labs, and CBT halls while printing Facility Reservation Permits. [confident] Workspace nineteen is Alumni Relations and Credentials, where registrars manage graduating directories, dispatch sealed transcripts, and issue QR-verified credentials that universities and employers validate online in seconds."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/facilities` → `/alumni`: Approve venue booking (`14:18`) → Switch to `Alumni`, click `Issue Credential` & `Transcript Dispatch` (`14:32`, `145%` zoom) |
| **On-Screen Text** | `18 Facilities & 19 Alumni Registry (BP-10)` |
| **Audio / SFX** | Clicks (`14:18`, `14:32`), verification chime (`14:35`) |
| **Green-Screen Slot** | `GS-INSET-018` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-041` | `[A-HEAD]` | `14:40–14:49` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[direct eye contact] That brings us to the final two CampusPro workspaces: [encouraging] Mobile App Provisioning and the Voice AI Command Center."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut into `SHOT-042` at `14:48.5` |
| **On-Screen Text** | `Workspaces 20 & 21 · Mobile & Voice AI` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-008` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-042` | `[D-SCR]` | `14:49–15:19` (`30.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Workspace twenty is Mobile App Accounts, where you filter by Parent, Teacher, Driver, or Admin and generate scoped mobile invite links in one click. [confident] Finally, workspace twenty-one is Voice AI, featuring Agents, Knowledge, Campaigns, Numbers, Logs, and Billing. You sync live school notices, run the Call Simulator, and launch admissions or fee-reminder calls respecting West Africa Time quiet hours and four-digit parent verification. Every call log and wallet minute stays auditable right inside the same console."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/mobile-app` → `/voice-ai`: Generate `MOB-PRN-*` invite (`14:54`) → Switch to `Voice AI`, sweep 6 tabs & `Sync CampusPRO` (`15:08`, `145%` zoom) |
| **On-Screen Text** | `20 Mobile App & 21 Voice AI (BP-07)` |
| **Audio / SFX** | Clicks (`14:54`, `15:08`), AI chime (`15:12`) |
| **Green-Screen Slot** | `GS-INSET-019` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-043` | `[B-MGFX]` | `15:19–15:33` (`14.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[emphatic] Now watch how CampusPro and ResultsPro work together. [beat] Every branch, class arm, student roster, subject weight, and biometric attendance log in CampusPro flows live into ResultsPro—so exam processing needs zero duplicate data entry across your entire school network."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 Live Sync Architecture Diagram (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | Animated data bridge: `CampusPro (Branches, Arms, Roster, Subjects, Biometrics)` ↔ `ResultsPro (7-Tab Exam Console)` ↔ `Official Exam Ledger` |
| **On-Screen Text** | `Live Sync: CampusPro ↔ ResultsPro` |
| **Audio / SFX** | Sync pulse (`15:24`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-044` | `[D-SCR]` | `15:33–15:59` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Open ResultsPro from the admin console to inspect all seven tabs, starting with Performance Intelligence. [intrigued] Proprietors filter by campus branch and run live executive queries—pinpointing subjects with steep termly drops, tracking students whose mathematics scores declined over three terms, and forecasting WAEC distinction rates across every branch before final exams arrive."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/admin/results` (`intelligence`): Select campus filter (`15:38`) → Run `SS2 Subject Decline` & `WAEC Promotion Forecast` query presets (`15:48`, `140%` zoom) |
| **On-Screen Text** | `ResultsPro · Performance Intelligence` |
| **Audio / SFX** | Clicks (`15:38`, `15:48`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-020` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-045` | `[D-SCR]` | `15:59–16:27` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Next, open Marksheet OCR. [clear, guiding] Select the campus, class arm, subject, and term pulled directly from CampusPro, then upload or scan handwritten exam sheets. ResultsPro matches every student name against the official arm roster, highlights missing CA scores or fuzzy spellings for teacher approval, and syncs verified marks straight into the CampusPro Official Exam Score Ledger without manual spreadsheet re-entry."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/dashboard/admin/ocr`: Select Campus + Arm + Subject (`16:04`) → Scan sheet & approve flagged row (`16:15`) → `145%` zoom on `Sync to CampusPRO` (`16:22`) |
| **On-Screen Text** | `BP-08 · Marksheet OCR → Official Exam Ledger` |
| **Audio / SFX** | Scan chime (`16:12`), sync chime (`16:23`) |
| **Green-Screen Slot** | `GS-INSET-021` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-046` | `[A-HEAD]` | `16:27–16:36` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[firm] Before any report card goes live to parents, [beat] ResultsPro cross-checks every synced score against campus attendance and grading rubrics."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU transition (`9.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean cut, J-cut into `SHOT-047` at `16:35.5` |
| **On-Screen Text** | `Automated Integrity: Result Audit` |
| **Audio / SFX** | VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-009` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

#### `SHOT-047` | `[D-SCR]` | `16:36–17:04` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] Open Result Audit to catch discrepancies automatically before publication. [clear, guiding] Notice how ResultsPro flags five critical checks: missing CA scores, scores exceeding the CampusPro twenty-mark rubric, duplicate admission numbers, and even attendance conflicts—catching when a student was marked absent at the biometric gate on exam day. Staff resolve each anomaly with one audited click before any broadsheet is signed off."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/dashboard/admin/audit`: Highlight `ATTENDANCE_CONFLICT` & `CALCULATION_OVERFLOW` (`16:44`, `145%` zoom) → Click resolution action (`16:58`) |
| **On-Screen Text** | `BP-08 · Result Audit & Biometric Cross-Check` |
| **Audio / SFX** | Alert chime (`16:45`), resolve click (`16:58`) |
| **Green-Screen Slot** | `GS-INSET-022` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-048` | `[D-SCR]` | `17:04–17:30` (`26.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[warm, conversational] Next, open AI Remarks Studio. [clear, guiding] Choose the authoring role—Class Teacher or Principal—and select a tone such as Encouraging, Developmental, or Celebratory. ResultsPro drafts individualized comments referencing each learner's strongest subjects, attendance rate, and specific weak topics so teachers review and approve an entire class in minutes instead of days."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/dashboard/admin/comments`: Toggle `PRINCIPAL` / `ENCOURAGING` (`17:10`) → `145%` zoom on generated narrative & approve checkmark (`17:22`) |
| **On-Screen Text** | `BP-09 · AI Remarks Studio` |
| **Audio / SFX** | Clicks (`17:10`, `17:22`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-023` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-049` | `[B-MGFX]` | `17:30–17:40` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[encouraging] Finally, let's publish official broadsheets, issue scratch card batches, [beat] and verify what teachers, parents, and students see."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Chapter Transition Banner (`Broadsheets, Scratch Cards & Portals`) |
| **Visual / Motion Spec** | `Official Broadsheets → Scratch Card PINs → Role Portals` |
| **On-Screen Text** | `Publication & Role Portals` |
| **Audio / SFX** | Soft whoosh (`17:30`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-050` | `[D-SCR]` | `17:40–18:08` (`28.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Under Broadsheets, principals inspect formatted report cards displaying school crests, affective and psychomotor ratings, subject positions, and teacher remarks ready to print. [brisk, instructional] Next, Scratch Cards generates secure twelve-digit PIN batches and tracks parent lookups on the Result Checker—while dedicated Teacher, Parent, and Student portals keep every stakeholder connected from classroom assessment to final termly release and official transcripts."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Routes `/dashboard/broadsheet` → `/dashboard/scratch-cards` → `/check`: Show `CompactGradebook` (`17:45`) → Generate PIN batch (`17:55`) → Validate demo PIN (`18:03`, `145%` zoom) |
| **On-Screen Text** | `BP-09 & BP-10 · Broadsheets, PINs & Checker` |
| **Audio / SFX** | Clicks (`17:55`, `18:03`), validation chime (`18:05`) |
| **Green-Screen Slot** | `GS-INSET-024` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-051` | `[B-MGFX]` | `18:08–18:30` (`22.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] That is the complete closed loop: [beat] admissions enrolls students into CampusPro, daily attendance, bursary, welfare, and academics run smoothly across all twenty-one workspaces, and ResultsPro turns verified scores into audited broadsheets and instant parent reports—giving school proprietors total operational oversight across every campus."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Full 16:9 Closed-Loop School OS Diagram (`#DA8E1A` / `#A95912` / `#482B17` on `#FAF6F0` with `#E5CFAA` cards & `#78431D` walnut borders) |
| **Visual / Motion Spec** | Circular 6-node loop lights up clockwise (`Admissions → 21 CampusPro Workspaces → Marksheet OCR → Result Audit → Broadsheets & PINs → Parent/Student Portals`) |
| **On-Screen Text** | `One Connected School Operating System` |
| **Audio / SFX** | Ascending resolve chime (`18:10–18:27`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

---

### Part 4: Tutorials — User "How-to" FAQ Narration
#### `SHOT-052` | `[B-MGFX]` | `18:30–18:37` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[warm, conversational] When school teams run this daily, ten practical questions come up. [curious] First: How do I switch between campuses or add a new branch?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 01`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q1` badge |
| **On-Screen Text** | `Q1: How do I switch campuses or add a new branch?` |
| **Audio / SFX** | Soft pop SFX (`18:31`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-053` | `[D-SCR]` | `18:37–18:59` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Use the Multi-Campus Switcher at the top of the CampusPro bar to view all campuses combined or isolate a single branch. [brisk, instructional] To add a new location, open the Campus Sites window, enter the branch name and principal details, and save—every workspace and executive metric updates automatically."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/admin/campus-os`: Click Multi-Campus Switcher (`18:40`) → Open `CampusBranchModal` → Create branch (`18:52`, `145%` zoom) |
| **On-Screen Text** | `FAQ 01 · Multi-Campus Switcher & Branches` |
| **Audio / SFX** | Clicks (`18:40`, `18:52`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-025` · `#00B140` (`X:696, Y:162, W:1152, H:648`) · `Z-3` Left Steps |

#### `SHOT-054` | `[B-MGFX]` | `18:59–19:06` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Second: How do I generate a clash-free master timetable before school resumes?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 02`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q2` badge |
| **On-Screen Text** | `Q2: How do I auto-generate a clash-free timetable?` |
| **Audio / SFX** | Soft pop SFX (`18:59`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-055` | `[D-SCR]` | `19:06–19:28` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Inside Academic Operations, confirm your class arms and tutor-to-subject allocations first. [brisk, instructional] Then open the Timetable tab, toggle between Class, Teacher, or Room view, and click Auto-Generate Timetable—the engine schedules periods without double-booking any teacher or classroom."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/admin/campus-os/academic?subtab=timetable`: Toggle `class`/`teacher`/`room` (`19:12`) → Click `Auto-Generate Timetable` (`19:21`, `145%` zoom) |
| **On-Screen Text** | `FAQ 02 · Auto-Generate Timetable` |
| **Audio / SFX** | Clicks (`19:12`, `19:21`), generate chime (`19:23`) |
| **Green-Screen Slot** | `GS-INSET-026` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-056` | `[B-MGFX]` | `19:28–19:35` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Third: How does a bursar bill an entire class arm at once and issue exam clearance?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 03`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q3` badge |
| **On-Screen Text** | `Q3: How do I bulk-bill a class and print exam clearance?` |
| **Audio / SFX** | Soft pop SFX (`19:28`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-057` | `[D-SCR]` | `19:35–19:57` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] Open Financials and select your termly fee structure, then click Bulk Generate Class Arm Invoices to bill every student in seconds. [reassuring] Once a parent pays online via Paystack or at the bursary desk, click Print on the cleared ledger row to issue an Exam Gate Clearance Card."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/admin/campus-os/financials`: `Bulk Generate Class Arm Invoices` (`19:40`) → `Print Exam Gate Clearance Card` (`19:51`, `145%` zoom) |
| **On-Screen Text** | `FAQ 03 · Bulk Invoicing & Exam Clearance` |
| **Audio / SFX** | Clicks (`19:40`, `19:51`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-027` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-058` | `[B-MGFX]` | `19:57–20:04` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Fourth: How do parents and boarding housemasters authorize a student exeat safely?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 04`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q4` badge |
| **On-Screen Text** | `Q4: How do digital QR exeat passes work?` |
| **Audio / SFX** | Soft pop SFX (`19:57`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-059` | `[D-SCR]` | `20:04–20:26` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[reassuring] Parents or students submit an exeat request inside their portal, and the housemaster clicks Approve Exeat inside the Hostel and Exeat workspace. [firm] CampusPro generates a QR-coded Digital Exeat Gate Pass that security scans at the gate for exact checkout and check-in timestamps."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/admin/campus-os/hostel`: Click `Approve Exeat` (`20:10`) → `Print Digital Exeat Gate Pass` & `Gate Checkout` (`20:19`, `145%` zoom) |
| **On-Screen Text** | `FAQ 04 · QR Digital Exeat Gate Pass` |
| **Audio / SFX** | Clicks (`20:10`, `20:19`), QR chime (`20:21`) |
| **Green-Screen Slot** | `GS-INSET-028` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-060` | `[B-MGFX]` | `20:26–20:33` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Fifth: How does gate security verify who is authorized to pick up a primary pupil?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 05`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q5` badge |
| **On-Screen Text** | `Q5: How do guardian pickup PINs work at dismissal?` |
| **Audio / SFX** | Soft pop SFX (`20:26`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-061` | `[D-SCR]` | `20:33–20:55` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] Inside Security and Gate Safeguarding, guards view registered pickup delegates alongside each guardian's dynamic four-digit pickup PIN from the Parent Portal. [reassuring] Only a delegate matching that live verification code can sign out a primary or nursery pupil at dismissal."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/admin/campus-os/security`: Open `pickups` tab (`20:38`) → `145%` zoom on Authorized Pickup Delegate & PIN verification (`20:47`) |
| **On-Screen Text** | `FAQ 05 · Authorized Guardian Pickup PIN` |
| **Audio / SFX** | Verify click (`20:47`), shield chime (`20:51`) |
| **Green-Screen Slot** | `GS-INSET-029` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-062` | `[B-MGFX]` | `20:55–21:02` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Sixth: How do I link multiple children to one parent login and launch Voice AI fee reminders?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 06`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q6` badge |
| **On-Screen Text** | `Q6: How do I link multi-ward parents & launch Voice AI?` |
| **Audio / SFX** | Soft pop SFX (`20:55`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-063` | `[D-SCR]` | `21:02–21:24` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[clear, guiding] In the Parents CRM, open Linked Student Wards on any guardian row to attach all siblings under one household account. [brisk, instructional] Then open Voice AI, pick Campaigns, and dispatch a Fee Reminder or Admissions Follow-Up batch inside West Africa Time quiet hours with full opt-out compliance."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Routes `/admin/campus-os/parents` → `/voice-ai?subtab=campaigns`: Link ward (`21:07`) → Launch `FEE_REMINDER` campaign (`21:17`, `145%` zoom) |
| **On-Screen Text** | `FAQ 06 · Multi-Ward Link & Voice AI Campaigns` |
| **Audio / SFX** | Clicks (`21:07`, `21:17`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-030` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

#### `SHOT-064` | `[B-MGFX]` | `21:24–21:31` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Seventh: How do teachers scan handwritten marksheets and push scores straight to CampusPro?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 07`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q7` badge |
| **On-Screen Text** | `Q7: How does Marksheet OCR sync to CampusPro?` |
| **Audio / SFX** | Soft pop SFX (`21:24`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-065` | `[D-SCR]` | `21:31–21:53` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] On Marksheet OCR, choose the campus, class arm, subject, and term, then upload the marksheet image. [clear, guiding] Review any highlighted fuzzy names or missing CA scores, tick teacher approval, and click Sync to CampusPro to update the official exam score ledger immediately."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/dashboard/admin/ocr`: Select arm & scan (`21:35`) → Tick approval & click `Sync to CampusPRO` (`21:46`, `145%` zoom) |
| **On-Screen Text** | `FAQ 07 · Marksheet OCR → CampusPro Sync` |
| **Audio / SFX** | Scan & sync chimes (`21:46`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-031` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-066` | `[B-MGFX]` | `21:53–22:00` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Eighth: How does Result Audit catch an absent student who still has an exam score?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 08`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q8` badge |
| **On-Screen Text** | `Q8: How does Result Audit flag attendance conflicts?` |
| **Audio / SFX** | Soft pop SFX (`21:53`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-067` | `[D-SCR]` | `22:00–22:22` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[firm] Result Audit cross-references every synced exam score against CampusPro's biometric attendance logs and subject rubrics. [clear, guiding] Whenever a score appears for a date marked absent, the screen flags an Attendance Conflict so the exam officer confirms a make-up sitting or corrects the roll number."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Route `/dashboard/admin/audit`: Highlight `ATTENDANCE_CONFLICT` (`22:06`, `145%` zoom) → Click `Confirm Make-Up Exam Sitting` (`22:16`) |
| **On-Screen Text** | `FAQ 08 · Biometric Attendance Audit` |
| **Audio / SFX** | Alert & resolve clicks (`22:06`, `22:16`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-032` · `#00B140` (`X:696, Y:162, W:1152, H:648`) |

#### `SHOT-068` | `[B-MGFX]` | `22:22–22:29` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] Ninth: How do principals draft consistent end-of-term comments across hundreds of students?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 09`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q9` badge |
| **On-Screen Text** | `Q9: How do I generate AI teacher & principal remarks?` |
| **Audio / SFX** | Soft pop SFX (`22:22`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-069` | `[D-SCR]` | `22:29–22:51` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[warm, conversational] In AI Remarks Studio, select the class arm, pick either Class Teacher or Principal role, and choose your preferred tone. [reassuring] ResultsPro drafts personalized remarks grounded in each learner's exact subjects, weak topics, and attendance rate—ready for quick edits and one-click batch approval."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) |
| **Visual / Motion Spec** | Route `/dashboard/admin/comments`: Select role & tone (`22:34`) → Approve drafted comments (`22:45`, `145%` zoom) |
| **On-Screen Text** | `FAQ 09 · AI Remarks Studio` |
| **Audio / SFX** | Clicks (`22:34`, `22:45`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-INSET-033` · `#00B140` (`X:160, Y:110, W:1600, H:900`) |

#### `SHOT-070` | `[B-MGFX]` | `22:51–22:58` (`7.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[curious] And tenth: How do I issue scratch card batches so parents can verify report cards online?"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` Q&A Question Card (`FAQ 10`) |
| **Visual / Motion Spec** | Question card centered in Title-Safe with `Q10` badge |
| **On-Screen Text** | `Q10: How do I generate Scratch Card PINs & verify results?` |
| **Audio / SFX** | Soft pop SFX (`22:51`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | None (`Asset Ready`) |

#### `SHOT-071` | `[D-SCR]` | `22:58–23:20` (`22.0s`) | `16:9 Landscape` | `GS-INSET`
**Narrator Monologue:**
> "[brisk, instructional] Open Scratch Cards, enter your batch size and unit price, and generate a fresh set of twelve-digit PINs tied to the active term. [reassuring] Parents then enter their child's admission number and PIN on the Result Checker to view, verify, and print their official report card."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[D-SCR]` inside `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) |
| **Visual / Motion Spec** | Routes `/dashboard/scratch-cards` → `/check`: Generate batch (`23:03`) → Enter admission number & PIN (`23:12`, `145%` zoom) |
| **On-Screen Text** | `FAQ 10 · Scratch Card Batches & Result Checker` |
| **Audio / SFX** | Clicks (`23:03`, `23:12`), validation chime (`23:17`) |
| **Green-Screen Slot** | `GS-INSET-034` · `#00B140` (`X:72, Y:162, W:1152, H:648`) |

---

### Closing Bridge & Campaign CTA
#### `SHOT-072` | `[A-HEAD]` | `23:20–23:30` (`10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[warm smile] You now have the complete blueprint for running every campus operation and every termly exam cycle inside one unified digital school operating system. [encouraging] Join us next time as we explore another specialized workflow across the suite."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU closing (`10.0s ≤ 10.0s`) |
| **Visual / Motion Spec** | Clean closing title card top-right (`Z-3`): `ResultsPro + CampusPro · School OS` |
| **On-Screen Text** | `ResultsPro + CampusPro · Complete School OS` |
| **Audio / SFX** | Warm closing chord (`-22 dB`), VO (`-14 LUFS`) |
| **Green-Screen Slot** | `GS-FULL-010` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) |

`[COURSE-CUT-IN: Monthly Campaign Offer]`
#### `SHOT-073` | `[B-MGFX]` | `23:30–23:40` (`10.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[confident] Book your live institutional walkthrough for ResultsPro and CampusPro today at resultspro.ng/demo."

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[B-MGFX]` End-card CTA (`#482B17` Deep Espresso base, `#F5A804` Warm Amber highlight, `#FAF6F0` typography) |
| **Visual / Motion Spec** | ResultsPro logo + live URL `https://www.resultspro.ng/demo` |
| **On-Screen Text** | `https://www.resultspro.ng/demo` |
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
| `GS-INSET-002` | `SHOT-004` | `01:00–01:26` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140`; `Z-3` Milestone Tag | Media Curation |
| `GS-FULL-002` | `SHOT-006` | `01:52–02:02` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-003` | `SHOT-007` | `02:02–02:28` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-INSET-004` | `SHOT-009` | `02:54–03:18` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-FULL-003` | `SHOT-011` | `03:50–04:00` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140`; `Z-3` Title Banner | Studio / Talent |
| `GS-FULL-004` | `SHOT-014` | `04:48–04:57` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-005` | `SHOT-017` | `05:45–06:10` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-INSET-006` | `SHOT-020` | `06:58–07:23` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |
| `GS-FULL-005` | `SHOT-023` | `08:10–08:20` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-007` | `SHOT-024` | `08:20–08:46` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-008` | `SHOT-025` | `08:46–09:14` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-009` | `SHOT-027` | `09:24–09:52` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Steps | Screen Capture |
| `GS-INSET-010` | `SHOT-028` | `09:52–10:20` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-FULL-006` | `SHOT-029` | `10:20–10:29` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-011` | `SHOT-030` | `10:29–10:57` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-012` | `SHOT-031` | `10:57–11:23` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Steps | Screen Capture |
| `GS-INSET-013` | `SHOT-033` | `11:33–12:01` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-014` | `SHOT-034` | `12:01–12:29` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Steps | Screen Capture |
| `GS-FULL-007` | `SHOT-035` | `12:29–12:38` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-015` | `SHOT-036` | `12:38–13:06` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-016` | `SHOT-037` | `13:06–13:34` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Checklist | Screen Capture |
| `GS-INSET-017` | `SHOT-039` | `13:44–14:12` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-018` | `SHOT-040` | `14:12–14:40` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Checklist | Screen Capture |
| `GS-FULL-008` | `SHOT-041` | `14:40–14:49` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-019` | `SHOT-042` | `14:49–15:19` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-020` | `SHOT-044` | `15:33–15:59` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-021` | `SHOT-045` | `15:59–16:27` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Steps | Screen Capture |
| `GS-FULL-009` | `SHOT-046` | `16:27–16:36` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140` | Studio / Talent |
| `GS-INSET-022` | `SHOT-047` | `16:36–17:04` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-023` | `SHOT-048` | `17:04–17:30` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Tone Panel | Screen Capture |
| `GS-INSET-024` | `SHOT-050` | `17:40–18:08` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-025` | `SHOT-053` | `18:37–18:59` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Steps | Screen Capture |
| `GS-INSET-026` | `SHOT-055` | `19:06–19:28` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-027` | `SHOT-057` | `19:35–19:57` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Steps | Screen Capture |
| `GS-INSET-028` | `SHOT-059` | `20:04–20:26` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Steps | Screen Capture |
| `GS-INSET-029` | `SHOT-061` | `20:33–20:55` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-030` | `SHOT-063` | `21:02–21:24` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Steps | Screen Capture |
| `GS-INSET-031` | `SHOT-065` | `21:31–21:53` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-FULL-010` | `SHOT-072` | `23:20–23:30` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140`; `Z-3` Closing Badge | Studio / Talent |
| `GS-INSET-032` | `SHOT-067` | `22:00–22:22` | `GS-INSET` | `INSET-SPLIT-RIGHT-65` (`X:696, Y:162, W:1152, H:648`) | `Z-3` Left Steps | Screen Capture |
| `GS-INSET-033` | `SHOT-069` | `22:29–22:51` | `GS-INSET` | `INSET-BROWSER-CENTER` (`X:160, Y:110, W:1600, H:900`) | `Z-1` Browser Frame; `Z-3` Zoom Callout | Screen Capture |
| `GS-INSET-034` | `SHOT-071` | `22:58–23:20` | `GS-INSET` | `INSET-SPLIT-LEFT-65` (`X:72, Y:162, W:1152, H:648`) | `Z-3` Right Steps | Screen Capture |

### 3.2 Screen Recording Capture Sheet (`1920×1080`, 60fps)
| Capture ID | Shot IDs | Route | Seed Data & Pre-State | Cursor Waypoints & Zoom Cues |
| :--- | :--- | :--- | :--- | :--- |
| `CAP-01` | `SHOT-024`, `SHOT-053` | `/admin/pulse`, `/admin/campus-os` | Tenant `greenwoodhigh` (3 campuses) | Sweep Principal Pulse KPIs → Multi-Campus Switcher → Open `CampusBranchModal` (`135%` zoom) |
| `CAP-02` | `SHOT-025`, `SHOT-055` | `/admin/campus-os/academic` | Session `2026/2027`, Term `First Term`, JSS 2 Gold | Sweep `session`, `classes`, `subjects`, `assigned-tutors`, `timetable` → `Auto-Generate Timetable` (`145%` zoom) |
| `CAP-03` | `SHOT-027`, `SHOT-028`, `SHOT-063` | `/admin/campus-os/attendance`, `/staff`, `/students`, `/parents` | Greenwood staff, students, multi-ward parent `Mrs. Sarah Adeleke-Okonkwo` | Show `biometrics` → Filter `Staff` → Filter `Students` → Open `Linked Student Wards` & `Export Directory CSV` (`145%` zoom) |
| `CAP-04` | `SHOT-030`, `SHOT-031`, `SHOT-057` | `/admin/campus-os/financials`, `/admission` | JSS 2 Gold fee structure, prospect inquiry `Tunde Bakare` | `Bulk Generate Class Arm Invoices` → `Record Payment` → `Print Exam Gate Clearance Card` (`145%` zoom) → Switch to `/admission` → `Issue Offer` → `Enroll Student` |
| `CAP-05` | `SHOT-033`, `SHOT-034` | `/admin/campus-os/library`, `/inventory`, `/transportation`, `/messaging` | ISBN book loan, science lab PO, Bus Route 1, PTA circular | Issue loan → Approve PO & `Print PO Voucher` (`145%` zoom) → Show `routes` & `manifest` → Compose broadcast with merge tags |
| `CAP-06` | `SHOT-036`, `SHOT-037`, `SHOT-059`, `SHOT-061` | `/admin/campus-os/clinic`, `/hostel`, `/security`, `/discipline` | Medical passport, boarder exeat request, visitor & pickup delegate | Show `passports` → `Approve Exeat` & `Print Gate Pass` (`145%` zoom) → `Print Visitor Badge` & Pickup PIN → Award merit & `counseling` |
| `CAP-07` | `SHOT-039`, `SHOT-040`, `SHOT-042`, `SHOT-063` | `/admin/campus-os/cafeteria`, `/co-curricular`, `/facilities`, `/alumni`, `/mobile-app`, `/voice-ai` | RFID tuck wallet, Red House points, Auditorium booking, Alumni QR, `voice_education` enabled | Show `pos_sales` → Award house points → Book venue → `Issue Credential` → Generate `MOB-PRN-*` invite → `Voice AI` (`Sync CampusPRO`, `FEE_REMINDER` campaign) |
| `CAP-08` | `SHOT-044`, `SHOT-045`, `SHOT-047`, `SHOT-048`, `SHOT-050`, `SHOT-065`, `SHOT-067`, `SHOT-069`, `SHOT-071` | `/admin/results`, `/dashboard/admin/ocr`, `/audit`, `/comments`, `/dashboard/broadsheet`, `/scratch-cards`, `/check` | `greenwoodhigh` JSS 2 Gold marksheet + demo PIN `8492-9102-3849` | Run `Performance Intelligence` presets → `Marksheet OCR` (`Sync to CampusPRO`) → `Result Audit` (`ATTENDANCE_CONFLICT`) → `AI Remarks` → `CompactGradebook` → Generate PIN batch → Validate on `/check` (`145%` zoom) |

### 3.3 Motion Graphics & Infographic Pack (`16:9` `#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · `Dropa`)
| MGFX ID | Shot ID | Duration | Visual Layout & Kinetic Text (≤ 12 words) |
| :--- | :--- | :--- | :--- |
| `MGFX-01` | `SHOT-003` | `26.0s` | Pillars: `Structured Academic Rigor + Individual Tracking` |
| `MGFX-02` | `SHOT-005` | `26.0s` | Pressure meter: `Great Teaching Still Needs Institutional Systems` |
| `MGFX-03` | `SHOT-008` | `26.0s` | Four silos: `Four Operational Silos That Drain School Margins` |
| `MGFX-04` | `SHOT-010` | `32.0s` | Dual engine: `CampusPro (21 Workspaces) + ResultsPro (Exam Engine)` |
| `MGFX-05` | `SHOT-012` | `24.0s` | `PRO · Unified Multi-Campus Command Hub` |
| `MGFX-06` | `SHOT-013` | `24.0s` | `CON · Zero Timetable Clashes at Resumption` |
| `MGFX-07` | `SHOT-015` | `24.0s` | `PRO · Automated Bursary & Bank Reconciliation` |
| `MGFX-08` | `SHOT-016` | `24.0s` | `CON · Stop Lead Leakage → Tracked Admissions` |
| `MGFX-09` | `SHOT-018` | `24.0s` | `CON · Welfare, Stock & Cashless Controls` |
| `MGFX-10` | `SHOT-019` | `24.0s` | `PRO · Multi-Ward Parents + Voice AI Outreach` |
| `MGFX-11` | `SHOT-021` | `24.0s` | `PRO · AI Remarks + Broadsheets + PIN Lookup` |
| `MGFX-12` | `SHOT-022` | `23.0s` | `CON · QR Transcripts & Role-Scoped Portals` |
| `MGFX-13` | `SHOT-026` | `10.0s` | `Workspaces 02–05 · People & Attendance` |
| `MGFX-14` | `SHOT-032` | `10.0s` | `Workspaces 07–09 & 11 · Campus Logistics` |
| `MGFX-15` | `SHOT-038` | `10.0s` | `Workspaces 16–21 · Campus Life & Voice AI` |
| `MGFX-16` | `SHOT-043` | `14.0s` | Architecture: `Live Sync: CampusPro ↔ ResultsPro` |
| `MGFX-17` | `SHOT-049` | `10.0s` | `Publication & Role Portals` |
| `MGFX-18` | `SHOT-051` | `22.0s` | Closed-loop diagram: `One Connected School Operating System` |
| `MGFX-19` | `SHOT-052` | `7.0s` | `Q1: How do I switch campuses or add a new branch?` |
| `MGFX-20` | `SHOT-054` | `7.0s` | `Q2: How do I auto-generate a clash-free timetable?` |
| `MGFX-21` | `SHOT-056` | `7.0s` | `Q3: How do I bulk-bill a class and print exam clearance?` |
| `MGFX-22` | `SHOT-058` | `7.0s` | `Q4: How do digital QR exeat passes work?` |
| `MGFX-23` | `SHOT-060` | `7.0s` | `Q5: How do guardian pickup PINs work at dismissal?` |
| `MGFX-24` | `SHOT-062` | `7.0s` | `Q6: How do I link multi-ward parents & launch Voice AI?` |
| `MGFX-25` | `SHOT-064` | `7.0s` | `Q7: How does Marksheet OCR sync to CampusPro?` |
| `MGFX-26` | `SHOT-066` | `7.0s` | `Q8: How does Result Audit flag attendance conflicts?` |
| `MGFX-27` | `SHOT-068` | `7.0s` | `Q9: How do I generate AI teacher & principal remarks?` |
| `MGFX-28` | `SHOT-070` | `7.0s` | `Q10: How do I generate Scratch Card PINs & verify results?` |
| `MGFX-29` | `SHOT-073` | `10.0s` | End-card CTA: `https://www.resultspro.ng/demo` |

### 3.4 Image Spotlight Curated Asset Log (`IMG-02`, `IMG-06`)
| Asset ID | Shot ID | Subject & Caption Brief (Zero Unsplash / Zero Logos) | Status |
| :--- | :--- | :--- | :--- |
| `IMG-SPOT-01` | `SHOT-002` | Archival photograph of educator Marva Collins teaching students at Westside Preparatory School in Chicago (1975) | Pending → `GS-INSET-001` |
| `IMG-SPOT-02` | `SHOT-004` | Archival photograph of Marva Collins at Westside Preparatory School during national CBS *60 Minutes* coverage (1979) | Pending → `GS-INSET-002` |
| `IMG-SPOT-03` | `SHOT-007` | Authentic real-world Nigerian school administrators reviewing academic and bursary records in a school office | Pending → `GS-INSET-003` |
| `IMG-SPOT-04` | `SHOT-009` | Authentic real-world Nigerian students in uniform engaged in structured classroom instruction | Pending → `GS-INSET-004` |
| `IMG-SPOT-05` | `SHOT-017` | Authentic real-world Nigerian school gate check-in supervision with biometric/ID verification | Pending → `GS-INSET-005` |
| `IMG-SPOT-06` | `SHOT-020` | Authentic real-world Nigerian teachers reviewing exam scripts and marksheets in a staffroom | Pending → `GS-INSET-006` |

### 3.5 Course Compilation & LMS Packaging Notes
* **Course Splice Timestamp**: Trim `[COURSE-CUT-IN]` to `[COURSE-CUT-OUT]` (`SHOT-073`, `23:30–23:40`).
* **LMS Lesson Summary**:
  - Unify multi-campus oversight from Principal Pulse (`/admin/pulse`) and the CampusOS Multi-Campus Switcher (`/admin/campus-os`).
  - Run daily institutional operations across all 21 CampusPro workspaces—covering academics, attendance, HR, students, parents, bursary, library, inventory, transport, admissions, messaging, clinic, hostel/exeat, security, discipline, cafeteria, co-curricular, facilities, alumni, mobile provisioning, and Voice AI.
  - Process exam scores end-to-end in ResultsPro (`/admin/results`) using Marksheet OCR synced to CampusPro, Result Audit cross-checks against biometric logs, AI Remarks Studio, Official Broadsheets, and Scratch Card PIN verification (`/check`).
* **Comprehension Check (3 Questions)**:
  1. Which ResultsPro screen cross-checks synced exam scores against CampusPro biometric attendance logs and subject rubrics? — **Answer:** Result Audit (`/dashboard/admin/audit`).
  2. Which CampusPro workspace issues QR-coded digital passes for boarding student departures? — **Answer:** Hostel & Exeat (`/admin/campus-os/hostel`).
  3. How do parents verify published termly report cards online after Scratch Card PIN batches are generated? — **Answer:** By entering the student's admission number and 12-digit PIN on the Result Checker (`/check`).

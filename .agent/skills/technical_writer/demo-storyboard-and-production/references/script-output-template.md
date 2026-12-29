# Master Product Demo Script Output Template (`demo-script.md`)

Use this exact structure for every monthly campaign-driven, course-ready 16:9 product demo script.

```markdown
# [Product / Module Title] — Monthly Campaign Demo & Course Module [XX]

## 0. Course & Production Metadata

| Field | Value |
| :--- | :--- |
| **Course Title** | [Course Series Name] |
| **Brand / Track** | [Ofia.ng / ResultsPro.ng / ComplianceHub.ng] |
| **Studio Visual Palette** | [For Ofia: Studio Ochre & Walnut (`#DA8E1A` / `#F5A804` / `#A95912` / `#482B17` / `#78431D` / `#E5CFAA` / `#FAF6F0` · Ref: `Woman_recording_software_product…_ca882dcd_2K.jpg`)] |
| **Expression Marker Key** | `[tone]`, `[pacing]`, `[on-camera]` cues inline in monologues (excluded from spoken WPM) |
| **Module Number** | Module [XX] of [YY] |
| **Campaign Month & Demo Focus** | [Month XX — User-Provided Demo Focus] |
| **Historical Case Study (`HIST-01`)** | [Real historical event, dates & documented public sources] |
| **Prerequisites** | [Module XX-1 or None] |
| **Learning Outcomes** | 1. [Verb + outcome] · 2. [Verb + outcome] · 3. [Verb + outcome] |
| **Format & Aspect Ratio** | 16:9 Landscape Only (`1920×1080`, 30fps / 60fps UI) |
| **Target Runtime & Word Count** | [MM:SS] (~[XXX] spoken words at 140 WPM) |
| **Target Project Repo** | [`/Volumes/ReedBreedCC/ofia_ng` \| `/Volumes/ReedBreedCC/compliancehub_ng` \| `/Volumes/ReedBreedCC/resultspro-suite`] |
| **Repo Branch / Snapshot** | `[branch / commit-hash]` |
| **Presenter** | Grace Jude (Enterprise Growth Lead) |
| **Author & Status** | `@Ifeanyi Felix` · Ready for Production |

---

## 1. Repo Feature Inventory & Part 2 → Part 3 Traceability Matrix

### 1.1 Verified Repo Feature Inventory
| Module / Feature | Route | Exact UI Labels & Controls | Repo Source File |
| :--- | :--- | :--- | :--- |
| [Module Name] | `/route/path` | [Sidebar → Tab → Button → Toast] | `<repo>/path/to/file` |

### 1.2 Part 2 (Pros & Cons) → Part 3 (Product Demo) Coverage Matrix
| BP-ID | Type | Best Practice Hook | Target Module & Route | Exact UI Path | Repo Source File | Demo Shot IDs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BP-01` | `PRO` | To achieve [benefit], [imperative verb + practice]. | [Module] (`/route`) | [UI Path] | `<repo>/file` | `SHOT-008`–`SHOT-010` |
| `BP-02` | `CON` | To avoid [risk], [imperative verb + safeguard]. | [Module] (`/route`) | [UI Path] | `<repo>/file` | `SHOT-011`–`SHOT-012` |

---

## 2. Shot-by-Shot 16:9 Landscape AV Production Script

### Part 1: Case Study (Direct Open — Zero "Welcome to Module...")
#### `SHOT-001` | `[A-HEAD]` | `00:00–00:09` (`9.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[Open straight into the real historical underdog story—date, real person/organization, and documented stakes.]"

| Metadata Field | Production Specification |
| :--- | :--- |
| **Frame Type & Framing** | `[A-HEAD]` MCU, lens eye-line, studio background (`≤ 10.0s` verified) |
| **Visual / Motion Spec** | Lower-third (`00:01–00:05`): `Grace Jude — Enterprise Growth Lead` in Title-Safe |
| **On-Screen Text** | `[Historical Case Study: Place & Year]` |
| **Audio / SFX** | Clean VO (`-14 LUFS`), subtle intro pulse (`-24 dB`) |
| **Green-Screen Slot** | `GS-FULL-001` · `#00B140` (`X:0, Y:0, W:1920, H:1080`) · `Z-2` Matte, `Z-3` Lower-Third |

*(Continue `SHOT-002`..`SHOT-005` using `[C-IMG]`, `[B-MGFX]`, and `≤ 10s` `[A-HEAD]` beats covering Stakes → Breaking Point → Insight.)*

---

### Part 2: Pros & Cons Best Practices
*(Open with an explicit `[A-HEAD]` ≤ 10s Pros & Cons section intro, then state each `BP-01`..`BP-XX` in 2 grammatical sentences with zero `"First, the Pro"` prefixes and zero ungrammatical `"do"`.)*

---

### Part 3: Product Demos (Repo-Grounded Walkthrough)
*(Repeat `SHOT-010`..`SHOT-016` using `[D-SCR]` browser captures + `[B-MGFX]` callout overlays + `≤ 10s` `[A-HEAD]` transitions, citing exact routes, cursor waypoints, and confirmation states.)*

---

### Part 4: Tutorials ("How-to" FAQ Narration)
*(Repeat `SHOT-017`..`SHOT-022` alternating `[B-MGFX]` Question Cards → `[D-SCR]` click-by-click walkthroughs for 4–6 user questions.)*

---

### Course Closing Bridge & Campaign CTA
#### `SHOT-023` | `[A-HEAD]` | `[MM:SS–MM:SS]` (`≤ 10.0s`) | `16:9 Landscape` | `GS-FULL`
**Narrator Monologue:**
> "[Workflow mastery recap + natural evergreen bridge to the next topic—never say 'Module'.]"

`[COURSE-CUT-IN: Monthly Campaign Offer]`
#### `SHOT-024` | `[B-MGFX]` | `[MM:SS–MM:SS]` (`8.0s`) | `16:9 Landscape` | `Asset Ready`
**Narrator Monologue:**
> "[Time-sensitive monthly campaign CTA and live HTTPS URL.]"
`[COURSE-CUT-OUT: End Evergreen Trim]`

---

## 3. Master Production Handoff Manifests

### 3.1 Pending Green-Screen Slots Manifest
| Slot ID | Shot ID | Timecode | Mode | Preset & Coordinates (`1920×1080`) | Z-Stack & Notes | Asset Owner |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `GS-FULL-001` | `SHOT-001` | `00:00–00:08` | `GS-FULL` | `X:0, Y:0, W:1920, H:1080` | `Z-2` `#00B140`; `Z-3` Lower-Third | Studio / Talent |
| `GS-INSET-001` | `SHOT-002` | `00:08–00:18` | `GS-INSET` | `INSET-SPOTLIGHT-CARD` (`X:120, Y:150, W:1024, H:576`) | `Z-1` Card Chrome; `Z-2` `#00B140` | Media Curation |

### 3.2 Screen Recording Capture Sheet (`1920×1080`, 60fps)
| Capture ID | Shot IDs | Route | Seed Data & Pre-State | Cursor Waypoints & Zoom Cues |
| :--- | :--- | :--- | :--- | :--- |
| `CAP-01` | `SHOT-010`–`SHOT-012` | `/route/path` | [Exact non-PII seed records] | Click A → Filter B → Zoom `140%` on Toast C |

### 3.3 Motion Graphics & Infographic Pack (`16:9` Brand Palette + `Dropa`)
| MGFX ID | Shot ID | Duration | Visual Layout & Kinetic Text (≤ 12 words) |
| :--- | :--- | :--- | :--- |
| `MGFX-01` | `SHOT-006` | `12.0s` | Split Pro/Con card (`BP-01` / `BP-02`) |

### 3.4 Image Spotlight Curated Asset Log (`IMG-02`, `IMG-06`)
| Asset ID | Shot ID | Subject & Named-Person Lower-Third (`IMG-06`) | Source Domain / Status |
| :--- | :--- | :--- | :--- |
| `IMG-SPOT-01` | `SHOT-002` | [Description; full name + role if named person] | [Approved domain or Pending → `GS-INSET-001`] |

### 3.5 Course Compilation & LMS Packaging Notes
* **Evergreen Course Splice**: Trim `[COURSE-CUT-IN]` to `[COURSE-CUT-OUT]` (`SHOT-024`, `[MM:SS–MM:SS]`).
* **LMS Lesson Summary**: 3–5 concise bullet takeaways.
* **Comprehension Check (3 Questions)**:
  1. [Question 1] — **Answer:** `[Option]`
  2. [Question 2] — **Answer:** `[Option]`
  3. [Question 3] — **Answer:** `[Option]`
```

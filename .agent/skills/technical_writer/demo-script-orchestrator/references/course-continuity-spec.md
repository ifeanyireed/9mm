# Course Continuity & Compilation Specification

Monthly product demo scripts serve two audiences:
1. **Standalone Monthly Campaign Viewers** watching a single release or feature campaign.
2. **Enrolled Course Learners** watching all modules compiled sequentially into a structured product mastery course.

Every script must work cleanly in isolation while snapping cleanly into a multi-module course sequence.

---

## 1. Mandatory Course & Module Metadata Header

Include this metadata block at the top of every `demo-script.md`:

| Field | Requirement |
| :--- | :--- |
| **Course Title** | Full series name (e.g., *Ofia Omnichannel Retail Mastery*) |
| **Brand / Track** | `Ofia.ng` \| `ResultsPro.ng` \| `ComplianceHub.ng` |
| **Module Number** | `Module [XX] of [YY]` |
| **Campaign Month & Demo Focus** | Campaign identifier & focus (e.g., `Month 01 — AEC Practice Manager`) |
| **Historical Case Study** | Real historical event & documented public sources (`HIST-01`) |
| **Prerequisites** | Prior module(s) or `None (Foundational Module)` |
| **Learning Outcomes** | 3–5 measurable action verbs (*Configure, Reconcile, Audit, Export*) |
| **Target Runtime & WPM** | Standard **`20–25 minutes`** (target `22:00`, `~2,800–3,500` spoken words at `140 WPM`) unless otherwise requested |
| **Target Project Repo** | `/Volumes/ReedBreedCC/ofia_ng` \| `/Volumes/ReedBreedCC/compliancehub_ng` \| `/Volumes/ReedBreedCC/resultspro-suite` |
| **Repo Branch / Snapshot** | Branch name or commit hash verified during inspection |

---

## 2. Inter-Lesson & Intra-Script Bridges (Zero Spoken "Module")

### 2.1 Direct Story Open (Zero `"Welcome to Module..."` Intro)
- **Start straight into Part 1's real historical story at `00:00` (`SHOT-001`)**. Never open with `"Welcome to Module One..."` or `"Last module we covered..."`.
- Keep `Module Number` strictly in **Section 0 Metadata** and **Section 3.5 LMS Packaging Notes**—**never speak the word `"Module"`** anywhere in the narrator's monologue.

### 2.2 Intra-Script Bridges (Part 1 → Part 2 → Part 3 → Part 4)
Never drop into a new section abruptly. Use explicit spoken transitions:
- **Part 1 → Part 2**: Explicitly introduce the industry best-practices section for the target audience before stating the first best practice (without saying *"pros and cons"* aloud).
- **Part 2 → Part 3**: Pivot from the Pro/Con rules into the live software (*"Knowing the rules is half the job. Let's open the platform and wire each one into your daily workflow."*).
- **Part 3 → Part 4**: Transition from the happy-path demo into real-world user edge cases (*"Once your team starts using these screens daily, practical questions always come up. Let's walk through each one."*).

### 2.3 Evergreen Closing Bridge (1–2 Sentences)
- Summarize the core workflows mastered and invite viewers to the next topic naturally without speaking the word `"Module"`.

---

## 3. Evergreen Course Splice Markers (`[COURSE-CUT]`)

Monthly campaigns often include time-sensitive promos, limited founding offers, or month-specific webinar links. Wrap **only** those time-bound campaign lines in explicit splice markers so editors can trim them out when assembling the evergreen course:

```markdown
[COURSE-CUT-IN: Monthly Campaign Promo]
[SHOT-024] ... (time-sensitive campaign CTA) ...
[COURSE-CUT-OUT: Resume Evergreen Course Outro]
```

**Rules**:
- Never place essential product instructions or learning outcomes inside `[COURSE-CUT-IN]` / `[COURSE-CUT-OUT]`.
- Ensure the spoken sentence immediately before `[COURSE-CUT-IN]` flows naturally into the sentence immediately after `[COURSE-CUT-OUT]`.

---

## 4. LMS Packaging Appendix

At the bottom of `demo-script.md` (Section 3.5), include:
1. **Course Splice Timestamp Map**: Exact `IN` and `OUT` timecodes for `[COURSE-CUT]`.
2. **Module Summary Bullets**: 3–5 concise takeaways for the LMS lesson description.
3. **3-Question Comprehension Check**: Three multiple-choice questions grounded directly in Part 2 (Pros & Cons) and Part 3/4 (verified UI navigation), with the correct answer marked.

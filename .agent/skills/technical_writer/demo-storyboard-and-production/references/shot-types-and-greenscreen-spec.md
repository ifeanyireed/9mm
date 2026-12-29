# 16:9 Landscape Shot Types & Green-Screen Compositing Specification

All video deliverables governed by this specification are **16:9 Landscape (`1920×1080` Master / `3840×2160` 4K option)** at **30fps** (or **60fps** for crisp UI screen captures), **Rec.709** color space.

---

## 1. Master Landscape & Audio Standards

* **Safe Zones**: Action-Safe **90%** (`96px` H / `54px` V margin); Title-Safe **80%** (`192px` H / `108px` V margin). Never place lower-thirds, cursor callouts, or green-screen inset labels outside Title-Safe.
* **Audio Mix**: `48kHz / 24-bit` WAV/PCM; Narrator VO normalized to **`-14 LUFS`** (`-1.0 dBTP` true peak); background music bed ducked to **`-22` to `-26 dB`** under narration.
* **Typography & Palette**: Use the brand tokens defined in [`demo-script-orchestrator/SKILL.md`](../../demo-script-orchestrator/SKILL.md) and `Dropa` (`Dropa-Regular.woff2`) for titles, lower-thirds, and infographic labels. For **Ofia.ng** demos, style all `[B-MGFX]`, lower-thirds, and `Z-1` chrome using the **Studio Ochre & Walnut Palette** sampled from `Woman_recording_software_product…_ca882dcd_2K.jpg`:
  - **Primary Accent**: Studio Ochre `#DA8E1A` | **Highlight / Glow**: Warm Amber `#F5A804` | **Warning / `[CON]`**: Burnt Ochre `#A95912`
  - **Primary Dark / `[PRO]` / Lower-Third Bar**: Deep Espresso `#482B17` (with `#F5A804` accent and `#FAF6F0` text)
  - **Card Chrome (`Z-1`) & Borders**: Warm Walnut `#78431D` | **Secondary Surface**: Soft Birch `#E5CFAA` | **Canvas**: Warm Studio Ivory `#FAF6F0`
  - Keep `#00B140` strictly reserved for `GS-FULL` and `GS-INSET` green-screen compositing slots.

---

## 2. Detailed Frame-Type Specifications

### `[A-HEAD]` — Human Narrator Head Shot
* **Hard Duration Cap**: **Strictly `≤ 10.0 seconds`** per continuous shot (`~10–23` spoken words at `140 WPM`).
* **Split Rule**: If a narrator thought runs longer than 10 seconds, split it at or before `10.0s`—cut visuals to `[B-MGFX]`, `[C-IMG]`, or `[D-SCR]` while the narrator's voice continues smoothly underneath (L-cut / J-cut).
* **Framing**: `16:9` Medium Close-Up (MCU), head and shoulders centered or rule-of-thirds, eye-line directly into lens, clean studio or contextual office depth.
* **Lower-Third**: Display speaker name & role on first appearance only (`00:00–00:05`), inside Title-Safe.

### `[B-MGFX]` — Motion Graphic Animation with Infographics
* **Purpose**: Visualize abstract systems, Part 1 breaking-point metrics, Part 2 Pro/Con cards, chapter bumpers, Part 3 UI callout overlays, and Part 4 Q&A question cards.
* **Pacing**: Introduce a visual state change (new node, highlight, counter, or card reveal) every **3–5 seconds**; keep simultaneous on-screen kinetic text to **≤ 12 words**.
* **Zero `CALC-00` Equations**: Display concrete Naira/time benchmarks and directional flowcharts—never algebraic formulas or LaTeX equations.

### `[C-IMG]` — Spotlight Image Frame
* **Purpose**: Spotlight a real place, person, storefront, warehouse, classroom, or physical item described in the narration.
* **Authenticity (`IMG-02`, `IMG-06`)**: Zero Unsplash/stock photography; zero isolated corporate logos, crests, or badges. If a named individual appears, BOTH the asset metadata and the on-screen lower-third must state their **full name and title/role**.
* **Motion**: Apply subtle `16:9` Ken Burns push/pan (`100% → 105%` over `4–8s`) or embed inside an `INSET-SPOTLIGHT-CARD` frame so the image never feels static.

### `[D-SCR]` — Screen Recording
* **Purpose**: Live `1920×1080` landscape capture of the verified repo pages/modules described in Part 3 and Part 4.
* **Capture Hygiene**: Hide browser bookmarks bar, OS notifications, and unrelated tabs; use realistic, non-PII Nigerian seed data (e.g., Lagos/Abuja store names, realistic SKUs).
* **Directed Motion**: Every `[D-SCR]` shot must specify:
  - Exact verified route (e.g., `/erp/admin/pos`)
  - Cursor start/end waypoints and click ripple moments
  - `130%–160%` smooth zoom-in on dense tables, buttons, or toast confirmations so mobile/desktop viewers can read UI text effortlessly.

---

## 3. Progressive Frame Selection Matrix & Anti-Monotony Rules

| Script Part | Primary Frames | Supporting Frames | Pacing Goal |
| :--- | :--- | :--- | :--- |
| **Course Intro & Outro** | `[A-HEAD]` (≤ 10s), `[B-MGFX]` | — | Establish human trust & course continuity |
| **Part 1: Case Study** | `[C-IMG]`, `[B-MGFX]` | `[A-HEAD]` (≤ 10s) | Immersive underdog story; spotlight real setting & breaking point |
| **Part 2: Pros & Cons** | `[B-MGFX]` | `[A-HEAD]` (≤ 10s), `[C-IMG]` | Crisp paired Pro/Con infographic cards; quick narrator punches |
| **Part 3: Product Demo** | `[D-SCR]` | `[B-MGFX]` (callouts), `[A-HEAD]` (≤ 10s bridges) | Repo-grounded UI walkthrough with zoomed callouts |
| **Part 4: Tutorials** | `[B-MGFX]` (Q card) → `[D-SCR]` | `[A-HEAD]` (≤ 10s) | Pattern: Question Card → Direct UI Click-Through |

**Anti-Monotony Rule**: Never run more than **2 consecutive shots** of the exact same frame type without an explicit visual reset (e.g., zoom level change, new infographic card, or brief `≤ 10s` `[A-HEAD]` bridge).

---

## 4. Green-Screen Compositing Specification (`#00B140`)

Whenever a full-screen `[A-HEAD]` or a non-full-screen `[C-IMG]` / `[D-SCR]` asset is **not yet available** at animation time, the animator renders a pure chroma-key placeholder for later editor keying/embedding.

### 4.1 Chroma Key Standard
* **Exact Color**: **`#00B140`** (`RGB: 0, 177, 64`)
* **Matte Rules**: Flat, unshaded, 100% solid `#00B140` fill; **`0px` feather** on matte edges; zero drop shadows, gradients, reflections, or glass glare *inside* the green matte (apply bezel chrome and drop shadows strictly on layers *outside* or *behind* the matte).

### 4.2 Slot Modes (`GS-FULL` vs. `GS-INSET`)

| Mode | Use Case | Exact `1920×1080` Canvas Coordinates | Compositing Notes |
| :--- | :--- | :--- | :--- |
| **`GS-FULL`** | Unavailable full-screen `[A-HEAD]` (or full-bleed `[C-IMG]`/`[D-SCR]`) | `X:0, Y:0, W:1920, H:1080` | Animator places lower-thirds/chapter badges on `Z-3` above `#00B140` |
| **`GS-INSET` (`INSET-BROWSER-CENTER`)** | Centered `[D-SCR]` browser window inside `[B-MGFX]` | `X:160, Y:110, W:1600, H:900` (16:9) | Chrome frame on `Z-1`; pointer/callout overlays on `Z-3` |
| **`GS-INSET` (`INSET-SPLIT-LEFT-65`)** | Left-hand `[D-SCR]` or `[C-IMG]` beside right-hand bullet card | `X:72, Y:162, W:1152, H:648` (16:9) | Right side (`X:1272..1848`) holds `[B-MGFX]` summary/steps |
| **`GS-INSET` (`INSET-SPLIT-RIGHT-65`)** | Right-hand `[D-SCR]` or `[C-IMG]` beside left-hand bullet card | `X:696, Y:162, W:1152, H:648` (16:9) | Left side (`X:72..648`) holds `[B-MGFX]` question or Pro/Con hook |
| **`GS-INSET` (`INSET-SPOTLIGHT-CARD`)** | Non-full-screen `[C-IMG]` spotlight photo in story/case study | `X:120, Y:150, W:1024, H:576` (16:9) | Adjacent caption/metric card occupies right third of frame |
| **`GS-INSET` (`INSET-PIP-NARRATOR`)** | Optional `≤ 10s` `[A-HEAD]` PiP corner overlay over `[D-SCR]` | `X:1464, Y:738, W:384, H:216` (16:9) | Positioned bottom-right inside 90% Action-Safe |

### 4.3 Mandatory 5-Layer Z-Index Stack (`GS-INSET`)
1. **`Z-0` (Background Canvas)**: Branded light/neutral animated gradient or grid.
2. **`Z-1` (Container Chrome & Shadow)**: Browser bar, card border, and outer drop shadow.
3. **`Z-2` (Chroma Key Matte)**: Pure `#00B140` rectangle at exact `X, Y, W, H` coordinates (add corner tracking markers *only* if the container tilts or moves in 3D).
4. **`Z-3` (Non-Occluding Overlays)**: Animated arrows, step badges, cursor rings, or lower-thirds positioned cleanly around the matte.
5. **`Z-4` (Toggleable Reference Guide Layer)**: Non-rendered guide text displaying `Slot ID`, `Timecode`, and `Aspect 16:9` so the editor aligns the final footage in seconds before turning `Z-4` off.

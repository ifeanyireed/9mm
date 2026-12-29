---
name: demo-storyboard-and-production
description: >-
  Converts a 4-part product demo narration into a broadcast-grade 16:9
  landscape AV production script and progressive shot plan using the 4 frame
  types (<=10s Head Shot, Motion Graphic Infographic, Spotlight Image Frame,
  Screen Recording), complete editor/animator metadata, and #00B140 green-screen
  compositing slots for unavailable assets.
---

# Demo Storyboard & Production

Transforms the 4-part narration monologue into a frame-accurate **16:9 landscape** production script (`demo-script.md`) ready for video editors, motion-graphics animators, and screen-capture engineers.

## Mandatory 16:9 Landscape Rule

* **100% Landscape Mode Only**: Every shot, canvas, screen recording, image frame, and green-screen matte is authored strictly for **`16:9` Landscape (`1920×1080` Master / `3840×2160` 4K option)**. Never include vertical (`9:16`) framing or social cutdown instructions.

## The 4 Progressive Frame Types

Select frames progressively as the narration unfolds—never let one frame type stagnate:

1. **`[A-HEAD]` — Human Narrator Head Shot**:
   - **HARD CAP: `≤ 10.0 seconds` per continuous shot** (~10–23 spoken words at 140 WPM).
   - If a spoken beat exceeds 10 seconds, cut at or before `10.0s` into `[B-MGFX]`, `[C-IMG]`, or `[D-SCR]` while the narrator continues as voice-over (J-cut / L-cut).
2. **`[B-MGFX]` — Motion Graphic Animation with Infographics**:
   - Kinetic Pro/Con cards, system flowcharts, metric callouts, Q&A cards, and UI zoom/callout overlays styled in the brand's exact palette and `Dropa` typography.
3. **`[C-IMG]` — Spotlight Image Frame**:
   - Real-world photojournalism or authentic location/person/item photography (zero Unsplash/stock, zero isolated logos per `IMG-02`; full name + role lower-third for named individuals per `IMG-06`).
4. **`[D-SCR]` — Screen Recording**:
   - Clean `1920×1080` browser capture of verified repo pages/modules (`/Volumes/ReedBreedCC/ofia_ng`, `/Volumes/ReedBreedCC/compliancehub_ng`, or `/Volumes/ReedBreedCC/resultspro-suite`) with explicit cursor waypoints, click ripples, and zoom focus cues.

## Green-Screen Placeholder Protocol (`#00B140`)

Whenever a full-screen `[A-HEAD]` shot or a non-full-screen `[C-IMG]` / `[D-SCR]` frame is not yet recorded or sourced at animation time, reserve an exact chroma-key **`#00B140`** (`RGB 0, 177, 64`) slot:
* **`GS-FULL`**: Full-screen `1920×1080` (`X:0, Y:0, W:1920, H:1080`) for pending full-screen `[A-HEAD]` (or full-bleed `[C-IMG]`/`[D-SCR]`).
* **`GS-INSET`**: Non-full-screen embedded green-screen container inside an animated `[B-MGFX]` layout using named 16:9 coordinate presets (`INSET-BROWSER-CENTER`, `INSET-SPLIT-LEFT-65`, `INSET-SPLIT-RIGHT-65`, `INSET-SPOTLIGHT-CARD`, `INSET-PIP-NARRATOR`).

## References & Examples
* [Shot Types & Green-Screen Spec](./references/shot-types-and-greenscreen-spec.md) — Exact pixel bounds, Z-index stack, timing caps, and audio/safe-zone specs.
* [Script Output Template](./references/script-output-template.md) — Copy-ready `demo-script.md` structure with all 5 production manifests.
* [Sample Product Demo Script](./examples/sample-product-demo-script.md) — Gold-standard reference script demonstrating all 4 parts, all 4 frame types, and green-screen handoff.

## Validation
- Confirm every shot specifies `16:9 Landscape` and complete editor/animator metadata.
- Confirm **zero** `[A-HEAD]` shots exceed `10.0s`.
- Confirm every pending `[A-HEAD]`, `[C-IMG]`, or `[D-SCR]` shot without a ready asset has a matching `GS-FULL` or `GS-INSET` entry in the Pending Green-Screen Slots Manifest.

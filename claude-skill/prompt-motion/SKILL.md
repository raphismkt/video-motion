---
name: prompt-motion
description: Direct, design, code, score, and render studio-grade motion graphics videos (product launch films, showreels, kinetic typography, UI demos, 3D Three.js scenes, data explainers, and social reels) from code, distilled from the 248-entry Prompt Motion library. Use whenever the user asks to create a motion graphics video, promo, product launch film, showreel, kinetic type animation, animated UI demo, Three.js film, or Remotion/HTML video rendered to MP4.
---

# Prompt Motion — AI Motion Graphics Director Skill

Turn any brief, product, URL, codebase, or idea into a deterministic, beat-synced, studio-grade motion graphics MP4 built entirely in code.

## 1. Workflow (Always Follow This Order)

1. **Commit to a 1-Line Concept & Storyboard**
   - Pick a single visual metaphor (e.g., *"ink becomes type becomes architecture"*, *"a single orange dot morphs through every UI state"*).
   - Map out a **beat-by-beat or shot-by-shot storyboard** with exact timestamps, camera moves, and transitions.
   - Unless the user asks to review first, present the concept + storyboard briefly and immediately start building.

2. **Choose the Right Stack**
   | Format / Goal | Recommended Stack |
   | --- | --- |
   | 2D Showreel, Kinetic Type, Product UI, Charts, Social Ad | **Single-file HTML/CSS/Canvas/SVG** with `window.seek(t)` + Playwright + ffmpeg `tmix` |
   | 3D Spatial / Glass / Camera-driven Film | **Single-file Three.js** (CDN, `MeshPhysicalMaterial`, `RoomEnvironment`, ACES tone mapping) with `?render&t=...` mode |
   | React Component Reuse / Codebase Product Film | **Remotion** (using the real UI components, tokens, and assets) |
   | Narrated vertical Reel, story or announcement that must not look AI-made ("estilo Glossy", "objetos 3D brilhantes") | **Template 9 kit** in `assets/glossy-9x16/` (HyperFrames + GSAP + pre-rendered 3D sprites). Read `references/glossy-objects-9x16.md` first |
   | Timeline / Multi-track / GSAP Composition | **HyperFrames** or **HTML + GSAP** with deterministic timeline scrubbing |

3. **Build Deterministically (Pure Function of Time)**
   - **Zero CSS animations, zero `setInterval`/`setTimeout`, zero `Date.now()` or unseeded `Math.random()`.**
   - Every visual property must be computed purely from time `t` inside `window.seek(t)` (or `?render` mode), so any frame can be rendered at any timestamp and re-rendered identically.
   - Use **spring physics** and **exponential ease-out** written as pure functions of `t` — never linear tweens or generic CSS `ease`.
   - Apply **speed- and direction-aware motion blur** on fast camera/element moves (or render 3 subframes per frame and blend with `ffmpeg -vf tmix=frames=3`).

4. **Synthesize a Beat-Synced Soundtrack (When Audio Is Wanted)**
   - Generate procedural audio in code using Web Audio API (`OfflineAudioContext`) or Node/Python DSP:
     - Tight kick/pulse on the beat (e.g., 120–128 BPM)
     - Subtle foley/click on UI interactions
     - Risers into the hero reveal and clean impact hits on scene changes
   - Export to WAV and mux cleanly with ffmpeg.

5. **Visual QA Before Full Render (Mandatory)**
   - Before rendering all frames, render **1 keyframe per beat or per shot** and inspect every image.
   - Fix anything cluttered, off-beat, clipping, aliased, overlapping, flat, or hard to read.

6. **Final Render**
   - Render at target resolution (default `1920x1080` 16:9, `1080x1920` 9:16 Reels/TikTok, or `1080x1080` 1:1) at `60fps` (or `30fps` for fast drafts) into a clean H.264 `.mp4` (`-pix_fmt yuv420p -movflags +faststart`).

---

## 2. Art Direction & Anti-Slop Rules

### Always Do
- **Visual continuity:** Every shot grows out of the previous one — shapes, type, and color transform into the next scene instead of cutting or fading.
- **Restrained palette:** At most **3 colors + black and white** (e.g., off-white `#FDFDFB`, deep ink `#111111`, one sharp accent).
- **One strong typeface:** `Geist`, `Inter`, `Instrument Serif`, or a bold display face from Google Fonts with crisp weight hierarchy.
- **Film camera language:** Every shot uses one named move (`dolly`, `crane`, `push-in`, `rack focus`, `whip-tilt`, `orbit`), entering already in motion and never cutting on a dead-still frame.
- **Seamless loop (for showreels/loops):** Match the final frame to the first frame.

### Banned (Never Use Unless Explicitly Requested)
- Random particle bursts, neon glows on everything, lens flares, RGB split, fake camera shake.
- Crossfades or slow black fades between unrelated scenes.
- Generic purple/cyan "AI gradient" backgrounds.
- Bouncy/cartoonish easing or holds longer than `0.5s`.
- Corner HUD/telemetry clutter (`REC ●`, fake frame counters, `AI GENERATED` badges) that scream "template".
- Default Three.js materials/lighting or a slowly spinning object as the entire concept.

---

## 3. Technical Checklist & Gotchas

- **Playwright + ffmpeg pipeline (HTML `window.seek(t)`):**
  - Launch headless Chromium at exact viewport (`1920x1080`, `deviceScaleFactor: 1` or `2`).
  - Wait for `document.fonts.ready` before frame 0.
  - Step `t = frame / fps` (or `subframe / (fps * 3)` for `tmix` motion blur), call `window.seek(t)`, capture PNG/JPEG buffer, pipe directly to `ffmpeg`.
- **Three.js gotchas:**
  - Always set `shadow.bias` / `shadow.normalBias` to avoid shadow acne.
  - Keep camera `near` and `far` planes tight so distant geometry doesn't z-fight.
  - Seed every PRNG (`mulberry32` or similar) so preview and `?render` match frame-for-frame.
  - Use `ACESFilmicToneMapping` + `PMREMGenerator` with `RoomEnvironment` for realistic reflections.

---

## 4. Bundled References

Load these only when needed for the current task:
- `references/templates.md` — 9 master prompts: **15s Showreel**, **Realtime 3D**, **Product UI Launch Film**, **Through-line Product Film**, **Social Vertical 9:16**, **Logo Reveal**, **Business Explainer**, **Recipe / Product Pour**, **Glossy Objects 9:16**.
- `references/glossy-objects-9x16.md` + `assets/glossy-9x16/` — Build guide and runnable kit for Template 9: recolourable glossy 3D objects, UI pieces, narration sync and retiming.
- `references/recipes.md` — Battle-tested recipes by category (Product UI, Kinetic Type, 3D/WebGL, Diagrams/Data, Vertical Reels, Audio Sync) + companion open-source skills.
- `references/catalog-index.md` — Complete 248-entry index from `prompt-motion.com` to draw style and structural inspiration from.
- `references/ai-x-leaders-index.md` — Complete 94-entry index from `ai-x-leaders.com/en/prompt/` (covering Blender Python, Three.js, GLSL, Explainers, Launch Films, and multi-model benchmarks).
- `references/tiktok-30-index.md` — 30 curated, code-recreatable TikTok motion styles (SaaS UI, Kinetic Type, Apple-Style Minimal, Logo Reveals, Bento UI, Editorial Explainers).

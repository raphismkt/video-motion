---
index: 1
title: "Dark Bento Telemetry SaaS Demo"
slug: "dark-bento-telemetry-saas"
url: "https://www.tiktok.com/@phoenixanimationcn/video/7651272049549200660"
creator: "@phoenixanimationcn"
likes: "229"
category: "Data / Bento UI"
polarity: "Dark Mode"
aspect_ratio: "9:16"
stack: "HTML + SVG Gauges + GSAP / window.seek(t) + Playwright/ffmpeg"
---

# 001 — Dark Bento Telemetry SaaS Demo

- **Referência TikTok:** https://www.tiktok.com/@phoenixanimationcn/video/7651272049549200660 (@phoenixanimationcn · ❤️ 229)
- **Categoria:** Data / Bento UI · **Tema:** Dark Mode · **Formato:** 9:16
- **Paleta:** #000000 void, #141416 dark bento cards, Coral #FF5A5F, Warm Orange #FF8A3D, Mint-Cyan #2CE5B5, White #FFFFFF
- **Stack sugerida:** HTML + SVG Gauges + GSAP / window.seek(t) + Playwright/ffmpeg
- **Legenda original:** This SaaS demo perfectly nails the product's core value! #MotionDesign #UIDesign #Appanimation #UImotion #SaaSAnimation

## Estudo Visual

Pure #000 canvas with floating rounded Bento telemetry cards (24/100 coral ring gauge, 10K/Day warm orange gradient card, Context Window 3,200 mint-to-cyan bar chart, Personality Profile badge) orbiting a tilted "Just type" sans-serif headline.

## Prompt Pronto para Replicar em Código

```text
<inputs>
Ask me for:
1. My brand/product name, 1-line hook or core value, and SVG logo (if applicable)
2. Brand accent color (or keep the reference palette below)
3. 2 to 4 short UI labels, metrics, or text beats to display on screen
4. Optional music track around 115–125 BPM (default: synthesize in code)
</inputs>

<direction>
A studio-grade 9:16 (1080x1920, 60fps, 12–20s) "Dark Bento Telemetry SaaS Demo" motion piece in Dark Mode (Data / Bento UI), inspired by @phoenixanimationcn's visual language.

Visual Concept & Palette:
- Reference aesthetic: Pure #000 canvas with floating rounded Bento telemetry cards (24/100 coral ring gauge, 10K/Day warm orange gradient card, Context Window 3,200 mint-to-cyan bar chart, Personality Profile badge) orbiting a tilted "Just type" sans-serif headline.
- Palette: #000000 void, #141416 dark bento cards, Coral #FF5A5F, Warm Orange #FF8A3D, Mint-Cyan #2CE5B5, White #FFFFFF.
- Typography: Clean geometric/neo-grotesque sans-serif (Inter / Geist, tight tracking -0.03em to -0.05em) with clear scale and weight hierarchy.
- Continuity: Zero hard unmotivated cuts — every state morphs, unfolds, or rack-focuses seamlessly from the previous element.
- Motion physics: Snappy spring overshoot and exponential ease-out (power3.out / expo.out) computed purely from time; subtle directional motion blur on fast moves.
- Safe zones: Keep all primary typography and hero UI inside the center 70% vertical band (avoid bottom 20% caption zone and right 12% TikTok/Reels HUD).

Banned: generic purple/cyan AI gradients (unless explicitly in palette), random particle bursts, lens flares, RGB split, stiff linear tweens, dead holds longer than 0.6s, cluttered templates.
</direction>

<structure>
120 BPM (12–18 seconds):
- Hook (0.0–2.5s): Immediate motion on frame 0 introducing the hero mark, UI frame, or bold kinetic headline.
- Build & Core Sequence (2.5–11.0s): 2–3 rhythmic beats showcasing the signature visual motif (data / bento ui) with continuous camera/element momentum and crisp micro-interactions.
- Payoff & Lockup (11.0–15.0s): Strongest visual transformation resolving cleanly into the brand mark + 1-line CTA (matching frame 0 if loopable).
</structure>

<build>
1. One self-contained HTML file (1080x1920) using HTML + SVG Gauges + GSAP / window.seek(t) + Playwright/ffmpeg. Every visual property is computed deterministically inside window.seek(t) — no CSS transitions, no timers, no unseeded Math.random.
2. Synthesize a minimal, beat-synced soundtrack with Web Audio API (OfflineAudioContext): soft sub-kick on the beat, subtle UI clicks/whooshes on state morphs, and a clean hit on the closing lockup. Export to WAV.
3. Render with Playwright at 60fps (3 subframes blended with ffmpeg tmix for natural motion blur) and mux the WAV audio into H.264 MP4 (-pix_fmt yuv420p -movflags +faststart).
4. Before full render, export 4–6 keyframe stills (hook, mid-sequence beats, payoff, end card) and inspect for legibility, contrast, and safe-zone clearance.
</build>

<start>
Ask me for the inputs above, then present the beat-by-beat storyboard and 4–6 keyframe stills before rendering the final MP4.
</start>
```

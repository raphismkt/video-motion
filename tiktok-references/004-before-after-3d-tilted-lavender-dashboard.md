---
index: 4
title: "Before/After 3D-Tilted Lavender Dashboard"
slug: "before-after-3d-tilted-lavender-dashboard"
url: "https://www.tiktok.com/@ping_motiongraphics/video/7672730794317597972"
creator: "@ping_motiongraphics"
likes: "94"
category: "SaaS UI Motion"
polarity: "Light Mode"
aspect_ratio: "9:16"
stack: "HTML + CSS 3D / Three.js + window.seek(t) + Playwright/ffmpeg"
---

# 004 — Before/After 3D-Tilted Lavender Dashboard

- **Referência TikTok:** https://www.tiktok.com/@ping_motiongraphics/video/7672730794317597972 (@ping_motiongraphics · ❤️ 94)
- **Categoria:** SaaS UI Motion · **Tema:** Light Mode · **Formato:** 9:16
- **Paleta:** Pure White #FFFFFF, Cool Lavender #EDE9FE to #8B5CF6, Slate #1E293B, Frosted Glass highlights
- **Stack sugerida:** HTML + CSS 3D / Three.js + window.seek(t) + Playwright/ffmpeg
- **Legenda original:** We made this SaaS interface feel cinematic. UI animation, 3D motion design and product storytelling by PING Studio.

## Estudo Visual

Vertical split "Before / After" SaaS UI showcase: flat white data-table mockup on top transforming into a 3D perspective-tilted lavender/lilac glassmorphic dashboard with soft directional lighting and floating UI shards below.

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
A studio-grade 9:16 (1080x1920, 60fps, 12–20s) "Before/After 3D-Tilted Lavender Dashboard" motion piece in Light Mode (SaaS UI Motion), inspired by @ping_motiongraphics's visual language.

Visual Concept & Palette:
- Reference aesthetic: Vertical split "Before / After" SaaS UI showcase: flat white data-table mockup on top transforming into a 3D perspective-tilted lavender/lilac glassmorphic dashboard with soft directional lighting and floating UI shards below.
- Palette: Pure White #FFFFFF, Cool Lavender #EDE9FE to #8B5CF6, Slate #1E293B, Frosted Glass highlights.
- Typography: Clean geometric/neo-grotesque sans-serif (Inter / Geist, tight tracking -0.03em to -0.05em) with clear scale and weight hierarchy.
- Continuity: Zero hard unmotivated cuts — every state morphs, unfolds, or rack-focuses seamlessly from the previous element.
- Motion physics: Snappy spring overshoot and exponential ease-out (power3.out / expo.out) computed purely from time; subtle directional motion blur on fast moves.
- Safe zones: Keep all primary typography and hero UI inside the center 70% vertical band (avoid bottom 20% caption zone and right 12% TikTok/Reels HUD).

Banned: generic purple/cyan AI gradients (unless explicitly in palette), random particle bursts, lens flares, RGB split, stiff linear tweens, dead holds longer than 0.6s, cluttered templates.
</direction>

<structure>
120 BPM (12–18 seconds):
- Hook (0.0–2.5s): Immediate motion on frame 0 introducing the hero mark, UI frame, or bold kinetic headline.
- Build & Core Sequence (2.5–11.0s): 2–3 rhythmic beats showcasing the signature visual motif (saas ui motion) with continuous camera/element momentum and crisp micro-interactions.
- Payoff & Lockup (11.0–15.0s): Strongest visual transformation resolving cleanly into the brand mark + 1-line CTA (matching frame 0 if loopable).
</structure>

<build>
1. One self-contained HTML file (1080x1920) using HTML + CSS 3D / Three.js + window.seek(t) + Playwright/ffmpeg. Every visual property is computed deterministically inside window.seek(t) — no CSS transitions, no timers, no unseeded Math.random.
2. Synthesize a minimal, beat-synced soundtrack with Web Audio API (OfflineAudioContext): soft sub-kick on the beat, subtle UI clicks/whooshes on state morphs, and a clean hit on the closing lockup. Export to WAV.
3. Render with Playwright at 60fps (3 subframes blended with ffmpeg tmix for natural motion blur) and mux the WAV audio into H.264 MP4 (-pix_fmt yuv420p -movflags +faststart).
4. Before full render, export 4–6 keyframe stills (hook, mid-sequence beats, payoff, end card) and inspect for legibility, contrast, and safe-zone clearance.
</build>

<start>
Ask me for the inputs above, then present the beat-by-beat storyboard and 4–6 keyframe stills before rendering the final MP4.
</start>
```

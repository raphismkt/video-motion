---
index: 27
title: "Minimal Floating Video-Preview Card & Cursor"
slug: "minimal-floating-preview-card-cursor"
url: "https://www.tiktok.com/@beingmayy/video/7640155283758583060"
creator: "@beingmayy"
likes: "152.1K"
category: "Apple-Style Minimal"
polarity: "Light Mode"
aspect_ratio: "9:16"
stack: "HTML + Bezier Cursor Choreography + Spring Card + window.seek(t)"
---

# 027 — Minimal Floating Video-Preview Card & Cursor

- **Referência TikTok:** https://www.tiktok.com/@beingmayy/video/7640155283758583060 (@beingmayy · ❤️ 152.1K)
- **Categoria:** Apple-Style Minimal · **Tema:** Light Mode · **Formato:** 9:16
- **Paleta:** Pale Slate #E8ECF2, Pure White #FFFFFF card, Deep Charcoal #16181D thumbnail, Soft Ambient Shadow
- **Stack sugerida:** HTML + Bezier Cursor Choreography + Spring Card + window.seek(t)
- **Legenda original:** Remake The intro video of Bart_VFX

## Estudo Visual

Crisp white floating rounded UI card with soft ambient drop shadow on a clean pale slate background, housing a miniature dark video thumbnail preview, clean sans label ("the mechanics"), and pointer hand cursor.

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
A studio-grade 9:16 (1080x1920, 60fps, 12–20s) "Minimal Floating Video-Preview Card & Cursor" motion piece in Light Mode (Apple-Style Minimal), inspired by @beingmayy's visual language.

Visual Concept & Palette:
- Reference aesthetic: Crisp white floating rounded UI card with soft ambient drop shadow on a clean pale slate background, housing a miniature dark video thumbnail preview, clean sans label ("the mechanics"), and pointer hand cursor.
- Palette: Pale Slate #E8ECF2, Pure White #FFFFFF card, Deep Charcoal #16181D thumbnail, Soft Ambient Shadow.
- Typography: Clean geometric/neo-grotesque sans-serif (Inter / Geist, tight tracking -0.03em to -0.05em) with clear scale and weight hierarchy.
- Continuity: Zero hard unmotivated cuts — every state morphs, unfolds, or rack-focuses seamlessly from the previous element.
- Motion physics: Snappy spring overshoot and exponential ease-out (power3.out / expo.out) computed purely from time; subtle directional motion blur on fast moves.
- Safe zones: Keep all primary typography and hero UI inside the center 70% vertical band (avoid bottom 20% caption zone and right 12% TikTok/Reels HUD).

Banned: generic purple/cyan AI gradients (unless explicitly in palette), random particle bursts, lens flares, RGB split, stiff linear tweens, dead holds longer than 0.6s, cluttered templates.
</direction>

<structure>
120 BPM (12–18 seconds):
- Hook (0.0–2.5s): Immediate motion on frame 0 introducing the hero mark, UI frame, or bold kinetic headline.
- Build & Core Sequence (2.5–11.0s): 2–3 rhythmic beats showcasing the signature visual motif (apple-style minimal) with continuous camera/element momentum and crisp micro-interactions.
- Payoff & Lockup (11.0–15.0s): Strongest visual transformation resolving cleanly into the brand mark + 1-line CTA (matching frame 0 if loopable).
</structure>

<build>
1. One self-contained HTML file (1080x1920) using HTML + Bezier Cursor Choreography + Spring Card + window.seek(t). Every visual property is computed deterministically inside window.seek(t) — no CSS transitions, no timers, no unseeded Math.random.
2. Synthesize a minimal, beat-synced soundtrack with Web Audio API (OfflineAudioContext): soft sub-kick on the beat, subtle UI clicks/whooshes on state morphs, and a clean hit on the closing lockup. Export to WAV.
3. Render with Playwright at 60fps (3 subframes blended with ffmpeg tmix for natural motion blur) and mux the WAV audio into H.264 MP4 (-pix_fmt yuv420p -movflags +faststart).
4. Before full render, export 4–6 keyframe stills (hook, mid-sequence beats, payoff, end card) and inspect for legibility, contrast, and safe-zone clearance.
</build>

<start>
Ask me for the inputs above, then present the beat-by-beat storyboard and 4–6 keyframe stills before rendering the final MP4.
</start>
```

---
title: "Dark-Void Luxury SaaS UI Morph Showcase (1:1 Square, 2.5D Camera Tilt & Pinpoint Spark)"
format: "1440x1440 or 1080x1080 (1:1), 15–18s, 120–130 BPM"
stack: "HTML + CSS 3D / Three.js + window.seek(t) + Web Audio + Playwright/ffmpeg"
reference: "https://www.tiktok.com/@kaii.2111/video/7704248113451519252"
---

# Template: Dark-Void Luxury SaaS UI Morph Showcase (1:1)

Estudo e prompt baseados no vídeo `discord.mp4` de `kaii21` (`@kaii.2111`).
Ideal para showreels de UI/SaaS, lançamentos de apps/plataformas, criativos de portfólio e vitrines de produto minimalistas em **1:1 quadrado** com estética "smooth After Effects 2.5D".

---

## Prompt Pronto para Usar nos Seus Projetos

```text
<inputs>
Ask me for:
1. App / SaaS name, app icon (SVG), and primary brand color (e.g. Blurple #5865F2)
2. 3 to 4 real micro-interactions to choreograph (default: App icon with notification badge → Chat/Composer bar → Primary CTA pill → Live active state / 2-user call or dashboard)
3. Two short on-screen messages/labels (default: "Hi" / "Nice to meet you!" and CTA "Join voice")
4. Closing wordmark/signature and optional 120–130 BPM music track
</inputs>

<direction>
A silky, luxury dark-mode 1:1 square SaaS UI motion showcase (1440x1440 at 60fps, ~16–18 seconds) inspired by high-craft After Effects 2.5D UI edits. Zero background clutter, zero grids — pure focus on floating, tactile vector UI primitives in a deep obsidian void.

Void Canvas & State-Reactive Ambient Lighting:
- Pure obsidian black canvas (#060608) with a soft, state-reactive radial ambient glow behind the active focal element that cross-shifts smoothly with each UI beat:
  - Beat 1 (App Icon): Brand Indigo/Blurple (#5865F2 at ~18% opacity) + crisp Alert Red (#ED4245) notification badge "1".
  - Beat 2 (Chat / Composer): Warm cream/amber halo behind the user avatar.
  - Beat 3 (Primary CTA & Active State): Deep Emerald Green (#23A55A) glow behind the CTA pill and active status/speaking ring.
  - Outro (Wordmark): Soft pure-white ethereal bloom/halation around the centered closing wordmark.
- UI Surfaces: Matte dark surfaces (#1E1F22 / #2B2D31) with crisp 1px translucent strokes (rgba(255,255,255,0.18–0.25)) and clean pure white (#FFFFFF) icons.

Typography & Micro-State Polish:
- Clean neutral geometric/humanist sans-serif (Inter / Geist / gg sans feel): bold for usernames/titles, regular for message body, airy thin/regular tracking for the closing wordmark.
- Word-by-word color-ramp typing: incoming words fade in muted slate gray (#6D6F78) before brightening smoothly to crisp white (#F2F3F5) as the phrase completes.
- Active indicator polish: animated emerald speaking-ring arc pulsing organically around circular user avatars.

2.5D Camera Language & Zero-Cut Morph Choreography:
- Almost zero hard cuts: every UI container morphs continuously into the next state (app icon → composer bar → glowing CTA pill → live state → closing wordmark).
- 2.5D Z-Depth Parallax & Camera Bank: place floating UI layers on distinct Z-planes (e.g., foreground composer bar closer to the lens while messages sit recessed behind it). Bank and tilt the 3D camera gracefully on key beats with subtle depth-of-field blur on recessed layers.
- Signature Transitions:
  1. Comet Collapse: rapid scale-down into a glowing colored light-streak trail on a beat drop.
  2. Pinpoint Spark Morph: the entire UI collapses smoothly down to a single glowing 1px white pinpoint spark in dark ambient glow, then blooms outward into the next UI state.
- Easing: heavy After Effects speed-graph ease-out (fast, snappy acceleration into a long, buttery, frictionless exponential deceleration). Never use linear tweens or cartoonish bounce.

Banned: noisy background grids, generic purple/cyan AI gradients, particle explosions, hard unmotivated cuts, cluttered multi-panel dashboards, stiff linear motion, cheesy lens flares.
</direction>

<structure>
125 BPM (~16–17 seconds, 1:1 square, two-cycle call-and-response rhythm):
- 00:00–00:02 HOOK: Centered rounded-square app icon in dark void with pulsing red "1" badge and soft brand radial halo.
- 00:02–00:05 CHAT + 3D BANK: Morphs into floating user avatar + crisp DM messages ("Hi" → "Nice to meet you!") + bottom composer bar; 3D camera banks and pushes in with Z-depth parallax.
- 00:05–00:08 CTA → ACTIVE STATE → COMET COLLAPSE: Composer morphs into glowing emerald CTA pill ("Join voice") flanked by circular icon buttons → blooms into 2-avatar active call UI with pulsing green speaking ring and 3-part bottom control bar → collapses via glowing brand comet streak.
- 00:08–00:13 CYCLE 2 + PINPOINT SPARK: Second faster variation of chat (gray-to-white word ramp) → collapses to a single glowing pinpoint spark → expands cleanly back into the CTA pill and active state with animated speaking-ring arc.
- 00:14–00:17 OUTRO: Active UI collapses cleanly into the centered minimalist white wordmark with soft bloom on black.
</structure>

<build>
1. One self-contained HTML file at 1440x1440 using CSS 3D perspective (or Three.js) where every transform, opacity, glow, and SVG arc is computed purely from time inside window.seek(t) — zero CSS transitions, zero timers, zero unseeded Math.random.
2. Implement heavy exponential ease-out curves (cubic-bezier(0.12, 1, 0.22, 1) / custom expo-out) and SVG/CSS bloom filters + directional motion blur on fast camera banks and collapses.
3. Synthesize a sleek, moody beat-synced soundtrack with Web Audio API (OfflineAudioContext): soft deep kick on the beat, crisp glass/UI notification pop on the "1" badge, subtle click on CTA morph, airy whoosh on the pinpoint spark bloom, and a warm pad tail on the closing wordmark. Export to WAV.
4. Render with Playwright at 60fps (4 subframes blended with ffmpeg tmix for ultra-silky motion blur) and mux the WAV audio into H.264 MP4 (-pix_fmt yuv420p -movflags +faststart).
5. Before the full render, export 6 keyframe stills (app icon, 3D-tilted chat, CTA pill, active call with speaking ring, pinpoint spark, end wordmark) and verify contrast, bloom restraint, and 3D depth.
</build>

<start>
Ask me for the inputs above, then present the beat-by-beat storyboard and 6 keyframe stills before rendering the final 1:1 MP4.
</start>
```

---
title: "Dark Cockpit 3D Props & Visual Metaphors 9:16 (F1 / Hardware Aesthetic)"
format: "1080x1920 (9:16), 35–46s, 115–125 BPM"
stack: "HTML + Three.js / CSS 3D + GSAP / window.seek(t) + Web Audio + Playwright/ffmpeg"
reference: "https://www.tiktok.com/@mateus.curta.ia/video/7723584769585417480"
---

# Template: Dark Cockpit 3D Props & Visual Metaphors (9:16)

Estudo e prompt baseados no vídeo de `@mateus.curta.ia` (*"5 plugins para instalar antes de usar o Claude Code"*).
Ideal para vídeos de autoridade em IA/tech, lançamentos de ferramentas, listas de 5 itens com **tema visual unificado**, **objetos 3D táteis (keycaps/cubos)** e **metáforas visuais instantâneas** em 100% Dark Mode.

---

## Os 5 Plugins Open-Source Citados na Referência

1. **Playwright** (Microsoft) — dá visão e controle real de navegador ao Claude (`abre → clica → confere → conserta`).
2. **OmniRoute** — roteia tarefas para outros modelos/provedores (ex.: GPT) quando o Claude bate no limite.
3. **Headroom** — comprime o contexto (logs repetidos, histórico antigo) para reduzir o custo de tokens.
4. **Humanizer** (`@blader`) — remove padrões robóticos de escrita de IA (baseado no guia da Wikipedia).
5. **Marketing Skills** (Corey Haines) — pacote de skills de `COPY`, `SEO`, `ANÚNCIO` e `E-MAIL`.

---

## Prompt Pronto para Usar nos Seus Projetos

```text
<inputs>
Ask me for:
1. Video topic, theme metaphor (default: F1 Race Start / Hardware Cockpit), and hook line
2. The 3 to 5 items/tools (name, icon concept, and 1 visual metaphor for what each solves)
3. Hero brand/object color (default: Signal Coral-Red #FF2E38 + Terracotta #D96B3E hero cube)
4. Trigger keyword for the CTA comment funnel (e.g. "Comenta LARGADA" + @handle)
5. Target duration: 35–45 seconds (9:16 vertical, 1080x1920)
</inputs>

<direction>
A high-craft, 100% dark-mode 9:16 vertical motion video (1080x1920 at 60fps) with a cohesive hardware/F1-cockpit visual world, combining 3D tactile props (beveled keycaps, glowing cubes, physical metaphors) with crisp 2D motion-UI cards and tactile white paper/card props for high contrast.

Atmosphere & Palette:
- Unified dark canvas (#060608 obsidian black) bathed in a soft radial dark-crimson ambient vignette (#2A070A / #4A0B10) and out-of-focus floating red UI bokeh shapes in deep background Z-planes.
- Primary Accent: Signal Coral-Red (#FF2E38) with tight neon rim-glow on borders, active pills, keycap icons, and gantry lights.
- Contrast Props: Pure crisp white (#F8F8FA) ONLY on tactile physical/UI props (torn zig-zag paper receipts, printed task slips, clean message cards) so key explanations pop effortlessly off the dark stage.
- Hero Object: One recurring 3D beveled hero cube (e.g., terracotta #D96B3E with warm rim light) that reappears and transforms across chapters instead of inventing unrelated slides.

Typography & Editorial Captions:
- Persistent Top HUD: 7 thin horizontal story progress segments (active = glowing #FF2E38, completed = white, upcoming = dim) + centered wide-tracked uppercase micro-label with glowing red dot ("• 1 // ITEM NAME").
- Kinetic Captions (Upper Third, y ~22–28%): Clean medium-weight white geometric sans (Inter / SF Pro, tight tracking) mixed INLINE with a high-contrast red italic editorial serif (Instrument Serif Italic, #FF2E38) strictly for punchy action verbs and keywords ("cinco", "conserta", "comprime", "robô", "LARGADA").
- Reveal words rapidly with Gaussian/directional blur-to-sharpness (blur 10px → 0px) synced to voiceover cadence.
- Glowing red-bordered dark pill badges ([red icon] Tool Name) introduce each chapter cleanly.

Visual Metaphors Over Raw Code (1 Tactile Metaphor Per Chapter):
- Hook: 3D race-start gantry (5 circular lights igniting 1→5 in glowing red) over a checkered start line + hero cube + row of 5 glossy black 3D-beveled keycap icon tiles.
- Item 1 (Vision/Testing): Hero cube wearing a glossy black blindfold visor → transitions via Z-axis rack-focus into a dark-glass browser mock with 4 sequential pill steps lighting up left-to-right ("abre → clica → confere → conserta").
- Item 2 (Routing/Fallback): Side-by-side backlit 3D beveled blocks (Brand A + Brand B) printing out a crisp white paper task slip.
- Item 3 (Cost/Compression): White paper receipt with a zig-zag torn bottom edge showing horizontal progress bars that fill and turn red on wasteful items, ending on a wide red "total cost" bar.
- Item 4 (Quality/Humanizing): Glossy 3D dark robot head with glowing red eyes clears away to reveal a clean white message card stamped with a metallic silver emblem.
- Item 5 (Toolkit/Capabilities): 2×2 grid of glossy black 3D-beveled hardware keycaps with glowing red line icons and uppercase labels (e.g., COPY, SEO, ANÚNCIO, E-MAIL) above the checkered line.
- CTA Outro: Glossy red-rimmed dark comment capsule with @handle avatar + red up-arrow button; a 3D metallic cursor clicks and types the trigger keyword, followed by a dark-glass DM notification card ("Aqui está a lista completa").

Camera, Depth & Easing:
- Use Z-axis rack-focus transitions: push/pull foreground UI props into sharp focus while background 3D keycaps/gantry soften into deep crimson bokeh.
- Snappy exponential ease-out (power3.out / expo.out) and subtle spring settles; zero robotic linear tweens.
- Keep all critical elements inside the 9:16 safe zone (avoid bottom 20% and right 12%).

Banned: light-mode full-screen flashes, purple AI gradients, raw messy screen recordings, generic stock footage, stiff linear easing, cluttered walls of text.
</direction>

<structure>
~120 BPM (6–7 seconds per chapter, ~44s total):
- 00:00–00:05 HOOK (• INTRO): Gantry lights ignite 1→5 → hero cube + 5 glossy 3D keycaps reveal on the beat.
- 00:06–00:40 CHAPTERS 1..5 (• 1 // NAME .. • 5 // NAME): HUD segment advances → glowing red-bordered pill badge + inline sans/red-italic-serif caption → bespoke 3D/tactile metaphor animates sequentially.
- 00:41–00:45 CTA (• O MATERIAL): 3D cursor types trigger word into glowing red-rimmed comment capsule → DM delivery notification card pops in.
</structure>

<build>
1. One self-contained HTML file at 1080x1920 using Three.js (or layered CSS 3D + SVG/Canvas with realistic specular highlights and crimson rim lighting) driven deterministically by window.seek(t) — zero timers, zero unseeded Math.random.
2. Synthesize a crisp dark-tech soundtrack with Web Audio API (OfflineAudioContext): F1 start beeps (5 rising tones) in the hook, subtle dark sub-pulse, mechanical keycap clicks on 3D button pops, paper-print/receipt SFX, and a clean click + notification chime on the CTA. Export to WAV.
3. Render with Playwright at 60fps (3 subframes blended with ffmpeg tmix for motion blur) and mux WAV audio into H.264 MP4 (-pix_fmt yuv420p -movflags +faststart).
4. Before full render, export 1 keyframe per chapter (7 stills) and inspect lighting, legibility, safe zones, and contrast.
</build>

<start>
Ask me for the inputs above, then present the 7-chapter visual-metaphor storyboard and 7 keyframe stills before rendering the final 9:16 MP4.
</start>
```

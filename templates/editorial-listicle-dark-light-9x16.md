---
title: "Editorial Listicle 9:16 (Alternating Dark/Light + Bespoke Micro-UI Cards)"
format: "1080x1920 (9:16), 30–45s, 115–125 BPM"
stack: "HTML + GSAP / window.seek(t) + Web Audio + Playwright/ffmpeg"
reference: "https://www.tiktok.com/@mateus.curta.ia/video/7719499952720006421"
---

# Template: Editorial Listicle 9:16 (Alternating Dark ↔ Light + Micro-UI Cards)

Estudo e prompt baseados no vídeo de `@mateus.curta.ia` (*"5 ferramentas grátis pra fazer vídeo com o Claude"*).
Ideal para vídeos educativos, listas ("5 ferramentas...", "4 passos...", "3 erros..."), tutoriais de produto/IA e criativos de autoridade em 9:16.

---

## As 5 Ferramentas Citadas na Referência

1. **Gemini (Visão + Áudio para o Claude):** `https://github.com/bradautomates/claude-video`
2. **GSAP Skills (8 skills oficiais da GreenSock):** `https://github.com/greensock/gsap-skills`
3. **Motion Skills (56 skills / 19 pacotes):** `https://github.com/iart-ai/motion-skills/`
4. **Claude Mem (memória persistente de projeto):** `https://github.com/thedotmack/claude-mem`
5. **Impeccable (auditoria anti-"cara de IA"):** `https://github.com/pbakaus/impeccable`

---

## Prompt Pronto para Usar nos Seus Projetos

```text
<inputs>
Ask me for:
1. Video topic & hook (e.g. "5 free tools to...", "4 steps to...", "3 mistakes...")
2. The 3 to 5 items/chapters (name, 1-line subtitle or URL, and what each one does)
3. Primary accent color (default: Coral-Red #E6393F + Deep Crimson #5A131A glow)
4. Final CTA (e.g. "Comente X para receber o link no direct" + @handle)
5. Target duration: 30–45 seconds (9:16 vertical, 1080x1920)
</inputs>

<direction>
An ultra-clean, high-retention 9:16 editorial listicle video (1080x1920 at 60fps) that teaches or presents 3–5 tools/steps using bespoke interactive micro-UI cards instead of messy screen recordings.

Alternating Polarity (Dark ↔ Light per chapter):
- Strictly alternate every chapter between:
  - Dark Mode: obsidian black (#0B0708) with a soft radial deep-crimson ambient vignette (#4A1016 / #5A131A) in the center/corners, dark cards (#161213) with subtle 1px translucent borders (rgba(255,255,255,0.08)), and warm off-white text (#FAF7F5).
  - Light Mode: warm alabaster off-white (#F5F1F0) with a faint blush corner tint (#EEDADB), crisp white cards (#FFFFFF) with soft multi-layer elevation shadows, and obsidian ink text (#0B0708).
- Pattern: Hook (Dark) → Item 1 (Light) → Item 2 (Dark) → Item 3 (Light) → Item 4 (Dark) → Item 5 (Light) → CTA (Dark).
- Strict 4-color system (#0B0708, #FAF7F5, #5A131A, #E6393F) + muted emerald (#1E6F4E) ONLY for tiny status pills ("✓ oficial", "• ativa").

Typography & Kinetic Captions:
- Primary typeface: Inter Tight (weights 500–600, tracking -0.02em to -0.03em) for headlines, UI labels, and kinetic captions.
- Editorial accent typeface: high-contrast italic serif (Instrument Serif / Newsreader Italic) in coral-red (#E6393F) ONLY for single emphasis words in the hook/key beats.
- Kinetic captions: word-by-word Gaussian blur-to-focus reveal (blur 8px → 0px, opacity 0 → 1, subtle upward settle) positioned consistently in the upper-third safe zone (~28%–35% from top) directly above the centered hero card.

Persistent Top HUD & Locked Stage:
- Top story-style progress bar divided into N+2 thin horizontal segments (Hook + N items + CTA): active segment in coral-red (#E6393F), completed in solid foreground color, upcoming dimmed.
- Centered micro-header directly under the bar: "• CHAPTER NAME" in tracked uppercase sans.
- Keep the hero card anchored at the exact same centered Y-position across polarity flips so the viewer's eye never hunts for the focal point.

Bespoke Micro-UI Cards (Never Raw Screen Recordings):
- Every item gets a custom, stripped-down, hyper-legible SaaS widget card (border-radius 22px) with a consistent top header row: [icon] Item Name · subtitle/repo · progress dots (••··· 2/5).
- Animate each card from clean skeleton placeholder bars into populated UI metaphors matching the item's concept:
  - Orbital hub diagram with thin radial connector lines + bottom prompt input bar (for the Hook)
  - Filmstrip + vertical bar waveform + pill toggles (for video/audio tools)
  - Interactive easing curve visualizer with moving dots & ghost trails (for motion/animation concepts)
  - Compact micro-icon matrix + category filter pills + 3-step horizontal flow (① → ② → ③)
  - Token/memory inspector cards (Font sample, 4 circular color swatches, strikethrough anti-pattern pills)
  - Clean browser wireframe with coral-red "× critique" badges popping onto flawed elements
  - Minimal DM / link-delivery card preview (for the CTA end card)

Motion & Transitions:
- Use GSAP-grade exponential ease-out (power3.out / expo.out) — zero linear/robotic movement.
- Use micro-staggers across icon grids and skeleton-to-content reveals.
- Use hard polarity flips anchored by the HUD + occasional full-width solid coral-red (#E6393F) vertical block wipes between chapters.
- Keep all key elements inside the 9:16 safe zone (avoid bottom 20% caption zone and right 12% TikTok/Reels action icons).

Banned: purple AI gradients, emojis inside headings, noisy raw screen recordings, generic stock B-roll, linear tweens, particle bursts, neon glows, holds longer than 0.6s.
</direction>

<structure>
~120 BPM (5–6 seconds per chapter, ~35–44s total):
- Chapter 0 (Hook · Dark): Bold sans + red italic serif headline → central brand/tool hub with orbiting icon tiles + bottom prompt input bar.
- Chapters 1..N (Items · Alternating Light/Dark): Top HUD advances 1 segment → kinetic blur-to-focus caption phrase in upper third → centered bespoke micro-UI card populates from skeleton bars into its live visual metaphor.
- Final Chapter (CTA · Dark): Solid coral-red vertical wipe resolves into a clean dark DM preview card showing the @handle and clickable resource link attachment.
</structure>

<build>
1. One self-contained HTML file at 1080x1920 (using GSAP or deterministic window.seek(t) with zero CSS animations and zero unseeded Math.random).
2. Synthesize a subtle, crisp editorial soundtrack with Web Audio API (OfflineAudioContext): muted rhythmic pulse, soft UI clicks on skeleton pops and pill activations, clean whoosh on polarity flips and red block wipes. Export to WAV.
3. Render with Playwright at 60fps (3 subframes blended with ffmpeg tmix for motion blur) and mux the audio into H.264 MP4 (-pix_fmt yuv420p -movflags +faststart).
4. Before full render, export 1 keyframe per chapter (Hook, Items 1..N, CTA) and verify legibility, safe zones, and strict 4-color consistency.
</build>

<start>
Ask me for the inputs above, then show me the chapter-by-chapter storyboard (with the micro-UI metaphor for each item) and keyframe stills before rendering the final 9:16 MP4.
</start>
```

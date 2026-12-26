---
title: "Viral Light-Mode 9:16 Motion Reel (Estudo TikTok: Apple UI + Dot-Grid 2.5D + Liquid Morph)"
format: "1080x1920 (9:16), 15–25s, 110–120 BPM"
stack: "HTML + window.seek(t) + SVG/Canvas + Web Audio + Playwright/ffmpeg"
references:
  - "https://www.tiktok.com/@oto.criativo/video/7555954198647590156"
  - "https://www.tiktok.com/@danushkmotion/video/7613879612723957012"
  - "https://www.tiktok.com/@animaz.motion.gra/video/7548983502746750264"
---

# Template: Viral Light-Mode 9:16 Motion Reel

Prompt mestre criado a partir do estudo quadro a quadro de 3 referências de alta retenção no TikTok:
1. **`@oto.criativo`** — *Apple-Style Minimalist UI & Optical Rack-Focus* (telas nativas iOS/Pix/iMessage, foco óptico em texto, contraste de peso/cor, espaço negativo limpo).
2. **`@danushkmotion`** — *Dot-Grid 2.5D Card Storytelling* (fundo dot-grid + arcos tracejados, recorte P&B com tipografia *atrás* da cabeça, timeline vertical de nós, morph de card inteiro para pill badge).
3. **`@animaz.motion.gra`** — *2D Liquid Vector & Logo Morph* (monocromático de alto contraste, splash/metaball líquido formando a marca, squash-and-stretch elástico e loop fechado).

---

## Prompt Mestre (Pronto para Copiar e Adaptar)

```text
<inputs>
Ask me for:
1. Brand/product name and 1-line offer (what it solves + final CTA)
2. One hero accent color (e.g., iOS Blue #007AFF, Royal Purple #4B227A, or Cobalt #002BFF)
3. 3 to 4 proof points or steps (for the vertical node timeline or native UI cards)
4. Optional: a subject photo/cutout (rendered in high-contrast B&W) + brand SVG logo
5. Target duration: 15–22 seconds (9:16 vertical, 1080x1920)
</inputs>

<direction>
A high-retention, light-mode 9:16 vertical motion graphics reel (1080x1920 at 60fps) combining Apple-keynote UI minimalism, 2.5D editorial card depth, and liquid vector morphing.

Canvas & Palette:
- Airy light-mode background (#F5F5F7) with a subtle 1px geometric dot-matrix grid (#E2E2E7) and faint curved dashed orbital arcs sweeping across opposing corners.
- Generous negative space (55–70% breathing room).
- Strict palette: #FFFFFF surfaces, #1D1D1F charcoal ink, muted gray #86868B for setup words, ONE hero accent color (my brand accent), plus optional Emerald #00C853 solely for confirmation checkmarks.

Typography & Kinetic Rules:
- Tight-tracked neo-grotesque sans-serif (Inter / Geist, tracking -0.04em to -0.05em).
- Use weight and opacity contrast on the same baseline (muted regular gray setup word + crisp bold charcoal/accent hero word), plus occasional letter-spacing expansion ("m a i s") for emphasis.
- Use optical Gaussian rack-focus transitions: hero words snap from 14px blur into razor-sharp focus like a camera lens pull.
- Use 2.5D Z-layering when showing a person/object: place giant bold typography BEHIND a high-contrast B&W cutout so the subject breaks the text plane.

Zero-Cut Continuity & Signature Moves:
- Never hard-cut between unrelated screens. Every scene morphs out of the previous element:
  1. Opening hook with directional motion blur + crisp native UI micro-proof (e.g., payment/confirmation receipt card or metric pill flanked by soft out-of-focus floating bokeh badges on distinct Z-planes).
  2. Tactile rounded hero card (radius 28–36px, soft ambient shadow, subtle diagonal glossy sheen) where a crisp vertical line draws downward from the card's bottom edge, popping sequential circular timeline nodes with clean left-aligned labels.
  3. Native UI proof beat (animated iOS toggle switches flipping on the beat OR a crisp iMessage-style chat bubble exchange ending on a delivered file/result card).
  4. Signature Morph: the large hero card smoothly collapses, squashes, and glides into a small glossy pill badge inline with the closing headline ("let's make something [good.]" / final promise).
  5. End Logo Lockup: organic 2D liquid metaball / vector splash coalesces cleanly into the brand mark + wordmark with snappy overshoot, ready to loop seamlessly.

Motion Physics:
- Snappy spring easing and exponential ease-out (cubic-bezier(0.16, 1, 0.3, 1)) written as pure functions of time.
- Directional motion blur on fast whip entrances; real-time Gaussian depth-of-field blur separating foreground, focal plane, and background.
- Keep all key visuals inside the 9:16 safe zone (avoid bottom 20% caption area and right 12% TikTok/Reels action bar).

Banned: dark neon clichés, generic AI gradients, particle explosions, lens flares, RGB split, stiff linear tweens, dead holds longer than 0.6s, cluttered templates.
</direction>

<structure>
112 BPM (approx. 18–20 seconds, 9:16 vertical):
- 0.0–2.5s HOOK: Directional motion-blurred entrance into a native proof UI card (checkmark/metric) with out-of-focus floating foreground/background bokeh icons.
- 2.5–6.5s CONTEXT (2.5D Card): Tactile accent hero card with giant typography layered behind a high-contrast B&W subject cutout (or product visual).
- 6.5–10.5s TIMELINE / STEPS: Vertical accent stroke draws downward from the card's bottom edge, popping 3–4 sequential circular nodes on the beat as the camera gently reframes downward.
- 10.5–14.5s NATIVE UI PROOF: Optical rack-focus text pull ("E o melhor...") into crisp native UI interaction (iOS toggles flipping on the beat or fast iMessage chat + file card delivery).
- 14.5–17.5s SIGNATURE MORPH: Hero card collapses and morphs directly into an inline glossy pill badge completing the final statement.
- 17.5–20.0s LOGO LOCKUP: Liquid vector/metaball morph resolves into the clean brand logo + CTA (optional hand-drawn curved arrow guiding attention) with seamless loop reset.
</structure>

<build>
1. One self-contained HTML file at 1080x1920. Compute every visual property purely from time inside window.seek(t): no CSS animations, no timers, no unseeded Math.random.
2. Implement spring physics and exponential ease-out as pure functions of t. Use SVG feGaussianBlur (with separate x/y stdDeviation) for directional motion blur and rack-focus depth of field, and an SVG gooey/metaball filter for the final liquid logo morph.
3. Synthesize a crisp, minimal beat-synced soundtrack with Web Audio API (OfflineAudioContext): soft sub-kick on the beat, subtle iOS click/pop SFX on toggles and chat bubbles, soft whoosh on the card-to-pill morph, and a clean chime on the final logo lockup. Export to WAV.
4. Render with Playwright at 60fps (3 subframes blended via ffmpeg tmix for smooth motion blur) and mux the WAV audio into H.264 MP4 (-pix_fmt yuv420p -movflags +faststart).
5. Before the full render, export 6 keyframe stills (hook, 2.5D card, timeline, native UI, card-to-pill morph, logo lockup) and inspect them to fix any overlap, clipping, or safe-zone issues.
</build>

<start>
Ask me for the inputs above, then present the beat-by-beat storyboard and 6 keyframe stills before rendering the final 9:16 MP4.
</start>
```

---

## Variações Rápidas (Se Quiser Usar Apenas 1 dos 3 Estilos)

- **Só estilo `@oto.criativo` (Apple UI + Rack-Focus):** remova a seção de recorte P&B/dot-grid e use fundo `#FFFFFF` puro, cards bento com borda `#E5E5EA`, toggles `#007AFF`, bolhas de iMessage e transições puras de foco óptico (*rack-focus*).
- **Só estilo `@danushkmotion` (Dot-Grid + 2.5D Card + Timeline):** foque no fundo `#F2F2F4` com dot-grid e arcos tracejados, card escuro brilhante com tipografia atrás do recorte P&B, timeline vertical de nós e morph do card para pill badge.
- **Só estilo `@animaz.motion.gra` (Logo/Mascote 2D Líquido em Loop 8s):** trave a câmera centralizada, use fundo pastel (`#F7EFF7`) + tinta monocromática forte (`#002BFF`) sem sombras/gradientes, splash/metaball líquido formando a marca e squash-and-stretch elástico fechando em loop perfeito.

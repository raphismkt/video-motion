# Prompt Motion — Master Templates

Use these as structural blueprints and adapt `<inputs>`, `<direction>`, and `<structure>` to the user's brand, product, or story.

---

## Template 1: 15-Second Motion Showreel (120 BPM Loop)

Best for: Showreels, brand sizzles, kinetic typography + shape morphing + 2D-to-3D + UI/data moments.

```text
<direction>
A 15-second motion design showreel that proves you are a world-class motion designer.
Concept: commit to one visual metaphor in a single line before starting (e.g., "ink becomes type becomes architecture").
Every shot is made out of the previous one: shapes, type and color transform into the next scene instead of cutting or fading.
One typeface (Geist, Inter, or a bold display face from Google Fonts), a palette of at most three colors plus black and white, one consistent camera language.
Show range: kinetic type, shape morphing, a 2D-to-3D moment, a data or UI moment, and an end title. Give each one an equal share of the time.
Banned: particle bursts, glows, lens flares, camera shake, RGB split, crossfades, generic gradients, bouncy easing, holds longer than half a second, anything that looks like a template.
</direction>

<structure>
120 BPM, something happens on every beat.
First bar: hook. Then one technique per bar, each flowing out of the last. Last full bar: the strongest moment. Final half bar: end title, and the final frame matches the first so it loops.
</structure>

<build>
1. One HTML file at 1920x1080. Every style is computed from time inside window.seek(t): no CSS animations, no timers, no state carried between frames.
2. Use spring and exponential easing written as functions of time. Blur follows speed and direction on fast moves.
3. Write a soundtrack in code with the Web Audio API (OfflineAudioContext): a kick on every beat, a riser into the last full bar, a hit on each scene change. Render it to WAV.
4. Render with Playwright at 60fps, 3 subframes per frame blended with ffmpeg tmix for motion blur, then mux the audio.
5. Before the full render, render one frame per beat and look at them. Fix anything cluttered, off the beat, overlapping or hard to read.
</build>
```

---

## Template 2: Realtime 3D Film (Three.js Single-File)

Best for: Spatial showcases, 3D product reveals, architectural/gallery fly-throughs, tactile glass/metal motion.

```text
<direction>
Build a 3D motion film as one self-contained HTML page with Three.js.
Style: soft daylight and clean negative space, high-craft palette (black, white, one sharp accent), Geist typography.
Design around one unforgettable signature shot (e.g., a crane/pull-back where scattered 3D cards resolve into the brand wordmark from above). Build every preceding shot toward it.
Camera: a film camera, not orbit controls. Every shot uses one named move (dolly, crane, orbit, push-in, rack focus), eased in and out, and the camera never passes through geometry.
Light and materials: key, fill and rim light with soft shadows, an environment map for reflections, fog for depth, physically based materials with varied roughness, ACES tone mapping. Nothing should look like a default material.
Motion: objects react to each other (what is hit moves, what is near lights up), driven by springs or simple physics, never linear tweens.
Banned: default materials and lighting, floating text labels, glows on everything, a slowly spinning object as the whole idea, anything that looks like a tech demo.
</direction>

<build>
1. One HTML file, Three.js from a CDN, no build step. Model everything in code.
2. Use MeshPhysicalMaterial, a PMREM environment from RoomEnvironment, soft shadows, ACES tone mapping and antialiasing. Add depth of field only on shots that need it.
3. Hold 60fps in preview on a laptop.
4. Add a ?render mode where every frame is computed from time (seeded randomness, no clock), so it can be captured with Playwright into an MP4 at 1920x1080.
5. Capture one frame per shot, inspect them, and fix anything flat, aliased, clipping or hard to read.
</build>

<gotchas>
Set shadow bias, or surfaces get striped acne. Keep near and far planes tight, or distant surfaces flicker. Seed every random number, or the render will not match the preview.
</gotchas>
```

---

## Template 3: Product UI Launch Film (12–20s Keynote Sting)

Distilled from the top Product UI launches in Prompt Motion (e.g. Apple-keynote / frosted-glass UI stings).

```text
<inputs>
Ask the user (or infer from their repo/URL):
- Product name + 1-line value proposition
- Brand logo / mark + palette (max 3 colors + B&W)
- 1 real user action (what the user types/clicks)
- 2–3 core UI states or feature cards to spotlight
- Aspect ratio: 16:9 (1920x1080), 1:1 (1080x1080), or 9:16 (1080x1920)
</inputs>

<direction>
A 12–15 second Apple-keynote-grade product sting at 60fps.
The camera never cuts on a still frame: every shot enters already moving (exponential ease-out, 12–19% remaining distance per frame) and leaves on an accelerating move or directional blur ramp.
Story arc:
1. Hero window rises out of soft haze → animated cursor glides in, rotates toward velocity, scales on hover, and clicks.
2. Hard cut on the beat drop → icon/mark morphs into the core workspace or floating frosted-glass prompt bar.
3. User prompt/action types out → whip-tilt transition into the live result / dashboard / answer state.
4. Stacked feature cards or metric highlights snap into place on the beat.
5. Clean collapse to the brand mark + URL end card.
</direction>

<build>
Single HTML file with window.seek(t) (or Remotion if reusing existing React components).
Render keyframes per shot first, inspect visually, then render 60fps MP4 with beat-synced audio.
</build>
```

---

## Template 4: Product Film / Website Showreel (Through-line Object, 15–40s)

Best for: SaaS launches and website showreels using one through-line object (cursor, button, logo mark, data point) that transforms across every scene while the real UI is rebuilt as vector layers.

```text
<direction>
Pick one through-line object from the product itself (cursor, key button, logo mark, or data point) and make every scene a transformation of it: starts in the UI, changes shape/role in each scene, and becomes the logo on the end card.
Rebuild the real UI as vector layers so parts move independently; never slide a flat screenshot in. A cursor drives clicks/drags, and the camera zooms screen-studio style (continuous push 1.0 → 1.04 across each scene, starting each scene at the previous zoom).
120 BPM. Hook (bar 1): problem in 3–5 words interrupted by the through-line object. Middle: 3–4 product moments. Payoff: strongest moment on the biggest beat → logo + 1-line CTA.
Gotchas: Measure element positions at runtime for match cuts. Never put will-change on anything the camera scales. Give outgoing and incoming text separate timing.
</direction>
```

---

## Template 5: Social Vertical Video (9:16 — 1080x1920, 20s)

Best for: Reels, TikTok, and YouTube Shorts designed to stop the scroll in 1 second and work with sound off.

```text
<direction>
20-second vertical 1080x1920 social promo at 120 BPM.
Hook in beat 1, one capability per bar (each growing out of the last), big readable captions that work with sound off, synced Web Audio soundtrack, end on brand name + CTA.
Single HTML file with window.seek(t), Playwright 60fps + 3-subframe ffmpeg tmix motion blur.
</direction>
```

---

## Template 6: Logo Reveal (Fragment Assembly — 90 BPM, 10s)

Best for: Brand intros/outros using the real attached SVG logo.

```text
<direction>
10-second logo reveal at 90 BPM: abstract fragments of the real attached SVG logo assemble piece by piece (slow at first, faster each bar) and resolve inevitably into the exact logo on a downbeat, holding for 1 bar.
Palette: the logo's own colors only. Never redraw the logo from memory. Soft procedural textures building to one clean impact hit.
</direction>
```

---

## Template 7: Business Explainer (5 Scenes, 30s)

Best for: Commercial pitch videos in 5 acts.

```text
<direction>
30-second animated business explainer at 120 BPM in 5 equal scenes (each morphing out of the previous):
1. Customer's problem → 2. What the product does → 3. How it works in 3 steps (1 beat each) → 4. One concrete proof point → 5. Brand name + CTA.
</direction>
```

---

## Template 8: Recipe / Product Pour Explainer (100 BPM, 1080x1080, 30s)

Best for: Food, beverage, cosmetics, or step-by-step physical product assembly.

```text
<direction>
30-second 1080x1080 explainer at 100 BPM: keep the vessel/container anchored in the same spot throughout; one ingredient/step per bar with crisp liquid/level rise and clean measurements beside it; camera eases in for the finishing garnish; procedural Web Audio pour/ice/clink SFX under light music.
</direction>
```

---

## Template 9: Glossy Objects (9:16 narrated, 15-60s)

Best for: narrated Reels, personal or brand stories, announcements that must not look AI-made. Light studio ground, glossy 3D objects in the brand colour, centred type synced to the voice, tactile UI pieces, hand-drawn scribbles.

Ready-to-run code: `assets/glossy-9x16/`. Read `glossy-objects-9x16.md` before building.

```text
<direction>
Bright off-white studio gradient, broken by a few near-black scenes and one full brand-colour scene at the emotional peak. Neutrals plus ONE brand colour.
Inter Display Medium, always centred, 2 lines at most, words landing blurred to sharp exactly when spoken, one key phrase in the brand gradient.
Glossy clearcoat 3D objects that mean something in the line being said: one small and blurred in a top corner, one large bleeding off the opposite bottom corner, or a single hero in the centre.
Tilted glass pills, cards, progress rings, a typed field and a hand cursor act out the sentence. One boiling scribble per scene at most.
0.2 s camera whip out, 0.55 s whip in, direction changing every scene. No fades, particles, glow or HUD.
Cut on the pauses of the narration. End on logo, name and call to action, held 3 to 4 s.
</direction>
```

---

## Template 9: Viral Light-Mode 9:16 Motion Reel (Apple UI + Dot-Grid 2.5D + Liquid Morph)

Best for: High-retention TikTok / Reels / Shorts ads & agency promos combining native iOS UI micro-proofs, 2.5D dot-grid card depth with vertical node timelines, and liquid metaball logo lockups.

```text
<direction>
18–20s vertical 1080x1920 reel at 112 BPM on a clean light-mode canvas (#F5F5F7 with subtle 1px dot-matrix grid and faint dashed corner arcs), #1D1D1F charcoal ink, muted #86868B setup words, and ONE bold hero accent color (+ Emerald #00C853 only for checkmarks).
Key signature moves (zero hard cuts):
1. Hook: directional motion-blurred entrance into a native proof UI card (receipt/metric) flanked by out-of-focus bokeh badges.
2. 2.5D Card: glossy rounded hero card with giant tight-tracked typography layered BEHIND a high-contrast B&W subject cutout.
3. Vertical Node Timeline: crisp accent line draws downward from the card's bottom edge, popping 3–4 circular nodes on the beat.
4. Native UI Proof: optical Gaussian rack-focus text pull into animated iOS toggles or iMessage chat + file delivery card.
5. Signature Morph: hero card collapses and morphs into an inline glossy pill badge completing the closing headline.
6. End Lockup: 2D liquid metaball/vector splash coalesces into the brand mark with snappy overshoot, ready to loop.
Keep all critical visuals inside the 9:16 safe zone (avoid bottom 20% and right 12%).
</direction>
```

---

## Template 10: Editorial Listicle 9:16 (Alternating Dark ↔ Light + Micro-UI Cards)

Best for: High-retention educational/tutorial listicles ("5 free tools...", "4 steps...") using bespoke SaaS micro-UI widgets instead of raw screen recordings.

```text
<direction>
35–44s vertical 1080x1920 reel at ~120 BPM strictly alternating Dark Mode (#0B0708 + radial #5A131A crimson vignette) and Warm Light Mode (#F5F1F0 + faint #EEDADB corner blush) per chapter.
Strict 4-color palette (#0B0708, #FAF7F5, #5A131A, #E6393F) + #1E6F4E only for status pills ("✓ oficial", "• ativa").
Typography: Inter Tight 500–600 + coral-red italic editorial serif (Instrument Serif Italic) for single emphasis words; word-by-word Gaussian blur-to-focus captions in the upper third above a locked-center UI card stage.
Persistent top HUD: N+2 thin story progress segments (active = #E6393F) + "• CHAPTER" micro-label.
Animate bespoke micro-UI cards (filmstrip + waveform, live GSAP easing curves, micro-icon grid, token inspector, browser critique wireframe, DM link card) from clean skeleton bars into populated states with power3.out / expo.out easing and solid #E6393F vertical block wipes.
</direction>
```

---

## Template 11: Dark Cockpit 3D Props & Visual Metaphors 9:16 (F1 / Hardware Aesthetic)

Best for: Authority tech/AI listicles and launches with a cohesive 100% dark-mode theme, recurring 3D hero object, and instant tactile visual metaphors.

```text
<direction>
35–45s vertical 1080x1920 reel at ~120 BPM in 100% Dark Mode (#060608 obsidian + #2A070A/#4A0B10 crimson radial glow + red bokeh in deep Z-planes).
Accent: Signal Coral-Red (#FF2E38) with tight neon rim glow on borders/icons/keycaps; pure crisp white (#F8F8FA) ONLY on tactile paper/card props (torn zig-zag receipt, printed task slip, clean message card) for high contrast.
Recurring hero object: 3D beveled cube + glossy black 3D-beveled keycap tiles over a checkered start line with 5-light F1 start gantry in the hook.
Typography: Top 7-segment HUD ("• 1 // ITEM NAME") + upper-third white sans (Inter) mixed INLINE with red italic editorial serif (Instrument Serif Italic) on key verbs, revealed via blur-to-focus.
Transitions: Z-axis rack-focus pushing foreground UI/paper props into sharp focus while 3D keycaps soften into crimson bokeh; CTA ends on a 3D cursor typing the trigger word into a glowing red-rimmed comment capsule + DM notification card.
</direction>
```

---

## Template 12: Dark-Void Luxury SaaS UI Morph Showcase (1:1 Square, 2.5D Camera Tilt)

Best for: Silky 15–18s 1:1 square SaaS/app showcases, portfolio edits, and Dribbble-style After Effects 2.5D UI reels.

```text
<direction>
16–18s square 1440x1440 showcase at 125 BPM in pure dark void (#060608) with zero background grids and state-reactive radial ambient glows (Brand Blurple/Indigo → Warm Amber → Emerald Green #23A55A → Pure White bloom on closing wordmark).
Zero hard cuts: continuous UI morphs (app icon with red "1" badge → 3D-tilted chat + foreground composer bar with Z-depth parallax & DOF blur → glowing emerald CTA pill → 2-avatar active call with animated emerald speaking-ring arc → centered glowing wordmark).
Signature transitions: Comet Collapse (colored light-streak trail) and Pinpoint Spark Morph (UI collapses to a single glowing 1px spark before blooming into the next component).
Easing: heavy exponential speed-graph ease-out (snappy acceleration into long, buttery deceleration) with 4-subframe ffmpeg tmix motion blur.
</direction>
```

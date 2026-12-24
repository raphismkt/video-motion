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

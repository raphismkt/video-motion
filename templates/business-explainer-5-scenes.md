---
title: "Business Explainer (5 Scenes, 30s)"
format: "1920x1080 (16:9), 30s, 120 BPM"
stack: "HTML + window.seek(t) + Web Audio + Playwright/ffmpeg"
---

# Template: Business Explainer (5 Cenas — 30s)

Estrutura clássica de apresentação comercial em 5 atos: dor do cliente → solução → como funciona em 3 passos → prova social/resultado → marca.

## Prompt

```text
<inputs>
Ask me for: what my business sells, who it is for, the 3 steps of how it works, one concrete proof point, and my brand colors + name.
</inputs>

<direction>
A 30-second animated explainer for my business, as a single HTML page.
Five scenes: the customer's problem, what I do, how it works in three steps, one proof point, and my name at the end.
Bold type, smooth transitions where each scene is made out of the last, using my brand colors.
Banned: particle bursts, glows, lens flares, camera shake, RGB split, crossfades, generic gradients, bouncy easing, holds longer than half a second, anything that looks like a template.
</direction>

<structure>
120 BPM. Equal time for each scene, with the three steps getting a beat each.
</structure>

<build>
1. One HTML file at 1920x1080. Every style is computed from time inside window.seek(t): no CSS animations, no timers, no state carried between frames.
2. Use spring and exponential easing written as functions of time. Blur follows speed and direction on fast moves.
3. Write a soundtrack in code with the Web Audio API (OfflineAudioContext): a kick on every beat and a hit on each scene change. Render it to WAV.
4. Render with Playwright at 60fps, 3 subframes per frame blended with ffmpeg tmix for motion blur, then mux the audio.
5. Before the full render, render one frame per beat and look at them. Fix anything cluttered, off the beat, overlapping or hard to read.
</build>

<start>
Show me the copy for each scene and a storyboard, then build it without asking me anything else. Give me the HTML page and the MP4.
</start>
```

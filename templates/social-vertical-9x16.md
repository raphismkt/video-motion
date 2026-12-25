---
title: "Social Vertical Video (9:16 Reels / TikTok / Shorts)"
format: "1080x1920 (9:16), 20s, 120 BPM"
stack: "HTML + window.seek(t) + Web Audio + Playwright/ffmpeg"
---

# Template: Social Vertical Video (9:16 — 20s)

Ideal para Reels, TikTok e YouTube Shorts. Pensado para travar o scroll no 1º segundo, funcionar mesmo com o som desligado e manter continuidade visual entre cada capacidade/benefício.

## Prompt

```text
<inputs>
Ask me for: my product/brand name and URL, its 3 to 4 main capabilities to highlight, and the final call to action.
</inputs>

<direction>
A punchy, modern 20-second vertical video for social that promotes my product and its main capabilities. Research the product first and use its real interface and brand; never invent features or numbers.
It has to stop the scroll: a hook in the first second, one idea per shot, big readable type, captions that work with the sound off.
Production grade, with sound: music and effects synced to every cut.
Banned: particle bursts, glows, lens flares, camera shake, RGB split, crossfades, generic gradients, bouncy easing, holds longer than half a second, anything that looks like a template.
</direction>

<structure>
120 BPM, something happens on every beat.
Hook in beat one. Then one capability per bar, each made out of the last. End on the name and what to do next.
</structure>

<build>
1. One HTML file at 1080x1920. Every style is computed from time inside window.seek(t): no CSS animations, no timers, no state carried between frames.
2. Use spring and exponential easing written as functions of time. Blur follows speed and direction on fast moves.
3. Write a soundtrack in code with the Web Audio API (OfflineAudioContext): a kick on every beat and a hit on each scene change. Render it to WAV.
4. Render with Playwright at 60fps, 3 subframes per frame blended with ffmpeg tmix for motion blur, then mux the audio.
5. Before the full render, render one frame per beat and look at them. Fix anything cluttered, off the beat, overlapping or hard to read.
</build>

<start>
Show me what you found and a beat-by-beat storyboard, then build it without asking me anything else. Give me the final MP4.
</start>
```

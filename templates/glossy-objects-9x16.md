---
title: "Glossy Objects (9:16, narrado)"
format: "1080x1920 (9:16), 15-60s, 30fps, guiado pela narração"
stack: "HyperFrames + GSAP + sprites 3D pré-renderizados em Three.js"
---

# Template: Glossy Objects (9:16)

Vídeo vertical narrado: fundo claro de estúdio, objetos 3D brilhantes na cor da marca, tipografia centralizada que entra junto da fala e peças de interface que reagem. Feito para não ter "cara de IA".

Inspirado na linguagem visual de [@gustaf.design](https://www.tiktok.com/@gustaf.design/video/7700668873586085140). Aproveite a linguagem, nunca copie as cenas, textos ou marcas da referência.

Código pronto: [skills/prompt-motion/assets/glossy-9x16](../skills/prompt-motion/assets/glossy-9x16).

## Prompt

```text
<inputs>
Ask me for: the narration (audio file, or the script), brand colour, official logo SVG, and real images or screens to show. Never invent facts, numbers or client work.
</inputs>

<direction>
A vertical 1080x1920 narrated film in the Glossy Objects language.
Ground: bright off-white studio gradient. Break it with a near-black warm scene for tension and one full brand-colour scene for the emotional peak. Never more than two dark scenes in a row.
Colour: neutrals plus ONE brand colour, as a light-to-deep gradient.
Type: Inter Display Medium, tight tracking, always centred, 2 lines at most. One key phrase per screen carries the brand gradient. Words land blurred to sharp, one by one, exactly when they are spoken.
Objects: glossy clearcoat 3D objects that MEAN something in the line being said (calendar = promises, brain = mind, pencil = learning). In each scene, one object small and blurred in the top corner and one large and sharp bleeding off the opposite bottom corner; or a single hero object in the centre. Slow sway, never a full spin.
Interface: tilted glass pills with checkboxes, cards, progress rings, a typed field, a hand cursor that actually clicks. Each one acts out the sentence.
Handmade touch: one scribble (underline or circle) redrawn at 7 fps on the most important word of a scene. At most one per scene.
Transitions: 0.2 s camera whip out with blur, 0.55 s whip in, direction changing every scene. No fades.
Banned: particles, glow, lens flare, HUD, purple/cyan gradients, stock icons as heroes, text off-centre, text touching an object.
</direction>

<structure>
One idea per scene, 1.5 to 5 s each, cut on the pause between sentences. Object first, word second.
Strongest line gets the brand-colour scene. Last scene: logo, name, call to action, hand clicks the link; hold 3 to 4 s after the last word.
</structure>

<build>
1. Measure the narration first: silences give the start and end of every phrase, transcription confirms the words. Text on screen must match what is actually said.
2. Render the 3D objects once to transparent sprite sheets, then animate them as flat layers.
3. One paused GSAP timeline, everything a function of time.
4. Look at one frame per scene before the full render: overlap, line width, centring, safe area (250 px top, 340 px bottom).
5. Sound: voice at -15 LUFS, soft piano ducked under it, small whoosh/pop/click on real events. Bars of music land on the two key lines.
</build>
```

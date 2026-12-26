# VIDEO MOTION — Biblioteca de Prompts & Claude Skill

Coleção completa com **342 prompts, skills e templates públicos** de motion graphics feitos com IA, reunindo duas bibliotecas curadas + uma **Claude Skill** pronta para instalar.

## 1. Prompt Motion (`prompt-motion.com`) — 248 itens

- **[prompts/INDEX.md](./prompts/INDEX.md)** — Catálogo navegável dos **248 itens** (243 Prompts + 6 Skills).
- **[prompts/](./prompts/)** — Arquivos individuais `001-*.md` até `248-*.md`.
- **[prompts.json](./prompts.json)** — Base estruturada em JSON.
- **[templates/](./templates/)** — **8 templates prontos para reutilizar:**
  - [showreel.md](./templates/showreel.md) — Showreel 15s (120 BPM, loop)
  - [realtime-3d.md](./templates/realtime-3d.md) — Filme 3D em Three.js (`?render`)
  - [product-film-throughline.md](./templates/product-film-throughline.md) — Product Film / Website Showreel (*Through-line Object*)
  - [social-vertical-9x16.md](./templates/social-vertical-9x16.md) — Vídeo vertical 9:16 para Reels/TikTok/Shorts (20s)
  - [logo-reveal.md](./templates/logo-reveal.md) — Logo Reveal por montagem de fragmentos (90 BPM, 10s)
  - [business-explainer-5-scenes.md](./templates/business-explainer-5-scenes.md) — Business Explainer em 5 cenas (30s)
  - [recipe-product-explainer.md](./templates/recipe-product-explainer.md) — Recipe / Product Pour Explainer (100 BPM, 1:1)
  - [glossy-objects-9x16.md](./templates/glossy-objects-9x16.md) — **Glossy Objects 9:16**: Reel narrado com objetos 3D brilhantes na cor da marca ([código pronto](./skills/prompt-motion/assets/glossy-9x16))

## 2. AI × Leaders (`ai-x-leaders.com/en/prompt/`) — 94 itens

- **[ai-x-leaders/prompts/INDEX.md](./ai-x-leaders/prompts/INDEX.md)** — Catálogo navegável dos **94 itens** (Motion graphics, Launch films, Explainers, Kinetic typography, Showreels — incluindo Blender, Three.js, GLSL, Python e comparações multi-modelo).
- **[ai-x-leaders/prompts/](./ai-x-leaders/prompts/)** — Arquivos individuais `001-*.md` até `094-*.md`.
- **[ai-x-leaders/prompts.json](./ai-x-leaders/prompts.json)** — Base estruturada em JSON.

## 3. Lemo-Opuscar (`lemomo-ai/lemo-opuscar`) — 99 estilos de motion completos

- **[lemo-opuscar/styles/](./lemo-opuscar/styles/)** — **99 estilos completos de motion** (+ `_template`), cada um com `STYLE.md`, `style.json`, demos executáveis em código (`HTML/JS/Three.js/Canvas/Python`), engines, trilhas e stills de referência (ex.: `glass-product`, `dark-keynote`, `desktop-flythrough`, `living-screencast`, `swiss-motion`, `risograph`, `blueprint`, `cel-anime-80s`, `hologram-hud`, `teardown`, `woodcut` e mais).
- **[lemo-opuscar/DIRECTOR.md](./lemo-opuscar/DIRECTOR.md)** e **[lemo-opuscar/TECHNIQUE.md](./lemo-opuscar/TECHNIQUE.md)** — Guias de direção e técnicas de renderização.
- **[lemo-opuscar/core/](./lemo-opuscar/core/)** e **[lemo-opuscar/styleboard/](./lemo-opuscar/styleboard/)** — Núcleo de renderização e painel visual de estilos.

## 4. Claude Skill (`prompt-motion`)

- **Claude.ai / Claude Desktop:** faça upload de [claude-skill/prompt-motion.zip](./claude-skill/prompt-motion.zip) em **Settings → Capabilities → Skills**.
- **Claude Code (via GitHub):**
  ```bash
  npx skills add raphismkt/video-motion --skill prompt-motion
  ```
- **Claude Code (local):** copie [skills/prompt-motion/](./skills/prompt-motion) para `~/.claude/skills/prompt-motion`.

## Créditos

Todos os vídeos, prompts e skills pertencem aos seus respectivos criadores (creditados em cada arquivo com link para o post original). Fontes originais: [prompt-motion.com](https://prompt-motion.com) e [ai-x-leaders.com/en/prompt/](https://ai-x-leaders.com/en/prompt/).

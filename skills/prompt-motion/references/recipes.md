# Prompt Motion — Category Recipes & Companion Skills

Distilled from the 248 public entries on `prompt-motion.com`.

---

## Recipes by Category

### 1. Product UI & SaaS Launch (113 entries)
- **Best pattern:** Show the *actual* product workflow in 4–5 tight beats (problem → single click/prompt → instant transformation → metric/outcome → logo end card).
- **Cursor choreography:** Never teleport a cursor. Move along a curved Bezier path, ease out on approach, dip scale to `0.88` on click, trigger a crisp micro-ripple or state change on the exact click frame.
- **Codebase-first trick:** When working inside a repo, read the real CSS tokens, fonts, SVG logos, and component markup so the video matches the real app 1:1.

### 2. Kinetic Typography (106 entries)
- **Best pattern:** Treat words as physical architecture — letters mask out of baselines, split into grid columns, scale from `100vw` headlines down into UI labels, or resolve from a single geometric dot/line.
- **Pacing:** Hit every word change on a beat (120–130 BPM). Never hold static text longer than `0.5s` unless it's the final title card.

### 3. Charts, Diagrams & Technical Explainers (65 entries)
- **Best pattern:** Explain *one* mechanism visually (e.g., token bucket rate limiter, attention heads, packet routing, bill splitting) using pure Canvas/SVG where numbers count smoothly and arrows/flows animate with physics.
- **Clarity rule:** One focal concept per beat; dim or morph previous elements instead of piling labels on top of each other.

### 4. 3D, WebGL2 & Shaders (Three.js / WebGL2)
- **Best pattern:** Combine clean 2D editorial typography over a physically lit 3D hero (glass cards, curved gallery walls, procedural geometry, soft shadows, ACES tone mapping).
- **Determinism:** Always drive uniform `uTime` and camera splines from `t`, never `performance.now()`.

### 5. Music & Audio-Synced Edits (54 entries)
- **Best pattern:** Define a `BPM` constant and `beat(t) = t * (BPM / 60)`. Drive scale kicks, cut points, light waves, and lyric reveals directly from beat fractions (`beat % 1`, bar index `Math.floor(beat / 4)`).

### 6. Vertical Reels / TikTok / Shorts (9:16 — 1080x1920)
- **Safe zones:** Keep critical titles and UI inside the center `70%` vertical band (avoid bottom 20% caption zone and right-edge action icons).
- **Hook:** First `0.8s` must already be in motion with a bold visual hook or kinetic headline.

---

## Companion Open-Source Skills Featured on Prompt Motion

If the user wants specialized companion skills in Claude Code:

1. **Cinetic** (cinematic launch films from code):
   `npx skills add Leonxlnx/cinetic`
2. **HTML App Demo** (interactive single-clock Mac app demo):
   `npx skills add MengTo/Skills --skill html-demo`
3. **Design Taste Frontend** (art direction + in-browser visual checks):
   `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`
4. **Buildfast Skills** (animated MP4 films with synthesized beat-synced audio):
   `npx skills@latest add https://github.com/buildfastwithai/buildfast-skills`
5. **Session Story** (turn Claude Code history into a HyperFrames animated film):
   `npx skills add heygen-com/hyperframes-community-skills --skill session-story`
6. **Product Film Skill** (Remotion launch film using your repo's real components):
   `/plugin marketplace add Rieranthony/product-film-skill`
   `/plugin install product-film@product-film-skill`

---

## Recommended Video & Claude Code Ecosystem Tools (From TikTok Studies)

### 5 Free Tools for Making Videos with Claude (`@mateus.curta.ia`)
1. **Gemini Video/Audio Vision for Claude:** `https://github.com/bradautomates/claude-video`
2. **GSAP Official Skills (8 skills):** `https://github.com/greensock/gsap-skills`
3. **Motion Skills (56 skills / 19 packages):** `https://github.com/iart-ai/motion-skills/`
4. **Claude Mem (project memory for fonts, palette, anti-patterns):** `https://github.com/thedotmack/claude-mem`
5. **Impeccable (anti-AI-slop design polish):** `https://github.com/pbakaus/impeccable`

### 5 Open-Source Plugins Before Using Claude Code (`@mateus.curta.ia`)
1. **Playwright** (Microsoft) — live browser inspection & visual testing
2. **OmniRoute** — multi-model/provider fallback routing
3. **Headroom** — context & token compression
4. **Humanizer** (`@blader`) — de-AI-ifying copy based on Wikipedia's AI writing signals
5. **Marketing Skills** (Corey Haines) — copy, SEO, ads, and email workflows

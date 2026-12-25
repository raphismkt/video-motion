# Glossy Objects 9:16: build guide (Template 9)

Runnable kit in `assets/glossy-9x16/`. Copy the folder to a working directory; never build inside the skill.

## Run
```bash
bash setup.sh                                  # GSAP, Three.js, Inter Display (npm)
# brand colour: objects/config.json "accent" + BRAND in kit.py
python3 objects/glyph.py ano "2027"            # optional: any word or number as a 3D object
python3 objects/render.py test                 # look at objects_test.png
python3 objects/render.py cal star heart       # sprite sheets, only the objects used
python3 build.py                               # kit.py + motion.js + film.js -> index.html
npx -y hyperframes snapshot --at 1,3,5         # one frame per scene
npx -y hyperframes render --quality delivery -o video.mp4
```
The render has no sound: mux voice, music and effects with ffmpeg afterwards. Without a GPU expect roughly 7 s of render per second of film.
If Playwright has no browser, set `CHROME=/path/to/chrome`.

## Pieces
- `kit.py` (HTML): `scene(bg,...)` with bg `li` light, `dk` dark, `br` brand; `text`, `obj`, `pill`, `button`, `ring`, `typed`, `scribble`, `cursor`. `*asterisks*` = brand gradient.
- `motion.js` (time in seconds): `scenes`, `say(id,start,end,out)`, `pop`, `rise`, `tilt`, `fly`, `click`, `check`, `ringTo`, `count`, `type`, `draw`, `finish`. Raw `M.to(...)` for anything else.
- 3D objects: `cal`, `star`, `heart`, `brain`, `pen`, `pct` (1%), plus any path in `config.json > extrude`. New ones go in `O={...}` in `objects/index.html`.
- An `obj` without id enters from its corner and drifts by itself. Give it an id to animate it as a hero (it then starts invisible).

## Narration sync
1. `ffmpeg -i voz.mp3 -af silencedetect=n=-38dB:d=0.18 -f null -` gives phrase edges. Transcribe each piece to confirm the words.
2. Put 0.5 s of air before the voice. `say(id,start,end)` with the real phrase times; cut scenes inside the pauses.
3. New take of the same script? Do not rebuild. `finish(newDuration, [[newTime,oldTime],...])` with one pair per phrase start remaps the whole film (also update the duration in `page()`). Keep each segment's speed between about 0.7x and 1.9x. Remap the sound cues with the same table.
4. AI voices can leave stray noises in pauses: a segment that transcribes to nothing sensible is a cut candidate.

## Gotchas
- At 1080 px, about 86 to 120 px type fits one line. Check the widest line in a snapshot, not by guessing.
- Keep hero objects out of the text rows; blurred corner objects may bleed off-screen, never under words.
- Official logo SVG only, for flat and 3D versions. Never trace it from a screenshot when the file can be requested.
- Mild overshoot (`back.out`) on buttons and pills is part of this style; it is the exception to the general "no bouncy easing" rule. Text and camera never overshoot.
- Convert the final file to bt709 with explicit tags, or the brand colour shifts on phones.
- Personal data, voices and client work stay in the project folder, never in the skill.

"""Texto -> path extrudavel em 3D. Uso: python3 objects/glyph.py NOME "2027" [largura] [profundidade]
Logo: use o <path d> do SVG OFICIAL do cliente em config.json > extrude. Nunca redesenhe de memoria."""
import sys, json, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
H = os.path.dirname(os.path.abspath(__file__))
name, text = sys.argv[1:3]; w = float(sys.argv[3]) if len(sys.argv) > 3 else 3.3; d = float(sys.argv[4]) if len(sys.argv) > 4 else .5
f = TTFont(H + '/../assets/InterDisplay-Bold.woff2'); gs, cm = f.getGlyphSet(), f.getBestCmap()
pen, x = SVGPathPen(gs), 0
for c in text:
    g = gs[cm[ord(c)]]; g.draw(TransformPen(pen, (1, 0, 0, -1, x, 0))); x += g.width * .95
C = H + '/config.json'; j = json.load(open(C)); j['extrude'][name] = dict(path=pen.getCommands(), width=w, depth=d); json.dump(j, open(C, 'w'), indent=1); print('ok', name)

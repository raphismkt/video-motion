"""Pecas de HTML do estilo Glossy 9:16. Texto entre *asteriscos* sai no degrade da marca. Troque BRAND e pronto."""
import os
BRAND = dict(a='#FF8E2E', b='#E9470A', c='#B82A0C', dark='#4a1f07')   # claro, principal, escuro, brilho do fundo preto
IC = dict(cal='<rect x="3" y="4.5" width="18" height="16.5" rx="3"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4M8 14l2.5 2.5L16 12"/>',
 star='<path d="M12 3l2.7 5.7 6.3.8-4.6 4.3 1.2 6.2L12 17l-5.6 3 1.2-6.2L3 9.5l6.3-.8z"/>',
 heart='<path d="M12 20.5S3.5 15.7 3.5 9.3C3.5 6.4 5.7 4.500 8 4.500c1.7 0 3.200 1 4 2.500.8-1.500 2.300-2.500 4-2.500 2.300 0 4.500 1.900 4.500 4.800 0 6.400-8.500 11.200-8.500 11.200z"/>',
 pen='<path d="M4 20l1-4.500L16.500 4a2.100 2.100 0 013 0l.5.5a2.100 2.100 0 010 3L8.500 19zM14.500 6l3.500 3.500"/>',
 check='<path d="M5 12.500l4.700 4.700L19.500 7.300"/>')
def ic(n, s=64, c='var(--b)', w=1.7): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{IC[n]}</svg>'
def _w(s):
    o, h = '', False
    for w in s.split(' '):
        if w.startswith('*'): h = True
        o += f'<span class="w{" g" if h else ""}">{w.strip("*")}</span> '
        if w.endswith('*'): h = False
    return o
def text(i, y, size, *lines, c=''): return f'<div class="t {c}" id="{i}" style="top:{y}px;font-size:{size}px">' + ''.join(f'<div class="l">{_w(l)}</div>' for l in lines) + '</div>'
def obj(n, x, y, s, blur=0, ph=0, sp=.12, i=''): return f'<div class="ob" id="{i}" data-n="{n}" data-ph="{ph}" data-sp="{sp}" style="left:{x-s/2:.0f}px;top:{y-s/2:.0f}px;width:{s}px;height:{s}px;' + (f'filter:blur({blur}px)' if blur else '') + '"></div>'
def ring(i, x, y, r, c='var(--b)', w=4): return f'<svg class="ring" id="{i}" style="left:{x-r-10}px;top:{y-r-10}px" width="{2*r+20}" height="{2*r+20}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"><circle cx="{r+10}" cy="{r+10}" r="{r}" pathLength="100" transform="rotate(-90 {r+10} {r+10})"/></svg>'
def scribble(i, x, y, w, h=70, d=None, c='var(--b)'):
    d = d or f"M6 26 C 120 6 300 8 {w-20} 20 C {w-10} 30 90 34 70 48 C 60 58 260 44 {int(w*.62)} 56"
    return f'<svg class="scr" id="{i}" data-d="{d}" style="left:{x}px;top:{y}px" width="{w}" height="{h}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"><path/></svg>'
def pill(i, y, icon, label): return f'<div class="pl" id="{i}" style="top:{y}px"><div class="ck" id="{i}k">{ic("check",50,"#fff",3)}</div><span>{label}</span>{ic(icon,70)}</div>'
def button(i, x, y, r, inner): return f'<div class="btn" id="{i}" style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px">{inner}</div>'
def typed(i, y, s): return f'<div class="inp" id="{i}" style="top:{y}px"><span id="{i}t">{s}</span><i class="car"></i></div>'
def cursor(i, x, y): return f'<div class="cu" id="{i}" style="left:{x}px;top:{y}px"><svg width="92" height="104" viewBox="0 0 24 27"><path d="M8.5 13V4.200a1.900 1.900 0 013.800 0v6.300l.1-1.300a1.750 1.750 0 013.500.2v1.300a1.700 1.700 0 013.300.4v1.200a1.550 1.550 0 013 .5v5.600c0 4-2.700 7.100-6.900 7.100-3.600 0-5.300-1.400-7-4.200l-3.500-5.900c-1.100-1.900 1.300-3.500 2.700-2z" fill="#fff" stroke="#161210" stroke-width="1.5" stroke-linejoin="round"/></svg></div>'
def scene(bg, *inner): return bg, ''.join(inner)          # bg: li (claro) | dk (escuro) | br (cor da marca)
CSS = '''*{margin:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#eee}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:ID;font-weight:500;letter-spacing:-.045em;color:#161210}
.sc{position:absolute;inset:0;overflow:hidden;visibility:hidden;perspective:1700px}.bg,.wd,.tilt{position:absolute;inset:0}.wd,.tilt{transform-style:preserve-3d}
.li .bg{background:radial-gradient(circle at 50% 46%,#FDFDFC,#F3F2F0 45%,#D9D7D4)}.dk .bg{background:radial-gradient(ellipse 90% 55% at 60% 72%,var(--dark),#120b08 55%,#0a0706)}.br .bg{background:linear-gradient(172deg,var(--a),var(--b) 48%,var(--c))}
.dk,.br{color:#fff}.t{position:absolute;left:0;width:1080px;text-align:center;line-height:1.1}.l{white-space:nowrap}
.w{display:inline-block;padding:0 .05em .12em .02em;margin:0 -.05em -.12em -.02em;opacity:0}.g{background:linear-gradient(100deg,var(--a),var(--b) 75%);-webkit-background-clip:text;background-clip:text;color:transparent;font-weight:600}.br .g{background:none;color:#fff}
.ob,.scr,.ring,.cu,.btn,.pl,.inp{position:absolute;opacity:0}.ob{background-repeat:no-repeat}.scr,.ring{overflow:visible}
.pl{left:150px;width:780px;height:166px;border-radius:52px;display:flex;align-items:center;gap:34px;padding:0 48px 0 36px;font-size:80px;color:#161210;background:linear-gradient(170deg,#fff,#ffffffa0);border:3px solid #fff;box-shadow:0 34px 70px #3a2a2026,0 3px 10px #3a2a2014}.pl span{flex:1}
.ck{width:90px;height:90px;border-radius:30px;background:#EBE8E5;display:flex;align-items:center;justify-content:center}.ck svg{opacity:0}
.btn{border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-size:150px;font-weight:600;background:linear-gradient(165deg,var(--a),var(--b) 80%);box-shadow:0 0 0 14px #ffffffcc,0 40px 90px #3a2a2055,inset 0 6px 14px #ffffff88,inset 0 -14px 26px #00000033}
.inp{left:90px;width:900px;height:190px;border-radius:95px;display:flex;align-items:center;justify-content:center;font-size:86px;color:#161210;background:linear-gradient(170deg,#fff,#ffffffb0);border:3px solid #fff;box-shadow:0 40px 90px #3a2a202a}.car{width:6px;height:96px;background:var(--b);margin-left:8px;border-radius:3px}'''
def page(scenes, dur, js='film.js', out='index.html'):
    font = ''.join(f'@font-face{{font-family:ID;font-weight:{w};src:url(assets/InterDisplay-{n}.woff2)}}' for w, n in ((300, 'Light'), (400, 'Regular'), (500, 'Medium'), (600, 'SemiBold'), (700, 'Bold')))
    body = ''.join(f'<div class="sc {b}" id="s{i}"><div class="bg"></div><div class="wd">{h}</div></div>' for i, (b, h) in enumerate(scenes, 1))
    var = ''.join(f'--{k}:{v};' for k, v in BRAND.items()); here = os.path.dirname(os.path.abspath(__file__))
    open(out, 'w').write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920"><script src="assets/gsap.min.js"></script><style>:root{{{var}}}{font}{CSS}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920" data-fps="30">{body}</div><script>{open(here+"/motion.js").read()}\n{open(js).read()}</script></body></html>')

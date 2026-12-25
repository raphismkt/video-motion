"""Objetos 3D brilhantes -> sprite sheets transparentes em assets/o_<nome>.webp (50 quadros, 10 colunas, 480 px).
python3 objects/render.py test            -> objects_test.png, um quadro de cada
python3 objects/render.py cal star heart  -> gera so os que o filme usa"""
import sys, os, base64, threading, http.server, io, json
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
names = ['cal', 'star', 'heart', 'brain', 'pen', *json.load(open('objects/config.json'))['extrude']]
with sync_playwright() as p:
    exe = os.environ.get('CHROME')
    b = p.chromium.launch(executable_path=exe, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(); g.on('pageerror', lambda e: print('ERRO', e))
    g.goto(f'http://127.0.0.1:{srv.server_port}/objects/index.html'); g.wait_for_function('window.ok', timeout=60000)
    def im(n, i, N, Z): return Image.open(io.BytesIO(base64.b64decode(g.evaluate(f"shot('{n}',{i},{N},{Z*2})")))).convert('RGBA').resize((Z, Z), Image.LANCZOS)
    if sys.argv[1:] == ['test']:
        sh = Image.new('RGB', (400 * len(names), 400), (236, 236, 236))
        for k, n in enumerate(names): q = im(n, 3, 24, 400); sh.paste(q, (k * 400, 0), q)
        sh.save('objects_test.png')
    else:
        for n in sys.argv[1:] or names:
            sh = Image.new('RGBA', (4800, 2400))
            for i in range(50): sh.paste(im(n, i, 50, 480), (i % 10 * 480, i // 10 * 480))
            sh.save(f'assets/o_{n}.webp', quality=88, method=1); print(n)

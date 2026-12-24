# Rewrites tests/golden.json from the current engine (run it only after an intended musical change).
# Needs Python 3 and Playwright (pip install playwright && playwright install chromium).
import json, os, socket, subprocess, sys, time, urllib.request
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# a free port, and wait until the server answers (never test whatever else may be listening on a fixed port)
with socket.socket() as _s:
    _s.bind(('127.0.0.1', 0))
    PORT = _s.getsockname()[1]
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(50):
    try:
        urllib.request.urlopen(f'http://127.0.0.1:{PORT}/index.html', timeout=1)
        break
    except Exception:
        time.sleep(0.1)
try:
    with sync_playwright() as p:
        pg = p.chromium.launch().new_page()
        pg.goto(f'http://127.0.0.1:{PORT}/tests/test.html?golden')
        pg.wait_for_function("document.getElementById('sum').textContent!=='Running…'", timeout=180000)
        g = json.loads(pg.inner_text('pre'))
        open(os.path.join(ROOT, 'tests', 'golden.json'), 'w').write(json.dumps(g) + '\n')
        print(f'{len(g)} lines written ({len(set(g))} distinct)')
finally:
    srv.kill()

# Rewrites tests/golden.json from the current engine (run it only after an intended musical change).
# Needs Python 3 and Playwright (pip install playwright && playwright install chromium).
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8767'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
try:
    with sync_playwright() as p:
        pg = p.chromium.launch().new_page()
        pg.goto('http://localhost:8767/tests/test.html?golden')
        pg.wait_for_function("document.getElementById('sum').textContent!=='Running…'", timeout=180000)
        g = json.loads(pg.inner_text('pre'))
        open(os.path.join(ROOT, 'tests', 'golden.json'), 'w').write(json.dumps(g) + '\n')
        print(f'{len(g)} lines written ({len(set(g))} distinct)')
finally:
    srv.kill()

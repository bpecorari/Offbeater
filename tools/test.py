# Runs tests/test.html in headless Chromium and prints the results; exits 1 if a check fails.
# Needs Python 3 and Playwright (pip install playwright && playwright install chromium).
import os, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8768'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
try:
    with sync_playwright() as p:
        pg = p.chromium.launch().new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('http://localhost:8768/tests/test.html')
        try:
            pg.wait_for_function("document.getElementById('sum').textContent!=='Running…'", timeout=180000)
        except Exception:
            print('The tests did not finish.', 'page errors:', errs)
            sys.exit(1)
        out = pg.inner_text('#out')
        print('\n'.join(l for l in out.splitlines() if not l.startswith('✓')) or '')
        print(pg.inner_text('#sum'))
        if errs:
            print('page errors:', errs)
        ok = pg.inner_text('#sum').startswith('All') and not errs
finally:
    srv.kill()
sys.exit(0 if ok else 1)

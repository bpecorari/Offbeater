# The golden snapshot: tests/golden.json holds a hash of the exact music of 60 fixed lines and 8 MIDI files.
#
#   python3 tools/golden.py            rewrite tests/golden.json from the current engine (only after an intended
#                                      musical change); it says how many entries changed before writing
#   python3 tools/golden.py --diff     write nothing: show what changed musically, line by line and note by note,
#                                      between the last commit (HEAD) and the working copy
#   python3 tools/golden.py --diff REV the same against another git revision (a commit, a tag, HEAD~3)
#
# Needs Python 3 and Playwright (pip install playwright && playwright install chromium); --diff also needs git.
import json, os, shutil, socket, subprocess, sys, tempfile, time, urllib.request
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']


def serve(folder):
    # a free port, and wait until the server answers (never test whatever else may be listening on a fixed port)
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        port = s.getsockname()[1]
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=folder,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(50):
        try:
            urllib.request.urlopen(f'http://127.0.0.1:{port}/index.html', timeout=1)
            break
        except Exception:
            time.sleep(0.1)
    return srv, port


def read(folder, notes):
    srv, port = serve(folder)
    try:
        with sync_playwright() as p:
            pg = p.chromium.launch().new_page()
            pg.goto(f'http://127.0.0.1:{port}/tests/test.html?golden' + ('=notes' if notes else ''))
            pg.wait_for_function("document.getElementById('sum').textContent!=='Running…'", timeout=180000)
            return json.loads(pg.inner_text('pre'))
    finally:
        srv.kill()


def name(p):
    # MIDI note number -> name as Ableton shows it (C3 = 60)
    return f'{NAMES[p % 12]}{p // 12 - 2}'


def where(s):
    b, st = int(s // 16), s % 16
    return f'bar {b + 1} step {round(st + 1, 2):g}'


def notes_of(music, fields):
    # music: JSON of [line, glides, reese], each a list of notes as values in the order of fields
    layers = json.loads(music)
    out = {}
    for layer, lst in zip(['Line', 'Glide', 'Reese'], layers):
        for v in lst:
            n = dict(zip(fields, v))
            out[(layer, n['s'])] = n
    return out


def describe(n):
    extra = [f'{k} {n[k]:g}' for k in ('iv', 'up', 'dn', 'sc', 'from', 'to') if isinstance(n.get(k), (int, float)) and n[k]]
    if n.get('sh'):
        extra.append(n['sh'])
    return f"{name(n['p'])} v{n['v']} len {round(n['e'] - n['s'], 2):g}" + (f" ({', '.join(extra)})" if extra else '')


def diff(rev):
    tmp = tempfile.mkdtemp(prefix='obw-golden-')
    try:
        # the old version: index.html and the tests of that revision
        for f in ('index.html', 'tests/test.html', 'tests/golden.json'):
            os.makedirs(os.path.join(tmp, os.path.dirname(f)), exist_ok=True)
            data = subprocess.run(['git', 'show', f'{rev}:{f}'], cwd=ROOT, capture_output=True).stdout
            open(os.path.join(tmp, f), 'wb').write(data)
        # the old tests may not know ?golden=notes yet: use the current test page on both sides
        shutil.copy(os.path.join(ROOT, 'tests', 'test.html'), os.path.join(tmp, 'tests', 'test.html'))
        old, new = read(tmp, True), read(ROOT, True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    changed = [i for i, (a, b) in enumerate(zip(old['music'], new['music'])) if a != b]
    midi = [i for i in range(len(new['music']), len(new['hashes'])) if old['hashes'][i] != new['hashes'][i]]
    print(f'{len(changed)} of {len(new["music"])} golden lines changed against {rev}; MIDI files changed: {len(midi)} of 8')
    for i in changed:
        c = new['cfg'][i]
        print(f"\nline {i}: {c['mood']}, {c['profile']}, seed {c['seed']}, {c['bars']} bars, key {name(c['key'])}, "
              f"phrase {c['phrase']}, riff {c['riff']}, turnaround every {c['every']} ({c['strength']})")
        a, b = notes_of(old['music'][i], new['fields']), notes_of(new['music'][i], new['fields'])
        rows = []
        for key in sorted(set(a) | set(b), key=lambda k: (k[1], k[0])):
            if a.get(key) == b.get(key):
                continue
            layer, s = key
            was = describe(a[key]) if key in a else '-'
            now = describe(b[key]) if key in b else '-'
            rows.append(f'  {layer:5} {where(s):16} {was:28} -> {now}')
        print('\n'.join(rows[:40]) + (f'\n  ... {len(rows) - 40} more' if len(rows) > 40 else ''))


if '--diff' in sys.argv:
    k = sys.argv.index('--diff')
    diff(sys.argv[k + 1] if len(sys.argv) > k + 1 else 'HEAD')
else:
    g = read(ROOT, False)
    path = os.path.join(ROOT, 'tests', 'golden.json')
    try:
        old = json.load(open(path))
        print(f'{sum(1 for a, b in zip(old, g) if a != b)} of {len(g)} entries changed (python3 tools/golden.py --diff shows what)')
    except Exception:
        pass
    # one hash per line, so a git diff shows which entries changed
    open(path, 'w').write(json.dumps(g, indent=0) + '\n')
    print(f'{len(g)} lines written ({len(set(g))} distinct)')

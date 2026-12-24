# Runs tests/test.html in headless Chromium and prints the results; exits 1 if a check fails.
# Needs Python 3 and Playwright (pip install playwright && playwright install chromium).
import os, socket, subprocess, sys, time, urllib.request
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
# Playback checks: they need real audio (autoplay allowed), so they run here instead of in test.html. A hook records
# every audio connection and every scheduled sound, so a sound counts only if it still reaches the speakers.
HOOK = r"""
(()=>{const E=new Map(),S=[];let mark=0;window.__aud={E,S,setMark:()=>{mark++}};
const P=AudioNode.prototype,oc=P.connect,od=P.disconnect;
P.connect=function(d,...a){if(d instanceof AudioNode){if(!E.has(this))E.set(this,new Set());E.get(this).add(d)}return oc.call(this,d,...a)};
P.disconnect=function(...a){if(a.length===0)E.delete(this);else if(a[0] instanceof AudioNode&&E.has(this))E.get(this).delete(a[0]);return od.apply(this,a)};
const fs=AudioParam.prototype.setValueAtTime;AudioParam.prototype.setValueAtTime=function(v,t){if(v===160)this.__kick=true;return fs.call(this,v,t)};
const st=AudioScheduledSourceNode.prototype.start;AudioScheduledSourceNode.prototype.start=function(t,...a){
  S.push({n:this,t:t||0,kick:!!(this.frequency&&this.frequency.__kick),saw:this.type==='sawtooth',mark});window.__ctx=this.context;return st.call(this,t,...a)};
window.__audible=n=>{const seen=new Set(),q=[n];while(q.length){const x=q.pop();if(x instanceof AudioDestinationNode)return true;if(seen.has(x))continue;seen.add(x);(E.get(x)||[]).forEach(y=>q.push(y))}return false};})();
"""
# waits until the bar after the current one is scheduled, changes something (change), waits until that bar has played
# and returns what was heard: kick times, line/glide note starts, the boundary and the bar length before/after
PLAY_JS = r"""async ([change, bpm2]) => {
  const A=window.__aud,c=()=>window.__ctx.currentTime,sleep=ms=>new Promise(r=>setTimeout(r,ms));
  const L=16*60/offbeater.state.bpm/4;
  while(!A.S.some(x=>x.kick))await sleep(20);
  const T0=Math.min(...A.S.filter(x=>x.kick).map(x=>x.t));
  let nb;for(;;){const i=Math.floor((c()-T0)/L);nb=T0+(i+1)*L;if(A.S.some(x=>x.kick&&x.t>=nb-1e-6)&&nb-c()>0.15)break;await sleep(15)}
  const idx=Math.round((nb-T0)/L)%offbeater.song.bars.length;
  A.setMark();eval(change);
  const L2=16*60/(bpm2||offbeater.state.bpm)/4;
  while(c()<nb+L2+0.3)await sleep(50);
  const aud=A.S.filter(x=>__audible(x.n));
  const ev=offbeater.events(),sx=L2/16,want=[...ev.pl,...ev.dv].filter(n=>n.s>=idx*16&&n.s<idx*16+16).map(n=>+(nb+(n.s-idx*16)*sx).toFixed(4)).sort((a,b)=>a-b);
  const got=aud.filter(x=>x.saw&&x.t>=nb-1e-4&&x.t<nb+L2-1e-4);
  return {nb,L,L2,kicks:aud.filter(x=>x.kick).map(x=>[+x.t.toFixed(4),x.mark]),
    want,got:[...new Set(got.map(x=>+x.t.toFixed(4)))].sort((a,b)=>a-b),oldAfter:aud.filter(x=>x.mark===0&&x.t>=nb-1e-4).length}}"""

def playback_checks(browser, port):
    res = []
    def run(name, setup, change, bpm2, judge):
        pg = browser.new_page()
        try:
            pg.add_init_script(HOOK)
            pg.goto(f'http://127.0.0.1:{port}/index.html')
            pg.wait_for_function('window.offbeater')
            pg.evaluate(f"localStorage.clear(); offbeater.setState({setup})")
            pg.click('#play')
            r = pg.evaluate(PLAY_JS, [change, bpm2])
            pg.click('#play')
            msg = judge(r)
            res.append((name, msg is True, '' if msg is True else str(msg)))
        except Exception as e:
            res.append((name, False, str(e)[:200]))
        finally:
            pg.close()
    base = "{bpm:150,bars:16,reese:0,perc:{kick:1,hat:0,clap:0,shaker:0},syn:{pluck:0,acid:0},end:{fill:'0'},locked:[]}"
    def grid(r):
        ks = r['kicks']; t = [k[0] for k in ks]
        if len(t) != len(set(t)): return f'{len(t)-len(set(t))} kicks doubled'
        t.sort(); bad = []
        for a, b in zip(t, t[1:]):
            step = (r['L'] if b <= r['nb'] + 1e-3 else r['L2']) / 4
            if abs(b - a - step) > 2e-3: bad.append(round(b - a, 4))
        return True if not bad else f'kick gaps {bad[:4]}'
    def line(r):
        g = grid(r)
        if g is not True: return g
        if r['oldAfter']: return f"{r['oldAfter']} sounds of the old line still play after the change"
        if not r['want']: return 'no notes expected in the next bar (test setup)'
        return True if r['got'] == r['want'] else f"next bar plays {r['got'][:6]}, the new line has {r['want'][:6]}"
    run('Playing: a new line is heard from the next bar, nothing doubled or left over', base, 'offbeater.setState({seed:offbeater.state.seed+1})', 0, line)
    run('Playing: a BPM change is heard from the next bar at the new tempo', base, 'offbeater.setState({bpm:175})', 175, line)
    return res

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        pg = browser.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(f'http://127.0.0.1:{PORT}/tests/test.html')
        try:
            pg.wait_for_function("document.getElementById('sum').textContent!=='Running…'", timeout=180000)
        except Exception:
            print('The tests did not finish.', 'page errors:', errs)
            sys.exit(1)
        out = pg.inner_text('#out')
        lines = out.splitlines()
        play = playback_checks(browser, PORT)
        lines += [f"{'✓' if ok_ else '✗'} {n}{' · ' + m if m else ''}" for n, ok_, m in play]
        print('\n'.join(l for l in lines if not l.startswith('✓')) or '')
        total = len([l for l in lines if l[:1] in '✓✗'])
        bad = len([l for l in lines if l.startswith('✗')])
        print(f'{bad} of {total} checks failed.' if bad else f'All {total} checks passed.')
        if errs:
            print('page errors:', errs)
        ok = not bad and not errs
finally:
    srv.kill()
sys.exit(0 if ok else 1)

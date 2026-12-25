import subprocess,time,base64,sys,json
from playwright.sync_api import sync_playwright
EX=json.load(open(sys.argv[2] if len(sys.argv)>2 else '/tmp/batch/all.json'));REC=set(sys.argv[1].split(',')) if len(sys.argv)>1 else set()
N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
srv=subprocess.Popen(['python3','-m','http.server','8997'],cwd='/home/claude/offbeater',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
HOOK="""(()=>{const c=DynamicsCompressorNode.prototype.connect;DynamicsCompressorNode.prototype.connect=function(d){if(!this.__rec){this.__rec=1;const md=this.context.createMediaStreamDestination();c.call(this,md);
 const r=new MediaRecorder(md.stream,{mimeType:'audio/webm;codecs=opus',audioBitsPerSecond:192000});window.__chunks=[];r.ondataavailable=e=>window.__chunks.push(e.data);window.__rec=r;r.start()}return c.apply(this,arguments)}})()"""
scores=[];meta={}
try:
 with sync_playwright() as p:
  b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
  for ex in EX:
   pg=b.new_page();pg.on('pageerror',lambda e:print('PAGEERR',e));pg.add_init_script(HOOK);pg.goto('http://localhost:8997/index.html');pg.wait_for_function('window.offbeater')
   pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_function('window.offbeater')
   st=dict(bpm=145,bars=16,syn={'lead':1,'acid':0},synLvl=0.8,perc={'kick':1,'hat':1,'clap':1,'shaker':0},reese=1);st.update(ex['st'])
   pg.evaluate("s=>offbeater.setState(s)",st)
   E=pg.evaluate("offbeater.synths()");R=pg.evaluate("offbeater.song.root")
   rel=lambda p:((p-R)%12)
   meta[ex['name']]={**ex['st'],'cell':E.get('leadCell') or 0}
   lines=[f"### {ex['name']}: scale {st['leadScale']}, type {st.get('leadType','-')}, mood {st['mood']}"]
   for bb in range(16):
     ns=[x for x in E['lead'] if bb*16<=x['s']<bb*16+16]
     lines.append(f"  bar {bb+1:2}: "+(' '.join(f"{x['s']-bb*16:g}:{N[x['p']%12]}{x['p']//12-2}[{rel(x['p'])}]({x['e']-x['s']:g}){'*chrom' if x.get('chroma') else ''}{'~gl' if x.get('gl') else ''}{'!throw' if x.get('thr') else ''}" for x in ns) or '— (rest)'))
   scores.append('\n'.join(lines))
   if ex['name'] in REC:
     pg.click('#play');L=16*60/145/4;pg.wait_for_timeout(int(L*16*1000)+1500)
     data=pg.evaluate("""async()=>{window.__rec.stop();await new Promise(r=>setTimeout(r,500));const bl=new Blob(window.__chunks);const buf=await bl.arrayBuffer();let s='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)s+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(s)}""")
     open('/tmp/batch/a.webm','wb').write(base64.b64decode(data))
     subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/batch/a.webm','-ac','2','-b:a','192k',(sys.argv[3] if len(sys.argv)>3 else "/home/claude/leaddemo/amostras")+f"/OBW_{ex['name']}.mp3"],check=True)
   pg.close()
finally: srv.kill()
open('/tmp/batch/scores.txt','w').write("Root G#. Steps are 16ths inside the bar (0-15); [n] = semitones above the root (0 root, 1 flat 2nd, 3/4 the 3rd, 5 4th, 7 5th, 8 flat 6th, 10 flat 7th, 11 leading tone); (n) = length in 16ths; *chrom = chromatic approach, ~gl = glide in, !throw = delay throw before silence. The lead is half-time over a 16th offbeat bass on the root, 145 BPM.\n\n"+'\n\n'.join(scores))
json.dump(meta,open('/tmp/batch/meta.json','w'))
print(json.dumps(meta))

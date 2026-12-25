import subprocess,time,sys
from playwright.sync_api import sync_playwright
JS="""(sc)=>{const R0=()=>offbeater.song.root;offbeater.setState({leadScale:sc});const sset=offbeater.leadScaleSet(),th=sset.includes(4)?4:3,stable=new Set([0,th,7]);let ends=0,endsBad=0,thr=0,thrBad=0,uns=0,unres=0,longUns=0,longs=0,steps=0,iv=0,leaps=0,notes=0,ch=0;
 for(let s=1;s<=150;s++){offbeater.setState({seed:s,bars:16,leadScale:sc,leadSpace:'medium',mood:'psy'});const R=R0(),L=offbeater.synths().lead;notes+=L.length;
  L.forEach((n,i)=>{const d=((n.p-R)%12+12)%12,nx=L[i+1],len=n.e-n.s,end=!nx||nx.s-n.e>=4||len>=6;if(n.chroma)ch++;
   if(end){ends++;if(!stable.has(d))endsBad++}if(n.thr){thr++;if(!stable.has(d))thrBad++}if(len>=4){longs++;if(!stable.has(d))longUns++}
   if(!stable.has(d)&&!n.chroma){uns++;const a=L[i+1],b=L[i+2],st=m=>stable.has(((m.p-R)%12+12)%12);const ok=a&&Math.abs(a.p-n.p)<=2&&(st(a)||(b&&Math.abs(b.p-a.p)<=2&&st(b)));if(!ok)unres++}
   if(nx&&nx.s-n.e<4){const j=Math.abs(nx.p-n.p);if(j){iv++;if(j<=2)steps++;if(j>=5)leaps++}}})}
 return {endsUnstable:(100*endsBad/ends).toFixed(0)+'%',throwsUnstable:thrBad+'/'+thr,longUnstable:(100*longUns/longs).toFixed(0)+'%',tensionUnresolved:(100*unres/uns).toFixed(0)+'%',tensionShare:(100*uns/notes).toFixed(0)+'%',steps:(100*steps/iv).toFixed(0)+'%',leaps:(100*leaps/iv).toFixed(0)+'%',notes16:(notes/150).toFixed(1),chroma16:(ch/150).toFixed(2)}}"""
srv=subprocess.Popen(['python3','-m','http.server','8995'],cwd=sys.argv[1],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
try:
 with sync_playwright() as p:
  pg=p.chromium.launch().new_page();pg.goto('http://localhost:8995/index.html');pg.wait_for_function('window.offbeater')
  for sc in ['phrydom','phrygian','harm']: print(sys.argv[2].ljust(6),sc.ljust(9),pg.evaluate(JS,sc))
finally: srv.kill()

import subprocess,time,sys
from playwright.sync_api import sync_playwright
JS="""(sc)=>{let rep=0,pairs=0,root=0,n=0,dom=0,bars=0,distinct=0;for(let s=1;s<=150;s++){offbeater.setState({seed:s,bars:16,leadScale:sc,leadSpace:'medium',mood:'psy'});const R=offbeater.song.root,L=offbeater.synths().lead;
 L.forEach((x,i)=>{n++;if(((x.p-R)%12+12)%12===0)root++;const y=L[i+1];if(y&&y.s-x.e<4){pairs++;if(y.p===x.p)rep++}});
 for(let b=0;b<16;b++){const B=L.filter(x=>x.s>=b*16&&x.s<b*16+16);if(B.length<3)continue;bars++;const c={};B.forEach(x=>c[x.p]=(c[x.p]||0)+1);if(Math.max(...Object.values(c))/B.length>0.5)dom++;distinct+=Object.keys(c).length}}
 return {repeatedNext:(100*rep/pairs).toFixed(0)+'%',rootShare:(100*root/n).toFixed(0)+'%',barsOneNoteOver50:(100*dom/bars).toFixed(0)+'%',distinctPerBar:(distinct/bars).toFixed(2)}}"""
srv=subprocess.Popen(['python3','-m','http.server','8989'],cwd=sys.argv[1],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
try:
 with sync_playwright() as p:
  pg=p.chromium.launch().new_page();pg.goto('http://localhost:8989/index.html');pg.wait_for_function('window.offbeater')
  for sc in ['phrydom','phrygian','harm']: print(sys.argv[2].ljust(6),sc.ljust(9),pg.evaluate(JS,sc))
finally: srv.kill()

import json, sys
sys.path.insert(0, '/home/claude/deploy')
from shell import NAV_CSS, nav_html, NAV_JS, CASES

info = {n: (h, t) for n, h, t in CASES}
TILES = []
for n in ['Bitlime', 'Spedia', 'Lenovo', 'Sber', 'Atria', 'UULA', 'Skyro', 'Akiva']:
    h, t = info[n]
    TILES.append({'c': n, 's': f'assets/covers/{n.lower()}.webp', 'href': h, 't': t,
                  'big': n in ('Bitlime', 'UULA')})
TILES.append({'c': 'Motion', 's': 'assets/covers/motion.webp', 'href': None, 't': 'Showreel · 7 years',
              'big': False, 'v': 'https://player.vimeo.com/video/986483979?h=e9f316cb5d&autoplay=1'})

HTML = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Anastasia Volkova — Product Designer</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}
html,body{margin:0;height:100%;overflow:hidden;background:#07080C;color:#F2F1EC;font-family:'Archivo',system-ui,sans-serif}
.mono{font-family:'JetBrains Mono',monospace;font-size:12px;letter-spacing:.02em;text-transform:uppercase}
__NAVCSS__
#field{position:fixed;inset:0;overflow:hidden;cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none}
#field.drag{cursor:grabbing}
#plane{position:absolute;left:0;top:0;will-change:transform}
.t{position:absolute;border-radius:20px;overflow:hidden;background:#14151B;display:block;text-decoration:none;color:#F2F1EC}
.t img{width:100%;height:100%;object-fit:cover;display:block;pointer-events:none;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.t:hover img{transform:scale(1.04)}
.t .cap{position:absolute;right:12px;bottom:12px;display:flex;flex-direction:column;align-items:flex-start;gap:3px;padding:8px 14px;border-radius:14px;background:rgba(10,10,12,.78);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.12);opacity:0;transform:translateY(6px);transition:.25s;white-space:nowrap}
.t:hover .cap{opacity:1;transform:none}
.cap b{font-size:15px;font-weight:800;letter-spacing:-.02em}
.t.big .cap{right:20px;bottom:20px;padding:11px 18px}
.t.big .cap b{font-size:18px}
.cap span{font-family:'JetBrains Mono',monospace;font-size:10px;text-transform:uppercase;color:#B9B8B2}
.t:not(.big) .cap span{display:none}
.t .play{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:56px;height:56px;border-radius:50%;background:rgba(242,241,236,.92);display:flex;align-items:center;justify-content:center}
#hero{position:fixed;left:50%;top:50%;z-index:10;width:min(720px,calc(100vw - 48px));transform:translate(-50%,-46%);background:rgba(10,10,12,.88);backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px);border:1px solid rgba(255,255,255,.1);color:#F2F1EC;border-radius:28px;padding:40px 40px 32px;box-shadow:0 40px 100px rgba(0,0,0,.6);transition:all .55s cubic-bezier(.2,.8,.2,1);overflow:hidden}
#hero::before{content:"";position:absolute;inset:0;background:radial-gradient(70% 90% at 100% 0%,rgba(200,240,75,.22),rgba(200,240,75,0) 60%),radial-gradient(60% 80% at 0% 100%,rgba(43,80,230,.35),rgba(43,80,230,0) 60%);pointer-events:none}
#hero > *{position:relative}
#hero .kick{color:#C8F04B}
#hero h1{margin:14px 0 12px;font-size:56px;line-height:.95;letter-spacing:-.045em;font-weight:900;text-transform:uppercase}
#hero p{margin:0 0 24px;color:#B9B8B2;font-size:16px;line-height:1.45;max-width:440px}
#hero .row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.btn{white-space:nowrap;flex:none;height:48px;padding:0 22px;border-radius:999px;display:inline-flex;align-items:center;font-weight:600;font-size:15px;text-decoration:none;border:1px solid rgba(242,241,236,.25);color:#F2F1EC}
.btn.lime{background:#C8F04B;border-color:#C8F04B;color:#111}
#hero .mini{display:none;align-items:center;justify-content:space-between;gap:16px;width:100%}
.typer{white-space:nowrap;color:#C8F04B}
.typer::before{content:"code";animation:heroType 9.05s steps(1,end) infinite}
@keyframes heroType{0.00%{content:"c"}1.44%{content:"co"}2.87%{content:"cod"}4.31%{content:"code"}23.43%{content:"cod"}24.20%{content:"co"}24.97%{content:"c"}25.75%{content:""}30.39%{content:"s"}31.82%{content:"sy"}33.26%{content:"sys"}34.70%{content:"syst"}36.13%{content:"syste"}37.57%{content:"system"}56.69%{content:"syste"}57.46%{content:"syst"}58.23%{content:"sys"}59.01%{content:"sy"}59.78%{content:"s"}60.55%{content:""}65.19%{content:"m"}66.63%{content:"mo"}68.07%{content:"mot"}69.50%{content:"moti"}70.94%{content:"motio"}72.38%{content:"motion"}91.49%{content:"motio"}92.27%{content:"moti"}93.04%{content:"mot"}93.81%{content:"mo"}94.59%{content:"m"}95.36%{content:""}100%{content:""}}
.caret{display:inline-block;width:2px;height:1em;margin-left:2px;background:#C8F04B;vertical-align:-0.15em;animation:heroCaret .9s steps(1,end) infinite}
@keyframes heroCaret{0%{opacity:1}50%{opacity:0}}
.caret.big{width:.07em;height:.78em;margin-left:.06em;vertical-align:-0.02em}
#hero .mini .t1{white-space:nowrap;overflow:hidden;min-width:0;font-size:20px;font-weight:800;letter-spacing:-.02em}
#hero .mini .t1 .typer{color:#C8F04B;margin-left:6px}
#hero.small{top:84px;transform:translate(-50%,0);padding:10px 10px 10px 22px;border-radius:999px}
#hero.small .full{display:none}
#hero.small .mini{display:flex}
#hero.small .btn{height:40px;padding:0 18px;font-size:14px}
#back{position:fixed;left:50%;bottom:24px;transform:translate(-50%,20px);z-index:10;height:44px;padding:0 20px;border-radius:999px;border:0;background:#F2F1EC;color:#111;font:600 14px 'Archivo',sans-serif;cursor:pointer;opacity:0;pointer-events:none;transition:.3s;box-shadow:0 10px 30px rgba(0,0,0,.25)}
#back.on{opacity:1;pointer-events:auto;transform:translate(-50%,0)}
@media (max-width:760px){
#hero{width:calc(100vw - 24px);padding:24px 20px 20px;border-radius:22px;top:auto;bottom:16px;transform:translate(-50%,0)}
#hero h1{font-size:clamp(26px,8.2vw,34px);margin:10px 0 10px}
#hero p{font-size:14px;margin-bottom:18px}
#hero .row .mono{display:none}
.btn{height:44px;padding:0 18px;font-size:14px}
#hero.small{top:76px;bottom:auto;padding:8px 8px 8px 16px}
#hero .mini .t1{font-size:15px}
#hero .mini .lead{display:none}
#back{bottom:16px}
.t{border-radius:14px}
.t .cap{display:none}
}
#lb{position:fixed;inset:0;z-index:1000;background:rgba(8,8,8,.94);display:none;align-items:center;justify-content:center;padding:24px}
#lb.on{display:flex}
#lb .box{width:min(92vw,calc(84vh * 16 / 9));aspect-ratio:16/9;border-radius:18px;overflow:hidden;background:#000}
#lb iframe{width:100%;height:100%;border:0;display:block}
#lb .x{position:absolute;top:20px;right:20px;width:48px;height:48px;border-radius:50%;border:0;background:rgba(242,241,236,.12);color:#F2F1EC;font-size:26px;cursor:pointer}
</style>
</head>
<body>
__NAV__
<div id="field" aria-label="Case wall: drag to explore"><div id="plane"></div></div>
<section id="hero">
<div class="full">
<div class="mono kick">Product designer · Design engineer</div>
<h1>Product designer<br><span style="white-space:nowrap">who ships <span class="typer" aria-hidden="true"></span><span class="caret big" aria-hidden="true"></span></span><span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">code, systems and motion</span></h1>
<p>Your fastest path to an MVP and to production: design, code and marketing that brings users in</p>
<div class="row"><a class="btn lime" href="about.html#contact">Contact</a><a class="btn" href="#">Download CV</a><span class="mono" style="color:#8A8983;margin-left:8px">Drag to explore</span></div>
</div>
<div class="mini"><div class="t1"><span class="lead">Product designer </span>who ships <span class="typer" aria-hidden="true"></span><span class="caret" aria-hidden="true"></span><span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">code, systems and motion</span></div><a class="btn lime" href="about.html#contact">Contact</a></div>
</section>
<button id="back">Back to center</button>
<div id="lb" role="dialog" aria-modal="true" aria-label="Video"><button class="x" aria-label="Close">&times;</button><div class="box"></div></div>
<script>
const TILES = __TILES__;
(function(){
const MOB=innerWidth<760, SC=MOB?0.62:1;
const CW=Math.round(300*SC), CH=Math.round(225*SC), G=MOB?10:16, PX=CW+G, PY=CH+G, NC=12, NR=12, W=NC*PX, H=NR*PY;
const bigs=TILES.filter(t=>t.big), smalls=TILES.slice();
const occ=Array.from({length:NR},()=>Array(NC).fill(null));
const block=[]; let bi=0, si=0;
let seed=11; const rnd=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646;};
const used={};
const cellAt=(rr,cc)=>occ[(rr+NR)%NR][(cc+NC)%NC];
const score=(name,r,c,w)=>{let sc=0;const R=4;for(let rr=r-R;rr<r+w+R;rr++)for(let cc=c-R;cc<c+w+R;cc++){if(cellAt(rr,cc)===name){const d=Math.max(Math.max(r-rr,rr-(r+w-1),0),Math.max(c-cc,cc-(c+w-1),0));sc+=[0,100,40,15,5][d]||0;}}return sc;};
const pick=(list,_idx,r,c,w)=>{let best=null,bs=1e9;const cand=list.slice().sort((a,b)=>((used[a.c]||0)-(used[b.c]||0))||(rnd()-0.5));
  for(const t of cand){const s=score(t.c,r,c,w)*100+(used[t.c]||0);if(s<bs){bs=s;best=t;}} used[best.c]=(used[best.c]||0)+1; return [best,0];};
// first view: every case once, UULA top left, Bitlime bottom right
for(const [n,r,c,w] of [['UULA',4,4,2],['Bitlime',6,7,2],['Skyro',5,6,1],['Spedia',5,7,1],['Motion',5,8,1],['Sber',6,4,1],['Atria',7,4,1],['Lenovo',7,5,1],['Akiva',7,6,1],['Motion',6,5,1],['Atria',6,6,1],['Lenovo',4,6,1],['Sber',4,7,1],['Akiva',4,8,1]]){const t=TILES.find(x=>x.c===n); for(let i=0;i<w;i++)for(let j=0;j<w;j++)occ[r+i][c+j]=n; used[n]=(used[n]||0)+1; block.push({t,x:c*PX,y:r*PY,w:w*CW+(w-1)*G,h:w*CH+(w-1)*G,big:w>1?1:0});}
for(let r=0;r<NR;r++)for(let c=0;c<NC;c++){
  if(occ[r][c]) continue;
  const fits=r+1<NR&&c+1<NC&&!occ[r][c+1]&&!occ[r+1][c]&&!occ[r+1][c+1];
  const wantBig=fits&&((r*7+c*3)%5===0);
  if(wantBig){ let t;[t,bi]=pick(bigs,bi,r,c,2); occ[r][c]=occ[r][c+1]=occ[r+1][c]=occ[r+1][c+1]=t.c; block.push({t,x:c*PX,y:r*PY,w:2*CW+G,h:2*CH+G,big:1}); }
  else { let t;[t,si]=pick(smalls,si,r,c,1); occ[r][c]=t.c; block.push({t,x:c*PX,y:r*PY,w:CW,h:CH}); }
}
const plane=document.getElementById('plane'), field=document.getElementById('field');
const frag=document.createDocumentFragment();
for(let bx=-1;bx<=1;bx++)for(let by=-1;by<=1;by++)for(const b of block){
  const t=b.t, a=document.createElement('a'); a.className='t'+(b.big?' big':'');
  a.style.cssText=`left:${b.x+bx*W}px;top:${b.y+by*H}px;width:${b.w}px;height:${b.h}px`;
  a.href=t.v||t.href||'#'; if(t.v)a.dataset.v=t.v;
  a.innerHTML=`<img src="${t.s}" alt="${t.c} cover" loading="lazy" draggable="false">`+`<div class="cap"><b>${t.c}</b><span>${t.href||t.v?t.t:'Case soon'}</span></div>`;
  frag.appendChild(a);
}
plane.appendChild(frag);
const ox0=-(W/2-field.clientWidth/2), oy0=-(H/2-field.clientHeight/2);
let ox=ox0, oy=oy0, vx=0, vy=0, drag=false, lx=0, ly=0, moved=0, anim=null;
const hero=document.getElementById('hero'), back=document.getElementById('back');
const mod=(a,n)=>((a%n)+n)%n;
function render(){ plane.style.transform=`translate3d(${mod(ox,W)-W}px,${mod(oy,H)-H}px,0)`; const far=Math.hypot(ox-ox0,oy-oy0)>40; hero.classList.toggle('small',far); back.classList.toggle('on',far); }
function loop(){ if(!drag){ ox+=vx; oy+=vy; vx*=0.94; vy*=0.94; if(Math.abs(vx)<0.05&&Math.abs(vy)<0.05) vx=vy=0; } render(); anim=(drag||vx||vy)?requestAnimationFrame(loop):null; }
const kick=()=>{ if(!anim) anim=requestAnimationFrame(loop); };
field.addEventListener('pointerdown',e=>{drag=true;moved=0;lx=e.clientX;ly=e.clientY;vx=vy=0;field.classList.add('drag');field.setPointerCapture(e.pointerId);kick();});
field.addEventListener('pointermove',e=>{ if(!drag)return; const dx=e.clientX-lx, dy=e.clientY-ly; lx=e.clientX; ly=e.clientY; ox+=dx; oy+=dy; vx=dx; vy=dy; moved+=Math.abs(dx)+Math.abs(dy); });
const up=e=>{ if(!drag)return; drag=false; field.classList.remove('drag'); kick(); if(moved<6){ const el=document.elementFromPoint(e.clientX,e.clientY); const a=el&&el.closest('.t'); if(a) openTile(a); } };
field.addEventListener('pointerup',up); field.addEventListener('pointercancel',up);
field.addEventListener('click',e=>e.preventDefault());
field.addEventListener('wheel',e=>{ e.preventDefault(); ox-=e.deltaX; oy-=e.deltaY; vx=vy=0; render(); },{passive:false});
back.addEventListener('click',()=>{ const sx=ox, sy=oy, t0=performance.now(); vx=vy=0;
  const tx=ox0+Math.round((ox-ox0)/W)*W, ty=oy0+Math.round((oy-oy0)/H)*H;
  (function step(t){ const p=Math.min(1,(t-t0)/700), k=1-Math.pow(1-p,3); ox=sx+(tx-sx)*k; oy=sy+(ty-sy)*k; render(); if(p<1) requestAnimationFrame(step); else {ox=ox0;oy=oy0;render();} })(t0);
});
const lb=document.getElementById('lb'), box=lb.querySelector('.box');
function openTile(a){ if(a.dataset.v){ box.innerHTML='<iframe src="'+a.dataset.v+'" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>'; lb.classList.add('on'); } else { const h=a.getAttribute('href'); if(h&&h!=='#') location.href=h; } }
function close(){ lb.classList.remove('on'); box.innerHTML=''; }
lb.addEventListener('click',e=>{ if(e.target===lb||e.target.classList.contains('x')) close(); });
document.addEventListener('keydown',e=>{ if(e.key==='Escape') close(); });
window.addEventListener('resize',render);
render();
})();
</script>
__NAVJS__
</body>
</html>
'''

def build(out):
    html = (HTML.replace('__NAVCSS__', NAV_CSS).replace('__NAV__', nav_html(page='index.html'))
            .replace('__NAVJS__', NAV_JS).replace('__TILES__', json.dumps(TILES)))
    open(out, 'w', encoding='utf-8').write(html)

if __name__ == '__main__':
    build(sys.argv[1])

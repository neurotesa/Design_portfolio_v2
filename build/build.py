import json,re,os,shutil,sys
sys.path.insert(0,'/home/claude/deploy')
import sber_case
import atria_case
sys.path.insert(0,'/home/claude/deploy')
from expand import page
P='/home/claude/canvas/project/'
OUT='/home/claude/design_portfolio_v2/'
BM=json.load(open('/home/claude/blobmap.json'))
pages={'Main.dc.html':('index.html',{}),
 'Bitlime.dc.html':('bitlime.html',{'mode':'all','from':0,'to':99,'next':''}),
 'AtriaCase.dc.html':('atria.html',{'from':0,'to':99,'next':''}),
 'LenovoCase.dc.html':('lenovo.html',{'from':0,'to':99,'next':''}),
 'UulaCase.dc.html':('uula.html',{'from':0,'to':99,'next':''}),
 'AkivaCase.dc.html':('akiva.html',{'from':0,'to':99,'next':''}),
 'SberCase.dc.html':('sber.html',{'from':0,'to':99})}
links={k:v[0] for k,v in pages.items()}
os.makedirs(OUT+'assets',exist_ok=True)
used=set()
def _stitched(src):
    """AtriaCase is split over three editable boards; take each block from the board that shows it."""
    return P+src
    import re as __re
    base=open(P+'AtriaCase.dc.html',encoding='utf-8').read()
    owners={0:'AtriaCase.dc.html',1:'AtriaCase.dc.html',2:'AtriaCase2.dc.html',3:'AtriaCase3.dc.html',4:'AtriaCase3.dc.html'}
    def block(txt,k):
        i=txt.find('<sc-if value="{{b%d}}"'%k)
        j=txt.find('<sc-if value="{{b%d}}"'%(k+1)) if k<4 else txt.find('<sc-if value="{{hasNext}}"')
        return txt[i:j]
    out=base
    for k,f in owners.items():
        if f=='AtriaCase.dc.html': continue
        other=open(P+f,encoding='utf-8').read()
        out=out.replace(block(base,k),block(other,k))
    tmp='/tmp/_atria_stitched.dc.html'; open(tmp,'w',encoding='utf-8').write(out); return tmp
for src,(dst,props) in pages.items():
    title,helmet,body=page(_stitched(src),props)
    def blob(m):
        i=m.group(1);a=BM['A'][i];ext={'image/webp':'.webp','video/mp4':'.mp4','image/png':'.png','image/jpeg':'.jpg','image/svg+xml':'.svg'}[a['content_type']]
        used.add((i,ext));return 'assets/'+i+ext
    doc=helmet+body
    doc=re.sub(r'/_blob/([0-9a-f]{32})',blob,doc)
    for k,v in links.items(): doc=doc.replace('href="'+k+'"','href="'+v+'"')
    left=re.findall(r'href="([^"#]*\.dc\.html)"',doc)
    if left: print(dst,'unmapped',set(left))
    html=f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{title}</title>\n{helmet_fix(doc) if False else ""}</head>\n<body>\n{doc}\n</body>\n</html>\n'
    if dst=='index.html':
        html=html.replace('</body>','<style>\n#lb{position:fixed;inset:0;z-index:1000;background:rgba(8,8,8,.94);display:none;align-items:center;justify-content:center;padding:24px}\n#lb.on{display:flex;animation:lbIn .25s ease}\n@keyframes lbIn{from{opacity:0}to{opacity:1}}\n#lb .box{width:min(92vw,calc(84vh * 16 / 9));aspect-ratio:16/9;border-radius:18px;overflow:hidden;background:#000}\n#lb iframe{width:100%;height:100%;border:0;display:block}\n#lb .x{position:absolute;top:20px;right:20px;width:48px;height:48px;border-radius:50%;border:0;background:rgba(242,241,236,.12);color:#F2F1EC;font-size:26px;line-height:1;cursor:pointer}\n</style>\n<div id="lb" role="dialog" aria-modal="true" aria-label="Video"><button class="x" aria-label="Close">&times;</button><div class="box"></div></div>\n<script>\n(function(){var lb=document.getElementById(\'lb\'),box=lb.querySelector(\'.box\');\nfunction close(){lb.classList.remove(\'on\');box.innerHTML=\'\';document.body.style.overflow=\'\';}\ndocument.querySelectorAll(\'a.vid\').forEach(function(a){a.addEventListener(\'click\',function(e){e.preventDefault();box.innerHTML=\'<iframe src="\'+a.href+\'" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>\';lb.classList.add(\'on\');document.body.style.overflow=\'hidden\';});});\nlb.addEventListener(\'click\',function(e){if(e.target===lb||e.target.classList.contains(\'x\'))close();});\ndocument.addEventListener(\'keydown\',function(e){if(e.key===\'Escape\')close();});\nvar car=document.querySelector(\'.car\');document.querySelectorAll(\'.carBtn\').forEach(function(b){b.addEventListener(\'click\',function(){var it=car.querySelector(\'a\');car.scrollBy({left:(+b.dataset.dir)*(it.offsetWidth+12),behavior:\'smooth\'});});});\n})();\n</script>\n</body>')
    open(OUT+dst,'w',encoding='utf-8').write(html)
for i,ext in used: shutil.copy(BM['map'][i],OUT+'assets/'+i+ext)
print('assets',len(used))

# ---- home = case wall, old long page -> about.html
import re as _re
sys.path.insert(0,'/home/claude/deploy')
from shell import NAV_CSS, nav_html, NAV_JS
import field as _field
_s=open(OUT+'index.html',encoding='utf-8').read()
def _cut(s,start,end_tag):
    i=s.find(start)
    if i<0: return s
    j=s.find(end_tag,i)+len(end_tag)
    return s[:i]+s[j:]
_s=_cut(_s,'<header','</header>')
_s=_cut(_s,'<section id="top"','</section>')
_i=_s.find('<div style="overflow:hidden;padding:16px 0;margin-bottom:56px" aria-hidden="true">')
if _i>=0:
    _j=_s.find('<section id="cases"',_i); _s=_s[:_i]+_s[_j:]
_s=_cut(_s,'<section id="cases"','</section>')
_s=_cut(_s,'<section id="motion"','</section>')
_s=_s.replace('<section id="about" style="margin-top:88px;','<section id="about" style="margin-top:24px;')
_s=_s.replace('</style>','\n'+NAV_CSS+'\nbody{padding-top:64px}\nhtml{scroll-behavior:smooth}\n#about,#experience,#contact{scroll-margin-top:84px}\n</style>',1)
_s=_s.replace('<body>','<body>\n'+nav_html(about_href='',page='about.html'),1)
_s=_s.replace('</body>',NAV_JS+'\n</body>')
_s=_re.sub(r'<title>[^<]*</title>','<title>About — Anastasia Volkova</title>',_s,1)
for _a,_b in [('body{margin:0;background:#F2F1EC}','body{margin:0;background:#07080C;color:#F2F1EC}'),('a{color:#111}a:hover{color:#555}','a{color:#F2F1EC}a:hover{color:#C8F04B}'),
  ('border-bottom:1px solid #111','border-bottom:1px solid rgba(255,255,255,.16)'),('border-top:1px solid #111','border-top:1px solid rgba(255,255,255,.16)'),('#CFCCC2','rgba(255,255,255,.08)'),
  ('background:#E9E7DF','background:#14151B'),("color:#111;background:#F2F1EC;padding:20px","color:#111;background:#07080C;padding:20px"),('color:#111','color:#F2F1EC'),('color:#333','color:#B9B8B2'),('color:#555','color:#8A8983'),
  ('.lnk{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px;border-radius:999px;border:1px solid #111;','.lnk{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px;border-radius:999px;border:1px solid rgba(255,255,255,.3);color:#F2F1EC;'),
  ('.lnk.code{background:#111;color:#F2F1EC}.lnk.code:hover{background:#333;color:#fff}','.lnk.code{background:#F2F1EC;color:#111}.lnk.code:hover{background:#C8F04B;color:#111}')]:
    _s=_s.replace(_a,_b)
_s=_s.replace('Almaty · UTC+5','Belgrade · UTC+1').replace('.lsw .on{background:#F2F1EC;color:#F2F1EC}','.lsw .on{background:#F2F1EC;color:#111}')
_s=_s.replace('.gnav .links > a.cta{background:#C8F04B;color:#F2F1EC}','.gnav .links > a.cta{background:#C8F04B;color:#111}')
open(OUT+'about.html','w',encoding='utf-8').write(_s)
_field.build(OUT+'index.html')
print('home+about built')
# Skyro sits between UULA and Akiva in the "Next case" chain
_u=open(OUT+'uula.html',encoding='utf-8').read()
_u=_u.replace('href="akiva.html" style="display:block;font-size:clamp(40px,6vw,88px);font-weight:500;letter-spacing:-0.05em;margin-top:8px;text-decoration:none;color:#F2F3F7">Akiva</a>','href="skyro.html" style="display:block;font-size:clamp(40px,6vw,88px);font-weight:500;letter-spacing:-0.05em;margin-top:8px;text-decoration:none;color:#F2F3F7">Skyro</a>')
open(OUT+'uula.html','w',encoding='utf-8').write(_u)

import skyro_build as _sk; _sk.build(OUT+'skyro.html'); print('skyro built')

import finalize as _fin; _fin.run(OUT)
_fin.favicons(OUT)
sber_case.proto_ru(OUT)
sber_case.ru_images(OUT)
atria_case.ru_images(OUT)

# ---- favicon: cache-busting version, so browsers drop the old site's icon
import glob as _g, re as _r, subprocess as _sp
_sp.run(['python3', '/home/claude/deploy/atria_try.py'], check=True)
_sp.run(['python3', '/home/claude/deploy/skyro_proto.py'], check=True)
for _f in _g.glob(OUT + '*.html') + _g.glob(OUT + 'ru/*.html'):
    _s = open(_f, encoding='utf-8').read()
    _n = _r.sub(r'(favicon\.ico|favicon-32\.png|favicon-512\.png|apple-touch-icon\.png)(\?v=\d+)?"', r'\1?v=2"', _s)
    # covers: version by file content, so a re-shot cover is never served from cache
    def _cv(m):
        import hashlib
        try: h = hashlib.md5(open(OUT + 'assets/covers/' + m.group(1), 'rb').read()).hexdigest()[:8]
        except OSError: return m.group(0)
        return 'covers/' + m.group(1) + '?v=' + h
    _n = _r.sub(r'covers/([a-z0-9_-]+\.webp)(\?v=[0-9a-f]+)?', _cv, _n)
    if _n != _s: open(_f, 'w', encoding='utf-8').write(_n)
shutil.copy(OUT + 'assets/favicon.ico', OUT + 'favicon.ico')

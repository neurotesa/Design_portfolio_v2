import json,re,asyncio,sys,math
sys.path.insert(0,'/home/claude/deploy')
from expand import page,vals
P='/home/claude/canvas/project/'
BM=json.load(open('/home/claude/blobmap.json'))
C=json.load(open(P+'canvas.json'))
targets=[]
for name,bd in C['boards'].items():
    base=re.sub(r'(Mobile)?\d*\.dc\.html$','',name)
    if base not in ('Main','Bitlime','AtriaCase','LenovoCase','UulaCase','AkivaCase'): continue
    s=open(P+name).read()
    m=re.search(r'<dc-import name="(\w+)"([^>]*)>',s)
    if m:
        comp=m.group(1)+'.dc.html'; v=vals(P+name,{}); attrs=m.group(2)
        props={}
        for k in ('from','to','next'):
            am=re.search(k+r'="\{\{(\w+)\}\}"',attrs)
            if am: props[k]=v.get(am.group(1))
    else: comp=name; props={}
    targets.append((name,comp,props,bd['w']))
def doc(comp,props):
    t,h,b=page(P+comp,props)
    d='<!doctype html><html><head><meta charset=utf-8>'+h+'</head><body>'+b+'</body></html>'
    return re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'http://b.local/'+m.group(1),d)
from playwright.async_api import async_playwright
async def main():
    res={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for name,comp,props,w in targets:
            pg=await b.new_page(viewport={'width':w,'height':900})
            async def rt(r):
                u=r.request.url
                if u.startswith('http://b.local/'): return await r.fulfill(path=BM['map'][u[15:47]])
                return await r.abort() if 'fonts' in u else await r.continue_()
            await pg.route('**/*',rt)
            await pg.set_content(doc(comp,props)); await pg.wait_for_timeout(1500)
            res[name]=await pg.evaluate('document.body.scrollHeight'); await pg.close()
        await b.close()
    print(json.dumps(res))
asyncio.run(main())

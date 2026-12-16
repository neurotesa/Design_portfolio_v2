import json,re,asyncio,sys
sys.path.insert(0,'/home/claude/deploy')
from expand import page
from playwright.async_api import async_playwright
BM=json.load(open('/home/claude/blobmap.json'))
def doc(f,extra_css=''):
    t,h,b=page('/home/claude/canvas/project/'+f,{})
    d='<!doctype html><html><head><meta charset=utf-8>'+h+'<style>'+extra_css+'</style></head><body>'+b+'</body></html>'
    return re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'http://b.local/'+m.group(1),d)
SBER='''<!doctype html><html><head><style>body{margin:0}</style></head><body>
<div id="c" style="width:800px;height:600px;background:#1E9E56;color:#F2F1EC;font-family:Archivo,Helvetica,Arial,sans-serif;position:relative;overflow:hidden;box-sizing:border-box;padding:64px;display:flex;flex-direction:column;justify-content:space-between">
<div style="font:500 22px 'JetBrains Mono',monospace;letter-spacing:.04em;opacity:.85">BROKERAGE APP · iOS · ANDROID · WEB</div>
<div><div style="font-size:120px;font-weight:800;letter-spacing:-.05em;line-height:.9">−17%</div>
<div style="font-size:120px;font-weight:800;letter-spacing:-.05em;line-height:.9;opacity:.55">−20%</div>
<div style="font-size:28px;margin-top:28px;opacity:.9;max-width:560px;line-height:1.3">Drop-off and time to action after the redesign of the account, asset card and history</div></div>
<div style="position:absolute;right:-120px;top:-120px;width:420px;height:420px;border-radius:50%;border:2px solid rgba(242,241,236,.25)"></div>
<div style="position:absolute;right:-40px;top:-40px;width:260px;height:260px;border-radius:50%;border:2px solid rgba(242,241,236,.2)"></div>
</div></body></html>'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    async def mk(w):
      pg=await b.new_page(viewport={'width':w,'height':900},device_scale_factor=2)
      async def rt(r):
        u=r.request.url
        if u.startswith('http://b.local/'): return await r.fulfill(path=BM['map'][u[15:47]])
        return await r.abort()
      await pg.route('**/*',rt); return pg
    pg=await mk(1440)
    await pg.set_content(doc('Main.dc.html','.cov{border-radius:0!important}.cov > span.mono[style*=\"left:20px\"]{display:none}'));await pg.wait_for_timeout(1500)
    await pg.locator('.cov').first.screenshot(path='/home/claude/covers/bitlime.png')
    pg=await mk(1440)
    await pg.set_content(doc('MainBento.dc.html','.tc{border-radius:0!important}.tile.s4 .tc{aspect-ratio:4/3!important}.tc > span.mono{display:none}'));await pg.wait_for_timeout(1500)
    await pg.locator('a[href="AtriaCase.dc.html"] .tc').first.screenshot(path='/home/claude/covers/atria.png')
    pg=await mk(800); await pg.set_content(SBER); await pg.wait_for_timeout(300)
    await pg.locator('#c').screenshot(path='/home/claude/covers/sber.png')
    await b.close()
asyncio.run(main())

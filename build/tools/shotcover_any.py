import json,re,asyncio,sys
sys.path.insert(0,'/home/claude/deploy')
from expand import page
from playwright.async_api import async_playwright
BM=json.load(open('/home/claude/blobmap.json'))
t,h,b=page('/home/claude/canvas/project/Covers.dc.html',{})
d='<!doctype html><html><head><meta charset=utf-8>'+h+'<style>@font-face{font-family:Manrope;font-weight:500;src:url(file:///home/claude/design_portfolio_v2/assets/fonts/manrope-latin-500-normal.woff2)}@font-face{font-family:Manrope;font-weight:600;src:url(file:///home/claude/design_portfolio_v2/assets/fonts/manrope-latin-600-normal.woff2)}@font-face{font-family:Archivo;font-weight:400;src:url(file:///tmp/fs/node_modules/@fontsource/archivo/files/archivo-latin-400-normal.woff2)}@font-face{font-family:Archivo;font-weight:600;src:url(file:///tmp/fs/node_modules/@fontsource/archivo/files/archivo-latin-600-normal.woff2)}@font-face{font-family:Archivo;font-weight:800;src:url(file:///tmp/fs/node_modules/@fontsource/archivo/files/archivo-latin-800-normal.woff2)}[data-cover]{border-radius:0!important}</style></head><body>'+b+'</body></html>'
d=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'http://b.local/'+m.group(1),d)
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await br.new_page(viewport={'width':1600,'height':900},device_scale_factor=1.5)
    async def rt(r):
      u=r.request.url
      if u.startswith('http://b.local/'): return await r.fulfill(path=BM['map'][u[15:47]])
      if u.startswith('file://'): return await r.continue_()
      return await r.continue_() if u.startswith('data:') else await r.abort()
    await pg.route('**/*',rt)
    open('/tmp/cov.html','w').write(d); await pg.goto('file:///tmp/cov.html'); await pg.wait_for_timeout(2500)
    for k in sys.argv[1:]:
      await pg.locator(f'[data-cover="{k}"]').screenshot(path=f'/home/claude/covers/{k.lower()}_new.png')
    await br.close()
asyncio.run(main())

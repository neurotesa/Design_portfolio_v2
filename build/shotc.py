import json,re,asyncio,sys
sys.path.insert(0,'/home/claude/deploy')
from expand import page
from playwright.async_api import async_playwright
BM=json.load(open('/home/claude/blobmap.json'))
t,h,b=page('/home/claude/canvas/project/Covers.dc.html',{})
d='<!doctype html><html><head><meta charset=utf-8>'+h+'</head><body>'+b+'</body></html>'
d=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'http://b.local/'+m.group(1),d)
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await br.new_page(viewport={'width':2624,'height':900},device_scale_factor=1.5)
    async def rt(r):
      u=r.request.url
      if u.startswith('http://b.local/'): return await r.fulfill(path=BM['map'][u[15:47]])
      return await r.abort()
    await pg.route('**/*',rt); await pg.set_content(d); await pg.wait_for_timeout(1500)
    print(await pg.evaluate('document.body.scrollHeight'))
    await pg.screenshot(path='/tmp/covers_all.png',full_page=True)
    for el in await pg.query_selector_all('[data-cover]'):
      k=await el.get_attribute('data-cover'); await el.screenshot(path=f'/home/claude/covers/new_{k.lower()}.png')
    await br.close()
asyncio.run(main())

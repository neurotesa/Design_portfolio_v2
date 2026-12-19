import json,re,asyncio,sys
sys.path.insert(0,'/home/claude/deploy')
from expand import page
from playwright.async_api import async_playwright
BM=json.load(open('/home/claude/blobmap.json'))
t,h,b=page('/home/claude/canvas/project/MainBento.dc.html',{})
d='<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width">'+h+'</head><body>'+b+'</body></html>'
d=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'http://b.local/'+m.group(1),d)
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in (1440,390):
      pg=await br.new_page(viewport={'width':w,'height':900})
      async def rt(r):
        u=r.request.url
        if u.startswith('http://b.local/'): return await r.fulfill(path=BM['map'][u[15:47]])
        return await r.abort()
      await pg.route('**/*',rt); await pg.set_content(d); await pg.wait_for_timeout(1500)
      print(w,await pg.evaluate('document.body.scrollHeight'))
      await pg.screenshot(path=f'/tmp/bento_{w}.png',full_page=True)
    await br.close()
asyncio.run(main())

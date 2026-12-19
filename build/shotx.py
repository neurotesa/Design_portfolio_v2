import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':1440,'height':900})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://127.0.0.1:8765/explore.html'); await pg.wait_for_timeout(2500)
    await pg.screenshot(path='/tmp/x1.png')
    await pg.mouse.move(300,500); await pg.mouse.down()
    for i in range(20): await pg.mouse.move(300-i*20,500-i*12); await pg.wait_for_timeout(16)
    await pg.mouse.up(); await pg.wait_for_timeout(1800)
    await pg.mouse.move(700,600); await pg.wait_for_timeout(500)
    await pg.screenshot(path='/tmp/x2.png'); print(errs)
    await b.close()
asyncio.run(main())

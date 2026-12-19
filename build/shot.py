import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for name,w in [('index',1440),('index',390),('atria',1440),('bitlime',1440),('lenovo',390)]:
            pg=await b.new_page(viewport={'width':w,'height':900})
            errs=[];pg.on('console',lambda m: m.type=='error' and errs.append(m.text))
            await pg.goto(f'http://127.0.0.1:8765/{name}.html');await pg.wait_for_timeout(2500)
            h=await pg.evaluate('document.body.scrollHeight');sw=await pg.evaluate('document.documentElement.scrollWidth')
            await pg.screenshot(path=f'/tmp/d_{name}_{w}.png',full_page=True)
            print(name,w,h,'scrollW',sw,errs[:3])
        await b.close()
asyncio.run(main())

import asyncio, sys
from playwright.async_api import async_playwright

URL = "file:///workspace/work/brother-office/index.html"
OUT = "/workspace/downloads/"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        errs = []
        # desktop
        pg = await b.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
        pg.on("console", lambda m: errs.append(("console", m.type, m.text)) if m.type in ("error", "warning") else None)
        pg.on("pageerror", lambda e: errs.append(("pageerror", str(e))))
        await pg.goto(URL, wait_until="load")
        await pg.wait_for_timeout(700)
        await pg.screenshot(path=OUT + "brother-office-desktop.png", full_page=True)
        await pg.screenshot(path=OUT + "brother-office-desktop-fold.png", full_page=False)
        # expand first booth for detail check
        await pg.click('.booth[data-id="02"] .btoggle')
        await pg.wait_for_timeout(400)
        await pg.screenshot(path=OUT + "brother-office-desktop-booth-open.png", full_page=False)
        info = await pg.evaluate("""() => ({
            h: document.body.scrollHeight,
            sig: document.querySelectorAll('.sig').length,
            rows: document.querySelectorAll('.tl-row').length,
            booths: document.querySelectorAll('.booth').length,
            pins: document.querySelectorAll('.pin').length,
            rooms: document.querySelectorAll('.room').length,
            links: document.querySelectorAll('.link').length
        })""")
        print("desktop", info)

        # mobile
        m = await b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        m.on("pageerror", lambda e: errs.append(("pageerror-mobile", str(e))))
        await m.goto(URL, wait_until="load")
        await m.wait_for_timeout(700)
        await m.screenshot(path=OUT + "brother-office-mobile.png", full_page=True)
        await m.screenshot(path=OUT + "brother-office-mobile-fold.png", full_page=False)
        mi = await m.evaluate("() => ({h: document.body.scrollHeight, w: document.documentElement.scrollWidth, vw: window.innerWidth})")
        print("mobile", mi)
        print("errors", errs)
        await b.close()

asyncio.run(main())

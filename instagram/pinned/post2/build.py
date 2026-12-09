import asyncio
from playwright.async_api import async_playwright
FD="/root/.openclaw/workspace/agentic-living/instagram/pinned"
P=FD+"/post2"
html=f"""<style>
@font-face{{font-family:G;src:url('file://{FD}/EBGaramond-VF.ttf');font-weight:400 800}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#FAF8F4;color:#1C1A17;font-family:G;position:relative;overflow:hidden}}
.band{{position:absolute;left:0;top:240px;width:1080px;height:1440px}}
h1{{font-weight:600;font-size:136px;line-height:1.0;letter-spacing:-.02em}}
.o{{color:#D64E12}}
</style><div class=band>
<div style="position:absolute;left:0;top:0;width:1080px;height:600px;display:flex;justify-content:center;overflow:hidden"><img src="file://{P}/ring_tight.png" style="height:600px"></div>
<div style="position:absolute;left:80px;top:650px;right:40px"><h1>Everything<br>scales.<br>Attention<br>does not<span class=o>.</span></h1></div>
<img src="file://{FD}/cover-v2/logo.png" style="position:absolute;left:80px;bottom:50px;height:50px">
</div>"""
open(P+'/_cover.html','w').write(html)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://'+P+'/_cover.html');await pg.wait_for_timeout(600)
        await pg.screenshot(path=P+'/laws-cover-v3-1080x1920.png');await b.close()
asyncio.run(main())

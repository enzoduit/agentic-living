import asyncio
from playwright.async_api import async_playwright
FD="/root/.openclaw/workspace/agentic-living/instagram/pinned"
css=f"""@font-face{{font-family:G;src:url('file://{FD}/EBGaramond-VF.ttf');font-weight:400 800}}
@font-face{{font-family:M;src:url('file://{FD}/JetBrainsMono-Medium.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#FAF8F4;color:#1C1A17;font-family:G;position:relative;overflow:hidden}}
.band{{position:absolute;left:0;top:240px;width:1080px;height:1440px}}
h1{{font-weight:600;font-size:132px;line-height:1.0;letter-spacing:-.02em}}
.sub{{font-size:60px;font-weight:500;margin-top:34px;line-height:1.1}}
.o{{color:#D64E12}}
.logo{{position:absolute;left:80px;bottom:60px;font-size:38px;color:rgba(28,26,23,.6);display:flex;align-items:center;gap:14px}}
.mono{{font-family:M;font-size:30px;letter-spacing:.08em;color:rgba(28,26,23,.6)}}
"""
A=f"""<style>{css}</style><div class=band>
<div style="position:absolute;left:80px;top:70px;right:60px">
<div class=mono>AGENTIC LIVING</div>
<h1 style="margin-top:50px">What will AI do to<br>our lives,<br>our jobs,<br>our society?</h1>
<div class=sub>I am finding out by living it<span class=o>.</span></div></div>
</div>"""
B=f"""<style>{css}</style><div class=band>
<div style="position:absolute;left:0;top:0;width:1080px;height:540px;overflow:hidden"><img src="file:///root/.openclaw/workspace/agentic-living/instagram/pinned/cover-v2/hands.png" style="width:1080px;margin-top:-190px"></div>
<div style="position:absolute;left:70px;top:590px;right:30px">
<h1 style="font-size:124px">What will AI do to<br>our lives,<br>our jobs,<br>our society?</h1>
<div class=sub style="font-size:58px;margin-top:30px">I am finding out by living it<span class=o>.</span></div></div>
<img src="file:///root/.openclaw/workspace/agentic-living/instagram/pinned/cover-v2/logo.png" style="position:absolute;left:80px;bottom:50px;height:50px">
</div>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for n,h in (('B',B),):
            open(f'/root/.openclaw/workspace/agentic-living/instagram/pinned/cover-v2/_tmp_{n}.html','w').write(h)
            await pg.goto(f'file:///root/.openclaw/workspace/agentic-living/instagram/pinned/cover-v2/_tmp_{n}.html'); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'/root/.openclaw/workspace/agentic-living/instagram/pinned/cover-v2/_tmp_{n}.png')
        await b.close()
asyncio.run(main())

import os
from playwright.sync_api import sync_playwright
h="""<style>@font-face{font-family:G;src:url(EBGaramond-VF.ttf);font-weight:400 800}
*{margin:0}body{width:1080px;height:1920px;background:url(face.png);position:relative;font-family:G;color:#1C1A17}
.box{position:absolute;left:60px;right:60px;top:1260px;background:rgba(250,248,244,.95);border-radius:28px;padding:40px 48px;font-size:104px;line-height:1.05;font-weight:700}
.s{font-size:50px;font-weight:500;margin-top:22px;font-family:G}.o{color:#D64E12}</style>
<div class=box>3 laws to thrive when AI agents do the work<span class=o>.</span><div class=s>Day 281 of living with them.</div></div>"""
open('cov.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+os.getcwd()+'/cov.html'); pg.wait_for_timeout(500); pg.screenshot(path='/root/.openclaw/workspace/agentic-living/instagram/pinned/post3/laws-cover-v7-1080x1920.png'); b.close()

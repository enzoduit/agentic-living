import os
from playwright.sync_api import sync_playwright
h="""<style>@font-face{font-family:G;src:url(EBGaramond-VF.ttf);font-weight:400 800}
@font-face{font-family:M;src:url(/root/.fonts/JetBrainsMono-VF.ttf)}
*{margin:0}body{width:1080px;height:1920px;background:url(face.png);position:relative;font-family:G;color:#1C1A17}
.chip{position:absolute;left:60px;top:280px;background:#FAF8F4;border-radius:999px;padding:16px 34px;font-family:M,monospace;font-size:40px;font-weight:600;letter-spacing:2px}
.box{position:absolute;left:60px;right:60px;top:1250px;background:#FAF8F4;border-radius:28px;padding:20px 52px 38px}
.b{font-size:250px;line-height:1;font-weight:800;letter-spacing:-4px}
.s{font-size:68px;line-height:1.1;font-weight:600;margin-top:6px}.o{color:#D64E12}</style>
<div class=chip>DAY 281 WITH AI AGENTS</div>
<div class=box><div class=b>3 laws<span class=o>.</span></div><div class=s>to thrive when AI agents<br>do the work.</div></div>"""
open('cov2.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+os.getcwd()+'/cov2.html'); pg.wait_for_timeout(500); pg.screenshot(path='/root/.openclaw/workspace/agentic-living/instagram/pinned/post3/laws-cover-v8-1080x1920.png'); b.close()

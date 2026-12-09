import os
from playwright.sync_api import sync_playwright
chunks=[("I am <b>281 days</b>",0,3.4),("into living with <b>AI agents</b>",3.4,5.7),("doing my work,",5.7,7.6),("and these are the <b>three laws</b> it always comes back to<span class=o>.</span>",7.6,10.7)]
html="""<style>@font-face{font-family:G;src:url(EBGaramond-VF.ttf);font-weight:400 800}
*{margin:0}body{width:1080px;height:1920px;background:transparent;position:relative;font-family:G;color:#1C1A17}
.box{position:absolute;left:50px;right:50px;bottom:300px;background:rgba(250,248,244,.94);border-radius:28px;padding:44px 48px;font-size:92px;line-height:1.1;text-align:center}
b{font-weight:800}.o{color:#D64E12}</style><div class=box>%s</div>"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for i,(t,a,e) in enumerate(chunks):
        open('c.html','w').write(html%t); pg.goto('file://'+os.getcwd()+'/c.html'); pg.wait_for_timeout(400)
        pg.screenshot(path=f'cap{i}.png',omit_background=True)
    b.close()

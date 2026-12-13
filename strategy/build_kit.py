doc='''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{font-family:G;src:url(file:///root/.fonts/EBGaramond-VF.ttf)}
@font-face{font-family:M;src:url(file:///root/.fonts/JetBrainsMono-Medium.ttf)}
*{margin:0;box-sizing:border-box}body{width:1080px;background:#FAF8F4;color:#1C1A17;font-family:G;padding:60px 54px 50px}
h1{font-size:104px;line-height:.95;font-weight:700}.dot{color:#D64E12}
.s{font-size:36px;line-height:1.15;margin:18px 0 30px}
.t{font-family:M;font-size:20px;letter-spacing:.05em;color:#6b665d;border-top:3px solid #1C1A17;padding-top:12px;margin:26px 0 10px}
.st{display:flex;gap:20px;align-items:baseline;font-size:36px;line-height:1.15;margin:12px 0}
.st b{font-family:M;font-size:30px;font-weight:500;width:34px;flex:none}
.st i{display:block;font-style:normal;font-size:27px;color:#3a3732;margin-top:2px}
.ex{border:3px solid #1C1A17;border-radius:14px;padding:18px 24px;font-size:31px;line-height:1.25}
.ex b{font-family:M;font-size:19px;font-weight:500;color:#6b665d;letter-spacing:.05em;display:block;margin-bottom:6px}
.q{font-size:34px;line-height:1.25}
.sg{display:flex;gap:30px;margin-top:40px}.sg div{flex:1;border-top:3px solid #1C1A17;padding-top:8px;font-family:M;font-size:18px;color:#6b665d}
.m{font-family:M;font-size:17px;color:#6b665d;margin-top:30px}
</style></head><body>
<h1>The lock-away kit<span class=dot>.</span></h1>
<div class=s>2-3 days offline with one friend. Only OKRs. Ed has done it 30 times since Dec 2018.</div>
<div class=t>BEFORE</div>
<div class=q>One friend who challenges you. One place away from both desks. Phones off.</div>
<div class=t>THE FIVE STEPS · FROM ED'S FIRST PAGE, 2019</div>
<div class=st><b>1</b><div>Draft: talk it through with your friend<i>Say the goals out loud before you write them.</i></div></div>
<div class=st><b>2</b><div>Final OKRs: both of you write them<i>3 to 7 objectives, 3 to 7 key results each.</i></div></div>
<div class=st><b>3</b><div>One short intro per objective: your driver<i>Why does this matter to you? One line.</i></div></div>
<div class=st><b>4</b><div>Archive<i>Keep every quarter. In 3 years you can read your own path.</i></div></div>
<div class=st><b>5</b><div>Template<i>Keep the page format. Next quarter starts in 20 minutes.</i></div></div>
<div class=t>AN EXAMPLE FROM ED'S 2019 PAGE</div>
<div class=ex><b>OBJECTIVE · EARLY ADOPTER</b>Buy 1 piece of emerging tech. Build a neural network on test data. Take the MIT deep learning course and write an output statement.</div>
<div class=t>AFTER · EVERY 1 TO 2 WEEKS, 5 MINUTES</div>
<div class=q>What is done? What holds you back? Do we change anything?</div>
<div class=t>WRITE IT, SHARE IT, SIGN IT</div>
<div class=q>Your friend signs your page. You sign theirs.</div>
<div class=sg><div>YOUR SIGNATURE</div><div>WITNESS</div><div>DATE</div></div>
<div class=m>AGENTIC LIVING · YOUR AGENT CAN PREPARE THE PAGES AND THE ARCHIVE</div>
</body></html>'''
open('lockaway-kit.html','w').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1000}); pg.goto('file:///root/.openclaw/workspace/agentic-living/strategy/lockaway-kit.html'); pg.wait_for_timeout(800)
    pg.screenshot(path='lockaway-kit-2026-12-13.png',full_page=True); b.close()

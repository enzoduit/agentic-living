import html
L=[("2018/12","St. Gallen",""),("2019/04","Klosterneuburg",""),("2019/07","St. Gallen",""),("2019/10","Innsbruck",""),
("2020/01","Remote",""),("2020/04","Klosterneuburg","total lockdown"),("2020/08","Bregenz",""),("2020/10","Kufstein",""),("2020/12","Klosterneuburg",""),
("2021/04","Remote","hiking up a hut"),("2021/08","Soča",""),("2021/10","Zürich",""),("2021/12","Zell am See",""),
("2022/04","Rome",""),("2022/07","Berlin","beer next to a train station"),("2022/10","Zell am See",""),("2022/12","Klosterneuburg",""),
("2023/04","Barcelona","rooftop terrace"),("2023/07","St. Martin","beer with a view"),("2023/10","Zollikon",""),("2023/12","Klosterneuburg","radical candor"),
("2024/03","Santa Caterina","7 habits, sun"),("2024/06","Warsaw",""),("2024/10","Genoa","agents"),
("2025/01","Zell am See","10-year plan starts"),("2025/03","Zollikon",""),("2025/07","Zell am See","AI and agents"),
("2026/01","Zell am See",""),("2026/04","Remote",""),("2026/10","Zollikon","market validation")]
assert len(L)==30
yrs={}
for d,c,k in L: yrs.setdefault(d[:4],[]).append((d[5:],c,k))
mn={"06":"JUN","01":"JAN","03":"MAR","04":"APR","07":"JUL","08":"AUG","10":"OCT","12":"DEC"}
rows=''
for y,v in yrs.items():
    chips=''.join(f'<div class="ch{" hi" if k in("10-year plan starts",) else ""}"><b>{mn[m]}</b> {html.escape(c)}</div>' for m,c,k in v)
    rows+=f'<div class=r><div class=y>{y}</div><div class=cs>{chips}</div></div>'
doc=f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:G;src:url(file:///root/.fonts/EBGaramond-VF.ttf)}}
@font-face{{font-family:M;src:url(file:///root/.fonts/JetBrainsMono-Medium.ttf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;background:#FAF8F4;color:#1C1A17;font-family:G;padding:60px 54px}}
h1{{font-size:120px;line-height:.95;font-weight:700}}.dot{{color:#D64E12}}
.s{{font-size:38px;line-height:1.15;margin:22px 0 34px}}
.r{{display:flex;gap:22px;border-top:3px solid #1C1A17;padding:16px 0}}
.y{{font-family:M;font-size:34px;width:100px;flex:none;padding-top:6px}}
.cs{{display:flex;flex-wrap:wrap;gap:10px}}
.ch{{font-size:31px;border:2px solid #1C1A17;border-radius:12px;padding:6px 14px}}
.ch b{{font-family:M;font-size:19px;font-weight:500;color:#6b665d;margin-right:6px}}
.ch.hi{{background:#1C1A17;color:#FAF8F4}}.ch.hi b{{color:#FAF8F4}}
.f{{border-top:3px solid #1C1A17;margin-top:6px;padding-top:22px;font-size:32px;line-height:1.2}}
.m{{font-family:M;font-size:19px;color:#6b665d;margin-top:14px}}
</style></head><body>
<h1>30 lock-aways<span class=dot>.</span></h1>
<div class=s>Dec 2018 to Oct 2026. 2-3 days offline with a friend. Only OKRs. Signed at the end.</div>
{rows}
<div class=f>The 10-year plan started at a lock-away in Zell am See, Jan 2025.</div>
<div class=m>SOURCE: ED'S LOCATION LIST · AGENTICLIVING</div>
</body></html>'''
open('lock-away-map.html','w').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1000}); pg.goto('file:///root/.openclaw/workspace/agentic-living/strategy/lock-away-map.html'); pg.wait_for_timeout(800)
    pg.screenshot(path='lock-away-map-2026-12-13.png',full_page=True); b.close()

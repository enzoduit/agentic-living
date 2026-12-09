import asyncio, random, sys
sys.path.insert(0,'.')
from engine import CSS, loopjs, P
from playwright.async_api import async_playwright
random.seed(7)
INK='#1C1A17';HAIR='#B8C8D4';OR='#D64E12';GREY='#B8C8D4'
def frame(eb,lines,size,svg,extra=''):
    h=''.join(f"<div style='font-size:{size}px;line-height:{size*1.08}px;font-weight:500;letter-spacing:-.015em;white-space:nowrap'>{l}</div>" for l in lines)
    return f"""<html><meta charset=utf-8><style>{CSS}</style><body>
<div id=stage>
<div class=it style='top:518px'><span class=eb>{eb}</span></div>
<div class=it style='top:572px;height:2px;background:{HAIR}'></div>
<div class=it style='top:650px'>{h}</div>
<svg style='position:absolute;left:0;top:0' width=1080 height=1920 viewBox='0 0 1080 1920'>{svg}</svg>{extra}
</div>
<div class=foot><canvas class=fm width=64 height=56 style='width:64px;height:56px'></canvas><span class=wm>Agentic Living</span></div>
<script>{loopjs}</script><script>document.querySelectorAll('.fm').forEach(c=>ALLoop.draw(c,'mark','ink',0,{{still:true}}));
const m=document.getElementById('mk');if(m)ALLoop.draw(m,'mark','ink',.7,{{loop:0}});</script></body></html>"""
def mono(x,y,t,sz=26,col=INK,op=.7,anchor='start'): return f"<text x={x} y={y} font-family='M' font-size={sz} fill='{col}' opacity={op} text-anchor={anchor} letter-spacing='1.5'>{t}</text>"
def route(x0,x1,y0,y1,n=60,amp=14,seed=1):
    random.seed(seed);pts=[]
    for i in range(n+1):
        t=i/n; x=x0+(x1-x0)*t
        y=y0+(y1-y0)*t*t*(3-2*t)+ (random.uniform(-amp,amp) if 0<i<n else 0)*0.6
        pts.append((x,y))
    return pts
def poly(pts,col=INK,w=5,dash=''): return f"<polyline points='{' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)}' fill='none' stroke='{col}' stroke-width={w} stroke-linecap='round' stroke-linejoin='round' {('stroke-dasharray='+dash) if dash else ''}/>"

F=[]
# H1 the stop
r=route(96,640,1560,1240,n=70,seed=9,amp=16)
F.append(('1 the stop (Friction)',frame('ushuaia · -54.8019, -68.3030',['The weather stopped','my race at','kilometre 89.8.'],88,
  poly(r)+f"<circle cx={r[-1][0]} cy={r[-1][1]} r=16 fill='#FAF8F4' stroke='{INK}' stroke-width=4 />")))
# H2 the work keeps going
r=route(96,640,1400,1100,n=70,seed=9,amp=16)
F.append(('2 the work goes on (Attention)',frame('the work',['My agents kept','my work running.'],96,
  poly(r)+f"<circle cx={r[-1][0]} cy={r[-1][1]} r=16 fill='#FAF8F4' stroke='{INK}' stroke-width=4 />"+poly([(96,1560),(984,1560)],INK,5)+mono(96,1620,'the work',26,INK,.7))))
# H3 tagline: the line continues, orange dot
r=route(96,640,1500,1180,n=70,seed=9,amp=16)
r2=route(640,984,1180,1060,n=40,seed=3,amp=8)
F.append(('3 I decide (Direction)',frame('the experiment',['I run the world','on my feet and with','my agents.'],88,
  poly(r)+poly(r2)+f"<circle cx=984 cy={r2[-1][1]} r=16 fill='{OR}' />")))
# H4 weekly promise
svg=poly([(96,1400),(984,1400)],HAIR,2)
for k in range(12):
    x=96+k*80; svg+=f"<line x1={x} y1=1380 x2={x} y2=1420 stroke='{INK}' stroke-width=3 />"
svg+=f"<circle cx=96 cy=1400 r=14 fill='{OR}' />"+mono(96,1470,'mon 7 dec',24,INK,.7)
F.append(('4 the promise',frame('every week',['One thing a week:','what worked,','what broke.'],96,svg+mono(96,1560,'ed.runs.the.world',34,INK,.9))))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
        for i,(cap,html) in enumerate(F):
            open(f'hook_c{i+1}.html','w').write(html);await pg.goto(f'file://{P}/v2/hook_c{i+1}.html');await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'hook_c{i+1}.png')
        await b.close()
asyncio.run(main())

from PIL import Image,ImageDraw,ImageFont
W,Hh=340,604;pad=20;cap=40
board=Image.new('RGB',(2*W+3*pad,2*(Hh+cap)+pad*2),'#FAF8F4')
f=ImageFont.truetype('../JetBrainsMono-Medium.ttf',18);d=ImageDraw.Draw(board)
for i,(c,_) in enumerate(F):
    im=Image.open(f'hook_c{i+1}.png').convert('RGB').resize((W,Hh),Image.LANCZOS)
    x=pad+(i%2)*(W+pad);y=pad+(i//2)*(Hh+cap)
    board.paste(im,(x,y));d.rectangle([x,y,x+W,y+Hh],outline='#B8C8D4');d.text((x,y+Hh+8),c,font=f,fill='#1C1A17')
board.save('hook_board.png');print(board.size)

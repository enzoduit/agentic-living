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
# 1 hook question: route stops, open end, dashed continuation
r=route(96,600,1500,1270,seed=2,amp=10)
F.append(('1 hook · the question',frame('the question',['What will AI do to','our lives, our jobs,','our society?'],80,
  poly(r)+f"<circle cx={r[-1][0]} cy={r[-1][1]} r=16 fill='#FAF8F4' stroke='{INK}' stroke-width=4 />"+poly([(r[-1][0]+24,r[-1][1]-6),(984,1180)],GREY,4,'4 14')+mono(984,1150,'?',44,GREY,1,'end'))))
# 2 hook answer: solid route to the end, orange dot
r2=route(96,984,1500,1180,n=120,seed=2,amp=12)
F.append(('2 hook · the answer',frame('the answer',['I am finding out','by living it.'],112,
  poly(r2)+f"<circle cx=984 cy={r2[-1][1]} r=16 fill='{OR}' />"+mono(984,r2[-1][1]+60,'today',26,INK,.7,'end'))))
# 3 attention: two bars
def bar(y,segs,label,chosen=False):
    s=f"<rect x=96 y={y} width=888 height=64 fill='none' stroke='{HAIR}' stroke-width=2 />"+mono(96,y-18,label)
    for a,b in segs: s+=f"<rect x={96+a} y={y} width={b-a} height=64 fill='{INK}' />"
    return s
random.seed(5);segs=[];x=0
while x<880:
    w=random.randint(8,38);segs.append((x,min(888,x+w)));x+=w+random.randint(3,8)
svg=bar(1180,segs,'now: everything asks')+bar(1380,[(0,300)],'with agents: one thing, chosen')+f"<circle cx=420 cy=1412 r=14 fill='{OR}' />"
F.append(('3 law · attention',frame('attention · mind',['Human attention','is the only limited','resource.'],96,svg)))
# 4 friction: elevation profile
random.seed(11);pts=[];n=90
for i in range(n+1):
    t=i/n;x=96+888*t;y=1560-330*(t**1.6)+(random.uniform(-16,16) if 0<i<n else 0)
    pts.append((x,y))
svg=f"<line x1=96 y1=1580 x2=984 y2=1580 stroke='{HAIR}' stroke-width=2 />"+poly(pts)+f"<circle cx=984 cy={pts[-1][1]} r=16 fill='{OR}' />"+mono(984,pts[-1][1]-40,'UTMB 800',28,INK,.8,'end')
F.append(('4 law · friction',frame('friction · body',['Friction I choose','is how I stay able.'],96,svg)))
# 5 direction: scattered grey lines, one chosen
svg=''
random.seed(3)
for k in range(8):
    ang=random.uniform(-0.5,0.5);L=random.uniform(250,420);y0=1420+random.uniform(-70,70)
    svg+=poly([(96,y0),(96+L,y0+L*ang)],GREY,3)
svg+=poly([(96,1420),(960,1420)],INK,6)+f"<circle cx=984 cy=1420 r=16 fill='{OR}' />"
F.append(('5 law · direction',frame('direction · purpose',['Direction is the','reason friction','has meaning.'],96,svg)))
# 6 zell loop
import math
cx,cy,R=540,1400,170
svg=f"<circle cx={cx} cy={cy} r={R} fill='none' stroke='{INK}' stroke-width=4 stroke-dasharray='{2*math.pi*R*0.92} {2*math.pi*R}' transform='rotate(-90 {cx} {cy})' />"
for a,l in [(-90,'reason'),(30,'act'),(150,'look')]:
    x=cx+R*math.cos(math.radians(a));y=cy+R*math.sin(math.radians(a))
    svg+=f"<circle cx={x:.1f} cy={y:.1f} r=11 fill='{INK}' />"
    tx=x+ (0 if a==-90 else (30 if a==30 else -30)); ty=y+(-30 if a==-90 else 46)
    svg+=mono(tx,ty,l,28,INK,.85,'middle' if a==-90 else ('start' if a==30 else 'end'))
svg+=mono(cx,cy+10,'again',28,INK,.6,'middle')
F.append(('6 zell · the loop',frame('the loop',['It described an AI','that reasons, acts,','looks, and reasons','again. In a loop.'],72,svg)))
# 7 closing: route flows into the mark
r7=route(96,430,1500,1420,n=50,seed=4,amp=8)
svg=poly(r7)
extra="<canvas id=mk width=420 height=360 style='position:absolute;left:430px;top:1260px;width:420px;height:360px'></canvas>"
F.append(('7 closing · the mark',frame('the experiment',['I run the world','on my feet and with','my agents.'],96,svg,extra)))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
        for i,(cap,html) in enumerate(F):
            open(f'concept_{i+1}.html','w').write(html);await pg.goto(f'file://{P}/v2/concept_{i+1}.html');await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'concept_{i+1}.png')
        await b.close()
asyncio.run(main())
from PIL import Image,ImageDraw,ImageFont
W,Hh=340,604;pad=20;cap=40
board=Image.new('RGB',(3*W+4*pad,3*(Hh+cap)+pad*2),'#FAF8F4')
f=ImageFont.truetype('../JetBrainsMono-Medium.ttf',18);d=ImageDraw.Draw(board)
for i,(c,_) in enumerate(F):
    im=Image.open(f'concept_{i+1}.png').convert('RGB').resize((W,Hh),Image.LANCZOS)
    x=pad+(i%3)*(W+pad);y=pad+(i//3)*(Hh+cap)
    board.paste(im,(x,y));d.rectangle([x,y,x+W,y+Hh],outline='#B8C8D4');d.text((x,y+Hh+8),c,font=f,fill='#1C1A17')
x=pad+2*(W+pad);y=pad+2*(Hh+cap)
d.text((x,y+10),"one system:",font=f,fill='#1C1A17')
for k,t in enumerate(["one line, the Route","grey = what is","ink = what I chose","orange dot = decided","no icons, no photos","same grid, same type"]): d.text((x,y+44+k*30),t,font=f,fill='#1C1A17')
board.save('concept_board.png');print(board.size)

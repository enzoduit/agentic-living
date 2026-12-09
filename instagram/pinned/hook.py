"""
hook.py – Instagram pinned video 1: hook.mp4
~12 s, 1080×1920, 30 fps, silent
3 scenes: question → answer → tagline + handle
Cover: hook-cover.png (1080×1440)
"""
import asyncio, os, subprocess, shutil, re
from playwright.async_api import async_playwright

OUTDIR = '/root/.openclaw/workspace/agentic-living/instagram/pinned'
loopjs = open(os.path.join(OUTDIR, 'loop.js')).read()

CSS = """
@font-face{font-family:G;src:url(EBGaramond-VF.ttf);font-weight:400 800}
@font-face{font-family:M;src:url(JetBrainsMono-Medium.ttf)}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#FAF8F4;color:#1C1A17;font-family:G,serif;position:relative;overflow:hidden}
.pad{position:absolute;left:96px;right:96px;top:230px;bottom:260px;display:flex;flex-direction:column}
.eb{font-family:M;font-size:26px;letter-spacing:.06em;text-transform:lowercase;color:#1C1A17;opacity:.7}
.h{font-size:92px;line-height:1.08;font-weight:500;letter-spacing:-.015em}
.m{font-family:M;font-size:36px;letter-spacing:.04em}
.o{color:#D64E12}
.hair{height:2px;background:#B8C8D4;margin:50px 0}
.sp{flex:1}
.s{position:absolute;inset:0;opacity:0}
.a{opacity:0}
.foot{position:absolute;left:96px;right:96px;bottom:110px;display:flex;align-items:center;gap:14px}
.wm{font-family:G;font-weight:500;font-size:34px;color:#1C1A17;opacity:.6}
"""

def a(d, tag, cls, txt, extra=''):
    return f"<{tag} class='a {cls}' data-d='{d}' {extra}>{txt}</{tag}>"

def foot():
    return "<div class=foot><canvas class=fm width=64 height=56 style='width:64px;height:56px'></canvas><span class=wm>Agentic Living</span></div>"

S = [
    # Scene 0 – the question (4.0 s)
    f"""<div class=pad><div class=sp></div>
{a(0.1,'div','h','What will AI do to our lives, our jobs, our society?','style="font-size:76px"')}
<div class=sp></div></div>{foot()}""",

    # Scene 1 – the answer (3.5 s)
    f"""<div class=pad><div class=sp></div>
{a(0.1,'div','h','I am finding out by living it.')}
<div class=sp></div></div>{foot()}""",

    # Scene 2 – tagline + handle stamp (4.4 s)
    f"""<div class=pad><div class=sp></div>
{a(0.1,'div','h','I run the world on my feet and with my agents.','style="font-size:84px"')}
<div class='a hair' data-d='1.1'></div>
{a(1.5,'div','m sys','ed.runs.the.world')}
<div class=sp></div></div>{foot()}""",
]

HOLDS = [3.0, 2.5, 2.0]
durs = []
for h, H in zip(S, HOLDS):
    md = max(float(x) for x in re.findall(r"data-d='([\d.]+)'", h))
    durs.append(round(md + 0.9 + H, 2))

starts = []
t = 0.0
for d in durs:
    starts.append(round(t, 2))
    t += d
TOTAL = round(t, 2)

SETJS = f"""
const ST={starts}, DU={durs};
const ease2=x=>{{x=Math.min(1,Math.max(0,x));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}};
document.querySelectorAll('.fm').forEach(c=>ALLoop.draw(c,'mark','ink',0,{{still:true}}));
function setT(t){{
  DU.forEach((d,i)=>{{
    const s=document.getElementById('s'+i),l=t-ST[i];
    const vis=l>=-0.01&&l<d;
    s.style.opacity=!vis?0:(l>d-0.4?(d-l)/0.4:1);
    if(!vis)return;
    s.querySelectorAll('.a').forEach(e=>{{
      const dd=parseFloat(e.dataset.d);
      if(e.classList.contains('sys')){{e.style.opacity=l>=dd?1:0}}
      else{{
        const k=ease2((l-dd)/0.9);
        e.style.opacity=k>0?1:0;
        e.style.clipPath=k>=1?'none':'inset(-30% '+((1-k)*100)+'% -40% -3%)';
      }}
    }});
  }});
}}
"""

html = f"<html><style>{CSS}</style><body>" + \
       "".join(f"<div class=s id=s{i}>{h}</div>" for i, h in enumerate(S)) + \
       f"<script>{loopjs}</script><script>{SETJS}</script></body></html>"

html_path = os.path.join(OUTDIR, 'hook_anim.html')
open(html_path, 'w').write(html)
FPS = 30

async def main():
    frdir = os.path.join(OUTDIR, 'fr_hook')
    shutil.rmtree(frdir, ignore_errors=True)
    os.makedirs(frdir)
    async with async_playwright() as p:
        b = await p.chromium.launch()

        # Cover at 3:4 (1080×1440) – scene 2 fully revealed
        cp = await b.new_page(viewport={'width': 1080, 'height': 1440})
        await cp.goto('file://' + html_path)
        await cp.wait_for_timeout(600)
        await cp.evaluate(f'setT({starts[2] + 2.0})')
        await cp.screenshot(path=os.path.join(OUTDIR, 'hook-cover.png'))
        await cp.close()

        # Optional spot-check
        if os.environ.get('SHOTS'):
            sp = await b.new_page(viewport={'width': 1080, 'height': 1920})
            await sp.goto('file://' + html_path)
            await sp.wait_for_timeout(600)
            for tt in [float(x) for x in os.environ['SHOTS'].split(',')]:
                await sp.evaluate(f'setT({tt})')
                await sp.screenshot(path=os.path.join(OUTDIR, f'hook_chk_{tt}.jpg'),
                                   type='jpeg', quality=85)
            await sp.close()
            await b.close()
            return

        # Main render
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + html_path)
        await pg.wait_for_timeout(600)
        for i in range(int(TOTAL * FPS) + 1):
            await pg.evaluate(f'setT({i / FPS})')
            await pg.screenshot(path=os.path.join(frdir, f'{i:04d}.jpg'),
                               type='jpeg', quality=93)
        await b.close()

    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error',
                   '-framerate', str(FPS),
                   '-i', os.path.join(frdir, '%04d.jpg'),
                   '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18',
                   '-movflags', '+faststart',
                   os.path.join(OUTDIR, 'hook.mp4')], check=True)
    shutil.rmtree(frdir)
    print(f'hook.mp4 done  {TOTAL:.2f}s')

asyncio.run(main())

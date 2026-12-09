"""
zell.py – Instagram pinned video 2: zell-am-see.mp4
~35 s, 1080×1920, 30 fps, silent
6 scenes: stamp/setting → reMarkable+loop → heartrate → photo+cold → realization → tagline+mark
Cover: zell-cover.png (1080×1440)
"""
import asyncio, os, subprocess, shutil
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
.p{font-size:46px;line-height:1.35}
.m{font-family:M;font-size:30px}
.o{color:#D64E12}
.hair{height:2px;background:#B8C8D4;margin:36px 0}
.sp{flex:1}
.c{opacity:0}
.s{position:absolute;inset:0;opacity:0}
.a{opacity:0}
.foot{position:absolute;left:96px;right:96px;bottom:110px;display:flex;align-items:center;gap:14px}
.wm{font-family:G;font-weight:500;font-size:34px;color:#1C1A17;opacity:.6}
.photo-slot{width:100%;height:380px;border:2px solid #B8C8D4;display:flex;flex-direction:column;align-items:center;justify-content:center;margin:30px 0}
.photo-label{font-family:M;font-size:22px;color:#B8C8D4;letter-spacing:.06em}
.photo-sub{font-family:M;font-size:16px;color:#B8C8D4;margin-top:8px;opacity:.6}
"""

def a(d, tag, cls, txt, extra=''):
    return f"<{tag} class='a {cls}' data-d='{d}' {extra}>{txt}</{tag}>"

def foot():
    return "<div class=foot><canvas class=fm width=64 height=56 style='width:64px;height:56px'></canvas><span class=wm>Agentic Living</span></div>"

def chars(s):
    return "".join(f"<span class='c'>{c if c != ' ' else '&nbsp;'}</span>" for c in s)

loop_text = "reason  →  act  →  look  →  reason again  ↺"

S = [
    # Scene 0: Setting stamp + date + first line (5.0 s)
    f"""<div class=pad>
{a(0.0,'div','eb sys','january 2025 · zell am see')}
<div class=sp></div>
<div class='a hair' data-d='0.4'></div>
{a(0.9,'div','h','A freezing night in Zell am See.')}
<div class=sp></div></div>{foot()}""",

    # Scene 1: reMarkable + AI loop typewriter (8.8 s)
    f"""<div class=pad>
{a(0.1,'div','p','I was reading a research paper on my reMarkable.')}
<div class='a hair' data-d='1.5'></div>
{a(2.0,'div','p','It described an AI that reasons, acts, looks at the result, and reasons again. In a loop.')}
<div class='a sys' data-d='3.6' style='font-family:M;font-size:34px;line-height:1;margin-top:48px;color:#1C1A17'>
  <span class=tw data-d='3.6' data-cps='10'>{chars(loop_text)}</span>
</div>
<div class=sp></div></div>{foot()}""",

    # Scene 2: Heart rate trace – pulse SVG (5.9 s)
    f"""<div class=pad>
{a(0.1,'div','h','My heart rate shot up, like before a race.')}
<div class='a hair' data-d='1.5'></div>
<div class='a sys' data-d='1.9' style='margin-top:20px'>
  <svg id=pulse width=888 height=140 viewBox='0 0 888 140' style='width:888px;height:140px;display:block'>
    <line x1='0' y1='100' x2='888' y2='100' stroke='#B8C8D4' stroke-width='2'/>
    <polyline id=pl
      points='0,100 80,100 130,100 160,88 190,30 210,120 230,88 300,80 380,72 460,65 560,60 660,58 788,56'
      stroke='#1C1A17' stroke-width='3' fill='none'
      stroke-dasharray='1200' stroke-dashoffset='1200'/>
    <circle id=hrdot cx='788' cy='56' r='7' fill='#D64E12' opacity='0'/>
  </svg>
</div>
<div class=sp></div></div>{foot()}""",

    # Scene 3: Photo slot (PHOTO=None) + cold (4.7 s)
    f"""<div class=pad>
<div class=sp></div>
<div class='a hair' data-d='0.3'></div>
{a(0.8,'div','h','I went outside into the cold.','style="font-size:84px"')}
<div class=sp></div></div>{foot()}""",

    # Scene 4: Realization (4.5 s)
    f"""<div class=pad><div class=sp></div>
{a(0.1,'div','h','I could not think of one kind of work this would not change.','style="font-size:80px"')}
<div class=sp></div></div>{foot()}""",

    # Scene 5: Tagline + animated mark (5.9 s)
    f"""<div class=pad><div class=sp></div>
{a(0.1,'div','h','I run the world on my feet and with my agents, and I share what I find.','style="font-size:76px"')}
<div class='a hair' data-d='1.4'></div>
<canvas id=mrk width=140 height=120 style='width:140px;height:120px;margin-top:20px;opacity:0' data-d='1.6'></canvas>
<div class=sp></div></div>{foot()}""",
]

# Durations: hardcoded to match scene rhythm
# Scene 1 typewriter: 44 chars at cps=10 → ~4.4 s, starts at d=3.6 → ends at ~8.0, hold 0.8 → dur=8.8
DURS = [5.0, 8.8, 5.9, 4.7, 4.5, 5.9]

starts = []
t = 0.0
for d in DURS:
    starts.append(round(t, 2))
    t += d
TOTAL = round(t, 2)

SETJS = f"""
const ST={starts}, DU={DURS};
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

    // Typewriter
    s.querySelectorAll('.tw').forEach(e=>{{
      const n=Math.floor(Math.max(0,l-parseFloat(e.dataset.d))*parseFloat(e.dataset.cps));
      e.querySelectorAll('.c').forEach((c,j)=>{{c.style.opacity=j<n?1:0}});
    }});

    // Scene 2: pulse trace + dot
    if(i===2){{
      const pl=s.querySelector('#pl');
      if(pl){{
        const prog=Math.min(1,Math.max(0,(l-1.9)/2.5));
        pl.style.strokeDashoffset=1200*(1-prog);
      }}
      const dot=s.querySelector('#hrdot');
      if(dot){{dot.style.opacity=l>4.1?1:0}}
    }}

    // Scene 5: animated mark canvas
    if(i===5){{
      const cv=s.querySelector('#mrk');
      if(cv&&l>=1.6){{
        cv.style.opacity=1;
        ALLoop.draw(cv,'mark','ink',Math.min(.75,Math.max(0,(l-1.6)/4.0)),{{loop:0}});
      }}
    }}
  }});
}}
"""

html = f"<html><style>{CSS}</style><body>" + \
       "".join(f"<div class=s id=s{i}>{h}</div>" for i, h in enumerate(S)) + \
       f"<script>{loopjs}</script><script>{SETJS}</script></body></html>"

html_path = os.path.join(OUTDIR, 'zell_anim.html')
open(html_path, 'w').write(html)
FPS = 30

async def main():
    frdir = os.path.join(OUTDIR, 'fr_zell')
    shutil.rmtree(frdir, ignore_errors=True)
    os.makedirs(frdir)
    async with async_playwright() as p:
        b = await p.chromium.launch()

        # Cover (1080×1440) – scene 0 fully set
        cp = await b.new_page(viewport={'width': 1080, 'height': 1440})
        await cp.goto('file://' + html_path)
        await cp.wait_for_timeout(600)
        await cp.evaluate(f'setT({starts[0] + 2.5})')
        await cp.screenshot(path=os.path.join(OUTDIR, 'zell-cover.png'))
        await cp.close()

        if os.environ.get('SHOTS'):
            sp = await b.new_page(viewport={'width': 1080, 'height': 1920})
            await sp.goto('file://' + html_path)
            await sp.wait_for_timeout(600)
            for tt in [float(x) for x in os.environ['SHOTS'].split(',')]:
                await sp.evaluate(f'setT({tt})')
                await sp.screenshot(path=os.path.join(OUTDIR, f'zell_chk_{tt}.jpg'),
                                   type='jpeg', quality=85)
            await sp.close()
            await b.close()
            return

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
                   os.path.join(OUTDIR, 'zell-am-see.mp4')], check=True)
    shutil.rmtree(frdir)
    print(f'zell-am-see.mp4 done  {TOTAL:.2f}s')

asyncio.run(main())

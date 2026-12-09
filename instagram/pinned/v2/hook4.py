import asyncio, sys, subprocess, os, shutil
sys.path.insert(0,'/root/.openclaw/workspace/agentic-living/instagram/pinned/v2')
import engine
engine.CSS=engine.CSS.replace('bottom:110px','bottom:345px')
from engine import *
FILM=P+'/v2/reuse/web/hands-9x16.mp4'
WY,WH=80,1120
CUT=0
FILMLEN=10.0
CAP=1250
S=56; LH=66
t=T()
# captions (text only; layer rendered transparent)
t.text(['We worked with our hands.'],CAP,S,0.25,t1=5.45,lh=1.19,stagger=.4)
t.text(['Then with machines.'],CAP+LH,S,2.35,t1=5.45+.1,lh=1.19,stagger=.4)
t.text(['Then with keyboards.'],CAP+2*LH,S,3.35,t1=5.45+.2,lh=1.19,stagger=.4)
t.text(['Now work no longer needs','us to be there<span class=o>.</span>'],CAP+LH,S,5.9,t1=8.6,lh=1.19,stagger=.45)
t.text(['What will AI do to our lives,','our jobs, our society?'],CAP,S,9.0,t1=13.0,lh=1.19,stagger=.5)
t.text(['I am finding out by living it<span class=o>.</span>'],CAP+2*LH+30,S,11.0,t1=13.0,lh=1.19)
g=t.text(['I run the world on my feet','and with my agents.'],CAP,S+4,13.5,lh=1.19,stagger=.5)
t.sys('ed.runs.the.world <span class=o>●</span>',CAP+2*(S+4)*1.19+40,40,g+.4)
TOTAL=round(g+.4+3.0,2); print('total',TOTAL)

async def caps(spec,total,fr):
    path=build(spec,'hook4c')
    html=open(path).read().replace('</style>',"html,body{background:transparent!important}.foot{display:none!important}body.dk .ln,body.dk .m{color:#FAF8F4}body.lt .ln,body.lt .m{color:#1C1A17}.o{color:#D64E12!important}</style>")
    open(path,'w').write(html)
    shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':W,'height':H}); await pg.goto('file://'+path); await pg.wait_for_timeout(700)
        bad=await pg.evaluate('fit()')
        if bad: print('OVERFLOW',bad)
        n=int(total*FPS)+1;prev=None;prevf=None;u=0
        for i in range(n):
            tt=i/FPS; cls='lt' if (tt>=CUT) else 'dk'
            sig=await pg.evaluate(f"document.body.className='{cls}';setT({tt})")+cls
            f=f'{fr}/{i:05d}.png'
            if sig==prev: os.link(prevf,f)
            else: await pg.screenshot(path=f,omit_background=True); prev=sig;prevf=f;u+=1
        await b.close(); print('caption frames',n,'unique',u)

if __name__=='__main__':
    # base: paper + top hairline + footer
    bt=T(); bt.hair(1214,0.2,dur=1.2)
    asyncio.run(render(bt.items,'hook4b',TOTAL,1,P+'/v2/hook4_base.mp4',P+'/v2/hook4_base_cover.png'))
    asyncio.run(caps(t.items,TOTAL,P+'/v2/fr_hook4c'))
    out=P+'/v2/hook4.mp4'; pad=TOTAL-FILMLEN+0.5
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',P+'/v2/hook4_base.mp4','-i',FILM,'-framerate','30','-i',P+'/v2/fr_hook4c/%05d.png','-filter_complex',
      f'[1:v]scale=1080:1920:flags=lanczos,crop=1080:{WH}:0:400,tpad=stop_mode=clone:stop_duration={pad}[f];[0:v][f]overlay=0:{WY}[a];[a][2:v]overlay=0:0:shortest=1[v];[1:a]apad[au]',
      '-map','[v]','-map','[au]','-t',str(TOTAL),'-c:v','libx264','-preset','slow','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
    print('ok',out)

import asyncio, sys, subprocess
sys.path.insert(0,'/root/.openclaw/workspace/agentic-living/instagram/pinned/v2')
from engine import *
FILM=P+'/v2/reuse/web/hands-16x9.mp4'
WY=640; WH=608          # film window top / height
t=T()
OFF=200
EB,HR=318+OFF,372+OFF
t.hair(HR,0.2,dur=1.2)
TOP=WY+WH+70            # text top under the film
# question + answer
t.sys('the question',EB,28,5.2,9.0,cls='eb')
q_end=t.text(['What will AI do to our lives,','our jobs, our society?'],TOP,66,5.3,t1=12.6,lh=1.12,stagger=.5)
t.sys('the answer',EB,28,9.0,12.6+.45,cls='eb')
a_end=t.text(['I am finding out by living it<span class=o>.</span>'],TOP+2*74+36,66,9.1,t1=12.6,lh=1.12)
# tagline
t.sys('the experiment',EB,28,12.6+.45,None,cls='eb')
g_end=t.text(['I run the world on my feet','and with my agents.'],TOP,70,13.05,t1=None,lh=1.12,stagger=.5)
t.sys('ed.runs.the.world <span class=o>●</span>',TOP+2*78+40,40,g_end+.4)
TOTAL=round(g_end+.4+3.0,2)
print('total',TOTAL)
if __name__=='__main__':
    shots=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
    base=P+'/v2/hook3_base.mp4'
    asyncio.run(render(t.items,'hook3',TOTAL,9.0,base,P+'/v2/hook3-cover_base.png',shots=shots))
    if not shots:
        out=P+'/v2/hook3.mp4'
        pad=TOTAL-10.0+0.5
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',base,'-i',FILM,'-filter_complex',
          f'[1:v]scale=1080:{WH}:flags=lanczos,tpad=stop_mode=clone:stop_duration={pad}[f];[0:v][f]overlay=0:{WY}:shortest=1[v];[1:a]apad[a]',
          '-map','[v]','-map','[a]','-t',str(TOTAL),'-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
        print('ok',out)

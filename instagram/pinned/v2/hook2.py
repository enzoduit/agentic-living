import asyncio, sys
sys.path.insert(0,'/root/.openclaw/workspace/agentic-living/instagram/pinned/v2')
from engine import *
t=T()
OFF=200
EB,HR=318+OFF,372+OFF
t.hair(HR,0.2,dur=1.2)
# beat 1: question stays on screen while the answer arrives below
t.sys('the question',EB,28,0.2,3.4,cls='eb')
q_end=t.text(['What will AI do to','our lives, our jobs,','our society?'],450+OFF,80,0.4,t1=7.3)
t.sys('the answer',EB,28,3.4,7.3+.45,cls='eb')
a_end=t.text(['I am finding out','by living it<span class=o>.</span>'],840+OFF,112,3.5,t1=7.3,lh=1.08)
# beat 2: tagline
t.sys('the experiment',EB,28,7.3+.45,None,cls='eb')
g_end=t.text(['I run the world','on my feet and','with my agents.'],450+OFF,96,7.75,t1=None,lh=1.08)
t.sys('ed.runs.the.world <span class=o>●</span>',900+OFF,44,g_end+.5)
TOTAL=round(g_end+.5+3.2,2)
print('total',TOTAL)
if __name__=='__main__':
    shots=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
    asyncio.run(render(t.items,'hook',TOTAL,g_end+1.5,P+'/hook.mp4',P+'/hook-cover.png',shots=shots))

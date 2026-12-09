import asyncio, sys
sys.path.insert(0,'/root/.openclaw/workspace/agentic-living/instagram/pinned/v2')
from engine import *
OFF=200
EB,HR=318+OFF,372+OFF
TOP=450+OFF
t=T()
t.hair(HR,0.2,dur=1.2)
cur=0.25
def beat(eb,lines,size,hold,extra=None,lh=1.1,final=False):
    """extra(t_end_reveal, t1) adds more items; returns t1"""
    global cur
    t0=cur
    r_end=t0+(len(lines)-1)*.34+.8
    ex_end=extra(r_end,None,dry=True) if extra else r_end
    t1=None if final else ex_end+hold
    t.sys(eb,EB,28,t0,None if final else t1+.45,cls='eb')
    t.text(lines,TOP,size,t0,t1=t1,lh=lh,stagger=.34)
    if extra: extra(r_end,t1)
    if not final: cur=t1+.45
    return t1
beat('january 2025 · zell am see',['A freezing night','in Zell am See.'],104,1.5)
beat('the paper',['I was reading a','research paper on','my reMarkable.'],84,1.3)
def loop_extra(r,t1,dry=False):
    ty=TOP+5*64*1.15+60
    if dry: return r+.4+len('reason → act → look → reason again ↺')/16
    t.type('reason → act → look → reason again ↺',ty,32,r+.4,16,t1=t1)
beat('the loop',['It described an AI','that reasons, acts,','looks at the result,','and reasons again.','In a loop.'],64,1.5,extra=loop_extra,lh=1.15)
def pulse_extra(r,t1,dry=False):
    if dry: return r+.4+2.0
    t.pulse(TOP+2*88*1.1+80,r+.4,t1=t1,dur=2.0)
beat('the body',['My heart rate shot up,','like before a race.'],88,1.4,extra=pulse_extra)
beat('the cold',['I went outside','into the cold.'],104,1.5)
beat('the thought',['I could not think of','one kind of work','this would not change.'],88,1.8)
beat('since march',['So since March I am','living the answer,','as an experiment.'],88,1.6)
f0=cur
n=4
r_end=f0+(n-1)*.38+.8
t.sys('the experiment',EB,28,f0,None,cls='eb')
t.text(['I run the world','on my feet and with','my agents, and','I share what I find<span class=o>.</span>'],TOP,84,f0,lh=1.1)
t.mark(TOP+4*84*1.1+70,r_end+.3,sec=5.6,umax=.72)
mark_end=r_end+.3+5.6*.72
TOTAL=round(mark_end+2.4,2)
print('total',TOTAL,'final beat at',f0)
if __name__=='__main__':
    shots=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
    asyncio.run(render(t.items,'zell',TOTAL,mark_end+.3,P+'/zell-am-see.mp4',P+'/zell-cover.png',shots=shots))

import asyncio, sys
sys.path.insert(0,'/root/.openclaw/workspace/agentic-living/instagram/pinned/v2')
from engine import *
FOUNDERS=False   # one flag: True shows '100 founders' + '13 so far' (UNCONFIRMED by Ed)
OFF=200
EB,HR=318+OFF,372+OFF
t=T()
t.hair(HR,0.2,dur=1.2)
laws=[
 ('attention · mind',['Human attention','is the only limited','resource.'],[('leverage on my attention',''),('not measured yet','dim')]),
 ('friction · body',['Friction I choose','is how I stay able.'],[('UTMB score toward 800 <span class=o>●</span>','')]),
 ('direction · purpose',['Direction is the','reason friction','has meaning.'],
    [('nonprofit impact',''),('100 founders <span class=o>●</span>',''),('13 so far','dim')] if FOUNDERS else [('nonprofit impact',''),('Trillion Initiative metrics <span class=o>●</span>','')]),
]
cur=0.25
SZ=96; TOP=450+OFF
for eb,lines,proof in laws:
    t0=cur
    # estimate: reveal end, hair2, proof
    n=len(lines)
    h_end=t0+(n-1)*.38+.8
    hair_top=TOP+n*SZ*1.08+40
    hair_t=h_end+.15
    p_top=hair_top+54
    p_t=hair_t+.95
    last=p_t+0.5*(len(proof)-1)
    hold=2.6
    t1=last+hold
    t.sys(eb,EB,28,t0,t1+.45,cls='eb')
    t.text(lines,TOP,SZ,t0,t1=t1,lh=1.08)
    t.hair(hair_top,hair_t,t1=t1,dur=.8)
    for i,(txt,kind) in enumerate(proof):
        t.sys(txt,p_top+i*(48 if not kind else 44),36 if not kind else 28,p_t+i*.5,t1+.5,op=(.5 if kind else None))
    cur=t1+.45
# finale: three words
f0=cur
t.sys('three laws',EB,28,f0,None,cls='eb')
e1=t.text(['Attention'],TOP,150,f0+.05,lh=1.05)
e2=t.text(['Friction'],TOP+158,150,f0+.7,lh=1.05)
e3=t.text(['Direction<span class=o>.</span>'],TOP+316,150,f0+1.35,lh=1.05)
t.sys('ed.runs.the.world',TOP+560,44,e3+.6)
TOTAL=round(e3+.6+3.4,2)
print('total',TOTAL,'finale at',f0)
if __name__=='__main__':
    shots=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
    asyncio.run(render(t.items,'laws',TOTAL,e3+1.5,P+'/three-laws.mp4',P+'/laws-cover.png',shots=shots))

import asyncio, sys, subprocess, os, shutil, re, json
sys.path.insert(0,'/root/.openclaw/workspace/agentic-living/instagram/pinned/v2')
import engine
engine.CSS=engine.CSS.replace('bottom:110px','bottom:345px')
from engine import *
SRC='/root/.openclaw/workspace/projects/agentic-living-v3/canvas-site/public/movement/'
WY,WH=80,1120
CAP=1236; CS=72; HS=96
S1=0.0; S2=8.7; S3=15.7; S5=21.5; S4=25.7
EVO0=S2+.4; SEA0=S3+.1
O='<span class=o>.</span>'
t=T()
# hook: a stranger must know in 3 s what this is and why to stay
t.text(['AI agents will do','most of your work.'],CAP,HS,-0.9,t1=1.9,lh=1.19,stagger=.3,dur=.8,edur=.4)
t.text(['Three laws to thrive','in that world'+O],CAP,HS,2.1,t1=4.4,lh=1.19,stagger=.3,dur=.7,edur=.45)
# law 1
t.text(['Agents multiply.'],CAP,CS,4.7,t1=5.9,lh=1.19)
t.text(['One brain. 24 hours.','Spend them on what only','you can decide'+O],CAP,CS,6.0,t1=S2-.1,lh=1.19,stagger=.35)
# law 2
t.text(['When everything gets easy,','skills fade.'],CAP,CS,S2+.3,t1=S2+2.9,lh=1.19,stagger=.35)
t.text(['Like legs you never use.'],CAP,CS,S2+3.1,t1=S2+4.9,lh=1.19)
t.text(['So keep some things hard'+O],CAP,CS,S2+5.0,t1=S3-.1,lh=1.19)
# law 3
t.text(['Agents are the wind.'],CAP,CS,S3+.3,t1=S3+2.6,lh=1.19)
t.text(['You name the port'+O],CAP,CS,S3+2.8,t1=S5-.1,lh=1.19)
# seneca (quote itself is big in the window)
t.text(['Seneca, a Roman','philosopher.'],CAP,CS,S5+1.2,t1=S4-.1,lh=1.19,stagger=.3)
# end
t.text(['Three laws for living','with AI agents'+O],CAP,CS,S4+.5,t1=S4+2.9,lh=1.19,stagger=.35)
g=t.text(['Free book at','agentic-living.com'],CAP,CS,S4+3.1,lh=1.19,stagger=.35)
TOTAL=round(g+1.8,2); print('total',TOTAL)

def page():
    s=open(SRC+'index.html').read()
    evo=s[s.index("var ec=document.getElementById('evo');"):s.index("evoDraw(reduce?9999:0);")]
    evo=evo[len("var ec=document.getElementById('evo');"):]+"\n}"
    sea=s[s.index(" var sc=document.getElementById('sea')"):s.index(" initSea();sdraw(0);")]
    loop=open(SRC+'loop.js').read()
    fonts="@font-face{font-family:G;src:url(../EBGaramond-VF.ttf);font-weight:400 800}@font-face{font-family:M;src:url(../JetBrainsMono-Medium.ttf)}"
    html=f"""<html><meta charset=utf-8><style>{fonts}
*{{margin:0;box-sizing:border-box}}html,body{{background:#FAF8F4}}
body{{width:1080px;height:1120px;overflow:hidden;position:relative;font-family:G}}
.sc{{position:absolute;left:0;top:0;width:1080px;height:1120px;opacity:0}}
.paper{{background:#FAF8F4;color:#1C1A17}}.ink{{background:#1C1A17;color:#FAF8F4}}
.lab{{position:absolute;left:96px;top:1066px;font-family:M;font-size:32px;letter-spacing:.04em;opacity:.8;white-space:nowrap}}
.lw{{position:absolute;left:96px;top:70px;visibility:hidden}}
.lm{{font-family:M;font-size:30px;letter-spacing:.06em;opacity:.7;margin-bottom:4px}}
.big{{font-size:156px;font-weight:500;letter-spacing:-.02em;line-height:1.1;white-space:nowrap}}
canvas{{position:absolute}}
.w{{position:absolute;left:96px;font-size:120px;font-weight:500;letter-spacing:-.015em;white-space:nowrap;padding:.16em 0 .3em;margin:-.16em 0 -.3em}}
.ql{{position:absolute;left:96px;font-size:88px;line-height:108px;font-weight:500;letter-spacing:-.015em;white-space:nowrap;visibility:hidden;padding:.16em 0 .3em;margin:-.16em 0 -.3em}}
.att{{position:absolute;left:96px;top:800px;font-family:M;font-size:32px;opacity:.7;visibility:hidden}}
.o{{color:#D64E12}}
#you{{position:absolute;font-family:M;font-size:30px;white-space:nowrap;visibility:hidden;letter-spacing:.03em;background:#FAF8F4;padding:6px 14px;border-radius:4px}}
</style><body>
<div class='sc paper' id=s1><canvas id=hookC width=1080 height=1120 style='left:0;top:0'></canvas><div id=you></div><div class=lab id=lab1>agents running · 16</div><div class=lw id=t1><div class=lm>law 1 of 3</div><div class=big>Attention.</div></div></div>
<div class='sc ink' id=s2><div class=lw id=t2><div class=lm>law 2 of 3</div><div class=big>Friction.</div></div><canvas id=evo width=1000 height=300 style='left:0;top:398px;width:1080px;height:324px'></canvas></div>
<div class='sc paper' id=s3><div class=lw id=t3><div class=lm>law 3 of 3</div><div class=big>Direction.</div></div><canvas id=sea width=1000 height=300 style='left:0;top:398px;width:1080px;height:324px'></canvas><div id=seacap style='display:none'></div></div>
<div class='sc paper' id=s5><div class=ql id=q1 style='top:150px'>When a man does not</div><div class=ql id=q2 style='top:258px'>know what harbour</div><div class=ql id=q3 style='top:366px'>he is making for,</div><div class=ql id=q4 style='top:474px'>no wind is</div><div class=ql id=q5 style='top:582px'>the right wind<span class=o>.</span></div><div class=att id=att>Seneca, Letters to Lucilius, 71</div></div>
<div class='sc paper' id=s4><div class=w id=w1 style='top:330px'>Attention.</div><div class=w id=w2 style='top:500px'>Friction.</div><div class=w id=w3 style='top:670px'>Direction<span class=o>.</span></div></div>
<script>
(function(){{var sd=12345;Math.random=function(){{sd|=0;sd=sd+0x6D2B79F5|0;var t=Math.imul(sd^sd>>>15,1|sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}}})();
var reduce=false;
</script>
<script>{loop}</script>
<script>
var reduce=false;function rnd(a,b){{return a+Math.random()*(b-a)}}
var ec=document.getElementById('evo');
{evo}
evoDraw(0);
{sea}
var seaOn=false,seaT=0;
function seaStep(tsec){{
  var t=(tsec-{SEA0})*1000; if(t<0)return;
  if(!seaOn){{initSea();seaOn=true;seaT=0}}
  while(seaT<=t){{ if(seaT>3200&&sphase===0){{sphase=.01}} if(sphase>0&&sphase<2)sphase=Math.min(2,.01+(seaT-3200)/1600); sdraw(seaT); seaT+=1000/60 }}
}}
function ease(x){{x=Math.min(1,Math.max(0,x));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}}
function wipe(el,p){{if(p<=0){{el.style.visibility='hidden';return}}el.style.visibility='visible';if(p>=1){{el.style.webkitMaskImage='none';return}}var q=p*118,g='linear-gradient(90deg,#000 '+(q-18).toFixed(2)+'%,transparent '+q.toFixed(2)+'%)';el.style.webkitMaskImage=g}}
var XS=[],SX=572,SY=707,ORD=null,FADE=null;
(function(){{for(var i=0;i<24;i++)for(var j=0;j<23;j++)XS.push([32+45*i,32+45*j])}})();
(function(){{var sd=777;function r(){{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296}}
  var idx=[],i;for(i=0;i<XS.length;i++)if(!(XS[i][0]===SX&&XS[i][1]===SY))idx.push(i);
  for(i=idx.length-1;i>0;i--){{var j=Math.floor(r()*(i+1)),q=idx[i];idx[i]=idx[j];idx[j]=q}}
  ORD=idx;FADE=idx.map(function(){{return r()}})}})();
function hookDraw(t){{
  var c=document.getElementById('hookC'),g=c.getContext('2d');g.clearRect(0,0,1080,1120);
  var step=t<0?0:Math.floor(t/.2),n=Math.min(ORD.length,16*Math.pow(2,step));
  var lab=document.getElementById('lab1'),ls=Math.min(step,17);
  lab.textContent='agents running · '+(16*Math.pow(2,ls)).toLocaleString('en-US');
  g.fillStyle='#1C1A17';
  for(var k=0;k<n;k++){{var p=XS[ORD[k]],a=1;
    if(p[1]<330)a=1-ease((t-4.3-FADE[k]*.4)/.4);
    if(a<=0)continue;g.globalAlpha=a;g.beginPath();g.arc(p[0],p[1],6,0,6.2832);g.fill()}}
  g.globalAlpha=1;g.fillStyle='#D64E12';g.beginPath();g.arc(SX,SY,14,0,6.2832);g.fill();
  if(t>=6.0){{var u=ease((t-6.0)/.5);g.strokeStyle='#D64E12';g.lineWidth=3;g.globalAlpha=u;g.beginPath();g.arc(SX,SY,14+16*u,0,6.2832);g.stroke();g.globalAlpha=1}}
  var y=document.getElementById('you');y.style.left=(SX+34)+'px';y.style.top=(SY-22)+'px';
  y.style.visibility=t>=2.0?'visible':'hidden';y.textContent=t<6.0?'you':'you · 1 brain · 24 hours';y.style.color='#D64E12';
}}
function setT(t){{
  var st={json.dumps([S1,S2,S3,S5,S4])};
  ['s1','s2','s3','s5','s4'].forEach(function(id,i){{var o=i===0?1:Math.min(1,Math.max(0,(t-st[i])/.3));o=ease(o);document.getElementById(id).style.opacity=o}});
  hookDraw(t);
  wipe(document.getElementById('t1'),ease((t-4.5)/.7));
  wipe(document.getElementById('t2'),ease((t-{S2+.1})/.7));
  wipe(document.getElementById('t3'),ease((t-{S3+.1})/.7));
  evoDraw(Math.max(0,(t-{EVO0})*1000));
  seaStep(t);
  for(var q=1;q<=5;q++)wipe(document.getElementById('q'+q),ease((t-{S5}-.3-(q-1)*.35)/.8));
  var at=document.getElementById('att');at.style.visibility=t>={S5}+2.3?'visible':'hidden';
  wipe(document.getElementById('w1'),ease((t-{S4+.25})/.7));wipe(document.getElementById('w2'),ease((t-{S4+.75})/.7));wipe(document.getElementById('w3'),ease((t-{S4+1.25})/.7));
}}
</script></body></html>"""
    p=P+'/v2/laws8w.html'; open(p,'w').write(html); return p
async def window_frames(fr,total):
    path=page(); shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1120}); 
        pg.on('pageerror',lambda e:print('PAGEERR',e)); pg.on('console',lambda m:print('CONSOLE',m.text) if m.type=='error' else None)
        await pg.goto('file://'+path); await pg.wait_for_timeout(800)
        n=int(total*FPS)+1
        for i in range(n):
            await pg.evaluate(f'setT({i/FPS})'); await pg.screenshot(path=f'{fr}/{i:05d}.png')
        await b.close(); print('window frames',n)
async def caps(spec,total,fr):
    path=build(spec,'laws8c')
    html=open(path).read().replace('</style>',"html,body{background:transparent!important}.foot{display:none!important}.ln,.m{color:#1C1A17}.o{color:#D64E12!important}</style>")
    open(path,'w').write(html)
    shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':W,'height':H}); await pg.goto('file://'+path); await pg.wait_for_timeout(700)
        bad=await pg.evaluate('fit()')
        if bad: print('OVERFLOW',bad)
        n=int(total*FPS)+1;prev=None;prevf=None;u=0
        for i in range(n):
            sig=await pg.evaluate(f"setT({i/FPS})"); f=f'{fr}/{i:05d}.png'
            if sig==prev: os.link(prevf,f)
            else: await pg.screenshot(path=f,omit_background=True); prev=sig;prevf=f;u+=1
        await b.close(); print('caption frames',n,'unique',u)
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'all'
    if mode=='shots':
        ts=[float(x) for x in sys.argv[2].split(',')]
        async def shots():
            path=page()
            async with async_playwright() as p:
                b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1120})
                pg.on('pageerror',lambda e:print('PAGEERR',e)); await pg.goto('file://'+path); await pg.wait_for_timeout(800)
                for i in range(int(max(ts)*FPS)+1):
                    await pg.evaluate(f'setT({i/FPS})')
                    for tt in ts:
                        if i==int(round(tt*FPS)): await pg.screenshot(path=P+f'/v2/laws8w_{tt}.png')
                await b.close()
        asyncio.run(shots()); sys.exit()
    bt=T(); bt.hair(1214,-1.5,dur=1.2)
    asyncio.run(render(bt.items,'laws8b',TOTAL,1,P+'/v2/laws8_base.mp4',P+'/v2/laws8_base_cover.png'))
    asyncio.run(window_frames(P+'/v2/fr_laws8w',TOTAL))
    asyncio.run(caps(t.items,TOTAL,P+'/v2/fr_laws8c'))
    out=P+'/v2/laws8.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',P+'/v2/laws8_base.mp4','-framerate','30','-i',P+'/v2/fr_laws8w/%05d.png','-framerate','30','-i',P+'/v2/fr_laws8c/%05d.png','-filter_complex',
      f'[0:v][1:v]overlay=0:{WY}[a];[a][2:v]overlay=0:0:shortest=1[v]','-map','[v]','-t',str(TOTAL),'-c:v','libx264','-preset','slow','-crf','20','-pix_fmt','yuv420p','-an','-movflags','+faststart',out],check=True)
    print('ok',out)

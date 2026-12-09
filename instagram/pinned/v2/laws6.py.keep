import asyncio, sys, subprocess, os, shutil, re, json
sys.path.insert(0,'/root/.openclaw/workspace/agentic-living/instagram/pinned/v2')
import engine
engine.CSS=engine.CSS.replace('bottom:110px','bottom:345px')
from engine import *
SRC='/root/.openclaw/workspace/projects/agentic-living-v3/canvas-site/public/movement/'
WY,WH=80,1120
CAP=1250; S=56; LH=66
S1,S2,S3,S4=0.0,6.4,12.7,21.1       # scene starts (crossfade .3 s)
EVO0=6.7; SEA0=12.8; ZERO0=3.2
# ---------- captions ----------
t=T()
HS=96; HLH=114
t.text(['Everything scales.'],CAP,HS,-0.9,t1=3.0,lh=1.19,dur=.8,edur=.45)
t.text(['Attention does not<span class=o>.</span>'],CAP+HLH,HS,1.75,t1=3.0,lh=1.19,dur=.7,edur=.45)
t.text(['Three laws for living','with AI agents<span class=o>.</span>'],CAP,S,3.5,t1=S2+.15,lh=1.19,stagger=.4)
t.text(['What never works, fades.'],CAP,S,S2+.6,t1=S3-.1,lh=1.19)
t.text(['If you never move,','why would you have legs?'],CAP+LH+14,S,S2+2.9,t1=S3,lh=1.19,stagger=.45)
t.text(['Machines bring the wind.'],CAP,S,S3+.4,t1=S3+3.2,lh=1.19)
t.text(['When a man does not know','what harbour he is making for,','no wind is the right wind.'],CAP,S,S3+3.3,t1=S3+6.2,lh=1.19,stagger=.35)
t.sys('Seneca, Letter 71',CAP+3*LH+8,30,S3+4.5,S3+6.2)
t.text(['You name the port<span class=o>.</span>'],CAP,S,S3+6.3,t1=S4+.15,lh=1.19)
g=t.text(['I run the world on my feet','and with my agents.'],CAP,S+4,S4+.6,lh=1.19,stagger=.5)
t.sys('ed.runs.the.world <span class=o>●</span>',CAP+2*(S+4)*1.19+40,40,g+.4)
TOTAL=round(g+.4+2.0,2); print('total',TOTAL)
# ---------- window page ----------
def page():
    s=open(SRC+'index.html').read()
    evo=s[s.index("var ec=document.getElementById('evo');"):s.index("evoDraw(reduce?9999:0);")]
    evo=evo[len("var ec=document.getElementById('evo');"):]+"\n}"
    sea=s[s.index(" var sc=document.getElementById('sea')"):s.index(" initSea();sdraw(0);")]
    loop=open(SRC+'loop.js').read().replace('dis=ease((u-TL.d[0])/(TL.d[1]-TL.d[0]))','dis=opts.nodis?0:ease((u-TL.d[0])/(TL.d[1]-TL.d[0]))')
    fonts="@font-face{font-family:G;src:url(../EBGaramond-VF.ttf);font-weight:400 800}@font-face{font-family:M;src:url(../JetBrainsMono-Medium.ttf)}"
    html=f"""<html><meta charset=utf-8><style>{fonts}
*{{margin:0;box-sizing:border-box}}html,body{{background:#FAF8F4}}
body{{width:1080px;height:1120px;overflow:hidden;position:relative;font-family:G}}
.sc{{position:absolute;left:0;top:0;width:1080px;height:1120px;opacity:0}}
.paper{{background:#FAF8F4;color:#1C1A17}}.ink{{background:#1C1A17;color:#FAF8F4}}
.lab{{position:absolute;left:96px;top:130px;font-family:M;font-size:28px;letter-spacing:.06em;opacity:.7}}
canvas{{position:absolute}}
.w{{position:absolute;left:96px;font-size:120px;font-weight:500;letter-spacing:-.015em;white-space:nowrap;padding:.16em 0 .3em;margin:-.16em 0 -.3em}}
.o{{color:#D64E12}}
</style><body>
<div class='sc paper' id=s1><div class=lab id=lab1>agents running · 16</div><canvas id=hookC width=1080 height=1120 style="left:0;top:0"></canvas><canvas id=zeroC width=700 height=840 style='left:190px;top:190px'></canvas></div>
<div class='sc ink' id=s2><div class=lab>law 2 · friction</div><canvas id=evo width=1000 height=300 style='left:0;top:398px;width:1080px;height:324px'></canvas></div>
<div class='sc paper' id=s3><div class=lab>law 3 · direction</div><canvas id=sea width=1000 height=300 style='left:0;top:398px;width:1080px;height:324px'></canvas><div id=seacap style='display:none'></div></div>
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
function seaStep(tsec){{ // sim 60Hz
  var t=(tsec-{SEA0})*1000; if(t<0)return;
  if(!seaOn){{initSea();seaOn=true;seaT=0}}
  while(seaT<=t){{ if(seaT>3200&&sphase===0){{sphase=.01}} if(sphase>0&&sphase<2)sphase=Math.min(2,.01+(seaT-3200)/1600); sdraw(seaT); seaT+=1000/60 }}
}}
function ease(x){{x=Math.min(1,Math.max(0,x));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}}
function wipe(el,p){{if(p<=0){{el.style.visibility='hidden';return}}el.style.visibility='visible';if(p>=1){{el.style.webkitMaskImage='none';return}}var q=p*118,g='linear-gradient(90deg,#000 '+(q-18).toFixed(2)+'%,transparent '+q.toFixed(2)+'%)';el.style.webkitMaskImage=g}}
var DOTS=(function(){{var a=[],xs=[],i,j;for(i=0;i<24;i++)for(j=0;j<25;j++){{var X=32+45*i,Y=32+45*j;if(Y<170&&X<520)continue;xs.push([X,Y])}}
  var sd=777;function r(){{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296}}
  var sv=-1;for(i=0;i<xs.length;i++)if(xs[i][0]===572+3&&xs[i][1]===257+6)sv=i;
  return {{xs:xs,sv:sv,r:r}}}})();
var SX=575,SY=263;
var ORD=null,FADE=null;
function hookDraw(t){{
  var c=document.getElementById('hookC'),g=c.getContext('2d');g.clearRect(0,0,1080,1120);
  if(t>={ZERO0}+.3)return;
  if(!ORD){{var idx=[],i;for(i=0;i<DOTS.xs.length;i++)if(Math.abs(DOTS.xs[i][0]-SX)>20||Math.abs(DOTS.xs[i][1]-SY)>20)idx.push(i);
    for(i=idx.length-1;i>0;i--){{var j=Math.floor(DOTS.r()*(i+1)),q=idx[i];idx[i]=idx[j];idx[j]=q}}
    ORD=idx.slice(0,Math.min(511,idx.length));FADE=ORD.map(function(){{return 1.9+DOTS.r()*.45}})}}
  var n=16,step=Math.floor(t/.2);if(step>0)n=Math.min(512,16*Math.pow(2,step));if(t<0)n=16;
  var lab=document.getElementById('lab1');
  lab.textContent=t<1.9?('agents running · '+n):(t<{ZERO0}?'attention · 1':'law 1 · attention');
  g.fillStyle='#1C1A17';
  for(var k=0;k<n-1&&k<ORD.length&&t<{ZERO0};k++){{var p=DOTS.xs[ORD[k]],a=1;
    if(t>FADE[k])a=Math.max(0,1-(t-FADE[k])/.35);
    if(a<=0)continue;g.globalAlpha=a;g.beginPath();g.arc(p[0],p[1],6,0,6.2832);g.fill()}}
  g.globalAlpha=1;var u=ease((t-1.9)/.8),rx=6+(22-6)*u,ry=6+(17-6)*u;
  g.beginPath();g.ellipse(SX,SY,rx,ry,0,0,6.2832);g.fill();
}}
function setT(t){{
  hookDraw(t);
  var st={json.dumps([S1,S2,S3,S4])};
  ['s1','s2','s3','s4'].forEach(function(id,i){{var o=i===0?1:Math.min(1,Math.max(0,(t-st[i])/.3));o=ease(o);document.getElementById(id).style.opacity=o}});
  // zero
  var zc=document.getElementById('zeroC');var u=(t-{ZERO0})/3.0;
  if(u<0)zc.getContext('2d').clearRect(0,0,zc.width,zc.height);else ALLoop.draw(zc,'zero','cycle',Math.min(1,u),{{single:true,loop:0,nodis:true}});
  // evo
  evoDraw(Math.max(0,(t-{EVO0})*1000));
  // sea
  seaStep(t);
  // words
  wipe(document.getElementById('w1'),ease((t-{S4+.25})/.7));wipe(document.getElementById('w2'),ease((t-{S4+.75})/.7));wipe(document.getElementById('w3'),ease((t-{S4+1.25})/.7));
}}
</script></body></html>"""
    p=P+'/v2/laws6w.html'; open(p,'w').write(html); return p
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
    path=build(spec,'laws6c')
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
                        if i==int(round(tt*FPS)): await pg.screenshot(path=P+f'/v2/laws6w_{tt}.png')
                await b.close()
        asyncio.run(shots()); sys.exit()
    bt=T(); bt.hair(1214,-1.5,dur=1.2)
    asyncio.run(render(bt.items,'laws6b',TOTAL,1,P+'/v2/laws6_base.mp4',P+'/v2/laws6_base_cover.png'))
    asyncio.run(window_frames(P+'/v2/fr_laws6w',TOTAL))
    asyncio.run(caps(t.items,TOTAL,P+'/v2/fr_laws6c'))
    out=P+'/v2/laws6.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',P+'/v2/laws6_base.mp4','-framerate','30','-i',P+'/v2/fr_laws6w/%05d.png','-framerate','30','-i',P+'/v2/fr_laws6c/%05d.png','-filter_complex',
      f'[0:v][1:v]overlay=0:{WY}[a];[a][2:v]overlay=0:0:shortest=1[v]','-map','[v]','-t',str(TOTAL),'-c:v','libx264','-preset','slow','-crf','20','-pix_fmt','yuv420p','-an','-movflags','+faststart',out],check=True)
    print('ok',out)

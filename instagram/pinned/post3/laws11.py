import asyncio, sys, os, shutil, json
from playwright.sync_api import sync_playwright
SRC='/root/.openclaw/workspace/projects/agentic-living-v3/canvas-site/public/movement/'
HERE='/root/stage/v10'
FPS=30
S1,S2,S3,S5,S4=0.0,8.4,14.8,20.2,27.6
TOTAL=33.0
def page():
    s=open(SRC+'index.html').read()
    evo=s[s.index("var ec=document.getElementById('evo');"):s.index("evoDraw(reduce?9999:0);")]
    evo=evo[len("var ec=document.getElementById('evo');"):]+"\n}"
    sea=s[s.index(" var sc=document.getElementById('sea')"):s.index(" initSea();sdraw(0);")]
    loop=open(SRC+'loop.js').read()
    css="""@font-face{font-family:G;src:url(EBGaramond-VF.ttf);font-weight:400 800}@font-face{font-family:M;src:url(JetBrainsMono-Medium.ttf)}
*{margin:0;box-sizing:border-box}html,body{background:#FAF8F4}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:G}
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}
.paper{background:#FAF8F4;color:#1C1A17}.ink{background:#1C1A17;color:#FAF8F4}
.e{position:absolute;left:80px;white-space:nowrap;visibility:hidden;padding:.16em 0 .3em;margin:-.16em 0 -.3em}
.lm{font-family:M;font-size:36px;letter-spacing:.08em;opacity:.7}
.ti{font-size:218px;font-weight:800;letter-spacing:-.025em;line-height:1}
.b{font-size:92px;font-weight:600;line-height:1.14;letter-spacing:-.01em}
.q{font-size:106px;font-weight:600;line-height:1.14;letter-spacing:-.015em}
.mn{font-family:M;font-size:38px;letter-spacing:.03em}
.o{color:#D64E12}.dim{color:#8C877E}
canvas{position:absolute}"""
    def E(id,cls,top,html,extra=''): return f"<div class='e {cls}' id={id} style='top:{top}px;{extra}'>{html}</div>"
    O="<span class=o>.</span>"
    s1=E('l1','lm',250,'LAW 1 OF 3')+E('t1','ti',296,'Attention.')+"<canvas id=hookC width=1080 height=1920 style='left:0;top:0'></canvas>"+E('lab1','mn',1290,'agents running · 16','opacity:.75')+E('you','mn',0,'you','color:#D64E12;background:#FAF8F4;padding:6px 14px;border-radius:4px')\
      +E('a1','b',1350,'Everything scales.')+E('a2','b',1350,'Your attention<br>does not.','line-height:1.14')+E('a3','b',1090,'Optimize your attention,<br>or you hit bottlenecks<br>and exhaustion'+O)
    s2=E('l2','lm',250,'LAW 2 OF 3')+E('t2','ti',296,'Friction.')+"<canvas id=evo width=1000 height=300 style='left:0;top:600px;width:1080px;height:324px'></canvas>"\
      +E('b1','b',1010,'When everything gets<br>easy, skills fade.')+E('b2','b',1010,'Like legs you<br>never use.')+E('b3','b',1010,'So keep some<br>things hard'+O)
    s3=E('l3','lm',250,'LAW 3 OF 3')+E('t3','ti',296,'Direction.')+"<canvas id=sea width=1000 height=300 style='display:none'></canvas><canvas id=sea2 width=1080 height=520 style='left:0;top:560px'></canvas>"\
      +E('c1','b',1010,'Agents are the wind.')+E('c2','b',1010,'You name<br>the port'+O,'font-size:120px')
    s5=E('q1','q dim',330,'When a man does not<br>know what harbour<br>he is making for,')+E('q2','q',330+3*121+40,'no wind is<br>the right wind'+O)+E('att','mn',1150,'Seneca, Roman philosopher<br>Letters to Lucilius, 71','opacity:.7;line-height:1.5')
    s4=E('w1','ti',380,'Attention.')+E('w2','ti',600,'Friction.')+E('w3','ti',820,'Direction'+O)+E('fb','b',1130,'Free book:<br>agentic-living.com')
    body=f"<div class='sc paper' id=s1>{s1}</div><div class='sc ink' id=s2>{s2}</div><div class='sc paper' id=s3>{s3}</div><div class='sc paper' id=s5>{s5}</div><div class='sc paper' id=s4>{s4}</div>"
    js=r"""
(function(){var sd=12345;Math.random=function(){sd|=0;sd=sd+0x6D2B79F5|0;var t=Math.imul(sd^sd>>>15,1|sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})();
var reduce=false;
"""
    js2=r"""
var reduce=false;function rnd(a,b){return a+Math.random()*(b-a)}
var ec=document.getElementById('evo');
%EVO%
evoDraw(0);
%SEA%
var seaOn=false,seaT=0;
function seaStep(tsec){var t=(tsec-%SEA0%)*1000; if(t<0)return;
  if(!seaOn){initSea();seaOn=true;seaT=0}
  while(seaT<=t){ if(seaT>2400&&sphase===0){sphase=.01} if(sphase>0&&sphase<2)sphase=Math.min(2,.01+(seaT-2400)/1600); sdraw(seaT); seaT+=1000/60 }}
function ease(x){x=Math.min(1,Math.max(0,x));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}
function show(id,t0,t1,wipeIn){var el=document.getElementById(id);
  if(t<t0||t>=t1+.3){el.style.visibility='hidden';return}
  el.style.visibility='visible';var p=ease((t-t0)/.7),o=1-ease((t-t1)/.3);
  el.style.opacity=o;
  if(p>=1){el.style.webkitMaskImage='none';return}
  var q=p*118;el.style.webkitMaskImage='linear-gradient(90deg,#000 '+(q-18).toFixed(2)+'%,transparent '+q.toFixed(2)+'%)'}
var t=0;
var COLS=20,ROWS=13,XS=[];
(function(){for(var j=0;j<ROWS;j++)for(var i=0;i<COLS;i++)XS.push([66+48*i+0,664+48*j])})();
var SX=66+48*10,SY=664+48*6,ORD=null,FADE=null;
(function(){var sd=777;function r(){sd=(sd*1664525+1013904223)>>>0;return sd/4294967296}
  var idx=[],i;for(i=0;i<XS.length;i++)if(!(XS[i][0]===SX&&XS[i][1]===SY))idx.push(i);
  for(i=idx.length-1;i>0;i--){var j=Math.floor(r()*(i+1)),q=idx[i];idx[i]=idx[j];idx[j]=q}
  ORD=idx;FADE=idx.map(function(){return r()})})();
function hookDraw(tt){
  var c=document.getElementById('hookC'),g=c.getContext('2d');g.clearRect(0,0,1080,1920);
  var st=tt-1.0,step=st<0?-1:Math.floor(st/.3),n=step<0?0:Math.min(ORD.length,16*Math.pow(2,step));
  var lab=document.getElementById('lab1');
  lab.textContent='agents running · '+(step<0?16:Math.min(ORD.length+1,16*Math.pow(2,Math.min(step,5)))).toLocaleString('en-US');
  g.fillStyle='#1C1A17';
  for(var k=0;k<n;k++){var p=XS[ORD[k]],a=1;
    a=1-ease((tt-3.1-FADE[k]*.6)/.5);
    if(a<=0)continue;g.globalAlpha=a;g.beginPath();g.arc(p[0],p[1],10,0,6.2832);g.fill()}
  g.globalAlpha=1;g.fillStyle='#D64E12';g.beginPath();g.arc(SX,SY,20,0,6.2832);g.fill();
  if(tt>=3.8){var u=ease((tt-3.8)/.6);g.strokeStyle='#D64E12';g.lineWidth=4;g.globalAlpha=u;g.beginPath();g.arc(SX,SY,20+24*u,0,6.2832);g.stroke();g.globalAlpha=1}
  var y=document.getElementById('you');y.style.left=(SX+44)+'px';y.style.top=(SY-24)+'px';
  y.style.visibility=tt>=1.6?'visible':'hidden';y.textContent=tt<3.8?'you':'you · 1 brain · 24 hours';
}
function seaDraw(tt){
  var c=document.getElementById('sea2'),g=c.getContext('2d');g.clearRect(0,0,1080,520);
  var u=tt-%S3%-.4; if(u<0)return;
  var a=ease(u/.6); g.globalAlpha=a;
  var WL=360; // waterline
  g.strokeStyle='#1C1A17';g.lineWidth=5;g.beginPath();g.moveTo(60,WL);g.lineTo(1020,WL);g.stroke();
  // wind arrows
  g.lineWidth=7;g.strokeStyle='#1C1A17';g.globalAlpha=a*.55;
  for(var i=0;i<3;i++){var y=90+i*62,off=((u*220)+i*140)%300-150;
    var x0=120+off,x1=x0+360;
    g.beginPath();g.moveTo(Math.max(80,x0),y);g.lineTo(Math.min(1000,x1),y);g.stroke();
    if(x1<1000&&x1>80){g.beginPath();g.moveTo(x1-24,y-20);g.lineTo(x1,y);g.lineTo(x1-24,y+20);g.stroke()}}
  g.globalAlpha=a;g.fillStyle='#1C1A17';g.font='500 36px M';g.fillText('wind',80,48);
  // port
  g.fillStyle='#D64E12';g.beginPath();g.arc(920,WL,26,0,6.2832);g.fill();
  var r=ease((u-3.2)/.8);if(r>0){g.strokeStyle='#D64E12';g.lineWidth=5;g.globalAlpha=r*a;g.beginPath();g.arc(920,WL,26+22*r,0,6.2832);g.stroke();g.globalAlpha=a}
  g.fillStyle='#D64E12';g.fillText('port',880,WL+90);
  // boat
  var bx=130+ease(u/4.8)*560,by=WL;
  g.fillStyle='#1C1A17';
  g.beginPath();g.moveTo(bx-70,by-26);g.lineTo(bx+90,by-26);g.lineTo(bx+55,by+6);g.lineTo(bx-45,by+6);g.closePath();g.fill();
  g.beginPath();g.moveTo(bx,by-34);g.lineTo(bx,by-250);g.lineTo(bx+95,by-48);g.closePath();g.fill();
  g.globalAlpha=1;
}
function setT(tt){t=tt;
  var st=%ST%;
  ['s1','s2','s3','s5','s4'].forEach(function(id,i){var o=i===0?1:ease((tt-st[i])/.3);document.getElementById(id).style.opacity=o});
  hookDraw(tt);
  // law1
  show('l1',.1,%S2%,1);show('t1',.2,%S2%);
  show('lab1',1.0,3.3);
  show('a1',1.6,3.3);show('a2',3.4,4.9);show('a3',5.0,%S2%-.1);
  var dots=document.getElementById('hookC');dots.style.opacity=tt>=%S2%?0:1;
  // law2
  var s=%S2%;show('l2',s+.1,%S3%);show('t2',s+.2,%S3%);
  evoDraw(Math.max(0,(tt-s-.5)*1000));
  show('b1',s+1.2,s+3.3);show('b2',s+3.4,s+4.9);show('b3',s+5.0,%S3%-.1);
  // law3
  s=%S3%;show('l3',s+.1,%S5%);show('t3',s+.2,%S5%);seaDraw(tt);
  show('c1',s+.9,s+3.0);show('c2',s+3.2,%S5%-.1);
  // seneca
  s=%S5%;show('q1',s+.3,%S4%);show('q2',s+3.2,%S4%);show('att',s+5.3,%S4%);
  // end
  s=%S4%;show('w1',s+.2,99);show('w2',s+1.0,99);show('w3',s+1.4,99);show('fb',s+3.2,99);
}
"""
    js2=js2.replace('%EVO%',evo).replace('%SEA%',sea).replace('%SEA0%',str(S3+.5)).replace('%ST%',json.dumps([S1,S2,S3,S5,S4])).replace('%S2%',str(S2)).replace('%S3%',str(S3)).replace('%S5%',str(S5)).replace('%S4%',str(S4))
    html=f"<html><meta charset=utf-8><style>{css}</style><body>{body}<script>{js}</script><script>{loop}</script><script>{js2}</script></body></html>"
    p=HERE+'/laws10.html'; open(p,'w').write(html); return p
def run(mode,ts=None):
    path=page()
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
        pg.on('pageerror',lambda e:print('PAGEERR',e)); pg.on('console',lambda m:print('CONSOLE',m.text) if m.type=='error' else None)
        pg.goto('file://'+path); pg.wait_for_timeout(800)
        if mode=='shots':
            n=int(max(ts)*FPS)+1; want={int(round(x*FPS)):x for x in ts}
            for i in range(n+1):
                pg.evaluate(f'setT({i/FPS})')
                if i in want: pg.screenshot(path=f'{HERE}/q_{want[i]}.png')
        else:
            fr=HERE+'/fr11'; shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
            for i in range(int(TOTAL*FPS)+1):
                pg.evaluate(f'setT({i/FPS})'); pg.screenshot(path=f'{fr}/{i:05d}.png')
            print('frames done')
        b.close()
    # overflow check
if __name__=='__main__':
    if sys.argv[1]=='shots': run('shots',[float(x) for x in sys.argv[2].split(',')])
    else: run('all')

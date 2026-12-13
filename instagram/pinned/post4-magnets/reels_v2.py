import sys, os, shutil, json
from playwright.sync_api import sync_playwright
FPS=30; HERE='/root/stage/mag2'; os.makedirs(HERE,exist_ok=True)
O="<span class=o>.</span>"
CSS="""@font-face{font-family:G;src:url(file:///root/.fonts/EBGaramond-VF.ttf);font-weight:400 800}@font-face{font-family:M;src:url(file:///root/.fonts/JetBrainsMono-Regular.ttf)}
*{margin:0;box-sizing:border-box}html,body{background:#FAF8F4}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:G;color:#1C1A17}
#bg{position:absolute;inset:0;background:#FAF8F4}#cv{position:absolute;left:0;top:0}
.e{position:absolute;left:80px;white-space:nowrap;visibility:hidden;padding:.16em 0 .3em;margin:-.16em 0 -.3em}
.lm{font-family:M;font-size:36px;letter-spacing:.08em;opacity:.7}
.ti{font-size:218px;font-weight:800;letter-spacing:-.025em;line-height:1}
.hk{font-size:118px;font-weight:700;line-height:1.1;letter-spacing:-.015em}
.b{font-size:92px;font-weight:600;line-height:1.14;letter-spacing:-.01em}
.q{font-size:106px;font-weight:600;line-height:1.14;letter-spacing:-.015em}
.pr{font-family:M;font-size:64px;line-height:1.35}
.mn{font-family:M;font-size:44px;letter-spacing:.03em;line-height:1.4}
.cap{position:absolute;left:0;width:1080px;text-align:center;top:1330px;font-size:100px;font-weight:700;letter-spacing:-.01em;white-space:nowrap}
.L{left:140px}.R{left:700px}.M{left:110px}.ti2{font-size:170px;font-weight:800;letter-spacing:-.025em;line-height:1}.ds{font-size:56px;font-weight:500;line-height:1.15;color:#6B665D}.o{color:#D64E12}.dim{color:#8C877E}.w{color:#FAF8F4}.w.dim{color:#9a958c}"""
JS_COMMON="""
function ease(x){x=Math.min(1,Math.max(0,x));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}
function bo(x){x=Math.min(1,Math.max(0,x));var c1=1.7,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}
var cv=document.getElementById('cv'),g=cv.getContext('2d');
function rr(x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()}
function show(id,t0,t1,t,mode){var el=document.getElementById(id);
 if(t<t0||t>=t1+.3){el.style.visibility='hidden';return}
 el.style.visibility='visible';var p=ease((t-t0)/.6),o=1-ease((t-t1)/.3);el.style.opacity=o;
 if(mode=='pop'){var s=.86+.14*bo((t-t0)/.5);el.style.transform='scale('+s+')';el.style.transformOrigin='left top';el.style.webkitMaskImage='none';return}
 if(mode=='up'){el.style.transform='translateY('+((1-p)*50)+'px)';el.style.webkitMaskImage='none';return}
 if(p>=1){el.style.webkitMaskImage='none';return}
 var q=p*118;el.style.webkitMaskImage='linear-gradient(90deg,#000 '+(q-18).toFixed(2)+'%,transparent '+q.toFixed(2)+'%)'}
function typed(id,full,t0,cps,t){var el=document.getElementById(id);var n=Math.max(0,Math.min(full.length,Math.floor((t-t0)*cps)));el.innerHTML=full.slice(0,n).replace(/\\n/g,'<br>')}
function capSet(t){var c=null;for(var i=0;i<CAPS.length;i++){if(t>=CAPS[i][0])c=CAPS[i]}
 var el=document.getElementById('cap');if(!c||t<CAPS[0][0]){el.style.visibility='hidden';return}
 el.style.visibility='visible';el.textContent=c[1];var u=ease((t-c[0])/.18);el.style.opacity=u;el.style.transform='translateY('+((1-u)*18)+'px)'}
function bookmark(x,y,s,a,fill){g.save();g.globalAlpha=a;g.translate(x,y);g.scale(s,s);g.beginPath();g.moveTo(0,0);g.lineTo(90,0);g.lineTo(90,140);g.lineTo(45,105);g.lineTo(0,140);g.closePath();g.lineWidth=7;g.strokeStyle='#1C1A17';g.fillStyle=fill;g.fill();g.stroke();g.restore()}
function pcard(x,y,w,h,t0,t,fill,stroke){var u=bo((t-t0)/.5),a=Math.min(1,Math.max(0,(t-t0)/.25));if(a<=0)return 0;g.save();g.globalAlpha=a;g.translate(0,(1-u)*60);rr(x,y,w,h,26);g.fillStyle=fill;g.fill();g.lineWidth=5;g.strokeStyle=stroke;g.stroke();g.restore();return a}
function tick(x,y,t0,t,col){var u=ease((t-t0)/.35);if(u<=0)return;g.save();g.lineWidth=9;g.strokeStyle=col;g.lineCap='round';g.lineJoin='round';
 g.beginPath();g.arc(x,y,40,0,6.2832);g.stroke();
 g.beginPath();g.moveTo(x-18,y+2);var m=Math.min(1,u*2),n=Math.max(0,u*2-1);g.lineTo(x-18+12*m,y+2+14*m);if(n>0)g.lineTo(x-6+28*n,y+16-34*n);g.stroke();g.restore()}
"""
R={}
# ---------------- ATTENTION v2 ----------------
R['attention']=dict(total=28.0,
 caps=[(.2,'My agent sent me'),(1.2,'a 14-page PDF.'),(2.5,'Terrible to read.'),(4.3,'So I gave it'),(5.3,'three rules.'),(6.6,'One. Result first.'),(9.0,'Two. Max three'),(10.2,'decisions.'),(11.6,'Three. Clear in'),(13.0,'30 seconds.'),(15.3,'Now every report'),(16.6,'is one card.'),(18.4,'Human attention is'),(19.9,'the only thing'),(20.9,'that does not scale.'),(23.0,'Save this.'),(24.2,'Paste it into'),(25.2,'your agent tonight.')],
 bg=[(0,'p'),(4.2,'p'),(15.2,'i'),(22.8,'p')],
 el=[('l1','lm',250,'MY AGENT',.1,4.1,'wipe'),
 ('pgs','ti,R',800,'14',2.3,4.1,'pop'),
 ('l2','lm',250,'THREE RULES FOR YOUR AGENT',4.4,15.0,'wipe'),
 ('c1','b L',372,'Result first.',6.5,15,'up'),('c2','b L',662,'Max 3 decisions.',8.9,15,'up'),('c3','b L',952,'Clear in<br>30 seconds.',11.5,15,'up'),
 ('l3','lm,w',250,'ONE CARD, EVERY TIME',15.4,22.7,'wipe'),
 ('k1','pr,w,L',420,'RESULT',15.8,18.0,'up'),('k2','pr,w,L',540,'OPEN',16.2,18.0,'up'),('k3','pr,w,L',660,'PROOF',16.6,18.0,'up'),('k4','pr,w,L',780,'NOT DONE',17.0,18.0,'up'),('k5','pr,w,L',900,'DECIDE',17.4,18.0,'up'),
 ('q1','q dim,w',420,'Human attention<br>is the only thing<br>that does not',18.3,22.7,'wipe'),('q2','q,w',420+3*121+30,'scale'+O,20.7,22.7,'wipe'),
 ('s0','lm',250,'SAVE THIS',23.0,99,'wipe'),
 ('s1','b,L',470,'Attention rules<br>for your agent',23.2,99,'up'),
 ('s2','mn,L',790,'1  Result first<br>2  Max 3 decisions<br>3  Clear in 30 seconds',24.0,99,'up'),
 ('s3','mn,L',1080,'agentic-living.com',25.5,99,'up')],
 draw="""
function draw(t){g.clearRect(0,0,1080,1920);
 if(t<4.2){ // chat window
  var a=ease((t-.05)/.4);g.save();g.globalAlpha=a;rr(80,330,920,860,34);g.lineWidth=5;g.strokeStyle='#1C1A17';g.stroke();
  g.beginPath();g.moveTo(80,420);g.lineTo(1000,420);g.stroke();g.restore();
  // bubble with attachment
  var bt=t-.25,u=Math.max(0,Math.min(1,bt/.4)),sh=(bt>0&&bt<.5)?Math.sin(bt*60)*6*(1-bt/.5):0;
  if(u>0){g.save();g.globalAlpha=u;g.translate(sh,0);rr(120,460,640,150,30);g.fillStyle='#ECE8DF';g.fill();g.lineWidth=4;g.strokeStyle='#1C1A17';g.stroke();
   rr(145,485,70,100,10);g.fillStyle='#FAF8F4';g.fill();g.stroke();g.fillStyle='#1C1A17';g.font='500 30px M';g.fillText('PDF',152,545);
   g.font='500 40px M';g.fillText('weekly-report.pdf',240,550);g.restore()}
  // page stack
  var n=Math.min(14,Math.max(0,Math.floor((t-1.1)/.085)));
  for(var i=0;i<n;i++){g.save();rr(120+i*12,650+i*10,380,360,10);g.fillStyle=(i%2?'#FFFFFF':'#F4F0E8');g.fill();g.lineWidth=3;g.strokeStyle='#1C1A17';g.stroke();
   g.fillStyle='#bdb8ae';for(var k=0;k<6;k++){g.fillRect(150+i*12,690+i*10+k*34,300-(k%3)*50,10)}g.restore()}
  if(t>3.3){var s=ease((t-3.3)/.5);g.save();g.lineWidth=14;g.strokeStyle='#1C1A17';g.lineCap='round';g.beginPath();g.moveTo(110,650);g.lineTo(110+400*s,650+490*s);g.moveTo(520,650);g.lineTo(520-400*s,650+490*s);g.stroke();g.restore()}
 } else if(t<15.2){
  var ys=[340,630,920],st=[6.4,8.8,11.4];
  for(var i=0;i<3;i++){var a=pcard(80,ys[i],920,250,st[i],t,'#FFFFFF','#1C1A17');if(a>0){var u=bo((t-st[i])/.5);g.save();g.translate(0,(1-u)*60);g.globalAlpha=a;tick(900,ys[i]+125,st[i]+.9,t,'#1C1A17');g.restore()}}
 } else if(t<22.8){
  // ink: card frame
  if(t<18.2){g.save();rr(80,360,920,700,26);g.lineWidth=5;g.strokeStyle='#FAF8F4';g.stroke();g.restore()}
 } else {
  var a=pcard(80,380,920,780,22.9,t,'#FFFFFF','#1C1A17');
  var u=Math.max(0,(t-23.3)/.6);var s=bo(u);if(t>23.3){bookmark(850,330+(1-Math.min(1,u))*-120,1.0*Math.max(.01,s),1,'#D64E12')}
 }
}
function frame(t){var bg='p';BG.forEach(function(s){if(t>=s[0])bg=s[1]});document.getElementById('bg').style.background=bg=='i'?'#1C1A17':'#FAF8F4';
 document.getElementById('cap').style.color=bg=='i'?'#FAF8F4':'#1C1A17';draw(t)}
""")
# ---------------- JUDGE v2 ----------------
R['judge']=dict(total=28.0,
 caps=[(.2,'Can you still do'),(1.4,'your job without AI?'),(3.2,'Ten-minute test.'),(4.7,'Tell your agent:'),(6.0,'ask me five'),(7.0,'hard questions'),(8.0,'in my field.'),(9.3,'Wait for my answer.'),(11.2,'Then score me.'),(13.2,'You answer first.'),(14.6,'No AI.'),(16.4,'Skills do not vanish'),(17.9,'overnight.'),(18.9,'They fade.'),(20.6,'Do it once a month.'),(22.8,'Save this prompt.'),(24.4,'Try it tonight.')],
 bg=[(0,'p'),(4.5,'i'),(13,'p'),(16.2,'p'),(22.6,'i')],
 el=[('l1','lm',250,'LAW 2 · FRICTION',.1,4.4,'wipe'),('h1','hk',320,'Can you still<br>judge your<br>own work?',.4,4.4,'wipe'),
 ('l2','lm,w',250,'COPY THIS PROMPT',4.7,12.9,'wipe'),
 ('pt','pr,M',470,'',4.8,12.9,'wipe'),
 ('l3','lm',250,'THE RULE',13.1,16.1,'wipe'),('y1','ti',420,'You first'+O,13.3,16.1,'pop'),('y2','ti',700,'No <span id=ai>AI</span>.',14.5,16.1,'pop'),
 ('l4','lm',250,'WHY MONTHLY',16.4,22.5,'wipe'),('m1','b',1080,'Skills fade.',18.8,20.3,'up'),('m2','b',1080,'Monthly,<br>10 minutes'+O,20.5,22.5,'up'),
 ('s0','lm,w',250,'SAVE THIS PROMPT',22.8,99,'wipe'),('s1','pr,w,M',420,'Ask me 5 hard<br>questions in<br>my field.<br>Wait for my<br>answer.<br>Then score me'+O,23.0,99,'up'),('s3','mn,w,M',1130,'agentic-living.com',25.8,99,'up')],
 draw="""
var PROMPT='Ask me 5 hard\\nquestions in\\nmy field.\\nWait for my\\nanswer.\\nThen score me.';
function draw(t){g.clearRect(0,0,1080,1920);
 if(t<4.5){var cx=[190,360,540,720,890];for(var i=0;i<5;i++){var st=1.6+i*.45,u=bo((t-st)/.4),f=t>=st;g.save();g.lineWidth=7;g.strokeStyle='#1C1A17';g.beginPath();g.arc(cx[i],1000,58,0,6.2832);g.stroke();if(f){g.fillStyle='#1C1A17';g.beginPath();g.arc(cx[i],1000,58*Math.max(.01,Math.min(1.08,u)),0,6.2832);g.fill()}g.restore()}
  if(t>1.2){g.save();g.fillStyle='#1C1A17';g.font='500 44px M';g.fillText(t<3.9?'5 hard questions':'your answer first',80,1130);g.restore()}
 }
 else if(t<13){var a=pcard(60,380,960,880,4.6,t,'#FAF8F4','#FAF8F4');
  typed('pt',PROMPT,5.0,16,t);
  document.getElementById('pt').style.color='#1C1A17';
  if(t>9.4){ if(Math.floor(t*2)%2==0){g.fillStyle='#D64E12';g.beginPath();g.arc(120,1220,14,0,6.2832);g.fill()}}
 }
 else if(t<16.2){var s=ease((t-14.9)/.4);var ai=document.getElementById('ai');ai.style.textDecoration='line-through';ai.style.textDecorationThickness='14px'}
 else if(t<22.6){var n=12;for(var i=0;i<n;i++){var base=1-i*.075;var k=ease((t-17.0)/3.0);var h=400*(1-k*(i*.075));if(t>=20.6){var r=ease((t-20.6)/.5);h=h+(400-h)*r}
   var x=100+i*78;g.fillStyle='#1C1A17';g.globalAlpha=t>=20.6?1:.35+.65*(1-i*.07);g.fillRect(x,760-h+0,52,h);g.globalAlpha=1}
  g.fillStyle='#1C1A17';g.font='500 34px M';g.fillText('skill',100,810);g.fillText('months without practice  →',300,810)}
 else {var a=pcard(60,380,960,880,22.7,t,'#1C1A17','#FAF8F4');var u=Math.max(0,(t-23.4)/.6);if(t>23.4)bookmark(850,330-(1-Math.min(1,u))*120,1.0*Math.max(.01,bo(u)),1,'#D64E12')}
}
function frame(t){var bg='p';BG.forEach(function(s){if(t>=s[0])bg=s[1]});document.getElementById('bg').style.background=bg=='i'?'#1C1A17':'#FAF8F4';
 document.getElementById('cap').style.color=bg=='i'?'#FAF8F4':'#1C1A17';draw(t)}
""")
# ---------------- PAIR v2 ----------------
R['pair']=dict(total=29.0,
 caps=[(.2,'Write your life'),(1.3,'as a news story.'),(2.8,'Ten years from now.'),(4.8,'Date it 2035.'),(6.0,'What is the headline?'),(8.4,'Now write the'),(9.4,'leaked memo.'),(10.9,'What went wrong?'),(13.0,'Dream first.'),(14.4,'Then the leak.'),(16.2,'Your agent interviews'),(17.7,'you on both sides.'),(19.9,'Save this.'),(21.2,'Try it tonight.')],
 bg=[(0,'p'),(8.2,'i'),(12.8,'p'),(19.6,'i')],
 el=[('l1','lm',250,'GLOBAL NEWS · 14 DECEMBER 2035',.1,8.1,'wipe'),('hd','q',420,'',.8,8.1,'wipe'),
 ('l2','lm,w',250,'CONFIDENTIAL · INTERNAL MEMO',8.4,12.7,'wipe'),('lm','ti2,w',470,'What went<br>wrong?',8.9,12.7,'pop'),
 ('d1','ti',330,'Dream'+O,13.0,16.0,'pop'),('d2','ti',620,'then<br>the leak',14.3,16.0,'pop'),
 ('l4','lm',250,'YOUR AGENT ASKS',16.1,19.5,'wipe'),('b1','b',1085,'',16.3,19.5,'up'),
 ('s0','lm,w',250,'SAVE THIS',19.8,99,'wipe'),('s1','b,w,M',460,'The 2035 pair',20.0,99,'up'),('s2','mn,w,M',700,'1  Your life as news, 2035<br>2  The leaked memo<br>3  Your agent interviews you',20.8,99,'up'),('s3','mn,w,M',1060,'agentic-living.com',22.3,99,'up')],
 draw="""
var HL='What would the\\nfront page say\\nabout you?';
function draw(t){g.clearRect(0,0,1080,1920);
 if(t<8.2){ // newspaper
  g.save();g.strokeStyle='#1C1A17';g.lineWidth=7;g.beginPath();g.moveTo(80,320);g.lineTo(1000,320);g.stroke();g.lineWidth=3;g.beginPath();g.moveTo(80,332);g.lineTo(1000,332);g.stroke();g.restore();
  typed('hd',HL,1.0,15,t);
  var ph=ease((t-4.2)/.5);if(ph>0){g.save();g.globalAlpha=ph;g.fillStyle='#ECE8DF';g.fillRect(80,1000,420,250);g.strokeStyle='#1C1A17';g.lineWidth=4;g.strokeRect(80,1000,420,250);
   g.fillStyle='#1C1A17';g.font='500 36px M';g.fillText('photo: you',110,1130);g.fillStyle='#D64E12';g.beginPath();g.arc(430,1040,12,0,6.2832);g.fill();
   g.fillStyle='#bdb8ae';for(var k=0;k<6;k++)g.fillRect(540,1010+k*42,420-(k%2)*60,12);g.restore()}
  if(t>6.0&&t<8.2&&Math.floor(t*2)%2==0){g.fillStyle='#1C1A17';g.fillRect(900,880,12,90)}
 } else if(t<12.8){ var s=bo((t-10.9)/.4);if(t>10.9){g.save();g.translate(700,1020);g.rotate(-.14);g.strokeStyle='#D64E12';g.lineWidth=10;var w=ease((t-10.9)/.3);g.globalAlpha=w;g.strokeRect(-190,-60,380,120);g.fillStyle='#D64E12';g.font='800 80px G';g.fillText('LEAKED',-165,28);g.restore()}
 } else if(t<19.6){
  if(t>=16.2){
   var a1=ease((t-16.4)/.3);if(a1>0){g.save();g.globalAlpha=a1;rr(80,520,880,170,36);g.fillStyle='#ECE8DF';g.fill();g.lineWidth=4;g.strokeStyle='#1C1A17';g.stroke();g.fillStyle='#1C1A17';g.font='600 62px G';g.fillText('What must be true?',120,632);g.restore()}
   var a2=ease((t-17.6)/.3);if(a2>0){g.save();g.globalAlpha=a2;rr(120,740,880,170,36);g.fillStyle='#1C1A17';g.fill();g.fillStyle='#FAF8F4';g.font='600 62px G';g.fillText('What must never happen?',160,852);g.restore()}
  }
 } else {var a=pcard(60,380,960,840,19.7,t,'#1C1A17','#FAF8F4');var u=Math.max(0,(t-20.4)/.6);if(t>20.4)bookmark(850,330-(1-Math.min(1,u))*120,1.0*Math.max(.01,bo(u)),1,'#D64E12')}
}
function frame(t){var bg='p';BG.forEach(function(s){if(t>=s[0])bg=s[1]});document.getElementById('bg').style.background=bg=='i'?'#1C1A17':'#FAF8F4';
 document.getElementById('cap').style.color=bg=='i'?'#FAF8F4':'#1C1A17';draw(t)}
""")
def page(name):
    r=R[name]
    els=''.join(f"<div class='e {c.replace(',',' ')}' id={i} style='top:{t}px'>{h}</div>" for i,c,t,h,a,b,m in r['el'])
    data=json.dumps([[i,a,b,m] for i,c,t,h,a,b,m in r['el']])
    js=JS_COMMON+f"var CAPS={json.dumps(r['caps'])},BG={json.dumps(r['bg'])},D={data};\n"+r['draw']+"""
function setT(t){frame(t);D.forEach(function(d){show(d[0],d[1],d[2],t,d[3])});capSet(t)}"""
    p=f"{HERE}/{name}.html"
    open(p,'w').write(f"<html><meta charset=utf-8><style>{CSS}</style><body><div id=bg></div><canvas id=cv width=1080 height=1920></canvas>{els}<div class=cap id=cap></div><script>{js}</script></body></html>"); return p
def run(name,mode,ts=None):
    path=page(name)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
        pg.on('pageerror',lambda e:print('PAGEERR',e)); pg.on('console',lambda m:print('CONSOLE',m.text) if m.type=='error' else None)
        pg.goto('file://'+path); pg.wait_for_timeout(800)
        if mode=='shots':
            for x in ts: pg.evaluate(f'setT({x})'); pg.screenshot(path=f'{HERE}/{name}_{x}.png')
        else:
            fr=f'{HERE}/{name}_fr'; shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
            for i in range(int(R[name]['total']*FPS)+1):
                pg.evaluate(f'setT({i/FPS})'); pg.screenshot(path=f'{fr}/{i:05d}.png')
            print(name,'frames done')
        b.close()
if __name__=='__main__':
    if sys.argv[1]=='shots': run(sys.argv[2],'shots',[float(x) for x in sys.argv[3].split(',')])
    else:
        for n in sys.argv[2:]: run(n,'all')

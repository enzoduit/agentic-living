import sys, json
sys.path.insert(0,'.')
import reels_v2 as V
EV=[("2018/12","St. Gallen"),("2019/04","Klosterneuburg"),("2019/07","St. Gallen"),("2019/10","Innsbruck"),("2020/01","Remote"),("2020/04","Klosterneuburg"),("2020/08","Bregenz"),("2020/10","Kufstein"),("2020/12","Klosterneuburg"),("2021/04","Remote"),("2021/08","Soča"),("2021/10","Zürich"),("2021/12","Zell am See"),("2022/04","Rome"),("2022/07","Berlin"),("2022/10","Zell am See"),("2022/12","Klosterneuburg"),("2023/04","Barcelona"),("2023/07","Südtirol"),("2023/10","Zürich"),("2023/12","Klosterneuburg"),("2024/03","Santa Caterina"),("2024/06","Warsaw"),("2024/10","Genoa"),("2025/01","Zell am See"),("2025/03","Zürich"),("2025/07","Zell am See"),("2026/01","Zell am See"),("2026/04","Remote"),("2026/10","Zürich")]
assert len(EV)==30
PX=json.load(open('/root/stage/mag2/lockaway_px.json'))
O=V.O
T0,DT=15.25,0.03
R=V.R
R['lockaway_f']=dict(total=25.6,
 caps=[(.3,'2019: neural network.'),(1.5,'2026: agent system.'),(2.6,'Same 5 steps.'),(3.2,'30 times.'),(3.9,''),(15.3,'30 places. 8 years.'),(17.1,'')],
 bg=[(0,'p')],
 el=[('a0','lm',260,'Q1 2019 · EARLY ADOPTER',0,3.9,'pop'),('a1','hk',320,'Build a<br>neural network',0,3.9,'pop'),
 ('a2','lm',660,'Q3 2026 · EARLY ADOPTER',1.2,3.9,'pop'),('a3','hk',720,'Run an agent<br>operating system'+O,1.3,3.9,'pop'),
 ('a4','b',1040,'Same 5-step schedule.<br>30 times in 8 years.',2.4,3.9,'up'),
 ('b0','lm',260,'THE LOCK-AWAY SCHEDULE · EVERY QUARTER',4.0,12.1,'wipe'),
 ('t0','b,M',330,'1  Draft together',4.3,12.1,'up'),('u0','ds,M',430,'Say your goals out loud first.',4.55,12.1,'up'),
 ('t1','b,M',525,'2  Both write the OKRs',5.7,12.1,'up'),('u1','ds,M',625,'3-7 objectives, 3-7 key results',5.95,12.1,'up'),
 ('t2','b,M',720,'3  One line: your why',7.1,12.1,'up'),('u2','ds,M',820,'Why does it matter to you?',7.35,12.1,'up'),
 ('t3','b,M',915,'4  Archive them',8.5,12.1,'up'),('u3','ds,M',1015,'In 3 years, read your own path.',8.75,12.1,'up'),
 ('t4','b,M',1110,'5  Keep the template',9.9,12.1,'up'),('u4','ds,M',1210,'Next quarter starts in 20 minutes.',10.15,12.1,'up'),
 ('c0','lm',260,'THEN, EVERY 1-2 WEEKS · 5 MIN',12.2,15.1,'wipe'),
 ('w1','ti2',330,'Done?',12.4,15.1,'pop'),('w2','ti2',530,'Stuck?',13.1,15.1,'pop'),('w3','ti2',730,'Change?',13.8,15.1,'pop'),
 ('m0','lm',250,'30 PLACES · 8 YEARS · SAME SCHEDULE',15.2,17.1,'wipe'),
 ('d0','lm',260,'SAVE THIS · THE SCHEDULE',17.3,99,'wipe'),
 ('v0','b,M',330,'1  Draft together',17.5,99,'up'),
 ('v1','b,M',425,'2  Both write the OKRs',17.9,99,'up'),
 ('v2','b,M',520,'3  One line: your why',18.3,99,'up'),
 ('v3','b,M',615,'4  Archive them',18.7,99,'up'),
 ('v4','b,M',710,'5  Keep the template',19.1,99,'up'),
 ('e0','lm',845,'EVERY 1-2 WEEKS · 5 MIN',19.6,99,'wipe'),('e1','b,M',885,'Done? Stuck? Change?',19.7,99,'up'),
 ('f1','b',1040,'Send it to the friend<br>you would lock<br>yourself away with.',21.0,99,'up'),
 ('g0','lm',1410,'NUMBER 31 IS YOURS',24.0,99,'wipe')],
 draw="""
var EV=%s,PX=%s,T0=%s,DT=%s,MY=300;
var IMG=new Image();IMG.src='file:///root/stage/mag2/lockaway_map.png';
function dot31(i,t,st,col){var u=Math.max(.01,Math.min(1.1,bo((t-st)/.3)));g.fillStyle=col||'#1C1A17';g.beginPath();g.arc(100+i*29.6,1480,11*u,0,6.2832);g.fill()}
function draw(t){g.clearRect(0,0,1080,1920);
 if(t>=15.2&&t<17.1){
   g.save();g.drawImage(IMG,0,MY);
   g.strokeStyle='#1C1A17';g.lineWidth=4;g.beginPath();g.moveTo(0,MY);g.lineTo(1080,MY);g.moveTo(0,MY+800);g.lineTo(1080,MY+800);g.stroke();
   var n=0,last=null;
   for(var i=0;i<EV.length;i++){var st=T0+i*DT;if(t<st)break;n=i+1;last=[i,EV[i][1],st]}
   var done={};
   for(var i=EV.length-1;i>=0;i--){var pl=EV[i][1],st=T0+i*DT;if(done[pl]||t<st||!PX[pl])continue;done[pl]=1;
    var c=0;for(var j=0;j<=i;j++)if(EV[j][1]==pl)c++;
    var u=Math.max(.01,bo((t-st)/.3)),r=(10+c*4.2)*u,x=PX[pl][0],y=MY+PX[pl][1];
    g.save();g.fillStyle='#1C1A17';g.beginPath();g.arc(x,y,r,0,6.2832);g.fill();g.lineWidth=3;g.strokeStyle='#FAF8F4';g.stroke();g.restore()}
   g.fillStyle='#1C1A17';g.textAlign='left';
   if(last){g.font='500 48px M';g.fillText(EV[last[0]][0]+'  '+EV[last[0]][1],80,MY+800+66);}
   g.font='800 128px G';g.fillText(String(n),80,MY+800+178);var w=g.measureText(String(n)).width;g.font='500 40px M';g.fillText('of 30',80+w+22,MY+800+178);
   g.restore();
 } else if(t>=17.2){
  var u=Math.max(0,(t-20.4)/.6);if(t>20.4){bookmark(900,255+(1-Math.min(1,u))*-120,.8*Math.max(.01,bo(u)),1,'#D64E12')}
  if(t>=22.3){for(var i=0;i<30;i++){var st=22.3+i*.03;if(t>=st)dot31(i,t,st)}}
  if(t>=24.0)dot31(30,t,24.0,'#D64E12');
 }
}
function frame(t){document.getElementById('bg').style.background='#FAF8F4';document.getElementById('cap').style.color='#1C1A17';draw(t)}
""" % (json.dumps(EV,ensure_ascii=False),json.dumps(PX,ensure_ascii=False),T0,DT))
if __name__=='__main__':
    if sys.argv[1]=='shots': V.run('lockaway_f','shots',[float(x) for x in sys.argv[2].split(',')])
    else: V.run('lockaway_f','all')

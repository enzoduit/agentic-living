import sys, json
sys.path.insert(0,'.')
import reels_v2 as V
EV=[("2018/12","St. Gallen"),("2019/04","Klosterneuburg"),("2019/07","St. Gallen"),("2019/10","Innsbruck"),("2020/01","Remote"),("2020/04","Klosterneuburg"),("2020/08","Bregenz"),("2020/10","Kufstein"),("2020/12","Klosterneuburg"),("2021/04","Remote"),("2021/08","Soča"),("2021/10","Zürich"),("2021/12","Zell am See"),("2022/04","Rome"),("2022/07","Berlin"),("2022/10","Zell am See"),("2022/12","Klosterneuburg"),("2023/04","Barcelona"),("2023/07","Südtirol"),("2023/10","Zürich"),("2023/12","Klosterneuburg"),("2024/03","Santa Caterina"),("2024/06","Warsaw"),("2024/10","Genoa"),("2025/01","Zell am See"),("2025/03","Zürich"),("2025/07","Zell am See"),("2026/01","Zell am See"),("2026/04","Remote"),("2026/10","Zürich")]
assert len(EV)==30
PX=json.load(open('/root/stage/mag2/lockaway_px.json'))
O=V.O
T0,DT=0.35,0.19
R=V.R
R['lockaway']=dict(total=25.5,
 caps=[(.2,'30 times in 8 years'),(1.8,'with my best friend.'),(3.4,'2 to 3 days. Offline.'),(5.0,'Only our goals.'),(6.5,'Same ritual.'),
  (8.8,'2019: my first page.'),(11.4,'2026: this quarter.'),(13.9,'Small steps. Every quarter.'),
  (16.0,'Save the schedule.'),(19.6,'One friend.'),(21.8,'Same page. Every quarter.'),(23.8,'Lock yourselves away.')],
 bg=[(0,'p'),(8.2,'i'),(15.7,'p')],
 el=[('l1','lm',250,'LOCK-AWAYS · DEC 2018 TO OCT 2026',.1,8.1,'wipe'),
 ('l2','lm,w',250,'THE PROOF · ONE OBJECTIVE',8.4,15.6,'wipe'),
 ('q1','hk,w,L',340,'Same objective'+O,8.6,15.6,'wipe'),
 ('a1','lm,w,L',590,'EARLY ADOPTER · Q1 2019',9.6,15.6,'up'),
 ('a2','mn,w,L',650,'Buy 1 piece of emerging<br>tech. Build a neural<br>network on test data.<br>Take the MIT deep<br>learning course.',10.0,15.6,'up'),
 ('b1','lm,w,L',1060,'EARLY ADOPTER · Q3 2026',11.8,15.6,'up'),
 ('b2','mn,w,L',1120,'Standardized OpenClaw<br>agent operating system.',12.2,15.6,'up'),
 ('l3','lm',170,'SAVE THIS',16.0,99,'wipe'),('s1','b,L',320,'The lock-away<br>schedule'+O,16.2,99,'up'),
 ('r0','lm,L',620,'EVERY QUARTER · 2-3 DAYS OFFLINE',17.0,99,'up'),
 ('r1','mn,L',680,'1  Draft with your friend',17.4,99,'up'),('r2','mn,L',745,'2  Final OKRs, both write',17.8,99,'up'),('r3','mn,L',810,'3  One line: your why',18.2,99,'up'),('r4','mn,L',875,'4  Archive it',18.6,99,'up'),('r5','mn,L',940,'5  Keep the template',19.0,99,'up'),
 ('w0','lm,L',1060,'EVERY 1-2 WEEKS · 5 MIN',20.2,99,'up'),('w1','mn,L',1120,'Done? Stuck? Change?',20.6,99,'up')],
 draw="""
var EV=%s,PX=%s,T0=%s,DT=%s,MY=330;
var IMG=new Image();IMG.src='file:///root/stage/mag2/lockaway_map.png';
function draw(t){g.clearRect(0,0,1080,1920);
 if(t<8.2){
  var fade=t>=8.0?ease((t-8.0)/.2):0;
   g.save();g.globalAlpha=1-fade;g.drawImage(IMG,0,MY);
   g.strokeStyle='#1C1A17';g.lineWidth=4;g.beginPath();g.moveTo(0,MY);g.lineTo(1080,MY);g.moveTo(0,MY+800);g.lineTo(1080,MY+800);g.stroke();
   var n=0,last=null;
   for(var i=0;i<EV.length;i++){var st=T0+i*DT;if(t<st)break;n=i+1;last=[i,EV[i][1],st]}
   var done={};
   for(var i=EV.length-1;i>=0;i--){var pl=EV[i][1],st=T0+i*DT;if(done[pl]||t<st||!PX[pl])continue;done[pl]=1;
    var c=0;for(var j=0;j<=i;j++)if(EV[j][1]==pl)c++;
    var u=Math.max(.01,bo((t-st)/.4)),r=(10+c*4.2)*u,x=PX[pl][0],y=MY+PX[pl][1];
    g.save();g.fillStyle='#1C1A17';g.beginPath();g.arc(x,y,r,0,6.2832);g.fill();g.lineWidth=3;g.strokeStyle='#FAF8F4';g.stroke();
    if(t-st<.5){var w=ease((t-st)/.5);g.globalAlpha=(1-w)*.7;g.strokeStyle='#1C1A17';g.lineWidth=4;g.beginPath();g.arc(x,y,r+8+w*46,0,6.2832);g.stroke()}
    g.restore()}
   g.fillStyle='#1C1A17';g.textAlign='left';
   if(last){g.font='500 48px M';g.fillText(EV[last[0]][0]+'  '+EV[last[0]][1],80,MY+800+66);}
   g.font='800 128px G';g.fillText(String(n),80,MY+800+178);var w=g.measureText(String(n)).width;g.font='500 40px M';g.fillText('of 30',80+w+22,MY+800+178);
   g.restore();
 } else if(t>=15.7){
  var a=pcard(80,270,920,1010,16.0,t,'#FFFFFF','#1C1A17');
  var u=Math.max(0,(t-16.4)/.6);if(t>16.4){bookmark(850,220+(1-Math.min(1,u))*-120,1.0*Math.max(.01,bo(u)),1,'#D64E12')}
 }
}
function frame(t){var bg='p';BG.forEach(function(s){if(t>=s[0])bg=s[1]});document.getElementById('bg').style.background=bg=='i'?'#1C1A17':'#FAF8F4';
 document.getElementById('cap').style.color=bg=='i'?'#FAF8F4':'#1C1A17';draw(t)}
""" % (json.dumps(EV,ensure_ascii=False),json.dumps(PX,ensure_ascii=False),T0,DT))
if __name__=='__main__':
    if sys.argv[1]=='shots': V.run('lockaway','shots',[float(x) for x in sys.argv[2].split(',')])
    else: V.run('lockaway','all')

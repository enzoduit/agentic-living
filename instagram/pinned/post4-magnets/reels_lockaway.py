import sys, json
sys.path.insert(0,'.')
import reels_v2 as V
EV=[("2018/12","St. Gallen"),("2019/04","Klosterneuburg"),("2019/07","St. Gallen"),("2019/10","Innsbruck"),("2020/01","Remote"),("2020/04","Klosterneuburg"),("2020/08","Bregenz"),("2020/10","Kufstein"),("2020/12","Klosterneuburg"),("2021/04","Remote"),("2021/08","Soča"),("2021/10","Zürich"),("2021/12","Zell am See"),("2022/04","Rome"),("2022/07","Berlin"),("2022/10","Zell am See"),("2022/12","Klosterneuburg"),("2023/04","Barcelona"),("2023/07","Südtirol"),("2023/10","Zürich"),("2023/12","Klosterneuburg"),("2024/03","Santa Caterina"),("2024/06","Warsaw"),("2024/10","Genoa"),("2025/01","Zell am See"),("2025/03","Zürich"),("2025/07","Zell am See"),("2026/01","Zell am See"),("2026/04","Remote"),("2026/10","Zürich")]
assert len(EV)==30
PX=json.load(open('/root/stage/mag2/lockaway_px.json'))
O=V.O
T0,DT=0.35,0.38
R=V.R
R['lockaway']=dict(total=28.0,
 caps=[(.2,'30 times in 8 years'),(1.9,'my best friend and I'),(3.2,'locked ourselves away.'),(4.8,'2 to 3 days. Offline.'),(6.4,'Only our goals.'),(8.0,'Eight years.'),(9.6,'Same friend.'),(11.2,'Same ritual.'),(13.4,'January 2025.'),(14.8,'Zell am See.'),(16.1,'The 10-year plan'),(17.0,'starts here.'),(20.2,'Here is the kit.'),(21.7,'Five steps.'),(23.0,'Save it.'),(24.2,'Take one friend.'),(25.8,'Lock yourselves away.')],
 bg=[(0,'p'),(17.8,'i'),(22.7,'p')],
 el=[('l1','lm',250,'LOCK-AWAYS · DEC 2018 TO OCT 2026',.1,17.7,'wipe'),
 ('l2','lm,w',250,'THE KIT · FIVE STEPS',17.9,22.6,'wipe'),
 ('q1','hk,w,L',420,'It changed<br>everything'+O,18.0,20.1,'wipe'),
 ('k1','pr,w,L',420,'1  DRAFT',20.3,22.6,'up'),('k2','pr,w,L',540,'2  FINAL OKRS',20.7,22.6,'up'),('k3','pr,w,L',660,'3  INTRO',21.1,22.6,'up'),('k4','pr,w,L',780,'4  ARCHIVE',21.5,22.6,'up'),('k5','pr,w,L',900,'5  TEMPLATE',21.9,22.6,'up'),
 ('s0','lm',250,'SAVE THIS',22.9,99,'wipe'),('s1','b,L',470,'The lock-away<br>kit'+O,23.1,99,'up'),
 ('s2','mn,L',790,'1  Draft  2  Final OKRs<br>3  Intro  4  Archive<br>5  Template',23.9,99,'up'),('s3','mn,L',1030,'agentic-living.com',25.4,99,'up')],
 draw="""
var EV=%s,PX=%s,T0=%s,DT=%s,MY=330;
var IMG=new Image();IMG.src='file:///root/stage/mag2/lockaway_map.png';
function draw(t){g.clearRect(0,0,1080,1920);
 if(t<22.7){
  var dim=t>=13.2&&t<17.8?ease((t-13.2)/.5)*.78:0, fade=t>=17.6?ease((t-17.6)/.3):0;
  if(t<17.8){
   g.save();g.globalAlpha=1-fade;g.drawImage(IMG,0,MY);g.fillStyle='rgba(250,248,244,'+(0.0+dim*.8)+')';g.fillRect(0,MY,1080,800);
   g.strokeStyle='#1C1A17';g.lineWidth=4;g.beginPath();g.moveTo(0,MY);g.lineTo(1080,MY);g.moveTo(0,MY+800);g.lineTo(1080,MY+800);g.stroke();
   // dots
   var cnt={},n=0,last=null;
   for(var i=0;i<EV.length;i++){var st=T0+i*DT;if(t<st)break;n=i+1;var pl=EV[i][1];cnt[pl]=(cnt[pl]||0)+1;last=[i,pl,st]}
   var done={};
   for(var i=EV.length-1;i>=0;i--){var pl=EV[i][1],st=T0+i*DT;if(done[pl]||t<st||!PX[pl])continue;done[pl]=1;
    var c=0;for(var j=0;j<=i;j++)if(EV[j][1]==pl)c++;
    var u=Math.max(.01,bo((t-st)/.4)),r=(10+c*4.2)*u,x=PX[pl][0],y=MY+PX[pl][1];
    var isZ=(pl=='Zell am See'),al=1;if(dim>0&&!isZ)al=1-dim*.8;
    g.save();g.globalAlpha=al;g.fillStyle='#1C1A17';g.beginPath();g.arc(x,y,r,0,6.2832);g.fill();g.lineWidth=3;g.strokeStyle='#FAF8F4';g.stroke();
    if(t-st<.5){var w=ease((t-st)/.5);g.globalAlpha=(1-w)*.7;g.strokeStyle='#1C1A17';g.lineWidth=4;g.beginPath();g.arc(x,y,r+8+w*46,0,6.2832);g.stroke()}
    g.restore()}
   if(dim>0){var zx=PX['Zell am See'][0],zy=MY+PX['Zell am See'][1],p=(t*1.3)%%1;g.save();g.strokeStyle='#D64E12';g.lineWidth=7;g.globalAlpha=Math.min(1,(t-13.2)/.4)*.95;g.beginPath();g.arc(zx,zy,34,0,6.2832);g.stroke();g.globalAlpha*=1-p;g.beginPath();g.arc(zx,zy,34+p*60,0,6.2832);g.stroke();
    g.globalAlpha=Math.min(1,(t-13.4)/.4);g.fillStyle='#1C1A17';g.font='600 46px G';g.textAlign='right';g.fillText('Zell am See, Jan 2025',zx-48,zy-30);g.restore()}
   // date + place + counter
   g.save();g.globalAlpha=1-fade;g.fillStyle='#1C1A17';g.textAlign='left';
   if(last&&t<13.2){g.font='500 48px M';g.fillText(EV[last[0]][0]+'  '+EV[last[0]][1],80,MY+800+66);}
   if(t>=13.2){g.font='500 48px M';g.fillText('2025/01  start of the 10-year plan',80,MY+800+66)}
   g.textAlign='left';g.font='800 128px G';g.fillText(String(n),80,MY+800+178);var w=g.measureText(String(n)).width;g.font='500 40px M';g.fillText('of 30',80+w+22,MY+800+178);
   g.restore();
  }
 } else {
  var a=pcard(80,380,920,780,22.9,t,'#FFFFFF','#1C1A17');
  var u=Math.max(0,(t-23.3)/.6);if(t>23.3){bookmark(850,330+(1-Math.min(1,u))*-120,1.0*Math.max(.01,bo(u)),1,'#D64E12')}
 }
}
function frame(t){var bg='p';BG.forEach(function(s){if(t>=s[0])bg=s[1]});document.getElementById('bg').style.background=bg=='i'?'#1C1A17':'#FAF8F4';
 document.getElementById('cap').style.color=bg=='i'?'#FAF8F4':'#1C1A17';draw(t)}
""" % (json.dumps(EV,ensure_ascii=False),json.dumps(PX,ensure_ascii=False),T0,DT))
if __name__=='__main__':
    if sys.argv[1]=='shots': V.run('lockaway','shots',[float(x) for x in sys.argv[2].split(',')])
    else: V.run('lockaway','all')

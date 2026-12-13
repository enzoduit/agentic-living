import json
# (name, lat, lon, count, label side, note)  coordinates: city centers; Soca and Suedtirol approximate
P=[("St. Gallen · Bregenz",47.46,9.56,3,"tl"),("Klosterneuburg",48.3053,16.3250,5,"bottom"),("Innsbruck",47.2692,11.4041,1,"bl"),
("Kufstein",47.5833,12.1667,1,"top"),("Soča valley",46.35,13.58,1,"bottom"),
("Zürich · Zollikon",47.36,8.56,4,"left"),("Zell am See",47.3250,12.7956,5,"right"),("Südtirol",46.75,11.25,1,"bottom"),
("Rome",41.90,12.50,1,"right"),("Berlin",52.52,13.40,1,"right"),("Barcelona",41.39,2.17,1,"top"),("Genoa",44.41,8.93,1,"left"),("Warsaw",52.23,21.01,1,"left"),("Santa Caterina",40.14,17.99,1,"left")]
html='''<!doctype html><html><head><meta charset=utf-8>
<link rel=stylesheet href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"><script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
@font-face{font-family:G;src:url(file:///root/.fonts/EBGaramond-VF.ttf)}
@font-face{font-family:M;src:url(file:///root/.fonts/JetBrainsMono-Medium.ttf)}
*{margin:0;box-sizing:border-box}body{width:1080px;background:#FAF8F4;color:#1C1A17;font-family:G;padding:56px 0 0}
h1{font-size:110px;line-height:.95;font-weight:700;padding:0 54px}.dot{color:#D64E12}
.s{font-size:36px;line-height:1.15;margin:18px 54px 28px}
#map{width:1080px;height:830px;background:#FAF8F4;border-top:3px solid #1C1A17;border-bottom:3px solid #1C1A17}
.leaflet-container{background:#FAF8F4;font-family:G}
.d{background:#1C1A17;color:#FAF8F4;border-radius:50%;font-family:M;font-size:15px;text-align:center;border:3px solid #FAF8F4}
.lb{font-size:25px;font-weight:600;white-space:nowrap;text-shadow:0 0 4px #FAF8F4,0 0 4px #FAF8F4,0 0 4px #FAF8F4,0 0 6px #FAF8F4}
.f{padding:22px 54px 0;font-size:31px;line-height:1.25}.f b{font-family:M;font-size:19px;font-weight:500;color:#6b665d;letter-spacing:.05em;margin-right:8px}
.m{font-family:M;font-size:18px;color:#6b665d;padding:14px 54px 40px}
.leaflet-control-container{display:none}.bw{filter:grayscale(1) contrast(.75) brightness(1.18)}
</style></head><body>
<h1>30 lock-aways<span class=dot>.</span></h1>
<div class=s>Mostly within a day's train ride. Dec 2018 to Oct 2026.</div>
<div id=map></div>
<div class=f><b>ALSO</b>Santa Caterina placed in Puglia (approx.)</div>
<div class=f style="padding-top:6px"><b>REMOTE</b>3 times</div>
<div class=m>SOURCE: ED'S LOCATION LIST · MAP © OPENSTREETMAP · DOT SIZE = TIMES · SOČA AND SÜDTIROL APPROXIMATE</div>
<script>
var map=L.map('map',{zoomControl:false,attributionControl:false,zoomSnap:0.05,zoomDelta:0.05,dragging:false});
map.setView([46.3,11.7],5.8);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:9,className:'bw'}).addTo(map);
var P=__P__;
P.forEach(function(p){var r=8+p[3]*3.2;
 L.marker([p[1],p[2]],{icon:L.divIcon({className:'',html:'<div class=d style="width:'+2*r+'px;height:'+2*r+'px;line-height:'+(2*r-6)+'px;margin:-'+r+'px 0 0 -'+r+'px">'+p[3]+'</div>',iconSize:[0,0]})}).addTo(map);
 var s=p[4],ox=0,oy=0,al='';
 var h='<div class=lb style="position:absolute;';
 if(s=='bottom')h+='left:-80px;width:160px;text-align:center;top:'+(r+2)+'px';
 if(s=='top')h+='left:-80px;width:160px;text-align:center;bottom:'+(r+2)+'px';
 if(s=='tl')h+='right:-6px;bottom:'+(r+2)+'px';
 if(s=='bl')h+='right:14px;top:'+(r+2)+'px';
 if(s=='left')h+='right:'+(r+4)+'px;top:-18px';
 if(s=='right')h+='left:'+(r+4)+'px;top:-18px';
 L.marker([p[1],p[2]],{icon:L.divIcon({className:'',html:h+'">'+p[0]+'</div>',iconSize:[0,0]})}).addTo(map);
});
</script></body></html>'''.replace('__P__',json.dumps(P))
open('lock-away-geo.html','w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1200}); pg.goto('file:///root/.openclaw/workspace/agentic-living/strategy/lock-away-geo.html',wait_until='networkidle'); pg.wait_for_timeout(2500)
    pg.screenshot(path='lock-away-geo-2026-12-13.png',full_page=True); b.close()

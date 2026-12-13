import json
from playwright.sync_api import sync_playwright
PL={"St. Gallen":(47.4245,9.3767),"Klosterneuburg":(48.3053,16.3250),"Innsbruck":(47.2692,11.4041),"Bregenz":(47.5031,9.7471),"Kufstein":(47.5833,12.1667),
"Soča":(46.35,13.58),"Zürich":(47.36,8.56),"Zell am See":(47.3250,12.7956),"Rome":(41.90,12.50),"Berlin":(52.52,13.40),"Barcelona":(41.39,2.17),
"Südtirol":(46.75,11.25),"Warsaw":(52.23,21.01),"Genoa":(44.41,8.93),"Santa Caterina":(40.14,17.99)}
html='''<!doctype html><html><head><meta charset=utf-8><link rel=stylesheet href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"><script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>*{margin:0}body{background:#FAF8F4}#map{width:1080px;height:800px;background:#FAF8F4}.bw{filter:grayscale(1) contrast(.7) brightness(1.22)}.leaflet-control-container{display:none}</style></head><body><div id=map></div><script>
var map=L.map('map',{zoomControl:false,attributionControl:false,zoomSnap:0.05,dragging:false});map.setView([46.3,11.7],5.8);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:9,className:'bw'}).addTo(map);
var PL=__PL__;window.PX={};for(var k in PL){var p=map.latLngToContainerPoint(PL[k]);window.PX[k]=[p.x,p.y]}
</script></body></html>'''.replace('__PL__',json.dumps(PL))
open('/root/stage/mag2/lockaway_bg.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':800}); pg.goto('file:///root/stage/mag2/lockaway_bg.html',wait_until='networkidle'); pg.wait_for_timeout(3000)
    px=pg.evaluate('window.PX'); json.dump(px,open('/root/stage/mag2/lockaway_px.json','w'),ensure_ascii=False)
    pg.locator('#map').screenshot(path='/root/stage/mag2/lockaway_map.png'); b.close()
print(px)

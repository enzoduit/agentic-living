import asyncio,subprocess,sys
sys.argv=['x']
import laws8 as L
from laws8 import *
import shutil,os
P=L.P
# reuse window frames + base from v7 render (window unchanged)
for d in ('fr_laws8w',):
    if os.path.exists(P+'/v2/'+d): shutil.rmtree(P+'/v2/'+d)
shutil.copytree(P+'/v2/fr_laws7w',P+'/v2/fr_laws8w',copy_function=os.link)
asyncio.run(L.caps(L.t.items,L.TOTAL,P+'/v2/fr_laws8c'))
out=P+'/v2/laws8.mp4'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',P+'/v2/laws7_base.mp4','-framerate','30','-i',P+'/v2/fr_laws8w/%05d.png','-framerate','30','-i',P+'/v2/fr_laws8c/%05d.png','-filter_complex',f'[0:v][1:v]overlay=0:{L.WY}[a];[a][2:v]overlay=0:0:shortest=1[v]','-map','[v]','-t',str(L.TOTAL),'-c:v','libx264','-preset','slow','-crf','20','-pix_fmt','yuv420p','-an','-movflags','+faststart',out],check=True)
print('ok')

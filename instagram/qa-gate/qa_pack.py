#!/usr/bin/env python3
"""Build a blind QA pack for a reel. Usage: qa_pack.py reel.mp4 voice_and_caption.md [outdir]
The pack contains frames, contact sheets, meta.json, audio_and_caption.md. No author notes."""
import sys, os, json, subprocess, shutil
from PIL import Image, ImageDraw
mp4, txt = sys.argv[1], sys.argv[2]
out = sys.argv[3] if len(sys.argv)>3 else '/root/.openclaw/workspace/tmp/qa_pack_'+os.path.basename(mp4).rsplit('.',1)[0]
shutil.rmtree(out, ignore_errors=True); os.makedirs(out+'/frames')
pr = json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration:stream=width,height,codec_type','-of','json',mp4]))
dur = float(pr['format']['duration'])
ts = [0,0.5,1,1.5,2,2.5,3]; t=4.5
while t<dur-0.2: ts.append(round(t,1)); t+=1.5
ts.append(round(dur-0.1,1))
files=[]
for t in ts:
    f=f'{out}/frames/t{t:05.1f}s.png'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i',mp4,'-frames:v','1','-vf','scale=540:-2',f],check=True)
    files.append((t,f))
def sheet(items,name):
    W=Image.new('RGB',(270*len(items),480+24),'white'); d=ImageDraw.Draw(W)
    for i,(t,f) in enumerate(items):
        W.paste(Image.open(f).resize((270,480)),(i*270,24)); d.text((i*270+6,6),f't={t}s',fill='black')
    W.save(f'{out}/frames/{name}')
sheet(files[:7],'sheet_hook_0-3s.png')
rest=files[7:]
for k in range(0,len(rest),6): sheet(rest[k:k+6],f'sheet_rest_{k//6+1}.png')
sc=subprocess.run(['ffmpeg','-i',mp4,'-vf',"select='gt(scene,0.15)',showinfo",'-f','null','-'],capture_output=True,text=True).stderr.count('pts_time')
has_audio=any(s.get('codec_type')=='audio' for s in pr['streams'])
json.dump({'duration_s':dur,'size':f"{pr['streams'][0]['width']}x{pr['streams'][0]['height']}",'scene_changes_detected':sc,'has_audio_track':has_audio},open(out+'/meta.json','w'),indent=1)
shutil.copy(txt,out+'/audio_and_caption.md'); shutil.copy(os.path.dirname(os.path.abspath(__file__))+'/REEL_QA_GUIDELINES.md',out+'/REEL_QA_GUIDELINES.md')
print(out)

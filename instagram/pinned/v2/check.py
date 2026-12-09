import sys,glob,hashlib,os
from PIL import Image
import numpy as np
name=sys.argv[1]
fs=sorted(glob.glob(f'fr_{name}/*.png'))
cache={}
foot_hashes=set(); blank_run=0; worst=0; blank_frames=[]; empty=0
prevkey=None
rows=[]
for i,f in enumerate(fs):
    key=os.stat(f).st_ino
    if key in cache: r=cache[key]
    else:
        a=np.asarray(Image.open(f).convert('L'))
        foot=a[1700:1860,60:1020]
        fh=hashlib.md5(foot.tobytes()).hexdigest()
        ink=int((a[560:1620,:]<150).sum())
        r=(fh,ink); cache[key]=r
    rows.append(r)
fh_set={r[0] for r in rows}
print(name,'frames',len(fs),'unique-states',len(cache),'footer distinct hashes',len(fh_set))
# near blank: no ink pixels in content area (hairline is light so not counted)
run=0;best=0;best_at=0
for i,r in enumerate(rows):
    if r[1]<200: run+=1
    else:
        if run>best: best=run;best_at=i-run
        run=0
if run>best: best=run;best_at=len(rows)-run
runs=[];run=0
for i,r in enumerate(rows+[(0,999)]):
    if r[1]<200: run+=1
    else:
        if run: runs.append((i-run,run))
        run=0
print('near-blank runs (start s, length s):',[(round(a/30,2),round(b/30,2)) for a,b in runs if b>=3])
print('longest near-blank run: %.2fs starting %.2fs'%(best/30,best_at/30))

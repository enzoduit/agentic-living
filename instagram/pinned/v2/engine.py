"""Shared engine for pinned videos v2. Persistent footer, persistent hairline, soft-edge wipes, no blank frames.
Spec = list of items. Renders PNG frames (dedup identical states), encodes H.264."""
import asyncio, os, json, subprocess, shutil, sys, hashlib
from playwright.async_api import async_playwright
P='/root/.openclaw/workspace/agentic-living/instagram/pinned'
loopjs=open(P+'/loop.js').read()
FPS=30
W,H=1080,1920
CSS="""
@font-face{font-family:G;src:url(../EBGaramond-VF.ttf);font-weight:400 800}
@font-face{font-family:M;src:url(../JetBrainsMono-Medium.ttf)}
*{margin:0;box-sizing:border-box}
html,body{background:#FAF8F4}
body{width:1080px;height:1920px;color:#1C1A17;font-family:G,serif;position:relative;overflow:hidden}
#stage{position:absolute;left:0;top:0;width:1080px;height:1920px}
body.cover{height:1440px}
body.cover #stage{transform:translateY(-250px)}
.it{position:absolute;left:96px;width:888px;white-space:nowrap}
.ln{font-weight:500;letter-spacing:-.015em;padding:.16em 0 .3em;margin:-.16em 0 -.3em;box-sizing:content-box}
.m{font-family:M;letter-spacing:.03em}
.eb{font-family:M;font-size:28px;letter-spacing:.06em;opacity:.7}
.o{color:#D64E12}
.hair{height:2px;background:#B8C8D4;transform-origin:left}
.foot{position:absolute;left:96px;right:96px;bottom:110px;display:flex;align-items:center;gap:14px;will-change:transform;transform:translateZ(0);isolation:isolate}
body.cover .foot{bottom:80px}
.wm{font-family:G;font-weight:500;font-size:34px;color:#1C1A17;opacity:.6}
"""
JS="""
const SPEC=%SPEC%;
const ease=x=>{x=Math.min(1,Math.max(0,x));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const st=document.getElementById('stage');
SPEC.forEach((it,i)=>{
  const d=document.createElement('div');d.className='it';d.id='i'+i;d.style.top=it.top+'px';
  if(it.k==='line'){d.classList.add('ln');d.style.fontSize=it.size+'px';d.style.lineHeight=it.lh+'px';d.innerHTML=it.html;if(it.mono)d.classList.add('m');if(it.op)d.style.opacity=it.op}
  else if(it.k==='sys'){d.classList.add(it.cls||'m');d.style.fontSize=it.size+'px';if(it.op)d.style.opacity=it.op;d.innerHTML=it.html}
  else if(it.k==='type'){d.classList.add('m');d.style.fontSize=it.size+'px';d.innerHTML=[...it.html].map(c=>"<span style='opacity:0'>"+(c===' '?'&nbsp;':c)+"</span>").join('')}
  else if(it.k==='hair'){d.classList.add('hair');if(it.w)d.style.width=it.w+'px'}
  else if(it.k==='pulse'){d.innerHTML="<svg width=888 height=140 viewBox='0 0 888 140' style='display:block'><line x1=0 y1=100 x2=888 y2=100 stroke='#B8C8D4' stroke-width=2 /><polyline points='0,100 80,100 130,100 160,88 190,30 210,120 230,88 300,80 380,72 460,65 560,60 660,58 788,56 888,56' stroke='#1C1A17' stroke-width=3 fill=none stroke-dasharray=1000 stroke-dashoffset=1000 /></svg>"}
  else if(it.k==='mark'){d.innerHTML="<canvas width=210 height=180 style='width:140px;height:120px;display:block'></canvas>"}
  st.appendChild(d);it.el=d;
});
document.querySelectorAll('.fm').forEach(c=>ALLoop.draw(c,'mark','ink',0,{still:true}));
function prog(it,t){
  const dur=it.dur||.8,ed=it.edur||.5;
  if(t<it.t0)return 0;
  if(t<it.t0+dur)return ease((t-it.t0)/dur);
  if(it.t1==null||t<it.t1)return 1;
  if(t<it.t1+ed){const x=(t-it.t1)/ed;return 1-x*x;}
  return 0;
}
function setT(t){
  let sig='';
  SPEC.forEach(it=>{
    const e=it.el;let p;
    if(it.k==='line'){
      p=prog(it,t);p=Math.round(p*2000)/2000;sig+=p+',';
      if(p<=0){e.style.visibility='hidden'}
      else{e.style.visibility='visible';
        if(p>=1){e.style.webkitMaskImage='none';e.style.maskImage='none'}
        else{const q=p*118,g='linear-gradient(90deg,#000 '+(q-18).toFixed(2)+'%,transparent '+q.toFixed(2)+'%)';e.style.webkitMaskImage=g;e.style.maskImage=g}}
    }else if(it.k==='hair'){
      p=prog(it,t);p=Math.round(p*2000)/2000;sig+=p+',';
      e.style.visibility=p>0?'visible':'hidden';e.style.transform='scaleX('+p+')';
    }else if(it.k==='sys'){
      const on=t>=it.t0&&(it.t1==null||t<it.t1);sig+=(on?1:0)+',';e.style.visibility=on?'visible':'hidden';
    }else if(it.k==='type'){
      const n=Math.floor(Math.max(0,t-it.t0)*it.cps),on=(it.t1==null||t<it.t1);sig+=(on?n:-1)+',';
      [...e.children].forEach((c,j)=>{c.style.opacity=(on&&j<n)?1:0});
    }else if(it.k==='pulse'){
      const on=t>=it.t0&&(it.t1==null||t<it.t1+(it.edur||.5));
      const dr=ease((t-it.t0)/(it.dur||2.4));
      const op=(it.t1!=null&&t>=it.t1)?Math.max(0,1-(t-it.t1)/(it.edur||.5)):1;
      sig+=(on?Math.round(dr*2000)+'/'+op.toFixed(3):'x')+',';
      e.style.visibility=on?'visible':'hidden';e.style.opacity=op;
      e.querySelector('polyline').style.strokeDashoffset=1000*(1-dr);
    }else if(it.k==='mark'){
      const u=Math.min(it.umax,Math.max(0,(t-it.t0)/it.sec));const on=t>=it.t0;
      sig+=(on?Math.round(u*3000):-1)+',';e.style.visibility=on?'visible':'hidden';
      if(on)ALLoop.draw(e.firstChild,'mark','ink',u,{loop:0});
    }
  });
  return sig;
}
function fit(){const bad=[];SPEC.forEach((it,i)=>{if(it.k==='line'){const e=it.el;if(e.scrollWidth>890)bad.push([it.html,e.scrollWidth])}});return bad}
"""
def build(spec, name):
    foot="<div class=foot><canvas class=fm width=64 height=56 style='width:64px;height:56px'></canvas><span class=wm>Agentic Living</span></div>"
    html=f"<html><meta charset=utf-8><style>{CSS}</style><body><div id=stage></div>{foot}<script>{loopjs}</script><script>{JS.replace('%SPEC%',json.dumps(spec))}</script></body></html>"
    path=f'{P}/v2/{name}.html'; open(path,'w').write(html); return path

class T:
    def __init__(s): s.items=[]
    def line(s,**k): s.items.append(dict(k='line',**k))
    def text(s,lines,top,size,t0,t1=None,lh=1.1,stagger=.38,dur=.8,estag=.06,edur=.5,mono=False,op=None):
        for i,l in enumerate(lines):
            s.line(html=l,top=top+i*size*lh,size=size,lh=round(size*lh,1),t0=round(t0+i*stagger,3),dur=dur,t1=None if t1 is None else round(t1+i*estag,3),edur=edur,mono=mono,op=op)
        return round(t0+(len(lines)-1)*stagger+dur,3)
    def sys(s,html,top,size,t0,t1=None,cls='m',op=None): s.items.append(dict(k='sys',html=html,top=top,size=size,t0=t0,t1=t1,cls=cls,op=op))
    def type(s,html,top,size,t0,cps,t1=None): s.items.append(dict(k='type',html=html,top=top,size=size,t0=t0,cps=cps,t1=t1))
    def hair(s,top,t0,t1=None,dur=.9,w=None,edur=.5): s.items.append(dict(k='hair',top=top,t0=t0,t1=t1,dur=dur,w=w,edur=edur))
    def pulse(s,top,t0,t1=None,dur=2.4): s.items.append(dict(k='pulse',top=top,t0=t0,t1=t1,dur=dur,edur=.5))
    def mark(s,top,t0,sec=6.4,umax=.72): s.items.append(dict(k='mark',top=top,t0=t0,sec=sec,umax=umax))

async def render(spec,name,total,cover_t,out_mp4,out_cover,shots=None):
    path=build(spec,name)
    fr=f'{P}/v2/fr_{name}'; shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':W,'height':H}); await pg.goto('file://'+path); await pg.wait_for_timeout(700)
        bad=await pg.evaluate('fit()')
        if bad: print('OVERFLOW',bad)
        if shots:
            for tt in shots:
                await pg.evaluate(f'setT({tt})'); await pg.screenshot(path=f'{P}/v2/{name}_chk_{tt}.png')
            await b.close(); return
        cp=await b.new_page(viewport={'width':W,'height':1440}); await cp.goto('file://'+path); await cp.wait_for_timeout(700)
        await cp.evaluate("document.body.classList.add('cover')"); await cp.evaluate(f'setT({cover_t})'); await cp.screenshot(path=out_cover); await cp.close()
        n=int(total*FPS)+1; prev=None; prevf=None; uniq=0
        for i in range(n):
            sig=await pg.evaluate(f'setT({i/FPS})'); f=f'{fr}/{i:05d}.png'
            if sig==prev: os.link(prevf,f)
            else: await pg.screenshot(path=f); prev=sig; prevf=f; uniq+=1
        await b.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{fr}/%05d.png','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',out_mp4],check=True)
    print(name,'frames',n,'unique',uniq,'dur',n/FPS)

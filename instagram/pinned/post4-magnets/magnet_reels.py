import sys, os, shutil, json
from playwright.sync_api import sync_playwright
FPS=30; HERE='/root/stage/mag'
O="<span class=o>.</span>"
# element: (id, cls, top, html, t0, t1)   scene: (start, bg)
REELS={
'judge':dict(total=30.0,scenes=[(0,'paper'),(6.5,'paper'),(13,'ink'),(20,'paper'),(25.5,'paper')],el=[
 ('l1','lm',250,'LAW 2 · FRICTION',.1,6.4),('t1','ti',296,'Friction.',.2,6.4),
 ('h1','hk',640,'Can you still<br>judge your<br>own work?',.8,6.4),
 ('l2','lm',250,'THE 10-MINUTE TEST',6.6,12.9),
 ('a1','b',420,'Ask your agent<br>to quiz you on<br>your own field.',6.9,10.2),
 ('a2','b',420,'You answer first.<br>No AI.',10.3,12.9),
 ('l3','lm,w',250,'COPY THIS PROMPT',13.1,19.9),
 ('p1','pr,w',420,'Ask me 5 hard<br>questions in<br>my field.<br>Wait for my<br>answer.<br>Then score me'+O,13.5,19.9),
 ('l4','lm',250,'WHY IT WORKS',20.1,25.4),
 ('q1','q dim',420,'When everything<br>gets easy,',20.4,25.4),('q2','q',420+2*121+30,'skills fade'+O,22.4,25.4),
 ('m1','mn',1200,'Once a month. Ten minutes.',23.6,25.4),
 ('e1','q',420,'Friction.',25.7,99),('e2','b',700,'Free prompt<br>pack in bio',26.6,99),('e3','mn',1100,'agentic-living.com',27.8,99)]),
'attention':dict(total=30.0,scenes=[(0,'paper'),(6.2,'paper'),(20,'ink'),(25.5,'paper')],el=[
 ('l1','lm',250,'LAW 1 · ATTENTION',.1,6.1),('t1','ti',296,'Attention.',.2,6.1),
 ('h1','hk',640,'Your agent should<br>cost you less<br>attention than<br>it saves'+O,.8,6.1),
 ('l2','lm',250,'THREE RULES FOR YOUR AGENT',6.4,19.9),
 ('r1','q',420,'1. Result first.',6.8,19.9),
 ('r2','q',640,'2. Max 3 decisions<br>at the end.',10.0,19.9),
 ('r3','q',960,'3. Readable<br>in 30 seconds.',13.8,19.9),
 ('m1','mn',1300,'rules from my own agent setup',16.5,19.9),
 ('l3','lm,w',250,'THE LAW',20.2,25.3),
 ('q1','q dim,w',420,'Human attention<br>is the only thing<br>that does not',20.5,25.3),('q2','q,w',420+3*121+30,'scale'+O,23.0,25.3),
 ('e1','q',420,'Attention.',25.7,99),('e2','b',700,'The full agent<br>rulebook is free.<br>Link in bio',26.6,99),('e3','mn',1230,'agentic-living.com',28.0,99)]),
'pair':dict(total=31.0,scenes=[(0,'paper'),(6.5,'paper'),(13.5,'ink'),(20.5,'paper'),(26,'paper')],el=[
 ('l1','lm',250,'LAW 3 · DIRECTION',.1,6.4),('t1','ti',296,'Direction.',.2,6.4),
 ('h1','hk',640,'Write your life<br>as news.<br>Ten years<br>from now'+O,.8,6.4),
 ('l2','lm',250,'STEP 1',6.7,13.4),
 ('a1','b',420,'Write the press<br>release of your<br>life, dated 2035.',7.0,13.4),
 ('l3','lm,w',250,'STEP 2',13.7,20.4),
 ('q1','q dim,w',420,'Now write the<br>leaked memo:',14.0,20.4),('q2','q,w',420+2*121+30,'what went<br>wrong?',16.6,20.4),
 ('l4','lm',250,'THEN',20.7,25.9),
 ('b1','b',420,'Dream first.<br>Then the leak'+O,21.0,25.9),
 ('m1','mn',1000,'Your agent interviews you<br>on both sides.',23.0,25.9),
 ('e1','q',420,'Direction.',26.2,99),('e2','b',700,'The 2035 pair,<br>free in bio',27.0,99),('e3','mn',1100,'agentic-living.com',28.3,99)]),
}
CSS="""@font-face{font-family:G;src:url(file:///root/.fonts/EBGaramond-VF.ttf);font-weight:400 800}@font-face{font-family:M;src:url(file:///root/.fonts/JetBrainsMono-Regular.ttf)}
*{margin:0;box-sizing:border-box}html,body{background:#FAF8F4}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:G;color:#1C1A17}
#bg{position:absolute;inset:0;background:#FAF8F4}
.e{position:absolute;left:80px;white-space:nowrap;visibility:hidden;padding:.16em 0 .3em;margin:-.16em 0 -.3em}
.lm{font-family:M;font-size:36px;letter-spacing:.08em;opacity:.7}
.ti{font-size:218px;font-weight:800;letter-spacing:-.025em;line-height:1}
.hk{font-size:118px;font-weight:700;line-height:1.1;letter-spacing:-.015em}
.b{font-size:92px;font-weight:600;line-height:1.14;letter-spacing:-.01em}
.q{font-size:106px;font-weight:600;line-height:1.14;letter-spacing:-.015em}
.pr{font-family:M;font-size:66px;line-height:1.3}
.mn{font-family:M;font-size:40px;letter-spacing:.03em;line-height:1.4}
.o{color:#D64E12}.dim{color:#8C877E}.w{color:#FAF8F4}.w.dim{color:#9a958c}"""
def page(R):
    els=''.join(f"<div class='e {c.replace(',',' ')}' id={i} style='top:{t}px'>{h}</div>" for i,c,t,h,a,b in R['el'])
    data=json.dumps([[i,a,b] for i,c,t,h,a,b in R['el']]); sc=json.dumps(R['scenes'])
    js="""var D=%s,SC=%s;function ease(x){x=Math.min(1,Math.max(0,x));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}
function show(id,t0,t1,t){var el=document.getElementById(id);
 if(t<t0||t>=t1+.3){el.style.visibility='hidden';return}
 el.style.visibility='visible';var p=ease((t-t0)/.7),o=1-ease((t-t1)/.3);el.style.opacity=o;
 if(p>=1){el.style.webkitMaskImage='none';return}
 var q=p*118;el.style.webkitMaskImage='linear-gradient(90deg,#000 '+(q-18).toFixed(2)+'%%,transparent '+q.toFixed(2)+'%%)'}
function setT(t){var bg='paper';SC.forEach(function(s){if(t>=s[0])bg=s[1]});document.getElementById('bg').style.background=bg=='ink'?'#1C1A17':'#FAF8F4';
 D.forEach(function(d){show(d[0],d[1],d[2],t)})}"""%(data,sc)
    p=f"{HERE}/{R['name']}.html"
    open(p,'w').write(f"<html><meta charset=utf-8><style>{CSS}</style><body><div id=bg></div>{els}<script>{js}</script></body></html>"); return p
def run(name,mode,ts=None):
    R=REELS[name]; R['name']=name; path=page(R)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
        pg.on('pageerror',lambda e:print('PAGEERR',e))
        pg.goto('file://'+path); pg.wait_for_timeout(800)
        if mode=='shots':
            for x in ts:
                pg.evaluate(f'setT({x})'); pg.screenshot(path=f'{HERE}/{name}_{x}.png')
        else:
            fr=f'{HERE}/{name}_fr'; shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
            for i in range(int(R['total']*FPS)+1):
                pg.evaluate(f'setT({i/FPS})'); pg.screenshot(path=f'{fr}/{i:05d}.png')
            print(name,'frames done')
        b.close()
if __name__=='__main__':
    if sys.argv[1]=='shots': run(sys.argv[2],'shots',[float(x) for x in sys.argv[3].split(',')])
    else:
        for n in sys.argv[2:]: run(n,'all')

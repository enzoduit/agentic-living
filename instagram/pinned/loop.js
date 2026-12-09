/* Agentic Living mark: the Cliff stroke, there and back. Half one is drawn, a pause, half two is drawn, hold, dissolve. Canvas only. */
window.ALLoop=(function(){
  var INK=[28,26,23],CLAY=[190,124,96],SLATE=[104,122,146],SAND=[176,150,108],TERRA=[198,98,58];
  function mix(a,b,t){t=Math.max(0,Math.min(1,t));return[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]}
  function rgba(c,a){return'rgba('+Math.round(c[0])+','+Math.round(c[1])+','+Math.round(c[2])+','+a+')'}
  function sm(x){x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)}
  function stops(S,x){x=Math.max(0,Math.min(1,x));for(var i=1;i<S.length;i++){if(x<=S[i][0]){var a=S[i-1],b=S[i],u=(x-a[0])/(b[0]-a[0]);return mix(a[1],b[1],sm(u))}}return S[S.length-1][1]}
  var FLOW=[[0,INK],[.2,INK],[.42,[96,66,52]],[.66,[190,118,88]],[.84,[160,102,78]],[1,INK]];
  var FLOWP=[[0,INK],[.18,INK],[.4,[116,70,52]],[.64,[212,108,62]],[.82,[176,96,62]],[1,INK]];
  function pal(s){return[[0,INK],[.18,INK],[.4,mix(INK,s,.42)],[.64,s],[.82,mix(s,INK,.18)],[1,INK]]}
  var STRONG=[[212,108,62],[66,98,190],[190,152,78],[118,150,176]];
  var CORE=[pal([212,108,62]),pal([66,98,190]),pal([190,152,78]),pal([118,150,176])]; /* Fitz Roy, Altiplano Sky, Steppe, Glacier (matt) */
  var THEMES={
    flow_sky:function(h,m,g){return stops(CORE[1],g)},
    flow_steppe:function(h,m,g){return stops(CORE[2],g)},
    flow_glacier:function(h,m,g){return stops(CORE[3],g)},
    cycle:function(h,m,g,u,loop){return stops(CORE[((loop||0)%4+4)%4],g)},
    flow:function(h,m,g){return stops(FLOW,g)},
    flowplus:function(h,m,g){return stops(FLOWP,g)},
    ink:function(h,m,g,u){var k=h===0?sm((m-.8)/.2):0;return mix(INK,TERRA,k*.85)},
    twin:function(h,m,g){return h===0?INK:mix(INK,CLAY,sm(m/.25))},
    dusk:function(h,m,g){return g<.5?mix(SLATE,SAND,sm(g/.5)):mix(SAND,CLAY,sm((g-.5)/.5))},
    clay:function(){return CLAY}
  };
  function bz(p,t){var m=1-t;return[m*m*m*p[0]+3*m*m*t*p[2]+3*m*t*t*p[4]+t*t*t*p[6],m*m*m*p[1]+3*m*m*t*p[3]+3*m*t*t*p[5]+t*t*t*p[7]]}
  var CLIFF=[[8,53,14,40,24,22,33,9],[33,9,33.6,22,34,38,34.4,49.5],[34.4,49.5,35,55,46,55.5,57,46]];
  function chain(segs){var H=[];segs.forEach(function(s,i){for(var k=(i?1:0);k<=60;k++)H.push(bz(s,k/60))});return H}
  var H1=chain(CLIFF);
  var S=H1[0],E=H1[H1.length-1];
  /* round family: steep rise, rounded ridge, descent that sweeps FORWARD across the middle, foot that hooks up. Second half = mirror, same order. */
  var ROUND={
    roundA:[[6,46,7,30,12,10,24,10],[24,10,38,10,36,38,44,50],[44,50,50,59,60,56,60,46]],
    roundB:[[5,46,5,24,12,8,26,8],[26,8,42,8,31,36,44,50],[44,50,52,60,61,54,61,46]],
    cliffR:[[8,53,13,40,21,19,30,9.5],[30,9.5,35,9,38,24,38,48],[38,48,38.5,54.5,48,55.5,57,46]],
    cliffL:[[8,53,13,40,22,14.5,28.5,14.5],[28.5,14.5,34,14.5,34.4,30,38,48],[38,48,39.3,54.5,52.8,54.4,57,46]],
    cliffK:[[8,53,13,40,22,14.5,28.5,14.5],[28.5,14.5,34,14.5,39,30,38,48],[38,48,37.65,54.5,49,54.8,57,46]],
    cliffR4:[[8,53,13,40,22,15,28.5,14.5],[28.5,14.5,34,14.5,39,30,38,48],[38,48,38.5,54.5,48,55.5,57,46]],
    cliffR5:[[8,53,13,40,21,15.5,28.5,15.5],[28.5,15.5,35,15.5,39,30,38,48],[38,48,38.5,54.5,48,55.5,57,46]],
    cliffR2:[[8,53,13,40,19,16.5,28,16],[28,16,37,16,39,30,38,48],[38,48,38.5,54.5,48,55.5,57,46]],
    cliffR3:[[8,53,13,40,19,19.5,28,19],[28,19,37,19,39,32,38,48],[38,48,38.5,54.5,48,55.5,57,46]],
    roundC:[[6,46,6,26,10,12,22,12],[22,12,36,12,31,40,42,48],[42,48,52,56,60,52,60,46]]
  };
  function refl(p){ /* across chord S-E */ var dx=E[0]-S[0],dy=E[1]-S[1],L2=dx*dx+dy*dy,t=((p[0]-S[0])*dx+(p[1]-S[1])*dy)/L2,fx=S[0]+t*dx,fy=S[1]+t*dy;return[2*fx-p[0],2*fy-p[1]]}
  var T={
    mirror:function(p){return[2*E[0]-p[0],p[1]]},
    wave:function(p){return[2*E[0]-p[0],2*E[1]-p[1]]},
    lens:refl
  };
  /* the way back is its own stroke: lower, rounder peak. Starts at E=(60,46) heading up, ends at S=(6,46) heading up. */
  var BACK={
    lowD:{h1:'roundC',h2:[[60,46,60,34,56,24,46,24],[46,24,34,24,35,42,24,48],[24,48,14,56,6,52,6,46]]},
    lowE:{h1:'roundC',h2:[[60,46,61,36,58,28,48,28],[48,28,36,28,38,44,26,50],[26,50,16,58,6,54,6,46]]},
    mark:{h1:'cliffL',cut:.87,h2:[[57,46,59.5,41,61,19,50,19],[50,19,40,19,39.4,33.2,31,44],[31,44,24,53,5.5,59.5,8,53]]},
    mD:{h1:'cliffL',cut:.75,h2:[[57,46,59.5,41,61,19,50,19],[50,19,40,19,39.4,33.2,31,44],[31,44,24,53,5.5,59.5,8,53]]},
    mE:{h1:'cliffL',cut:.87,h2:[[57,46,59.5,41,61,19,50,19],[50,19,40,19,39.4,33.2,31,44],[31,44,24,53,5.5,59.5,8,53]]},
    mA:{h1:'cliffL',cut:.35,h2:[[57,46,59.5,41,61,19,50,19],[50,19,40,19,39.4,33.2,31,44],[31,44,24,53,5.5,59.5,8,53]]},
    mB:{h1:'cliffL',cut:.5,h2:[[57,46,59.5,41,61,19,50,19],[50,19,40,19,39.4,33.2,31,44],[31,44,24,53,5.5,59.5,8,53]]},
    mC:{h1:'cliffL',cut:.65,h2:[[57,46,59.5,41,61,19,50,19],[50,19,40,19,39.4,33.2,31,44],[31,44,24,53,5.5,59.5,8,53]]},
    lA:{h1:'cliffL',h2:[[57,46,59.5,41,61,19,50,19],[50,19,40,19,39.4,33.2,31,44],[31,44,24,53,5.5,59.5,8,53]]},
    kA:{h1:'cliffK',h2:[[57,46,60.5,42.15,61,19,50,19],[50,19,40,19,39.4,33.2,31,44],[31,44,24,53,5.5,59.5,8,53]]},
    jA:{h1:'cliffR4',h2:[[57,46,62,36,61,19,50,19],[50,19,40,19,40,32,31,44],[31,44,23,52,4.5,59.5,8,53]]},
    jB:{h1:'cliffR5',h2:[[57,46,62,36,61,19,50,19],[50,19,40,19,40,32,31,44],[31,44,23,52,4.5,59.5,8,53]]},
    jC:{h1:'cliffR4',h2:[[57,46,62,36,61,19,50,19],[50,19,40,19,40,32,31,44],[31,44,24,50,6,55.5,8,53]]},
    hB:{h1:'cliffR2',h2:[[57,46,62,36,61,19,50,19],[50,19,40,19,40,32,31,44],[31,44,22,56,2,66,8,53]]},
    hC:{h1:'cliffR3',h2:[[57,46,62,36,61,19,50,19],[50,19,40,19,40,32,31,44],[31,44,22,56,2,66,8,53]]},
    gA:{h1:'cliffR',h2:[[57,46,60,38,58,25,49,25],[49,25,41,25,38,34,31,44],[31,44,22,56,2,66,8,53]]},
    gB:{h1:'cliffR',h2:[[57,46,62,36,61,19,50,19],[50,19,40,19,40,32,31,44],[31,44,22,56,2,66,8,53]]},
    gC:{h1:'cliffR',h2:[[57,46,60,41,58,31,50,31],[50,31,42,31,38,38,31,46],[31,46,22,57,2,66,8,53]]},
    lowF:{h1:'roundC',h2:[[60,46,60,40,56,32,46,32],[46,32,34,32,36,46,24,50],[24,50,14,57,6,52,6,46]]}
  };
  var cache={};
  function geo(name){
    if(cache[name])return cache[name];
    var H1x=H1,H2;
    if(BACK[name]){
      H1x=chain(ROUND[BACK[name].h1]);H2=chain(BACK[name].h2);
    } else if(ROUND[name]){
      H1x=chain(ROUND[name]);var mx2=(H1x[0][0]+H1x[H1x.length-1][0])/2;
      H2=H1x.map(function(p){return[2*mx2-p[0],p[1]]});
    } else if(name==='back'){ /* same stroke again, mirrored left-right, in the SAME order (up, down, across), tilted slightly so it ends exactly on the start */
      var mx=(S[0]+E[0])/2,n=H1.length;
      H2=H1.map(function(p,i){var t=i/(n-1);return[2*mx-p[0],p[1]+(E[1]-S[1])*(1-t)+(S[1]-E[1])*t]});
    } else H2=H1.map(T[name]).reverse(); /* starts at E */
    var P=H1x.concat(H2.slice(1)),n1=H1x.length,L=[0];
    if(BACK[name]&&BACK[name].cut!=null)n1=120+Math.round(60*BACK[name].cut)+1; /* cut half one earlier along the foot; the path itself is unchanged */
    for(var i=1;i<P.length;i++)L.push(L[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));
    var tot=L[L.length-1],lh=L[n1-1];
    var x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;P.forEach(function(p){x0=Math.min(x0,p[0]);x1=Math.max(x1,p[0]);y0=Math.min(y0,p[1]);y1=Math.max(y1,p[1])});
    return cache[name]={P:P,L:L,tot:tot,lh:lh,n1:n1,bb:[x0,y0,x1,y1]};
  }
  function ease(x){x=Math.max(0,Math.min(1,x));return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}
  var TL={a:[0,.24],b:[.36,.60],d:[.80,1]}; /* draw half1, pause until .36, draw half2, hold, dissolve */
  function draw(cv,shape,theme,u,opts){
    opts=opts||{};var c=cv.getContext('2d'),W=cv.width,Hh=cv.height,g=geo(shape),bb=g.bb;
    c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W,Hh);
    var pad=Math.min(W,Hh)*.1,sc=Math.min((W-2*pad)/(bb[2]-bb[0]),(Hh-2*pad)/(bb[3]-bb[1]));
    var ox=(W-sc*(bb[2]-bb[0]))/2-sc*bb[0],oy=(Hh-sc*(bb[3]-bb[1]))/2-sc*bb[1];
    var thick=opts.thick||1.0;
    var fr=g.lh/g.tot,ta=[0,.48*fr],tb=[.48*fr+.12,.60];
    var p1=ease((u-ta[0])/(ta[1]-ta[0])),p2=ease((u-tb[0])/(tb[1]-tb[0])),dis=ease((u-TL.d[0])/(TL.d[1]-TL.d[0]));
    if(opts.still){p1=1;p2=1;dis=0}
    var breath=0;if(!opts.still&&u>ta[1]&&u<tb[0])breath=Math.sin(Math.PI*(u-ta[1])/(tb[0]-ta[1]));
    var strong=theme==='cycle'?STRONG[((opts.loop||0)%4+4)%4]:(theme==='flow_sky'?STRONG[1]:theme==='flow_steppe'?STRONG[2]:theme==='flow_glacier'?STRONG[3]:STRONG[0]);
    var th=THEMES[theme]||THEMES.ink,P=g.P,L=g.L,lh=g.lh,tot=g.tot;
    c.lineCap='round';c.lineJoin='round';
    for(var i=1;i<P.length;i++){
      var mid=(L[i]+L[i-1])/2,h=mid<=lh?0:1,m=h===0?mid/lh:(mid-lh)/(tot-lh),gm=mid/tot;
      if(h===0&&m>p1)continue;if(h===1&&m>p2)continue;if(h===1&&p1<1)continue;
      var a=1;if(dis>0){a=1-sm(dis*1.7-gm*.7);if(a<=.01)continue}
      var wd=(1.5+3.0*Math.sin(Math.PI*(.12+.76*m)))*thick*sc*(opts.unit||1);
      var col=th(h,m,gm,u,opts.loop);if(breath>0&&h===0&&m>.62){var k=sm((m-.62)/.38);col=mix(col,strong,Math.min(1,breath*k*.9))}
      /* the pause: the junction foot breathes */
      c.beginPath();c.moveTo(ox+P[i-1][0]*sc,oy+P[i-1][1]*sc);c.lineTo(ox+P[i][0]*sc,oy+P[i][1]*sc);
      c.lineWidth=wd;c.strokeStyle=rgba(col,a);c.stroke();
    }
  }
  return{draw:draw,shapes:['mark','mD','mE','mA','mB','mC','lA','kA','jA','jB','jC','hB','hC','gB','gA','gB','gC','lowD','lowE','lowF','roundA','roundB','roundC','back','mirror','wave','lens'],themes:['cycle','flowplus','flow_sky','flow_steppe','flow_glacier','flow','twin','ink','dusk','clay'],TL:TL};
})();

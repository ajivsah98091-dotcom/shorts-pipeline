import re
p='/home/user/hf/mortgage/tpl.txt'
s=open(p).read()
def R(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:80])
    s=s.replace(a,b)
R('<div id="tA" class="ttl">You win the jackpot</div>','<div id="tA" class="ttl">Same house <span style="font-size:80px">🏠</span></div>')
a=s.index('    <div id="scC" class="sc">'); b=s.index('    <div id="gflash">')
s=s[:a]+'''    <div id="scC" class="sc">
      <div id="tC" class="ttl">Monthly payment</div>
      <div id="lL" class="clab y" style="left:40px">30 years · 7.2%</div><div id="vL" class="cval y" style="left:40px">$0</div>
      <div id="lA" class="clab r" style="left:540px">15 years · 6.6%</div><div id="vA" class="cval r" style="left:540px">$0</div>
      <div class="panel" id="pan"><canvas id="ch" width="1080" height="1920"></canvas></div>
    </div>
    <div id="scD" class="sc">
      <div class="sub" style="top:300px">30-year loan · interest</div>
      <div id="yr" class="big r" style="left:0;right:0;top:360px;font-size:180px">YEAR 1</div>
      <div id="cal"><div id="under"></div><div id="sheet"><div id="grid"></div></div><div id="rings"></div></div>
      <div id="stamp"><div class="h"></div><div class="n"></div><div class="b"></div><div class="rb"></div></div>
    </div>
    <div id="scM" class="sc"><div class="sub" style="top:300px">15 years saves</div><div id="mv" class="big g" style="left:0;right:0;top:370px;font-size:136px">+$0</div></div>
    <div id="scT" class="sc"><div id="s1" class="slam" style="top:520px;font-size:430px">BUT</div><div id="s2" class="slam" style="top:900px;font-size:150px">THE TWIST</div></div>
    <div id="scE" class="sc">
      <div id="tE" class="ttl">Total interest</div>
      <div class="clab y" style="left:40px">30 years</div><div id="vL3" class="cval y" style="left:40px">$0</div>
      <div class="clab g" style="left:540px">15 years</div><div id="vA3" class="cval g" style="left:540px">$0</div>
      <div class="panel" id="pan3"><canvas id="ch3" width="1080" height="1920"></canvas></div>
    </div>
'''+s[b:]
R('Illustrative: level payments, invested at year end, before taxes · not financial advice','Illustrative: $400K loan · Freddie Mac avg rates, Nov 5 2026 · not financial advice')
R("const ROWS=[['JACKPOT CHOICE','m'],['$600K TODAY',''],['OR','w'],['$1M OVER 30 YRS','g']]","const ROWS=[['$400K MORTGAGE','m'],['15 YEARS',''],['OR','w'],['30 YEARS','g']]")
R("const FL=[[1,0.15,0.75],[3,2.3,3.2],","const FL=[[0,0.12,0.7],[1,2.1,2.6],[3,3.25,3.8],")
a=s.index('function chart(cv,rate,top,hl)'); b=s.index('// ---------- day counter ----------')
s=s[:a]+r'''const LOAN=400000;function pay(r,n){const i=r/12;return LOAN*i/(1-Math.pow(1+i,-n*12));}
const P30=pay(.0718,30),P15=pay(.0657,15);
function cumI(r,n,y){const i=r/12,m=pay(r,n),k=Math.min(y,n)*12;const B=LOAN*Math.pow(1+i,k)-m*(Math.pow(1+i,k)-1)/i;return m*k-(LOAN-B);}
const I30=cumI(.0718,30,30),I15=cumI(.0657,15,15);
function bars(cv){const ctx=cv.getContext('2d');return function(p1,p2){ctx.clearRect(0,0,1080,1920);const base=600+460,H=380;
  ctx.strokeStyle='rgba(138,147,166,.18)';ctx.lineWidth=2;for(let k=1;k<4;k++){ctx.beginPath();ctx.moveTo(150,base-H*k/4);ctx.lineTo(930,base-H*k/4);ctx.stroke();}
  const bar=(x,v,col)=>{const h=H*v/3600;if(h<=0)return;ctx.fillStyle=col;ctx.shadowColor=col;ctx.shadowBlur=24;ctx.beginPath();ctx.roundRect(x,base-h,220,h,[18,18,0,0]);ctx.fill();ctx.shadowBlur=0;};
  bar(180,P30*p1,'#FFD166');bar(680,P15*p2,'#FF5C6C');};}
function chart(cv){const ctx=cv.getContext('2d');const X0=110+40,X1=110+820,Y0=600+460,Y1=600+40,top=620000;
  const X=y=>X0+(X1-X0)*y/30, Y=v=>Y0-(Y0-Y1)*v/top;
  return function(pL,pA){ctx.clearRect(0,0,1080,1920);ctx.strokeStyle='rgba(138,147,166,.18)';ctx.lineWidth=2;for(let k=1;k<4;k++){ctx.beginPath();ctx.moveTo(X0,Y0-(Y0-Y1)*k/4);ctx.lineTo(X1,Y0-(Y0-Y1)*k/4);ctx.stroke();}
    const line=(f,p,col)=>{if(p<=0)return;ctx.strokeStyle=col;ctx.lineWidth=11;ctx.lineCap='round';ctx.lineJoin='round';ctx.shadowColor=col;ctx.shadowBlur=22;ctx.beginPath();const n=30*p;for(let y=0;y<=n;y+=0.25){y?ctx.lineTo(X(y),Y(f(y))):ctx.moveTo(X(0),Y(f(0)));}ctx.lineTo(X(n),Y(f(n)));ctx.stroke();ctx.shadowBlur=0;
      ctx.fillStyle=col;ctx.beginPath();ctx.arc(X(n),Y(f(n)),15,0,7);ctx.fill();};
    line(y=>cumI(.0718,30,y),pL,'#FFD166');line(y=>cumI(.0657,15,y),pA,'#3DDC97');};}
const chB=bars(q('#ch')), chI=chart(q('#ch3'));
const CS={p1:0,p2:0,l3:0,a3:0};
'''+s[b:]
R("const DT0=9.8, DT1=10.45, DLAST=10.65;","const DT0=15.75, DT1=16.6, DLAST=16.9;")
R("q('#yr').textContent='YEAR '+Math.max(1,k);q('#yr').style.color=k>=N?'#FFD166':'#FF5C6C';",
  "if(t>DLAST+0.35){q('#yr').textContent=fmt(Math.round(I30));q('#yr').style.color='#FF5C6C';}else{q('#yr').textContent='YEAR '+Math.max(1,k);q('#yr').style.color=k>=N?'#FFD166':'#FF5C6C';}")
R("window.MS={on:[16.8,20.25],T0:17.35,T1:18.55,LAST:18.9,n:10,total:378537,render:null};",
  "window.MS={on:[21.7,25.3],T0:22.35,T1:23.5,LAST:23.96,n:10,total:Math.round(I30-I15),render:null};")
a=s.index('function cam(t){'); b=s.index('const ST={t:0};')
s=s[:a]+'''function cam(t){const S=[[0,4.1,1],[4.1,14.0,-1],[14.0,15.45,1],[15.45,18.9,-1],[18.9,22.0,1],[22.0,25.0,-1]];
  if(t>=25.0){const u=io(cl((t-25.0)/(D-25.0)));return [1+0.06*(1-u),-0.6+1.2*(1-u),0,-20*(1-u)];}
  if(t<4.1){const u=io(t/4.1);return [1+0.06*u,-0.6+1.2*u,0,-20*u];}
  for(const s of S){if(t>=s[0]&&t<s[1]){const u=io((t-s[0])/(s[1]-s[0]));return [1+0.05*u,s[2]*(-0.5+u),s[2]*14*u,-14*u];}}return [1,0,0,0];}
'''+s[b:]
R("boardRender(t); q('#row1').classList.toggle('hl',t>=5.1&&t<6.4);","boardRender(t);")
R("const fp=100*io(cl((t-20.55)/0.6));","const fp=100*io(cl((t-14.75)/0.6));")
a=s.index("  q('#vL').textContent=fmt(LV(.05,CS.l));"); b=s.index("calRender(t);",a)
s=s[:a]+"""  q('#vL').textContent=fmt(P30*CS.p1)+'/mo'; q('#vA').textContent=fmt(P15*CS.p2)+'/mo'; chB(CS.p1,CS.p2);
  q('#vL3').textContent=fmt(cumI(.0718,30,30*CS.l3)); q('#vA3').textContent=fmt(cumI(.0657,15,30*CS.a3)); chI(CS.l3,CS.a3); """+s[b:]
a=s.index("gsap.set(['#scC','#scD','#scM','#scT','#scE'],{x:1080});"); b=s.index("window.__TL=tl;")
s=s[:a]+"""gsap.set(['#scC','#scD','#scM','#scT','#scE'],{x:1080});
tl.call(()=>{},[],0);
whip('#scA','#scC',4.1);
gsap.set(['#vA','#lA'],{opacity:0});
tl.to(CS,{p1:1,duration:1.4,ease:'power2.out'},6.0);
tl.fromTo('#vL',{scale:1},{scale:1.12,duration:.14,yoyo:true,repeat:1,immediateRender:false},7.4);
tl.to(['#vA','#lA'],{opacity:1,duration:.2},9.6);
tl.to(CS,{p2:1,duration:1.4,ease:'power2.out'},11.3);
tl.fromTo('#vA',{scale:1},{scale:1.18,duration:.14,yoyo:true,repeat:1,immediateRender:false},13.2); shake(13.25,1.6);
whip('#scC','#scT',14.0); slam('#s1',14.22,2.2); slam('#s2',14.6,1);
whip('#scT','#scD',15.45);
tl.fromTo('#yr',{scale:1},{scale:1.12,duration:.14,yoyo:true,repeat:1,immediateRender:false},17.3);
whip('#scD','#scE',18.9);
tl.to(CS,{l3:1,duration:0.6,ease:'power1.inOut'},19.0);
tl.to(CS,{a3:1,duration:1.6,ease:'power1.out'},19.4);
tl.fromTo('#vA3',{scale:1},{scale:1.12,duration:.14,yoyo:true,repeat:1,immediateRender:false},21.0);
whip('#scE','#scM',22.0);
tl.fromTo('#gflash',{opacity:.22},{opacity:0,duration:.4,immediateRender:false},23.96);
whip('#scM','#scA',25.0);
"""+s[b:]
open(p,'w').write(s); print('patched',len(s))

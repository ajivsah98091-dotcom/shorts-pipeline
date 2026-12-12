"""S21 BRAND END CARD (Ajiv 2026-11-14: Canva outro in brand colours, shown OVER the spoken teaser, no extra length).
Usage: python3 ~/kit/endcard.py <project_dir> <usvseu|10kf> <T> "<REASON>"   (T = start of the spoken "Tomorrow" word minus ~0.2 s)
S23 REASON TO FOLLOW (Ajiv 2026-11-16 "on each video put a reason at the end to follow"): REASON is REQUIRED = a specific, curiosity-gap
payoff of TOMORROW's video, max 28 characters, answer NOT given, e.g. "IF 55 BEATS 65", "WHO WRITES THE DATE RIGHT". It replaces the generic
headline of the bottom band with "FOLLOW TO SEE" (white) + REASON (gold, auto-sized). Handle + FOLLOW button stay.
Run AFTER build.py (it patches index.html). Copies the Canva bands (~/kit/endcards/<ch>_top.png 1080x235, <ch>_bot.png 1080x690 at y=1230)
into assets/, fades them in at T, hides the series pill and captions from T. Keep the teaser object/title between y=260 and y=1130.
Canva source designs: US vs EU DAHa5GD5X34, 10KF DAHa5FNcrkw (edit there, re-export PNG 1080 wide, re-crop with the same sizes)."""
"""S31 BAND MODE (Ajiv 2026-12-01 "Apply fixes"; US vs EU): add --band. No separate end screen (the end card lost 51-71% of the remaining
viewers in the last 2-3 s): the reason sits in a slim band at the top (y 172-292) over the last item from T (= BAND_T printed by build.py),
the pill + dots hide while it shows, and it is gone 0.45 s before the end so the last frame = frame 0 (seamless loop). Captions stay.
"""
import sys,re,shutil,os
BAND='--band' in sys.argv; sys.argv=[a for a in sys.argv if a!='--band']
d,ch,T=sys.argv[1],sys.argv[2],float(sys.argv[3])
if len(sys.argv)<5 or not sys.argv[4].strip(): sys.exit('S23: REASON missing - pass tomorrow\'s follow reason as 4th arg, e.g. "IF 55 BEATS 65"')
R=sys.argv[4].strip().upper().replace('<','').replace('>','').replace('&','AND')
if len(R)>28: sys.exit(f'S23: REASON too long ({len(R)}>28): {R}')
w=R.split(); lines=[R]
if len(R)>16 and len(w)>1:
    best=min(range(1,len(w)),key=lambda k:abs(len(' '.join(w[:k]))-len(' '.join(w[k:]))))
    lines=[' '.join(w[:best]),' '.join(w[best:])]
fs=min(118 if len(lines)==1 else 96,int(980/(0.66*max(len(x) for x in lines))))
f=f'{d}/index.html'; h=open(f).read()
if 'id="ecard"' in h or 'id="eband"' in h: sys.exit('already patched')
if BAND:
    D=float(re.search(r'data-composition-id="main"[^>]*data-duration="([0-9.]+)"',h).group(1)); E=round(D-0.45,2)
    if not (1.0<=D-T<=4.0): print(f'WARN S31: band shows {D-T:.1f}s (aim 1.6-3.4 s)')
    fb=min(54,int(900/(0.7*len(R))))
    html=(f'<div id="ebandc" class="clip" data-start="0" data-duration="{D}" data-track-index="10" data-layout-allow-overlap>'
     '<div id="eband" style="position:absolute;left:60px;top:172px;width:960px;height:120px;border-radius:30px;background:rgba(1,5,18,.94);'
     'border:3px solid #FFD166;box-shadow:0 0 40px rgba(255,209,102,.35);opacity:0;display:flex;flex-direction:column;align-items:center;'
     'justify-content:center;font-family:Inter,system-ui,sans-serif;font-weight:900;text-align:center;line-height:1.02">'
     '<div style="color:#fff;font-size:30px;letter-spacing:.14em">FOLLOW TO SEE</div>'
     f'<div style="color:#FFD166;font-size:{fb}px;letter-spacing:-1px;white-space:nowrap">{R}</div></div></div>\n  ')
    i=h.index('<audio id="vo"'); h=h[:i]+html+h[i:]
    js=(f"tl.to(['#pill','#dots'],{{opacity:0,duration:.15}},{T});"+(f"tl.to('#wst',{{opacity:0,duration:.15}},{T});" if 'id="wst"' in h else '')+
        ""
        f"tl.fromTo('#eband',{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.35,ease:'power3.out',immediateRender:false}},{T});"
        f"tl.to('#eband',{{opacity:0,duration:.2}},{E});tl.to(['#pill','#dots'],{{opacity:1,duration:.2}},{E+0.05:.2f});\n")
    k=h.index('window.__timelines'); h=h[:k]+js+h[k:]
    open(f,'w').write(h); print('endcard ok band',ch,'T',T,'D',D,'REASON',R,fb); sys.exit(0)
src=os.path.expanduser('~/kit/endcards')
for p in ('top','bot'): shutil.copy(f'{src}/{ch}_{p}.png',f'{d}/assets/ec_{p}.png')
D=re.search(r'data-composition-id="main"[^>]*data-duration="([0-9.]+)"',h).group(1)
html=(f'<div id="ecard" class="clip" data-start="0" data-duration="{D}" data-track-index="10" data-layout-allow-overlap>'
 '<div id="ecG" style="position:absolute;left:0;top:1120px;width:1080px;height:112px;background:linear-gradient(rgba(1,5,18,0),#010512);opacity:0"></div>'
 '<div id="ecT" style="position:absolute;left:0;top:0;width:1080px;height:235px;background:url(assets/ec_top.png) no-repeat;background-size:1080px 235px;opacity:0"></div>'
 '<div id="ecB" style="position:absolute;left:0;top:1230px;width:1080px;height:690px;background:url(assets/ec_bot.png) no-repeat;background-size:1080px 690px;opacity:0">'
 '<div id="ecR" style="position:absolute;left:0;top:18px;width:1080px;height:362px;background:#010512;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Inter,system-ui,sans-serif;font-weight:900;text-align:center;line-height:1.02">'
 '<div style="color:#fff;font-size:78px;letter-spacing:-1px">FOLLOW TO SEE</div>'
 +''.join(f'<div style="color:#FFD166;font-size:{fs}px;letter-spacing:-1px">{x}</div>' for x in lines)+
 '</div></div></div>\n  ')
i=h.index('<audio id="vo"'); h=h[:i]+html+h[i:]
js=(f"tl.to(['#pill','#caps'],{{opacity:0,duration:.15}},{T});"
    f"tl.fromTo('#ecT',{{y:-60,opacity:0}},{{y:0,opacity:1,duration:.35,ease:'power3.out',immediateRender:false}},{T});"
    f"tl.fromTo(['#ecB','#ecG'],{{y:80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:'power3.out',immediateRender:false}},{T+0.05});\n")
k=h.index('window.__timelines'); h=h[:k]+js+h[k:]
open(f,'w').write(h); print('endcard ok',ch,'T',T,'D',D,'REASON',lines,fs)

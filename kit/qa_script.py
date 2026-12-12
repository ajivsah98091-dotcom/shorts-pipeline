"""qa_script.py (2026-11-07): python3 qa_script.py script.txt [--long]   — gate BEFORE generating the voice (saves credits).
Shorts: 60-85 words (24-30 s at Theo's ~170 wpm), hook = first sentence <= 14 words, no spoken share/follow/subscribe line (S10),
loop = last sentence is an unfinished lead-in ending in '...' that differs from the hook (S12).
S17 (2026-11-11, retention review): no filler between hook and first fact ("On paper", "Here's why", wrong-guess blocks),
no names-first opener ("Jake and Lukas ..."), a spoken "Tomorrow: ..." teaser is the LAST line and <= 6 words (~2 s).
S31 (2026-12-01, US vs EU only): NO spoken teaser or question, open line <= 9 words, no loop lead-in (the band + seamless loop replace it)."""
import sys, re
t=open(sys.argv[1]).read().strip(); long='--long' in sys.argv
sents=[s.strip() for s in re.split(r'(?<=[.?!])\s+(?=[A-Z"])',t) if s.strip()]
w=len(t.split()); ok=True; out=[]
def chk(name,cond,msg):
    global ok; ok&=cond; out.append(f"{name}: {msg} -> {'PASS' if cond else 'FAIL'}")
# S28 (2026-11-21): estimate real voice length. Fitted on Theo takes (63w/16 stops/6 commas = 33.0 s; 60w/25/8 = 35.1 s; 62w/17/4 = 31.4 s):
# est = 0.417 s per word + 0.31 s per stop (.?!:) + 0.30 s per comma. Target <= 29.5 s -> list scripts ~48-54 words.
_stops=len(re.findall(r'[.?!:](?=\s|$)',t)); _commas=t.count(',')
_est=0.417*w+0.31*_stops+0.30*_commas
# S31 calibration (2026-12-01, #28): question-style story lines ("Flush? ...", "Tank? ...") read ~26% faster: 47 words est 23.9 s -> real 17.7 s
_qs=len([x for x in sents if x.endswith('?') and len(x.split())<=2])
if _qs>=3: _est*=0.74
if not long and 'usvseu' not in __import__('os').path.abspath(sys.argv[1]): chk('length',60<=w<=85,f'{w} words (60-85 = 24-30 s)')
elif not long: chk('length',(45<=w<=85) and 21.5<=_est<=29.5,f'{w} words, {_stops} stops, {_commas} commas'+(f', {_qs} question openers (x0.74)' if _qs>=3 else '')+f' -> est {_est:.1f} s (need 21.5-29.5 s so the video is 22-30 s; story-question scripts ~58-64 words)')
chk('hook',len(sents[0].split())<=14,f'first sentence {len(sents[0].split())} words: "{sents[0][:70]}"')
bad=[p for p in ['send this','share this','follow for','subscribe','like and'] if p in t.lower()]
chk('no spoken CTA',not bad,f'found {bad}' if bad else 'none')
fill=[p for p in ['on paper',"here's why",'here is why',"let's break","let me explain",'you might think','most people think'] if p in t.lower()]
nos=len(re.findall(r'(?:^|[.?!]\s+)No[.,!]',t))
chk('S17 no filler after hook',not fill and nos<2,(f'filler {fill}' if fill else '')+(f' {nos} wrong-guess "No." lines' if nos>=2 else '') or 'none')
chk('S17 stake before names',not re.match(r'^[A-Z][a-z]+ and [A-Z][a-z]+\b',t),f'opens "{" ".join(t.split()[:5])}" (open with the question or the surprising fact, names after)')
tom=[i for i,x in enumerate(sents) if x.lower().startswith('tomorrow')]
US=('usvseu' in __import__('os').path.abspath(sys.argv[1]))
if US and not long:   # S31 (2026-12-01): no spoken question/teaser, item 1 by ~2.6 s, the script ends on the landing line (loop to frame 0)
    chk('S31 no spoken teaser',not tom,'none' if not tom else f'"{sents[tom[-1]][:40]}" - put tomorrow in the caption + follow band')
    chk('S31 open line',len(sents[0].split())<=9,f'first sentence {len(sents[0].split())} words (<= 9 so item 1 starts by ~2.6 s)')
    qs=[x for x in sents[-3:] if re.match(r'(?i)how many|which one|comment',x)]
    chk('S31 no spoken question',not qs,'none' if not qs else f'"{qs[0][:40]}"')
elif tom:
    tw=len(sents[tom[-1]].split())
    chk('S17 teaser',tom==[len(sents)-1] and tw<=6,f'"{sents[tom[-1]][:50]}" = {tw} words, must be the last line and <= 6 words')
if not long and not US:
    last=sents[-1]; A=set(re.findall(r'[a-z]+',sents[0].lower())); B=set(re.findall(r'[a-z]+',last.lower()))
    sim=len(A&B)/max(1,len(A|B))
    chk('loop lead-in',last.endswith('...') or last.endswith('…'),f'last line "{last[:60]}" must end with "..." (completed by the first line)')
    chk('loop not a repeat',sim<0.6,f'overlap with hook {sim:.2f} (< 0.60)')
print('\n'.join(out)); print('RESULT:','PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)

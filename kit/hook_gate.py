#!/usr/bin/env python3
"""python3 kit/hook_gate.py <episode folder>   checks hook.json + script.txt against kit/HOOK_STORY.md. Exit 0 = may be rendered."""
import json,os,re,sys
d=sys.argv[1]; F=[];W=[]; rd=lambda n:open(os.path.join(d,n),encoding="utf-8").read()
def end():
    for x in W: print("WARN:",x)
    for x in F: print("FAIL:",x)
    print("HOOK GATE:","PASS" if not F else "FAIL - read kit/HOOK_STORY.md, repair hook.json (and the opening picture, or the script if it is not recorded yet). A recorded story that cannot reach 6 points: set it STOPPED with why, take the next one (kit/hook_openings.md)."); sys.exit(bool(F))
try: c=json.loads(rd("hook.json"))
except FileNotFoundError: F.append("no hook.json in "+d+" (model: lab3d/ep/07_invisible_hydrant/hook.json)"); end()
except ValueError as e: F.append(f"hook.json is broken: {e}"); end()
if not isinstance(c,dict): F.append("hook.json must be an object"); end()
v=c.get("voiced") is True; T=W if v else F
for k in("object","claim","belief","first_picture","by_1s","until_3s","headline","turn","last_line","share"):
    if len(str(c.get(k,"")).strip())<3: F.append(f'"{k}" is missing')
s=c.get("scores") or {}; tot=0; pt={}
for k in("known","impossible","seen","one","pull"):
    x=s.get(k)
    if not(isinstance(x,list) and len(x)==2 and x[0] in(0,1,2) and len(str(x[1]))>=12): F.append(f'score "{k}" must be [0, 1 or 2, "reason"]'); continue
    pt[k]=x[0]; tot+=x[0]
if len(pt)==5:
    if tot<(6 if v else 8): F.append(f"hook has {tot} of 10 points, needs {6 if v else 8}")
    if not v and min(pt["impossible"],pt["seen"])<2: F.append("IMPOSSIBLE and SEEN must both have 2 points")
    if v and pt["seen"]<1: F.append("SEEN has 0 points: change the opening picture")
if not v:
    h=c.get("hooks") or []
    if len(h)<5: F.append(f"{len(h)} hooks written, 5 are needed")
lo=c.get("loops") or []
if not 3<=len(lo)<=9 or not all(isinstance(x,list) and len(x)==2 for x in lo): T.append("loops: 4 to 6 pairs [question, answer]")
try: t=re.sub(r"\s+"," ",rd("script.txt")).strip()
except FileNotFoundError: F.append("no script.txt"); end()
S=[x.strip() for x in re.split(r"(?<=[.?!।])(?<!\.\.)\s+",t) if x.strip()]; a=S[0]; n=len(a.split()); low=t.lower()
if n>12: T.append(f'first sentence has {n} words (12 at most): "{a[:80]}"')
if a.endswith("?"): T.append("the first sentence is a question: start with the claim")
if re.search(r"\b(1[5-9]|20)\d\d\b|nineteen |twenty twenty|दो हज़ार",a.lower()): T.append("a year in the first sentence")
if re.search(r"[$€£%]",a): W.append("money or percent in the first sentence: only if the number itself is the impossible thing")
if re.search(r"\b(vs|versus|differences?|unterschiede)\b",a.lower()): F.append("comparison or list in the first sentence")
for p in("did you know","in this video","imagine","here's why","wusstest du","stell dir vor","in diesem video","क्या आप जानते"):
    if p in low: T.append(f'"{p}" is not allowed')
for p in("follow for","subscribe","like and","abonnier","folge uns"):
    if p in low: T.append(f'spoken request "{p}"')
if not re.search(r"\?|\b(but|so|why|because|on purpose|until|except|aber|doch|also|warum|weil|mit absicht|absichtlich|nur)\b|(^|\s)(पर|लेकिन|मगर|तो|क्यों|फिर|क्योंकि|जानबूझकर)(\s|[।,.?!]|$)"," ".join(S[:4]).lower()): T.append('no turn in the first 4 sentences ("On purpose.", "But", "So", "Why?"): see kit/hook_examples.md')
if str(c.get("engine","")).upper() not in("CONSEQUENCE","DUEL","BUILD","ESCALATION","RIDDLE"): T.append('"engine" must be CONSEQUENCE, DUEL, BUILD, ESCALATION or RIDDLE (kit/hook_examples.md)')
q=[i for i,x in enumerate(S) if x.endswith("?")]
if not q or q[0]>7: T.append("no question in the first 8 sentences: say what the viewer is asking right now")
if len(S)>1 and re.search(r"\b(1[5-9]|20)\d\d\b|\b(sixteen|seventeen|eighteen|nineteen|twenty) (hundred|eleven|twelve|[a-z]+ty)|दो हज़ार",S[1].lower()): T.append("place or year directly after the hook: put the question there, the year on a label")
try:
    w=json.loads(rd("words.json")); L=w["dur"] if isinstance(w,dict) else w[-1]["e"]
    if not 28<=L<=60: W.append(f"{L:.0f} seconds long (goal 40 to 55)")
except(FileNotFoundError,KeyError,ValueError,IndexError): pass
try:
    hd=" ".join(json.loads(rd("spec.json")).get("head",[])); z=lambda x:re.sub(r"[^\w]+","",str(x).lower())
    if hd and z(hd)!=z(c.get("headline")): F.append(f'headline on the card and in spec.json differ: "{c.get("headline")}" / "{hd}"')
except FileNotFoundError: pass
print(f"{os.path.basename(d.rstrip('/'))}: {tot}/10 {pt} {'recorded' if v else 'new'}"); end()

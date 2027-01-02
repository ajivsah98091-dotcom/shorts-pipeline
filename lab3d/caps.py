#!/usr/bin/env python3
"""Translated captions. python3 lab3d/caps.py <episode folder>   checks the file before a render: Hindi voice -> captions_en.txt, US vs Europe -> captions_de.txt + head_de + labels_de in spec.json
One phrase per line:  words of script.txt | translation      The left sides together must be script.txt, word for word. Rules: lab3d/GUIDE.md, section TRANSLATED CAPTIONS."""
import json,os,re,sys
norm=lambda x:re.sub(r"[।,.?!…\s\"“”]","",x.lower())
def phrases(E,lang):
    """[[number of script words, [translated words]], ...] or a ValueError that says what is wrong"""
    f=f"{E}/captions_{lang}.txt"
    if not os.path.exists(f): raise ValueError(f"no captions_{lang}.txt, see TRANSLATED CAPTIONS in lab3d/GUIDE.md")
    P=[[y.split() for y in l.split("|")] for l in open(f) if l.strip() and l[0]!="#"]; bad=[l for l in P if len(l)!=2 or not all(l)]
    if bad: raise ValueError(f"captions_{lang}.txt: every line needs 'script words | translation', wrong: {bad[0]}")
    a=[norm(x) for l in P for x in l[0]]; b=[norm(x) for x in open(E+"/script.txt").read().split()]
    if a!=b: i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b))); raise ValueError(f"captions_{lang}.txt: the left side differs from script.txt at word {i+1}: {a[i:i+3]} instead of {b[i:i+3]}")
    return [[len(h),t] for h,t in P]
def german(sp):
    """puts the German headline and labels into the spec"""
    L=sp.get("labels",[]); D=sp.get("labels_de",{}); miss=[k for k in("head_de",) if not 1<=len(sp.get(k,[]))<=2]+[x[1] for x in L if x[1] not in D]
    if miss: raise ValueError(f"German version, missing in spec.json (head_de, labels_de): {miss}")
    return {**sp,"head":sp["head_de"],"labels":[[x[0],D[x[1]],*x[2:]] for x in L]}
if __name__=="__main__":
    E=sys.argv[1]; sp=json.load(open(E+"/spec.json")); lang="en" if sp.get("lang")=="hi" else "de"
    if sp.get("captions")=="hi": print("CAPTIONS PASS Hindi captions, finished before the rule"); sys.exit(0)
    try: n=len(phrases(E,lang)); lang=="de" and german(sp)
    except ValueError as e: sys.exit(f"CAPTIONS FAIL {e}")
    print(f"CAPTIONS PASS captions_{lang}.txt, {n} phrases")

"""fit_gate.py <episode folder>     Ajiv, 2026-12-31: map and speaking person are used in every video where they fit, without asking him.
spec.json must hold the decision for both, before the render:
  "fit":{"map":"yes: sat.py 12.4-15.6, Quebec = the place of the theft","speaker":"no: nobody is quoted, the object carries the story"}
yes = the file or call is really there; no = a real reason (6 words or more). Rule: lab3d/GUIDE.md, section MAP AND SPEAKING PERSON."""
import glob,json,os,sys
E=sys.argv[1].rstrip("/"); R=lambda f: open(E+"/"+f).read() if os.path.exists(E+"/"+f) else ""; B=[]
try: F=json.loads(R("spec.json") or "{}").get("fit",{})
except ValueError as e: sys.exit(f"FIT GATE: spec.json cannot be read: {e}")
S=R("scene.py"); has=dict(map=bool(R("sat.py") or R("mapcast.json") or R("earth.json") or "map3d" in S or "earth3d" in S),speaker="speak3d" in S and ".talk(" in S)
for k in("map","speaker"):
    v=str(F.get(k,"")).strip(); y=v.lower().startswith("yes")
    if not(y or v.lower().startswith("no")): B.append(f'"{k}": no decision in spec.json "fit"')
    elif y and not has[k]: B.append(f'"{k}": says yes, but the episode has none')
    elif not y and has[k]: B.append(f'"{k}": says no, but the episode has one')
    elif not y and len(v.split())<7: B.append(f'"{k}": give the reason for no in a short sentence')
print(f"FIT GATE {'FAIL' if B else 'PASS'} {os.path.basename(E)}"); [print(" -",b) for b in B]; sys.exit(1 if B else 0)

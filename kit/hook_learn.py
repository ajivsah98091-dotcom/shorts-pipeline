#!/usr/bin/env python3
"""python3 kit/hook_learn.py <10kf|usvseu|mm|de> <saved Metricool json>   updates kit/hook_log.csv (one line per Instagram Reel) and prints what works."""
import csv,datetime as D,json,re,statistics as M,sys
P="kit/hook_log.csv"; K=["channel","date","url","views","skip","watched","shares","saves","first_line","read"]
try: R={r["url"]:r for r in csv.DictReader(open(P,encoding="utf-8"))}
except FileNotFoundError: R={}
if len(sys.argv)>2:
    d=json.load(open(sys.argv[2])); d=d.get("data",d) if isinstance(d,dict) else d; c=d["headers"][0]["columns"]; ds=D.date.today().isoformat()
    for r in d["rows"]:
        o=dict(zip(c,r)); u=o["IGRE06"]; t=re.sub(r"\s+"," ",o.get("IGRE03") or "")[:90]; x=o["IGRE02"]
        R[u]=dict(channel=sys.argv[1],date=f"{x[:4]}-{x[4:6]}-{x[6:8]}",url=u,views=int(float(o["IGRE23"] or 0)),skip=round(float(o["IGRE30"] or 0),1),watched=round(float(o["IGRE24"] or 0),1),shares=int(float(o.get("IGRE21") or 0)),saves=int(float(o.get("IGRE12") or 0)),first_line=t,read=ds)
    with open(P,"w",newline="",encoding="utf-8") as f: w=csv.DictWriter(f,K,lineterminator="\n"); w.writeheader(); w.writerows(sorted(R.values(),key=lambda r:(r["channel"],r["date"]),reverse=True))
old=(D.date.today()-D.timedelta(2)).isoformat(); V=[r for r in R.values() if int(r["views"])>=100 and r["date"]<=old]
for lo,hi in((0,21),(21,30),(30,45),(45,101)):
    g=[int(r["views"]) for r in V if lo<=float(r["skip"])<hi]; print(f"skip {lo:>2}-{hi:<3} %: {len(g):>2} Reels, middle {int(M.median(g)) if g else 0:>7} views")
print("\nbest hooks (lowest skip rate, 2 days or older):")
for r in sorted(V,key=lambda r:float(r["skip"]))[:8]: print(f'{r["skip"]:>5} % {r["views"]:>7} views {r["shares"]:>5} shares  {r["channel"]:<7}{r["first_line"][:70]}')
print("weakest since 24 December:")
for r in sorted([r for r in V if r["date"]>="2026-12-24"],key=lambda r:-float(r["skip"]))[:5]: print(f'{r["skip"]:>5} % {r["views"]:>7} views {r["shares"]:>5} shares  {r["channel"]:<7}{r["first_line"][:70]}')

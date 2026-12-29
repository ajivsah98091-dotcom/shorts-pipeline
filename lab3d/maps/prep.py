"""makes lab3d/maps/*.json and globe_ids.png from Natural Earth (public domain). Run once at home."""
import json,sys
from shapely.geometry import shape,Point,Polygon
from PIL import Image,ImageDraw
import os; OUT=os.path.dirname(os.path.abspath(__file__))+"/"   # first download the two geojson files (nvkelso/natural-earth-vector) into the current folder
def polys(g): return [g] if g.geom_type=="Polygon" else list(g.geoms)
def enc(ps,tol,amin):
    o=[]
    for p in ps:
        if p.area<amin and p is not max(ps,key=lambda q:q.area): continue
        s=p.simplify(tol); s=s if s.geom_type=="Polygon" and not s.is_empty else p
        o.append([[[round(x,2),round(y,2)] for x,y in r.coords[:-1]] for r in [s.exterior]+[i for i in s.interiors if Polygon(i).area>.05]])
    return o
D={}
for f in json.load(open("ne_50m_admin_0_countries.json"))["features"]:
    p=f["properties"]; D[p["ADM0_A3"]]=dict(n=p["NAME"],a2=p["ISO_A2_EH"],c=p["CONTINENT"],ps=polys(shape(f["geometry"])))
cr=Point(34.2,45.3); own=[k for k,v in D.items() if any(q.contains(cr) for q in v["ps"])]; print("Crimea in data:",own)
if own and own[0]!="UKR":
    mv=[q for q in D[own[0]]["ps"] if q.contains(cr)]; print("area",[m.area for m in mv]); D[own[0]]["ps"]=[q for q in D[own[0]]["ps"] if q not in mv]; from shapely.ops import unary_union; D["UKR"]["ps"]=polys(unary_union(D["UKR"]["ps"]+[m.buffer(.02) for m in mv]))
json.dump({k:dict(n=v["n"],a2=v["a2"],c=v["c"],p=enc(v["ps"],.03,.02)) for k,v in D.items()},open(OUT+"countries.json","w"),separators=(",",":"),ensure_ascii=False)
U={}
for f in json.load(open("ne_50m_admin_1_states_provinces.json"))["features"]:
    p=f["properties"]
    if p["adm0_a3"]=="USA": U[p["postal"]]=dict(n=p["name"],p=enc(polys(shape(f["geometry"])),.03,.02))
json.dump(U,open(OUT+"us_states.json","w"),separators=(",",":")); print("states",len(U))
W,H=8192,4096; ids=sorted(D); im=Image.new("L",(W,H),0); d=ImageDraw.Draw(im)
xy=lambda r:[((x+180)/360*W,(90-y)/180*H) for x,y in r.coords]
for i,k in enumerate(ids):
    for q in D[k]["ps"]:
        d.polygon(xy(q.exterior),fill=i+1)
for i,k in enumerate(ids):   # lakes and enclaves are drawn again on top
    for q in D[k]["ps"]:
        if q.area<8: d.polygon(xy(q.exterior),fill=i+1)
for v in D.values():
    for q in v["ps"]: d.line(xy(q.exterior),fill=255,width=3)
im.save(OUT+"globe_ids.png",optimize=True); json.dump(ids,open(OUT+"globe_ids.json","w")); print(len(ids))

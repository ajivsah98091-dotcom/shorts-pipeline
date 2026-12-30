"""python3 osm_area.py "Baarle-Hertog" 8 out.json : exact outline of a town or region from OpenStreetMap as rings of (lon,lat). Caption must then say: Borders: © OpenStreetMap contributors"""
import json,sys,urllib.request,urllib.parse
q=f'[out:json][timeout:90];rel["boundary"="administrative"]["admin_level"="{sys.argv[2]}"]["name"="{sys.argv[1]}"];out geom;'
for u in("https://overpass-api.de/api/interpreter","https://overpass.kumi.systems/api/interpreter","https://overpass.private.coffee/api/interpreter"):
    try: d=json.loads(urllib.request.urlopen(urllib.request.Request(u,data=urllib.parse.urlencode({"data":q}).encode(),headers={"User-Agent":"shorts-pipeline map"}),timeout=100).read()); break
    except Exception as e: print("no",u,e)
W=[[(round(p["lon"],6),round(p["lat"],6)) for p in m["geometry"]] for r in d["elements"] for m in r["members"] if m["type"]=="way" and "geometry" in m]; R=[]
while W:
    c=W.pop()
    while c[0]!=c[-1]:
        for i,w in enumerate(W):
            if w[0]==c[-1]: c=c+w[1:]; W.pop(i); break
            if w[-1]==c[-1]: c=c+w[::-1][1:]; W.pop(i); break
        else: break
    R.append(c)
json.dump(R,open(sys.argv[3],"w")); print("RINGS",len(R),[len(r) for r in R])

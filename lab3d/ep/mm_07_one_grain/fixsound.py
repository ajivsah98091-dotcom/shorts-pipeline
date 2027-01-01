"""only sounds of the picture: the bell, the drums and the fire of the last shot go out (used by jobs/mm07-final-r3.sh on the anchors of the render; scene.py has the same change)"""
import json,sys
p=sys.argv[1]; a=json.load(open(p)); n=len(a["sounds"])
a["sounds"]=[["ground" if s[0]=="drum" else s[0],*s[1:]] for s in a["sounds"] if s[0]!="temple_bell" and not(s[0]=="drum" and s[1]>30) and not(s[0]=="fire_near" and s[1]>40)]
json.dump(a,open(p,"w")); print("sounds",n,"->",len(a["sounds"]))

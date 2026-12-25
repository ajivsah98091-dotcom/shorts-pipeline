import sys; sys.path.insert(0,"/home/user/real")
from people import *
S=bpy.context.scene; C=S.collection
cl=sorted(glob.glob(R+"/**/clothes/**/*.mhclo",recursive=True)); print("CLOTHES",[os.path.basename(c)[:-6] for c in cl]); print("HAIR",[os.path.basename(c)[:-6] for c in glob.glob(R+"/**/hair/**/*.mhclo",recursive=True)]); sk=sorted(glob.glob(R+"/**/skins/**/*.mhmat",recursive=True)); print("SKINS",[os.path.basename(c)[:-6] for c in sk])
me=[c for c in sk if "male" in c.lower() and "female" not in c.lower()]
def pick(w): 
    g=[c for c in cl if w in os.path.basename(c).lower()]; return g[0] if g else None
su=[c for c in cl if "suit" in os.path.basename(c).lower()]; hats=[c for c in cl if any(w in os.path.basename(c).lower() for w in("hat","cap","fedora","bowler"))]; sh=[c for c in cl if "shoe" in os.path.basename(c).lower()]
print("suits",su,"hats",hats)
for i in range(4):
    c=[x for x in((su[i%len(su)] if su else None),(hats[i%len(hats)] if hats else None),(sh[i%len(sh)] if sh else None)) if x]
    try: b,r=human("H%d"%i,age=.5+.13*i,weight=.4+.1*i,skin=me[(i*3)%len(me)] if me else None,clothes=c,x=i*.95-1.4); print("ok",i,[os.path.basename(q) for q in c],"bones",len(r.data.bones))
    except Exception as e: import traceback; traceback.print_exc()
print("BONES",[b.name for b in r.data.bones])
bpy.ops.mesh.primitive_plane_add(size=30); g=bpy.context.object
w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.55,.62,.75,1); w.node_tree.nodes["Background"].inputs[1].default_value=.6
l=bpy.data.lights.new("s","SUN"); l.energy=3; l.angle=.1; o=bpy.data.objects.new("s",l); o.rotation_euler=(.8,.2,.6); C.objects.link(o)
cam=bpy.data.cameras.new("c"); co=bpy.data.objects.new("c",cam); C.objects.link(co); S.camera=co
R_=S.render; R_.engine="CYCLES"; S.cycles.samples=48; S.cycles.use_denoising=True; S.view_settings.view_transform="AgX"; R_.image_settings.file_format="JPEG"
for n,loc,rot,le,res in(("a",(0,-5.2,1.15),(1.5,0,0),40,(1600,1000)),("b",(-.95,-1.5,1.62),(1.55,0,0),60,(1100,1100))):
    co.location=loc; co.rotation_euler=rot; cam.lens=le; R_.resolution_x,R_.resolution_y=res; R_.filepath=f"/home/user/kit/real_test/t1_{n}.jpg"; bpy.ops.render.render(write_still=True)

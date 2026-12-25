ln -sfn "$REPO/lab3d/real" /home/user/real; mkdir -p ~/kit/real_test; bash /home/user/real/setup.sh >/dev/null 2>&1
E=$(/tmp/real/v/bin/python -c "import bpy;print(bpy.utils.user_resource('EXTENSIONS'))" | tail -1)/user_default/mpfb; ls $E/data/targets | tr '\n' ' '; find $E/data /tmp/real/packs/all -ipath "*expression*" -o -ipath "*faceunit*" -o -ipath "*face_unit*" | head -80
cat > /tmp/p.py <<'P'
import sys; sys.path.insert(0,"/home/user/real")
from people import *
c=[find("clothes",x+".mhclo") for x in("toigo_wool_pants","toigo_fisherman_sweater","toigo_ankle_boots_male","jujube_newsboy_cap")]
b,r=human("H",age=.6,skin=find("skins","jartur69_middleage_slavic_male_with_genitals_and_beard.mhmat"),clothes=c)
for o in r.children_recursive:
    if o.type=="MESH":
        print("OBJ",o.name,len(o.data.vertices),[ (m.name,[(n.type,(n.image.name if n.type=="TEX_IMAGE" and n.image else "")) for n in m.node_tree.nodes]) for m in o.data.materials if m])
print("MODS",[ (m.type,m.name) for m in b.modifiers])
import ph
for t,k in(("textures",("leather","fabric","wool","tweed","denim")),("hdris",("puresky","street","sunset")),("models",("suitcase",))): print(t,[n for n in ph.names(t) if any(q in n for q in k)])
P
/tmp/real/v/bin/python /tmp/p.py 2>&1 | grep -E "^(OBJ|MODS|textures|hdris|models|Trace|.*Error)" | cut -c1-2500

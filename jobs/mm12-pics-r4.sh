set -e; O="$REPO/kit/v3d/mm_12_arrow_pillow/pics"; pip install -q pillow "rembg[cpu]"; cd $(mktemp -d); B="https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze"
while read n f; do curl -sfL --retry 3 -o $n.png "$B/hf_20261231_$f.png"; done <<'E'
hanging_2 120124_50e7a06c-4153-4965-8448-feedbb35320f
boon_2 120218_fbf20231-5e92-4b79-9c76-31270c86958d
tear_2 120247_0a7c3d7d-4708-4602-8812-2886d37e89d1
healers_2 120316_79ec397c-2cb3-4ac6-bd41-fb9468e42448
headrest_2 120344_e493f920-81fb-4b9a-8018-15ed991a433b
E
python3 - <<'E'
import glob,os
from PIL import Image
O=os.environ["REPO"]+"/kit/v3d/mm_12_arrow_pillow/pics/"
for p in glob.glob("*.png"): Image.open(p).convert("RGB").save(O+p[:-4]+".jpg",quality=92)
from rembg import remove,new_session
s=new_session("isnet-general-use")
for n in ("hanging_2","headrest_2","healers_2","boon_2"): remove(Image.open(O+n+".jpg"),session=s,only_mask=True).resize((576,1024)).save(O+n+"_m.png"); print("mask",n)
E

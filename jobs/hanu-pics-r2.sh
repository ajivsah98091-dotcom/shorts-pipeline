set -e
O="$REPO/kit/v3d/hanuman_ref"; mkdir -p "$O"; pip install -q pillow "rembg[cpu]"; cd $(mktemp -d); B="https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze"
while read n f; do curl -sfL --retry 3 -o $n.png "$B/hf_$f.png"; done <<'F'
front 20270102_121317_d89232cd-85ae-4efe-895e-35d3c3c4f247
close 20270102_121430_823b0aa5-a586-4c51-9fa7-3a20efada3c9
sea 20270102_121512_76ae40e9-bc14-475f-babb-8ea21a3a8fbc
rock_old 20260930_022828_5c4764a7-3b55-4b6b-8ba8-8990ff3034d0
F
python3 - <<'P'
import glob,os
from PIL import Image
from rembg import remove,new_session
O=os.environ["REPO"]+"/kit/v3d/hanuman_ref/"; s=new_session("isnet-general-use")
for p in glob.glob("*.png"):
    im=Image.open(p).convert("RGB"); im.save(O+p[:-4]+".jpg",quality=92); remove(im,session=s,only_mask=True).resize((576,1024)).save(O+p[:-4]+"_m.png"); print("ok",p,im.size)
P
git -C "$REPO" add "$O"

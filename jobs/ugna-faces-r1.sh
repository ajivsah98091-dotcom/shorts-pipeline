set -e; O="$REPO/kit/v3d/long_mm_02_ugna/faces"; mkdir -p "$O"; pip install -q pillow; cd $(mktemp -d)
B=https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze
curl -sfL --retry 3 -o poet_1.png "$B/hf_20261230_125929_c34317b1-3f6f-4b2d-a60f-e24afca8a497.png"
curl -sfL --retry 3 -o wife_1.png "$B/hf_20261230_130448_dd85a538-1d6f-48d5-93c5-9624f5ec643e.png"
python3 - "$O" <<'P'
import sys,glob,os
from PIL import Image
for p in glob.glob("*.png"): i=Image.open(p).convert("RGB"); print(p,i.size); i.save(os.path.join(sys.argv[1],p[:-4]+".jpg"),quality=93)
P

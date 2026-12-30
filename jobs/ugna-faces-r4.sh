set -e; O="$REPO/kit/v3d/long_mm_02_ugna/faces"; mkdir -p "$O"; pip install -q pillow; cd $(mktemp -d)
curl -sfL --retry 3 -o u_sip.png "https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/hf_20261230_132825_98df6012-d886-492b-974a-b64b05ae153a.png"
curl -sfL --retry 3 -o u_awe.png "https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/hf_20261230_132859_ce67ddae-b234-4c7c-b839-7f439a069e56.png"
curl -sfL --retry 3 -o u_door.png "https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/hf_20261230_132952_f57ea1fa-ab6a-4940-87ba-938f5b661369.png"
python3 -c "
import glob,os
from PIL import Image
for p in glob.glob(\"*.png\"): i=Image.open(p).convert(\"RGB\"); print(p,i.size); i.save(os.path.join(\"$O\",p[:-4]+\".jpg\"),quality=93)"

set -e; O="$REPO/kit/v3d/long_mm_02_ugna/faces"; mkdir -p "$O"; pip install -q pillow; cd $(mktemp -d)
curl -sfL --retry 3 -o t_sing.png "https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/hf_20261230_132503_693d9a92-56ba-4251-9370-451237a74dcf.png"
curl -sfL --retry 3 -o t_scream.png "https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/hf_20261230_132553_439e31e4-d10a-4ae7-ab35-174b04f486b9.png"
python3 -c "
import glob,os
from PIL import Image
for p in glob.glob(\"*.png\"): i=Image.open(p).convert(\"RGB\"); print(p,i.size); i.save(os.path.join(\"$O\",p[:-4]+\".jpg\"),quality=93)"

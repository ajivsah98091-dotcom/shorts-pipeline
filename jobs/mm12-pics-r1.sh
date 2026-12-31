set -e; O="$REPO/kit/v3d/mm_12_arrow_pillow/pics"; mkdir -p "$O"; pip install -q pillow; cd $(mktemp -d); B="https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze"
curl -sfL --retry 3 -o face_1.png "$B/hf_20261231_113908_3157cf86-2835-4ee5-b12b-fafdb21cde8a.png"
curl -sfL --retry 3 -o pillow_1.png "$B/hf_20261231_113932_5146e89b-3e18-40b4-ae77-b5157b34301f.png"
curl -sfL --retry 3 -o arrows_1.png "$B/hf_20261231_114019_a099e2a5-cf56-4b0a-a7ad-de60dd5c7d7c.png"
curl -sfL --retry 3 -o sunrise_1.png "$B/hf_20261231_114110_1f932de9-1795-40ea-b302-d190e7d13b9f.png"
curl -sfL --retry 3 -o arjuna_1.png "$B/hf_20261231_114131_623df55e-88fb-458b-b440-1c4c1447ed03.png"
python3 -c "
import glob,os
from PIL import Image
for p in glob.glob('*.png'): i=Image.open(p).convert('RGB'); print(p,i.size); i.save(os.path.join('$O',p[:-4]+'.jpg'),quality=92)"

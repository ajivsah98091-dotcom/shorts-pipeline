set -e; O="$REPO/kit/v3d/hanuman_ref"; mkdir -p "$O"; pip install -q pillow; cd $(mktemp -d); B="https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze"
while read n f; do curl -sfL --retry 3 -o $n.png "$B/hf_$f.png"; done <<'F'
mid1 20270102_123405_f4cb7502-18b3-43d5-b6c9-a0ec0e220279
mid2 20270102_123449_7429d468-4390-49fc-9648-77b6af608d5f
mid3 20270102_123532_1ffa6730-f2e2-4667-8dd6-87d2c751388f
giant_old 20260930_022828_3da78c56-3c39-467b-bd2e-afdabc70f93f
F
python3 -c "
import glob
from PIL import Image
[Image.open(p).convert(\"RGB\").save(\"$O/\"+p[:-4]+\".jpg\",quality=92) for p in glob.glob(\"*.png\")]"; git -C "$REPO" add "$O"

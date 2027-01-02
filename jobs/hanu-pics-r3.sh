set -e; O="$REPO/kit/v3d/hanuman_ref"; mkdir -p "$O"; pip install -q pillow; cd $(mktemp -d); B="https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze"
while read n f; do curl -sfL --retry 3 -o $n.png "$B/hf_$f.png"; done <<'F'
epic 20270102_122509_bdbd4317-2dbd-4741-ab0d-b90f9e6437e4
epic2 20270102_122556_00022e5f-72e3-4118-80cc-ecc6b8000be3
paint 20270102_122643_76333505-06e4-4bfb-92bc-150148a1770e
F
python3 -c "
import glob
from PIL import Image
[Image.open(p).convert(\"RGB\").save(\"$O/\"+p[:-4]+\".jpg\",quality=92) for p in glob.glob(\"*.png\")]"; git -C "$REPO" add "$O"

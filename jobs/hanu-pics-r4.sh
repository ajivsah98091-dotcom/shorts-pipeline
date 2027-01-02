set -e; O="$REPO/kit/v3d/hanuman_ref"; mkdir -p "$O"; pip install -q pillow; cd $(mktemp -d); B="https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze"
while read n f; do curl -sfL --retry 3 -o $n.png "$B/hf_$f.png"; done <<'F'
van1 20270102_122946_abfb3a47-343d-4bf2-bbf1-e0c6fb78f307
van2 20270102_123028_90e35c58-29e6-4a8f-930a-5911374173c0
van3 20270102_123112_2001f792-1b23-4726-879f-7b716345f510
F
python3 -c "
import glob
from PIL import Image
[Image.open(p).convert(\"RGB\").save(\"$O/\"+p[:-4]+\".jpg\",quality=92) for p in glob.glob(\"*.png\")]"; git -C "$REPO" add "$O"

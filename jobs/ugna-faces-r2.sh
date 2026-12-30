set -e; O="$REPO/kit/v3d/long_mm_02_ugna/faces"; mkdir -p "$O"; pip install -q pillow; cd $(mktemp -d)
B=https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze
curl -sfL --retry 3 -o p1_walk.png "$B/hf_20261230_131145_bcb8cdc0-7a4e-4a02-912e-29cf7bf300a0.png"
curl -sfL --retry 3 -o p1_sing.png "$B/hf_20261230_131216_e300ca1b-411e-455c-bd9f-aac9eee9f5fd.png"
curl -sfL --retry 3 -o p1_door.png "$B/hf_20261230_131321_1b0f1ef9-d1f9-48d4-b0e7-8afae78b8e37.png"
curl -sfL --retry 3 -o p2_thirst.png "$B/hf_20261230_131436_78094b70-9a59-42b2-9875-a1c97cc8240b.png"
curl -sfL --retry 3 -o p3_sip.png "$B/hf_20261230_131511_65319f86-f47f-4247-bf89-12c14eae1b26.png"
curl -sfL --retry 3 -o p3_awe.png "$B/hf_20261230_131545_ae5a60d0-bcb0-45db-aa7f-98abb173fdbe.png"
curl -sfL --retry 3 -o p4_watch.png "$B/hf_20261230_131659_83414d5b-b04e-4a3a-a5c3-0b91cca10bdc.png"
curl -sfL --retry 3 -o p5_wife_angry.png "$B/hf_20261230_131743_50599046-bafa-4bfd-8b06-24476bd90a8e.png"
curl -sfL --retry 3 -o p5_wife_shock.png "$B/hf_20261230_131824_c8e7be9c-d8e9-466f-8681-50ad69beb973.png"
curl -sfL --retry 3 -o p5_scream.png "$B/hf_20261230_131900_a407bc5c-1f3f-401e-9b9b-3a8e58b8b7d4.png"
curl -sfL --retry 3 -o p6_run.png "$B/hf_20261230_131956_3567ed15-117c-4680-ab75-788e9c0bda97.png"
curl -sfL --retry 3 -o p6_forest.png "$B/hf_20261230_132032_e2956b65-7d69-4847-8554-aaee994fc27f.png"
curl -sfL --retry 3 -o p7_beg.png "$B/hf_20261230_132123_f20318a1-5136-4450-bb43-66c6c8b732eb.png"
python3 - "$O" <<'P'
import sys,glob,os
from PIL import Image
for p in glob.glob("*.png"): i=Image.open(p).convert("RGB"); print(p,i.size); i.save(os.path.join(sys.argv[1],p[:-4]+".jpg"),quality=93)
P

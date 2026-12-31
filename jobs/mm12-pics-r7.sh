set -e; O="$REPO/kit/v3d/mm_12_arrow_pillow/pics"; pip install -q pillow; B="https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/hf_20261231"
curl -sfL --retry 3 -o d.png "${B}_121945_1db357e3-9b7c-41af-970b-3be3327ee0ca.png"; python3 -c "from PIL import Image; Image.open('d.png').convert('RGB').save('$O/death_3.jpg',quality=92)"

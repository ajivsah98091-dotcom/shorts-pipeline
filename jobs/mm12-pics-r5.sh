set -e; O="$REPO/kit/v3d/mm_12_arrow_pillow/pics"; pip install -q pillow; curl -sfL --retry 3 -o a.png "https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/hf_20261231_121552_604d1b39-3a3b-44ef-b198-0d081b4af274.png"
python3 -c "from PIL import Image; Image.open('a.png').convert('RGB').save('$O/hanging_3.jpg',quality=92)"

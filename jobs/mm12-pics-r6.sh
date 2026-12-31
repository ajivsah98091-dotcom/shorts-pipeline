set -e; O="$REPO/kit/v3d/mm_12_arrow_pillow/pics"; pip install -q pillow; B="https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/hf_20261231"
curl -sfL --retry 3 -o death_2.png "${B}_121657_a71a3557-77f8-40e8-b628-56ade34c0c44.png"; curl -sfL --retry 3 -o sunrise_3.png "${B}_121730_59b1f021-ac8e-4465-8466-65d962b735f5.png"
python3 -c "from PIL import Image; [Image.open(n+'.png').convert('RGB').save('$O/'+n+'.jpg',quality=92) for n in ('death_2','sunrise_3')]"

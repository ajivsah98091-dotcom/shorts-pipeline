cd /tmp; curl -sL "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip" -o m.zip; mkdir -p m; cd m; unzip -q ../m.zip; ls; find . -maxdepth 3 -type d | head -60; find . -iname "*walk*" -o -iname "*.bvh" | head -20
echo ==API; grep -nE "^    def |staticmethod" src/mpfb/services/humanservice.py services/humanservice.py 2>/dev/null | grep def | cut -c1-260
F=$(find . -name humanservice.py); echo $F; grep -nE "^    def (create_human|deserialize|add_mhclo|set_character|add_builtin|refit|_)" -A8 $F | cut -c1-200 | head -150
grep -rn "def " $(find . -name targetservice.py) | cut -c1-200 | head -40; grep -n "def " $(find . -name locationservice.py) $(find . -name animationservice.py) | cut -c1-200
echo ==PACKS; cd /tmp; B=https://static.makehumancommunity.org/assets/assetpacks
for p in makehuman_system_assets suits01 skins01 skins02 hats01 hats03 shoes01 shoes02 pants01 pants02 shirts01 shirts02 coats01 dress01 hair01 hair02 hair03 poses01 equipment01; do echo "## $p"; curl -sL $B/$p.html -o p.html; grep -oE 'https?://[^"]+\.zip' p.html | sort -u | head -3; done
curl -sL $B.html | grep -oE 'assetpacks/[a-z_0-9]+\.html' | sort -u | tr '\n' ' '

# GitHub runner only: Blender (bpy), MPFB people and CC0 packs into /tmp/real. Nothing of this is committed.
set -e; mkdir -p /tmp/real/packs; cd /tmp/real
sudo apt-get install -y -qq libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libegl1 libxkbcommon0 libsm6 libice6 >/dev/null
pip install -q uv; uv venv -q --python 3.13 v; uv pip install -q --python v/bin/python bpy==5.3.1 pillow
curl -sfL "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip" -o m.zip
EXT=$(v/bin/python -c "import bpy;print(bpy.utils.user_resource('EXTENSIONS'))" | tail -1); mkdir -p "$EXT/user_default/mpfb"; unzip -qo m.zip -d "$EXT/user_default/mpfb"
F=https://files.makehumancommunity.org/asset_packs; F2=https://files2.makehumancommunity.org/asset_packs
for p in makehuman_system_assets:makehuman_system_assets_cc0 suits01:suits01_cc0 skins01:skins01_cc0 skins02:skins02_cc0 hats01:hats01_cc0 shoes01:shoes01_cc0 pants01:pants01_cc0 shirts01:shirts01_cc0 dress01:dress01_cc0 hair01:hair01_cc0; do
  a=${p%%:*}; b=${p##*:}; curl -sfL "$F/$a/$b.zip" -o packs/$b.zip || curl -sfL "$F2/$a/$b.zip" -o packs/$b.zip || { echo "no $b"; continue; }; unzip -qo packs/$b.zip -d packs/all; done

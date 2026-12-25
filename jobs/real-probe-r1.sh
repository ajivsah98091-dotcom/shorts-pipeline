set -x; mkdir -p /tmp/p; cd /tmp/p
curl -sL "https://extensions.blender.org/api/v1/extensions/" -o ext.json; python3 - <<'P'
import json
d=json.load(open("ext.json"))["data"]
for e in d:
    if any(k in (e["id"]+e["name"]).lower() for k in("mpfb","human","mocap","bvh","cloth","crowd")): print(e["id"],e["version"],e.get("blender_version_min"),e.get("license"),e["archive_url"],e["archive_size"])
P
for u in "https://api.polyhaven.com/assets?t=hdris&c=urban" "https://files2.makehumancommunity.org/asset_packs/" "http://files2.makehumancommunity.org/asset_packs/makehuman_system_assets/" "http://mocap.cs.cmu.edu/search.php?subjectnumber=7" "https://static.makehumancommunity.org/assets/assetpacks.html"; do curl -sL -m 30 -A "Mozilla/5.0" -o o.txt -w "%{http_code} %{size_download} $u\n" "$u"; head -c 300 o.txt; echo; done
curl -sL "https://static.makehumancommunity.org/assets/assetpacks.html" | grep -oE 'href="[^"]+"' | head -80
curl -sL -A "Mozilla/5.0" "https://api.polyhaven.com/assets?t=models" | python3 -c "import json,sys; d=json.load(sys.stdin); print(len(d)); print(' '.join(sorted(d)))"

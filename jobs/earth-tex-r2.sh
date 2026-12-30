mkdir -p "$REPO/lab3d/maps/earth"; cd $(mktemp -d); pip install -q pillow numpy 2>/dev/null
g(){ for u in "${@:2}"; do curl -sfL -m 120 -A "Mozilla/5.0" "$u" -o "$1" && file "$1" | grep -qE "image|TIFF|JPEG" && { echo "OK $1 $u $(stat -c%s $1)"; return; }; echo "no $u"; done; }
E=https://eoimages.gsfc.nasa.gov/images/imagerecords; A=https://assets.science.nasa.gov/content/dam/science/esd/eo/images
g day.jpg $E/73000/73776/world.topo.bathy.200408.3x5400x2700.jpg $A/bmng/bmng-topography-bathymetry/august/world.topo.bathy.200408.3x5400x2700.jpg $E/73000/73909/world.topo.bathy.200412.3x5400x2700.jpg
g clouds.jpg $E/57000/57747/cloud_combined_2048.jpg $E/57000/57747/cloud_combined_8192.tif $A/blue-marble/cloud_combined_2048.jpg
g night.jpg $E/144000/144898/BlackMarble_2016_01deg.jpg $E/144000/144898/BlackMarble_2016_3km.jpg
ls -la; python3 - <<'P'
import os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
D=os.environ["REPO"]+"/lab3d/maps/earth/"
for n,w,q in(("day",5400,88),("clouds",4096,86),("night",3600,84)):
    if os.path.exists(n+".jpg"):
        i=Image.open(n+".jpg"); print(n,i.size,i.mode); i=i.convert("L" if n=="clouds" else "RGB"); w=min(w,i.width); i.resize((w,w//2),3).save(D+n+".jpg",quality=q); print(n,os.path.getsize(D+n+".jpg"))
P
cd "$REPO"; git add lab3d/maps/earth 2>/dev/null; ls -la lab3d/maps/earth

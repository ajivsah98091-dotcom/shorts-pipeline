#!/bin/bash
# bash lab3d/props/build.sh <set>   builds lab3d/props/<set>/<set>.sculta -> <set>.glb (needs node; only when a model is new or changed).
# The .glb is committed, so scene.py and the GitHub render never need Sculta. Version fixed on purpose (MIT, github.com/wrong-nebula/sculta).
set -e; cd "$(dirname "$0")/${1:?name of the set}"
[ -f "$1.sculta" ] || { echo "no $1.sculta"; exit 1; }
npx -y sculta-3d@0.6.0 eval --strict --scene --out "$1.glb" "$1.sculta" | grep -vE '^  tags|^diff'
[ "$(stat -c %s "$1.glb")" -lt 5000000 ] || { echo "FAIL: over 5 MB, make it simpler"; exit 1; }

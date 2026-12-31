#!/bin/bash
# GitHub runner. The only line of jobs/<id>.sh:  bash ~/kit/sfx_job.sh <file with the list, path in the repo>      new real sounds for lab3d/sounds, see lab3d/sfx_find.py
set -e
sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1 || true
python3 -m venv /tmp/ev; /tmp/ev/bin/pip install -q torch --index-url https://download.pytorch.org/whl/cpu; /tmp/ev/bin/pip install -q "earshot[listen] @ git+https://github.com/Leonxlnx/earshot@613c86743cc912c1dbbbf7a8c54ac472184b5b05"
cd "$REPO"; trap 'cd "$REPO"; git add lab3d/sounds' EXIT; /tmp/ev/bin/python lab3d/sfx_find.py "$1"

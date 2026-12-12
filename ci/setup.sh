#!/bin/bash
# Prepares a GitHub runner so the kit's scripts work unchanged (they use /home/user/kit, ~/kit, ~/hf).
set -e
R="$GITHUB_WORKSPACE"
sudo apt-get update -qq >/dev/null
sudo apt-get install -y -qq ffmpeg imagemagick sox fonts-noto-color-emoji fonts-dejavu-core >/dev/null
pip install -q "faster-whisper==1.2.1" "av==18.1.0" "ctranslate2==4.8.2" "numpy==2.4.6" "pillow==12.3.0" matplotlib   # same versions as the old sandbox
sudo mkdir -p /home/user && sudo chown "$USER" /home/user
mkdir -p "$R/kit/anim" "$R/hf"
for d in kit hf; do ln -sfn "$R/$d" "/home/user/$d"; ln -sfn "$R/$d" "$HOME/$d"; done
if [ -f "$R/hf/package-lock.json" ]; then
  ( cd "$R/hf" && { [ -d node_modules/hyperframes ] || npm ci --no-audit --no-fund --loglevel=error; } )
  ln -sfn "$R/hf/node_modules" "$R/node_modules"
fi
git config --global user.name "shorts-pipeline-bot"
git config --global user.email "shorts-pipeline-bot@users.noreply.github.com"
echo "setup ok: $(ffmpeg -version | head -1 | cut -c1-40) | node $(node -v) | python $(python3 -V)"

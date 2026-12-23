# Moves finished voice files to the session. Links and audio are encrypted (age), nothing readable is published or logged.
set -eo pipefail
ME=age10g4wkdks043yaar0e2kclaxprx9p2s8edncl9kyjgkrntlseranqkq08ra
W=$(mktemp -d); cd "$W"; sudo apt-get install -y -qq age >/dev/null
age-keygen -o k 2>/dev/null; age-keygen -y k > runner.pub
gh release create "$JOB" -R "$GITHUB_REPOSITORY" --title "$JOB" --notes "encrypted transfer" >/dev/null
gh release upload "$JOB" runner.pub -R "$GITHUB_REPOSITORY" >/dev/null; echo "key published"
for i in $(seq 1 90); do
  git -C "$REPO" fetch -q origin main && git -C "$REPO" show FETCH_HEAD:jobs/$JOB.links.age > links.age 2>/dev/null && [ -s links.age ] && break; sleep 10
done
age -d -i k links.age > links.tsv; echo "links: $(wc -l < links.tsv)"
mkdir out; while IFS=$'\t' read -r n u; do curl -fsSL --retry 3 -o "out/$n.mp3" "$u" || echo "download failed: $n"; done < links.tsv
echo "files: $(ls out/*.mp3 | wc -l)"
python3 - <<'PY'
import glob,json
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8'); r={}
for f in sorted(glob.glob('out/*.mp3')):
    s,i=m.transcribe(f,word_timestamps=True,beam_size=5); w=[{'w':x.word.strip(),'s':round(x.start,2),'e':round(x.end,2)} for g in s for x in g.words]
    r[f[4:6]]={'dur':i.duration,'words':w}
json.dump(r,open('out/words.json','w')); print('transcribed',len(r))
PY
tar cf - out | age -r $ME > voices.tar.age; rm -rf out links.tsv k
echo "$W/voices.tar.age" >> "$PUBLISH"; ls -l voices.tar.age | awk '{print $5}'

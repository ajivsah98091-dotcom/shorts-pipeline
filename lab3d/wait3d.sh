#!/bin/bash
# bash lab3d/wait3d.sh <id> [minutes=9]   Waits for the result of lab3d/jobs/<id>.txt.
# exit 0 result is there (read result=PASS|FAIL|UNKNOWN) | 3 still rendering, call again | 4 the render ended without a result (UNKNOWN) | 5 no render was started
cd "$(git rev-parse --show-toplevel)"; ID="$1"; END=$(( $(date +%s)+${2:-9}*60 )); R=$(git remote get-url origin | sed -E 's#.*github.com[/:]##; s#\.git$##'); N=0; MISS=0
while :; do
  git fetch -q origin main
  if git show FETCH_HEAD:lab3d/jobs/$ID.status 2>/dev/null; then git pull -q --rebase --autostash origin main; exit 0; fi
  SHA=$(git log FETCH_HEAD -1 --format=%H -- lab3d/jobs/$ID.txt); AT=$(git log FETCH_HEAD -1 --format=%ct -- lab3d/jobs/$ID.txt)
  [ -z "$SHA" ] && { echo "the job file $ID.txt is not on GitHub: push it first"; exit 5; }
  # the run belongs to the commit with the job file or to a later one of the same push
  ST=$(gh api "repos/$R/actions/workflows/video3d.yml/runs?per_page=20" -q '.workflow_runs[]|[.head_sha,.status,(.conclusion//"-")]|@tsv' 2>/dev/null | while read -r h s c; do git merge-base --is-ancestor "$SHA" "$h" 2>/dev/null && echo "$s $c"; done | tail -1)
  case "$ST" in
    completed*) N=$((N+1)); if [ $N -ge 4 ]; then echo "result=UNKNOWN the render ended ($ST) but left no result"; gh api "repos/$R/releases/tags/$ID" -q '.assets[].browser_download_url' 2>/dev/null | grep '^https'; exit 4; fi;;
    "") MISS=$((MISS+1)); if [ $MISS -ge 9 ] && [ $(( $(date +%s)-AT )) -gt 300 ]; then echo "result=UNKNOWN GitHub started no render for $ID"; exit 5; fi;;
  esac
  [ "$(date +%s)" -ge "$END" ] && { echo "still rendering (${ST:-not started yet})"; exit 3; }
  sleep 20
done

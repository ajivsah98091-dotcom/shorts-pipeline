#!/bin/bash
# Session side. Usage: bash ci/wait.sh <id> [timeout_min=25]
# Call right after pushing jobs/<id>.sh. Waits until the runner has written jobs/<id>.status for THIS push,
# pulls the results and prints status, urls and the log tail. Exit 0 = job script succeeded.
ID="$1"; T="${2:-25}"; cd "$(git rev-parse --show-toplevel)" || exit 2
SHA=$(git rev-parse HEAD); END=$(( $(date +%s) + T*60 ))
while [ "$(date +%s)" -lt "$END" ]; do
  git fetch -q origin main 2>/dev/null
  if git show FETCH_HEAD:jobs/$ID.status 2>/dev/null | grep -q "trigger=$SHA"; then
    git pull -q --rebase --autostash origin main || { echo "WARN: pull failed - showing the remote copy"; git checkout FETCH_HEAD -- "jobs/$ID.status" "jobs/$ID.log" "jobs/$ID.urls" 2>/dev/null; }
    echo "== status"; cat "jobs/$ID.status"; echo "== urls"; cat "jobs/$ID.urls" 2>/dev/null
    echo "== log (tail)"; tail -n 40 "jobs/$ID.log"
    grep -q " rc=0 " "jobs/$ID.status"; exit $?
  fi
  sleep 20
done
echo "TIMEOUT after $T min waiting for jobs/$ID.status (trigger $SHA)."
gh run list -R "$(git remote get-url origin | sed -E 's#.*github.com[/:]##; s#\.git$##')" -L 3 2>/dev/null
exit 3

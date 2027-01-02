#!/bin/bash
# Usage (runner only): bash ci/run_jobs.sh <id> [<id> ...]
# For each id: runs jobs/<id>.sh from /home/user (like the old sandbox), writes jobs/<id>.log + jobs/<id>.status,
# uploads every path listed in $PUBLISH to the GitHub Release "<id>" and writes the public URLs to jobs/<id>.urls,
# then commits kit/ hf/ jobs/ back to the branch it was started on (normally main).
R="$GITHUB_WORKSPACE"; REPO_SLUG="$GITHUB_REPOSITORY"
[ $# -eq 0 ] && { echo "no jobs"; exit 0; }
FAILED=0
for ID in "$@"; do
  S="$R/jobs/$ID.sh"; [ -f "$S" ] || { echo "missing $S"; FAILED=1; continue; }
  export JOB="$ID" REPO="$R" PUBLISH="$RUNNER_TEMP/publish_$ID.txt"; : > "$PUBLISH"
  echo "::group::job $ID"; START=$(date +%s)
  ( cd /home/user && timeout 50m bash "$S" ) > "$R/jobs/$ID.full.log" 2>&1; RC=$?
  cat "$R/jobs/$ID.full.log"; echo "::endgroup::"
  tail -c 60000 "$R/jobs/$ID.full.log" > "$R/jobs/$ID.log"; rm -f "$R/jobs/$ID.full.log"
  : > "$R/jobs/$ID.urls"
  while read -r P; do
    [ -z "$P" ] && continue; F="$P"; [ -f "$F" ] || F="/home/user/$P"; [ -f "$F" ] || F="$R/$P"
    if [ -f "$F" ]; then
      gh release view "$ID" -R "$REPO_SLUG" >/dev/null 2>&1 || gh release create "$ID" -R "$REPO_SLUG" --title "$ID" --notes "Render output of jobs/$ID.sh" >/dev/null
      gh release upload "$ID" "$F" -R "$REPO_SLUG" --clobber >/dev/null && \
        echo "https://github.com/$REPO_SLUG/releases/download/$ID/$(basename "$F")" >> "$R/jobs/$ID.urls"
    else echo "PUBLISH: not found $P" >> "$R/jobs/$ID.log"; fi
  done < "$PUBLISH"
  printf 'job=%s rc=%s secs=%s trigger=%s run=%s/%s/actions/runs/%s\n' "$ID" "$RC" "$(( $(date +%s)-START ))" "$GITHUB_SHA" "$GITHUB_SERVER_URL" "$REPO_SLUG" "$GITHUB_RUN_ID" > "$R/jobs/$ID.status"
  [ $RC -ne 0 ] && FAILED=1
done
cd "$R"
# never commit big binaries by accident (renders go to Releases)
find kit hf jobs -type f -size +20M -not -path '*/node_modules/*' -print 2>/dev/null | while read -r f; do echo "$f" >> .git/info/exclude; done
git add -A kit hf jobs 2>/dev/null
git commit -q -m "results: $*" || echo "nothing to commit"
for i in 1 2 3 4 5; do git pull -q --rebase origin "${GITHUB_REF_NAME:-main}" && git push -q origin "HEAD:${GITHUB_REF_NAME:-main}" && break; sleep $((i*3)); done
exit $FAILED

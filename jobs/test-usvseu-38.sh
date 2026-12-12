# Parity test 2026-12-12: re-render US vs EU #38 (built in the Higgsfield sandbox this morning) on the GitHub runner.
set -e
curl -sfL -o /tmp/v.tgz "https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/c4226e06-a3f4-4aa0-9b96-a9fd1720d898.gz"
echo "f6649f6679a8aa554f18be50dc74fa4367b9365357604310298ec50bb15ddd62  /tmp/v.tgz" | sha256sum -c -
mkdir -p /tmp/v && tar xzf /tmp/v.tgz -C /tmp/v && cp /tmp/v/kit/usvseu_38/*.mp3 ~/kit/usvseu_38/
bash ~/kit/usvseu_snap.sh 38 "WHO GETS YOUR GERMAN PARCELS"
bash ~/kit/usvseu_render.sh 38
# try 2: ubuntu-24.04, qa details
# try 3: pinned whisper/av

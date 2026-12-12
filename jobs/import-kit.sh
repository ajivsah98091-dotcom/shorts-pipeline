# one-time import of the kit from the old Higgsfield sandbox (2026-12-12)
set -e
curl -sfL -o /tmp/k.tgz "https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/6273d186-38f0-463c-a59f-e093ff28f4a5.gz"
echo "e1ae3fdb14736384afc6b4ffadad2c77a158090df5c52bb067ab2a939f13aaa8  /tmp/k.tgz" | sha256sum -c -
tar xzf /tmp/k.tgz -C "$REPO"
echo "imported $(tar tzf /tmp/k.tgz | wc -l) files"
du -sh "$REPO/kit" "$REPO/hf"
# trigger 2

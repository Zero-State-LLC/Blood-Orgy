#!/usr/bin/env bash
# Exercise the Linux x86-64 adapter in a temporary directory. No system install.
set -euo pipefail
bin=$(realpath "$1")
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
pin=scripts/blooddb-linux.json
tag=$(jq -er .tag "$pin")
digest=$(jq -er .sha256 "$pin")
[[ "$tag" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ && "$digest" =~ ^[0-9a-f]{64}$ ]]
asset="blooddb-$tag-linux-x86_64"
curl -fsSL --retry 3 --max-time 120 "https://github.com/0xkernveil/BloodDB/releases/download/$tag/$asset.tar.gz" -o "$tmp/db.tgz"
echo "$digest  $tmp/db.tgz" | sha256sum -c -
tar -xzf "$tmp/db.tgz" -C "$tmp" --strip-components=1 "$asset/blooddb"
test -f "$tmp/blooddb" && test ! -L "$tmp/blooddb" || exit 1
test "$("$tmp/blooddb" --version)" = "blooddb ${tag#v}"
export SYNORGY_HOME="$tmp/home"
mkdir -p "$SYNORGY_HOME"
python3 -B scripts/verify_phase2_ecosystem.py --bin "$bin" --blooddb "$tmp/blooddb"
for suite in mcp_parity phase3_ecosystem phase4_ecosystem xade_acp_integration; do
  python3 -B "scripts/verify_$suite.py" --bin "$bin"
done

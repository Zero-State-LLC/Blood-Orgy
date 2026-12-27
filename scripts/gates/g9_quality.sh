#!/bin/sh
set -eu
export PATH="/home/myslef/.blood/bin:/home/myslef/.local/bin:$PATH"
ROOT="$(CDPATH='' cd -- "$(dirname -- "$0")/../.." && pwd)"
cd "$ROOT"

blood check
blood lint
blood test --release
blood build blood_orgy.main --opt 3 -o /tmp/blood-orgy-release
/tmp/blood-orgy-release --version
ln -sfn /tmp/blood-orgy-release /tmp/borg
/tmp/borg --version

BIN_BYTES="$(wc -c < /tmp/blood-orgy-release | tr -d ' ')"
MAX_BYTES=8388608
if [ "$BIN_BYTES" -ge "$MAX_BYTES" ]; then
    echo "FAIL: /tmp/blood-orgy-release is ${BIN_BYTES} bytes (budget: < ${MAX_BYTES} bytes / 8 MiB)" >&2
    exit 1
fi
echo "ok: release binary size ${BIN_BYTES} bytes (< ${MAX_BYTES} bytes / 8 MiB)"

for doc in README.md AGENTS.md ECOSYSTEM.md THIRD_PARTY_NOTICES.md docs/ARCHITECTURE.md docs/MCP_TOOLS.md docs/BENCHMARKS.md; do
    test -s "$doc" || { echo "FAIL: missing or empty $doc" >&2; exit 1; }
done
echo "ok: G9 quality, lint, release tests, release binary, borg alias, size budget, and docs verified"

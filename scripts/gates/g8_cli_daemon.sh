#!/bin/sh
set -eu
export PATH="/home/myslef/.blood/bin:/home/myslef/.local/bin:$PATH"
ROOT="$(CDPATH='' cd -- "$(dirname -- "$0")/../.." && pwd)"
cd "$ROOT"

BIN="/tmp/blood-orgy-g8"
blood build blood_orgy.main -o "$BIN"
python3 scripts/verify_cli_daemon.py --bin "$BIN"

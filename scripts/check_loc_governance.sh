#!/bin/sh
set -eu

ROOT="$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$ROOT"

DEFAULT_CEILING=1000
FAIL=0

ceiling_for() {
    case "$1" in
        pkg/psy_domain/overlay_watch.blood) echo 4100 ;;
        pkg/psy_domain/starlark_vm.blood) echo 1600 ;;
        pkg/psy_coord/coord_swarm.blood) echo 1700 ;;
        pkg/psy_coord/coord_cdp.blood) echo 1650 ;;
        pkg/psy_coord/coord_pool_actions.blood) echo 1600 ;;
        pkg/psy_coord/coord.blood) echo 1250 ;;
        pkg/psy_coord/coord_platform.blood) echo 1650 ;;
        pkg/psy_net/cdp.blood) echo 1800 ;;
        pkg/psy_net/http.blood) echo 1550 ;;
        pkg/psy_mcp/http_server.blood) echo 1100 ;;
        *) echo "$DEFAULT_CEILING" ;;
    esac
}

for dir in pkg/psy_coord pkg/psy_domain pkg/psy_mcp pkg/psy_net; do
    test -d "$dir" || continue
    for file in "$dir"/*.blood; do
        test -f "$file" || continue
        lines="$(wc -l < "$file" | tr -d ' ')"
        max="$(ceiling_for "$file")"
        if [ "$lines" -gt "$max" ]; then
            echo "FAIL: $file has $lines LOC (ceiling: $max)" >&2
            FAIL=1
        fi
    done
done

if [ "$FAIL" -ne 0 ]; then
    exit 1
fi
echo "ok: LOC governance ceilings satisfied across pkg/psy_coord, pkg/psy_domain, pkg/psy_mcp, pkg/psy_net"

# Blood 0.0.25 pinned ecosystem packages and BloodDB adapter boundary

Status: accepted

We upgrade our SHA256-pinned Blood toolchain from `0.0.23` to **`0.0.25`** because the Phase 2 Apache-2.0 community packages (`adonm/blood-inet`, `adonm/blood-bm25`, `adonm/blood-hnsw`) target `v0.0.25`. On our codebase, the upgrade required a single `.clone()` fix in `pkg/psy_coord/coord_platform.blood` with zero breaking API rewrites.

We split Phase 2 dependencies strictly along Blood's compile-time capability boundaries:
- **`adonm/blood-inet`** (`Apache-2.0`, `caps: []`) and **`adonm/blood-bm25`** (`Apache-2.0`, `caps: []`, dep `bitmap`) link directly into pure `pkg/psy_domain`, preserving `pure_caps_packages == 3` (`psy_types`, `psy_vision`, `psy_domain`).
- **`adonm/blood-hnsw`** (`Apache-2.0`, `caps: [.Scheduler]`) links into `pkg/psy_storage` (adding `.Scheduler` to `psy_storage`'s capability set and downstream dependency declarations, keeping `psy_domain` strictly `caps: []`).
- **`0xkernveil/BloodDB`** (`MIT`, `v0.7.0`, 47-file standalone engine with `entry: "blooddb.main"`) integrates as an optional external CLI **Ecosystem Adapter** in `pkg/psy_net/blooddb.blood` rather than being linked into `psy_storage` or the core binary. This keeps `psy_storage` free of `.Process`, keeps the core `-O3` release binary under `< 8 MiB`, and degrades honestly to `"blooddb_unavailable"` when the `blooddb` binary is absent.

## Considered Options

- **Stay on Blood `0.0.23`:** Rejected because `blood-inet`, `blood-bm25`, and `blood-hnsw` target `0.0.25` and rely on `0.0.24`/`0.0.25` ownership and `std.sys.ip` APIs.
- **Link `blood-hnsw` into `pkg/psy_domain`:** Rejected because `hnsw` declares `caps: [.Scheduler]`, which would drop `pure_caps_packages` from `3` to `2` and violate the `pawl.toml` ratchet.
- **Vendor or statically link `BloodDB`:** Rejected because it is a 47-file application (`blooddb.main`) requiring `.Env`, `.Stdio`, `.Fs`, `.Random`, `.Clock` and would bloat the core binary and couple `psy_storage` to an external storage format.

## Consequences

- `package.lock` pins exact Git commits and BLAKE3 hashes for `inet`, `bm25`, `bitmap`, and `hnsw`, and CI runs `blood pkg fetch` prior to `blood check` / `blood test --release` / `blood build`.
- `psy_storage` holds `.Scheduler` alongside `[.Fs, .Env, .Random, .Clock]` (still zero `.Net` / `.Process`).
- `memory_manage` exposes additive `search` and `branch_*` actions without altering `pkg/psy_mcp/catalog.blood` or breaking the 75-tool core surface.

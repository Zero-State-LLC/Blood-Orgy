---
title: Phase 2 Blood 0.0.25 deps split by capability boundary and BloodDB CLI adapter
author: Daniel
date: 2026-12-27
branch: feat/blood-orgy-phase2-pure-caps
id: l-88fb4107
scope: repo
status: active
src: agent
touches:
  - AGENTS.md
  - CODING_STANDARDS.md
  - README.md
  - docs/ATLAS.md
  - docs/MCP_TOOLS.md
  - docs/adr/0009-blood-0-0-25-pinned-ecosystem-and-blooddb-adapter.md
  - pkg/psy_coord/coord_memory.blood
  - pkg/psy_coord/psy_coord_memory_tests.blood
  - pkg/psy_domain/policy.blood
  - pkg/psy_net/blooddb.blood
---

## Decided
- Upgrade pinned Blood toolchain to `0.0.25` and run `blood pkg fetch` in CI before checks, tests, and builds.
- Pin `adonm/blood-inet` (`caps: []`) and `adonm/blood-bm25` (`caps: []`, transitive `bitmap`) inside pure `pkg/psy_domain` to preserve `pure_caps_packages == 3`.
- Pin `adonm/blood-hnsw` (`caps: [.Scheduler]`) inside `pkg/psy_storage` (adding `.Scheduler` to downstream dep declarations), leaving `psy_domain` pure.
- Integrate `0xkernveil/BloodDB` (`MIT`, `v0.7.0`, 47-file standalone engine) as an external CLI adapter in `pkg/psy_net/blooddb.blood` (`std.sys.Process` arg arrays, honest `blooddb_unavailable` when absent) to keep `psy_storage` free of `.Process` and keep the `-O3` binary under `8 MiB`.
- `package.lock` stores `blake3:` hashes (not SHA256); `THIRD_PARTY_NOTICES.md` and `ADR-0009` mirror that format.

## Watch out
- On WSL, `PATH` contains dozens of slow `/mnt/c/...` 9P directories; use `find_in_path_filtered(exe, true)` inside `ecosystem.blood` and `blooddb.blood` to skip `/mnt/` on POSIX while preserving Windows `;`/`\` `PATH` splitting.
- In `BloodDB`, explicitly setting `BLOODDB_BIN` to a missing path forces offline mode (returns `.None`) instead of falling back to `~/.local/bin/blooddb`.

## In the code:
- `pkg/psy_domain/package.blood`, `pkg/psy_storage/package.blood`, `package.lock`
- `pkg/psy_net/blooddb.blood`, `pkg/psy_net/launcher.blood` (`find_in_path_filtered`), `pkg/psy_net/ecosystem.blood`
- `pkg/psy_coord/coord_memory.blood`, `docs/adr/0009-blood-0-0-25-pinned-ecosystem-and-blooddb-adapter.md`

# Pawl debt log

Append-only record of every baseline change, newest last. Pawl writes this
file. A human reviews every entry marked LOOSENED.

- **2026-12-25 · v9.0.1 release bump (owner-approved):** Updated expected version string assertions from `"9.0.0"` to `"9.0.1"` in `pkg/psy_types/psy_types_tests.blood` and `pkg/psy_mcp/psy_mcp_tests.blood` to match `VERSION`, all 9 `package.blood` manifests, and `psy_types.VERSION`. No ratchet thresholds loosened.
- **2026-12-27 · v10.0.0-alpha.1 Blood-Orgy Phase 1 rename (owner-approved):** Renamed `app/psycursis` → `app/blood_orgy`, updated CI/gate/release build targets to `blood_orgy.main` (`blood-orgy` / `borg` alias), lifted the exact-75 MCP assertion to `>= 75` (preserving exact `core`/`browser`/`qa` subset counts), and added `--doctor` `"ecosystem"` discovery plus the `< 8 MiB` binary budget. No ratchet thresholds loosened.
- **2026-12-27 · v10.0.0-alpha.2 Blood-Orgy Phase 2 ecosystem deps (owner-approved):** Upgraded pinned Blood toolchain `0.0.23` → `0.0.25`, added `blood pkg fetch` to `.github/workflows/ci.yml` & `release.yml`, pinned Apache-2.0 packages `inet` (`caps: []`), `bm25` (`caps: []`), and `hnsw` (`caps: [.Scheduler]`, in `psy_storage`), added optional MIT `BloodDB` CLI adapter (`pkg/psy_net/blooddb.blood`), and recorded `ADR-0009`. `pure_caps_packages == 3` and all ratchet thresholds unchanged.

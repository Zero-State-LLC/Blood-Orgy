# Spec 09 — Blood-Orgy Phase 2 (`v10.0.0-alpha.2`): Blood `0.0.25`, Pure `caps: []` Packages, SIMD `hnsw` & `BloodDB`

Originating plan: `blood_orgy_plan.md` (Phase 2) and ADR-0009.

## Requirements

1. **Toolchain upgrade (`0.0.23` → `0.0.25`) & version bump (`10.0.0-alpha.1` → `10.0.0-alpha.2`):**
   - Upgrade local dev, `.github/workflows/ci.yml`, and `.github/workflows/release.yml` to SHA256-pinned Anomaly Blood **`0.0.25`**.
   - Run `blood pkg fetch` in CI before checks/builds/tests with zero `CI_BYPASS` flags.
   - Bump `VERSION`, all 9 `package.blood` manifests, `pkg/psy_types/version.blood`, `pkg/psy_types/psy_types_tests.blood`, and `pkg/psy_mcp/psy_mcp_tests.blood` to **`10.0.0-alpha.2`**.

2. **Slice 1 — Pure `caps: []` CIDR & SSRF hardening (`adonm/blood-inet`):**
   - Pin `adonm/blood-inet` (`Apache-2.0`, `caps: []`, `rev: "90bcd21bba2a2b78d6f15814ec408ef609c370a9"`) in `pkg/psy_domain/package.blood`.
   - Expose `parse_cidr`, `ip_in_cidr`, and `canonicalize_ip` in `pkg/psy_domain/policy.blood`.
   - Upgrade `is_local_host`, `is_tailscale_host`, `is_metadata_or_link_local_host`, and `is_url_allowed` (supporting CIDR entries in `allowed_hosts`) while preserving `caps: []` on `pkg/psy_domain`.

3. **Slice 2 — Pure `caps: []` BM25 + RRF + 32-dim deterministic embedding (`adonm/blood-bm25`):**
   - Pin `adonm/blood-bm25` (`Apache-2.0`, `caps: []`, `rev: "48d41c2d009e4bb7f59224abda11af0fd1e08025"`) in `pkg/psy_domain/package.blood`.
   - Add `pkg/psy_domain/hybrid_retrieval.blood` exporting `HybridDoc`, `HybridHit`, `ScoredId`, `search_bm25`, `embed_text_32d` (32-dim L2-normalized deterministic vector; zero vector on empty), and `fuse_rrf` (deterministic tie-breaking).

4. **Slice 3 — SIMD `adonm/blood-hnsw` hybrid memory search (`pkg/psy_storage`, `pkg/psy_coord`):**
   - Pin `adonm/blood-hnsw` (`Apache-2.0`, `caps: [.Scheduler]`, `rev: "7bd304ba85d385d1e160ff39ef82299d65bdde99"`) in `pkg/psy_storage/package.blood`, adding `.Scheduler` to `psy_storage` caps and downstream dep declarations.
   - Add `pkg/psy_storage/hybrid_memory.blood` exporting `hybrid_search_memory` combining `psy_domain.search_bm25`, `psy_domain.embed_text_32d`, `hnsw.Index` (cosine metric), and `psy_domain.fuse_rrf`.
   - Add `pkg/psy_coord/coord_memory.blood` handling `memory_manage(action="search", query=..., top_k=...)`, delegated from `tool_memory_manage`.

5. **Slice 4 — `0xkernveil/BloodDB` external adapter, ecosystem discovery & E2E smoke:**
   - Add `pkg/psy_net/blooddb.blood` with strict `validate_blooddb_name`, `discover_blooddb` (`BLOODDB_BIN` → `~/.local/bin/blooddb` → `PATH`), and arg-array subprocess wrappers (zero shell interpolation): `blooddb_init`, `blooddb_branch_create`, `blooddb_branch_list`, `blooddb_put`, `blooddb_diff`, `blooddb_merge`.
   - Extend `pkg/psy_net/ecosystem.blood` `discover_ecosystem_json()` with `"phase2"` (`inet`, `bm25`, `hnsw`, `blooddb`).
   - Extend `memory_manage` (via `pkg/psy_coord/coord_memory.blood`) with `branch_create`, `branch_list`, `branch_sync`, `branch_diff`, `branch_merge` (`dry_run`, `json_fields`), rejecting invalid branch names with `InvalidInput` and returning `{"ok":false,"error":"blooddb_unavailable",...}` when absent.
   - Add `scripts/verify_phase2_ecosystem.py` testing `--doctor` `ecosystem.phase2`, hybrid `search`, graceful `blooddb_unavailable` degradation, and live BloodDB branch/diff/merge roundtrip when `blooddb` is installed.
   - Update `THIRD_PARTY_NOTICES.md` (with pinned `rev`, `hash`, `caps`, license), `ECOSYSTEM.md`, `PAWL_DEBT.md` (zero loosened thresholds), `README.md`, `CHANGELOG.md`, `docs/ATLAS.md`, `CODING_STANDARDS.md`, `AGENTS.md`.

## Public Seams Under Test

- `psy_domain.{ip_in_cidr, canonicalize_ip, is_tailscale_host, is_metadata_or_link_local_host, is_url_allowed}` — catches CIDR/IPv6 bypasses and SSRF regressions (`caps: []`).
- `psy_domain.{search_bm25, embed_text_32d, fuse_rrf}` — catches lexical ranking, embedding norm/determinism, and RRF fusion bugs (`caps: []`).
- `psy_storage.hybrid_search_memory` & `coord.tool_memory_manage(action="search")` — catches BM25+HNSW+RRF integration and empty-memory edge cases.
- `psy_net.{validate_blooddb_name, discover_blooddb, discover_ecosystem_json}` & `coord.tool_memory_manage(action="branch_*")` — catches arg injection, missing-binary crash, and ecosystem JSON regressions.
- `scripts/verify_phase2_ecosystem.py` — end-to-end MCP stdio smoke over compiled `-O3` binary.

## Preserved Invariants

- `pure_caps_packages == 3` (`psy_types`, `psy_vision`, `psy_domain` stay `caps: []`).
- `mcp_tool_count == 75` (exact `15/35/47/75` core surface; `pkg/psy_mcp/catalog.blood` untouched).
- `overlay_unsafe_dom_sinks == 0`, `swarmsight_forbidden_ui_labels == 0` (`overlay_watch.blood` and `assets/` untouched).
- Core `-O3` release binary strictly `< 8 MiB` (`8,388,608` bytes).
- Zero `NONE`, `NOASSERTION`, GPL, or `MITNC-1.0` vendoring.

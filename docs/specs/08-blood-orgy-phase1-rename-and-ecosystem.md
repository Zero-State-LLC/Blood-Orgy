# Spec 08 — Blood-Orgy Phase 1 (`v10.0.0-alpha.1`): In-Place Rename & Ecosystem Discovery

Originating plan: `blood_orgy_plan.md` (Phase 1) and ADR-0008.

## Requirements

1. **Package & version rename (`9.3.1` → `10.0.0-alpha.1`):**
   - Move `app/psycursis` → `app/blood_orgy`.
   - Update `VERSION`, `workspace.blood`, `app/blood_orgy/package.blood` (`name: "blood_orgy"`, `entry: "blood_orgy.main"`), all 8 `pkg/*/package.blood`, `pkg/psy_types/version.blood`, and `pkg/psy_types/psy_types_tests.blood`.
   - Update `app/blood_orgy/main.blood`: `namespace blood_orgy`, `--version` prints `blood-orgy <VERSION>`, stderr prefixes `blood-orgy:`, `self_path` fallback `"blood-orgy"`, default `otlp_service_name` `"blood-orgy"`.
   - Stay pinned on Blood toolchain **`0.0.23`**.

2. **Environment variable precedence (`BLOOD_ORGY_*` primary, `PSYCURSIS_*` fallback):**
   - `pkg/psy_storage/storage.blood`: `default_state_dir()` checks `BLOOD_ORGY_HOME` → `PSYCURSIS_HOME` → `$HOME/.blood-orgy` → `.blood-orgy`, via a pure testable helper `resolve_state_dir`.
   - `app/blood_orgy/main.blood`: `BLOOD_ORGY_DAEMON_DIR` → `PSYCURSIS_DAEMON_DIR`, `BLOOD_ORGY_XADE_MEMORY` → `PSYCURSIS_XADE_MEMORY`, `BLOOD_ORGY_OTLP_ENDPOINT` → `PSYCURSIS_OTLP_ENDPOINT` → `OTEL_EXPORTER_OTLP_ENDPOINT`, `BLOOD_ORGY_OTLP_BEARER_TOKEN` → `PSYCURSIS_OTLP_BEARER_TOKEN`, `BLOOD_ORGY_ENV` → `PSYCURSIS_ENV` → `"local"`.
   - `pkg/psy_backends/native_adapters.blood`: `BLOOD_ORGY_NOCA_BIN` → `PSYCURSIS_NOCA_BIN`.
   - `pkg/psy_backends/universal_surface.blood`: `BLOOD_ORGY_CDP_URL` → `PSYCURSIS_CDP_URL`.
   - `pkg/psy_coord/coord_cdp.blood`: `BLOOD_ORGY_PROFILE_PASSPHRASE` → `PSYCURSIS_PROFILE_PASSPHRASE`.

3. **Ecosystem discovery (`--doctor`) & exact-75 ceiling lift:**
   - Add `pkg/psy_net/ecosystem.blood` exporting `discover_ecosystem_json() -> str needs { std.sys.Env, std.sys.Fs }` reporting:
     - `wave0`: `blood_browser`, `bloodwright`, `devour`, `pawl_blood`.
     - `optional_adapters`: `argos`, `blood_computer_use`, `blood_mcp`, `bloodmotion`, `bloodshot`, `batatui`, `blood_transfusion`, `bloodleaks`.
     - `pure_caps_planned`: `["adonm/blood-inet","adonm/blood-hnsw","adonm/blood-bm25","0xkernveil/BloodDB"]`.
     - `license_policy`: `"MIT/Apache-2.0 only; zero MITNC-1.0/GPL/unlicensed vendoring"`.
   - `pkg/psy_mcp/harness.blood`: default `exe` fallback `"blood-orgy"`, `n_full >= 75` in `self_ok`, `tracking_issue` pointing to `https://github.com/Zero-State-LLC/Blood-Orgy/issues/8`, `"ecosystem":${psy_net.discover_ecosystem_json()}` in `run_doctor_with_cfg`.
   - Verification scripts (`verify_mcp_parity.py`, `verify_cli_daemon.py`, `verify_windows_uia_smoke.ps1`) accept `full >= 75`, exact `core`/`browser`/`qa` counts, `blood-orgy` `--version`, `borg` symlink alias, and `"ecosystem"` in `--doctor`.

4. **Gates, workflows, docs & size budget:**
   - Update `scripts/gates/{g1,g6,g7,g8,g9}*.sh` to build `blood_orgy.main` and check `< 8 MiB` (`8,388,608` bytes) + `borg` symlink + `ECOSYSTEM.md` + `THIRD_PARTY_NOTICES.md` in `g9_quality.sh`.
   - Update `.github/workflows/{ci,release}.yml` for `blood-orgy` targets, `< 8 MiB` check, and `"Blood-Orgy ${GITHUB_REF_NAME}"` release title. Never weaken `pawl-blood-ratchet` or add `CI_BYPASS` flags.
   - Update `pawl.toml` comment (zero loosened metrics) and append owner-approved record to `PAWL_DEBT.md`.
   - Add `ECOSYSTEM.md` and `THIRD_PARTY_NOTICES.md`; update `README.md`, `AGENTS.md`, `CODING_STANDARDS.md`, `CHANGELOG.md`, `docs/ATLAS.md`, `docs/MCP_TOOLS.md`, `examples/devour-uptime.json`.

5. **Post-merge Phase 1 completion:**
   - Rename `Zero-State-LLC/Psycursis-blood` → `Zero-State-LLC/Blood-Orgy` in-place after PR merges green.
   - Add GitHub topics: `blood-lang`, `mcp`, `multi-agent`, `browser-automation`.
   - Submit PR adding `Blood-Orgy` to `ExtraBinoss/awesome-blood`.

## Public Seams Under Test

- `psy_types.VERSION` (unit test) — catches version drift across manifests and CLI.
- `psy_storage.resolve_state_dir` / `default_state_dir` (unit test) — catches env fallback precedence bugs.
- `psy_net.discover_ecosystem_json` (unit test) — catches malformed JSON or missing Wave 0/adapter keys.
- `psy_mcp.run_doctor` / `render_client_config` (unit test) — catches `--doctor` schema, `full >= 75`, and config default regressions.
- Compiled binary CLI / MCP stdio & HTTP (`verify_cli_daemon.py`, `verify_mcp_parity.py`, `g9_quality.sh`) — catches `blood-orgy` / `borg` symlink, wire compatibility, and `< 8 MiB` size regressions.

## Out of Scope / Preserved Invariants

- Do **NOT** modify `pkg/psy_domain/overlay_watch.blood`, `assets/decks/*.html`, or `assets/overlay/*.js` (`swarmsight_forbidden_ui_labels` must remain `0`).
- Do **NOT** rename `psycursis://` URIs, `psycursis_quickstart` prompt, `psycursis_` metrics, or MCP `serverInfo.name` (`"psycursis"`).
- Do **NOT** modify `pkg/psy_mcp/catalog.blood`.
- Do **NOT** bump Blood toolchain off `0.0.23` or add Phase 2–4 dependencies yet.

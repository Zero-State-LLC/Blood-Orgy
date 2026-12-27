# Spec 11 — Blood-Orgy Phase 4 GA (`v10.0.0`): Pure `yamux`/`raft`, Proof Reels, TUI, Local GGUF & Security Sandbox

Originating plan: `blood_orgy_plan.md` (Phase 4) and `ADR-0011`.

## Pinned Phase 4 Community References (`2026-12-27`)

**Pure `caps: []` pinned packages (`package.lock`):**
- `AnonJon/blood-yamux` (`MIT`, `path: "core"`, `341199ccc72225107a70cfd34cde9787ba595cb0`, `caps: []`)
- `AnonJon/blood-raft` (`MIT`, `path: "core"`, `3b460e93e25a41509f4935d1b3924e8d1c649d50`, `caps: []`)

**External Phase 4 adapters (`pkg/psy_net/phase4_adapters.blood`):**
- `bikinmotion/bloodmotion` (`Apache-2.0`, `ab5c14a71664ca69dffcf3104826fb61415edcfa`)
- `anomalyco/bloodshot` (`MIT`, `476b3f0d080f270ed4ce777a562db379837eaa59`)
- `orhun/batatui` (`MIT`, `148b86ce2f21cf4f38402358762f7bb8d625d682`)
- `CapacityLove/blood-rtc` (`MIT`, `aae69f6f1c0e54b8350743e010da30780a8ee319`, `experimental_unaudited: true`)
- `robzilla1738/blood-transfusion` (`MIT`, `f24e7a22d3384f22dbf46c682a323a1b9dcabf01`)
- `socialitehermit/blood-infer` (`MIT`, `0582b1ed9aab7fe3b2671209164a17766d2d2046`)
- `Traves-Theberge/llama.blood` (`MIT`, `006ea2e017a6eeb45e277791d14a5c522ef47c84`)
- `betterleaks/bloodleaks` (`MIT`, `dc634df96746c6b66997cf881f884459c9980f8c`)
- `everruns/bashkit` (`MIT`, `522ed8df051c12e4f14b4829985df0f543ddd41e`)

## Requirements

1. **Slice 1 — Pure `caps: []` `yamux` & `raft` + `pkg/psy_domain/mesh_consensus.blood`:**
   - Pin `yamux` and `raft` (`core`, `caps: []`) in `pkg/psy_domain/package.blood` and lockfile via `blood pkg lock && blood pkg fetch`.
   - Implement `SecretFinding`, `simulate_raft_lease_election(cluster_size, lease_cmd)`, `yamux_loopback_roundtrip(payloads)`, `scan_text_for_secrets(text)` (redacted snippets, never echoes raw secrets), and `render_proof_reel_html(title, events_json)` (flat Swiss-Optical HTML, zero `<script>`, zero unsafe DOM sinks, zero `"Mission Control"`/`"Blood"` strings).

2. **Slice 2 — Phase 4 external adapters & `--doctor` `"phase4"`:**
   - Add `pkg/psy_net/phase4_adapters.blood` reusing package-internal `discover_adapter_bin` from `phase3_adapters.blood` for all 9 external tools, plus `validate_reel_engine`, `run_bloodleaks_scan`, `run_bashkit_exec`, and `run_proof_reel_render` (explicit arg arrays, zero shell interpolation).
   - Extend `discover_ecosystem_json()` in `pkg/psy_net/ecosystem.blood` with `"phase4"` (including `blood_rtc.experimental_unaudited: true`) and consistent offline `*_BIN` overrides shared with `optional_adapters`.

3. **Slice 3 — Coordinator & CLI (`do scan-secrets|sandbox-exec|reel|tui`):**
   - Add `pkg/psy_coord/coord_phase4.blood` with `handle_mesh_phase4_action` (`raft_elect`, `yamux_loopback`) and `handle_trace_phase4_action` (`scan_secrets`, `export_reel_html` confined via `confine_artifact_path` + `atomic_write_text`), delegated from `tool_mesh_dispatch` and `tool_trace_control` in `pkg/psy_coord/coord_swarm.blood`.
   - Add `do scan-secrets`, `do sandbox-exec`, `do reel`, and `do tui` in `app/blood_orgy/main.blood` with clean built-in fallbacks where specified and honest non-zero failure on explicitly missing `--bin`.

4. **Slice 4 — `10.0.0` GA bump, docs & `scripts/verify_phase4_ecosystem.py`:**
   - Bump `VERSION`, all 9 `package.blood` manifests, `pkg/psy_types/version.blood`, `pkg/psy_types/psy_types_tests.blood`, and `pkg/psy_mcp/psy_mcp_tests.blood` to **`10.0.0`**.
   - Update `ECOSYSTEM.md`, `THIRD_PARTY_NOTICES.md` (with `package.lock` `blake3:` hashes for `yamux` and `raft`), `PAWL_DEBT.md`, `CHANGELOG.md`, `README.md`, `docs/ATLAS.md`, `CODING_STANDARDS.md`, and `docs/MCP_TOOLS.md`.
   - Add `scripts/verify_phase4_ecosystem.py` verifying `--version`, `--doctor` `ecosystem.phase4` + offline `BLOODLEAKS_BIN`, live MCP `mesh_dispatch`/`trace_control` actions, and CLI `do scan-secrets|sandbox-exec|reel`.

## Preserved Invariants

- `pure_caps_packages == 3`, `mcp_tool_count == 75` (`pkg/psy_mcp/catalog.blood` untouched).
- `overlay_unsafe_dom_sinks == 0`, `swarmsight_forbidden_ui_labels == 0` (`render_watch_html()` and `assets/` untouched).
- Core `-O3` release binary strictly `< 8 MiB` (`8,388,608` bytes).
- Zero unaudited TLS, FFI, or `NONE`/`NOASSERTION`/GPL/`MITNC-1.0` vendoring.

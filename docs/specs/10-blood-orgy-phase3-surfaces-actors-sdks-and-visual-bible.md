# Spec 10 — Blood-Orgy Phase 3 (`v10.0.0-beta.1`): Surfaces, Durable Actors, All-6 SDKs, `blood-mcp` & Visual/Motion Bible

Originating plan: `blood_orgy_plan.md` (Phase 3) and ADR-0010.

## Pinned Phase 3 Community References (`2026-12-27`)

- `ribelo/argos` (`MIT`, `2e6b2188af0c9eba86fdf712c5d9409f7909e9ae`)
- `robzilla1738/blood-computer-use` (`MIT`, `235c3af9a2e2d3779826f78eca81b601e44259f5`)
- `ryuzcorp/blade` (`Apache-2.0`, `1f50511c74fcb0984b67ef1f69b906da46817cde`)
- `danieljvdm/dracula` (`MIT`, `8407c638d6681b59e8cb1a14a8643e01f18ed2ee`)
- `phil65/acp-blood` (`MIT`, `2757dd3a3281d18a458d959872280fa92b3d3bf5`, ACP schema `507bb6e`)
- `jimmystridh/claude-agents-sdk-blood` (`MIT`, `0b8a24e7a19c1977cd7c9a6e4dc25407e5712813`)
- `jimmystridh/codex-sdk-blood` (`Apache-2.0`, `c0bf2235c9e908eaef0aa436e62bb9875a0dd240`)
- `AndreaGriffiths11/blood-mcp` (`MIT`, `77536622ac77882fbf6761757a8309004bafe58b`, `v0.3.0`)

## Requirements

1. **`overlay_watch.blood` split & pure `caps: []` durable actors (`durable_actors.blood`):**
   - Extract `is_regex_keyword`, `is_ident_byte`, `is_regex_prefix_punct`, `compact_js_module`, and `verify_no_unsafe_dom_sinks` from `pkg/psy_domain/overlay_watch.blood` into `pkg/psy_domain/overlay_js_guard.blood` without modifying `render_watch_html()` or any HTML/JS strings.
   - Add `pkg/psy_domain/durable_actors.blood` (`caps: []`) with `ApprovalGateStatus`, `ActorCheckpoint`, `create_actor_checkpoint`, `evaluate_approval_gate`, `resume_from_checkpoint`, and `build_blade_actor_manifest_json`.

2. **All-6 agent providers & `acp-blood` (`507bb6e`) schema alignment:**
   - Extend `resolve_acp_provider_spec` in `pkg/psy_net/acp.blood` with `"claude"`/`"claude-code"` (`--output-format`, `stream-json`) and `"codex"`/`"openai-codex"` (`app-server`).
   - Add `build_acp_session_load_rpc(id, session_id, cwd)` and `build_acp_session_set_mode_rpc(id, session_id, mode_id)`.
   - Update `discover_acp_providers()` in `pkg/psy_net/launcher.blood` to probe all 6 (`agy`, `opencode`, `grok`, `copilot`, `claude`, `codex`) via `find_in_path_filtered(..., true)`.
   - Update `do team` usage string in `app/blood_orgy/main.blood`.

3. **Phase 3 external adapters, surface discovery & `do blood-check`:**
   - Add `pkg/psy_net/phase3_adapters.blood` with `discover_argos`, `discover_blood_computer_use`, `discover_blade`, `discover_dracula`, `discover_blood_mcp` (honoring `*_BIN` overrides with offline-mode `.None` when set to a missing path, otherwise `find_in_path_filtered(..., true)`), `validate_blood_mcp_tool`, `run_blood_mcp_call`, and `probe_surface_adapters_json`.
   - Extend `discover_ecosystem_json()` in `pkg/psy_net/ecosystem.blood` with `"phase3"` (`argos`, `blood_computer_use`, `blade`, `dracula`, `blood_mcp`, `agent_providers`, `acp_schema_rev`).
   - Expose `argos_headless_wayland` and `blood_computer_use_macos` availability inside `run_surface_conformance_json` in `pkg/psy_backends/universal_surface.blood`.
   - Add `"blood-mcp"` client target to `render_client_config` in `pkg/psy_mcp/harness.blood`.
   - Add `do blood-check [--tool ...] [--root ...] [--bin ...]` in `app/blood_orgy/main.blood`.

4. **Durable actor coordinator, Visual/Motion Bible, `10.0.0-beta.1` bump & E2E smoke:**
   - Add `pkg/psy_coord/coord_actors.blood` persisting `<state_dir>/actors.json` atomically and handling additive `fleet_manage` actions (`actor_checkpoint`, `actor_approve`, `actor_resume`, `actor_list`), delegated from `tool_fleet_manage` in `pkg/psy_coord/coord_swarm.blood`.
   - Generate 4 Swiss-Optical anti-slop concept art plates in `docs/design/concept-art/01..04.png` and author `docs/design/VISUAL_BIBLE.md` covering North Star, dual-polarity color/contrast tokens, typography/proximity rules, **Motion & Animation Decision Matrix**, and automated visual benchmark rubric.
   - Bump `VERSION`, all 9 `package.blood`, `pkg/psy_types/version.blood`, `pkg/psy_types/psy_types_tests.blood`, and `pkg/psy_mcp/psy_mcp_tests.blood` to **`10.0.0-beta.1`**.
   - Update `ECOSYSTEM.md`, `THIRD_PARTY_NOTICES.md`, `PAWL_DEBT.md`, `README.md`, `CHANGELOG.md`, `docs/ATLAS.md`, `CODING_STANDARDS.md`, `docs/MCP_TOOLS.md`.
   - Add `scripts/verify_phase3_ecosystem.py` testing `--doctor` `ecosystem.phase3`, `--print-config blood-mcp`, durable actor lifecycle, `do blood-check` (mock stdio server + missing-binary degradation), and all 4 PNG concept art plates.

## Public Seams Under Test

- `psy_domain.{create_actor_checkpoint, evaluate_approval_gate, resume_from_checkpoint, build_blade_actor_manifest_json}` (`caps: []`)
- `psy_net.{resolve_acp_provider_spec, discover_acp_providers, build_acp_session_load_rpc, build_acp_session_set_mode_rpc}`
- `psy_net.{discover_ecosystem_json, validate_blood_mcp_tool, run_blood_mcp_call, probe_surface_adapters_json}`
- `psy_mcp.render_client_config("blood-mcp", ...)`
- `psy_coord` `fleet_manage` durable actor actions (`actor_checkpoint`, `actor_approve`, `actor_resume`, `actor_list`)
- `scripts/verify_phase3_ecosystem.py` end-to-end verification

## Preserved Invariants

- `pure_caps_packages == 3`, `mcp_tool_count == 75` (`pkg/psy_mcp/catalog.blood` untouched).
- `overlay_unsafe_dom_sinks == 0`, `swarmsight_forbidden_ui_labels == 0` (`render_watch_html()` and `assets/` untouched).
- Core `-O3` release binary strictly `< 8 MiB` (`8,388,608` bytes).
- Zero unaudited TLS or `NONE`/`NOASSERTION`/GPL/`MITNC-1.0` vendoring.

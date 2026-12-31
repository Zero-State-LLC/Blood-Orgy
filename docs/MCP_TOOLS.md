# MCP Tools, Resources & Prompts (v10.0.0)

Core surface parity with [Zero-State-LLC/Psycursis](https://github.com/Zero-State-LLC/Psycursis), generated from the single-source protected registry `pkg/psy_mcp/catalog.blood`:

- **75 annotated tools** (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`)
- **4 pinned profiles + 2 lean projections:** `core` (**15**), `browser` (**35**), `qa` (**47**), `full` (**75+**); `cua` (**12**) and `reflex` (**5**, via `McpServerConfig.reflex_profile` in `pkg/psy_mcp/mcp.blood`, keeping `catalog.blood` untouched)
- **14 live resources** (`psycursis://*`)
- **5 workflow prompts**
- **Protocol versions:** `2024-11-05`, `2025-03-26`, `2025-06-18`, `2025-11-25`

## Profile Counts

| Profile | Count | Scope |
|---|---:|---|
| `core` | **15** | Pool lifecycle, moves/clicks/drags/scrolls/typing, batch, parallel drag, leases, trajectory plan, window state |
| `browser` | **35** | `core` + multi-tab/window CDP, snapshot (`default`/`ax_compact`/`webmcp`), navigate, extract, screenshot, forms, contexts, vault, uploads/downloads, mocks, self-healing |
| `qa` | **47** | `browser` + race/chaos QA, WCAG A11y, layout overlap, `cdp_perf_audit`, fault proxy, checkpoints, auth profiles, traces, SSIM matrix |
| `cua` | **12** | Lean 2027 CUA surface matching Python `CUA_PROFILE_TOOLS`: `pool_init`, `window_state`, `cdp_snapshot`, `cursor_batch`, `cursor_click`, `cursor_type`, `swarm_command`, `portal_teleport`, `fleet_manage`, `policy_set`, `trace_control`, `pool_close` |
| `full` | **75** | Default. Adds wormholes, FleetMesh, local fleets, Jev loops, DAG planner, memory, Boids/vision, watchers, playbooks, whiteboard, native overlay |

## 14 MCP Resources

| URI | MIME Type |
|---|---|
| `psycursis://status` | `application/json` |
| `psycursis://capabilities` | `application/json` |
| `psycursis://tuning` | `application/json` |
| `psycursis://trace/latest` | `application/json` |
| `psycursis://blackboard` | `application/json` |
| `psycursis://reflexes` | `application/json` |
| `psycursis://mesh` | `application/json` |
| `psycursis://sketch` | `application/json` |
| `psycursis://playbooks` | `application/json` |
| `psycursis://heatmap` | `application/json` |
| `psycursis://native` | `application/json` |
| `psycursis://memory` | `application/json` |
| `psycursis://dag` | `application/json` |
| `psycursis://watchers` | `application/json` |

## Control, CLI Daemon & Batch Notes

- `cursor_batch` supports a pipelined single-roundtrip fast path for move-only batches (`move_batch_xy`) plus `desktop_sort` (`scan`/`plan`/`apply`/`undo`/`clear` on local folders via `std.sys.Fs` with crash-safe journals) and `desktop_windows` (16-window lane DAG validator/planner returning honest `background_unavailable` for Windows UI Automation on Linux).
- HTTP `POST /control/view` synchronizes `ViewLayerConfig` (`aperture` `0..3`, `finish`, `polarity`), and `GET /stream/<cursor_id>?after=<seq>` serves pushed `Page.startScreencast` JPEGs with `X-Frame: <seq>` (returning `503` on closed tabs).
- **Persistent CLI daemon (`synorgy do`):** `serve`, `status`, `snap`, `click`, `fill`, `annotate`, `extract`, `diff`, `webmcp`, `act`, `stop`, `auth-mint`, `team`, `blood-check`, `xade-check`, `scan-secrets`, `sandbox-exec`, `reel`, `tui`, `run`, `eval`, `goal`, `conformance`.
- **Harness config generator (`--print-config`):** Generates ready-to-paste MCP client configs for 9 harnesses (`claude`, `codex`, `cursor`, `hermes`, `acp`, `xade`, `xade-team`, `blood-mcp`, etc.).
- **Built-in overlay vs. WebGL2 decks:** Live CDP tabs receive the lightweight `#__psycursis_overlay` DOM layer; the full WebGL2 optical effects live in the 7 showcase deck assets served via `--serve-decks`.

## 5 Workflow Prompts

- `psycursis_quickstart` (`goal?`)
- `parallel_form_fill` (`url`, `fields_hint?`)
- `chaos_qa_audit` (`url`)
- `dag_orchestration` (`objective`)
- `vision_intercept` (`target_hint?`)

## Tool Dispatch Groups

- **Pool & Actions (`pkg/psy_coord/coord_pool_actions.blood`, 15 tools):** `pool_init`, `pool_status`, `pool_capabilities`, `pool_close`, `cursor_move`, `cursor_click`, `cursor_drag`, `cursor_scroll`, `cursor_type`, `cursor_batch`, `cursor_parallel_drag`, `window_state`, `cursor_lease`, `cursor_release`, `cursor_trajectory_plan`.
- **Browser / CDP (`pkg/psy_coord/coord_cdp.blood`, 26 tools):** `cdp_list_tabs`, `cdp_new_tab`, `cdp_close_tab`, `cdp_attach_tabs`, `cdp_navigate`, `cdp_snapshot`, `cdp_press_key`, `cdp_select_option`, `cdp_wait_for`, `cdp_extract`, `cdp_screenshot`, `fill_form_parallel`, `cdp_context_manage`, `cdp_session_vault`, `cdp_upload_files`, `cdp_wait_download`, `cdp_network_capture`, `cdp_network_mock`, `cdp_network_fault`, `cdp_locate_healed`, `cdp_state_checkpoint`, `cdp_hotfix_preview`, `cdp_a11y_audit`, `cdp_layout_audit`, `cdp_perf_audit`, `cdp_windows`.
- **Swarm, QA, Vision, Fleet & Native (`pkg/psy_coord/coord_swarm.blood`, 34 tools):** `host_bridge_status`, `swarm_step`, `swarm_run`, `tuning_set`, `course_benchmark`, `policy_set`, `swarm_resume`, `trace_control`, `swarm_fork`, `swarm_relay`, `qa_race_test`, `qa_chaos_swarm`, `coop_set_human_bubble`, `reflex_manage`, `swarm_command`, `portal_teleport`, `ghost_compare`, `mesh_dispatch`, `fleet_manage`, `blackboard_sketch`, `swarm_matrix`, `playbook_manage`, `mission_control_status`, `native_engine_status`, `swarm_physics_plan`, `vision_diff_hotspots`, `vision_locate_template`, `vision_predict_intercept`, `vision_ssim_diff`, `vision_watch`, `swarm_plan_dag`, `memory_manage`, `overlay_render_frame`, `trace_compile_playbook`.

## Control Holds

Acting tools are refused while any hold is on. Tools that only look still work. `pool_status` and `/control/telemetry` list the current `holds`.

| Hold | Set by | Lifted by |
|---|---|---|
| `operator` | `POST /control/pause` | `POST /control/resume` |
| `cage` | Taint firewall | `swarm_resume` once no escalation is left, or `POST /control/resume` |
| `escalation` | `swarm_step`, `swarm_run` | `swarm_resume` for that cursor, `pool_close`, or `POST /control/resume` |

Each tool's effect is declared in `pkg/psy_coord/control_gate.blood`. A tool with no declared effect counts as acting.

## v9.2.x Opt-In Math & Runtime Additions (Same 75 Tools)

All four `v9.2.0` math kernels are wired opt-in through existing tool parameters (`mcp_tool_count == 75`):

- **`swarm_fork(split_lease=true, mitosis_bounds={...})`:** Splits the parent `ParcelSeal` into two `MitosisShard` sub-parcels, emits `parcel.release` on collapse, and returns `mitosis_shards` + `merged_seal`.
- **`swarm_physics_plan(mode="nematic", target_spread=..., gamma_n=..., steps=...)` & `swarm_step(coherence_dispersion=true)`:** Runs convex nematic dispersion to break collinear collapse (`PR < 1.25`), returning `dispersion_applied` and `energy`.
- **`swarm_matrix`:** Emits additive `topology_embeddings` (`coords` computed via regularized `diag=0` `nystrom_diag0_embed`).
- **`cursor_trajectory_plan(style="beltrami")`:** Perturbs interior minimum-jerk waypoints with divergence-free 3D ABC flow (`beltrami_abc_3d`) while preserving exact endpoints.
- **Diagnostics & HTTP Parity:** `--doctor` emits `ecosystem` (`wave0`, `optional_adapters`, `phase2`, `phase3`, `phase4`) and `tls_crypto_readiness` (tracking upstream `std.sys.Net` TLS & audited `std.crypto` issue [#8](https://github.com/Zero-State-LLC/Synorgy/issues/8)); `GET /stream/<cursor_id>?after=N&unchanged=204` returns `204 No Content` with `X-Psycursis-Viewport` and `X-Psycursis-Frame-Seq`.

## v10.0.0 Additive Tool Actions (Same 75 Tools)

- **`memory_manage`:** `search` (hybrid `bm25` + SIMD `hnsw` fused via RRF) and `branch_create`/`branch_list`/`branch_sync`/`branch_diff`/`branch_merge` via optional `0xkernveil/BloodDB`.
- **`fleet_manage`:** Durable actor lifecycle `actor_checkpoint`, `actor_approve` (distinct reviewer + receipt), `actor_resume`, `actor_list` persisted atomically in `actors.json`.
- **`mesh_dispatch`:** Pure `raft_elect` (`AnonJon/blood-raft`) and `yamux_loopback` (`AnonJon/blood-yamux`).
- **`trace_control`:** `scan_secrets` (built-in pure scanner + optional `bloodleaks`) and `export_reel_html` (pure Swiss-Optical storyboard HTML with CSP + escaping; blocked while `pawl_caged`).

## `v9.2.2` CDP & Docs Fixes

- **`cursor_batch`:** Move-only batches pipeline through `CdpSession.move_batch_xy` in a single WebSocket roundtrip.
- **`cdp_windows(action="spawn")`:** Creates real windows (with optional isolated `Target.createBrowserContext`) and binds `c1..cN` slots, falling back to planned bounds when offline.
- **`vision_predict_intercept`:** Parses nested `roi: {x, y, w, h}`, clamps safely inside image dimensions, and emits `intercept: {x, y}` alongside flat `pred_x`/`pred_y`.
- **`cdp_locate_healed`:** Refreshes live DOM when `elements` is omitted on a live CDP session and accepts `selector`/`text` anchor aliases alongside `css_path`/`label`.

## 2027 CUA Platform & `--guest-agent` Additions (`#15`, `#16`, Same 75 Tools)

All new capabilities attach additively without modifying `pkg/psy_mcp/catalog.blood` (`mcp_tool_count == 75`):

- **`fleet_manage`:** `seat_provision`, `seat_snapshot`, `seat_fork`, `seat_collapse`, `seat_retire`, `seat_list`, `colleague_create`, `colleague_list`, `colleague_assign`, `colleague_inbox`, `colleague_call`.
- **`trace_control`:** `receipts`, `verify_receipts`, `export_proof` (atomic file write when `path` provided), `shadow_start`, `shadow_event` (gated on `shadow_recording`, default `0.985` SSIM), `shadow_stop`, `shadow_distill`, `dagger_record`, `export_dagger`.
- **`policy_set`:** Additive `capability_manifest`, `taint_enforcement` (scopes taint checks only — denied origins, allowlists, and rate/fanout limits stay enforced).
- **`cursor_batch` / `window_state` / `cdp_snapshot` / `swarm_fork` / `swarm_step` / `swarm_command` / `coop_set_human_bubble`:** Additive `mode="tx"`, `on_fail`, `spatial=true`, `vision="foveated"`, `seat_id` + `fork_seats=true`, `cascade_mode`, and `human_id` / `room_id` / `display_name`.
- **Bearer-only HTTP routes (`pkg/psy_mcp/http_server.blood`, `?token=` → `401`):** `GET/POST /rooms`, `POST /rooms/<id>/{presence,thread,takeover,approve}` (`404` on unknown rooms, registered-role anti-spoofing, 5s default takeover TTL), `GET /control/receipts`, `GET/POST /control/colleagues`, `GET/POST /control/seats`, and `--guest-agent` (`GET /guest/delta`, `POST /guest/act`).

## ADR-0007 Sovereign Visual Reflex Additions (`feat/adr-0007-sovereign-reflex`, Still 75 Tools)

- **Lean `--tool-profile reflex` (5 tools):** `window_state`, `cursor_batch`, `swarm_command`, `policy_set`, `trace_control` (gated via `McpServerConfig.reflex_profile` / `cfg_allows_tool` without modifying protected `pkg/psy_mcp/catalog.blood`).
- **CLI Flags & Subcommands:** `--mode fast|governed`, `--grounder auto|llamacpp|onnx_gui_actor|jev`, `psycursis do run|eval|goal|conformance`, and `psycursis reflex-bench`.
- **Atlas:** See [`docs/ATLAS.md`](./ATLAS.md) for the capability-isolated 9-package DAG and cross-repo parity matrix.

## Phase 3 Durable Actors, `blood-mcp` & All-6 Provider Additions (`v10.0.0-beta.1`, Same 75 Tools)

- **`fleet_manage` durable actor actions (`pkg/psy_coord/coord_actors.blood`):** `actor_checkpoint`, `actor_approve`, `actor_resume`, `actor_list` persisted atomically to `<state_dir>/actors.json` using pure `caps: []` state transitions (`pkg/psy_domain/durable_actors.blood`) and `blade`-compatible manifests.
- **`--print-config blood-mcp`:** Emits ready-to-paste stdio MCP config JSON for `AndreaGriffiths11/blood-mcp` (`pkg/psy_mcp/harness.blood`).
- **`synorgy do blood-check [--tool check|test|check_agents_md|signature|diagnostics] [--root <dir>] [--bin <path>]`:** External stdio JSON-RPC 2.0 compiler-in-the-loop invocation (`pkg/psy_net/phase3_adapters.blood`), failing cleanly when `blood-mcp` is missing.
- **`--doctor` `"ecosystem.phase3"`:** Reports `argos`, `blood_computer_use`, `blade`, `dracula`, `blood_mcp`, all 6 `agent_providers` (`agy`, `opencode`, `grok`, `copilot`, `claude`, `codex`), and `acp_schema_rev` (`"507bb6e"`).

## Phase 4 GA Mesh, Secret Scan & Proof Reel Additions (`v10.0.0`, Same 75 Tools)

- **`mesh_dispatch` (`pkg/psy_coord/coord_phase4.blood`):** `raft_elect` (`cluster_size`, `lease_cmd`) runs real `AnonJon/blood-raft` wire-serialized lease quorum consensus; `yamux_loopback` (`payloads`) multiplexes streams through `AnonJon/blood-yamux`.
- **`trace_control` (`pkg/psy_coord/coord_phase4.blood`):** `scan_secrets` (redacted built-in pure scanner over `text` or active trace) and `export_reel_html` (writes flat Swiss-Optical storyboard HTML confined to `<state_dir>`).
- **CLI `do` subcommands:** `do scan-secrets [--path <file>] [--bin <path>]`, `do sandbox-exec --cmd <command> [--bin <path>]`, `do reel [--engine bloodmotion|bloodshot] [--title <title>] [--out <file>] [--bin <path>]`, and `do tui [--bin <path>]`.
- **`--doctor` `"ecosystem.phase4"`:** Reports pinned `yamux`/`raft` plus all 9 external adapters (`blood_rtc` explicitly marked `experimental_unaudited: true`).

Exact parameter schemas for all 75 tools live in `pkg/psy_mcp/catalog.blood` and are emitted directly by `tools/list`.

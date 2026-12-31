# Changelog

All notable changes to `Synorgy` are documented here.

## Unreleased

- Renamed Blood-Orgy to Synorgy. Build `synorgy.main` and run `synorgy`. The operator console remains Swarmsight.
- Added `SYNORGY_*` configuration with fallback to existing settings. Existing state directories remain in place.
- Fixed operator pause: `swarm_resume` and `pool_close` no longer lift it. Only `POST /control/resume` does, and it now lifts every hold, including the firewall cage, so its `"paused":false` is accurate.
- Fixed tools that could still act while paused: `cdp_locate_healed` (`click`, `type`), `vision_locate_template` (`click`), `cursor_trajectory_plan` and `swarm_physics_plan` (`apply`), `cdp_hotfix_preview`, and the state-changing actions of `cdp_context_manage`, `cdp_session_vault`, `cdp_state_checkpoint`, `cdp_network_mock` and `cdp_network_fault`. `pool_init`, `tuning_set` and `trace_compile_playbook` are now refused as well.
- Added `holds` to `pool_status` and `/control/telemetry`. Refusals now name the hold: `operator_paused`, `pawl_caged` or `escalation_pending`.
- Fixed colleague status: a colleague with an open escalation or question stays `waiting_human` after a new task or after leaving a call, and a full inbox no longer drops open questions. Receipts record the real status before and after.
- Fixed Seat limits: a full snapshot table no longer stops a Seat from retiring, and forking respects the 1,024-Seat limit. A full fabric reuses its oldest retired Seat's slot.
- Fixed expired leases that still showed in `mission_control_status` and still set the bounds of a `swarm_fork`. Lease rules now live in one pure type, `psy_domain.LeaseTable`.
- Fixed a pool that kept driving the old browser after `pool_init` or `cdp_attach_tabs` named another `cdp_url`. The old session is now closed first.
- Fixed page elements and URLs that stayed cached after their tab closed during a call, after `pool_close`, and after a change of browser, so tools could act on a page that was gone.
- Moved browser sessions, page cache, contexts and network settings out of `Coordinator` into `psy_coord.BrowserState`. Tools borrow a session through `with_cdp` or `with_bloodwright`, which always puts it back.
- Moved the JSON argument readers from `psy_coord` to `psy_domain` (`json_args.blood`), so other packages can use them without the coordinator.
- Upgraded Blood `0.0.25` → `0.0.28`, now the minimum version. Updated the linked packages `inet`, `bm25`, `hnsw`, `raft` and transitive `bitmap`, and the external BloodDB adapter to `v0.9.0`.

## [10.0.0] - 2026-12-27 — Blood-Orgy GA: Pure Raft/Yamux, Proof Reels, TUI, Local GGUF & Security Sandbox

### Added
- **Pinned pure `caps: []` `yamux` & `raft` packages (`pkg/psy_domain/package.blood`, `package.lock`):** Added `AnonJon/blood-yamux` (`MIT`, `core`, `341199cc`) and `AnonJon/blood-raft` (`MIT`, `core`, `3b460e93`) with verified `blake3:` lock hashes (`6` verified workspace dependencies).
- **Pure consensus, multiplexing, secret scanner & proof reel HTML (`pkg/psy_domain/mesh_consensus.blood`, `caps: []`):** Added `simulate_raft_lease_election` (odd-sized quorum, wire roundtrip `Message.to_bytes`/`from_bytes`), `yamux_loopback_roundtrip`, `scan_text_for_secrets` (redacted snippets, never echoes raw secrets), and `render_proof_reel_html` (flat Swiss-Optical HTML, zero `<script>`, zero unsafe DOM sinks, zero forbidden UI labels).
- **9 Phase 4 external adapters & `--doctor` `"ecosystem.phase4"` (`pkg/psy_net/phase4_adapters.blood`, `ecosystem.blood`):** Added `bloodmotion`, `bloodshot`, `batatui`, `blood-rtc` (**opt-in experimental/unaudited**, `experimental_unaudited: true`), `blood-transfusion`, `blood-infer`, `llama.blood`, `bloodleaks`, and `bashkit`, reusing shared `discover_adapter_bin` for consistent offline `*_BIN` overrides across `optional_adapters` and `phase4`.
- **Coordinator & CLI (`pkg/psy_coord/coord_phase4.blood`, `app/blood_orgy/main.blood`):** Added additive `mesh_dispatch` (`raft_elect`, `yamux_loopback`), `trace_control` (`scan_secrets`, `export_reel_html` confined via `confine_artifact_path`), and `blood-orgy do scan-secrets|sandbox-exec|reel|tui`.
- **Governance & E2E verification:** Added `ADR-0011`, `Spec 11`, `GLOSSARY.md` terms (`Raft Lease Quorum`, `Yamux Stream Mux`, `Secret Pre-Flight Scan`, `Proof Reel`), and `scripts/verify_phase4_ecosystem.py`.

### Changed
- **GA release bump:** `10.0.0-beta.1` → `10.0.0` across `VERSION`, all 9 `package.blood` manifests, `pkg/psy_types/version.blood`, and version tests.

### Security & Reliability Hardening
- **SSRF & URL policy (`policy.blood`, `net.blood`):** Reject interior ASCII control bytes (`java\tscript:`, `fi\nle:`), enforce strict `http`/`https`/`about:blank` allowlist, and block scoped IPv6 (`%`), non-canonical numeric IPv4 (`2852039166`, hex/octal/shorthand), `0.0.0.0/8`, `::/128`, `100.100.100.200/32` (and mapped/SIIT/NAT64 forms), `metadata.goog`, and SIIT/NAT64 link-local ranges across `is_url_allowed`, `enforce_url_policy`, and `validate_fleet_url` via shared `enforce_safe_host`; block trailing garbage after IPv6 `]`; add post-DNS `resolve_socket_addr_ssrf_safe` and `tcp_connect_guarded`.
- **Durable actor gates & Pawl Catch (`coord_actors.blood`, `coord.blood`, `coord_swarm.blood`):** Block overwriting `PausedForApproval`/`Rejected` checkpoints, preserve `resume_count`, trim `actor_id`, reject self-approval, record `actor_approve` receipts, cap `MAX_ACTORS = 256`, fail loudly on corrupt `actors.json`, block `fleet_manage`/`memory_manage`/`policy_set`/`playbook_manage`/`reflex_manage` and mutating `trace_control` actions (including `export_reel_html` and path-writing `export_proof`) while caged while preserving read-only forensic actions (`status`, `verify_receipts`, `receipts`, `scan_secrets`, in-memory `export_proof`), and forbid recursive/privileged nested playbook & reflex steps.
- **Subprocess, JSON-RPC & HTTP hardening:** Add `scrubbed_adapter_env()`, `validate_safe_cli_path()` (blocking leading `-` flags), and `clamp_timeout_ns()` across `phase3_adapters.blood`, `phase4_adapters.blood`, `blooddb.blood`, and `acp.blood`; validate single-object JSON arguments and send MCP `notifications/initialized`; expand `evaluate_acp_permission` destructive-command checks; reject `\r`/`\n`/`\0` in `acp_write_line`; remove hardcoded developer path in `launcher.blood`; enforce exact `application/json` media-type check (`415`) on state-changing `POST` requests, `require_tool_profile` on `/control/input`, `sessions` cap (`1024`), and strict CSP/framing headers on `/watch` and `/decks/*`.
- **Reliability & cross-OS fixes:** Fix `yamux_loopback_roundtrip` multi-window flow control (`> 256 KiB`), `simulate_raft_lease_election` `while to_save()` & leader tracking, expanded secret scanner rules with word boundaries & ordered PEM checks, `default_state_dir()` `USERPROFILE`/`LOCALAPPDATA` fallback, `0600` `daemon_default.json`, `BLOOD_ORGY_AUTH_TOKEN`/`PSYCURSIS_AUTH_TOKEN` env loading with zero `argv` token exposure in `do serve`, orphaned daemon cleanup on state-save failure, dead `BloodwrightSession` cleanup, `do serve` `--engine`/`--launch-browser`/`--cdp-port` parsing, `do conformance` top-level `ok` exit check, `do scan-secrets` bounded directory walk, `do reel` non-clobbering storyboard path, `sanitize_bdb_key_part` leading-`-`/`..` fix, `branch_diff` `"to"` param, and `harness.blood` escaping + YAML indentation.
- **Per-principal auth, Actions SHA pinning, UTF-8 byte buffering & native `claude`/`codex` protocols:** Add pure `auth_principals.blood` (`PrincipalRole`, `AuthPrincipalRecord`, `VerifiedPrincipal`, SHA-256 + constant-time `authenticate_principal`), `0600` `principals.json` loader/upserter in `auth_profiles.blood`, `--admin-token` / `--principals` flags (`BLOOD_ORGY_ADMIN_TOKEN`, `BLOOD_ORGY_PRINCIPALS_FILE`), `blood-orgy do auth-mint`, and `http_auth.blood` principal binding on `/rooms/<id>/presence|takeover|approve` (blocking legacy single-token privileged role creation and `required_k >= 2` multi-sig spoofing); pin remaining `actions/upload-artifact` and `actions/download-artifact` tags in `.github/workflows/ci.yml` and `release.yml` to immutable commit SHAs; switch `AcpSession`/`BloodwrightSession` `rx_buf` to raw `std.bytes.Bytes` (`pop_ndjson_line_bytes`) so multi-byte UTF-8 split across pipe reads never corrupts; and add native `claude` (`-p --output-format stream-json --input-format stream-json --verbose`) and `codex app-server` (`initialize`/`initialized`/`thread/start`/`turn/start`/`item/*`/`requestApproval`) wire adapters.

## [10.0.0-beta.1] - 2026-12-27 — Surfaces, Durable Actors, All-6 SDKs, `blood-mcp` & Visual/Motion Bible

### Added
- **Pure `caps: []` durable actors & JS guard split:** Extracted `is_regex_keyword`, `is_ident_byte`, `is_regex_prefix_punct`, `compact_js_module`, and `verify_no_unsafe_dom_sinks` from `pkg/psy_domain/overlay_watch.blood` (`4,067` → `3,853 / 4,100` LOC, `render_watch_html()` untouched) into `pkg/psy_domain/overlay_js_guard.blood`. Added `pkg/psy_domain/durable_actors.blood` (`ApprovalGateStatus`, `ActorCheckpoint`, `create_actor_checkpoint`, `evaluate_approval_gate`, `resume_from_checkpoint`, `build_blade_actor_manifest_json`).
- **Atomic durable actor coordinator (`pkg/psy_coord/coord_actors.blood`):** Persists `<state_dir>/actors.json` atomically and adds additive `fleet_manage` actions (`actor_checkpoint`, `actor_approve`, `actor_resume`, `actor_list`).
- **All-6 agent providers & `acp-blood` (`507bb6e`) RPCs:** Extended `resolve_acp_provider_spec` with `claude`/`claude-code` (`--output-format stream-json`) and `codex`/`openai-codex` (`app-server`), added `build_acp_session_load_rpc` and `build_acp_session_set_mode_rpc`, and updated `discover_acp_providers()` to probe all 6 CLIs.
- **Phase 3 external adapters & `do blood-check`:** Added `pkg/psy_net/phase3_adapters.blood` (`argos`, `blood-computer-use`, `blade`, `dracula`, `blood-mcp` discovery, `validate_blood_mcp_tool`, `run_blood_mcp_call`, `probe_surface_adapters_json`), `"phase3"` block inside `--doctor` `"ecosystem"`, `argos_headless_wayland` / `blood_computer_use_macos` entries in `universal_surface.blood`, `"blood-mcp"` target in `render_client_config`, and `blood-orgy do blood-check [--tool ...] [--root ...] [--bin ...]`.
- **Swiss-Optical Visual & Motion Bible:** Added `docs/design/VISUAL_BIBLE.md`, deterministic HTML/SVG plate generator `docs/design/render_visual_plates.py`, and 4 `1920×1080` PNG benchmark plates (`docs/design/concept-art/01..04.png`) with exact WCAG contrast ratios, Motion & Animation Decision Matrix, and Automated Visual Benchmark Rubric.
- **Governance & verification:** Added `ADR-0010`, `Spec 10`, `GLOSSARY.md` terms (`Durable Actor Checkpoint`, `Visual Benchmark Plate`), 8 pinned MIT/Apache-2.0 references in `THIRD_PARTY_NOTICES.md`, and `scripts/verify_phase3_ecosystem.py`.

### Fixed
- **WSL `/mnt/` probe latency in `pkg/psy_net/launcher.blood`:** Switched `discover_blood_browser`, `discover_bloodwright`, `discover_lightpanda`, and `discover_xade` to `find_in_path_filtered(..., true)` so native `psy_coord` test suites complete in ~11s instead of hitting 30s timeouts across 9P mounts.

### Changed
- **Version bump:** `10.0.0-alpha.2` → `10.0.0-beta.1` across `VERSION`, all 9 `package.blood` manifests, and version constants/tests.

## [10.0.0-alpha.2] - 2026-12-27 — Blood `0.0.25`, Pure `caps: []` Community Packages (`inet`, `bm25`), SIMD `hnsw` & `BloodDB`

### Added
- **Pinned `adonm/blood-inet` (`Apache-2.0`, `caps: []`, `90bcd21b`):** Integrated into `pkg/psy_domain/policy.blood` with `parse_cidr`, `ip_in_cidr`, `canonicalize_ip`, upgraded IPv4/IPv6 CIDR matching in `is_local_host`/`is_tailscale_host`/`is_metadata_or_link_local_host`, and CIDR entries in `is_url_allowed`.
- **Pinned `adonm/blood-bm25` (`Apache-2.0`, `caps: []`, `48d41c2d`, transitive `bitmap`):** Added `pkg/psy_domain/hybrid_retrieval.blood` (`HybridDoc`, `ScoredId`, `HybridHit`, `search_bm25`, `embed_text_32d`, `fuse_rrf`).
- **Pinned `adonm/blood-hnsw` (`Apache-2.0`, `caps: [.Scheduler]`, `7bd304ba`):** Added `pkg/psy_storage/hybrid_memory.blood` (`hybrid_search_memory` fusing BM25 + SIMD cosine HNSW via RRF) and `pkg/psy_coord/coord_memory.blood` (`memory_manage(action="search")`).
- **`0xkernveil/BloodDB` (`MIT`, `v0.7.0`, `809feab2`) external CLI adapter:** Added `pkg/psy_net/blooddb.blood` (`validate_blooddb_name`, `discover_blooddb`, arg-array subprocess wrappers), `memory_manage` actions (`branch_create`, `branch_list`, `branch_sync`, `branch_diff`, `branch_merge`), honest `blooddb_unavailable` degradation, `"phase2"` in `--doctor` `"ecosystem"`, and `scripts/verify_phase2_ecosystem.py`.
- **Governance & docs:** Added `ADR-0009`, `Spec 09`, `GLOSSARY.md` terms (`Hybrid Memory Retrieval`, `Versioned Memory Branch`), and `package.lock` blake3 hashes in `THIRD_PARTY_NOTICES.md`.

### Changed
- **Blood toolchain `0.0.23` → `0.0.25`:** Upgraded local toolchain and CI/release workflows (`ANOMALY_BLOOD_VERSION: "0.0.25"` with verified SHA256s + `blood pkg fetch`); fixed single `view_escapes` `.clone()` in `pkg/psy_coord/coord_platform.blood`.
- **Version bump:** `10.0.0-alpha.1` → `10.0.0-alpha.2` across `VERSION`, all 9 `package.blood` manifests, and version constants/tests.

## [10.0.0-alpha.1] - 2026-12-27 — Blood-Orgy Phase 1 In-Place Rename & Ecosystem Discovery

### Changed
- **In-place rename (`Psycursis-blood` → `Blood-Orgy`):** Moved `app/psycursis` → `app/blood_orgy` (`namespace blood_orgy`, `entry: "blood_orgy.main"`), bumped `VERSION` and all 9 workspace manifests to `10.0.0-alpha.1` (toolchain stays pinned on Blood `0.0.23`), primary CLI prints `blood-orgy 10.0.0-alpha.1` with short symlink alias `borg`.
- **`BLOOD_ORGY_*` env vars with legacy `PSYCURSIS_*` fallback:** Added primary `BLOOD_ORGY_HOME`, `BLOOD_ORGY_DAEMON_DIR`, `BLOOD_ORGY_XADE_MEMORY`, `BLOOD_ORGY_OTLP_ENDPOINT`, `BLOOD_ORGY_OTLP_BEARER_TOKEN`, `BLOOD_ORGY_ENV`, `BLOOD_ORGY_NOCA_BIN`, `BLOOD_ORGY_CDP_URL`, and `BLOOD_ORGY_PROFILE_PASSPHRASE` with seamless `PSYCURSIS_*` fallback. Wire URIs (`psycursis://`), `psycursis_quickstart`, `psycursis_` metrics, MCP `serverInfo.name`, and Swarmsight `/watch` zero-`"Blood"` UI guard remain intact.
- **Lifted exact-75 MCP ceiling:** `full` profile checks now enforce `>= 75` while keeping exact subset parity on `core` (`15`), `browser` (`35`), and `qa` (`47`) and keeping `pawl.toml` `mcp_tool_count` `direction = "up"`.
- **CI, release & size budget:** Updated `scripts/gates/{g1,g6,g7,g8,g9}*.sh`, `.github/workflows/{ci,release}.yml`, and `verify_windows_uia_smoke.ps1` for `blood-orgy` binaries and enforced `< 8 MiB` (`8,388,608 B`) core binary budget.

### Added
- **`--doctor` `"ecosystem"` discovery (`pkg/psy_net/ecosystem.blood`):** Probes Wave 0 integrated tools (`blood-browser`, `bloodwright`, `devour`, `pawl-blood`) and optional Phase 3–4 adapters, emitting `pure_caps_planned` and `license_policy`.
- **Ecosystem & governance docs:** Added `ECOSYSTEM.md`, `THIRD_PARTY_NOTICES.md`, `docs/adr/0008-blood-orgy-in-place-evolution-and-ecosystem-policy.md`, and `docs/specs/08-blood-orgy-phase1-rename-and-ecosystem.md`; updated `GLOSSARY.md` with `Ecosystem Adapter` and `Capability Boundary`.

## [9.3.1] - 2026-12-27 — Tailscale Host Parity & Local `pawl-blood` Verification

### Added
- **Tailscale `Host` & pure `is_tailscale_host` parity (PR #23):** Added `caps: []` `psy_domain.is_tailscale_host` (`100.64.0.0/10`, `fd7a:115c:a1e0::/48`, `*.ts.net` MagicDNS with spoofing/CTL guards), `psy_net.check_host_allowed_with_origins` (wired in `http_server.blood` for `tailscale serve` behind `--allowed-origins`), unit tests (`183/183` release tests), and `docs/REMOTE_SEATS_AND_TAILSCALE.md`.
- **Full local `g10_pawl_blood.sh` verification:** Native `pawl-blood` built with LLVM 18.1.8 passes `g10_pawl_blood.sh` locally (`g1..g10` green, `-O3` binary `4,008,304 B` / `3.82 MiB` < `5 MiB`).

## [9.3.0] - 2026-12-26 — Sovereign Visual Reflex Engine (ADR-0007 / Spec 07)

### Added — ADR-0007 / Spec 07 (PR #21)
- **Pure `caps: []` Reflex kernels & cartridges:** Added `FrameToken`, `InputGuard`, `PerceptualLoopRing`, `OpticalFlowNoiseMasker`, `ConformalSettleOracle`, VSync-adaptive `AdaptivePathEvent` with Kerr Yield-Field deflection, hermetic fuel-metered `StarlarkVm`, and minimal zero-dependency `WASM` MVP cartridge VM while preserving `caps: []` on `psy_types`, `psy_vision`, and `psy_domain`.
- **Lean `reflex` profile, CLI & Swarmsight `/watch` Reflex Observatory:** Added `--tool-profile reflex` (5-tool projection leaving `75` MCP tools and the `4` pinned profiles unchanged), `--mode fast | governed`, `--grounder auto|llamacpp|onnx_gui_actor|jev`, `psycursis do run|eval|goal|conformance`, native `reflex-bench`, and `Aperture`-gated `AG-UI 1.0` `CUSTOM` (`reflex.*`) observatory overlay (`0` unsafe DOM sinks, `0` forbidden labels).
- **Verified native Blood `0.0.23` `-O3` release binary & benchmarks:** `/tmp/psycursis-release` measures **`3,998,832 bytes`** (`3.813 MiB`, budget `< 5,242,880 bytes` / `5 MiB`, headroom **`1,244,048 bytes`**); `dhash_grid_320x180_us` **`12 µs`**, `loop_ring_check_us` **`1 µs`**, `optical_noise_mask_us` **`190 µs`**, `roi_verify_stage1_us` **`75 µs`**, `starlark_warm_s0_us` **`46 µs`** (`0.046 ms`), `wasm_add_loop_us` **`8 µs`**, `multi_cursor_dag_1_4_16_64_us` **`[12, 2, 7, 16] µs`**. Full Python+Rust comparison in [`docs/BENCHMARKS.md`](./docs/BENCHMARKS.md).

### Added — Zero-Docker Seat Fabric & Userspace A/V Parity (included in v9.3.0)
- Added `SeatProviderKind.BwrapOverlay` and `SeatProviderKind.CloudHypervisor` plus pure `caps: []` JSON builders (`build_bwrap_overlay_json`, `build_firecracker_snapshot_json`, `build_firecracker_load_json`, `build_cloud_hypervisor_snapshot_json`, `build_cloud_hypervisor_restore_json`) in `pkg/psy_domain/seat_fabric.blood`.
- Added `AvPipeKind` (`InMemory`, `HostLoopback`, `WebRtcBrowser`, `PipeWireUserspace`), `webrtc_browser_av_probe()`, and `pipewire_userspace_av_probe(available)` in `pkg/psy_domain/rooms_colleagues.blood`.
- Wired `bwrap`/`bwrap-overlay`/`cloud-hypervisor` in `parse_seat_provider` and `av_pipe` selection (`webrtc_browser`, `pipewire`) in `colleague_call` (`pkg/psy_coord/coord_platform.blood`).
- Added `docs/adr/0006-zero-docker-seats-and-userspace-av.md` and domain unit tests (`pkg/psy_domain/psy_domain_2027_a_tests.blood`).

### Added — 2027 CUA Platform, `--guest-agent` & Matt Pocock Setup (`#15`, `#16`, included in v9.3.0)
- **5 pure `caps: []` 2027 domain modules (`pkg/psy_domain/`):** `spatial_graph.blood` (`@w:e` refs, Foveated Tile planner, settle oracle, tx batch validator), `seat_fabric.blood` (CoW snapshot/fork/collapse + `/guest/delta` builder), `taint_firewall.blood` (provenance taint + `CapabilityManifest` + pure SHA-256 `ReceiptChain`, empty-origin allowlist closed), `shadow_cascade.blood` (pre-disk exclusion/redaction, reflex distillation, DAgger SFT/DPO with `chosen != rejected`, 3-tier Cognitive Cascade), and `rooms_colleagues.blood` (`RoomHumanBubble` multi-bubble radial+orthogonal deflection, 5s takeover RBAC, `K-of-N` multi-sig, Colleague inbox/call lifecycle, honest `av_pipe_unavailable` probe).
- **Coordinator, HTTP & `--guest-agent` integration (`pkg/psy_coord/coord_platform.blood`, `pkg/psy_mcp/http_server.blood`, `app/psycursis/main.blood`):** Wired additive `fleet_manage` (`seat_*`/`colleague_*`), `trace_control` (`receipts`/`verify_receipts`/`export_proof`/`shadow_*`/`dagger_record`/`export_dagger`), `policy_set`, `swarm_fork(fork_seats=true, seat_id=...)`, `swarm_step`/`swarm_command(cascade_mode=...)`, `cursor_batch(mode="tx")`, `window_state`/`cdp_snapshot(spatial/vision)`, 60s sliding rate/fanout tracking, `shadow_recording` gate (`0.985` default SSIM), atomic `export_proof` via `psy_storage`, Bearer-only `/rooms/*` (`404` on unknown rooms, registered-role anti-spoofing), `/control/{receipts,colleagues,seats}`, `/guest/{delta,act}`, and `--guest-agent`.
- **Swarmsight `/watch` multiplayer chrome (`pkg/psy_domain/overlay_watch.blood`):** Added `#rooms-bar`, `#receipt-badge`, spatial thread panel, and 5s takeover/hand-back controls gated on successful connect (`0` unsafe DOM sinks, `0` forbidden UI labels).
- **Matt Pocock setup & verification:** Added `GLOSSARY.md`, `CODING_STANDARDS.md`, `docs/adr/0001..0004-*.md`, `docs/specs/01..06-*.md`, `.claude/hooks/block-dangerous-git.sh` + `.claude/settings.json`, and `.githooks/pre-commit`. Verified **`157/157`** release tests and green `blood-gates`, `windows-gates`, and `pawl-blood-ratchet` CI.

## v9.2.3 — Anomaly Blood 0.0.23 Toolchain Upgrade

### Toolchain & CI
- **Upgraded Anomaly Blood `0.0.22` → `0.0.23`** across `.github/workflows/ci.yml` (`blood-gates`, `windows-gates`) and `.github/workflows/release.yml` (SHA256-pinned `linux-x86_64`, `linux-arm64`, `macos-arm64`, `windows-x86_64`). `jkindrix/blood` pins for `pawl-blood-ratchet` remain unchanged.
- Picks up upstream Anomaly Blood `0.0.23` fixes including triangular pair loop miscompile (`#4872`, relevant to pairwise kernels in `pkg/psy_vision/`), ARM64 SIMD checked-int overflow (`#5140`), `wasm32` `f16` FMA (`#4522`), shard ref-slot hash ordering (`#4528`), reproducible move-twin symbols (`#4973`), borrow-free nested callback returns (`#5221`), and call-return pattern view promotion (`#5236`).
- Verified `blood check`, `blood lint` (0 warnings/errors), **133/133** release tests, gates `G1–G6`, `G8`, and `G9` on Blood `0.0.23`.

## v9.2.2 — CDP Pipelining, Real Window Spawn, ROI Intercept & Docs Fix

### Fixes & Performance
- **Pipelined `cursor_batch` move fast path (`pkg/psy_net/cdp.blood`, `pkg/psy_coord/coord_pool_actions.blood`):** Added `CdpSession.move_batch_xy` using `send_cdp_fire_and_forget` + a single trailing ack so move-only batches flush in **1 WebSocket roundtrip** instead of `N` sequential roundtrips.
- **Real `cdp_windows(action="spawn")` (`pkg/psy_net/cdp.blood`, `pkg/psy_coord/coord_cdp.blood`):** Added `spawn_cdp_window` via browser-level `Target.createBrowserContext` + `Target.createTarget(newWindow: true)` with graceful fallback to `new_cdp_tab`, returning `target_id`, `browser_context_id`, `ws_url`, `planned_bounds`, and optional `bind_cursors` (`c1..cN`).
- **`vision_predict_intercept` nested `roi` support (`pkg/psy_coord/coord_swarm.blood`):** Reads `roi: {x, y, w, h}`, clamps safely inside image dimensions, and emits `intercept: {x, y}` alongside flat `pred_x`/`pred_y`.
- **`cdp_locate_healed` live DOM refresh & aliases (`pkg/psy_coord/coord_cdp.blood`):** Refreshes live DOM via `snapshot_dom(true, 160)` when `elements` is omitted on a live CDP session and accepts `selector`/`text` anchor aliases alongside `css_path`/`label`.
- **Docs fixes (`README.md`, `docs/MCP_TOOLS.md`):** Updated binary size line to `3.31 MB`, bumped docs to `v9.2.2`, fixed the broken `## 14 MCP Resources` table, documented `psycursis do` daemon subcommands, `--print-config` (9 harnesses), and the lightweight built-in DOM overlay vs. WebGL2 showcase decks.
- Added 4 focused unit tests (`133/133` release tests).

## v9.2.1 — Performance & Parity Pass

### Performance
- **Cached Playbook Count & Coherence (`pkg/psy_coord/coord.blood`, `pkg/psy_coord/coord_swarm.blood`):** Cached `playbook_count` (invalidated on `save`, `delete`, and `trace_compile_playbook`) and cursor-position-keyed `coherence` JSON in `tool_mission_control_status` (`0.240 ms → 0.085 ms`, **2.82× faster**), lifting MCP stdio throughput from `7,653 → 9,986 ops/s` (`+30.5%`).
- **`std.sys.Poll`-Backed HTTP/1.1 Keep-Alive & Cached `/watch` Bytes (`pkg/psy_net/http.blood`, `pkg/psy_mcp/http_server.blood`, `app/psycursis/main.blood`):** Replaced per-connection teardown with an OS-native `epoll`/`kqueue`/`WSAPoll` keep-alive loop (`MAX_KEEPALIVE_REQS = 128`, 25 ms idle timeout, zero sleep penalty) and pre-encoded `/watch` HTML bytes once at startup. `GET /watch` improved `4,128 → 4,941 req/s` (`0.224 → 0.149 ms`), `POST /mcp` improved `2,901 → 3,529 req/s` per-req (`0.338 → 0.208 ms`) and **`3,813 req/s`** on persistent keep-alive.
- **Flat `SweepRect` Sort (`pkg/psy_vision/physics.blood`):** Replaced indirect index-closure sorting in `find_overlaps` with a flat `@derive(Copy)` struct sort and simplified y-overlap test, cutting `psy_vision.bench_psy_sweep_line_500` from `83.74 µs → 50.43 µs` (**1.66× faster**).
- **Conditional Overlay Toggle (`pkg/psy_net/cdp.blood`):** Tracked `overlay_injected` so `capture_screenshot_png` skips unnecessary overlay hide/show CDP round-trips when no overlay has been injected.
- Added keep-alive pipelining & playbook-count cache tests (`129/129` passing).

## v9.2.0 — Total Backlog, 4-OS Releases & Live Windows CI

- **Live-Frame Smoothness & Real Viewport Scaling (#10):** `GET /stream/<cursor>?after=<n>&unchanged=204`, `X-Psycursis-Viewport`, off-thread `createImageBitmap` decoding, single active frame loop, dynamic letterboxed click/cursor mapping, and updated docs (`126/126`).
- **Opt-In Runtime Wiring for 4 Math Kernels (#10, `mcp_tool_count == 75`):** `swarm_fork(split_lease=true)` (`MitosisShard`), `swarm_physics_plan(mode="nematic")` + `swarm_step(coherence_dispersion=true)`, `topology_embeddings` (`nystrom_diag0_embed`) in `swarm_matrix`, and `cursor_trajectory_plan(style="beltrami")`.
- **4-OS Releases, Blocking Windows CI & Cross-OS Hardening (#9):** Added `.github/workflows/release.yml` (SHA256-pinned `linux-x86_64`, `linux-arm64`, `macos-arm64`, `windows-x86_64.exe`), blocking `windows-gates` CI job + `scripts/verify_windows_uia_smoke.ps1`, Windows/macOS Chrome/Edge browser discovery (`launcher.blood`), and UTF-8 BOM stripping on MCP stdio (`stdio_server.blood`).
- **Upstream TLS / `std.crypto` Seam (#8, #10):** Added structured `tls_crypto_readiness` block in `--doctor`.

## v9.1.0 — Depth Pass

### Critical Bug Fixes
- **`Fetch.requestPaused` interception (`pkg/psy_net/cdp.blood`):** Added pure `decide_fetch_action` / `url_matches_pattern` helpers, mock & fault rule matching on `CdpSession`, bounded delay clamping, and automatic `Fetch.fulfillRequest` (base64 body + headers), `Fetch.failRequest`, and `Fetch.continueRequest` dispatch so paused requests never hang.
- **PBKDF2 default iterations (`pkg/psy_coord/coord.blood`):** Raised `Coordinator.new` `AuthProfileStore` iteration count from `10_000` to `psy_storage.DEFAULT_PBKDF2_ITERS` (`120_000`).
- **Optical-flow patch arguments (`pkg/psy_coord/coord_swarm.blood`):** `tool_vision_predict_intercept` now parses and forwards `patch_x`, `patch_y`, and `patch_size` (default `24`, clamped `>= 4`).
- **`WindowsDesktopUiaAdapter` (`pkg/psy_backends/windows_desktop_uia.blood`):** `arrange` persists `$SavedBounds` to `<state_dir>/desktop/windows_bounds.json`, `restore` reads saved bounds when no explicit `tiles` are passed, `read` prefers `ValuePattern.Current.Value` before falling back to `Current.Name`, and missing elements emit explicit `ok: false, error: 'element_not_found'` entries.
- **`/watch` frame element & silent `try` cleanup:** Added hidden `<img id="frame">` with a 1×1 transparent GIF data URI in `pkg/psy_domain/overlay_watch.blood` (restored on `clearLiveFrame`) and replaced all 4 production `let _ = try` sites (`pkg/psy_mcp/http_server.blood`, `pkg/psy_net/ws.blood`, `pkg/psy_net/cdp.blood`) with explicit error handling/recording.

### L2 → L4 Wiring & Live CDP Parity
- **RAMP `ActionCache.get_qualified()` (`pkg/psy_storage/stores.blood`, `pkg/psy_coord/coord_cdp.blood`):** Added `put_qualified()` populating `dom_sig` and `policy_version`, and routed `tool_cdp_locate_healed` through `get_qualified()` using deterministic FNV-1a DOM and policy signatures so stale entries auto-invalidate.
- **Rolling conformal residuals & persistent `InterventionBudget` (`pkg/psy_coord/coord.blood`, `pkg/psy_coord/coord_swarm.blood`):** Replaced hardcoded conformal calibration vector and per-call budgets with bounded rolling `conformal_residuals`, persistent `intervention_budget`, real `(observation_ts_ms, decision_ts_ms)` timestamps, and rolling `step_latencies_ms` exposed in `status_json`.
- **Download wait timeout (`pkg/psy_coord/coord_cdp.blood`):** Removed the `0.5 s` cap in `tool_cdp_wait_download`, honoring caller `timeout_s` up to `300 s` via `clamp_download_wait_ns`.
- **AX tree & shadow-root piercing (`pkg/psy_net/cdp.blood`):** `snapshot_ax_compact` now parses and merges actual `Accessibility.getFullAXTree` nodes before `psy_domain.format_ax_snapshot`; `snapshot_dom` recursively pierces open `shadowRoot` trees.
- **Hybrid parallel drag fallback (`pkg/psy_coord/coord_pool_actions.blood`):** In `touch` and `hybrid` modes, `tool_cursor_parallel_drag` attempts `parallel_drag_touch` first and falls back to `parallel_drag_pointer` on error while reporting the actual executed sub-mode.
- **Live overlay injection (`pkg/psy_net/cdp.blood`, `pkg/psy_coord/coord_cdp.blood`):** Added zero-unsafe-sink `INJECTABLE_OVERLAY_JS`, wired `inject_overlay` into live `tool_cdp_navigate`, and reused `set_overlay_visible` during `capture_screenshot_png`.

### Ratchet Hardening & Versioning
- **`pawl.toml`:** Extended `overlay_unsafe_dom_sinks` to scan `render_watch_html()` and extended `swarmsight_forbidden_ui_labels` to scan `assets/overlay/*.js`.
- **Version bump:** Synchronized `VERSION`, `package.blood` manifests, `psy_types.VERSION`, tests, CLI verification, and docs to `9.1.0`.

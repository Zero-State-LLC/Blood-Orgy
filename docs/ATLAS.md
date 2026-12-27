# BLOOD-ORGY ATLAS (formerly PSYCURSIS-BLOOD)

Architecture, capability-isolation, and ecosystem atlas for **Zero-State-LLC/Blood-Orgy** (`v10.0.0` GA, shipping `ADR-0007..0011` / Spec 07..11 + Tailscale parity). Companion Python+Rust atlas: [`Psycursis/docs/ATLAS.md`](https://github.com/Zero-State-LLC/Psycursis/blob/main/docs/ATLAS.md).

## Identity

- **What it is:** Single-binary native **Blood `0.0.25`** multi-agent coordination engine & ecosystem showcase (**9-member capability-isolated workspace**, `< 8 MiB` `-O3` core binary budget) shipping `75+` MCP tools (exact `core: 15` / `browser: 35` / `qa: 47` subset parity), pinned `Apache-2.0` packages (`inet`, `bm25`, `hnsw`), optional `MIT`/`Apache-2.0` external adapters (`BloodDB`, `argos`, `blood-computer-use`, `blade`, `dracula`, `blood-mcp`, `acp-blood` `507bb6e`, all 6 agent providers), pure `caps: []` durable actors, JS guard split (`overlay_js_guard.blood`), perceptual freshness & `Starlark-Core`/`WASM` MVP cartridges, universal cross-OS surface adapters, `--doctor` `"ecosystem"` discovery, and Swarmsight `/watch` + [`VISUAL_BIBLE.md`](./design/VISUAL_BIBLE.md).
- **What it is not:** A Python/Rust wrapper, a JS/TS runtime host, a wlroots-only Wayland stack, a vendorer of non-permissive (`NONE`, `NOASSERTION`, GPL, `MITNC-1.0`) code, or an unaudited TLS/crypto provider (see **Security Caveats** below).
- **Evidence paths:** `VERSION` (`10.0.0`), `package.lock` (6 verified deps incl. `yamux` & `raft`), `ECOSYSTEM.md`, `THIRD_PARTY_NOTICES.md`, `pawl.toml`, `pawl.baseline.json`, `docs/design/VISUAL_BIBLE.md`, `scripts/gates/g1..g10`, `scripts/verify_phase3_ecosystem.py`, `scripts/verify_phase4_ecosystem.py`, `docs/adr/`, `docs/specs/`, `docs/BENCHMARKS.md`.
- **Governance posture:** Compile-time `caps: []` purity on `psy_types`, `psy_vision`, and `psy_domain`; linear resource ownership on OS/VM/CDP handles; `pkg/psy_mcp/catalog.blood` protected at 75 tools; header-only Bearer auth; fail-closed `TaintFirewall` (`TAINT_UNTRUSTED_VISUAL`).

## Capability-Isolated 9-Package DAG

```mermaid
flowchart TB
  TYPES["pkg/psy_types\ncaps: []\nmodels, errors, tuning, VERSION (10.0.0)"]
  VISION["pkg/psy_vision\ncaps: []\nPNG, diff, SSIM/dHash, Boids/Kerr/Beltrami,\ncoherence, reflex_vision"]
  DOMAIN["pkg/psy_domain\ncaps: []\npolicy, durable_actors, overlay_js_guard,\nstarlark_vm, wasm_vm, ag_ui_pawl, overlay_watch"]
  STORAGE["pkg/psy_storage\ncaps: [Fs, Env, Random, Clock, Scheduler]\natomic I/O, ActionCache, AuthProfileStore, Trace, hybrid_memory (hnsw)"]
  NET["pkg/psy_net\ncaps: [Net, Clock, Random, Fs, Env, Process, Scheduler]\nHTTP/1.1 Poll, WS, CDP, FleetMesh, visual_grounder"]
  BACKENDS["pkg/psy_backends\ncaps: [Net, Fs, Process, Env, Clock, Random, Scheduler]\nMock, MPX, MultiTouch, CUA, NOCA, WindowsUIA, universal_surface"]
  COORD["pkg/psy_coord\ncaps: [Net, Fs, Process, Env, Clock, Random, Scheduler]\nCoordinator, coord_cdp/swarm/platform/reflex"]
  MCP["pkg/psy_mcp\ncaps: [Net, Fs, Process, Env, Stdio, Clock, Random, Scheduler]\ncatalog (75, protected), mcp (reflex profile), http/stdio"]
  APP["app/blood_orgy\nmain.blood: blood-orgy / borg CLI, do run|eval|goal|conformance,\nbench, reflex-bench, overlay-probe"]

  TYPES --> VISION
  TYPES --> DOMAIN
  TYPES --> STORAGE
  DOMAIN --> STORAGE
  TYPES --> NET
  VISION --> NET
  DOMAIN --> NET
  STORAGE --> NET
  NET --> BACKENDS
  BACKENDS --> COORD
  COORD --> MCP
  MCP --> APP
```

## Linear Resource Ownership Table

| Linear Struct | Package | Explicit Teardown | Purpose |
|---|---|---|---|
| `WsClient` | `pkg/psy_net/ws.blood` | explicit close | RFC 6455 WebSocket socket |
| `CdpSession` | `pkg/psy_net/cdp.blood` | explicit close | Live CDP tab session (closed-tab fail-fast) |
| `BloodwrightSession` | `pkg/psy_net/bloodwright.blood` | `BloodwrightSession.close(move s)` | Native Bloodwright NDJSON stdio pipe agent session (`chromium`/`firefox`/`webkit`) |
| `AcpSession` | `pkg/psy_net/acp.blood` | `AcpSession.close(move s)` | Clean-room ACP NDJSON JSON-RPC 2.0 agent CLI session (`agy`/`opencode`/`grok`/`copilot`) & `xade --mcp-tools` verifier |
| `Coordinator` | `pkg/psy_coord/coord.blood` | `Coordinator.close(move c)` | Root pool, stores, and backend owner |
| `ParcelSeal` / `MitosisShard` | `pkg/psy_domain/parcel_sightlines.blood` | `split_mitosis` / `merge_mitosis` / `release_parcel` | Compile-time exclusive zone ownership (`caps: []`) |
| `CartridgeRuntime` | `pkg/psy_domain/starlark_vm.blood` | `CartridgeRuntime.close(move rt)` | Hermetic VM state, `FuelBudget`, SHA-256, lazy cache flag |
| `WaylandSurfaceSession` | `pkg/psy_backends/universal_surface.blood` | `.close(move s)` | Wayland capture/input session handle |
| `PipeWireCaptureStream` | `pkg/psy_backends/universal_surface.blood` | `.close(move s)` | PipeWire DMA-BUF / `wl_shm` stream handle |
| `EisInputSession` | `pkg/psy_backends/universal_surface.blood` | `.close(move s)` | `libei` / EIS input session handle |
| `WgcCaptureSession` | `pkg/psy_backends/universal_surface.blood` | `.close(move s)` | Windows Graphics Capture D3D11 session handle |

## Cross-Repo Parity & Gate Matrix

| Blood Package / Key File | Companion `Psycursis` (Python / Rust) | Verifying Gate | Status |
|---|---|---|---|
| `pkg/psy_types/` | `src/psycursis/models.py`, `tuning.py`, `_version.py` | `g1_workspace.sh` | PASS (`caps: []`) |
| `pkg/psy_vision/` (`+ reflex_vision.blood`) | `rust/psycursis-core/src/{lib,math_ext,reflex_ext}.rs`, `vision.py`, `native_reflex_ext.py` | `g2_vision.sh` | PASS (`caps: []`) |
| `pkg/psy_domain/` (`+ reflex_core, starlark_vm, wasm_vm.blood`) | `policy.py`, `taint_firewall.py`, `shadow_learn.py`, `reflex_core.py`, `reflex_vm.py`, `wasm_vm.rs`, `watch_ui.py`, `ag_ui.py` | `g3_domain.sh` | PASS (`caps: []`, `0` unsafe sinks, `0` forbidden labels) |
| `pkg/psy_storage/` (`+ xade_memory.blood`) | `storage.py`, `action_cache.py`, `auth_profiles.py`, `trace.py` | `g4_storage.sh` | PASS |
| `pkg/psy_net/` (`+ visual_grounder.blood`, `bloodwright.blood`, `acp.blood`) | `http_transport.py`, `backends/cdp_ws.py`, `mesh.py`, `jev.py`, `visual_grounder.py` | `g5_net.sh` | PASS |
| `pkg/psy_backends/` (`+ universal_surface.blood`) | `backends/{mock,mpx_x11,multitouch,cua_driver,noca_lite,windows_desktop,universal_surface}.py` | `g5_net.sh`, `do conformance` | PASS (`16/16` replay fixtures, honest live probes) |
| `pkg/psy_coord/` (`+ coord_reflex.blood`, `coord_bloodwright.blood`) | `coordinator.py`, `coord_{cdp,swarm,platform,reflex}.py` | `g6_mcp_parity.sh`, `g7_live_chromium.sh` | PASS (`159` Chromium E2E green) |
| `pkg/psy_mcp/` (`catalog.blood` protected, `mcp.blood` `reflex_profile`) | `mcp_schemas.py`, `mcp_server.py`, `http_transport.py`, `harness.py` | `g6_mcp_parity.sh` | PASS (`15/35/47/75` + `cua:12`, `reflex:5`) |
| `app/psycursis/main.blood` (`do run\|eval\|goal\|conformance`, `reflex-bench`) | `cli.py`, `cli_daemon.py`, `cli_reflex.py`, `examples/reflex_benchmark.py` | `g8_cli_daemon.sh`, `g9_quality.sh` | PASS (`3,998,832 B` `-O3`, `0` lint warnings) |
| `pawl.toml` / `PAWL_DEBT.md` | `pawl.toml` / `PAWL_DEBT.md` | `g10_pawl_blood.sh` | SKIP locally (missing LLVM 18 for `pawl-blood`; `tomllib` validated) |

## Security Caveats & Open Upstream Tracking

- **Pre-alpha `std.crypto` & missing `std.sys.Net` TLS ([Issue #8](https://github.com/Zero-State-LLC/Psycursis-blood/issues/8)):** Blood's `std.crypto` is documented upstream as early pre-alpha/unaudited, and `std.sys.Net` does not link TLS (`https://` / `wss://` return `PsyError.unsupported`). `--doctor` reports both explicitly in `tls_crypto_readiness`.
- **Artifact confinement:** `confine_artifact_path` rejects symlinks and escapes outside `PSYCURSIS_HOME` (default `~/.psycursis`). `scripts/verify_live_chromium.py` isolates test output via `PSYCURSIS_HOME=<tmp_dir>`.
- **Binary size budget:** `< 5,242,880 B` (`5 MiB`) — measured **`3,998,832 B`** (`3.81 MiB`, `1,244,048 B` headroom).

## Navigation Map

- **Onboarding & invariants:** [`README.md`](../README.md) · [`AGENTS.md`](../AGENTS.md) · [`CODING_STANDARDS.md`](../CODING_STANDARDS.md)
- **Domain vocabulary:** [`GLOSSARY.md`](../GLOSSARY.md)
- **Architecture & MCP surface:** [`docs/ARCHITECTURE.md`](./ARCHITECTURE.md) · [`docs/MCP_TOOLS.md`](./MCP_TOOLS.md) · [`docs/REMOTE_SEATS_AND_TAILSCALE.md`](./REMOTE_SEATS_AND_TAILSCALE.md) · [`docs/design/VISUAL_BIBLE.md`](./design/VISUAL_BIBLE.md)
- **Measured benchmarks:** [`docs/BENCHMARKS.md`](./BENCHMARKS.md)
- **Contracts & decisions:** [`docs/adr/`](./adr/) · [`docs/specs/`](./specs/)
- **Ratchet debt log:** [`PAWL_DEBT.md`](../PAWL_DEBT.md)

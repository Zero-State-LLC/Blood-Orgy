# Blood-Orgy Ecosystem Showcase

**Blood-Orgy** (`v10.0.0` GA, evolved in-place from `Psycursis-blood`) composes permissively licensed (`MIT` / `Apache-2.0`) open-source Blood community projects behind compile-time `caps: []` boundaries and optional **Ecosystem Adapters**. See [`docs/design/VISUAL_BIBLE.md`](./docs/design/VISUAL_BIBLE.md) for the Swiss-Optical visual/motion standard and concept art benchmark plates.

Run `./blood-orgy --doctor` to inspect locally detected Wave 0 tools and optional adapters under the `"ecosystem"` JSON key.

## Wave 0 — Integrated Baseline

| Project | License | Integration Mode | Status |
|---|---|---|---|
| [`context-dot-dev/blood-browser`](https://github.com/context-dot-dev/blood-browser) | MIT | External launcher + CDP / WebMCP | Integrated |
| [`Thimorrow/bloodwright`](https://github.com/Thimorrow/bloodwright) | Apache-2.0 | Pure-Blood NDJSON stdio pipe (`AGENT-PROTOCOL.md`) | Integrated |
| [`fahmiirsyadk/devour`](https://github.com/fahmiirsyadk/devour) | MIT | OTLP/HTTP JSON exporter + Prometheus + Swarmsight `#devour-badge` | Integrated |
| [`Zero-State-LLC/pawl-blood`](https://github.com/Zero-State-LLC/pawl-blood) | Apache-2.0 | CI ratchet & protected-file guard (`g10_pawl_blood.sh`) | Integrated |

## Roadmap — Verified MIT / Apache-2.0 Community Projects (Phases 2–4)

### Phase 2 (`v10.0.0-alpha.2`) — Pure `caps: []`, SIMD `hnsw` & Versioned Memory (**Integrated**)
- [`adonm/blood-inet`](https://github.com/adonm/blood-inet) (Apache-2.0, `caps: []`, `90bcd21b`) — IPv4/IPv6 CIDR parsing, RFC 5952 formatting & SSRF allowlists (`pkg/psy_domain/policy.blood`)
- [`adonm/blood-bm25`](https://github.com/adonm/blood-bm25) (Apache-2.0, `caps: []`, `48d41c2d`) — BM25 full-text search & tokenization (`pkg/psy_domain/hybrid_retrieval.blood`)
- [`anomalyco/blood`](https://github.com/anomalyco/blood) (`pkg/bitmap`, Apache-2.0 / MIT, `caps: []`, `427981f4`, `v0.0.25`) — Transitive bitmap dependency via `bm25` (plus Blood `0.0.25` toolchain)
- [`adonm/blood-hnsw`](https://github.com/adonm/blood-hnsw) (Apache-2.0, `caps: [.Scheduler]`, `7bd304ba`) — SIMD `f32x8` cosine vector index fused via RRF (`pkg/psy_storage/hybrid_memory.blood`)
- [`0xkernveil/BloodDB`](https://github.com/0xkernveil/BloodDB) (MIT, `v0.7.0`, `809feab2`) — External CLI **Ecosystem Adapter** for branchable, 3-way mergeable memory (`pkg/psy_net/blooddb.blood`, `memory_manage branch_*`)

### Phase 3 (`v10.0.0-beta.1`) — Surfaces, Durable Actors, All-6 SDKs, `blood-mcp` & Visual/Motion Bible (**Integrated**)
- [`ribelo/argos`](https://github.com/ribelo/argos) (MIT, `2e6b2188`) — Headless virtual Wayland WM & MCP server adapter (`pkg/psy_net/phase3_adapters.blood`, `universal_surface.blood`)
- [`robzilla1738/blood-computer-use`](https://github.com/robzilla1738/blood-computer-use) (MIT, `235c3af9`) — Background macOS app control adapter (`universal_surface.blood`)
- [`ryuzcorp/blade`](https://github.com/ryuzcorp/blade) (Apache-2.0, `1f50511c`) — Durable actor runtime manifest alignment (`pkg/psy_domain/durable_actors.blood`, `pkg/psy_coord/coord_actors.blood`)
- [`danieljvdm/dracula`](https://github.com/danieljvdm/dracula) (MIT, `8407c638`) — Resumable agent checkpoint & approval gate alignment (`fleet_manage` `actor_*`)
- [`phil65/acp-blood`](https://github.com/phil65/acp-blood) (MIT, `2757dd3a`, ACP schema `507bb6e`) — `session/load` & `session/set_mode` RPC builders (`pkg/psy_net/acp.blood`)
- [`jimmystridh/claude-agents-sdk-blood`](https://github.com/jimmystridh/claude-agents-sdk-blood) (MIT, `0b8a24e7`) — Native `claude`/`claude-code` (`-p --output-format stream-json --input-format stream-json --verbose`) wire protocol adapter & discovery
- [`jimmystridh/codex-sdk-blood`](https://github.com/jimmystridh/codex-sdk-blood) (Apache-2.0, `c0bf2235`) — Native `codex`/`openai-codex` (`app-server`: `initialize`/`initialized`/`thread/start`/`turn/start`/`item/*`/`requestApproval`) wire protocol adapter & discovery
- [`AndreaGriffiths11/blood-mcp`](https://github.com/AndreaGriffiths11/blood-mcp) (MIT, `77536622`, `v0.3.0`) — External compiler-in-the-loop MCP client target (`--print-config blood-mcp`, `do blood-check`)

### Phase 4 (`v10.0.0` GA) — Pure `yamux`/`raft`, Proof Reels, TUI, Local GGUF & Security Sandbox (**Integrated**)
- [`AnonJon/blood-yamux`](https://github.com/AnonJon/blood-yamux) (MIT, `core`, `caps: []`, `341199cc`) — Pure HashiCorp-compatible stream multiplexing (`pkg/psy_domain/mesh_consensus.blood`, `mesh_dispatch yamux_loopback`)
- [`AnonJon/blood-raft`](https://github.com/AnonJon/blood-raft) (MIT, `core`, `caps: []`, `3b460e93`) — Pure deterministic Raft lease quorum with wire serialization (`simulate_raft_lease_election`, `mesh_dispatch raft_elect`)
- [`bikinmotion/bloodmotion`](https://github.com/bikinmotion/bloodmotion) (Apache-2.0, `ab5c14a7`) / [`anomalyco/bloodshot`](https://github.com/anomalyco/bloodshot) (MIT, `476b3f0d`) — Proof reel video renderers fed by pure Swiss-Optical storyboard HTML (`do reel`, `trace_control export_reel_html`)
- [`orhun/batatui`](https://github.com/orhun/batatui) (MIT, `148b86ce`) — Native terminal UI companion adapter (`do tui`)
- [`CapacityLove/blood-rtc`](https://github.com/CapacityLove/blood-rtc) (MIT, `aae69f6f`) — **Experimental / unaudited** WebRTC adapter (opt-in external only; `experimental_unaudited: true` in `--doctor`)
- [`robzilla1738/blood-transfusion`](https://github.com/robzilla1738/blood-transfusion) (MIT, `f24e7a22`) — E2E encrypted P2P artifact transfer adapter
- [`socialitehermit/blood-infer`](https://github.com/socialitehermit/blood-infer) (MIT, `0582b1ed`) / [`Traves-Theberge/llama.blood`](https://github.com/Traves-Theberge/llama.blood) (MIT, `006ea2e0`) — Opt-in local GGUF/LLM inference adapters
- [`betterleaks/bloodleaks`](https://github.com/betterleaks/bloodleaks) (MIT, `dc634df9`) — External secret scanner pre-flight gate (`do scan-secrets` + built-in pure fallback `scan_text_for_secrets`)
- [`everruns/bashkit`](https://github.com/everruns/bashkit) (MIT, `522ed8df`) — VFS-contained virtual Bash sandbox adapter (`do sandbox-exec`)

## Policy & Explicit Exclusions

- Core `-O3` release binary stays under **`< 8 MiB` (`8,388,608 B`)**. Heavy, experimental, or platform-specific integrations remain optional external adapters.
- Every `blood pkg add` dependency must be pinned with `--rev=<sha>`, `--hash=<sha256>`, explicit `--caps=...`, and documented in [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).
- **Excluded (not vendored or linked):** `BenMcH/blood-drive` (`NONE`), `0x7067/bitter-memory` (`NONE`), `mixlayer/bloody-tokens` (`NOASSERTION`), and GPL repos.
- **Protocol-only boundaries (zero source copied):** [`juliomatcom/xade-code`](https://github.com/juliomatcom/xade-code) (`MITNC-1.0`, clean-room ACP / CLI / markdown integration only) and [`ag-ui-protocol/ag-ui`](https://github.com/ag-ui-protocol/ag-ui) (`MIT`, clean-room AG-UI 1.0 SSE bridge in `pkg/psy_domain/ag_ui_pawl.blood`).

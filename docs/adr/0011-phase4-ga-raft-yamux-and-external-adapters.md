# Phase 4 GA (`v10.0.0`): Pure `yamux`/`raft` Core Packages & External Adapters

Status: accepted

Phase 4 (`v10.0.0` GA) completes the `Blood-Orgy` roadmap by pinning two pure `caps: []` zero-FFI consensus/multiplexing packages directly inside `pkg/psy_domain` while keeping nine heavy, media, terminal, crypto, or inference integrations as external **Ecosystem Adapters**:

- **Pinned pure `caps: []` core packages (`pkg/psy_domain/package.blood`, `package.lock`):**
  - `AnonJon/blood-yamux` (`core`, `MIT`, `rev: 341199ccc72225107a70cfd34cde9787ba595cb0`, `caps: []`) — HashiCorp-compatible stream multiplexing with zero I/O inside `yamux_loopback_roundtrip`.
  - `AnonJon/blood-raft` (`core`, `MIT`, `rev: 3b460e93e25a41509f4935d1b3924e8d1c649d50`, `caps: []`) — pure deterministic Raft state machine with wire serialization (`Message.to_bytes`/`from_bytes`) inside `simulate_raft_lease_election`.
- **External subprocess adapters (`pkg/psy_net/phase4_adapters.blood`):**
  - `bikinmotion/bloodmotion` (`Apache-2.0`, `ab5c14a7`) and `anomalyco/bloodshot` (`MIT`, `476b3f0d`) — proof-reel video renderers fed by pure Swiss-Optical storyboard HTML (`render_proof_reel_html`).
  - `orhun/batatui` (`MIT`, `148b86ce`) — native terminal UI companion (`do tui`).
  - `CapacityLove/blood-rtc` (`MIT`, `aae69f6f`) — **opt-in experimental/unaudited** WebRTC adapter (`experimental_unaudited: true` in `--doctor`). Never enabled by default and never advertised as audited TLS/crypto.
  - `robzilla1738/blood-transfusion` (`MIT`, `f24e7a22`) — E2E encrypted P2P artifact transfer.
  - `socialitehermit/blood-infer` (`MIT`, `0582b1ed`) and `Traves-Theberge/llama.blood` (`MIT`, `006ea2e0`) — opt-in local GGUF/LLM inference engines.
  - `betterleaks/bloodleaks` (`MIT`, `dc634df9`) — external secret scanner paired with built-in pure fallback `scan_text_for_secrets`.
  - `everruns/bashkit` (`MIT`, `522ed8df`) — VFS-contained virtual Bash sandbox (`do sandbox-exec`).

## Consequences

- `pure_caps_packages == 3`, `mcp_tool_count == 75` (`pkg/psy_mcp/catalog.blood` untouched), `overlay_unsafe_dom_sinks == 0`, and `swarmsight_forbidden_ui_labels == 0` remain preserved.
- Core `-O3` release binary stays well under `< 8 MiB` (`8,388,608` bytes) with zero unaudited TLS, FFI, or LLM weights statically linked.
- `blood-rtc` carries an explicit `experimental_unaudited: true` flag across `--doctor`, `ECOSYSTEM.md`, `THIRD_PARTY_NOTICES.md`, and `README.md`.
- Every `*_BIN` override honors offline mode (returning `.None` when set to a missing path) consistently across both `optional_adapters` and `phase4`.

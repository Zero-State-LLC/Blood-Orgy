# Blood-Orgy Ecosystem Showcase

**Blood-Orgy** (`v10.0.0-alpha.2`, evolved in-place from `Psycursis-blood`) composes permissively licensed (`MIT` / `Apache-2.0`) open-source Blood community projects behind compile-time `caps: []` boundaries and optional **Ecosystem Adapters**.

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
- `adonm/blood-inet` (Apache-2.0, `caps: []`, `90bcd21b`) — IPv4/IPv6 CIDR parsing, RFC 5952 formatting & SSRF allowlists (`pkg/psy_domain/policy.blood`)
- `adonm/blood-bm25` (Apache-2.0, `caps: []`, `48d41c2d`, transitive `bitmap`) — BM25 full-text search & tokenization (`pkg/psy_domain/hybrid_retrieval.blood`)
- `adonm/blood-hnsw` (Apache-2.0, `caps: [.Scheduler]`, `7bd304ba`) — SIMD `f32x8` cosine vector index fused via RRF (`pkg/psy_storage/hybrid_memory.blood`)
- `0xkernveil/BloodDB` (MIT, `v0.7.0`, `809feab2`) — External CLI **Ecosystem Adapter** for branchable, 3-way mergeable memory (`pkg/psy_net/blooddb.blood`, `memory_manage branch_*`)

### Phase 3 (`v10.0.0-beta.1`) — Surfaces, Durable Actors, Agent SDKs & Compiler Loop
- `ribelo/argos` (MIT) — Headless virtual Wayland WM & MCP server (`bwl`)
- `robzilla1738/blood-computer-use` (MIT) — Background macOS app control
- `ryuzcorp/blade` (Apache-2.0) — Durable Objects actor runtime for persistent rooms/leases
- `danieljvdm/dracula` (MIT) — Resumable agent engine with approval gates & SQLite recovery
- `phil65/acp-blood` (MIT) — Shared ACP types, codecs, agents & clients
- `jimmystridh/claude-agents-sdk-blood` (MIT) — Unofficial Claude Code Agent SDK
- `jimmystridh/codex-sdk-blood` (Apache-2.0) — Unofficial OpenAI Codex app-server SDK
- `AndreaGriffiths11/blood-mcp` (MIT) — Blood compiler diagnostics, signatures & tests over MCP

### Phase 4 (`v10.0.0`) — Proof Reels, TUI, Mesh/P2P, Local GGUF & Security Sandbox
- `bikinmotion/bloodmotion` (Apache-2.0) / `anomalyco/bloodshot` (MIT) — Proof reel renderers
- `orhun/batatui` (MIT) — Native terminal UI companion binary
- `CapacityLove/blood-rtc` (MIT) — Experimental/unaudited WebRTC (opt-in external adapter only)
- `AnonJon/blood-yamux` (MIT) — Multiplexed streams
- `AnonJon/blood-raft` (MIT) — Raft consensus for multi-coordinator lease failover
- `robzilla1738/blood-transfusion` (MIT) — E2E encrypted P2P artifact transfer
- `socialitehermit/blood-infer` (MIT) / `Traves-Theberge/llama.blood` (MIT) — Opt-in local inference
- `betterleaks/bloodleaks` (MIT) — Secret scanner pre-flight gate
- `everruns/bashkit` (MIT) — Virtual Bash interpreter with VFS

## Policy & Explicit Exclusions

- Core `-O3` release binary stays under **`< 8 MiB` (`8,388,608 B`)**. Heavy, experimental, or platform-specific integrations remain optional external adapters.
- Every `blood pkg add` dependency must be pinned with `--rev=<sha>`, `--hash=<sha256>`, explicit `--caps=...`, and documented in [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).
- **Excluded (not vendored or linked):** `BenMcH/blood-drive` (`NONE`), `0x7067/bitter-memory` (`NONE`), `mixlayer/bloody-tokens` (`NOASSERTION`), and GPL repos.
- **Protocol-only boundary:** `juliomatcom/xade-code` (`MITNC-1.0`) — zero source copied; clean-room ACP / CLI / markdown integration only.

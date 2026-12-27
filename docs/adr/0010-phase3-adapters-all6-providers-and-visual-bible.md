# Phase 3 adapter boundaries, all-6 agent providers, `overlay_watch` split & Visual Bible

Status: accepted

Phase 3 (`v10.0.0-beta.1`) integrates eight permissive (`MIT` / `Apache-2.0`) Blood community projects without bloating the core binary or compromising `pure_caps_packages == 3`, cross-OS builds, or security guarantees:

- **`ribelo/argos`** (`MIT`, `bwl` Wayland FFI), **`robzilla1738/blood-computer-use`** (`MIT`, macOS Objective-C FFI), **`ryuzcorp/blade`** (`Apache-2.0`, vendored `tls`/`http` actor workspace), **`danieljvdm/dracula`** (`MIT`, SQLite agent workspace), and **`AndreaGriffiths11/blood-mcp`** (`MIT`, `v0.3.0`, standalone `blood_mcp.main` server) remain optional external **Ecosystem Adapters** discovered at runtime via `pkg/psy_net/phase3_adapters.blood` and invoked over explicit stdio/CLI boundaries with zero shell interpolation.
- **`phil65/acp-blood`** (`MIT`, ACP schema `507bb6e`, depends on unaudited `tls`/`tls.io`), **`jimmystridh/claude-agents-sdk-blood`** (`MIT`), and **`jimmystridh/codex-sdk-blood`** (`Apache-2.0`) are aligned at the protocol/JSON-RPC layer inside `pkg/psy_net/acp.blood` and `pkg/psy_net/launcher.blood` (bringing `discover_acp_providers()` and `do team` to all 6 providers: `agy`, `opencode`, `grok`, `copilot`, `claude`, `codex`) without pulling unaudited TLS into the core binary.
- Pure `caps: []` durable actor checkpointing and approval-gate transitions live in **`pkg/psy_domain/durable_actors.blood`**, persisted atomically in **`pkg/psy_coord/coord_actors.blood`** and dispatched through additive `fleet_manage` actions (`actor_checkpoint`, `actor_approve`, `actor_resume`, `actor_list`) — leaving `pkg/psy_mcp/catalog.blood` (`75` tools) untouched.
- To create generous LOC headroom before future UI work without breaking `pawl.toml`'s regex extracting `pub fn render_watch_html() -> str`, JS compaction and unsafe-sink guard helpers move cleanly out of `pkg/psy_domain/overlay_watch.blood` into **`pkg/psy_domain/overlay_js_guard.blood`**, keeping `render_watch_html()` and all UI strings byte-identical (`overlay_unsafe_dom_sinks == 0`, `swarmsight_forbidden_ui_labels == 0`).
- Visual, contrast, anti-slop (`deslop-ui`), and motion rules are codified in **`docs/design/VISUAL_BIBLE.md`** alongside four generated Swiss-Optical **Visual Benchmark Plates** under `docs/design/concept-art/`.

## Consequences

- Core `-O3` release binary stays well under `< 8 MiB` (`8,388,608` bytes) with zero new unaudited TLS or OS-specific FFI links.
- `overlay_watch.blood` drops from `4,067` to `~3,842` LOC while preserving exact `pawl.toml` metric compatibility.
- Every UI change moving forward has an explicit Motion & Animation Decision Matrix (`prefers-reduced-motion: reduce`, single `rAF` loop, `<= 4 ms` budget) and four visual benchmark plates.

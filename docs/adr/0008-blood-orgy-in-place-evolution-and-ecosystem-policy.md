# Blood-Orgy in-place evolution and ecosystem policy

Status: accepted

We evolve `Zero-State-LLC/Psycursis-blood` in-place into **`Zero-State-LLC/Blood-Orgy`** (`v10.0.0-alpha.1`) instead of spinning out a separate repository, preserving git history, issue links, and CI ratchet continuity. The app package moves from `app/psycursis` to `app/blood_orgy` with primary CLI binary `blood-orgy` and short symlink alias `borg`, while keeping legacy `PSYCURSIS_*` environment variable fallbacks, `psycursis://` MCP resource URIs, `psycursis_quickstart` prompt name, `psycursis_` metrics, MCP `serverInfo.name` containing `"psycursis"`, and Swarmsight `/watch`'s zero-`"Blood"` / zero-`"Mission Control"` UI guard intact for drop-in wire compatibility.

We lift the exact-75 MCP check on the `full` profile to `>= 75` while keeping exact subset parity on `core` (`15`), `browser` (`35`), and `qa` (`47`) and keeping `pawl.toml`'s `mcp_tool_count` ratchet (`direction = "up"`). Core `-O3` release binaries stay under an `< 8 MiB` (`8,388,608` byte) budget; heavy, experimental, OS-specific, or inference projects integrate as optional external adapters. Only `MIT` and `Apache-2.0` Blood projects may be pinned (`--rev`, `--hash`, explicit `--caps`) or vendored; `NONE`, `NOASSERTION`, and GPL repos are excluded, and `MITNC-1.0` repos (such as `juliomatcom/xade-code`) remain strictly outside the binary boundary via clean-room protocol/CLI/markdown integration.

## Considered Options

- **Separate repository:** Rejected because it fragments stars, issue history, CI provenance, and `pawl-blood` baseline continuity.
- **Hard rename of wire URIs and env vars:** Rejected because it breaks existing MCP clients, Python `Psycursis` parity tests, and operator scripts.
- **Vendor all community packages into the core binary:** Rejected because it blows past the `< 8 MiB` single-binary budget and pulls in experimental/unaudited code.

## Consequences

- Protected files (`pawl.toml`, `.github/workflows/ci.yml`, `scripts/gates/*.sh`) change under a single PR labeled `pawl-approved` on its final commit SHA, with zero ratchet thresholds loosened.
- Downstream `Blood-Orgy` phases can add ecosystem packages behind pinned hashes and capability declarations without regressing core purity or wire compatibility.

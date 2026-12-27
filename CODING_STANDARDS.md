# Coding Standards — Blood-Orgy (formerly Psycursis-blood)

Authoritative engineering standards for `Blood-Orgy`. Read `GLOSSARY.md` for domain vocabulary and `docs/adr/` for architectural decisions.

## Core Design Discipline

- **Deep modules at clean seams:** Keep a small **interface** hiding substantial **implementation**. Introduce a **seam** only when at least two **adapters** exist (production + deterministic in-memory test adapter).
- **Ecosystem & license boundary:** Core runtime uses Blood `std`, `cli`, and `bind` plus explicitly pinned `MIT`/`Apache-2.0` packages (`rev` + `caps` in `package.blood`, `blake3` hashes pinned in `package.lock`); never vendor `NONE`, `NOASSERTION`, GPL, or `MITNC-1.0` code.
- **Compile-time capability isolation:** Keep `caps: []` on `pkg/psy_types`, `pkg/psy_vision`, and `pkg/psy_domain`. Put filesystem, network, clock, random, and process effects strictly inside `pkg/psy_storage`, `pkg/psy_net`, `pkg/psy_backends`, `pkg/psy_coord`, and `pkg/psy_mcp`.
- **Linear resource hygiene:** Consume or close every `linear struct` (`WsClient`, `CdpSession`, `Coordinator`, `ParcelSeal`, `MitosisShard`) explicitly on exit, error, and overwrite paths.
- **MCP surface & protected files:** Preserve `pkg/psy_mcp/catalog.blood` (`core: 15`, `browser: 35`, `qa: 47`, `full: 75+`, 14 resources, 5 prompts), `pkg/psy_domain/parcel_sightlines.blood`, `pawl.toml`, `.github/workflows/ci.yml`, and `scripts/gates/*.sh` (edits require an owner-approved `pawl-approved` PR). Add new behavior via additive `action=`/`mode=` dispatch and HTTP routes.
- **Single version source:** Keep `VERSION` (`10.0.0-beta.1`) authoritative and synced with `pkg/*/package.blood`, `app/blood_orgy/package.blood`, and `pkg/psy_types/version.blood` (parity deck HTML headers in `assets/decks/*.html` remain frozen during Phase 1–3 to preserve byte-identical parity and `swarmsight_forbidden_ui_labels = 0`).
- **LOC governance:** Enforce per-file ceilings across `pkg/psy_coord`, `pkg/psy_domain`, `pkg/psy_mcp`, and `pkg/psy_net` via `./scripts/check_loc_governance.sh` (`74` `.blood` files, `39,988` LOC, `165` passing tests as of `v9.2.4`).
- **Artifact confinement & security:** Confine disk paths via `confine_artifact_path` (`Fs.lstat` + `Fs.resolve`), enforce `check_host_allowed`/`check_origin_allowed` + RFC 9112 smuggling checks + `read_http_request_polled_deadline`, keep `taint_firewall` fail-closed with `u32` clamping, and enforce Room RBAC (`403` vs `409`).
- **Safe UI & Bearer auth:** Follow [`docs/design/VISUAL_BIBLE.md`](./docs/design/VISUAL_BIBLE.md) (Swiss-Optical flat surfaces, dual-polarity contrast matrix, Motion & Animation Decision Matrix, `prefers-reduced-motion: reduce`). Maintain zero unsafe DOM sinks (`innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval(`, `new Function` — enforced by `pkg/psy_domain/overlay_js_guard.blood`), zero external CDNs, and zero forbidden UI labels (`Mission Control`, `Blood`) in `pkg/psy_domain/overlay_watch.blood`, `assets/overlay/*.js`, `assets/decks/*`, and concept-art Plates 1–2. Accept auth tokens via `Authorization: Bearer` headers only.
- **Crypto caveat:** `AuthProfileStore` uses AES-256-GCM AEAD with bound AAD and PBKDF2 iterations clamped to `[10_000, 1_000_000]`; document that `std.crypto` is pre-alpha/unaudited wherever `AuthProfileStore` or encrypted storage is referenced.

## Testing & TDD Loop

- **Red → Green vertical slices:** Write one failing test at a public **seam** first, confirm it fails, then implement the minimal code to pass.
- **Deterministic pure tests:** Test `caps: []` modules with literal expected values and explicit seeds — zero I/O or ambient randomness.

## Tight Feedback Commands

```bash
export PATH="$HOME/.blood/bin:$HOME/.local/bin:$PATH"
blood check
blood test pkg/psy_domain
blood test --release
sh scripts/check_loc_governance.sh
sh scripts/gates/g1_workspace.sh
sh scripts/gates/g3_domain.sh
```

Optional native pre-commit hook (zero external deps):

```bash
git config core.hooksPath .githooks
```

## Review Smell Baseline

During `code-review`, flag these Fowler heuristics as judgement calls (repo standards override): Mysterious Name, Duplicated Code, Feature Envy, Data Clumps, Primitive Obsession, Repeated Switches, Shotgun Surgery, Divergent Change, Speculative Generality, Message Chains, Middle Man, Refused Bequest.

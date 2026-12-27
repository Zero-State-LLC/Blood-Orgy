---
title: "Blood-Orgy preserves Psycursis wire URIs, env fallbacks, and Swarmsight UI guard"
author: Daniel
date: 2026-12-27
branch: feat/blood-orgy-phase1-rename
id: l-6d1bf46f
scope: repo
status: active
src: agent
touches:
  - ".github/workflows/release.yml"
  - CODING_STANDARDS.md
  - README.md
  - app/blood_orgy/main.blood
  - docs/ATLAS.md
  - docs/MCP_TOOLS.md
  - pkg/psy_backends/native_adapters.blood
  - pkg/psy_backends/universal_surface.blood
  - pkg/psy_coord/coord_cdp.blood
  - pkg/psy_mcp/psy_mcp_tests.blood
---

## Decided
- Evolve `Psycursis-blood` in-place into `Blood-Orgy` (`app/blood_orgy`, `blood-orgy` binary + `borg` alias) while preserving `psycursis://` MCP resource URIs, `psycursis_quickstart` prompt, `psycursis_` metrics, MCP `serverInfo.name` (`"psycursis"`), and `PSYCURSIS_*` environment variable fallbacks via `psy_storage.env_with_legacy`.
- Keep Swarmsight `/watch` and `assets/decks/*.html` free of `"Blood"` and `"Mission Control"` strings so `swarmsight_forbidden_ui_labels` stays at `0` and parity decks stay byte-identical with `Psycursis`.

## Watch out
- Do not silently fall back from an explicitly set non-existent `BLOOD_ORGY_NOCA_BIN` to `PSYCURSIS_NOCA_BIN`.
- Keep core `-O3` release binaries strictly under `8 MiB` (`8,388,608` bytes); heavy or experimental community integrations stay external adapters.

## In the code:
- `pkg/psy_storage/storage.blood` (`resolve_state_dir`, `env_with_legacy`)
- `pkg/psy_mcp/harness.blood` (`run_doctor_with_cfg`, `n_full >= 75`)
- `pawl.toml` (`swarmsight_forbidden_ui_labels`, `mcp_tool_count`)
- `docs/adr/0008-blood-orgy-in-place-evolution-and-ecosystem-policy.md`

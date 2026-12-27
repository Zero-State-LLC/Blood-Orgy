---
title: pawl-approved label must trigger labeled event on final commit SHA
author: Daniel
date: 2026-12-27
branch: feat/blood-orgy-phase1-rename
id: l-75c9940d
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
- Apply (or remove and re-add) the `pawl-approved` label only after pushing the final commit SHA on a PR touching `pawl.toml`, `.github/workflows/ci.yml`, `scripts/gates/*.sh`, or ADR/contract files.
- Keep `pawl-blood-ratchet` free of `--approved`, `--bootstrap`, `continue-on-error`, and `|| true`.

## Tried and ruled out
- Applying `pawl-approved` before pushing a follow-up fix commit: `pawl-blood` validates approval only on the `labeled` webhook event whose PR `head.sha` matches the checked-out commit, so a subsequent `synchronize` run refuses the earlier label.

## In the code:
- `.github/workflows/ci.yml` (`pull_request` types include `labeled` and `unlabeled`)
- `scripts/gates/g10_pawl_blood.sh`
- `pawl.toml` (`guard.extra_protected`)

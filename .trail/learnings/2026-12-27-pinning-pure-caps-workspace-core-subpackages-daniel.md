---
title: "Pinning pure caps:[] workspace core subpackages and isolating Phase 4 external adapters"
author: Daniel
date: 2026-12-27
branch: feat/blood-orgy-phase4-v10-ga
id: l-ba7f24a8
scope: repo
status: active
src: agent
touches:
  - app/blood_orgy/main.blood
  - pkg/psy_domain/mesh_consensus.blood
  - pkg/psy_net/ecosystem.blood
  - pkg/psy_domain/package.blood
  - pkg/psy_net/phase3_adapters.blood
  - pkg/psy_net/phase4_adapters.blood
  - pkg/psy_coord/coord_phase4.blood
---

## Decided
- Pin `AnonJon/blood-yamux` (`path: "core"`) and `AnonJon/blood-raft` (`path: "core"`) directly inside `pkg/psy_domain/package.blood` with `caps: []` and zero FFI. Both compile cleanly on Blood `0.0.25`, preserve `pure_caps_packages == 3`, and keep the `-O3` release binary well under `< 8 MiB` (`4.44 MiB`) while running real wire-serialized Raft quorum elections and Yamux multiplexed streams.
- Keep heavy, media, terminal, crypto, or local-inference Phase 4 repos (`bloodmotion`, `bloodshot`, `batatui`, `blood-rtc`, `blood-transfusion`, `blood-infer`, `llama.blood`, `bloodleaks`, `bashkit`) as external subprocess adapters behind shared `discover_adapter_bin` (`pkg/psy_net/phase3_adapters.blood` + `phase4_adapters.blood`), returning `.None` when explicit `*_BIN` overrides point to missing paths so `wave0`, `optional_adapters`, `phase3`, and `phase4` agree on offline mode.
- Always label `CapacityLove/blood-rtc` as `experimental_unaudited: true` in `--doctor` and docs — never enable by default or present as audited TLS/crypto.

## Tried and ruled out
- Single-shot `yamux` `outgoing()` drain and single `server.read(..., 65536)` per stream: risks truncating multi-chunk or >64 KiB payloads; both now loop until drained.
- Leaving `discover_tool_bin` falling back to `$HOME/.local/bin`/`PATH` when an explicit `*_BIN` env var points to a missing path: caused inconsistent offline-mode reporting between `wave0`/`optional_adapters` and `phase3`/`phase4`.

## In the code:
- `pkg/psy_domain/package.blood`
- `pkg/psy_domain/mesh_consensus.blood`
- `pkg/psy_net/phase4_adapters.blood`
- `pkg/psy_net/ecosystem.blood`
- `pkg/psy_coord/coord_phase4.blood`
- `app/blood_orgy/main.blood`

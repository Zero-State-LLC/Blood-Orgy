---
title: "WSL PATH probes, confined snap Chromium, and Phase 3 external adapter boundaries"
author: Daniel
date: 2026-12-27
branch: feat/blood-orgy-phase3-surfaces-actors-sdks
id: l-ccb9a476
scope: repo
status: active
src: agent
touches:
  - docs/adr/0010-phase3-adapters-all6-providers-and-visual-bible.md
  - docs/design/concept-art/01-swarmsight-daylight-viewport.png
  - docs/design/concept-art/03-cursor-physics-and-yield-field.png
  - docs/design/render_visual_plates.py
  - docs/specs/10-blood-orgy-phase3-surfaces-actors-sdks-and-visual-bible.md
  - pkg/psy_coord/coord_actors.blood
  - pkg/psy_mcp/psy_mcp_tests.blood
  - pkg/psy_net/ecosystem.blood
  - pkg/psy_net/launcher.blood
  - pkg/psy_net/phase3_adapters.blood
---

## Decided
- Use `find_in_path_filtered(exe, true)` for binary discovery across `pkg/psy_net/launcher.blood` (`discover_blood_browser`, `discover_bloodwright`, `discover_lightpanda`, `discover_xade`, `discover_acp_providers`) and `pkg/psy_net/phase3_adapters.blood` so WSL `/mnt/` 9P mounts are skipped while preserving Windows `;`/`\` splitting.
- In `docs/design/render_visual_plates.py`, prefer unconfined Playwright Chromium (`~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome`) over Ubuntu `/snap/bin/chromium`, and honor `BLOOD_ORGY_CHROMIUM`.
- Extract `overlay_js_guard.blood` from `overlay_watch.blood` while keeping `pub fn render_watch_html() -> str` byte-identical so `pawl.toml` metric regexes remain unaffected (`3,853 / 4,100` LOC).

## Tried and ruled out
- Unfiltered `find_in_path(...)` on WSL2: 42 `/mnt/c/...` 9P dirs caused 5 tests in `pkg/psy_coord` to hit the 30s timeout; skipping `/mnt/` dropped the entire `psy_coord` suite to 11s (`34/34`).
- Ubuntu `/snap/bin/chromium` for headless screenshots into `.gemini/` paths: snap confinement redirects `/tmp` and denies hidden dotdirs, silently producing invalid/missing PNG output.
- Linking `argos`, `blood-computer-use`, `blade`, `dracula`, `acp-blood`, or `blood-mcp` directly into the core binary: excluded to preserve `pure_caps_packages == 3`, cross-OS builds, zero unaudited TLS, and `< 8 MiB` binary size.

## In the code:
- `pkg/psy_net/launcher.blood`
- `pkg/psy_net/phase3_adapters.blood`
- `pkg/psy_net/ecosystem.blood`
- `pkg/psy_domain/overlay_js_guard.blood`
- `pkg/psy_domain/overlay_watch.blood`
- `docs/design/render_visual_plates.py`

# Blood-Orgy Visual & Motion Bible

**North Star:** *Swiss-Optical Instrument.* Every pixel on Swarmsight and every diagram in Blood-Orgy behaves like a precision optical metrology tool — flat calibrated surfaces, single-pixel hairlines, legible tabular typography, and motion that only exists to explain a physical state change.

> [!IMPORTANT]
> Swarmsight UI surfaces (`render_watch_html()`, `assets/decks/*.html`, `assets/overlay/*.js`, and concept-art benchmark Plates 1–2) must contain **zero** occurrences of `"Mission Control"` or `"Blood"`. Keep those terms strictly in backend, CLI, and architecture documentation (such as Plate 4).

## 1. Anti-Slop Rules (`deslop-ui`)

- **Flat surfaces only.** No radial glows, drop-shadow halos, linear/radial gradients, blur filters, or glassmorphism noise on interactive chrome.
- **No decorative icons or ambient motion.** Zero sparkle icons, zero pulsing status dots, zero shimmer skeletons, zero auto-rotating idle rings.
- **No colored left borders or nested borders.** Group related controls through spacing (proximity principle) and at most one hairline divider.
- **Plain, literal copy.** One term per concept across every surface. Buttons name the exact action (`Approve`, `Reject`, `Pause all`, `Send`). No eyebrow labels, no zero-padded numbering (`01`, `02`) on UI chrome, no all-caps prose, and no middle-dot or pipe separators joining prose.
- **One filled primary button per view.** Every other button uses an outlined or quiet treatment.
- **Monospace strictly for machine text.** IDs (`AI-01`, `G-07`, `INV-4129`), paths, hex tokens, timestamps, coordinates, and commands use monospace with `tabular-nums`. Menus, labels, headings, and prose use sans-serif.
- **Badges only for exceptions.** Default states appear as plain text; bordered/tinted exception chips appear only when the operator must notice a hold, block, or failure.
- **Charts use straight lines and square marks.** Always show isolated points; never smooth curves over discrete samples.

## 2. Dual-Polarity Color System & WCAG Contrast

Contrast ratios are computed against the exact rendered hex pairs from [`render_visual_plates.py`](./render_visual_plates.py).

### Daylight Polarity (`Viewport` & default document inspection)

| Role | Token | Hex | Against | Contrast | Text Rule |
|---|---|---|---|---|---|
| Ground | `day.ground` | `#ECEFF3` | `day.ink` (`#0D1520`) | **15.90:1** | AA / AAA |
| Surface / paper | `day.surface` | `#FFFFFF` | `day.ink` (`#0D1520`) | **18.34:1** | AA / AAA |
| Secondary surface | `day.surface_alt` | `#F4F6F9` | — | — | Rail & input well |
| Structural hairline | `day.hairline` | `#D2D8E2` | — | — | 1px dividers only |
| Primary ink | `day.ink` | `#0D1520` | `#FFFFFF` | **18.34:1** | Body, headings |
| Secondary ink | `day.ink_sec` | `#4A5568` | `#FFFFFF` | **7.53:1** | AA / AAA |
| Muted ink | `day.ink_muted` | `#64748B` | `#FFFFFF` | **4.76:1** | AA normal text |
| Optic blue (primary) | `day.cobalt` | `#1B5CFF` | `#FFFFFF` | **5.22:1** | AA normal text / CTA fill (`#FFFFFF` ink = 5.22:1) |
| Cobalt tint | `day.cobalt_soft` | `#E8EFFF` | `#1B5CFF` | **4.53:1** | AA active row / focus fill |
| Yield / warning stroke | `day.amber` | `#D97706` | `#FFFFFF` | **3.19:1** | Stroke / large UI (use darker ink on light text badges) |
| Active pass stroke | `day.emerald` | `#10B981` | `#FFFFFF` | **2.54:1** | Stroke / non-text mark (pair with `#0D1520` text on light fills) |
| Blocked / deny | `day.crimson` | `#DC2626` | `#FFFFFF` | **4.83:1** | AA normal text / destructive outline |

### Obsidian Night Polarity (`3D Strata`, physics & architecture blueprints)

| Role | Token | Hex | Against | Contrast | Text Rule |
|---|---|---|---|---|---|
| Ground | `night.ground` | `#0B1018` | `night.ink` (`#E8EEF7`) | **16.34:1** | AA / AAA |
| Strata plate / surface | `night.surface` | `#121926` | `night.ink` (`#E8EEF7`) | **15.09:1** | AA / AAA |
| Elevated panel | `night.surface_alt` | `#182132` | — | — | Active Aperture / SDK nodes |
| Structural hairline | `night.hairline` | `#253046` | — | — | 1px dividers only |
| Primary ink | `night.ink` | `#E8EEF7` | `#121926` | **15.09:1** | Body, headings |
| Secondary ink | `night.ink_sec` | `#9AA8BF` | `#121926` | **7.32:1** | AA / AAA |
| Muted ink | `night.ink_muted` | `#6E7E98` | `#121926` | **4.28:1** | Mono metadata / graphical (AA large) |
| Optic blue | `night.cobalt` | `#2E74FF` | `#121926` | **4.24:1** | Graphical / active border (`#E8EEF7` fill text = 3.56:1, use bold/large or `#0B1018` / `#FFFFFF`) |
| Focus sky | `night.sky` | `#7AA2FF` | `#121926` | **7.08:1** | AA / AAA text & rays |
| Amber hold | `night.amber` | `#F59E0B` | `#121926` | **8.20:1** | AA / AAA |
| Emerald pass | `night.emerald` | `#10B981` | `#121926` | **6.94:1** | AA / AAA |
| Crimson deny | `night.crimson` | `#DC2626` | `#121926` | **3.65:1** | Graphical border / stroke (pair with lighter ink for small dark-mode copy) |

## 3. Typography, Proximity & Layout Grid

- **Type families:**
  - UI & prose: `Inter`, `Liberation Sans`, `DejaVu Sans`, `Helvetica Neue`, `Arial`, sans-serif.
  - Machine literals: `JetBrains Mono`, `Liberation Mono`, `DejaVu Sans Mono`, monospace (`font-variant-numeric: tabular-nums`).
- **Scale:** Topbar brand `15px` (600), view heading `22px–26px` (600, `-0.02em`), section heading `13px` (600), body/table `12.5px–13.5px` (400–500), mono telemetry `10px–11.5px`.
- **Spacing & alignment:** Base 4px unit. Tight intra-group spacing (`6px–10px`), wide inter-group breaks (`24px–32px`). Fixed bar heights (`54px` topbar, `58px` Direct bar, `32px–36px` controls) with identical sibling heights and zero font-weight shift on selection to prevent layout shift.
- **Viewport dominance:** Primary canvas occupies ~78% width; quiet right rail is fixed `300px–320px`. Main content fits above the fold on `1440×900` and `1920×1080`.

## 4. Motion & Animation Decision Matrix

Motion is permitted **only** when it communicates spatial continuity, physical causality, or state ownership. All allowed animations use **GPU-composited `transform` and `opacity` only**, share a **single `requestAnimationFrame` loop**, stay within a **`<= 4 ms` per-frame budget**, and snap cleanly to their final state in **`0 ms`** when `prefers-reduced-motion: reduce` is active.

| Surface / Interaction | Decision | Timing & Easing | Physical Meaning / Reason | Reduced-Motion Fallback |
|---|---|---|---|---|
| **Focus lens target lock** | **Allowed** | `140 ms`, `ease-out`, scale `1.00 → 1.04`, max `0.6%` overshoot | Confirms exact pixel-snapped target acquisition before click/edit | Instant `0 ms` bracket snap |
| **Kerr yield field deflection** | **Allowed** | Continuous, `dt <= 16.6 ms`, tangential swirl (`spin a = 0.65`, `min_sep = 28px`) | Shows why cursor `AI-03` routes around `AI-01`'s active lease without colliding or stalling | Step-wise waypoint snap with static yield ring |
| **Mitosis split (`SEAL A` / `SEAL B`)** | **Allowed** | `260 ms` (`0 → 120 → 260 ms → settled`), `cubic-bezier(0.2, 0, 0, 1)` | Visualizes one lease cell partitioning into two isolated sibling branches (`gap >= 72px`) | Instant split render at settled coordinates |
| **3D Strata Aperture (`0 / 1 / 2 / 3`)** | **Allowed** | `180 ms`, `ease-out`, `translateY` only | Explains vertical plane separation across `PAGE`, `PAGE TOOLS`, `STREAM`, `PAWL CATCH` | Instant plane offset jump |
| **Cursor trajectory playback** | **Allowed** | Linear-in-time or VSync-adaptive `AdaptivePathEvent` | Preserves causal ordering between replay events | Static straight-line path with square ticks |
| **Ambient pulsing status dots** | **Forbidden** | — | Creates false urgency and wastes frame budget | N/A (never built) |
| **Breathing glows / neon halos** | **Forbidden** | — | Violates Swiss-Optical flat surface contract | N/A (never built) |
| **Shimmer loading skeletons** | **Forbidden** | — | Visual noise; use one static layout-matched skeleton | N/A (never built) |
| **Bounce / elastic overshoot springs** | **Forbidden** | — | Distracts from precision targeting (`> 1%` overshoot banned) | N/A (never built) |
| **Auto-rotating idle rings / spinners** | **Forbidden** | — | Decorative motion with no spatial meaning | N/A (never built) |

## 5. Visual Benchmark Plates (`1920×1080` PNG)

Generated deterministically from HTML/SVG via `docs/design/render_visual_plates.py` using unconfined headless Chromium (zero external pip dependencies). Re-render with:

```sh
python3 docs/design/render_visual_plates.py \
  --out-dir docs/design/concept-art
```

| Plate | File | Polarity | Benchmark Scope |
|---|---|---|---|
| Plate 1 | [`concept-art/01-swarmsight-daylight-viewport.png`](./concept-art/01-swarmsight-daylight-viewport.png) | Daylight | Primary Swarmsight viewport with DOM-snapped `AI-01`..`AI-04` cursors, Kerr yield ring (`r=96px`), quiet rail, pending gate decision, and Direct bar. Zero `"Mission Control"` / `"Blood"`. |
| Plate 2 | [`concept-art/02-swarmsight-obsidian-night.png`](./concept-art/02-swarmsight-obsidian-night.png) | Obsidian Night | 2:1 isometric 3D Strata (`PAGE`, `PAGE TOOLS`, `STREAM`, `PAWL CATCH`), orthogonal drop shafts, `Aperture 0–3`, `Finish Line / Glass / Optic`. Zero `"Mission Control"` / `"Blood"`. |
| Plate 3 | [`concept-art/03-cursor-physics-and-yield-field.png`](./concept-art/03-cursor-physics-and-yield-field.png) | Split 2×2 | Focus lens response profile, RK2-integrated Kerr yield streamlines, Mitosis split (`SEAL A` / `SEAL B`), and deterministic Parcel sightlines (`0.72` / `0.19` / `0.09`). |
| Plate 4 | [`concept-art/04-capability-architecture-diagram.png`](./concept-art/04-capability-architecture-diagram.png) | Obsidian Night | Concentric capability blueprint (`caps: []` core, host caps ring, 6 ACP/agent providers, dashed external adapters outside `< 8 MiB` process boundary). |

## 6. Automated Visual Benchmark Rubric

Every future Swarmsight UI or rendering change is scored against these checks:

| Gate | Metric | Pass Threshold | Enforcement |
|---|---|---|---|
| **PNG integrity & geometry** | Header magic + dimensions | `\x89PNG\r\n\x1a\n`, exact `1920×1080` | `scripts/verify_phase3_ecosystem.py` |
| **Label hygiene** | `"Mission Control"` / `"Blood"` in UI & Plates 1–2 | **`0`** occurrences | `render_visual_plates.py` + `pawl-blood` (`swarmsight_forbidden_ui_labels`) |
| **DOM safety** | Unsafe DOM sinks (`innerHTML`, etc.) | **`0`** occurrences | `overlay_js_guard.blood` + `pawl-blood` (`overlay_unsafe_dom_sinks`) |
| **Visual regression (SSIM)** | Playwright/CDP capture vs benchmark plate | `>= 0.985` default (structural parity) | `vision_ssim_diff` / `ghost_compare` |
| **Frame time budget** | Single `rAF` active frame | `<= 4.0 ms` (target `<= 3.2 ms`) | `cdp_perf_audit` |
| **Reduced motion** | `prefers-reduced-motion: reduce` | `0 ms` snap, zero running CSS animations | Manual + Playwright media emulation |
| **Module size ceiling** | `pkg/psy_domain/overlay_watch.blood` | `<= 4,100` LOC (currently `3,853`) | `scripts/check_loc_governance.sh` |
| **Contrast parity** | Primary/secondary body copy | `>= 4.5:1` WCAG AA (`>= 3.0:1` graphical) | Verified table above |

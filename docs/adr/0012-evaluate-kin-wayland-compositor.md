# Evaluate Kin as an Optional Wayland Seat and Computer-Use Adapter

Status: proposed
Date: 2027-01-01

This is a research lead, not a decision. In a post dated 2026-12-31, Alex Spinu (`alspinu`) presents Kin, a Wayland compositor written in Blood with a computer-use engine. The post claims that its custom Wayland protocol, Cannula, was first written in Rust and then rewritten in Blood; that it works through AT-SPI2 with optional small local or cloud models; that it is built around plugins; and that its core models take less than 100 MB. These claims come from the author and have not been verified here.

The post says an open-source release is still to come. A GitHub search on 2027-01-01 found no Kin repository, so its license, code and protocol cannot be checked yet.

Synorgy already covers this ground in two ways. `BwrapHeadlessWaylandSeatAdapter` in `pkg/psy_backends/universal_surface.blood` starts a headless seat and accepts only `cage`, `weston` or `gamescope`. The `ribelo/argos` adapter in `pkg/psy_net/phase3_adapters.blood` connects a headless Wayland window manager over MCP. ADR 0007 rejected a stack built on wlroots-only protocols and a custom headless window manager, because it fails on GNOME, KDE Plasma, macOS and Windows.

The proposal is to evaluate Kin, once its source is public, as an external and optional adapter next to `argos`. It would touch `pkg/psy_net/phase3_adapters.blood`, the compositor check in `universal_surface.blood` if Kin can run headless, and `ECOSYSTEM.md`. It would not become a default or a pinned package. No code, pin or dependency changes with this record.

## Considered Options

- **Evaluate Kin as an optional external adapter after release (proposed).** Keeps the current seats and the `argos` adapter as they are.
- **Adopt Cannula as the main capture and input path.** Not proposed: it would depend on one compositor, which is what ADR 0007 rejected.
- **Do nothing until Kin has a stable release.** Reasonable if the source or its license does not appear.

## Consequences

- **Expected benefit:** a compositor designed for computer use could give more reliable window and accessibility data than screenshots alone, in the same language as this project.
- **Risk:** the release may not happen, or may carry a license other than MIT or Apache-2.0, which this project could not pin or vendor. A private protocol adds maintenance for one compositor. Optional cloud models would also need to respect offline mode.
- **To measure before accepting:** a public source with a usable license; a build with the Blood toolchain this repo uses at that time; a headless start inside the existing `bwrap` sandbox; task success, latency and memory on the same tasks with Kin, `argos` and the current `cage` or `weston` seat; and a run with no network to confirm that no cloud model is needed.

## Sources

- Post: https://x.com/alspinu/status/2138701143895126323

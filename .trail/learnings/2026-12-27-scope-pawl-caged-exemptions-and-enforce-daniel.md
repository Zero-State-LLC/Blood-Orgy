---
title: Scope pawl_caged exemptions and enforce SSRF across all URL entrypoints
author: Daniel
date: 2026-12-27
branch: fix/v10-security-and-reliability-hardening
id: l-36470cde
scope: repo
status: active
src: agent
touches:
  - CHANGELOG.md
  - pkg/psy_coord/coord.blood
  - pkg/psy_domain/policy.blood
  - pkg/psy_domain/psy_domain_phase4_tests.blood
  - pkg/psy_mcp/http_server.blood
  - app/blood_orgy/main.blood
---

## Decided
- Route SSRF host checks (scoped IPv6 `%`, non-canonical numeric IPv4, cloud metadata including `100.100.100.200/32` and mapped/SIIT/NAT64 IPv6 forms, `metadata.goog`, link-local, ULA, unspecified) through shared `enforce_safe_host` and enforce them in `is_url_allowed`, `enforce_url_policy`, and `validate_fleet_url` — not only in fleet validation.
- Keep `policy_set`, `fleet_manage`, `memory_manage`, `playbook_manage`, and `reflex_manage` blocked while `pawl_caged` or `paused`, and scope `trace_control` via `is_mutating_tool_call` so only read-only forensic actions (`status`, `verify_receipts`, `receipts`, `scan_secrets`, and in-memory `export_proof`) bypass the cage while disk-writing actions (`export_reel_html`, `export_proof` with `path`, `export`, `shadow_*`, `dagger_*`) stay blocked.
- Parse exact `Content-Type` media types (stripping `;charset=...`) for the HTTP `POST` `415` CSRF check and pass `BLOOD_ORGY_AUTH_TOKEN` to `do serve` via `cmd.env` (never `argv`), persisting `daemon_default.json` with mode `0600`.

## Tried and ruled out
- Putting all of `trace_control` unconditionally in `is_mutating_tool`: broke `verify_receipts` and `export_proof` forensics immediately after a Pawl Catch cage event.
- Enforcing metadata/non-canonical IP blocks only in `validate_fleet_url`: live adversarial probing showed `cdp_navigate` (which calls `enforce_url_policy`) still accepted `http://169.254.169.254/` when `allowed_hosts` was empty.
- Substring matching `ct.contains("application/json")` for CSRF checks: accepted malformed media types containing that substring.

## Watch out
- Keep `is_local_host("0.0.0.0") == true` for existing unit tests while still blocking `0.0.0.0/8` inside `is_metadata_or_link_local_host`.
- `tcp_connect` currently calls `tcp_connect_guarded` with `SecurityPolicy.default()` (empty `allowed_fleet_hosts`); callers connecting to explicitly allowlisted IPv6 ULA/Tailscale hosts should pass their policy directly.

In the code:
- `pkg/psy_domain/policy.blood` (`enforce_safe_host`, `is_url_allowed`, `enforce_url_policy`, `validate_fleet_url`, `is_metadata_or_link_local_host`)
- `pkg/psy_coord/coord.blood` (`is_mutating_tool`, `is_mutating_tool_call`)
- `pkg/psy_mcp/http_server.blood` (exact media-type `415` CSRF check)
- `app/blood_orgy/main.blood` (`do serve` `cmd.env` token forwarding and `0600` daemon state)

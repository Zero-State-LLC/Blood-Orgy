---
title: Bind room multi-sig approvals to hashed principals and split NDJSON bytes before UTF-8 decode
author: Daniel
date: 2026-12-27
branch: fix/v10-principals-auth-utf8-protocols-and-ci-pins
id: l-2986177a
scope: repo
status: active
src: agent
touches:
  - app/blood_orgy/main.blood
  - pkg/psy_domain/auth_principals.blood
  - pkg/psy_domain/psy_domain_phase4_tests.blood
  - pkg/psy_mcp/http_auth.blood
  - pkg/psy_net/acp.blood
  - pkg/psy_net/psy_net_xade_tests.blood
  - pkg/psy_storage/auth_profiles.blood
  - ".github/workflows/ci.yml"
  - CODING_STANDARDS.md
  - pkg/psy_mcp/http_server.blood
---

## Decided
- Store only SHA-256 token hashes (`principals.json`, mode `0600`, version `1`, unique `id` and `token_sha256`) minted by `blood-orgy do auth-mint` and resolve a `VerifiedPrincipal` in `authenticate_principal` (full scan, fail-closed on duplicate hash match).
- Bind `/rooms/<id>/presence|takeover|approve` strictly to `VerifiedPrincipal`: legacy shared `--auth-token` defaults `/presence` to `observer`, rejects privileged role assignment (`403`), and rejects `/takeover` and `/approve` (`403`, using stored `room_escalation_required_k`).
- Store `rx_buf` as raw `std.bytes.Bytes` in `AcpSession` and `BloodwrightSession`, popping lines on `0x0A` via `pop_ndjson_line_bytes` before UTF-8 decoding, and route `claude` (`-p --output-format stream-json --input-format stream-json --verbose`) and `codex app-server` through their native wire protocols with `sanitize_jsonrpc_id_token` checking `skip_value()` + `at_end()`.

## Tried and ruled out
- Single shared bearer token with `--admin-token` alone: cannot distinguish Operator A from Operator B, so a single token holder could still forge a 2-of-2 approval.
- Decoding raw 4 KiB pipe chunks to `str` before splitting on `\n`: breaks multi-byte UTF-8 sequences that straddle read boundaries.

## Watch out
- Editing `.github/workflows/ci.yml` or `release.yml` trips `pawl-blood guard` (`PROTECTED_CHANGED`), so PRs touching them require the `pawl-approved` label via the GitHub REST API.
- `hash_auth_token_sha256` relies on `std.crypto` SHA-256 (pre-alpha / unaudited runtime caveat per `CODING_STANDARDS.md`).

In the code:
- `pkg/psy_domain/auth_principals.blood`
- `pkg/psy_storage/auth_profiles.blood` (`load_principals_file`, `upsert_principal_hash`)
- `pkg/psy_mcp/http_auth.blood`, `pkg/psy_mcp/http_server.blood`, `pkg/psy_coord/coord_platform.blood` (`room_escalation_required_k`)
- `pkg/psy_net/acp.blood` (`pop_ndjson_line_bytes`, `sanitize_jsonrpc_id_token`, `acp_prompt_claude_stream`, `acp_prompt_codex`), `pkg/psy_net/bloodwright.blood`

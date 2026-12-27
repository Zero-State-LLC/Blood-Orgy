# Third-Party Notices

`Blood-Orgy` is licensed under the Apache License 2.0 (see [LICENSE](./LICENSE) and [NOTICE](./NOTICE)).

## Integrated Wave 0 External Tools

These projects are invoked as external processes/protocols or CI tooling and are **not** statically vendored into the `Blood-Orgy` core binary:

| Project | License | Role |
|---|---|---|
| [`context-dot-dev/blood-browser`](https://github.com/context-dot-dev/blood-browser) | MIT | Headless browser server (`serve --cdp --shared --enable-features=WebMCP`) |
| [`Thimorrow/bloodwright`](https://github.com/Thimorrow/bloodwright) | Apache-2.0 | Multi-engine browser automation via NDJSON stdio pipe |
| [`fahmiirsyadk/devour`](https://github.com/fahmiirsyadk/devour) | MIT | Local OTLP/Prometheus observability collector |
| [`Zero-State-LLC/pawl-blood`](https://github.com/Zero-State-LLC/pawl-blood) | Apache-2.0 | CI ratchet & protected-file tamper guard |

## Clean-Room Protocol Boundary (No Source Copied)

| Project | License | Boundary |
|---|---|---|
| [`juliomatcom/xade-code`](https://github.com/juliomatcom/xade-code) | MITNC-1.0 | Zero source copied. Interoperates only via public ACP NDJSON JSON-RPC 2.0, CLI discovery, and markdown memory import. |

## Policy for Future `blood pkg add` Dependencies

1. Only **`MIT`** and **`Apache-2.0`** repositories are eligible. Repos with `NONE`, `NOASSERTION`, GPL, or non-commercial licenses (`MITNC-1.0`) must never be vendored or linked.
2. Every pinned dependency must specify `--rev=<commit-sha>`, `--hash=<sha256>`, and minimal explicit `--caps=...`.
3. Add a row to this file in the same PR that adds the dependency.

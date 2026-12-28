# Non-KVM Seats & Running Synorgy Over Tailscale

KVM (`/dev/kvm`) is only required for `MicroVm` live-RAM VM forking (`Firecracker` / `Cloud Hypervisor`). All other Seat, capture, and remote fleet workflows run without KVM — and across machines over **Tailscale**.

## Local Zero-KVM Seat Options

- **`bwrap-overlay`:** Rootless `bwrap` + `Xvfb` copy-on-write desktop Seats on Linux/WSL2 (no KVM, no Docker).
- **`BwrapHeadlessWaylandSeat`:** Isolated headless Wayland compositor (`cage`/`weston`/`gamescope`) with private `XDG_RUNTIME_DIR` and `WAYLAND_DISPLAY`.
- **`noca-lite`:** External/hosted computer-use sandboxes and VMs managed via NOCA CLI.
- **`RemoteMesh` over Tailscale:** Delegate live Windows WGC/UIA, macOS ScreenCaptureKit/AX, or Linux desktop work to another machine on your tailnet.

## Running Behind `tailscale serve` (HTTPS)

Bind `synorgy` strictly to loopback (`127.0.0.1`) and pass your MagicDNS origin in `--allowed-origins`:

```bash
# Single-operator legacy Bearer token (observer-scoped on room routes)
export SYNORGY_AUTH_TOKEN="$(openssl rand -hex 24)"
./synorgy --transport http --host 127.0.0.1 --port 8790 \
  --allowed-origins "https://worker-01.tail1234.ts.net"

tailscale serve --bg http://127.0.0.1:8790
```

## Multi-Operator Rooms (`--principals` & `do auth-mint`)

For real `k`-of-`n` room approvals across teammates on a tailnet, mint separate SHA-256 hashed bearer tokens stored in a mode `0600` `principals.json` (no plaintext tokens on disk):

```bash
./synorgy do auth-mint --id ada --role operator --principals ~/.synorgy/principals.json
./synorgy do auth-mint --id bob --role reviewer --principals ~/.synorgy/principals.json
./synorgy --transport http --host 127.0.0.1 --port 8790 \
  --principals ~/.synorgy/principals.json \
  --allowed-origins "https://worker-01.tail1234.ts.net"
```

`psy_net.check_host_allowed_with_origins` accepts `Host: worker-01.tail1234.ts.net` only when explicitly listed in `--allowed-origins`, preserving DNS-rebinding defense against unlisted hosts. `psy_domain.is_tailscale_host` (`caps: []`, backed by pinned [`adonm/blood-inet`](https://github.com/adonm/blood-inet)) recognizes `100.64.0.0/10`, `fd7a:115c:a1e0::/48`, and `*.ts.net` MagicDNS subdomains while rejecting bare `ts.net`, control bytes, and userinfo.

> Note: Outbound `https://` / `wss://` client calls from Blood's `std.sys.Net` remain tracked under [Synorgy#8](https://github.com/Zero-State-LLC/Synorgy/issues/8). For outbound HTTPS calls from an orchestrator today, use Python `Psycursis` or terminate TLS locally with `tailscale serve`.

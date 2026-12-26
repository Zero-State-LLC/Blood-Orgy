# Benchmarks — Psycursis Blood Edition (v9.2.1)

All `v9.2.1` numbers below were measured on Linux x86-64 (`AMD RYZEN AI MAX+ 395`, `16C/32T`, `35 GiB` RAM, WSL2; Anomaly Blood `0.0.22`, `--opt 3`).

## `blood bench` (`-O3`, Native Kernel Suite)

| Benchmark | `v9.2.0` Median | **`v9.2.1` Median** | `v9.2.1` p95 | Peak RSS | Change |
|---|---:|---:|---:|---:|---|
| `bench_psy_boids_64c` | `3.99 µs` | **`3.88 µs`** (`3,884 ns`) | `4.08 µs` | `1.8 MiB` | `-2.8%` |
| `bench_psy_min_jerk_32` | — | **`0.277 µs`** (`277 ns`) | `0.309 µs` | `1.8 MiB` | — |
| `bench_psy_sweep_line_500` | `83.74 µs` | **`50.43 µs`** (`50,426 ns`) | `61.49 µs` | `1.8 MiB` | **`1.66× faster`** *(flat `SweepRect`)* |
| `bench_psy_frame_diff_320x180` | `117.7 µs` | **`123.8 µs`** (`123,795 ns`) | `138.4 µs` | `2.5 MiB` | — |
| `bench_psy_ssim_dhash_320x180` | `224.0 µs` | **`198.0 µs`** (`197,955 ns`) | `230.6 µs` | `2.0 MiB` | **`-11.6%`** |
| `bench_psy_png_roundtrip` (64×64 RGB) | — | **`72.76 µs`** (`72,759 ns`) | `91.97 µs` | `2.5 MiB` | — |

## `v9.2.0` → `v9.2.1` Before/After (Blood Runtime)

| Metric | `v9.2.0` | **`v9.2.1`** | Change |
|---|---:|---:|---|
| MCP stdio throughput (500 calls) | `7,653 ops/s` | **`9,986 ops/s`** | **`+30.5%`** |
| `mission_control_status` (MCP) | `0.240 ms` | **`0.085 ms`** | **`2.82× faster`** *(cached playbooks/coherence)* |
| `GET /health` (per-req) | `4,923 req/s` (`0.192 ms`) | `4,906 req/s` (**`0.137 ms`**) | **`-28.6%` median latency** |
| `GET /watch` (121.8 KB, per-req) | `4,128 req/s` (`0.224 ms`) | **`4,941 req/s` (`0.149 ms`)** | **`+19.7%` req/s, `-33.5%` latency** |
| `GET /stream?unchanged=204` | `4,429 req/s` (`0.210 ms`) | **`4,463 req/s` (`0.169 ms`)** | **`-19.5%` latency** |
| `POST /mcp` (per-req) | `2,901 req/s` (`0.338 ms`) | **`3,529 req/s` (`0.208 ms`)** | **`+21.7%` req/s, `-38.5%` latency** |
| `POST /mcp` (HTTP/1.1 keep-alive, 300 reqs) | *n/a (closed per req)* | **`3,813 req/s`** (`0.158 ms` min, `0.238 ms` med) | **`+31.4%` vs `v9.2.0`** (`std.sys.Poll`) |
| HTTP RSS after load | `4,608 KB` | **`4,352 KB`** | **`-5.6%`** |

## Head-to-Head `v9.2.1` vs `Psycursis` (Python+Rust)

| Metric | `Psycursis-blood` v9.2.1 | `Psycursis` v9.2.1 (Python+Rust) |
|---|---:|---:|
| Cold `--version` / RSS | **`2.2 ms`** (`2.8 MB`) | `119.3 ms` (`24.1 MB`) |
| Cold `--doctor` | **`27.8 ms`** (`4.1 MB`) | `190.9 ms` (`34.9 MB`) |
| `boids_64c` | **`3.88 µs`** *(native)* | `44.9 µs` *(ctypes FFI)* |
| `min_jerk_32` | **`0.277 µs`** *(native)* | `20.7 µs` *(ctypes FFI)* |
| `sweep_line_500` | **`50.43 µs`** *(native)* | `193.1 µs` *(ctypes FFI)* |
| `ssim_dhash_320x180` | **`198.0 µs`** *(native)* | `204.6 µs` *(ctypes FFI)* |
| MCP stdio (500 calls) | **`9,986 ops/s`** (`0` errors) | `1,400 ops/s` (`0` errors) |
| `GET /watch` (122–127 KB) | **`4,941 req/s`** (`0.149 ms`) | `2,878 req/s` (`0.323 ms`) |
| `POST /mcp` (per-req / keep-alive) | **`3,529` / `3,813 req/s`** | `2,570 req/s` |

## Prebuilt `v9.2.1` Release Binaries (GitHub Releases, 0 Runtime Deps)

| Target | Asset | Size |
|---|---|---:|
| Linux x86-64 | `psycursis-blood-linux-x86_64` | `3,306,168 B` (`3.31 MB`) |
| Linux ARM64 | `psycursis-blood-linux-arm64` | `2,907,776 B` (`2.91 MB`) |
| macOS ARM64 | `psycursis-blood-macos-arm64` | `3,086,952 B` (`3.09 MB`) |
| Windows x86-64 | `psycursis-blood-windows-x86_64.exe` | `3,556,352 B` (`3.56 MB`) |
| Checksums | `SHA256SUMS.txt` | `384 B` |

## End-to-End Gate Timings

| Gate | Duration | Scope |
|---|---:|---|
| `G6-mcp-75-parity` | **0.7 s** | Build + stdio profiles (15/35/47/75) + execution + HTTP/Bearer/Mcp-Session-Id |
| `G7-live-chromium-e2e` | **3.4 s** | Build + Playwright Chromium 159 launch + 13 live CDP tool calls (`expect` verified) |
| `G8-cli-daemon-harness` | **0.7 s** | Build + `--version`, `--doctor`, capabilities, 9 configs, `bench`, `overlay-probe`, `do serve/status/stop` |

## 2027 `--guest-agent` & `--tool-profile cua` Live E2E (Blood `0.0.23`, `--release`)

Measured against compiled `/tmp/psycursis-blood-cua --backend mock --tool-profile cua --guest-agent --host 127.0.0.1 --port <ephemeral> --auth-token <token>`:

| Metric / Check | Measured Result |
|---|---|
| Cold HTTP ready (`GET /health`) | **`5.53 ms`** |
| `GET /guest/delta` latency (50 reqs) | **`0.259 ms` median** (`0.406 ms` p95) |
| `GET /guest/delta` unauthenticated | **`401 Unauthorized`** |
| `POST /guest/act` (`click`, authorized) | **`200 OK`** |
| `POST /guest/act` (`shell`, `untrusted_web`) | **`403 Forbidden`** *(Taint Firewall blocked)* |
| `POST /guest/act` (invalid payload) | **`400 Bad Request`** |
| `POST /mcp` `tools/list` (`--tool-profile cua`) | **`12` tools** *(exact Python parity)* |
| `POST /mcp` `tools/call` `qa_chaos_swarm` | **`isError: true`** *(profile enforced)* |

*Note: Docker daemon is not running on this host (`dial unix /var/run/docker.sock: no such file or directory`), so live container-backed seat E2E remains deferred to a Docker-enabled runner.*

*Note: Replacing the initial 1 ms nonblocking sleep poll with OS-native `std.sys.Poll` (`epoll`/`kqueue`/`WSAPoll`) eliminated idle polling delay on both persistent keep-alive and single-request HTTP/1.1 clients.*

---

## Unreleased (ADR-0007 / Spec 07) — Sovereign Visual Reflex Benchmarks

### Native Blood (`0.0.23`, `-O3`) — `/tmp/psycursis-release reflex-bench`

- **Release binary size:** **`3,998,704 bytes`** (`3.813 MiB`, budget `< 5,242,880 bytes` / `5 MiB`, headroom **`1,244,176 bytes`**)

| Metric | Measured |
|---|---:|
| `dhash_grid_320x180_us` | **`12 µs`** |
| `loop_ring_check_us` | **`1 µs`** |
| `optical_noise_mask_us` | **`190 µs`** |
| `roi_verify_stage1_us` | **`75 µs`** |
| `adaptive_path_60hz` (`9` samples) | **`1 µs`** |
| `adaptive_path_120hz` (`16` samples) | **`0 µs`** |
| `adaptive_path_144hz` (`19` samples) | **`0 µs`** |
| `starlark_warm_s0_us` | **`46 µs`** (`0.046 ms`) |
| `wasm_add_loop_us` | **`8 µs`** |
| `receipt_sha256_overhead_us` | **`0 µs`** |
| `multi_cursor_dag_1_4_16_64_us` | **`[12, 2, 7, 16] µs`** |

### Companion Python + Rust (`abi=800`) — `examples/reflex_benchmark.py --markdown`

Host: `Linux x86_64`, Python `3.14.4`, `rust_cdylib` (`abi=800`, available=`True`).

| Metric | Measured | Notes |
|---|---:|---|
| Concrete grounding (`n=64`, synthetic `1920×1080`) | **100.0%** hit / **1.919 px** med | `{'S1': 64, 'S1_zoom': 0, 'S2': 0}` |
| Goal-relative grounding (`n=64`, synthetic `1920×1080`) | **100.0%** hit / **5.911 px** med | `24` zoom-refined, `{'S1': 32, 'S1_zoom': 24, 'S2': 8}` |
| Absent-target FPR (`W=256`, `alpha=0.05`, `cold_prior=0.15`) | **0.00%** cold (`n=200`) / **0.00%** cal (`n=500`) | `q_alpha=0.1072`, `q_zoom=0.2359` |
| Cold `S1` burst + distill (`n=2`) | **0.8204 ms** median | — |
| Warm `S0` (`StarlarkVm`, `n=50`, governed) | **0.1902 ms** med / **0.4304 ms** p95 | `0` model calls, `$0.00`, `<5 ms`: `True`, drift fallback: `True` |
| Multi-cursor DAG + Relay (`1` cursor `[1, 1]`) | **3.327 ms** med (`300.6 cursors/s`) | `s1_calls=3`, `relayed=1` |
| Multi-cursor DAG + Relay (`4` cursors `[1, 4]`) | **6.547 ms** med (`610.9 cursors/s`) | `s1_calls=3`, `relayed=4` |
| Multi-cursor DAG + Relay (`16` cursors `[1, 16]`) | **25.694 ms** med (`622.7 cursors/s`) | `s1_calls=3`, `relayed=16` |
| Multi-cursor DAG + Relay (`64` cursors `[1, 64]`) | **129.941 ms** med (`492.5 cursors/s`) | `s1_calls=3`, `relayed=64` |
| `AdaptivePathEvent` `60 Hz` (`106` samples) | Rust **68.75 µs** (`1,541,829.4 ev/s`) | vs Python `207.04 µs` (`511,968.5 ev/s`, **3.01×**), `0.0 px` delta |
| `AdaptivePathEvent` `120 Hz` (`209` samples) | Rust **145.55 µs** (`1,435,932.7 ev/s`) | vs Python `498.09 µs` (`419,605.0 ev/s`, **3.42×**), `0.0 px` delta |
| `AdaptivePathEvent` `144 Hz` (`249` samples) | Rust **164.59 µs** (`1,512,840.9 ev/s`) | vs Python `590.39 µs` (`421,756.2 ev/s`, **3.59×**), `0.0 px` delta |
| `.psyproof.json` (`200` clicks) | `--mode fast` **4.745 ms** vs `--mode governed` **18.332 ms** | Overhead **13.586 ms** (`67.93 µs/action`), `175,015 B`, `chain_ok=True`, `rust_cdylib` |

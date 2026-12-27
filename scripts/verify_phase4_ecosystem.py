#!/usr/bin/env python3
"""End-to-end Phase 4 GA (v10.0.0) ecosystem verification:
1. --version prints `blood-orgy 10.0.0`.
2. --doctor JSON includes ecosystem.phase4 (yamux, raft, all 9 adapters,
   blood_rtc.experimental_unaudited == True) and consistent offline *_BIN override.
3. Live MCP stdio mesh_dispatch (`raft_elect`, `yamux_loopback`) and trace_control
   (`scan_secrets` positive + negative with redaction, `export_reel_html` confined).
4. `do scan-secrets` (built-in pure dirty + clean, mock bloodleaks, missing --bin).
5. `do sandbox-exec` (mock bashkit, missing --bin).
6. `do reel` (storyboard HTML fallback, mock bloodmotion, missing --bin).
"""
from __future__ import annotations

import argparse
import json
import os
import stat
import subprocess
import tempfile
from pathlib import Path

MOCK_EXEC = """#!/usr/bin/env python3
import json, sys
print(json.dumps({"mock_argv": sys.argv[1:]}))
"""


def rpc_stdio(bin_path: str, calls: list[dict], env: dict[str, str]) -> dict[int, dict]:
    proc = subprocess.Popen(
        [bin_path, "--backend", "mock", "--tool-profile", "full"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    )
    payload = "\n".join(json.dumps(c) for c in calls) + "\n"
    out, err = proc.communicate(input=payload, timeout=30)
    assert proc.returncode == 0, f"stdio exited {proc.returncode}: stderr={err!r}"
    by_id: dict[int, dict] = {}
    for line in out.splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        if "id" in obj and obj["id"] is not None:
            by_id[int(obj["id"])] = obj
    return by_id


def tool_json(resp: dict) -> dict:
    assert "result" in resp, f"missing result: {resp}"
    return json.loads(resp["result"]["content"][0]["text"])


def make_exec(path: Path, body: str = MOCK_EXEC) -> Path:
    path.write_text(body, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR)
    return path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", required=True)
    args = ap.parse_args()
    b = args.bin

    with tempfile.TemporaryDirectory(prefix="bo-phase4-e2e-") as tmp_str:
        tmp_dir = Path(tmp_str)
        base_env = {**os.environ, "BLOOD_ORGY_HOME": str(tmp_dir)}

        # 1. --version
        ver_proc = subprocess.run([b, "--version"], capture_output=True, text=True, env=base_env, timeout=15)
        assert ver_proc.returncode == 0 and ver_proc.stdout.strip() == "blood-orgy 10.0.0", ver_proc.stdout

        # 2. --doctor ecosystem.phase4 + consistent offline BLOODLEAKS_BIN override
        off_env = {**base_env, "BLOODLEAKS_BIN": str(tmp_dir / "nonexistent-bloodleaks")}
        doc_proc = subprocess.run([b, "--doctor"], capture_output=True, text=True, env=off_env, timeout=20)
        assert doc_proc.returncode == 0, doc_proc.stderr
        doc = json.loads(doc_proc.stdout)
        eco = doc.get("ecosystem", {})
        p4 = eco.get("phase4", {})
        for k in (
            "yamux",
            "raft",
            "bloodmotion",
            "bloodshot",
            "batatui",
            "blood_rtc",
            "blood_transfusion",
            "blood_infer",
            "llama_blood",
            "bloodleaks",
            "bashkit",
        ):
            assert k in p4, f"missing ecosystem.phase4.{k}: {p4}"
        assert p4["blood_rtc"].get("experimental_unaudited") is True, p4["blood_rtc"]
        assert p4["bloodleaks"] is None and eco.get("optional_adapters", {}).get("bloodleaks") is None, eco

        # 3. Live MCP stdio mesh_dispatch & trace_control Phase 4 actions
        calls = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25"}},
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/call",
                "params": {"name": "mesh_dispatch", "arguments": {"action": "raft_elect", "cluster_size": 3, "lease_cmd": "lease:c1:ga"}},
            },
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "mesh_dispatch", "arguments": {"action": "yamux_loopback", "payloads": ["alpha", "beta"]}},
            },
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "trace_control", "arguments": {"action": "scan_secrets", "text": "k=AKIAIOSFODNN7EXAMPLE"}},
            },
            {
                "jsonrpc": "2.0",
                "id": 5,
                "method": "tools/call",
                "params": {"name": "trace_control", "arguments": {"action": "scan_secrets", "text": "clean payload"}},
            },
            {
                "jsonrpc": "2.0",
                "id": 6,
                "method": "tools/call",
                "params": {"name": "trace_control", "arguments": {"action": "export_reel_html", "title": "GA Proof", "path": "ga_reel.html"}},
            },
        ]
        resps = rpc_stdio(b, calls, base_env)
        raft_r = tool_json(resps[2])
        assert raft_r.get("ok") is True and raft_r.get("committed_payload") == "lease:c1:ga" and raft_r.get("leader_id", 0) >= 1, raft_r
        yamux_r = tool_json(resps[3])
        assert yamux_r.get("ok") is True and yamux_r.get("stream_count") == 2 and yamux_r.get("received_payloads") == ["alpha", "beta"], yamux_r
        dirty_r = tool_json(resps[4])
        assert dirty_r.get("clean") is False and dirty_r.get("finding_count", 0) >= 1, dirty_r
        assert "AKIAIOSFODNN7EXAMPLE" not in json.dumps(dirty_r)
        clean_r = tool_json(resps[5])
        assert clean_r.get("clean") is True and clean_r.get("finding_count") == 0, clean_r
        reel_r = tool_json(resps[6])
        assert reel_r.get("ok") is True and reel_r.get("bytes", 0) > 0, reel_r
        reel_file = Path(reel_r["path"])
        assert reel_file.is_file() and "GA Proof" in reel_file.read_text(encoding="utf-8")

        # 4. do scan-secrets (pure dirty + clean, mock bloodleaks, missing --bin)
        dirty_file = tmp_dir / "dirty.txt"
        dirty_file.write_text("token=ghp_1234567890abcdefghij123456\n", encoding="utf-8")
        clean_file = tmp_dir / "clean.txt"
        clean_file.write_text("status=ok\n", encoding="utf-8")

        no_bl_env = {**base_env, "BLOODLEAKS_BIN": str(tmp_dir / "absent-bl")}
        sd = subprocess.run([b, "do", "scan-secrets", "--path", str(dirty_file)], capture_output=True, text=True, env=no_bl_env, timeout=15)
        assert sd.returncode == 1 and "ghp_1234567890" not in sd.stdout, sd.stdout
        sc = subprocess.run([b, "do", "scan-secrets", "--path", str(clean_file)], capture_output=True, text=True, env=no_bl_env, timeout=15)
        assert sc.returncode == 0 and json.loads(sc.stdout).get("clean") is True, sc.stdout

        mock_bl = make_exec(tmp_dir / "mock-bloodleaks")
        sm = subprocess.run([b, "do", "scan-secrets", "--path", str(clean_file), "--bin", str(mock_bl)], capture_output=True, text=True, env=base_env, timeout=15)
        assert sm.returncode == 0 and json.loads(sm.stdout).get("engine") == "bloodleaks", sm.stdout
        smiss = subprocess.run([b, "do", "scan-secrets", "--path", str(clean_file), "--bin", str(tmp_dir / "no-bl")], capture_output=True, text=True, env=base_env, timeout=15)
        assert smiss.returncode != 0

        # 5. do sandbox-exec (mock bashkit, missing --bin)
        mock_bk = make_exec(tmp_dir / "mock-bashkit")
        bx = subprocess.run([b, "do", "sandbox-exec", "--cmd", "echo safe", "--bin", str(mock_bk)], capture_output=True, text=True, env=base_env, timeout=15)
        assert bx.returncode == 0 and json.loads(bx.stdout).get("engine") == "bashkit", bx.stdout
        bx_miss = subprocess.run([b, "do", "sandbox-exec", "--cmd", "echo safe", "--bin", str(tmp_dir / "no-bk")], capture_output=True, text=True, env=base_env, timeout=15)
        assert bx_miss.returncode != 0

        # 6. do reel (storyboard fallback, mock bloodmotion, missing --bin)
        reel_out = tmp_dir / "demo.mp4"
        no_bm_env = {**base_env, "BLOODMOTION_BIN": str(tmp_dir / "absent-bm")}
        rl_fb = subprocess.run([b, "do", "reel", "--engine", "bloodmotion", "--title", "Demo", "--out", str(reel_out)], capture_output=True, text=True, env=no_bm_env, timeout=15)
        assert rl_fb.returncode == 0 and json.loads(rl_fb.stdout).get("adapter_available") is False, rl_fb.stdout
        assert (tmp_dir / "demo.mp4.html").is_file()
        mock_bm = make_exec(tmp_dir / "mock-bloodmotion")
        rl_ok = subprocess.run([b, "do", "reel", "--engine", "bloodmotion", "--title", "Demo", "--out", str(reel_out), "--bin", str(mock_bm)], capture_output=True, text=True, env=base_env, timeout=15)
        assert rl_ok.returncode == 0 and json.loads(rl_ok.stdout).get("engine") == "bloodmotion", rl_ok.stdout
        rl_miss = subprocess.run([b, "do", "reel", "--engine", "bloodmotion", "--out", str(reel_out), "--bin", str(tmp_dir / "no-bm")], capture_output=True, text=True, env=base_env, timeout=15)
        assert rl_miss.returncode != 0

        print("ok: Phase 4 GA E2E passed (version 10.0.0, doctor ecosystem.phase4 + offline override, raft_elect, yamux_loopback, scan_secrets, export_reel_html, sandbox-exec, do reel)")


if __name__ == "__main__":
    main()

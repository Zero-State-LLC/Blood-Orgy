#!/usr/bin/env python3
"""End-to-end Phase 3 ecosystem verification:
1. --doctor JSON includes ecosystem.phase3 with all 6 agent_providers and acp_schema_rev == "507bb6e".
2. --print-config blood-mcp emits valid JSON referencing "blood-mcp".
3. Live MCP stdio fleet_manage durable actor lifecycle:
   actor_checkpoint -> actor_list -> actor_approve -> actor_resume
   persisted atomically to <state_dir>/actors.json.
4. `do blood-check` succeeds against a temporary mock stdio JSON-RPC 2.0 server
   AND degrades cleanly with non-zero exit + clear error when --bin is missing.
5. All 4 concept-art PNG plates exist, start with PNG magic, are exact 1920x1080,
   and are referenced in docs/design/VISUAL_BIBLE.md.
"""
from __future__ import annotations

import argparse
import json
import os
import stat
import struct
import subprocess
import tempfile
from pathlib import Path

EXPECTED_PROVIDERS = ["agy", "opencode", "grok", "copilot", "claude", "codex"]
EXPECTED_PLATES = [
    "01-swarmsight-daylight-viewport.png",
    "02-swarmsight-obsidian-night.png",
    "03-cursor-physics-and-yield-field.png",
    "04-capability-architecture-diagram.png",
]
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

MOCK_BLOOD_MCP = """#!/usr/bin/env python3
import json, sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    req = json.loads(line)
    rid = req.get("id")
    method = req.get("method")
    if method == "initialize":
        resp = {
            "jsonrpc": "2.0",
            "id": rid,
            "result": {
                "protocolVersion": "2025-11-25",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "mock-blood-mcp", "version": "0.3.0"},
            },
        }
    elif method == "tools/call":
        params = req.get("params", {})
        resp = {
            "jsonrpc": "2.0",
            "id": rid,
            "result": {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps({"ok": True, "tool": params.get("name"), "arguments": params.get("arguments", {})}),
                    }
                ]
            },
        }
    else:
        resp = {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": "method not found"}}
    sys.stdout.write(json.dumps(resp) + "\\n")
    sys.stdout.flush()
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


def png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    assert data[:8] == PNG_MAGIC, f"{path} does not start with PNG magic"
    ihdr_len, ihdr_type = struct.unpack(">I4s", data[8:16])
    assert ihdr_type == b"IHDR" and ihdr_len == 13, f"{path} has invalid IHDR header"
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", required=True)
    args = ap.parse_args()
    b = args.bin
    repo_root = Path(__file__).resolve().parent.parent

    with tempfile.TemporaryDirectory(prefix="bo-phase3-e2e-") as tmp_str:
        tmp_dir = Path(tmp_str)
        base_env = {**os.environ, "BLOOD_ORGY_HOME": str(tmp_dir)}

        # 1. --doctor ecosystem.phase3
        doc_proc = subprocess.run([b, "--doctor"], capture_output=True, text=True, env=base_env, timeout=20)
        assert doc_proc.returncode == 0, f"--doctor failed: {doc_proc.stderr}"
        doc = json.loads(doc_proc.stdout)
        p3 = doc.get("ecosystem", {}).get("phase3", {})
        for k in ("argos", "blood_computer_use", "blade", "dracula", "blood_mcp", "agent_providers", "acp_schema_rev"):
            assert k in p3, f"missing ecosystem.phase3.{k}: {p3}"
        assert p3["agent_providers"] == EXPECTED_PROVIDERS, f"unexpected agent_providers: {p3['agent_providers']}"
        assert p3["acp_schema_rev"] == "507bb6e", f"unexpected acp_schema_rev: {p3['acp_schema_rev']}"

        # 2. --print-config blood-mcp
        cfg_proc = subprocess.run([b, "--print-config", "blood-mcp"], capture_output=True, text=True, env=base_env, timeout=15)
        assert cfg_proc.returncode == 0, f"--print-config blood-mcp failed: {cfg_proc.stderr}"
        cfg = json.loads(cfg_proc.stdout)
        assert "blood-mcp" in cfg_proc.stdout and isinstance(cfg, dict), f"invalid blood-mcp config: {cfg_proc.stdout}"

        # 3. Durable actor lifecycle via MCP stdio fleet_manage -> persisted actors.json
        calls = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25"}},
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/call",
                "params": {
                    "name": "fleet_manage",
                    "arguments": {
                        "action": "actor_checkpoint",
                        "actor_id": "act-e2e-1",
                        "room_id": "billing-audit",
                        "step_index": 3,
                        "state_json": "{\"step\":3}",
                        "pending_tool": "cursor_click",
                        "lease_ids": ["tax-id"],
                    },
                },
            },
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "fleet_manage", "arguments": {"action": "actor_list"}}},
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {
                    "name": "fleet_manage",
                    "arguments": {"action": "actor_approve", "actor_id": "act-e2e-1", "decision": "approve", "reviewer": "operator"},
                },
            },
            {
                "jsonrpc": "2.0",
                "id": 5,
                "method": "tools/call",
                "params": {"name": "fleet_manage", "arguments": {"action": "actor_resume", "actor_id": "act-e2e-1"}},
            },
        ]
        resps = rpc_stdio(b, calls, base_env)
        ckpt = tool_json(resps[2])
        assert ckpt.get("ok") is True and ckpt.get("status") == "paused_for_approval", ckpt
        listed = tool_json(resps[3])
        assert listed.get("ok") is True and listed.get("count", 0) >= 1, listed
        approved = tool_json(resps[4])
        assert approved.get("ok") is True and approved.get("status") == "approved", approved
        resumed = tool_json(resps[5])
        assert resumed.get("ok") is True and resumed.get("status") == "active" and resumed.get("resume_count") == 1, resumed

        actors_file = tmp_dir / "actors.json"
        assert actors_file.is_file(), f"expected persisted {actors_file}"
        persisted = json.loads(actors_file.read_text(encoding="utf-8"))
        assert any(a.get("actor_id") == "act-e2e-1" and a.get("resume_count") == 1 for a in persisted.get("actors", [])), persisted

        # 4. `do blood-check` with mock stdio server + missing binary degradation
        mock_bin = tmp_dir / "mock-blood-mcp"
        mock_bin.write_text(MOCK_BLOOD_MCP, encoding="utf-8")
        mock_bin.chmod(mock_bin.stat().st_mode | stat.S_IXUSR)

        ok_proc = subprocess.run(
            [b, "do", "blood-check", "--tool", "check", "--root", str(repo_root), "--bin", str(mock_bin)],
            capture_output=True,
            text=True,
            env=base_env,
            timeout=20,
        )
        assert ok_proc.returncode == 0, f"do blood-check mock failed: rc={ok_proc.returncode} err={ok_proc.stderr} out={ok_proc.stdout}"
        ok_rpc = json.loads(ok_proc.stdout.strip())
        ok_inner = tool_json(ok_rpc)
        assert ok_inner.get("ok") is True and ok_inner.get("tool") == "check", ok_inner

        miss_proc = subprocess.run(
            [b, "do", "blood-check", "--tool", "check", "--bin", str(tmp_dir / "missing-blood-mcp")],
            capture_output=True,
            text=True,
            env=base_env,
            timeout=15,
        )
        assert miss_proc.returncode != 0, f"expected non-zero exit for missing --bin, got 0: {miss_proc.stdout}"
        combined_err = (miss_proc.stderr + miss_proc.stdout).lower()
        assert "not found" in combined_err or "blood-mcp" in combined_err, f"unclear missing-bin error: {combined_err!r}"

        # 5. Concept-art plates + VISUAL_BIBLE.md references
        bible_path = repo_root / "docs" / "design" / "VISUAL_BIBLE.md"
        assert bible_path.is_file(), f"missing {bible_path}"
        bible_text = bible_path.read_text(encoding="utf-8")
        art_dir = repo_root / "docs" / "design" / "concept-art"
        for name in EXPECTED_PLATES:
            p = art_dir / name
            assert p.is_file(), f"missing concept-art plate: {p}"
            w, h = png_dimensions(p)
            assert (w, h) == (1920, 1080), f"{name} expected 1920x1080, got {w}x{h}"
            assert name in bible_text, f"{name} not referenced in VISUAL_BIBLE.md"

        print("ok: Phase 3 E2E passed (doctor ecosystem.phase3, print-config blood-mcp, durable actor lifecycle, do blood-check mock+missing, 4x 1920x1080 concept-art plates)")


if __name__ == "__main__":
    main()

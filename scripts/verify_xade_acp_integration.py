#!/usr/bin/env python3
"""Live E2E verification for Xade Code harness configs, Markdown memory bridge, ACP client, and xade-check."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import stat
import subprocess
import tempfile
from pathlib import Path

MOCK_ACP_SCRIPT = """#!/usr/bin/env python3
import json, sys

log_path = sys.argv[0] + ".log"
def rec(obj):
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj) + "\\n")

rec({"event": "start", "argv": sys.argv[1:]})

for raw in sys.stdin:
    line = raw.strip()
    if not line:
        continue
    msg = json.loads(line)
    rec({"event": "in", "msg": msg})
    method = msg.get("method", "")
    mid = msg.get("id")
    if method == "initialize":
        resp = {"jsonrpc": "2.0", "id": mid, "result": {"protocolVersion": 1, "agentCapabilities": {}}}
        sys.stdout.write(json.dumps(resp) + "\\n")
        sys.stdout.flush()
    elif method == "session/new":
        resp = {"jsonrpc": "2.0", "id": mid, "result": {"sessionId": "acp-sess-42"}}
        sys.stdout.write(json.dumps(resp) + "\\n")
        sys.stdout.flush()
    elif method == "session/prompt":
        # 1. Stream an update
        sys.stdout.write(json.dumps({
            "jsonrpc": "2.0",
            "method": "session/update",
            "params": {"update": {"sessionUpdate": "agent_message_chunk", "content": {"type": "text", "text": "Plan ready. "}}},
        }) + "\\n")
        sys.stdout.flush()
        # 2. Request safe permission (should be allowed with --auto-approve)
        sys.stdout.write(json.dumps({
            "jsonrpc": "2.0",
            "id": 9001,
            "method": "session/request_permission",
            "params": {"toolCall": {"kind": "read", "title": "Read README.md"}},
        }) + "\\n")
        sys.stdout.flush()
        p1 = json.loads(sys.stdin.readline())
        rec({"event": "perm1_reply", "msg": p1})
        # 3. Request destructive permission (MUST be denied even with --auto-approve)
        sys.stdout.write(json.dumps({
            "jsonrpc": "2.0",
            "id": 9002,
            "method": "session/request_permission",
            "params": {"toolCall": {"kind": "execute", "title": "rm -rf /tmp/prod"}},
        }) + "\\n")
        sys.stdout.flush()
        p2 = json.loads(sys.stdin.readline())
        rec({"event": "perm2_reply", "msg": p2})
        # 4. Stream final chunk and finish
        sys.stdout.write(json.dumps({
            "jsonrpc": "2.0",
            "method": "session/update",
            "params": {"update": {"sessionUpdate": "agent_message_chunk", "content": {"type": "text", "text": "Done."}}},
        }) + "\\n")
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "result": {"stopReason": "end_turn"}}) + "\\n")
        sys.stdout.flush()
"""

MOCK_XADE_CHECK_SCRIPT = """#!/usr/bin/env python3
import json, sys

for raw in sys.stdin:
    line = raw.strip()
    if not line:
        continue
    msg = json.loads(line)
    method = msg.get("method", "")
    mid = msg.get("id")
    if method == "initialize":
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "result": {"protocolVersion": "2025-11-25", "serverInfo": {"name": "xade_tools"}}}) + "\\n")
        sys.stdout.flush()
    elif method == "tools/call":
        paths = msg.get("params", {}).get("arguments", {}).get("paths", [])
        sys.stdout.write(json.dumps({
            "jsonrpc": "2.0",
            "id": mid,
            "result": {"content": [{"type": "text", "text": json.dumps({"ok": True, "checked": paths, "argv": sys.argv[1:]})}]},
        }) + "\\n")
        sys.stdout.flush()
        break
"""


def run(cmd: list[str], env: dict | None = None, input_text: str | None = None, timeout: int = 20) -> subprocess.CompletedProcess:
    res = subprocess.run(cmd, input=input_text, capture_output=True, text=True, env=env, timeout=timeout)
    assert res.returncode == 0, f"cmd failed ({res.returncode}): {cmd}\nstdout={res.stdout}\nstderr={res.stderr}"
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", required=True)
    args = ap.parse_args()
    b = args.bin

    tmp_dir = tempfile.mkdtemp(prefix="psy-xade-e2e-")
    try:
        # 1. Harness configs + doctor
        acp_cfg = json.loads(run([b, "--print-config", "acp"]).stdout)
        assert isinstance(acp_cfg, list) and acp_cfg[0]["name"] == "psycursis", acp_cfg
        xade_cfg = json.loads(run([b, "--print-config", "xade"]).stdout)
        assert "acp_mcp_servers" in xade_cfg and "shared_daemon_command" in xade_cfg, xade_cfg
        team_md = run([b, "--print-config", "xade-team"]).stdout
        assert "cursor_lease" in team_md and "pin:x,y" in team_md, team_md
        doc = json.loads(run([b, "--doctor"]).stdout)
        assert "xade_and_acp" in doc and "acp_providers" in doc["xade_and_acp"], doc

        # 2. Markdown memory bridge via --xade-memory
        mem_file = Path(tmp_dir) / "memory.md"
        mem_file.write_text("# Team Memory\n\n## Deploy\n- **smoke-port**: Use port 19228 locally\n", encoding="utf-8")
        rpc_in = (
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25"}}) + "\n"
            + json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "list"}}}) + "\n"
        )
        mem_res = run([b, "--backend", "mock", "--xade-memory", str(mem_file)], env={**os.environ, "PSYCURSIS_HOME": tmp_dir}, input_text=rpc_in)
        assert "xade:deploy" in mem_res.stdout and "smoke-port" in mem_res.stdout, mem_res.stdout

        # 3. Live ACP `do team` round-trip with destructive permission block
        mock_acp = Path(tmp_dir) / "mock-acp"
        mock_acp_log = Path(str(mock_acp) + ".log")
        mock_acp.write_text(MOCK_ACP_SCRIPT, encoding="utf-8")
        mock_acp.chmod(mock_acp.stat().st_mode | stat.S_IXUSR)
        team_out = json.loads(run([
            b, "do", "team",
            "--provider", "opencode",
            "--provider-bin", str(mock_acp),
            "--cwd", tmp_dir,
            "--auto-approve",
            "--prompt", "Inspect README and report",
        ], env={**os.environ, "PSYCURSIS_HOME": tmp_dir}).stdout)
        assert team_out["ok"] is True and team_out["session_id"] == "acp-sess-42", team_out
        assert team_out["permissions_allowed"] == 1 and team_out["permissions_denied"] == 1, team_out
        assert "Plan ready." in team_out["text"] and "Done." in team_out["text"], team_out
        acp_events = [json.loads(ln) for ln in mock_acp_log.read_text(encoding="utf-8").splitlines() if ln.strip()]
        sess_new = next(e["msg"] for e in acp_events if e.get("event") == "in" and e["msg"].get("method") == "session/new")
        assert sess_new["params"]["mcpServers"][0]["name"] == "psycursis", sess_new
        p1 = next(e["msg"] for e in acp_events if e.get("event") == "perm1_reply")
        p2 = next(e["msg"] for e in acp_events if e.get("event") == "perm2_reply")
        assert p1["result"]["outcome"]["outcome"] == "selected", p1
        assert p2["result"]["outcome"]["outcome"] == "cancelled", p2

        # 4. Optional `do xade-check` via `xade --mcp-tools`
        mock_xade = Path(tmp_dir) / "mock-xade"
        mock_xade.write_text(MOCK_XADE_CHECK_SCRIPT, encoding="utf-8")
        mock_xade.chmod(mock_xade.stat().st_mode | stat.S_IXUSR)
        check_out = json.loads(run([
            b, "do", "xade-check",
            "--root", tmp_dir,
            "--xade-bin", str(mock_xade),
            "README.md",
        ], env={**os.environ, "PSYCURSIS_HOME": tmp_dir}).stdout)
        assert "README.md" in check_out["result"]["content"][0]["text"], check_out
        assert "--mcp-tools" in check_out["result"]["content"][0]["text"], check_out

        print("ok: Xade/ACP integration E2E passed (3 configs + doctor, --xade-memory import, live ACP do team w/ SecurityPolicy block, do xade-check)")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Live E2E verification for Blood Browser (CDP auto-launch) and Bloodwright (NDJSON pipe driver)."""
from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import shutil
import stat
import subprocess
import tempfile
import threading
import time
import urllib.request
from pathlib import Path

FIXTURE_HTML = """<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Psycursis Blood Browser E2E</title></head>
<body>
  <h1>Psycursis Blood Browser E2E</h1>
  <form id="f1" onsubmit="event.preventDefault();document.getElementById('status').textContent='Saved '+document.getElementById('name').value;">
    <input id="name" name="name" placeholder="Name" aria-label="Name">
    <input id="role" name="role" placeholder="Role" aria-label="Role">
    <button id="submitBtn" type="button" onclick="document.getElementById('status').textContent='Saved '+document.getElementById('name').value">Save</button>
  </form>
  <p id="status">Idle</p>
</body>
</html>
"""

MOCK_BLOODWRIGHT_SCRIPT = """#!/usr/bin/env python3
import json, sys

sub = sys.argv[2] if len(sys.argv) > 2 else "chromium"
rev = 0
url = "about:blank"
log_path = sys.argv[0] + ".log"

def record(obj):
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj) + "\\n")

record({"event": "start", "argv": sys.argv[1:]})

for raw in sys.stdin:
    line = raw.strip()
    if not line:
        continue
    req = json.loads(line)
    record({"event": "req", "req": req})
    if req.get("close"):
        sys.stdout.write(json.dumps({"ok": True}) + "\\n")
        sys.stdout.flush()
        break
    rid = req.get("id", "")
    acts = req.get("actions", [])
    obs_mode = req.get("observe", "delta")
    completed = 0
    for a in acts:
        if a["op"] == "goto":
            url = a["url"]
            rev = 0
        completed += 1
    if obs_mode == "none":
        reply = {"id": rid, "ok": True, "completed": completed, "elapsedUs": 120}
    elif obs_mode == "full" or rev == 0:
        rev += 1
        reply = {
            "id": rid,
            "ok": True,
            "completed": completed,
            "elapsedUs": 350,
            "revision": rev,
            "url": url,
            "title": f"Mock Bloodwright ({sub})",
            "elements": [
                {"ref": "e1-1", "role": "textbox", "name": "Name", "tag": "input"},
                {"ref": "e1-2", "role": "button", "name": "Save", "tag": "button"},
            ],
        }
    else:
        prev_rev = rev
        rev += 1
        reply = {
            "id": rid,
            "ok": True,
            "completed": completed,
            "elapsedUs": 180,
            "base": prev_rev,
            "revision": rev,
            "upsert": [{"ref": "e1-3", "role": "status", "name": "Saved Ada", "tag": "p"}],
            "removed": [],
            "order": ["e1-1", "e1-2", "e1-3"],
        }
    sys.stdout.write(json.dumps(reply) + "\\n")
    sys.stdout.flush()
"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def rpc_call(proc: subprocess.Popen, req_id: int, method: str, params: dict | None = None) -> dict:
    msg = {"jsonrpc": "2.0", "id": req_id, "method": method}
    if params is not None:
        msg["params"] = params
    assert proc.stdin is not None and proc.stdout is not None
    proc.stdin.write(json.dumps(msg) + "\n")
    proc.stdin.flush()
    line = proc.stdout.readline()
    if not line:
        err = proc.stderr.read() if proc.stderr is not None else ""
        raise AssertionError(f"EOF waiting for response to {method} (id={req_id}); stderr={err}")
    return json.loads(line)


def call_tool(proc: subprocess.Popen, req_id: int, name: str, args: dict | None = None) -> dict:
    resp = rpc_call(proc, req_id, "tools/call", {"name": name, "arguments": args or {}})
    assert "result" in resp, f"tool {name} returned error: {resp}"
    res = resp["result"]
    text = res["content"][0]["text"]
    payload = json.loads(text) if text.strip().startswith("{") else {"raw": text}
    return {"isError": bool(res.get("isError")), "payload": payload, "raw": text}


def verify_blood_browser(binary: str, web_port: int, tmp_dir: str) -> None:
    cdp_port = 19228
    proc = subprocess.Popen(
        [
            binary,
            "--backend", "cdp",
            "--engine", "blood-browser",
            "--launch-browser",
            "--cdp-port", str(cdp_port),
        ],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        env={**os.environ, "PSYCURSIS_HOME": tmp_dir},
    )
    try:
        rid = 1
        init = rpc_call(proc, rid, "initialize", {"protocolVersion": "2025-11-25"})
        assert init["result"]["protocolVersion"] == "2025-11-25"
        rid += 1

        pool = call_tool(proc, rid, "pool_init", {"count": 2, "cdp_mode": "pointer"})
        assert not pool["isError"], pool
        assert pool["payload"].get("browser_engine") == "blood-browser", pool
        assert pool["payload"].get("cdp_connected") is True, pool
        rid += 1

        nav = call_tool(proc, rid, "cdp_navigate", {"cursor_id": "c1", "url": f"http://127.0.0.1:{web_port}/index.html"})
        assert not nav["isError"] and nav["payload"].get("mode") == "cdp", nav
        rid += 1

        snap = call_tool(proc, rid, "cdp_snapshot", {"cursor_id": "c1"})
        assert not snap["isError"] and snap["payload"].get("mode") == "cdp", snap
        rid += 1

        ax = call_tool(proc, rid, "cdp_snapshot", {"cursor_id": "c1", "format": "ax_compact", "interactive_only": True})
        assert not ax["isError"] and ax["payload"].get("mode") == "cdp", ax
        rid += 1

        fill = call_tool(proc, rid, "fill_form_parallel", {
            "fields": [
                {"selector": "#name", "value": "Ada"},
                {"selector": "#role", "value": "Engineer"},
            ],
            "observe": True,
        })
        assert not fill["isError"] and fill["payload"].get("ok") is True, fill
        rid += 1

        click = call_tool(proc, rid, "cursor_click", {
            "cursor_id": "c1", "selector": "#submitBtn", "expect": {"text": "Saved Ada"},
        })
        assert not click["isError"] and click["payload"].get("check", {}).get("ok") is True, click
        rid += 1

        ext = call_tool(proc, rid, "cdp_extract", {"cursor_id": "c1", "mode": "text"})
        assert not ext["isError"] and "Saved Ada" in ext["raw"], ext
        rid += 1

        shot_path = os.path.join(tmp_dir, "bb_shot.png")
        shot = call_tool(proc, rid, "cdp_screenshot", {"cursor_id": "c1", "out_path": shot_path, "hide_overlay": True})
        assert not shot["isError"], shot
        assert os.path.exists(shot_path) and os.path.getsize(shot_path) > 100, f"missing/tiny screenshot: {shot_path}"
        assert Path(shot_path).read_bytes()[:8] == b"\x89PNG\r\n\x1a\n", "screenshot is not valid PNG"
        rid += 1

        close = call_tool(proc, rid, "pool_close", {})
        assert not close["isError"], close
    finally:
        if proc.stdin is not None and not proc.stdin.closed:
            try:
                proc.stdin.close()
            except OSError:
                pass
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()

    # Confirm blood-browser listener stopped cleanly (no orphan process).
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    time.sleep(0.4)
    still_up = False
    try:
        opener.open(f"http://127.0.0.1:{cdp_port}/json/version", timeout=0.5)
        still_up = True
    except Exception:
        still_up = False
    assert not still_up, f"blood-browser still listening on port {cdp_port} after exit!"
    print("ok: live blood-browser E2E passed (auto-launch, pool_init, navigate, snapshot+ax_compact, fill_form_parallel, click+expect, extract, PNG screenshot, clean shutdown)")


def verify_bloodwright_pipe(binary: str, tmp_dir: str) -> None:
    bw_bin = Path(tmp_dir) / "mock-bloodwright"
    bw_log = Path(str(bw_bin) + ".log")
    bw_bin.write_text(MOCK_BLOODWRIGHT_SCRIPT, encoding="utf-8")
    bw_bin.chmod(bw_bin.stat().st_mode | stat.S_IXUSR)

    env = {**os.environ, "PSYCURSIS_HOME": tmp_dir, "BLOODWRIGHT_PATH": str(bw_bin)}
    proc = subprocess.Popen(
        [binary, "--engine", "bloodwright:firefox", "--launch-browser"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        env=env,
    )
    try:
        rid = 1
        init = rpc_call(proc, rid, "initialize", {"protocolVersion": "2025-11-25"})
        assert init["result"]["protocolVersion"] == "2025-11-25"
        rid += 1

        st = call_tool(proc, rid, "pool_init", {"count": 2})
        assert not st["isError"], st
        assert st["payload"].get("browser_engine") == "bloodwright", st
        assert st["payload"].get("bloodwright_connected") is True, st
        rid += 1

        nav = call_tool(proc, rid, "cdp_navigate", {"cursor_id": "c1", "url": "http://127.0.0.1:8080/index.html"})
        assert not nav["isError"] and nav["payload"].get("mode") == "bloodwright", nav
        rid += 1

        snap = call_tool(proc, rid, "cdp_snapshot", {"cursor_id": "c1", "format": "ax_compact"})
        assert not snap["isError"] and snap["payload"].get("mode") == "bloodwright", snap
        assert snap["payload"].get("element_count") == 2, snap
        rid += 1

        fill = call_tool(proc, rid, "fill_form_parallel", {
            "fields": [
                {"ref": "@e1-1", "value": "Ada"},
                {"selector": "#submitBtn", "click": True},
            ],
            "observe": True,
        })
        assert not fill["isError"] and fill["payload"].get("ok") is True and fill["payload"].get("filled") == 2, fill
        rid += 1

        snap2 = call_tool(proc, rid, "cdp_snapshot", {"cursor_id": "c1", "format": "json"})
        assert not snap2["isError"] and snap2["payload"].get("mode") == "bloodwright", snap2
        assert snap2["payload"].get("element_count") == 2, snap2
        rid += 1

        click = call_tool(proc, rid, "cursor_click", {"cursor_id": "c1", "ref": "@e1-2"})
        assert not click["isError"] and click["payload"].get("mode") == "bloodwright", click
        rid += 1

        typ = call_tool(proc, rid, "cursor_type", {"cursor_id": "c1", "selector": "#name", "text": "Grace"})
        assert not typ["isError"] and typ["payload"].get("mode") == "bloodwright", typ
        rid += 1

        pk = call_tool(proc, rid, "cdp_press_key", {"cursor_id": "c1", "selector": "#name", "key": "Enter"})
        assert not pk["isError"] and pk["payload"].get("mode") == "bloodwright", pk
        rid += 1

        wf = call_tool(proc, rid, "cdp_wait_for", {"selector": "#status", "text": "Saved Ada", "timeout_ms": 2000})
        assert not wf["isError"] and wf["payload"].get("mode") == "bloodwright" and wf["payload"].get("found") is True, wf
        rid += 1

        close = call_tool(proc, rid, "pool_close", {})
        assert not close["isError"], close
    finally:
        if proc.stdin is not None and not proc.stdin.closed:
            try:
                proc.stdin.close()
            except OSError:
                pass
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()

    entries = [json.loads(line) for line in bw_log.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert entries[0]["argv"] == ["agent", "firefox"], entries[0]
    assert any(e.get("req", {}).get("close") is True for e in entries), entries
    batched = [e["req"] for e in entries if len(e.get("req", {}).get("actions", [])) == 2]
    assert len(batched) == 1, f"expected single batched fill_form_parallel request: {entries}"
    assert batched[0]["actions"][0]["ref"] == "e1-1", batched[0]
    assert batched[0]["actions"][1]["selector"] == "#submitBtn", batched[0]
    print("ok: live Bloodwright pipe-protocol E2E passed (agent firefox, full+delta sync, batched fill_form_parallel, click, type, press_key, wait_for, close)")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", required=True)
    ap.add_argument("--skip-blood-browser", action="store_true")
    args = ap.parse_args()

    tmp_dir = tempfile.mkdtemp(prefix="psy-blood-bb-e2e-")
    web_dir = Path(tmp_dir) / "web"
    web_dir.mkdir()
    (web_dir / "index.html").write_text(FIXTURE_HTML, encoding="utf-8")

    handler = functools.partial(QuietHandler, directory=str(web_dir))
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    web_port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        verify_bloodwright_pipe(args.bin, tmp_dir)
        if not args.skip_blood_browser:
            verify_blood_browser(args.bin, web_port, tmp_dir)
    finally:
        httpd.shutdown()
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()

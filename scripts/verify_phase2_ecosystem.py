#!/usr/bin/env python3
"""End-to-end Phase 2 ecosystem verification:
1. --doctor JSON includes ecosystem.phase2 (inet, bm25, hnsw, blooddb).
2. MCP stdio memory_manage record x3 + hybrid BM25+HNSW+RRF search.
3. Graceful degradation with BLOODDB_BIN=/nonexistent/blooddb (blooddb_unavailable).
4. Live BloodDB roundtrip when blooddb is installed: branch_sync -> branch_create ->
   record + branch_sync -> branch_diff -> branch_merge(dry_run) -> branch_merge(json_fields).
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path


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


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", required=True)
    ap.add_argument("--blooddb", type=Path, help="Require a live round trip with this exact executable")
    args = ap.parse_args()
    if args.blooddb is not None and not args.blooddb.is_file():
        ap.error("--blooddb requires an existing executable")
    b = args.bin

    tmp_dir = tempfile.mkdtemp(prefix="bo-phase2-e2e-")
    try:
        base_env = {**os.environ, "SYNORGY_HOME": tmp_dir}

        # 1. --doctor ecosystem.phase2
        doc_proc = subprocess.run([b, "--doctor"], capture_output=True, text=True, env=base_env, timeout=20)
        assert doc_proc.returncode == 0, f"--doctor failed: {doc_proc.stderr}"
        doc = json.loads(doc_proc.stdout)
        p2 = doc.get("ecosystem", {}).get("phase2", {})
        for k in ("inet", "bm25", "hnsw", "blooddb"):
            assert k in p2, f"missing ecosystem.phase2.{k}: {p2}"

        # 2. Hybrid BM25 + HNSW + RRF search
        calls = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25"}},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "record", "domain": "checkout", "key": "approve-btn", "success": True, "selector": "#approve", "note": "click Approve Release button"}}},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "record", "domain": "shipping", "key": "postal", "success": True, "selector": "#zip", "note": "fill postal code form"}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "record", "domain": "kitchen", "key": "loaf", "success": True, "note": "bake sourdough bread"}}},
            {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "search", "query": "approve release button", "top_k": 3}}},
        ]
        resps = rpc_stdio(b, calls, base_env)
        search = tool_json(resps[5])
        assert search.get("ok") is True and search.get("count", 0) >= 1, search
        assert search["hits"][0]["key"] == "approve-btn", f"unexpected top hit: {search}"

        # 3. Graceful degradation when BLOODDB_BIN points nowhere
        offline_env = {**base_env, "BLOODDB_BIN": "/nonexistent/blooddb"}
        off_resps = rpc_stdio(b, [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25"}},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "branch_list"}}},
        ], offline_env)
        off_list = tool_json(off_resps[2])
        assert off_list.get("ok") is False and off_list.get("error") == "blooddb_unavailable", off_list

        # 4. Live BloodDB roundtrip when installed
        bdb_bin = str(args.blooddb.resolve()) if args.blooddb else (
            shutil.which("blooddb") or str(Path.home() / ".local/bin/blooddb")
        )
        if bdb_bin and Path(bdb_bin).is_file():
            live_env = {**base_env, "BLOODDB_BIN": bdb_bin}
            live_resps = rpc_stdio(b, [
                {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25"}},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "branch_sync"}}},
                {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "branch_create", "branch": "agent-1"}}},
                {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "record", "domain": "agent", "key": "finding", "success": True, "note": "found latency spike"}}},
                {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "branch_sync", "branch": "agent-1"}}},
                {"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "branch_diff", "from": "main", "branch": "agent-1"}}},
                {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "branch_merge", "source": "agent-1", "dry_run": True}}},
                {"jsonrpc": "2.0", "id": 8, "method": "tools/call", "params": {"name": "memory_manage", "arguments": {"action": "branch_merge", "source": "agent-1", "json_fields": True}}},
            ], live_env)
            for rid in (2, 3, 4, 5, 6, 7, 8):
                payload = tool_json(live_resps[rid])
                assert payload.get("ok") is True, f"step {rid} failed: {payload}"
            print("ok: Phase 2 E2E passed (doctor ecosystem.phase2, BM25+HNSW+RRF search, blooddb_unavailable degradation, live BloodDB sync/branch/diff/dry-run/merge)")
        elif args.blooddb:
            raise RuntimeError("Required BloodDB disappeared before the live round trip")
        else:
            print("ok: Phase 2 E2E passed (doctor ecosystem.phase2, BM25+HNSW+RRF search, blooddb_unavailable degradation; live BloodDB skipped)")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()

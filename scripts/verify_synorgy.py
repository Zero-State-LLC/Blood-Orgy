#!/usr/bin/env python3
"""Check the renamed CLI, wire identity and on-disk state precedence using isolated homes."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

from verify_phase4_ecosystem import rpc_stdio, tool_json


def verify_synorgy(binary):
    expected = (Path(__file__).resolve().parents[1] / "VERSION").read_text().strip()
    with tempfile.TemporaryDirectory(prefix="synorgy-settings-") as tmp:
        base = Path(tmp)
        clean = {k: v for k, v in os.environ.items()
                 if not k.upper().startswith(("SYNORGY_", "BLOOD_ORGY_", "PSYCURSIS_"))}
        clean.update(HOME=tmp, USERPROFILE=tmp, LOCALAPPDATA=tmp)
        version = subprocess.run([binary, "--version"], capture_output=True, text=True,
                                 timeout=10, check=True, env=clean)
        assert version.stdout.strip() == "synorgy " + expected, version
        unknown = subprocess.run([binary, "--unknown-synorgy-flag"], capture_output=True,
                                 text=True, timeout=10, env=clean)
        assert unknown.returncode == 2 and "synorgy" in unknown.stderr, unknown
        calls = [
            {"id": 1, "jsonrpc": "2.0", "method": "initialize", "params": {}},
            {"id": 2, "jsonrpc": "2.0", "method": "tools/call", "params": {
                "name": "fleet_manage", "arguments": {"action": "actor_checkpoint",
                "actor_id": "state-test", "pending_tool": "review", "state_json": "{}"}}},
        ]

        def check(directory, **env):
            result = rpc_stdio(binary, calls, {**clean, **env})
            assert result[1]["result"]["serverInfo"]["name"] == "psycursis"
            assert tool_json(result[2])["status"] == "paused_for_approval"
            assert (directory / "actors.json").is_file(), directory

        old = base / ".blood-orgy"
        new = base / ".synorgy"
        old.mkdir()
        check(old)
        assert not new.exists()
        old.rename(base / "prior-install")
        check(new)
        old.mkdir()
        (new / "actors.json").unlink()
        check(new)
        assert not (old / "actors.json").exists()
        env = {}
        for key in ("PSYCURSIS_HOME", "BLOOD_ORGY_HOME", "SYNORGY_HOME"):
            where = base / key
            where.mkdir()
            env[key] = str(where)
            check(where, **env)
        print("ok: Synorgy CLI, MCP identity, legacy directory, fresh install and environment precedence")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin", required=True)
    verify_synorgy(parser.parse_args().bin)

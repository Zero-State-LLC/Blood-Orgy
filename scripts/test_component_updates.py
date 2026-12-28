"""Offline regression tests for the component updater. Run from the repo root."""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

import component_updates as updates


class Components(unittest.TestCase):
    def setUp(self):
        self.files = updates.read_files(Path.cwd())

    def test_inventory_and_doctor(self):
        pins = updates.check(self.files)
        self.assertEqual(set(pins), set(updates.DIRECT) | {"bitmap"})
        self.assertEqual(set(updates.DIRECT), {"inet", "raft", "yamux", "bm25", "hnsw"})
        self.assertGreaterEqual(len(updates.repositories(self.files)), 31)
        old = pins["inet"]["commit"][:8]
        self.files[updates.DOCTOR] = self.files[updates.DOCTOR].replace(old, "deadbeef")
        with self.assertRaises(ValueError):
            updates.check(self.files)

    def test_pins_move_together(self):
        before = self.files["package.lock"]
        pin = updates.check(self.files)["inet"]
        new_sha = "1" * 40
        new_hash = "blake3:" + "2" * 64
        after = before.replace(pin["commit"], new_sha).replace(pin["hash"], new_hash)
        updates.sync(self.files, {"inet": new_sha}, after)
        self.assertEqual(updates.check(self.files)["inet"]["hash"], new_hash)
        self.assertIn(new_sha, self.files["pkg/psy_domain/package.blood"])
        self.assertIn(new_sha[:8], self.files[updates.DOCTOR])
        self.assertIn(new_sha[:8], self.files["ECOSYSTEM.md"])
        self.assertIn(new_hash, self.files[updates.NOTICES])

    def test_reject_unexpected_lock_edits(self):
        old = self.files["package.lock"]
        sha = updates.check(self.files)["inet"]["commit"]
        proposed = old.replace(sha, "a" * 40)
        for invalid in [old, proposed.replace("adonm/blood-inet", "other/blood-inet"),
                        proposed.replace("pkg/bitmap", "pkg/unexpected"),
                        proposed.replace("name: \"inet\"", 'name: "inet"\n      caps: [.Fs]'),
                        proposed.replace("blake3:", "sha1:")]:
            with self.subTest(lock=invalid[:24]), self.assertRaises(ValueError):
                updates.sync(dict(self.files), {"inet": "a" * 40}, invalid)

    def test_no_implicit_transitive_upgrade(self):
        with self.assertRaises(ValueError):
            updates.sync(self.files, {"bitmap": "b" * 40}, self.files["package.lock"])

    def test_upstream_policy(self):
        rev = "b" * 40
        upstream = dict(nameWithOwner="adonm/blood-inet", isArchived=False,
                        licenseInfo={"spdxId": "Apache-2.0"})
        with patch.object(updates, "api", return_value={"status": "ahead"}):
            updates.approve_source(upstream, "Apache-2.0", "a" * 40, rev)
            for bad in [dict(isArchived=True), dict(licenseInfo=None),
                        dict(licenseInfo={"spdxId":"GPL-3.0"}), dict(licenseInfo={"spdxId":"MIT"})]:
                with self.assertRaises(ValueError):
                    updates.approve_source({**upstream, **bad}, "Apache-2.0", "a" * 40, rev)
        with patch.object(updates, "api", return_value={"status": "diverged"}):
            with self.assertRaises(ValueError):
                updates.approve_source(upstream, "Apache-2.0", "a" * 40, rev)

    def test_numeric_stable_releases_only(self):
        self.assertGreater(updates.version("v0.10.0"), updates.version("v0.9.0"))
        for tag in ("v1.2.0-beta", "main", "v0.8.0\n", "v../.."):
            with self.assertRaises(ValueError):
                updates.version(tag)

    def test_blooddb_update_and_retained_pins(self):
        pin = json.loads(self.files[updates.DB_PIN])
        tag = "v100.0.0"
        sha = "c" * 40
        digest = "d" * 64
        data = dict(nameWithOwner=updates.DB, isArchived=False, licenseInfo={"spdxId":"MIT"},
                    latestRelease=dict(tagName=tag, tagCommit=dict(oid=sha)))
        asset = dict(name=f"blooddb-{tag}-linux-x86_64.tar.gz", digest="sha256:" + digest)
        with patch.object(updates, "api", side_effect=[{"status":"ahead"}, {"assets":[asset]}]):
            updates.update_db(self.files, data)
        updates.check(self.files)
        self.assertNotEqual(pin["tag"], tag)
        self.assertEqual(json.loads(self.files[updates.DB_PIN]), dict(tag=tag, commit=sha, sha256=digest))
        for value in (None, "sha256:"+"e"*64):
            with patch.object(updates, "api", return_value={"assets":[{**asset, "digest":value}]}):
                with self.assertRaises(ValueError):
                    updates.update_db(self.files, data)
        data["latestRelease"]["tagName"] = pin["tag"]
        with self.assertRaises(ValueError):
            updates.update_db(self.files, data)

    def test_adapter_drift_does_not_move_the_reviewed_ref(self):
        pin = json.loads(self.files[updates.DB_PIN])
        self.assertIn("Compare from", updates.comparison(self.files, updates.DB, "a"*40, None))
        self.assertEqual(updates.comparison(self.files, updates.DB, pin["commit"], None), "Matches reference")

    def test_check_current_pins_does_not_write(self):
        original = self.files.copy()
        updates.sync(self.files, {}, self.files["package.lock"])
        self.assertEqual(self.files, original)


if __name__ == "__main__":
    unittest.main()

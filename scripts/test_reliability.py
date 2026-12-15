import unittest
from pathlib import Path
from unittest.mock import patch

import reliability as r


class Evidence(unittest.TestCase):
    def setUp(self):
        self.manifest = r.load_manifest(Path(".aio-fleet/fleet.yml"))
        self.repo = self.manifest.repo("fastcrw-aio")
        self.record = dict(
            schema=1,
            repo=self.repo.github_repo,
            kind="attempt",
            run_id=12,
            observed_at="2026-01-01T00:00:00Z",
            state=dict(stable=True, issue=True, version="v1.2.3-aio.1"),
        )

    def test_missing_is_not_pass(self):
        table, failed = r.report(self.manifest, lambda *_: None)
        self.assertEqual(table.count("Unverified"), 7)
        self.assertIn("docs/image-observations.md", table)
        self.assertFalse(failed)
        self.assertNotIn("Passed", table)

    def test_failure_separate(self):
        def read(name, kind):
            if name == self.repo.name and kind == "attempt":
                return self.record

        table, failed = r.report(self.manifest, read)
        self.assertFalse(failed)
        self.assertIn("attempt | Held", table)
        self.assertIn("stable | Unverified", table)
        self.record["kind"] = "stable"
        with self.assertRaises(ValueError):
            r.render(self.repo, "stable", self.record)

    def test_corrupt_data(self):
        table, failed = r.report(self.manifest, lambda *_: {"run_id": "](bad)"})
        self.assertTrue(failed)
        self.assertNotIn("](bad)", table)
        self.assertNotIn("Passed", table)

    def test_wrong_run(self):
        import base64
        import json

        self.record["fleet_sha"] = "a" * 40
        content = base64.b64encode(json.dumps(self.record).encode())
        with patch.object(r, "get", side_effect=[{"content": content}, {"id": 44}]):
            with self.assertRaises(ValueError):
                r.read(self.repo.name, "stable")

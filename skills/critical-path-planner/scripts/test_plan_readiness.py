import json
import tempfile
import unittest
from pathlib import Path
from plan_readiness import validate


class PlanReadinessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.original, self.effective, self.receipt = (root / n for n in ("source.md", "effective.md", "receipt.json"))
        self.original.write_text("# Source")
        self.effective.write_text("# Effective")
        self.data = {"status":"ready","requirements":[{"id":"R1","source":"Source","effective":"Effective","preserved":True}],"repairs":[{"gap":"missing structure","change":"add tests","reason":"contract","source_ids":["R1"]}],"assumptions":[],"routes":[{"id":"serial","assessment":"baseline"},{"id":"dag","assessment":"parallel"}],"selected_route":"dag","selection_reason":"independence","blockers":[]}
        self.save()

    def save(self):
        self.receipt.write_text(json.dumps(self.data))

    def check(self, stamp=False):
        return validate(self.original, self.effective, self.receipt, stamp)

    def test_stamp_check_and_tamper(self):
        self.check(True)
        self.check()
        self.assertEqual(self.original.read_text(), "# Source")
        self.effective.write_text("tampered")
        with self.assertRaisesRegex(ValueError, "fingerprint"):
            self.check()

    def test_blocked(self):
        self.data.update(status="blocked", blockers=["missing permission"])
        self.save()
        with self.assertRaisesRegex(ValueError, "blocked"):
            self.check(True)

    def test_unknown_requirement(self):
        self.data["repairs"][0]["source_ids"] = ["R2"]
        self.save()
        with self.assertRaisesRegex(ValueError, "source IDs"):
            self.check(True)

    def test_changed_without_repairs(self):
        self.data["repairs"] = []
        self.save()
        with self.assertRaisesRegex(ValueError, "documented repairs"):
            self.check(True)

    def test_unpreserved_requirement(self):
        self.data["requirements"][0]["preserved"] = False
        self.save()
        with self.assertRaisesRegex(ValueError, "preserved"):
            self.check(True)

    def test_invalid_selected_route(self):
        self.data["selected_route"] = "missing"
        self.save()
        with self.assertRaisesRegex(ValueError, "select one"):
            self.check(True)


if __name__ == "__main__":
    unittest.main()

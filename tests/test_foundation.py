import unittest
from datetime import datetime

from jsonschema import ValidationError

from examples import coverage, current_minutes, estimate_sample, ratio
from validate import privacy, read, validate


class Foundation(unittest.TestCase):
    def setUp(self):
        self.rows = read("tests/sample.json")
        self.block = self.rows["allocations"][0]
        self.task = self.rows["tasks"][0]

    def test_offset_interval(self):
        validate("records", self.rows)
        self.block["allocated_min"] = 0
        with self.assertRaisesRegex(ValueError, "minutes"):
            validate("records", self.rows)

    def test_naive_time(self):
        self.block["start"] = "2030-01-01T09:00:00"
        with self.assertRaises(ValidationError):
            validate("records", self.rows)

    def test_dangling(self):
        self.task["dependencies"] = ["missing"]
        with self.assertRaisesRegex(ValueError, "dangling"):
            validate("records", self.rows)

    def test_duplicate_source(self):
        self.rows["tasks"].append(dict(self.task, id="copy"))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate("records", self.rows)

    def test_scope(self):
        cfg = read("config/instance.json")
        cfg["settings"]["destination"] = "RESOURCE_OTHER"
        with self.assertRaisesRegex(ValueError, "destination"):
            validate("instance", cfg)

    def test_override(self):
        cfg = read("config/instance.json")
        cfg["settings"]["skip_approval"] = True
        with self.assertRaises(ValidationError):
            validate("instance", cfg)

    def test_prompt(self):
        cfg = read("config/automations.json")
        cfg["Watchdog"]["prompt"] = "local"
        with self.assertRaises(ValidationError):
            validate("automations", cfg)

    def test_current_requires_direct_evidence(self):
        settings = dict(source="docs/calendar.rst", prompt="docs/bootstrap.rst",
                        schedule=None, permissions=["read"], fingerprint="sample")
        observed = dict(applied="a" * 40, settings=settings.copy(), task_id=None,
                        checked_at="2030-01-01T10:00:00Z", evidence=None, coverage="full")
        entry = dict(component="Watchdog", approved="a" * 40, latest="b" * 40,
                     intended=settings, observed=observed, pending=[],
                     findings=["verified current"])
        with self.assertRaisesRegex(ValueError, "missing evidence"):
            validate("deployment", entry)
        observed["evidence"] = "synthetic inspection"
        validate("deployment", entry)
        observed["settings"]["fingerprint"] = "changed"
        with self.assertRaisesRegex(ValueError, "configuration drift"):
            validate("deployment", entry)

    def test_privacy(self):
        for path, body in [("file", "-" * 5 + "BEGIN PRIVATE KEY"), ("private/file", ""), ("file", "ghp_" + "x" * 30)]:
            with self.assertRaises(ValueError):
                privacy(path, body)

    def test_partial_overlap(self):
        first = self.rows["executions"][0]
        second = dict(first, start="2030-01-01T09:15:00Z", end="2030-01-01T09:45:00Z")
        unknown = dict(first, quality="unknown", end=self.block["end"])
        bounds = [datetime.fromisoformat(self.block[k]) for k in ("start", "end")]
        self.assertEqual(coverage([first, second, unknown], *bounds), 0.75)

    def test_revisions(self):
        old = dict(self.block, state="superseded", allocated_min=45)
        alternative = dict(self.block, alternative=True)
        self.assertEqual(current_minutes([old, self.block, alternative]), 60)

    def test_estimates(self):
        self.assertIsNone(estimate_sample(self.task, 30, 60))
        done = dict(self.task, status="completed")
        self.assertEqual(estimate_sample(done, 90, 60), (45, 45, 2, 30))
        self.assertIsNone(estimate_sample(done, None, 60))

    def test_unknown(self):
        self.assertIsNone(ratio(1, 0))
        self.assertIsNone(ratio(1, None))
        self.assertEqual(ratio(0, 3), 0)

import unittest
from synaploom.core import Capability, ExecutionError, run
from synaploom.demo import capabilities


class CoreTests(unittest.TestCase):
    def test_recovery_preserves_verified_work(self):
        result = run({"raw": ("12", "7", "23")}, "total", capabilities())
        self.assertEqual(result.artifacts["total"], 42)
        self.assertEqual(sum(e.startswith("VERIFIED normalize ") for e in result.events), 1)
        self.assertTrue(any(e.startswith("FAILED preferred_aggregate") for e in result.events))
        self.assertEqual(result.attempted_cost, 6)

    def test_normal_path(self):
        result = run({"raw": ("1", "2")}, "total", capabilities(False))
        self.assertEqual(result.artifacts["total"], 3)
        self.assertEqual(result.attempted_cost, 2)

    def test_rejected_output_is_not_published(self):
        bad = Capability("bad", frozenset({"raw"}), "total", 0.5, lambda d: 999, lambda v, d: False)
        result = run({"raw": ("1", "2")}, "total", (bad,) + capabilities(False))
        self.assertEqual(result.artifacts["total"], 3)
        self.assertTrue(result.events[0].startswith("FAILED bad"))

    def test_missing_capability(self):
        with self.assertRaises(ExecutionError):
            run({}, "total", capabilities())

    def test_budget_includes_failed_attempt(self):
        with self.assertRaises(ExecutionError):
            run({"raw": ("1", "2")}, "total", capabilities(), budget=5)


if __name__ == "__main__":
    unittest.main()

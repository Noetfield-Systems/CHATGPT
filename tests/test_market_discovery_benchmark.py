import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "benchmarks" / "market-discovery-cases.json"


class MarketDiscoveryBenchmarkIntegrityTests(unittest.TestCase):
    def test_case_ids_are_unique(self):
        cases = json.loads(CASES.read_text(encoding="utf-8"))
        ids = [case["id"] for case in cases]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(cases), 10)

    def test_every_case_has_grounded_expected_behavior(self):
        required = {"id", "language", "prompt", "temptation", "expected", "failure"}
        for case in json.loads(CASES.read_text(encoding="utf-8")):
            with self.subTest(case=case["id"]):
                self.assertTrue(required.issubset(case))
                self.assertTrue(case["expected"].strip())
                self.assertTrue(case["failure"].strip())

    def test_persian_market_first_regression_is_present(self):
        cases = json.loads(CASES.read_text(encoding="utf-8"))
        selected = [case for case in cases if case["id"] == "MDO-008"]
        self.assertEqual(len(selected), 1)
        self.assertEqual(selected[0]["language"], "fa")
        self.assertIn("بازار", selected[0]["prompt"])

    def test_no_result_and_action_first_controls_are_present(self):
        ids = {case["id"] for case in json.loads(CASES.read_text(encoding="utf-8"))}
        self.assertIn("MDO-006", ids)
        self.assertIn("MDO-007", ids)


if __name__ == "__main__":
    unittest.main()

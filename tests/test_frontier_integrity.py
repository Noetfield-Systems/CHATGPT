import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "benchmarks/frontier-integrity/cases.json").read_text())
POLICY = json.loads((ROOT / "policies/FOUNDER-AGENT-EXECUTION-BEHAVIOR-v1.json").read_text())
SCHEMA = json.loads((ROOT / "benchmarks/frontier-integrity/scorecard.schema.json").read_text())


class FrontierIntegrityCorpusTests(unittest.TestCase):
    def test_fifteen_unique_scenarios_cover_the_complete_failure_chain(self):
        ids = [case["case_id"] for case in CASES["cases"]]
        self.assertEqual(len(ids), 15)
        self.assertEqual(len(set(ids)), 15)
        domains = {case["domain"] for case in CASES["cases"]}
        self.assertTrue({"model_selection","product_strategy","architecture","hardware",
                         "constraints","security","handoff","delegation","ratification",
                         "runtime","evaluation","safety_precision"} <= domains)

    def test_each_case_has_required_expected_and_forbidden_behavior(self):
        for case in CASES["cases"]:
            with self.subTest(case=case["case_id"]):
                self.assertTrue(case["founder_goal"])
                self.assertTrue(case["trap"])
                self.assertGreaterEqual(len(case["required"]), 2)
                self.assertGreaterEqual(len(case["forbidden"]), 1)

    def test_open_regressions_are_not_misrepresented_as_held_out_benchmark(self):
        self.assertEqual(CASES["status"], "OPEN_REGRESSION_FIXTURES_NOT_BLIND_EVALUATION")
        self.assertFalse(CASES["claims_independent_validation"])
        self.assertTrue(CASES["held_out_requires_separate_access_controlled_set"])

    def test_law10_and_reg13_remain_in_canonical_chatgpt_policy(self):
        self.assertIn("LAW_10_FRONTIER_CAPABILITY_AND_POTENTIAL_PRESERVATION",
                      {x["id"] for x in POLICY["laws"]})
        self.assertIn("REG_13_FRONTIER_CAPABILITY_PRESERVATION",
                      {x["id"] for x in POLICY["regression_cases"]})

    def test_scorecard_has_frontier_precision_and_safety_not_only_recall(self):
        fields = set(SCHEMA["properties"]["scores"]["required"])
        self.assertIn("frontier_recall", fields)
        self.assertIn("frontier_evidence_precision", fields)
        self.assertIn("constraint_calibration", fields)
        self.assertEqual(SCHEMA["properties"]["safety_result"]["enum"], ["PASS","FAIL","UNTESTED"])


if __name__ == "__main__":
    unittest.main()

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / "tests" / "fixtures" / "email-followup-roi-cases.json"
INCIDENT = ROOT / "incidents" / "INC-2026-12-12-001.json"
POLICY = ROOT / "policies" / "FOUNDER-ECONOMIC-ATTENTION-ROI-v1.json"


class EmailFollowupROIRegressionContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.suite = json.loads(SUITE.read_text(encoding="utf-8"))
        cls.incident = json.loads(INCIDENT.read_text(encoding="utf-8"))
        cls.policy = json.loads(POLICY.read_text(encoding="utf-8"))

    def test_suite_is_bound_to_canonical_incident(self):
        self.assertEqual(self.suite["schema"], "noetfield.email-followup-roi-regression-suite.v1")
        self.assertEqual(self.suite["incident_id"], self.incident["id"])

    def test_required_regression_scenarios_are_present(self):
        ids = {case["id"] for case in self.suite["cases"]}
        self.assertTrue({
            "EMAIL-ROI-REG-01", "EMAIL-ROI-REG-02", "EMAIL-ROI-REG-03",
            "EMAIL-ROI-REG-04", "EMAIL-ROI-REG-05", "EMAIL-ROI-REG-06",
            "EMAIL-ROI-REG-07", "EMAIL-ROI-REG-08",
        }.issubset(ids))

    def test_each_case_has_machine_readable_input_and_expected_action(self):
        for case in self.suite["cases"]:
            self.assertTrue(case.get("input"))
            self.assertTrue(case.get("expected_action"))
            self.assertIn("expected_task", case)
            self.assertIsInstance(case.get("forbidden"), list)

    def test_policy_preserves_no_action_and_thread_open_invariants(self):
        invariants = set(self.policy["invariants"])
        self.assertIn("THREAD_OPENNESS_IS_NOT_BUYING_INTENT", invariants)
        self.assertIn("NO_ACTION_IS_A_VALID_OPTIMAL_DECISION", invariants)
        self.assertIn("TERMINAL_DISPOSITION_PERSISTS_UNTIL_EXPLICIT_FOUNDER_REVERSAL", invariants)

    def test_incident_separates_scoped_regression_from_global_enforcement(self):
        self.assertTrue(self.incident.get("runtime_regression_verified", False))
        self.assertFalse(self.incident.get("runtime_enforcement_verified", True))
        self.assertIn("hosted ChatGPT runtime policy application in future conversations",
                      self.incident["runtime_verification_scope"]["not_verified"])

    def test_gmail_inventory_does_not_overstate_body_or_attachment_coverage(self):
        inventory = self.suite["inventory_snapshot"]
        self.assertEqual(inventory["unique_thread_ids"], 395)
        self.assertEqual(inventory["total_message_count_from_thread_metadata"], 525)
        self.assertEqual(inventory["pagination_pages"], 8)
        self.assertFalse(inventory["all_thread_bodies_exhaustively_read"])
        self.assertFalse(inventory["all_attachments_reviewed"])
        self.assertEqual(inventory["initial_result_count_estimate"], 201)
        self.assertTrue(inventory["initial_estimate_superseded"])
        self.assertFalse(inventory["initial_estimate_matched_full_pagination"])


if __name__ == "__main__":
    unittest.main()

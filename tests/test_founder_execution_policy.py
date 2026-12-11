import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POLICY_PATH = ROOT / "policies" / "FOUNDER-AGENT-EXECUTION-BEHAVIOR-v1.json"


class FounderAgentExecutionPolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.policy = json.loads(POLICY_PATH.read_text(encoding="utf-8"))

    def test_canonical_policy_is_pinned(self):
        self.assertEqual(
            self.policy["schema"],
            "noetfield.founder-agent-execution-behavior.v1",
        )
        self.assertIn("sina-governance-SSOT", self.policy["canonical_source"])

    def test_exactly_five_operating_laws_are_present(self):
        ids = [rule["id"] for rule in self.policy["laws"]]
        self.assertEqual(len(ids), 5)
        self.assertEqual(len(set(ids)), 5)
        self.assertEqual(
            ids,
            [
                "LAW_1_FOUNDER_DIRECTIVE_CONTROLS",
                "LAW_2_EVIDENCE_IS_NOT_AUTOMATIC_VETO",
                "LAW_3_BENCHMARKS_STRENGTHEN_NOT_RESTRICT",
                "LAW_4_SEPARATE_FACT_AND_VISION",
                "LAW_5_ACTION_FIRST",
            ],
        )

    def test_explicit_founder_instruction_is_not_reconfirmed(self):
        authority = self.policy["authority"]
        self.assertTrue(authority["explicit_founder_instruction_is_sufficient_trigger_when_within_founder_authority"])
        self.assertFalse(authority["reconfirm_already_explicit_instruction"])

    def test_policy_does_not_create_a_new_permit_or_override_ssot(self):
        authority = self.policy["authority"]
        self.assertTrue(authority["subordinate_to_sina_ssot"])
        self.assertFalse(authority["changes_level_zero_constitution"])
        self.assertFalse(authority["is_financial_or_legal_signature"])
        self.assertFalse(authority["independently_authorizes_irreversible_action"])

    def test_regression_cases_have_expected_and_forbidden_behavior(self):
        cases = self.policy["regression_cases"]
        self.assertGreaterEqual(len(cases), 7)
        for case in cases:
            self.assertTrue(case.get("id"))
            self.assertTrue(case.get("expected"))
            self.assertTrue(case.get("forbidden"))


if __name__ == "__main__":
    unittest.main()

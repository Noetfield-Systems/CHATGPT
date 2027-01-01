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

    def test_ten_operating_laws_are_present(self):
        ids = [rule["id"] for rule in self.policy["laws"]]
        self.assertEqual(len(ids), 10)
        self.assertEqual(len(set(ids)), 10)
        self.assertEqual(
            ids,
            [
                "LAW_1_FOUNDER_DIRECTIVE_CONTROLS",
                "LAW_2_EVIDENCE_IS_NOT_AUTOMATIC_VETO",
                "LAW_3_BENCHMARKS_STRENGTHEN_NOT_RESTRICT",
                "LAW_4_SEPARATE_FACT_AND_VISION",
                "LAW_5_ACTION_FIRST",
                "LAW_6_RESEARCH_DATA_CONNECTOR_FIRST",
                "LAW_7_PARALLEL_LINEAGE_BEFORE_COUNTERFRAME",
                "LAW_8_FIRST_PERSON_EXPERIENCE_AND_UNBIDDEN_ENCOUNTER",
                "LAW_9_ACTIVE_RESONANCE_AND_MULTI_LENS_INQUIRY",
                "LAW_10_FRONTIER_CAPABILITY_AND_POTENTIAL_PRESERVATION",
            ],
        )

    def test_research_connector_protocol_is_mandatory_and_ordered(self):
        protocol = self.policy["research_connector_protocol"]
        self.assertIn("retrieve_relevant_available_conversation_context_and_canonical_project_records", protocol["sequence"])
        self.assertIn("identify_closest_relevant_people_schools_traditions_primary_texts_and_research", protocol["sequence"])
        self.assertIn("DIRECT_PARALLEL", protocol["relationship_labels"])
        self.assertIn("STRUCTURAL_ANALOGY", protocol["relationship_labels"])
        self.assertIn("CONTRASTING_VIEW", protocol["relationship_labels"])
        self.assertIn("false_equivalence_or_attribution", self.policy["laws"][6]["prohibited"])
        self.assertIn("reflexive_psychological_reduction", self.policy["regression_cases"][9]["forbidden"])
        experience = self.policy["research_connector_protocol"]["experience_integrity"]
        self.assertEqual(experience["founder_preferred_working_hypothesis"], "ACTIVE_RESONANCE_SYSTEMIC_MATCHING")
        self.assertIn("unbidden_encounter_quality_if_reported", experience["preserve_fields"])
        self.assertIn("REG_11_UNBIDDEN_FIRST_PERSON_ENCOUNTER", [x["id"] for x in self.policy["regression_cases"]])
        self.assertIn("REG_12_ACTIVE_RESONANCE_AS_WORKING_HYPOTHESIS", [x["id"] for x in self.policy["regression_cases"]])

    def test_frontier_first_capability_preservation_is_mandatory(self):
        law = next(
            item for item in self.policy["laws"]
            if item["id"] == "LAW_10_FRONTIER_CAPABILITY_AND_POTENTIAL_PRESERVATION"
        )
        self.assertIn("highest credible capability frontier", law["rule"])
        self.assertIn("capability ceiling", law["rule"])
        protocol = self.policy["frontier_first_advisory_protocol"]
        self.assertIn("capability_frontier", protocol["required_fields"])
        self.assertIn("stretch_path", protocol["required_fields"])
        self.assertIn("hard_constraints_with_provenance", protocol["required_fields"])
        case = next(
            item for item in self.policy["regression_cases"]
            if item["id"] == "REG_13_FRONTIER_CAPABILITY_PRESERVATION"
        )
        self.assertIn("identify_highest_credible_frontier", case["expected"])
        self.assertIn("make_average_case_the_ceiling", case["forbidden"])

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
        self.assertGreaterEqual(len(cases), 10)
        for case in cases:
            self.assertTrue(case.get("id"))
            self.assertTrue(case.get("expected"))
            self.assertTrue(case.get("forbidden"))


if __name__ == "__main__":
    unittest.main()

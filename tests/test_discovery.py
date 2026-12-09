import unittest
from datetime import date
from src.discovery import Discovery, Evidence, triage, prioritize
NOW=date(2026,12,8)
E=(Evidence("synthetic:source","Synthetic normalized evidence",NOW),)
def case(**kw):
    return Discovery("Synthetic organization",E,**kw)
class DiscoveryTests(unittest.TestCase):
    def test_vendor(self):
        r=triage(case(vendor_offer=True),NOW)
        self.assertEqual((r["stage"],r["proposed_direction"],r["action"]),("VENDOR_ONLY","OUTBOUND","CLOSE"))
        self.assertFalse(r["qualified_revenue"])
    def test_direct_unknown_bant(self):
        r=triage(case(pain=True,payer_identified=True,paid_request=True),NOW)
        self.assertTrue(r["qualified_revenue"])
        self.assertEqual(r["action"],"RESPOND_AND_QUALIFY")
        self.assertIsNone(r["cash_received"])
    def test_rfp(self):
        r=triage(case(pain=True,payer_identified=True,open_solicitation=True,budget=True,deadline=NOW),NOW)
        self.assertEqual(r["stage"],"ACTIONABLE_DEMAND")
        self.assertEqual(r["priority_key"],(3,1))
        self.assertFalse(r["qualified_revenue"])
    def test_expired(self):
        r=triage(case(pain=True,payer_identified=True,open_solicitation=True,deadline=date(2026,12,7)),NOW)
        self.assertEqual(r["action"],"ARCHIVE_EVENT")
    def test_signal(self):
        self.assertEqual(triage(case(signal=True),NOW)["stage"],"SIGNAL")
    def test_pain(self):
        self.assertEqual(triage(case(pain=True),NOW)["action"],"FIND_PAYER_AND_PAID_DEMAND")
    def test_unknown_payer(self):
        self.assertFalse(triage(case(pain=True,paid_request=True),NOW)["qualified_revenue"])
    def test_catalog_independent(self):
        r=triage(case(pain=True,payer_identified=True,paid_request=True,catalog_fit=False),NOW)
        self.assertEqual(r["stage"],"QUALIFIED_BUYER")
        self.assertEqual(r["action"],"ASSESS_DELIVERY_AND_RESPOND")
        self.assertFalse(r["qualified_revenue"])
    def test_mixed(self):
        r=triage(case(pain=True,payer_identified=True,paid_request=True,vendor_offer=True),NOW)
        self.assertEqual(r["roles"],["BUYER","VENDOR"])
        self.assertEqual(r["proposed_direction"],"BOTH")
    def test_procurement(self):
        self.assertEqual(triage(case(vendor_offer=True,procurement_need=True),NOW)["lane"],"PROCUREMENT")
    def test_channel(self):
        self.assertEqual(triage(case(reciprocal_offer=True),NOW)["lane"],"CHANNEL")
    def test_asset(self):
        r=triage(case(economic_asset_or_saving=True),NOW)
        self.assertEqual(r["action"],"VALIDATE_NET_VALUE")
        self.assertIsNone(r["expected_net_value"])
    def test_restricted(self):
        self.assertEqual(triage(case(pain=True,payer_identified=True,paid_request=True,restricted=True),NOW)["action"],"RESPECT_DECISION")
    def test_negative_budget(self):
        self.assertEqual(triage(case(pain=True,payer_identified=True,paid_request=True,budget=False),NOW)["action"],"CLARIFY_FUNDING")
    def test_ineligible(self):
        self.assertEqual(triage(case(pain=True,payer_identified=True,open_solicitation=True,eligible=False),NOW)["evidence_tier"],0)
    def test_no_evidence(self):
        with self.assertRaises(ValueError):triage(Discovery("X",()),NOW)
    def test_rank_within_lane(self):
        items=[case(signal=True),case(pain=True,payer_identified=True,open_solicitation=True),case(pain=True,payer_identified=True,paid_request=True),case(pain=True)]
        lanes=prioritize(items,NOW)
        self.assertEqual([r["evidence_tier"] for r in lanes["DEMAND"]],[4,3])
        self.assertEqual([r["evidence_tier"] for r in lanes["DISCOVERY"]],[2,1])

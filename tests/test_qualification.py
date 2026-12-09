import unittest
from src.qualification import Facts, classify
class QualificationTests(unittest.TestCase):
    def test_vendor(self):
        r=classify(Facts(vendor_offer=True))
        self.assertEqual((r["stage"],r["action"],r["proposed_direction"]),("VENDOR_ONLY","CLOSE","OUTBOUND"))
        self.assertFalse(r["qualified_revenue"])
    def test_procurement(self):
        self.assertEqual(classify(Facts(vendor_offer=True,procurement_need=True))["stage"],"PROCUREMENT")
    def test_missing_bant_does_not_block(self):
        r=classify(Facts(named_payer=True,buyer_need=True,paid_intent=True))
        self.assertEqual(r["action"],"PURSUE")
        self.assertIsNone(r["bant"]["budget"])
        self.assertIsNone(r["cash_received"])
    def test_bant_without_intent(self):
        r=classify(Facts(named_payer=True,buyer_need=True,budget=True,authority=True,timing=True))
        self.assertFalse(r["qualified_revenue"])
        self.assertEqual(r["stage"],"PROSPECT")
    def test_outside_catalog(self):
        r=classify(Facts(named_payer=True,buyer_need=True,paid_intent=True,current_catalog_fit=False))
        self.assertEqual(r["action"],"ASSESS_DELIVERY")
        self.assertTrue(r["buyer_evidenced"])
    def test_no_budget(self):
        self.assertEqual(classify(Facts(named_payer=True,buyer_need=True,paid_intent=True,budget=False))["action"],"REASSESS_FUNDING")
    def test_mixed(self):
        r=classify(Facts(named_payer=True,buyer_need=True,paid_intent=True,vendor_offer=True))
        self.assertEqual(r["proposed_direction"],"BOTH")
        self.assertEqual(r["action"],"PURSUE")
    def test_channel(self):
        r=classify(Facts(reciprocal_commitment=True))
        self.assertEqual(r["stage"],"CHANNEL")
        self.assertFalse(r["qualified_revenue"])
    def test_restriction(self):
        r=classify(Facts(named_payer=True,buyer_need=True,paid_intent=True,restricted=True))
        self.assertEqual(r["action"],"RESPECT")
        self.assertFalse(r["qualified_revenue"])
    def test_noncommercial(self):
        self.assertEqual(classify(Facts(noncommercial=True))["stage"],"NONCOMMERCIAL")
    def test_signal(self):
        self.assertEqual(classify(Facts(demand_signal=True))["stage"],"PROSPECT")

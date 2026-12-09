import json
import unittest
from pathlib import Path
from src.economic import classify, evaluate

CASES = json.loads((Path(__file__).resolve().parents[1]/"benchmarks/cases.json").read_text())

class TestEconomic(unittest.TestCase):
    def test_cases(self):
        for case in CASES:
            with self.subTest(case=case["id"]):
                self.assertEqual(classify(case["facts"]),case["expected"])
    def test_vendor_inversion(self):
        self.assertFalse(classify({"vendor":True})["revenue"])
        self.assertEqual(classify({"vendor":True})["direction"],"OUTBOUND")
    def test_vendor_can_be_buyer(self):
        self.assertTrue(classify({"vendor":True,"buyer":True})["revenue"])
    def test_unknown_not_false_precision(self):
        self.assertEqual(classify({})["classification"],"HYPOTHESIS")
    def test_bad_fact(self):
        with self.assertRaises(ValueError): classify({"buyer":"yes"})
    def test_metrics(self):
        pred = {c["id"]:classify(c["facts"]) for c in CASES}
        self.assertEqual(evaluate(CASES,pred)["exact"],1)
        pred["V001"] = dict(classification="QUALIFIED_BUYER",direction="INBOUND",action="PURSUE",revenue=True)
        m = evaluate(CASES,pred)
        self.assertEqual(m["fp"],1)
        self.assertLess(m["precision"],1)
    def test_missing_prediction(self):
        with self.assertRaises(ValueError): evaluate(CASES,{})
    def test_empty(self):
        self.assertIsNone(evaluate([], {})["precision"])

if __name__ == "__main__":
    unittest.main()

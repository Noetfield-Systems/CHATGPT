import json,unittest
from pathlib import Path
from benchmarks.paired_batch import make_prompt,parse_output,score
CASES=json.loads((Path(__file__).resolve().parents[1]/"benchmarks/paired-dialogues.json").read_text())
class TestPairedBatch(unittest.TestCase):
 def test_corpus(self):
  self.assertEqual(len(CASES),32)
  self.assertEqual(len({x["id"] for x in CASES}),32)
  self.assertEqual(len({x["id"][:-1] for x in CASES}),16)
 def test_blind(self):
  messages=make_prompt(CASES,"objective")
  items=json.loads(messages[1]["content"])
  self.assertTrue(all(set(x)=={"id","dialogue"} for x in items))
  self.assertNotEqual(make_prompt(CASES,"minimal")[0],messages[0])
 def test_parse(self):
  self.assertEqual(parse_output('{"A":1}'),({"A":1},True))
  self.assertEqual(parse_output('Prose\n```json\n{"A":1}\n```\nEnd'),({"A":1},False))
  with self.assertRaises(ValueError):parse_output("")
 def test_score(self):
  predictions={c["id"]:c["expected"] for c in CASES}
  r=score(CASES,predictions);self.assertEqual(r["exact"],32);self.assertEqual(r["both_correct"],16)
  predictions.pop("O01A");r=score(CASES,predictions);self.assertEqual(r["coverage"],31);self.assertEqual(r["exact"],31);self.assertEqual(r["both_correct"],15)

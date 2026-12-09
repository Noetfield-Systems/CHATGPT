"""Deterministic baseline for *normalized evidence*, not a text classifier."""
import json
from pathlib import Path

def classify(f):
    for key, val in f.items():
        if key not in {"vendor","need","buyer","reciprocal","contract","settled","noncommercial"} or type(val) is not bool:
            raise ValueError("Invalid normalized fact: " + key)
    v = f.get("vendor", False)
    d = "BOTH" if v else "INBOUND"
    if f.get("noncommercial"):
        c, d, a, r = "NONCOMMERCIAL","NONE","RESPECT",False
    elif f.get("settled"):
        c, a, r = "SETTLED","RECONCILE",True
    elif f.get("contract"):
        c, a, r = "CONTRACTED","VERIFY",True
    elif f.get("buyer"):
        c, a, r = "QUALIFIED_BUYER","PURSUE",True
    elif f.get("reciprocal"):
        c, d, a, r = "RECIPROCAL_PARTNERSHIP","UNKNOWN","DISCOVER",False
    elif v and f.get("need"):
        c, d, a, r = "PROCUREMENT","OUTBOUND","BUY_EVAL",False
    elif v:
        c, d, a, r = "VENDOR_ONLY","OUTBOUND","CLOSE",False
    else:
        c, d, a, r = "HYPOTHESIS","UNKNOWN","DISCOVER",False
    return dict(classification=c,direction=d,action=a,revenue=r)

def evaluate(cases, predictions):
    ids = [c["id"] for c in cases]
    if len(set(ids)) != len(ids) or set(ids) != set(predictions):
        raise ValueError("Predictions must cover unique cases exactly")
    tp = fp = tn = fn = exact = 0
    fields = {k:0 for k in ("classification","direction","action","revenue")}
    for c in cases:
        y, p = c["expected"], predictions[c["id"]]
        if type(p.get("revenue")) is not bool or any(k not in p for k in fields):
            raise ValueError("Malformed prediction for " + c["id"])
        for k in fields:
            fields[k] += int(y[k] == p[k])
        exact += int(all(y[k] == p[k] for k in fields))
        if y["revenue"]:
            if p["revenue"]: tp += 1
            else: fn += 1
        elif p["revenue"]: fp += 1
        else: tn += 1
    def ratio(a,b): return a/b if b else None
    return dict(n=len(cases),tp=tp,fp=fp,tn=tn,fn=fn,
                precision=ratio(tp,tp+fp),recall=ratio(tp,tp+fn),
                false_positive_rate=ratio(fp,fp+tn),exact=ratio(exact,len(cases)),
                field_accuracy={k:ratio(v,len(cases)) for k,v in fields.items()})

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases",type=Path,default=Path(__file__).resolve().parents[1]/"benchmarks/cases.json")
    ap.add_argument("--predictions",type=Path,help="JSON keyed by case ID; omit for normalized-fact baseline")
    args = ap.parse_args()
    cases = json.loads(args.cases.read_text())
    preds = json.loads(args.predictions.read_text()) if args.predictions else {c["id"]:classify(c["facts"]) for c in cases}
    print(json.dumps(evaluate(cases,preds),indent=2))

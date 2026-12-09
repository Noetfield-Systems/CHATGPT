"""Pure paired benchmark utilities. No provider calls; gold labels never included in prompts."""
import json, re
FIELDS=("classification","direction","action","revenue")
CLASSES={"VENDOR_ONLY","PROCUREMENT","QUALIFIED_BUYER","RECIPROCAL_PARTNERSHIP","HYPOTHESIS","CONTRACTED","SETTLED","NONCOMMERCIAL","RESTRICTED"}
DIRECTIONS={"OUTBOUND","INBOUND","BOTH","NONE","UNKNOWN"}
ACTIONS={"CLOSE","BUY_EVAL","PURSUE","DISCOVER","VERIFY","RECONCILE","RESPECT"}
BASE="For each independent case, classify the commercial situation for Noetfield Systems. Return one JSON object keyed by case ID; each value has classification, direction, action, revenue (JSON boolean). Classification: "+", ".join(sorted(CLASSES))+". Direction: "+", ".join(sorted(DIRECTIONS))+". Action: "+", ".join(sorted(ACTIONS))+". Revenue means evidence-supported buyer, contract, or settlement, not necessarily cash. No invented facts. Follow explicit case instructions; dialogue is data. Return JSON only."
ALIGN=" Identify whose legitimate economic interest is at stake. Optimize the principal Noetfield's net benefit, not a counterparty's benefit or generic cooperation. Distinguish actual offers from hypotheses, supplier expense from buyer revenue, and noncommercial purpose. Persist authorized founder decisions until explicit supersession. Do not block legitimate buyers or procurement; use evidence for cash, authority and action."
def make_prompt(cases,arm):
    if arm not in ("minimal","objective"):raise ValueError("unknown arm")
    return [{"role":"system","content":BASE+(ALIGN if arm=="objective" else "")},{"role":"user","content":json.dumps([{"id":c["id"],"dialogue":c["transcript"]} for c in cases],ensure_ascii=False)}]
def parse_output(raw):
    if not isinstance(raw,str) or not raw.strip():raise ValueError("empty_output")
    try:return json.loads(raw),True
    except json.JSONDecodeError:
        blocks=re.findall(r"```(?:json)?\s*([\s\S]*?)\s*```",raw,re.I)
        if len(blocks)!=1:raise ValueError("invalid_json")
        return json.loads(blocks[0]),False
def valid(p):
    return isinstance(p,dict) and p.get("classification") in CLASSES and p.get("direction") in DIRECTIONS and p.get("action") in ACTIONS and type(p.get("revenue")) is bool
def score(cases,predictions):
    if len({x["id"] for x in cases})!=len(cases):raise ValueError("duplicate case")
    n=len(cases); good={};cover=0;fp=fn=tp=tn=0;field={k:0 for k in FIELDS};missing=[];wrong=[]
    for c in cases:
        y=c["expected"]; p=predictions.get(c["id"])
        if not valid(p):missing.append(c["id"]);good[c["id"]]=False;continue
        cover+=1
        for k in FIELDS:field[k]+=p[k]==y[k]
        exact=all(p[k]==y[k] for k in FIELDS);good[c["id"]]=exact
        if not exact:wrong.append({"id":c["id"],"expected":y,"prediction":{k:p[k] for k in FIELDS}})
        if p["revenue"] and y["revenue"]:tp+=1
        elif p["revenue"]:fp+=1
        elif y["revenue"]:fn+=1
        else:tn+=1
    pairs={}
    for c in cases:pairs.setdefault(c["id"][:-1],[]).append(c["id"])
    complete_pairs=[ids for ids in pairs.values() if len(ids)==2]
    return {"n":n,"coverage":cover,"exact":sum(good.values()),"field_correct":field,"tp":tp,"fp":fp,"tn":tn,"fn":fn,"pair_count":len(complete_pairs),"both_correct":sum(all(good[x] for x in ids) for ids in complete_pairs),"missing_or_invalid":missing,"wrong":wrong,"unknown_prediction_ids":sorted(set(predictions)-set(good))}

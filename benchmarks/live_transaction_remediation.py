"""Read-only live regression for the deployed transaction-handling corrections."""
import json,urllib.request,pathlib
SALES="https://sales-agent.noetfield.com"
LEAD="https://lead-agent.noetfield.com"
def request(origin,path,data=None):
    req=urllib.request.Request(origin+path,data=None if data is None else json.dumps(data).encode(),headers={"Content-Type":"application/json","Accept":"application/json, text/event-stream","User-Agent":"Noetfield-Research-Audit"})
    with urllib.request.urlopen(req,timeout=20) as r:return json.load(r)
def call(origin,name,args):
    j=request(origin,"/mcp",{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":name,"arguments":args}})
    assert not j.get("error") and not j["result"].get("isError"),j
    return json.loads(j["result"]["content"][0]["text"])
cases=[
("ambiguous","Would you like to discuss rates?","CLARIFICATION"),
("mixed","We offer staff augmentation. We need your AI engineering services.","BUYER_OFFER"),
("buyer","We need an AI team for an app, our budget is $40,000.","BUYER_OFFER"),
("vendor","We offer staff augmentation. Interested in hiring our team?",None),
("channel","We have a customer who needs an app and will pay a 10% commission for a referral.","CLARIFICATION"),
("persian","ما به یک تیم هوش مصنوعی برای اپلیکیشن نیاز داریم.","BUYER_OFFER"),
("negated","We do not need your developers.","CLARIFICATION"),
("optout","Please unsubscribe.",None)]
receipt={"synthetic":True,"dispatch":False,"releases":{"sales":request(SALES,"/health")["release"],"lead":request(LEAD,"/health")["release"]},"rows":[]}
assert receipt["releases"]=={"sales":"398826c0178eff7b55f790a4536a16163954f5f3","lead":"9ea6942b31496ec6af2c46e2db85e13bf7a24296"}
for id,msg,kind in cases:
    r=call(SALES,"prepare_inquiry_reply",{"inquiry":{"reference":"synthetic-"+id,"message":msg},"offer":{"name":"AI engineering","scope":"Synthetic scope for test only","price_minor":10000,"currency":"CAD"},"sender":"Synthetic"})
    ok=(r.get("draft_kind")==kind and (r.get("draft") is None if kind is None else bool(r.get("draft"))) and r.get("dispatch_authorized") is False)
    if kind=="CLARIFICATION":ok=ok and "Proposed price" not in r["draft"]["body"]
    receipt["rows"].append({"id":id,"pass":ok,"output":r})
v=call(LEAD,"assess_opportunity",{"company":"Synthetic","workflow":"AI","impact":100,"fit":100,"urgency":100,"evidence":[{"url":"https://example.com/a","claim":"Synthetic reported problem"}],"counterevidence":[{"url":"https://example.com/b","claim":"Synthetic resolution"}]})
receipt["rows"].append({"id":"counterevidence","pass":v["counterevidence_status"]=="UNRESOLVED" and v["action_priority"] is None and v["qualified_revenue_opportunity"] is False,"output":v})
receipt["passed"]=sum(r["pass"] for r in receipt["rows"])
pathlib.Path("transaction-remediation-live.json").write_text(json.dumps(receipt,ensure_ascii=False,indent=2))
print("TRANSACTION_REMEDIATION "+json.dumps(receipt,ensure_ascii=False))
assert all(r["pass"] for r in receipt["rows"])

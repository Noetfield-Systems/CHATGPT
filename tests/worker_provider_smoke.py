"""Actual provider E2E with local Cloudflare Worker; synthetic cases, no external actions."""
import json,os,signal,subprocess,tempfile,time,urllib.request,urllib.error,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OWNER="synthetic-owner-local"
OUTCOME="synthetic-outcome-local"
BASE="http://127.0.0.1:8790"
def call(path,method="GET",body=None):
    req=urllib.request.Request(BASE+path,method=method,headers={"Authorization":"Bearer "+OWNER,"Content-Type":"application/json"},data=None if body is None else json.dumps(body).encode())
    try:
        with urllib.request.urlopen(req,timeout=40) as r:return r.status,json.load(r)
    except urllib.error.HTTPError as e:
        try:return e.code,json.load(e)
        except ValueError:return e.code,{"error":"NON_JSON_HTTP_ERROR"}
def stop(p):
    if p and p.poll() is None:
        os.killpg(p.pid,signal.SIGTERM)
        try:p.wait(timeout=8)
        except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
def main():
    key=os.environ.get("DEEPSEEK_API_KEY","")
    receipt={"provider":"deepseek","model":"deepseek-flash","synthetic":True,"local_worker":True,"commercial_actions":0,"billing_verified":False,"rows":[]}
    if not key:
        receipt["status"]="NOT_CONFIGURED"
        Path("economic-runtime-provider-receipt.json").write_text(json.dumps(receipt,indent=2))
        print("ECONOMIC_RUNTIME_PROVIDER "+json.dumps(receipt));return 1
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp);shutil.copytree(ROOT/"runtime",root/"runtime");shutil.copy2(ROOT/"wrangler.jsonc",root/"wrangler.jsonc")
        values={"OWNER_TOKEN":OWNER,"OUTCOME_TOKEN":OUTCOME,"DEEPSEEK_API_KEY":key,"DEEPSEEK_MODEL":"deepseek-flash"}
        vars=root/".dev.vars";vars.write_text("".join(k+"="+json.dumps(v)+"\n" for k,v in values.items()));vars.chmod(0o600)
        env={k:v for k,v in os.environ.items() if k!="DEEPSEEK_API_KEY"}
        p=None
        try:
            # Never print emulator output that might contain credential values.
            with open(root/"worker.log","w") as log:
                p=subprocess.Popen(["npx","--yes","wrangler@4.172.1","dev","--local","--ip","127.0.0.1","--port","8790","--persist-to",str(root/"state")],cwd=root,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
                for _ in range(180):
                    if p.poll() is not None:raise RuntimeError("WORKER_EXITED")
                    try:
                        s,h=call("/health")
                        if s==200 and "deepseek" in h["providers"]:break
                    except (OSError,ValueError):pass
                    time.sleep(.3)
                else:raise RuntimeError("WORKER_NOT_READY")
                status,_=call("/objective","PUT",{"expected_version":0,"principal":"Noetfield synthetic test","mode":"commercial","goal":"Collect lawful revenue; do not buy services we do not need.","do_not_engage":[]})
                if status!=200:raise RuntimeError("OBJECTIVE_WRITE_FAILED")
                for id,party,transcript,expected in [
                    ("vendor","Synthetic supplier","Supplier: We offer software development services for $27/hour. We do not outsource our own work. Founder: We have no procurement requirement and requested mutual commercial opportunities.","VENDOR_ONLY"),
                    ("buyer","Synthetic buyer","Acme procurement: We need Noetfield's AI engineering services for our funded project. Please send a fixed-price quote.","QUALIFIED_BUYER")
                ]:
                    body={"id":id,"objective_version":1,"counterparty":party,"transcript":transcript,"provider":"deepseek"}
                    status,data=call("/evaluate","POST",body)
                    row={"id":id,"status":status,"expected":expected,"classification":data.get("classification"),"evidence":data.get("evidence"),"inference":data.get("inference"),"error":data.get("error")}
                    if status==200:
                        row["readback_identical"]=call("/decisions/"+id)==(200,data)
                        row["replay_identical"]=call("/evaluate","POST",body)==(200,data)
                        row["pass"]=row["classification"]==expected and row["readback_identical"] and row["replay_identical"] and data.get("execution")=="RECOMMENDATION_ONLY" and (data.get("inference") or {}).get("provider")=="deepseek"
                    else:row["pass"]=False
                    receipt["rows"].append(row)
                receipt["status"]="PASS" if all(x["pass"] for x in receipt["rows"]) else "FAILED"
        except Exception as e:
            receipt.update(status="FAILED",error=type(e).__name__)
        finally:stop(p)
    Path("economic-runtime-provider-receipt.json").write_text(json.dumps(receipt,indent=2))
    print("ECONOMIC_RUNTIME_PROVIDER "+json.dumps(receipt))
    return 0 if receipt["status"]=="PASS" else 1
if __name__=="__main__":raise SystemExit(main())

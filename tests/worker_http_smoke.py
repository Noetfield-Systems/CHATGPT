"""Run a real local Cloudflare Worker + SQLite-backed Durable Object, restart and read back."""
import json,os,signal,subprocess,tempfile,time,urllib.request,urllib.error
from pathlib import Path
PORT=8789
BASE=f"http://127.0.0.1:{PORT}"
OWNER="local-e2e-owner-fixture"
OUTCOME="local-e2e-outcome-fixture"
def call(path,method="GET",data=None,token=OWNER):
    req=urllib.request.Request(BASE+path,method=method,data=None if data is None else json.dumps(data).encode(),headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req,timeout=10) as r:return r.status,json.load(r)
    except urllib.error.HTTPError as e:
        raw=e.read().decode("utf-8",errors="replace")
        try:return e.code,json.loads(raw)
        except ValueError:raise RuntimeError(f"HTTP {e.code} {path}: {raw[:800]}") from None
def start(persist,log):
    p=subprocess.Popen(["npx","--yes","wrangler@4.172.1","dev","--local","--ip","127.0.0.1","--port",str(PORT),"--persist-to",persist,"--var","OWNER_TOKEN:"+OWNER,"--var","OUTCOME_TOKEN:"+OUTCOME],stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
    for _ in range(180):
        if p.poll() is not None:raise RuntimeError("local Worker exited")
        try:
            if call("/health")[0]==200:return p
        except (OSError,ValueError):pass
        time.sleep(.3)
    stop(p);raise RuntimeError("local Worker did not start")
def stop(p):
    if p.poll() is None:
        os.killpg(p.pid,signal.SIGTERM)
        try:p.wait(timeout=8)
        except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
def main():
    with tempfile.TemporaryDirectory() as tmp:
        with open(Path(tmp)/"wrangler.log","w+") as log:
            p=None
            try:
                p=start(str(Path(tmp)/"storage"),log)
                assert call("/objective",token="incorrect")[0]==401
                obj={"expected_version":0,"principal":"Noetfield synthetic test","mode":"commercial","goal":"Collect lawful revenue","do_not_engage":[]}
                assert call("/objective","PUT",obj)[0]==200
                vendor="We offer development services for $27/hour."
                v={"id":"vendor-1","objective_version":1,"counterparty":"Synthetic vendor","transcript":vendor,"claims":[{"kind":"vendor","quote":vendor}]}
                status,decision=call("/evaluate","POST",v)
                assert status==200 and decision["classification"]=="VENDOR_ONLY" and not decision["revenue"]
                buyer="We need your AI engineering service. Please provide a fixed-price quote."
                b={"id":"buyer-1","objective_version":1,"counterparty":"Synthetic buyer","transcript":buyer,"claims":[{"kind":"buyer","quote":buyer}]}
                status,bdecision=call("/evaluate","POST",b)
                assert status==200 and bdecision["action"]=="PURSUE"
                event={"idempotency_key":"receipt-1","decision_id":"buyer-1","type":"SETTLED","receipt":"synthetic-local-receipt","source":"test-fixture","amount_minor":100,"currency":"CAD"}
                assert call("/outcomes","POST",event)[0]==403
                status,record=call("/outcomes","POST",event,OUTCOME)
                assert status==200
                assert call("/outcomes","POST",event,OUTCOME)==(200,record)
                assert call("/objective","PUT",{**obj,"expected_version":1,"do_not_engage":["Synthetic vendor"]})[0]==200
                stop(p);p=None
                p=start(str(Path(tmp)/"storage"),log)
                assert call("/objective")[1]["objective"]["version"]==2
                assert call("/decisions/vendor-1")== (200,decision)
                assert call("/decisions/buyer-1")== (200,bdecision)
                assert call("/outcomes/receipt-1")== (200,record)
                assert call("/evaluate","POST",{**v,"id":"stale"})[0]==409
                status,updated=call("/evaluate","POST",{**v,"id":"vendor-2","objective_version":2,"correction_of":"vendor-1"})
                assert status==200 and updated["classification"]=="RESTRICTED"
                print("LOCAL_CLOUDFLARE_E2E PASS: real Worker HTTP, DO persistence after restart, objective version, vendor/buyer separation, correction, outcome role and idempotency; synthetic receipts only")
            except Exception:
                log.flush();log.seek(0);print(log.read()[-6000:]);raise
            finally:
                if p:stop(p)
if __name__=="__main__":main()

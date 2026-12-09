import hashlib, io, json, os, pathlib, time, urllib.request, urllib.error, zipfile
import xml.etree.ElementTree as ET
from urllib.parse import urlparse
BASE="https://noetfield-chatgpt-research.vercel.app"
ROOT=pathlib.Path(".")
SHA=os.environ["GITHUB_SHA"]
KEY=hashlib.sha256((BASE+"|public-indexnow-v1").encode()).hexdigest()
def fetch(p, ua="Noetfield-public-research-check"):
    req=urllib.request.Request(BASE+p,headers={"User-Agent":ua,"Accept":"*/*"})
    with urllib.request.urlopen(req,timeout=20) as res:
        assert res.status==200,(p,res.status)
        return res.read(),dict(res.headers)
def get(p,ua="Noetfield-public-research-check"):
    return fetch(p,ua)[0]
for n in range(20):
    try:
        m=json.loads(get("/manifest.json"))
        if m["source_commit"]==SHA: break
    except (urllib.error.URLError, ValueError, KeyError): pass
    time.sleep(6)
else: raise AssertionError("Production has not converged to tested revision: "+SHA)
rows=m["files"]
assert len(rows)>=48
for f in rows:
    body=get(f["url"])
    assert body==ROOT.joinpath(f["path"]).read_bytes(),f["path"]
    assert hashlib.sha256(body).hexdigest()==f["sha256"],f["path"]
    if f["html"]:
        html=get(f["html"])
        assert b"<h1>" in html and b'application/ld+json' in html,f["path"]
        assert (BASE+f["html"]).encode() in html,f["path"]
z=get("/CHATGPT-research-review.zip")
assert hashlib.sha256(z).hexdigest()==get("/archive.sha256").decode().split()[0]
with zipfile.ZipFile(io.BytesIO(z)) as archive:
    for f in rows: assert archive.read(f["path"])==ROOT.joinpath(f["path"]).read_bytes(),f["path"]
full=get("/llms-full.txt")
for f in rows:
    if f["path"].endswith(".md"): assert ROOT.joinpath(f["path"]).read_bytes() in full,f["path"]
sitemap=ET.fromstring(get("/sitemap.xml"))
urls=[el.text for el in sitemap.findall("{*}url/{*}loc")]
assert BASE+"/" in urls
assert set(urls)=={BASE+"/"}|{BASE+f["html"] for f in rows if f["html"]}
robots=get("/robots.txt").decode()
assert "Allow: /" in robots and BASE+"/sitemap.xml" in robots
assert get("/"+KEY+".txt").decode()==KEY
for ua in ("Mozilla/5.0","Googlebot","bingbot","OAI-SearchBot","Claude-SearchBot","PerplexityBot"):
    assert b"Economic Intelligence" in get("/",ua),ua
    assert b"RESEARCHER-PACKET.md" in get("/llms.txt",ua),ua
receipt={"source_commit":SHA,"anonymous":True,"exact_files":len(rows),"archive_verified":True,"html_pages":len(urls),"crawler_user_agent_simulations":6,"indexnow":"not requested"}
if os.environ.get("SUBMIT_INDEXNOW")=="true":
    payload={"host":urlparse(BASE).hostname,"key":KEY,"keyLocation":BASE+"/"+KEY+".txt","urlList":urls}
    req=urllib.request.Request("https://api.indexnow.org/indexnow",data=json.dumps(payload).encode(),headers={"Content-Type":"application/json; charset=utf-8","User-Agent":"Noetfield-public-research-check"},method="POST")
    try:
        with urllib.request.urlopen(req,timeout=30) as res: status=res.status
    except urllib.error.HTTPError as e: status=e.code
    except urllib.error.URLError as e: status=0;receipt["indexnow_error"]=str(e.reason)
    receipt["indexnow"]={"http_status":status,"urls_submitted":len(urls),"accepted":status in (200,202)}
pathlib.Path("public-mirror-receipt.json").write_text(json.dumps(receipt,indent=2))
print("PUBLIC_MIRROR_E2E "+json.dumps(receipt))

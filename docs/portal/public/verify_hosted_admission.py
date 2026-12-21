"""Read-only anonymous commissioning acceptance. No cookies, tokens or writes.

This checks the intentional empty published edition during admission, not
future content inventory. Run before publisher admission. Never log HTML
or private preview response bodies.
"""
import json
import re
import ssl
import urllib.request
import urllib.error
import urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

ORIGIN = "https://bodyschema.org"
COLLECTIONS = ["/knowledge/", "/research/", "/publications/"]
DRAFT_PATHS = [
    "/knowledge/body-and-body-knowledge/",
    "/research/bs-rq-001/",
    "/knowledge/embodiment-change/",
    *["/research/bs-rq-001/exp-0"+str(i)+"/" for i in range(1,6)],
    "/knowledge/invalidation-and-adaptation/",
    "/knowledge/proprioception-and-ground-truth/",
    "/knowledge/what-is-a-robot-body-schema/",
]
PROTECTED = {
    "historical_draft_preview": "https://bodyschema-gin38og2f-equipecreative.vercel.app/",
    "safe_shell_preview": "https://bodyschema-ng5h80iaq-equipecreative.vercel.app/",
    "generated_production_url": "https://bodyschema-lye2thkb5-equipecreative.vercel.app/",
}
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

opener = urllib.request.build_opener(NoRedirect(),urllib.request.HTTPSHandler(context=ssl.create_default_context()))
def get(url, read_body=True):
    req=urllib.request.Request(url,headers={"Accept":"text/html, application/xml, text/plain","User-Agent":"BodySchema-public-acceptance/1.0","Cache-Control":"no-cache"})
    try:
        r=opener.open(req,timeout=12)
    except urllib.error.HTTPError as error:
        r=error
    with r:
        # Never read bodies for protected preview checks; do not emit response body.
        body=r.read(4*1024*1024+1) if read_body else b""
        if len(body)>4*1024*1024:raise ValueError("response size limit")
        return r.status,r.headers,body.decode("utf-8","replace")
def robots_tokens(value):
    return set(re.split(r"[\s,]+", (value or "").lower()))
def index_follow(value):
    t=robots_tokens(value)
    return "index" in t and "follow" in t and not t.intersection({"noindex","nofollow","none"})
def canonical(body,url):
    return ('rel="canonical" href="'+url+'"') in body or ('href="'+url+'" rel="canonical"') in body
def no_store(headers):
    return "no-store" in robots_tokens(headers.get("Cache-Control"))
def indexed_html(headers,body):
    m=re.search(r'<meta\b[^>]*name="robots"[^>]*content="([^"]*)"[^>]*>',body,re.I)
    return bool(m and index_follow(m.group(1)) and not robots_tokens(headers.get("X-Robots-Tag")).intersection({"noindex","nofollow","none"}))
def scope(headers,status):
    return headers.get("X-Editorial-Site")=="bodyschema" and headers.get("X-Editorial-Status")==status
def check_home():
    status,h,b=get(ORIGIN+"/")
    return status==200 and canonical(b,ORIGIN+"/") and indexed_html(h,b) and "Body knowledge in robotics." in b and "EDITORIAL DRAFTS" not in b and all(('href="'+p+'"') in b for p in COLLECTIONS),status
def check_collection(path):
    status,h,b=get(ORIGIN+path)
    return status==200 and scope(h,"list") and index_follow(h.get("X-Robots-Tag")) and canonical(b,ORIGIN+path) and indexed_html(h,b) and no_store(h) and "No publications are currently released." in b and all((ORIGIN+p) not in b for p in DRAFT_PATHS),status
def check_absent(path):
    status,h,b=get(ORIGIN+path)
    return status==404 and scope(h,"absent") and "noindex" in robots_tokens(h.get("X-Robots-Tag")) and no_store(h) and "data-reading-edition" not in b,status
def check_sitemap():
    status,h,b=get(ORIGIN+"/sitemap.xml")
    urls=set(x.text for x in ET.fromstring(b).findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc"))
    return status==200 and scope(h,"sitemap") and "xml" in (h.get("Content-Type") or "") and no_store(h) and urls=={ORIGIN+p for p in ["/",*COLLECTIONS]},status
def check_robots():
    status,h,b=get(ORIGIN+"/robots.txt")
    return status==200 and "Sitemap: "+ORIGIN+"/sitemap.xml" in b and not re.search(r"^Disallow:\s*/\s*$",b,re.M),status
def check_protected(url):
    status,h,_=get(url,False)
    loc=urllib.parse.urlsplit(h.get("Location",""))
    redirect_auth=status in (301,302,303,307,308) and loc.scheme=="https" and loc.hostname in ("vercel.com","sso.vercel.com")
    return status in (401,403) or redirect_auth,status
def check_paky():
    url="https://paky.dev/research/when-is-an-experience-worth-remembering/"
    status,h,b=get(url)
    return status==200 and h.get("X-Editorial-Site")=="paky" and h.get("X-Editorial-Status")=="published" and h.get("X-Editorial-Version")=="091b4f9e-8902-4bda-80ec-0c1a18cb515f" and canonical(b,url) and indexed_html(h,b) and index_follow(h.get("X-Robots-Tag")) and no_store(h) and len(re.findall(r"<math(?:\s|>)",b))==29,status
jobs=[("home",check_home),("sitemap",check_sitemap),("robots",check_robots),("paky_unchanged",check_paky)]
jobs += [("collection:"+p,lambda p=p:check_collection(p)) for p in COLLECTIONS]
jobs += [("draft_absent:"+p,lambda p=p:check_absent(p)) for p in DRAFT_PATHS]
jobs += [("unknown_absent",lambda:check_absent("/research/eco-cms-04b1-absent-fixture/"))]
jobs += [(name,lambda url=url:check_protected(url)) for name,url in PROTECTED.items()]
def run(job):
    name,fn=job
    try:
        ok,status=fn()
        return {"name":name,"pass":bool(ok),"status":status}
    except Exception as e:
        return {"name":name,"pass":False,"error":type(e).__name__}
with ThreadPoolExecutor(max_workers=6) as pool:
    checks=list(pool.map(run,jobs))
passed=sum(x["pass"] for x in checks)
print(json.dumps({"result":"PASS" if passed==len(checks) else "HOLD","passed":passed,"total":len(checks),"checks":checks},separators=(",",":")))
raise SystemExit(0 if passed==len(checks) else 1)

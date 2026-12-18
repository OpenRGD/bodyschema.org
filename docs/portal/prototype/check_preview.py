"""Verify the bounded local preview output, without hosting or network."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
from collections import Counter
import argparse,hashlib,json

def need(ok,message):
    if not ok: raise ValueError(message)

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags=Counter();self.ids=[];self.links=[];self.assets=[];self.meta={};self.figure_ids=[]
        self.title="";self.in_title=False;self.in_head=False;self.head_titles=0
    def handle_starttag(self,tag,attrs):
        self.tags[tag]+=1
        a=dict(attrs)
        if "id" in a: self.ids.append(a["id"])
        if tag=="a" and "href" in a:self.links.append(a["href"])
        if tag=="link":
            need(a.get("rel")=="stylesheet","unexpected link relation")
            self.assets.append(a["href"])
        if tag=="meta" and "name" in a:self.meta[a["name"]]=a.get("content")
        if tag=="head":self.in_head=True
        if tag=="title" and self.in_head:self.in_title=True;self.head_titles+=1
        if tag=="figure" and a.get("id","").startswith("fig-"):self.figure_ids.append(a["id"])
        need(tag not in ("script","form","iframe","object","embed","input","button"),"unexpected active surface "+tag)
        need(not any(k.startswith("on") for k in a),"event handler")
        need("src" not in a,"external or unexpected source asset")
    def handle_endtag(self,tag):
        if tag=="title":self.in_title=False
        if tag=="head":self.in_head=False
    def handle_data(self,data):
        if self.in_title:self.title+=data

def main(root):
    root=root.resolve()
    receipt=json.loads((root/"preview-receipt.json").read_bytes())
    need(receipt["status"]=="LOCAL_DESIGN_PREVIEW_ONLY" and receipt["public_release_approved"] is False
         and receipt["cms_mutated"] is False,"unexpected release")
    expected={x["file"]:x for x in receipt["pages"]}
    need(len(expected)==16,"page inventory")
    actual={p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
    need(actual==set(expected)|{"assets/atlas.css","preview-receipt.json"},"unexpected output inventory")
    pages={};titles=set();figs=[]
    for name,p in expected.items():
        raw=(root/name).read_bytes()
        need(hashlib.sha256(raw).hexdigest()==p["sha256"],"page byte hash")
        parser=Page();parser.feed(raw.decode("utf-8"));parser.close()
        need(parser.tags["h1"]==1 and parser.tags["main"]==1 and parser.head_titles==1
             and parser.tags["nav"]>=2 and len(parser.ids)==len(set(parser.ids)),"landmark/heading/id inventory "+name)
        need(parser.meta.get("robots")=="noindex,nofollow,noarchive"
             and parser.meta.get("description") and parser.title not in titles,"metadata "+name)
        need(b"DESIGN PREVIEW" in raw and b"NOT RELEASED" in raw,"draft label")
        need("main-content" in parser.ids and "#main-content" in parser.links,"skip target")
        need(len(parser.assets)==1,"stylesheet inventory")
        titles.add(parser.title);pages[name]=parser;figs+=parser.figure_ids
    need(len(figs)==len(set(figs))==receipt["figure_count"]==7,"figure inventory")
    local=external=anchors=0
    for name,p in pages.items():
        for target in p.links+p.assets:
            u=urlsplit(target)
            if u.scheme or u.netloc:
                need(u.scheme=="https" and bool(u.netloc) and target not in p.assets,"external asset or unsafe link")
                external+=1;continue
            need(not u.query and not u.path.startswith("/"),"unexpected path")
            target_path=(root/name).parent/unquote(u.path) if u.path else root/name
            target_path=target_path.resolve()
            need(target_path.is_relative_to(root) and target_path.is_file(),"missing local target "+name+" "+target)
            local+=1
            if u.fragment:
                key=target_path.relative_to(root).as_posix()
                need(key in pages and unquote(u.fragment) in pages[key].ids,"missing anchor")
                anchors+=1
    print("BS_PORTAL_CHECK "+json.dumps({"pages":len(pages),"figures":len(figs),"local_links_and_assets":local,
         "fragment_targets":anchors,"external_https_links":external,"no_active_runtime":True,"noindex":True,
         "public_release_approved":False,"status":"PASS"}))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,required=True)
    main(p.parse_args().root)

"""BS-PUBLIC-01A: local-only editorial preview, not production publication.

Render exact draft blobs. Output contains only 16 HTML documents, stylesheet
and a small local preview receipt. No CMS, database, network acquisition,
hosting configuration, analytics, credentials, raw archives or write service.
"""
from pathlib import Path, PurePosixPath
from html import escape as h
import argparse, hashlib, json, posixpath, re
from urllib.parse import urlsplit, quote
from markdown_it import MarkdownIt
from figures import make_figure

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
SOURCE_HEAD="9c746bed5a945f51f6c1a025738ab38049436b62"
MANIFEST=ROOT/"docs/editorial/BS-04A-content-manifest.json"
MANIFEST_BLOB="c82c846f384082ab0aec573c3186466634132244"
REPO="https://github.com/OpenRGD/bodyschema.org"
NAV=("HOME","KNOWLEDGE","RESEARCH","METHODOLOGY","ABOUT")
LABELS=dict(zip(NAV,("Home","Knowledge","Research","Methodology","About")))
INSERT={"BS-E02":"one-joint-several-statements","BS-E04":"an-example-from-the-bodyschema-exploratory-corpus",
        "EXP-01":"missing-information-and-the-cost-of-abstention","EXP-02":"observational-alias",
        "EXP-03":"challenge-outcomes","EXP-04":"challenge-outcomes",
        "EXP-05":"challenges-when-declared-robustness-fails"}
MATH={
r"\operatorname{Var}(Y-X)=\operatorname{Var}(Y)+\operatorname{Var}(X)-2\operatorname{Cov}(X,Y).":
"Var(Y − X) = Var(Y) + Var(X) − 2 Cov(X,Y).",
r"z=y+c,\qquad w=y+c,\qquad t=y+\lambda c.":
"z = y + c, w = y + c, t = y + λc.",
r"y=\frac{t-\lambda z}{1-\lambda}.":
"y = (t − λz) / (1 − λ)."
}

def need(condition, reason):
    if not condition: raise ValueError(reason)

def git_blob(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()

def verified(ref):
    path=(ROOT/ref["path"]).resolve()
    need(path.is_relative_to(ROOT.resolve()) and path.is_file(),"source path outside repository")
    raw=path.read_bytes()
    need(git_blob(raw)==ref["git_blob_sha1"],"source drift: "+ref["path"])
    return raw

def output_path(page):
    route=page["route_candidate"]
    need(re.fullmatch(r"/(?:[a-z0-9-]+/)*",route) is not None,"unexpected route")
    return PurePosixPath(route.strip("/"))/"index.html"

def relative(page,target):
    return posixpath.relpath(str(target),str(output_path(page).parent))

def section(page):
    return "KNOWLEDGE" if page["route_candidate"].startswith("/knowledge/") else (
           "RESEARCH" if page["route_candidate"].startswith("/research/") else page["id"])

def url_to(page,target):
    return relative(page,output_path(target))

def source_url(path):
    return REPO+"/blob/"+SOURCE_HEAD+"/"+quote(path,safe="/")

def slug(s):
    return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")

def link_for(page,href,by_source):
    u=urlsplit(href)
    if u.scheme or u.netloc:
        need(u.scheme=="https" and bool(u.netloc),"non-HTTPS external link")
        return href
    if not u.path:
        need(bool(u.fragment),"empty link")
        return href
    need(not u.query and not u.path.startswith("/"),"unexpected source link")
    p=posixpath.normpath(posixpath.join(posixpath.dirname(page["source"]["path"]),u.path))
    need(not p.startswith("../") and (ROOT/p).is_file(),"missing or out-of-scope link "+p)
    if p in by_source: return url_to(page,by_source[p])+("#"+u.fragment if u.fragment else "")
    need(p.startswith(("docs/editorial/","researches/")) or p=="RESEARCH-SCOPE.md","source link not in approved preview boundary")
    return source_url(p)+("#"+u.fragment if u.fragment else "")

def render_body(page, raw, by_source, figure):
    # H1 and draft-status blockquote are represented by the common header.
    lines=raw.splitlines()
    need(lines[0]=="# "+page["title"] and lines[2].startswith("> Editorial draft"),"draft heading/status drift")
    body="\n".join(lines[4:])
    equations=[]
    def math(m):
        key=m.group(1).strip()
        need(key in MATH,"unrecognized display equation")
        equations.append(MATH[key]);return "\n\nBSEQMARKER"+str(len(equations)-1)+"END\n\n"
    body=re.sub(r"\$\$\s*\n(.*?)\n\s*\$\$",math,body,flags=re.S)
    md=MarkdownIt("commonmark",{"html":False,"linkify":False}).enable("table")
    tokens=md.parse(body)
    headings=[]; seen=set()
    for i,token in enumerate(tokens):
        if token.type=="heading_open":
            title=tokens[i+1].content
            anchor=slug(title)
            need(bool(anchor) and anchor not in seen,"duplicate heading anchor")
            seen.add(anchor);token.attrSet("id",anchor)
            headings.append((int(token.tag[1]),anchor,title))
        for child in token.children or []:
            if child.type=="link_open":
                child.attrSet("href",link_for(page,child.attrGet("href"),by_source))
    rendered=md.renderer.render(tokens,md.options,{})
    for i,value in enumerate(equations):
        rendered=rendered.replace(f"<p>BSEQMARKER{i}END</p>",f'<div class="equation" role="math">{h(value)}</div>')
    need("BSEQMARKER" not in rendered and "$$" not in rendered,"math conversion failed")
    rendered=rendered.replace("<table>","<div class=\"table-scroll\" role=\"region\" aria-label=\"Scrollable data table\" tabindex=\"0\"><table>").replace("</table>","</table></div>").replace("<th>","<th scope=\"col\">")
    if figure:
        anchor=INSERT[page["id"]]
        marker='<h2 id="'+anchor+'">'
        need(rendered.count(marker)==1,"figure insertion anchor mismatch: "+page["id"])
        rendered=rendered.replace(marker,figure+marker,1)
    return rendered,headings

def index_list(page,pages):
    return '<ol class="index-list">'+''.join(
        f'<li><a href="{h(url_to(page,p))}"><span class="index-number">{h(p["id"])}</span>'
        f'<span><strong>{h(p["title"])}</strong><span class="desc">{h(p["description"])}</span></span></a></li>'
        for p in pages)+'</ol>'

def header(page,by_id):
    current=section(page)
    nav=''.join(f'<a href="{h(url_to(page,by_id[k]))}"'
                +(' aria-current="page"' if page["id"]==k else ' class="current"' if current==k else '')
                +'>'+LABELS[k]+'</a>' for k in NAV)
    return ('<a class="skip" href="#main-content">Skip to content</a>'
            '<div class="preview-band"><div class="shell"><span>DESIGN PREVIEW · EDITORIAL DRAFTS · NOT RELEASED</span>'
            '<span>BodySchema / 01 · 18 Dec 2026</span></div></div>'
            '<header class="masthead"><div class="shell"><div>'
            f'<a class="brand" href="{h(url_to(page,by_id["HOME"]))}">BodySchema<small>.org</small></a>'
            '<span class="tagline">Robotic body knowledge research</span></div>'
            '<nav class="primary" aria-label="Primary">'+nav+'</nav></div></header>')

def footer(page,by_id):
    links=''.join(f'<a href="{h(url_to(page,by_id[k]))}">{LABELS[k]}</a>' for k in ("METHODOLOGY","ABOUT"))
    return ('<footer><div class="shell footer-flex"><div><div class="label">BodySchema.org / 01</div>'
            '<p class="footnote">Italia Robotica / OpenRGD · Editorial design preview, not an approved publication.<br>'
            'Synthetic exploratory research; independent review and physical validation outstanding.</p></div>'
            '<div class="footer-links">'+links+f'<a href="{REPO}">Source repository ↗</a></div></div></footer>')

def layout(page,body,headings,by_id,plate):
    status=('Editorial draft. Synthetic exploratory research; not independently reviewed or physically validated.'
            if section(page)=="RESEARCH" else "Editorial draft for visual review. Attribution, rights and release pending.")
    if page["id"]=="HOME":
        lead=('<p><strong>BodySchema.org explores robotic body representation, perception and adaptation through the lens of evidence-grounded knowledge.</strong></p>')
        need(body.count(lead)==1,"home lead mismatch")
        body=body.replace(lead,"",1)
        hero=('<section class="hero"><div><div class="kicker">Research atlas / Introduction</div>'
              f'<h1>{h(page["title"])}.</h1><p class="lead">BodySchema.org explores robotic body representation, perception and adaptation through the lens of evidence-grounded knowledge.</p>'
              '<div class="action-links">'
              f'<a class="primary-action" href="{h(url_to(page,by_id["KNOWLEDGE"]))}">Explore the field →</a>'
              f'<a href="{h(url_to(page,by_id["RESEARCH"]))}">Read the research →</a></div></div>'
              '<figure class="atlas-plate">'+plate+'<figcaption>Plate 01 — Illustrative kinematic representation. Not a physical experiment.</figcaption></figure></section>')
        facts=('<dl class="facts"><div><dd>5</dd><dt>Exploratory studies</dt></div><div><dd>629</dd><dt>Constructed blocks</dt></div>'
               '<div><dd>5,016 / 5,032</dd><dt>Available / scheduled synthetic references</dt></div></dl>')
        indexes=('<section class="front-index" aria-label="Reading paths"><div><div class="kicker">01 / Knowledge</div>'
                 '<h2>Understand the body schema.</h2>'+index_list(page,[by_id[f"BS-E0{i}"] for i in range(1,6)])+'</div>'
                 '<div><div class="kicker">02 / Research</div><h2>Examine the evidence.</h2>'+
                 index_list(page,[by_id[f"EXP-0{i}"] for i in range(1,6)])+'</div></section>')
        return ('<main id="main-content" class="shell">'+hero+facts+
                '<p class="status-line">Exploratory computational research. Counts are an inventory, not pooled measurements; independent review and physical validation remain outstanding.</p>'+
                indexes+'<div class="article-grid">'+sidebar(page,headings,by_id)+'<article class="article">'+body+'</article></div></main>')
    crumb=f'<a href="{h(url_to(page,by_id["HOME"]))}">Home</a><span aria-hidden="true">/</span>'
    sec=section(page)
    if sec!=page["id"]:
        crumb+=f'<a href="{h(url_to(page,by_id[sec]))}">{LABELS[sec]}</a><span aria-hidden="true">/</span>'
        if page["id"].startswith("EXP-"):
            crumb+=f'<a href="{h(url_to(page,by_id["BS-E06"]))}">BS-RQ-001</a><span aria-hidden="true">/</span>'
    crumb+=f'<span aria-current="page">{h(page["id"])}</span>'
    head=('<nav class="crumbs" aria-label="Breadcrumb">'+crumb+'</nav><div class="article-head">'
          f'<div class="kicker">{h(page["id"])} / {h(page["content_type"])}</div><h1>{h(page["title"])}</h1>'
          f'<p class="lead">{h(page["description"])}</p><p class="status-line">{h(status)}</p></div>')
    return '<main id="main-content" class="shell">'+head+'<div class="article-grid">'+sidebar(page,headings,by_id)+'<article class="article">'+body+'</article></div></main>'

def sidebar(page,headings,by_id):
    toc=''.join(f'<li><a class="{"subhead" if level==3 else ""}" href="#{h(anchor)}">{h(title)}</a></li>'
                for level,anchor,title in headings)
    return ('<aside class="aside"><nav aria-label="On this page"><div class="label">On this page</div><ul>'+toc+
            '</ul></nav><div class="meta"><div class="label">Edition / 01</div>'
            f'<p>{h(page["content_type"])}</p><a href="{h(source_url(page["source"]["path"]))}">Exact editorial source ↗</a>'
            f'<a href="{h(url_to(page,by_id["METHODOLOGY"]))}">Evidence &amp; methodology</a>'
            '<p>Draft status, not publication date.</p></div></aside>')

def build(out):
    raw=MANIFEST.read_bytes()
    need(git_blob(raw)==MANIFEST_BLOB,"editorial manifest drift")
    manifest=json.loads(raw)
    need(manifest["delivery"]["publish"] is False and manifest["delivery"]["cms_admission"]=="HOLD","unexpected publication state")
    pages=manifest["pages"];need(len(pages)==16 and len(manifest["figure_briefs"])==7,"page/figure inventory")
    by_id={p["id"]:p for p in pages};by_source={p["source"]["path"]:p for p in pages}
    need(len(by_id)==len(by_source)==len({output_path(p) for p in pages})==16,"duplicate routes")
    for p in pages:
        need(p["release_approved"] is False and p["editorial_state"]=="INTERNALLY_CHECKED_DRAFT","unexpected draft state")
        verified(p["source"])
        for ref in p["source_references"]: verified(ref)
    for f in manifest["figure_briefs"]:
        for ref in f["source_paths"]: verified(ref)
    # No force, no overwriting, no writes outside a new output directory.
    need(not out.exists(),"output directory already exists")
    out.mkdir(parents=True)
    (out/"assets").mkdir()
    (out/"assets/atlas.css").write_bytes((HERE/"atlas.css").read_bytes())
    plate=(HERE/"plate-01.svg").read_text(encoding="utf-8")
    specs={f["page"]:f for f in manifest["figure_briefs"]}
    generated=[]
    for p in pages:
        page_out=output_path(p); dest=out/page_out;dest.parent.mkdir(parents=True,exist_ok=True)
        figure=make_figure(specs[p["id"]],lambda ref:json.loads(verified(ref))) if p["id"] in specs else ""
        body,headings=render_body(p,verified(p["source"]).decode("utf-8"),by_source,figure)
        title=p["title"]+" | BodySchema.org — design preview"
        doc=('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
             '<meta name="viewport" content="width=device-width, initial-scale=1">'
             '<meta name="robots" content="noindex,nofollow,noarchive">'
             '<meta name="referrer" content="no-referrer">'
             '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'self\' \'unsafe-inline\'; img-src \'self\' data:; base-uri \'none\'; form-action \'none\'">'
             f'<title>{h(title)}</title><meta name="description" content="{h(p["description"])}">'
             f'<link rel="stylesheet" href="{h(relative(p,"assets/atlas.css"))}"></head><body>'+
             header(p,by_id)+layout(p,body,headings,by_id,plate)+footer(p,by_id)+'</body></html>\n')
        dest.write_text(doc,encoding="utf-8")
        generated.append({"id":p["id"],"candidate_route":p["route_candidate"],"file":str(page_out),
                          "source_blob":p["source"]["git_blob_sha1"],"sha256":hashlib.sha256(dest.read_bytes()).hexdigest()})
    receipt={"status":"LOCAL_DESIGN_PREVIEW_ONLY","source_head":SOURCE_HEAD,"manifest_blob":MANIFEST_BLOB,
             "pages":generated,"figure_count":len(specs),"public_release_approved":False,"cms_mutated":False}
    (out/"preview-receipt.json").write_text(json.dumps(receipt,indent=2)+"\n",encoding="utf-8")
    print("BS_PORTAL_PREVIEW "+json.dumps({"pages":len(generated),"figures":len(specs),"source_head":SOURCE_HEAD,"public_release_approved":False}))

if __name__=="__main__":
    cli=argparse.ArgumentParser(description="Build local-only BodySchema design preview")
    cli.add_argument("--output",required=True,type=Path)
    build(cli.parse_args().output.resolve())

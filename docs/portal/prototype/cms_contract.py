"""Pure consumer-side checks for the observed shared CMS detail envelope.

Not an authentication mechanism or operational CMS client. Only use after
owner admission, via the approved server-side delivery boundary. No network,
credentials, draft fallback, mutation or database authority in this module.
"""
from uuid import UUID
from urllib.parse import urlsplit
from datetime import datetime
import re

SITE="bodyschema"
DOMAIN="bodyschema.org"

class ProjectionDenied(ValueError):
    pass

def need(ok):
    if not ok:
        raise ProjectionDenied("CMS_DETAIL_NOT_ADMITTED")

def valid_uuid(value):
    try:
        return type(value) is str and str(UUID(value))==value
    except (ValueError,TypeError,AttributeError):
        return False

def https_url(value):
    if type(value) is not str or len(value)>2048 or any(ord(c)<33 for c in value):
        return False
    try:
        u=urlsplit(value)
        return u.scheme=="https" and bool(u.hostname) and u.username is None and u.password is None
    except ValueError:
        return False

def date(value):
    try:
        return type(value) is str and datetime.fromisoformat(value.replace("Z","+00:00")).tzinfo is not None
    except (ValueError,TypeError,AttributeError):
        return False

def detail(envelope, route):
    """Return bounded values for an exact admitted route/version; fail closed.

    The caller must receive the envelope from the owner-approved transport
    and the route from the owner-approved edition, never from a browser.
    Validation of a synthetic JSON object does not prove authenticity.
    """
    need(type(route) is dict and route.get("delivery_role")=="CMS_POST_CANDIDATE"
         and route.get("editorial_approved") is True and route.get("release_approved") is True
         and valid_uuid(route.get("cms_published_version_id")))
    path=route.get("route")
    slug=route.get("cms_slug_candidate")
    need(type(path) is str and re.fullmatch(r"/(?:[a-z0-9-]+/)+",path)
         and type(slug) is str and len(slug)<=120 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",slug))
    need(type(envelope) is dict and set(envelope)=={"authorized","data"}
         and envelope["authorized"] is True and type(envelope["data"]) is dict)
    d=envelope["data"]
    need(d.get("schema_version")=="1.0" and d.get("site_code")==SITE and d.get("domain")==DOMAIN
         and d.get("content_type")=="post" and d.get("slug")==slug and d.get("language")=="en"
         and d.get("version_id")==route["cms_published_version_id"]
         and type(d.get("version_no")) is int and d["version_no"]>0
         and d.get("canonical_url")=="https://"+DOMAIN+path
         and type(d.get("title")) is str and 0<len(d["title"].strip())<=300
         and type(d.get("author")) is str and 0<len(d["author"].strip())<=300
         and date(d.get("published_at")) and date(d.get("updated_at"))
         and all(type(d.get(k)) is bool for k in ("listed","featured","robots_index","robots_follow")))
    body=d.get("body")
    need(type(body) is dict and set(body)=={"format","markdown"} and body["format"]=="markdown_v1"
         and type(body["markdown"]) is str and 0<len(body["markdown"].strip())<=100000)
    sources=d.get("sources");links=d.get("internal_links")
    need(type(sources) is list and len(sources)<=200 and type(links) is list and len(links)<=200)
    for s in sources:
        need(type(s) is dict and type(s.get("title")) is str and https_url(s.get("url")))
    for link in links:
        need(type(link) is dict and type(link.get("label")) is str and type(link.get("path")) is str
             and re.fullmatch(r"/(?:[a-z0-9-]+/)*",link["path"]))
    # Never copy arbitrary response fields, trust HTML or make a fallback.
    return {"route":path,"title":d["title"],"author":d["author"],"version_id":d["version_id"],
            "markdown":body["markdown"],"sources":[{"title":s["title"],"url":s["url"]} for s in sources],
            "internal_links":[{"label":x["label"],"path":x["path"]} for x in links],
            "published_at":d["published_at"],"updated_at":d["updated_at"],
            "robots_index":d["robots_index"],"robots_follow":d["robots_follow"]}

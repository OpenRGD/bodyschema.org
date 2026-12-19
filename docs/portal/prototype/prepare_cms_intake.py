"""Prepare the first BodySchema draft intake for the existing CMS editor.

Offline, source-bound data only. No requests, credentials, registration,
publication or CMS ID generation. The existing editor must supply the actual
current version after authenticated create/readback before save.
"""
import argparse
import hashlib
import json
import posixpath
import re
from pathlib import Path
from urllib.parse import quote, urlsplit

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = "docs/editorial/BS-04A-content-manifest.json"
CROSSWALK = "docs/portal/BS-PUBLIC-01B-cms-admission.json"
MANIFEST_BLOB = "c82c846f384082ab0aec573c3186466634132244"
CROSSWALK_BLOB = "869ed1fae5de0d92fec5f29a374de4d1d5d2ede9"
SOURCE_HEAD = "9c746bed5a945f51f6c1a025738ab38049436b62"
GIT_URL = "https://github.com/OpenRGD/bodyschema.org/blob/" + SOURCE_HEAD + "/"
POST_IDS = [f"BS-E{i:02}" for i in range(1, 7)] + [f"EXP-{i:02}" for i in range(1, 6)]
STRUCTURAL_IDS = ["HOME", "KNOWLEDGE", "RESEARCH", "METHODOLOGY", "ABOUT"]
REL_LINK = re.compile(r"(?<=\]\()((?:\.\./)*[A-Za-z0-9][A-Za-z0-9._/-]*\.(?:md|json)(?:#[A-Za-z0-9_-]+)?)(?=\))")
MD = MarkdownIt("commonmark", {"html": False, "linkify": False}).enable("table")


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def read_verified(root, path, digest):
    target = (root / path).resolve()
    need(target.is_relative_to(root.resolve()) and target.is_file(), "missing or foreign source: " + path)
    raw = target.read_bytes()
    need(blob(raw) == digest, "source drift: " + path)
    return raw


def hrefs(markdown):
    return [child.attrGet("href") for token in MD.parse(markdown)
            for child in token.children or [] if child.type == "link_open"]


def resolve_link(root, source, href):
    u = urlsplit(href)
    if u.scheme or u.netloc:
        need(u.scheme == "https" and bool(u.hostname) and u.username is None
             and u.password is None, "unsafe external link")
        return href
    if not u.path:
        need(bool(u.fragment) and not u.query, "empty link")
        return href
    need(not u.query and not u.path.startswith("/"), "unexpected link")
    target = posixpath.normpath(posixpath.join(posixpath.dirname(source), u.path))
    need(target.startswith(("docs/editorial/", "researches/")) or target == "RESEARCH-SCOPE.md",
         "link outside editorial evidence")
    path = (root / target).resolve()
    need(path.is_relative_to(root.resolve()) and path.is_file(), "missing link target: " + target)
    return GIT_URL + quote(target, safe="/") + ("#" + u.fragment if u.fragment else "")


def portable_body(root, source, text):
    # Preserve the title, editorial status, prose, equations, tables and external
    # references. Only relative Markdown destinations are rewritten, to the
    # existing pinned Git edition; no unapproved portal routes are activated.
    before = hrefs(text)
    expected = [resolve_link(root, source, link) for link in before]
    body, count = REL_LINK.subn(lambda m: resolve_link(root, source, m.group(1)), text)
    need(hrefs(body) == expected and count == sum(a != b for a, b in zip(before, expected)),
         "unrecognized or non-link Markdown rewrite")
    return body, count


def prepare(root=ROOT):
    manifest = json.loads(read_verified(root, MANIFEST, MANIFEST_BLOB))
    crosswalk = json.loads(read_verified(root, CROSSWALK, CROSSWALK_BLOB))
    need(crosswalk["status"] == "HOLD_OWNER_ADMISSION" and crosswalk["site"]["code"] == "bodyschema"
         and crosswalk["site"]["domain"] == "bodyschema.org" and crosswalk["site"]["language"] == "en"
         and crosswalk["source"]["commit"] == SOURCE_HEAD and crosswalk["source"]["manifest_blob"] == MANIFEST_BLOB,
         "unexpected admission identity")
    need(manifest["delivery"]["publish"] is False and manifest["delivery"]["cms_admission"] == "HOLD",
         "unexpected editorial state")
    pages = {p["id"]: p for p in manifest["pages"]}
    routes = {r["id"]: r for r in crosswalk["routes"]}
    need(len(pages) == len(manifest["pages"]) == len(routes) == len(crosswalk["routes"]) == 16
         and set(pages) == set(routes) == set(POST_IDS + STRUCTURAL_IDS), "page inventory mismatch")
    need(len({r["route"] for r in routes.values()}) == 16, "duplicate route")
    posts, structural = [], []
    for pid in POST_IDS + STRUCTURAL_IDS:
        p, r = pages[pid], routes[pid]
        need(p["source"] == r["source"] and p["title"] == r["title"]
             and p["route_candidate"] == r["route"] and p["language"] == r["language"] == "en"
             and p["editorial_state"] == "INTERNALLY_CHECKED_DRAFT"
             and p["release_approved"] is r["editorial_approved"] is r["release_approved"] is False
             and p["independent_scientific_review"] is p["physical_validation"] is False
             and all(r[k] is None for k in ("cms_content_id", "cms_publication_id", "cms_published_version_id")),
             "route or editorial state mismatch: " + pid)
        src = p["source"]
        text = read_verified(root, src["path"], src["git_blob_sha1"]).decode("utf-8")
        lines = text.splitlines()
        need(lines[0] == "# " + p["title"] and lines[2].startswith("> Editorial draft"), "draft heading/status drift")
        meta = {"id": pid, "route_candidate": r["route"], "source": src}
        if pid in STRUCTURAL_IDS:
            need(r["delivery_role"] == "STRUCTURAL_PAGE_PENDING_APPROVED_SOURCE" and r["cms_slug_candidate"] is None,
                 "structural page entered post intake")
            structural.append(meta)
            continue
        slug = r["cms_slug_candidate"]
        title = p["title"]
        need(r["delivery_role"] == "CMS_POST_CANDIDATE" and isinstance(slug, str)
             and len(slug) <= 120 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug)
             and 2 <= len(title) <= 300 and title.strip() == title, "invalid draft identity")
        body, count = portable_body(root, src["path"], text)
        need(len(body.encode("utf-16-le")) // 2 <= 250000, "editor draft size limit")
        posts.append({**meta, "create_fields": {"content_type": "post", "title": title, "slug": slug},
                      "save_fields": {"title": title, "slug": slug, "body_markdown": body,
                                      "cover_asset_id": None, "internal_links": [],
                                      "publication": {"slug": slug, "canonical_url": None, "featured": False,
                                                      "listed": False, "robots_index": False, "robots_follow": False}},
                      "body_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
                      "rewritten_relative_links": count})
    need(len({p["create_fields"]["slug"] for p in posts}) == 11, "duplicate post slug")
    return {"site_code": "bodyschema", "domain_candidate": "bodyschema.org", "language": "en",
            "source_commit": SOURCE_HEAD, "manifest_blob": MANIFEST_BLOB, "crosswalk_blob": CROSSWALK_BLOB,
            "state": "OFFLINE_DRAFT_INTAKE_ONLY", "cms_admitted": False, "release_approved": False,
            "posts": posts, "structural_pages": structural,
            "next": "Use the admitted existing editor. Bind expected_version_id only from actual current-version readback; never use this bundle as an authorization or complete save request."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    pack = prepare()
    # Do not place an artifact in the served portal or overwrite an existing one.
    dest = args.output.resolve()
    need(not dest.is_relative_to(ROOT.resolve()), "output must be outside repository")
    with dest.open("x", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(pack, ensure_ascii=False, indent=2) + "\n")
    print("BS_CMS_INTAKE PASS | 11 posts | 5 structural pages | "
          + str(sum(p["rewritten_relative_links"] for p in pack["posts"])) + " relative links | CMS HOLD")


if __name__ == "__main__":
    main()

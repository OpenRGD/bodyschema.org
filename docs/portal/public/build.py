"""Public navigation shell. Never import or invoke the protected draft builder.

Runtime input allowlist: this file, the two non-editorial visual assets, and
root vercel.json for routing. No manuscript, draft, snapshot, figure results,
database credentials, scientific source tree or external network access.
"""
from pathlib import Path
import argparse
import hashlib
import os

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ORIGIN = "https://bodyschema.org"
ASSETS = {
    "atlas.css": ("docs/portal/prototype/atlas.css", "f677b00a47d8141f430d76073f743a2a8ca71d4d"),
    "plate-01.svg": ("docs/portal/prototype/plate-01.svg", "f96b267250b4c0c58ac5aaf72be292fc4f420665"),
}
NAV = '<nav class="primary" aria-label="Primary"><a href="/" aria-current="page">Home</a><a href="/knowledge/">Knowledge</a><a href="/research/">Research</a><a href="/publications/">Publications</a></nav>'
HEADER = '<header class="masthead"><div class="shell"><div><a class="brand" href="/">BodySchema<small>.org</small></a><span class="tagline">Robotic body knowledge research</span></div>'+NAV+'</div></header>'
FOOTER = '<footer><div class="shell footer-flex"><div><div class="label">BodySchema.org</div><p class="footnote">Research and knowledge portal. Scientific articles are released individually through the shared editorial system.</p></div><div class="footer-links"><a href="https://github.com/OpenRGD/bodyschema.org">Source repository ↗</a></div></div></footer>'
def blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def build(out, environment):
    if environment not in ("preview", "production", "development"):
        raise ValueError("Explicit supported build environment required")
    if out.exists():
        raise ValueError("Output directory already exists")
    visual = {}
    for name,(path,expected) in ASSETS.items():
        data = (ROOT/path).read_bytes()
        if blob(data) != expected:
            raise ValueError("Visual asset hash mismatch")
        visual[name] = data
    production = environment == "production"
    robots = "index,follow" if production else "noindex,nofollow,noarchive"
    canonical = '<link rel="canonical" href="'+ORIGIN+'/">' if production else ""
    head = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="'+robots+'">'+canonical+'<title>BodySchema.org — Research and knowledge</title><meta name="description" content="A research and knowledge portal for robotic body representation."><link rel="stylesheet" href="/assets/atlas.css"></head>'
    main = '<main id="main-content" class="shell"><section class="hero"><div><div class="kicker">Research atlas</div><h1>Body knowledge in robotics.</h1><p class="lead">Explore the BodySchema knowledge and research collections. Only released editorial versions appear in these collections.</p><div class="action-links"><a class="primary-action" href="/knowledge/">Explore knowledge →</a><a href="/research/">Research →</a></div></div><figure class="atlas-plate">'+visual["plate-01.svg"].decode("utf-8")+'<figcaption>Plate 01 — Illustrative kinematic representation. Not a physical experiment.</figcaption></figure></section><section class="front-index" aria-label="Reading paths"><div><div class="kicker">01 / Knowledge</div><h2>Knowledge collection</h2><p class="lead">Read the released introductory articles.</p><a href="/knowledge/">Browse knowledge →</a></div><div><div class="kicker">02 / Research</div><h2>Research collection</h2><p class="lead">Read the released research articles.</p><a href="/research/">Browse research →</a></div></section><p><a href="/publications/">All publications →</a></p></main>'
    out.mkdir(parents=True)
    (out/"assets").mkdir()
    (out/"assets/atlas.css").write_bytes(visual["atlas.css"])
    (out/"index.html").write_text(head+'<body><a class="skip" href="#main-content">Skip to content</a>'+HEADER+main+FOOTER+'</body></html>\n', encoding="utf-8")
    (out/"404.html").write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow,noarchive"><title>Not found | BodySchema</title><link rel="stylesheet" href="/assets/atlas.css"></head><body><main class="shell"><h1>Page not found</h1><p><a href="/">Return home</a></p></main></body></html>',encoding="utf-8")
    (out/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+ORIGIN+"/sitemap.xml\n" if production else "User-agent: *\nDisallow: /\n",encoding="utf-8")
    expected = {"index.html","404.html","robots.txt","assets/atlas.css"}
    actual = {str(p.relative_to(out)) for p in out.rglob("*") if p.is_file()}
    if actual != expected:
        raise ValueError("Unexpected public inventory")
    print("BS_PUBLIC_SHELL PASS files=4 manuscripts=0 environment="+environment)

if __name__ == "__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--output",type=Path,default=ROOT/"portal-output")
    cli.add_argument("--environment",choices=["preview","production","development"],default=os.environ.get("VERCEL_ENV"))
    args=cli.parse_args()
    build(args.output.resolve(),args.environment)

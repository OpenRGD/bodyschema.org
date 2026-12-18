"""Build the already-reviewed local draft as a protected preview only."""
import os
from pathlib import Path
from build import build, ROOT
from check_preview import main as check

if __name__=="__main__":
    if os.environ.get("VERCEL_ENV")!="preview":
        raise SystemExit("HOLD: hosted draft build allowed only in Vercel Preview")
    output=ROOT/"portal-output"
    build(output)
    check(output)
    # Retain exact preview receipt only in CI, not as a served resource.
    (output/"preview-receipt.json").unlink()
    (output/"robots.txt").write_text("User-agent: *\nDisallow: /\n",encoding="utf-8")
    (output/"404.html").write_text("""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow,noarchive"><title>Not found | BodySchema</title><h1>Page not found</h1><p>Protected editorial preview.</p><a href="/">Return to the preview</a></html>""",encoding="utf-8")

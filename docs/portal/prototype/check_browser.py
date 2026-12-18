"""Read-only Chromium check of local preview files; no deployment."""
from pathlib import Path
import argparse,json,shutil
from playwright.sync_api import sync_playwright

def need(ok,message):
    if not ok: raise ValueError(message)

def run(root,out):
    root=root.resolve();out.mkdir(parents=True,exist_ok=False)
    receipt=json.loads((root/"preview-receipt.json").read_bytes())
    executable=shutil.which("google-chrome") or shutil.which("chromium")
    need(executable,"No system Chromium browser")
    checks=[];screenshots=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=executable,headless=True,args=["--no-sandbox"])
        version=browser.version
        for width,height in ((1440,1000),(390,844),(320,800)):
            ctx=browser.new_context(viewport={"width":width,"height":height},device_scale_factor=1)
            page=ctx.new_page()
            errors=[];blocked=[]
            page.on("pageerror",lambda e: errors.append(str(e)))
            page.on("console",lambda msg:errors.append(msg.text) if msg.type=="error" else None)
            def guard(route):
                if route.request.url.startswith(("http://","https://")):
                    blocked.append(route.request.url);route.abort()
                else: route.continue_()
            page.route("**/*",guard)
            for item in receipt["pages"]:
                page.goto((root/item["file"]).as_uri(),wait_until="load")
                state=page.evaluate("""() => ({
                    width:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,
                    bg:getComputedStyle(document.body).backgroundColor,h1:document.querySelectorAll('h1').length,
                    table_scrolls:[...document.querySelectorAll('.table-scroll')].filter(e=>e.scrollWidth>e.clientWidth).length
                })""")
                need(state["bg"]=="rgb(248, 246, 240)" and state["h1"]==1,
                     "style or heading missing "+item["id"])
                need(state["scroll"]<=width+1,"horizontal page overflow "+item["id"]+" "+str(width)+" "+str(state))
                checks.append({"page":item["id"],"viewport":width,**state})
                filename=None
                if item["id"]=="HOME" and width in (1440,390):
                    filename="BodySchema-home-"+("desktop" if width==1440 else "mobile")+".png"
                if item["id"]=="EXP-02" and width==1440:
                    filename="BodySchema-study-desktop.png"
                if filename:
                    page.screenshot(path=str(out/filename))
                    screenshots.append(filename)
                if item["id"]=="EXP-02" and width==1440:
                    filename="BodySchema-figure.png"
                    page.locator("#fig-exp02-01").scroll_into_view_if_needed()
                    page.locator("#fig-exp02-01").screenshot(path=str(out/filename))
                    screenshots.append(filename)
            page.goto((root/"index.html").as_uri())
            page.locator("a.primary-action").click()
            need(page.url.endswith("/knowledge/index.html"),"knowledge navigation")
            page.locator('.article a[href*="what-is-a-robot-body-schema"]').first.click()
            need(page.url.endswith("/knowledge/what-is-a-robot-body-schema/index.html"),"article navigation")
            page.locator('.aside a[href^="#"]').first.click()
            need("#" in page.url,"anchor navigation")
            need(not errors and not blocked,"browser errors or unexpected network: "+str(errors+blocked))
            ctx.close()
        browser.close()
    report={"scope":"LOCAL_FILE_PREVIEW_ONLY","browser":version,"viewports":[1440,390,320],
            "checks":checks,"screenshots":screenshots,"navigation":"PASS","external_network_requests":0,
            "browser_errors":0,"public_release_approved":False,"status":"PASS"}
    (out/"browser-check.json").write_text(json.dumps(report,indent=2)+"\n")
    print("BS_PORTAL_BROWSER "+json.dumps({k:v for k,v in report.items() if k!="checks"}|{"page_viewport_checks":len(checks)}))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,required=True);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args();run(a.root,a.output)

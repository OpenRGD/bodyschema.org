"""Public shell/routing checks; no network or private input."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
spec=importlib.util.spec_from_file_location("public_builder",HERE/"build.py")
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
class PublicContract(unittest.TestCase):
    def test_isolated_public_build_and_preview_policy(self):
        for env in ["preview","production"]:
            with tempfile.TemporaryDirectory() as tmp:
                out=Path(tmp)/"output"
                module.build(out,env)
                actual={str(p.relative_to(out)) for p in out.rglob("*") if p.is_file()}
                self.assertEqual(actual,{"index.html","404.html","robots.txt","assets/atlas.css"})
                html=(out/"index.html").read_text()
                robots=(out/"robots.txt").read_text()
                self.assertNotIn("EDITORIAL DRAFTS",html)
                self.assertNotIn("EXP-05",html)
                self.assertNotIn("5,016",html)
                self.assertIn('href="/knowledge/"',html)
                self.assertIn('href="/research/"',html)
                self.assertIn('href="/publications/"',html)
                self.assertEqual(html.count('id="openrgd-ecosystem"'),1)
                self.assertIn('href="/#openrgd-ecosystem"',html)
                for url in ["https://openrgd.org/ecosystem","https://italiarobotica.it/ecosistema-openrgd","https://simtoreal.org/","https://worldactionmodel.org/"]:
                    self.assertEqual(html.count('href="'+url+'"'),1)
                self.assertNotIn("openrgd-ecosystem",(out/"404.html").read_text())
                self.assertIn('meta name="robots" content="'+("index,follow" if env=="production" else "noindex,nofollow,noarchive")+'"',html)
                if env=="production":self.assertIn("Sitemap: https://bodyschema.org/sitemap.xml",robots)
                else:self.assertEqual(robots,"User-agent: *\nDisallow: /\n")
                with self.assertRaises(ValueError):module.build(out,env)
        self.assertIn('VERCEL_ENV")!="preview"',(ROOT/"docs/portal/prototype/build_protected.py").read_text())
    def test_fixed_crosswalk_rewrites_and_no_credentials(self):
        cfg=json.loads((ROOT/"vercel.json").read_text())
        cross=json.loads((ROOT/"docs/portal/BS-PUBLIC-01B-cms-admission.json").read_text())
        paths={x["cms_slug_candidate"]:x["route"] for x in cross["routes"] if x.get("cms_slug_candidate")}
        self.assertEqual(len(paths),11)
        expected={}
        def add(path,key):
            expected[path]="https://italiarobotica.it/delivery/bodyschema/"+key
            if path.endswith("/"):expected[path[:-1]]=expected[path]
        for key in ["knowledge","research","publications"]:add("/"+key+"/",key)
        for slug,path in paths.items():add(path,slug)
        add("/sitemap.xml","sitemap.xml")
        add("/research/:slug([a-z0-9-]+)/",":slug")
        actual={x["source"]:x["destination"] for x in cfg["rewrites"]}
        self.assertEqual(len(actual),len(cfg["rewrites"]))
        self.assertEqual(actual,expected)
        redirs={x["source"]:x["destination"] for x in cfg["redirects"]}
        for slug,path in paths.items():
            if path!="/research/"+slug+"/":
                self.assertEqual(redirs["/research/"+slug+"/"],path)
                self.assertEqual(redirs["/research/"+slug],path)
        self.assertEqual(cfg["buildCommand"],"python3 -B docs/portal/public/build.py")
        self.assertNotIn("build_protected",cfg["buildCommand"])
        self.assertNotIn("CMS_BODYSCHEMA_DELIVERY_TOKEN",(HERE/"build.py").read_text())
        outer=next(h for h in cfg["headers"] if "missing" in h)
        self.assertEqual(outer["missing"],[{"type":"host","value":"^bodyschema\\.org$"}])
        self.assertIn({"key":"X-Robots-Tag","value":"noindex, nofollow, noarchive"},outer["headers"])
if __name__=="__main__":unittest.main()

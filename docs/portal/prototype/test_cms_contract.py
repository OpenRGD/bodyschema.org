import json,unittest
from copy import deepcopy
from pathlib import Path
from cms_contract import detail,ProjectionDenied

class ContractTests(unittest.TestCase):
    def setUp(self):
        self.route={"delivery_role":"CMS_POST_CANDIDATE","route":"/knowledge/example/",
          "cms_slug_candidate":"example","cms_published_version_id":"11111111-1111-4111-8111-111111111111",
          "editorial_approved":True,"release_approved":True}
        self.env={"authorized":True,"data":{"schema_version":"1.0","site_code":"bodyschema","domain":"bodyschema.org",
          "content_type":"post","slug":"example","language":"en","version_id":self.route["cms_published_version_id"],
          "version_no":1,"canonical_url":"https://bodyschema.org/knowledge/example/","title":"Synthetic fixture",
          "author":"Synthetic test author","published_at":"2026-12-18T12:00:00Z","updated_at":"2026-12-18T12:00:00Z",
          "listed":True,"featured":False,"robots_index":False,"robots_follow":False,
          "body":{"format":"markdown_v1","markdown":"Synthetic fixture, not a CMS publication."},
          "sources":[],"internal_links":[]}}
    def test_synthetic_exact_envelope(self):
        self.assertEqual(detail(self.env,self.route)["route"],self.route["route"])
    def test_denial_and_empty(self):
        for env in ({"authorized":False},{"authorized":True,"data":None},None):
            with self.assertRaises(ProjectionDenied):detail(env,self.route)
    def test_wrong_site_domain_slug_version(self):
        for k,v in (("site_code","worldactionmodels"),("domain","example.org"),("slug","other"),
                    ("version_id","22222222-2222-4222-8222-222222222222"),("language","it"),("content_type","page"),
                    ("canonical_url","https://example.org/"),("author",""),("published_at",None)):
            env=deepcopy(self.env);env["data"][k]=v
            with self.subTest(k=k),self.assertRaises(ProjectionDenied):detail(env,self.route)
    def test_unapproved_and_structural_routes(self):
        for k,v in (("editorial_approved",False),("release_approved",False),("cms_published_version_id",None),
                    ("delivery_role","STRUCTURAL_PAGE_PENDING_APPROVED_SOURCE")):
            route={**self.route,k:v}
            with self.assertRaises(ProjectionDenied):detail(self.env,route)
    def test_body_and_links(self):
        for k,v in (("body",{"format":"html","markdown":"x"}),("sources",[{"title":"x","url":"javascript:alert(1)"}]),
                    ("internal_links",[{"label":"x","path":"//other.example/"}])):
            env=deepcopy(self.env);env["data"][k]=v
            with self.assertRaises(ProjectionDenied):detail(env,self.route)
    def test_real_candidate_inventory_is_held(self):
        p=Path(__file__).resolve().parents[1]/"BS-PUBLIC-01B-cms-admission.json"
        m=json.loads(p.read_bytes())
        self.assertEqual(len(m["routes"]),16)
        self.assertEqual(sum(r["delivery_role"]=="CMS_POST_CANDIDATE" for r in m["routes"]),11)
        for r in m["routes"]:
            self.assertFalse(r["release_approved"])
            with self.assertRaises(ProjectionDenied):detail(self.env,r)
if __name__=="__main__":unittest.main()

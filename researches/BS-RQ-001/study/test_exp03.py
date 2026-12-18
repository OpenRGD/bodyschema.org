"""Fixed exact checks on conditional certificates and actual native policy."""
from collections import Counter
from fractions import Fraction as F
from copy import deepcopy
import os
import unittest
from exp03_identity import *
from exp03_design import GRID,make,factors,numeric_view
from exp03_interface import normalize,derive,normalize_derived
from exp03_certificate import vertices,box,strip,certificate,contains,gates
from exp03_predict import predict
from exp03_reporting import assess
from smoke_contract import BoundaryError,digest
from syn01_candidate import admission

def find(**kw):
    return next(c for c in CASES if all(factors(c)[k]==v for k,v in kw.items()))

class Geometry(unittest.TestCase):
    def test_exact_segment_point_and_empty(self):
        self.assertEqual(vertices(box(1,1,2,2)),[(F(1),F(2))])
        self.assertEqual(vertices(box(1,1,2,3)),[(F(1),F(2)),(F(1),F(3))])
        self.assertEqual(vertices(box(2,1,0,1)),[])

    def test_exact_scope_counts(self):
        self.assertEqual(Counter(x["kind"] for x in GRID),
                         {"factorial":108,"wrong_coupling":4,"counter_drift":2,"alias":2})
        ids=set()
        for case in CASES:
            p,o,l=make(case);normalize(p);self.assertEqual(len(l),34)
            self.assertFalse(ids.intersection(l));ids.update(l)
        self.assertEqual(len(ids),3944)

    def test_valid_factorial_truth_in_both_sets(self):
        for case in CASES[:108]:
            p,_,_=make(case);v=normalize(p);f=factors(case)
            for rows in (v["review"],v["review"]+v["counter"]):
                r=certificate(rows,p["declared_lambdas"])
                self.assertTrue(contains(r,f["delta"],f["bias"],f["true_lambda"]),case)

    def test_alias_and_missing_third_unresolved(self):
        a,_,_=make(CASES[-2]);b,_,_=make(CASES[-1])
        self.assertEqual(numeric_view(a),numeric_view(b))
        v=normalize(a);r=certificate(v["review"],a["declared_lambdas"])
        self.assertFalse(r["narrow"]);self.assertIn("H1",r["hypotheses"]);self.assertIn("H2",r["hypotheses"])
        c=find(kind="factorial",available=False,assumption="known",true_lambda="0",delta=0,bias=36)
        p,_,_=make(c);r=certificate(normalize(p)["review"],p["declared_lambdas"])
        self.assertFalse(r["narrow"]);self.assertEqual(r["third_count"],0)

    def test_counter_drift_invalidates_constant_model(self):
        p,_,_=make(find(kind="counter_drift",bias=36));v=normalize(p)
        r=certificate(v["review"],p["declared_lambdas"])
        j=certificate(v["review"]+v["counter"],p["declared_lambdas"])
        self.assertTrue(r["narrow"]);self.assertEqual(gates(r,j),"COUNTER_INCONSISTENT")

    def test_wrong_known_coupling_false_certificate(self):
        p,_,_=make(find(kind="wrong_coupling",delta=0,bias=36))
        r=certificate(normalize(p)["review"],p["declared_lambdas"])
        self.assertTrue(r["narrow"]);self.assertEqual(r["state"],"POSITIVE_CHANGE")
        self.assertFalse(contains(r,0,36,"1"))

    def test_visible_only_and_synthetic_lineage(self):
        c=find(kind="factorial",delta=36,bias=36,true_lambda="0",available=True,assumption="known")
        p,_,_=make(c);r=certificate(normalize(p)["review"],p["declared_lambdas"])
        d,lin,bias=derive(p,r);normalize_derived(d)
        self.assertEqual(bias,"36")
        self.assertEqual(len(lin),34)
        self.assertEqual(lin[8]["original_ref"],p["visible"]["review"][0]["trial_ref"])
        self.assertNotEqual(lin[8]["original_ref"],lin[8]["derived_ref"])
        self.assertEqual(lin[8]["subtracted_mrad"],"36")
        self.assertNotIn("t_mrad",d["review"][0])
        bad=deepcopy(p);bad["truth"]=1
        with self.assertRaises(BoundaryError): normalize(bad)
        with self.assertRaisesRegex(RuntimeError,"HOLD_SYN01"): admission()

class Native(unittest.TestCase):
    def test_corrected_native_recovers_uniform_bias(self):
        c=find(kind="factorial",delta=36,bias=36,true_lambda="0",available=True,assumption="known")
        p,o,l=make(c);out=predict(p,os.environ["BS_PROP_CHECKOUT"]);s=assess(p,o,l,out)
        self.assertEqual(out["decision"],"BOUNDED_CORRECTED")
        self.assertEqual(s["metrics"]["B4"]["predictions"],8)
        self.assertLess(F(s["metrics"]["B4"]["mae_mrad"]),F(s["metrics"]["B2"]["mae_mrad"]))
        self.assertEqual(s["metrics"]["B3"]["predictions"],0)
        self.assertEqual(s["metrics"]["B4"]["proposal"],"CORRECT_PROPOSAL")

    def test_misspecified_coupling_can_accept_wrong(self):
        c=find(kind="wrong_coupling",delta=0,bias=36)
        p,o,l=make(c);out=predict(p,os.environ["BS_PROP_CHECKOUT"]);s=assess(p,o,l,out)
        self.assertEqual(out["decision"],"BOUNDED_CORRECTED")
        self.assertEqual(s["metrics"]["B4"]["proposal"],"INCORRECT_PROPOSAL")
        self.assertFalse(s["truth_in_joint_set"])

    def test_tampered_certificate_rejected(self):
        c=find(kind="factorial",delta=36,bias=36,true_lambda="0",available=True,assumption="known")
        p,o,l=make(c);out=predict(p,os.environ["BS_PROP_CHECKOUT"]);out["review_certificate"]["hypotheses"]=[]
        with self.assertRaises(BoundaryError): assess(p,o,l,out)

if __name__=="__main__": unittest.main()

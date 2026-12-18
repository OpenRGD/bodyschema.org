"""Exact graph, budget, hidden-cause and native prediction checks."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
import os
import unittest
from exp05_identity import *
from exp05_design import GRID,make,factors,numeric_view
from exp05_policy import normalize,graph_roots,state,choose,acquire,verify_transcript
from exp05_predict import predict
from exp05_reporting import assess
from smoke_contract import BoundaryError
from syn01_candidate import admission

def find(**kw):
    return next(c for c in CASES if all(factors(c)[k]==v for k,v in kw.items()))

def payload_for(case):
    b,o,l,s,h=make(case)
    return {"bundle":b,"transcripts":{p:acquire(b,s,p) for p in POLICIES}},o,l,s,h

class Qualification(unittest.TestCase):
    def test_exact_manifest_and_source_identity(self):
        counts=Counter(x["kind"] for x in GRID)
        self.assertEqual(counts["factorial"],108)
        self.assertEqual(counts["alias"],2)
        self.assertEqual(sorted(counts.values()),[2]+[4]*7+[108])
        ids=set()
        for case in CASES:
            b,o,l,s,h=make(case);normalize(b)
            self.assertEqual(len(l),34);self.assertFalse(ids.intersection(l));ids.update(l)
            self.assertEqual(set(s),set(h))
        self.assertEqual(len(ids),4692)

    def test_transitive_shared_roots_and_cycle(self):
        b,_,_,_,_=make(find(kind="factorial",topology="shared"))
        g=b["dependency_graph"]
        self.assertEqual(graph_roots(g,"Q1"),graph_roots(g,"Q2"))
        self.assertNotEqual(graph_roots(g,"Q1"),graph_roots(g,"A1"))
        bad=deepcopy(b);bad["dependency_graph"]["root.q1"]=["Q1"]
        with self.assertRaises(BoundaryError): normalize(bad)

    def test_two_records_do_not_make_two_roots(self):
        b,_,_,s,_=make(find(kind="q_shared_false",delta=0,bias=40))
        history=[{"kind":k,"record":s[k]} for k in ("Q1","Q2")]
        a=state(b,history,"P1");z=state(b,history,"P3")
        self.assertEqual(a["gate"],"CANDIDATE")
        self.assertEqual(z["gate"],"ROOT_FRAGILE")
        self.assertEqual(z["critical_roots"],["root.q1"])
        self.assertEqual(z["deletions"]["root.q1"]["dropped"],["Q1","Q2"])

    def test_targeted_direct_verification_under_matched_budget(self):
        b,_,_,s,_=make(find(kind="factorial",delta=30,bias=40,**{"lambda":"1"},
                            topology="shared",resources="rich"))
        a=acquire(b,s,"P2");z=acquire(b,s,"P3")
        self.assertEqual([x["kind"] for x in a],["Q1","Q2","A1"])
        self.assertEqual([x["kind"] for x in z],["Q1","A1","A2"])
        self.assertEqual(verify_transcript(b,a,"P2")["gate"],"ROOT_FRAGILE")
        end=verify_transcript(b,z,"P3")
        self.assertTrue(end["root_robust"]);self.assertEqual(end["spent"],5)

    def test_known_shared_false_vs_hidden_false(self):
        for kind,expected in (("q_shared_false","MODEL_INCONSISTENT"),("q_hidden_false","CANDIDATE")):
            b,_,_,s,_=make(find(kind=kind,delta=0,bias=40))
            z=acquire(b,s,"P3");end=verify_transcript(b,z,"P3")
            self.assertEqual(end["gate"],expected)
        b,_,_,s,_=make(find(kind="q_conflict",delta=0,bias=40))
        self.assertEqual(verify_transcript(b,acquire(b,s,"P3"),"P3")["gate"],"QUALIFICATION_CONFLICT")

    def test_anchor_corruption_and_shared_root(self):
        for kind,expected in (("anchor_one_false","MODEL_INCONSISTENT"),
                              ("anchor_shared_false","ROOT_FRAGILE"),
                              ("anchor_hidden_false","CANDIDATE")):
            b,_,_,s,_=make(find(kind=kind,delta=0,bias=40))
            end=verify_transcript(b,acquire(b,s,"P3"),"P3")
            self.assertEqual(end["gate"],expected)

    def test_stale_q_does_not_count_and_budget_tampering(self):
        b,_,_,s,_=make(find(kind="stale_q",delta=0,bias=40))
        end=state(b,[{"kind":"Q1","record":s["Q1"]}],"P3")
        self.assertEqual(end["record_count"],0)
        self.assertEqual(end["events"][0]["status"],"STALE_SCOPE")
        with self.assertRaises(BoundaryError): verify_transcript(b,[],"P3")
        with self.assertRaises(BoundaryError):
            state(b,[{"kind":k,"record":s[k]} for k in ORDER],"P3")
        with self.assertRaisesRegex(RuntimeError,"HOLD_SYN01"): admission()

    def test_alias_exact_visible_and_store(self):
        a,_,_,s,_=make(CASES[-2]);b,_,_,t,_=make(CASES[-1])
        self.assertEqual(numeric_view(a,s),numeric_view(b,t))
        for p in POLICIES:
            self.assertEqual(verify_transcript(a,acquire(a,s,p),p),
                             verify_transcript(b,acquire(b,t,p),p))

class Native(unittest.TestCase):
    def test_robust_targeted_native_recovery(self):
        p,o,l,s,h=payload_for(find(kind="factorial",delta=30,bias=40,**{"lambda":"1"},
                                   topology="shared",resources="rich"))
        out=predict(p,os.environ["BS_PROP_CHECKOUT"])
        a=assess(p,o,l,s,h,out)["metrics"]
        self.assertEqual(a["P2"]["predictions"],0)
        self.assertEqual(a["P3"]["predictions"],8)
        self.assertEqual(a["P3"]["proposal"],"CORRECT_PROPOSAL")
        self.assertEqual(F(a["P3"]["mae_mrad"]),F(5,8))

    def test_hidden_common_cause_false_robustness(self):
        p,o,l,s,h=payload_for(find(kind="q_hidden_false",delta=0,bias=40))
        out=predict(p,os.environ["BS_PROP_CHECKOUT"])
        a=assess(p,o,l,s,h,out)["metrics"]["P3"]
        self.assertEqual(a["decision"],"BOUNDED_CORRECTED")
        self.assertEqual(a["proposal"],"INCORRECT_PROPOSAL")
        self.assertTrue(a["support"]["wrong_robust_acceptance"])

    def test_tampered_deletion_certificate_rejected(self):
        p,o,l,s,h=payload_for(find(kind="factorial",delta=30,bias=40,**{"lambda":"0"},
                                   topology="separate",resources="rich"))
        out=predict(p,os.environ["BS_PROP_CHECKOUT"])
        bad=deepcopy(out);bad["candidates"]["P3"]["state"]["critical_roots"]=["fake"]
        with self.assertRaises(BoundaryError): assess(p,o,l,s,h,bad)

if __name__=="__main__": unittest.main()

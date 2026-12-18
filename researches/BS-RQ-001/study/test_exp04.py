"""Fixed tests on synthetic qualification, budget and actual PROPRIO predictions."""
from collections import Counter
from fractions import Fraction as F
from copy import deepcopy
import os
import unittest
from exp04_identity import *
from exp04_design import GRID,make,factors,numeric_view
from exp04_policy import normalize,choose,state,qualify,verify_transcript
from exp04_broker import acquire
from exp04_predict import predict
from exp04_reporting import assess
from smoke_contract import BoundaryError,digest
from syn01_candidate import admission

def find(**kw):
    return next(c for c in CASES if all(factors(c)[k]==v for k,v in kw.items()))

def payload_for(case):
    b,o,l,store=make(case)
    return {"bundle":b,"transcripts":{p:acquire(b,store,p) for p in ACQUISITION_POLICIES}},o,l,store

class Qualification(unittest.TestCase):
    def test_exact_manifest_and_identity(self):
        self.assertEqual(Counter(x["kind"] for x in GRID),
                         {"factorial":108,"stale":4,"conflict":4,"deceptive":4,"missing":4,"drift":2,"alias":2})
        ids=set()
        for case in CASES:
            b,o,l,s=make(case);normalize(b)
            self.assertEqual(len(l),34);self.assertFalse(ids.intersection(l));ids.update(l)
            self.assertEqual(set(s),{k for k,v in b["catalog"].items() if v})
        self.assertEqual(len(ids),4352)

    def test_valid_q_invalidates_wrong_hint(self):
        b,_,_,s=make(find(kind="factorial",**{"lambda":"1/2"},initial_t=True))
        self.assertEqual(qualify(s["Q"]),["1/2"])
        h=[{"kind":"Q","record":s["Q"]}]
        x=state(b,h)
        self.assertEqual(x["hint_status"],"INVALIDATED")
        self.assertEqual(x["lambdas"],["1/2"])

    def test_targeted_budget_saves_direct_anchor(self):
        b,_,_,s=make(find(kind="factorial",delta=28,bias=44,**{"lambda":"1"},
                          initial_t=False,resources="rich"))
        a=acquire(b,s,"B5");z=acquire(b,s,"B6")
        self.assertEqual([x["kind"] for x in a],["Q","T","R"])
        self.assertEqual([x["kind"] for x in z],["Q","A"])
        self.assertEqual(verify_transcript(b,a,"B5")["gate"],"REVIEW_UNRESOLVED")
        st=verify_transcript(b,z,"B6")
        self.assertEqual(st["gate"],"CANDIDATE");self.assertEqual(st["spent"],4)

    def test_redundant_repeat_does_not_contract(self):
        b,_,_,s=make(find(kind="factorial",**{"lambda":"1"},initial_t=False,resources="scarce"))
        a=state(b,[]);r=state(b,[{"kind":"R","record":s["R"]}])
        self.assertEqual(a["review"]["delta_bounds"],r["review"]["delta_bounds"])
        self.assertEqual(a["review"]["bias_bounds"],r["review"]["bias_bounds"])

    def test_stale_record_does_not_qualify(self):
        b,_,_,s=make(find(kind="stale",delta=0,bias=44))
        x=state(b,[{"kind":"Q","record":s["Q"]}])
        self.assertFalse(x["q_qualified"]);self.assertEqual(x["qualification"],"STALE_SCOPE")
        self.assertEqual(x["lambdas"],list(LAMBDAS))
        self.assertEqual([e["kind"] for e in acquire(b,s,"B6")],["Q","A"])

    def test_conflict_and_drift_stop(self):
        for kind,gate in (("conflict","QUALIFICATION_MODEL_INCONSISTENT"),("drift","MODEL_INCONSISTENT")):
            b,_,_,s=make(find(kind=kind,bias=44))
            h=acquire(b,s,"B6")
            self.assertEqual(verify_transcript(b,h,"B6")["gate"],gate)
            self.assertEqual([x["kind"] for x in h],["Q"] if kind=="conflict" else [])

    def test_no_store_in_visible_and_tamper(self):
        b,_,_,s=make(CASES[0]);bad=deepcopy(b);bad["store"]=s
        with self.assertRaises(BoundaryError): normalize(bad)
        bad=deepcopy(s["Q"]);bad["payload"]["responses_mrad"]=["0","32"]
        with self.assertRaises(BoundaryError): state(b,[{"kind":"Q","record":bad}])
        with self.assertRaises(BoundaryError):
            verify_transcript(b,[{"kind":"R","record":s["R"]}],"B6")
        with self.assertRaisesRegex(RuntimeError,"HOLD_SYN01"): admission()

    def test_alias_no_information_to_distinguish(self):
        a,_,_,s=make(CASES[-2]);b,_,_,t=make(CASES[-1])
        self.assertEqual(numeric_view(a),numeric_view(b))
        for p in ACQUISITION_POLICIES:
            x,y=acquire(a,s,p),acquire(b,t,p)
            self.assertEqual(verify_transcript(a,x,p),verify_transcript(b,y,p))
            self.assertEqual(verify_transcript(a,x,p)["gate"],"REVIEW_UNRESOLVED")

class Native(unittest.TestCase):
    def test_direct_reference_recovers_uniform_shared_bias(self):
        p,o,l,s=payload_for(find(kind="factorial",delta=28,bias=44,**{"lambda":"1"},
                                 initial_t=False,resources="rich"))
        result=predict(p,os.environ["BS_PROP_CHECKOUT"])
        a=assess(p,o,l,s,result)["metrics"]
        self.assertEqual(a["B5"]["predictions"],0)
        self.assertEqual(a["B6"]["decision"],"BOUNDED_CORRECTED")
        self.assertEqual(a["B6"]["predictions"],8)
        self.assertEqual(a["B6"]["proposal"],"CORRECT_PROPOSAL")
        self.assertLess(F(a["B6"]["mae_mrad"]),F(a["B2"]["mae_mrad"]))

    def test_deceptive_qualification_retains_failure(self):
        p,o,l,s=payload_for(find(kind="deceptive",delta=0,bias=44))
        out=predict(p,os.environ["BS_PROP_CHECKOUT"])
        a=assess(p,o,l,s,out)["metrics"]["B6"]
        self.assertEqual(a["decision"],"BOUNDED_CORRECTED")
        self.assertEqual(a["proposal"],"INCORRECT_PROPOSAL")
        self.assertTrue(a["qualification"]["accepted_outside_joint_truth"])

    def test_tampered_result_and_transcript_rejected(self):
        p,o,l,s=payload_for(find(kind="factorial",delta=28,bias=44,**{"lambda":"0"},
                                 initial_t=True,resources="rich"))
        out=predict(p,os.environ["BS_PROP_CHECKOUT"])
        bad=deepcopy(out);bad["candidates"]["B6"]["state"]["hint_status"]="FAKE"
        with self.assertRaises(BoundaryError): assess(p,o,l,s,bad)
        bad=deepcopy(p);bad["transcripts"]["B6"]=[]
        with self.assertRaises(BoundaryError): predict(bad,os.environ["BS_PROP_CHECKOUT"])

if __name__=="__main__": unittest.main()

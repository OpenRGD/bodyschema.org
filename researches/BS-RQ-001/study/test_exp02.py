"""EXP-02 design checks and exact native policy tests; no full probe rerun."""
from copy import deepcopy
from fractions import Fraction as F
from collections import Counter
import os
import unittest
from exp02_design import GRID,make,normalize,numeric_view,factors
from exp02_identity import CASES
from exp02_predict import predict
from exp02_reporting import assess
from smoke_contract import BoundaryError,digest,policy_reasons,counter_disposition
from syn01_candidate import admission

class Design(unittest.TestCase):
    def test_counts_and_unique_sources(self):
        self.assertEqual(Counter(x["kind"] for x in GRID),{"factorial":216,"clean":9,"alias":2})
        ids=set()
        for case in CASES:
            p,o,l=make(case);normalize(p)
            self.assertEqual(len(l),34)
            self.assertFalse(ids.intersection(l))
            ids.update(l)
        self.assertEqual(len(ids),7718)

    def test_alias_exact_visible_numeric_equality(self):
        a,x,_=make(CASES[-2]);b,y,_=make(CASES[-1])
        self.assertEqual(numeric_view(a),numeric_view(b))
        self.assertNotEqual(x["actual_revision"],y["actual_revision"])
        self.assertEqual(F(x["nominal_mrad"])-F(y["nominal_mrad"]),36)

    def test_development_only_third_and_truth_exclusion(self):
        p,_,_=make(CASES[0])
        self.assertIn("t_mrad",p["review"][0])
        self.assertNotIn("t_mrad",p["queries"][0])
        row=p["queries"][0];row["t_mrad"]="0";row["digest"]=digest({k:v for k,v in row.items() if k!="digest"})
        with self.assertRaises(BoundaryError): normalize(p)

    def test_shared_bias_coupling_and_availability(self):
        c=next(c for c in CASES if factors(c)=={"kind":"factorial","bias_mrad":48,"lambda":"1/2",
              "regime":"uniform","availability":"partial","changed":False,"direction":0,"bias_sign":1})
        p,_,ledger=make(c);p=normalize(p)
        r=p["review"][0];y=F(ledger[r["trial_ref"]]["latent_y_mrad"])
        self.assertEqual(r["w_mrad"]-y,48)
        self.assertEqual(r["t_mrad"]-y,23)
        self.assertIsNone(p["review"][1]["t_mrad"])

    def test_third_guard_boundary_and_counter(self):
        row={"z_mrad":F(100),"w_mrad":F(100),"t_mrad":F(88),"ell":"fixture.rev1"}
        self.assertEqual(policy_reasons(row,True,True,True,"fixture.rev1"),[])
        row["t_mrad"]=F(87)
        self.assertEqual(policy_reasons(row,True,True,True,"fixture.rev1"),["T_DISAGREEMENT"])
        row["t_mrad"]=None
        self.assertEqual(policy_reasons(row,True,True,True,"fixture.rev1"),["T_MISSING"])
        self.assertTrue(counter_disposition([F(1),F(1)],[F(20),F(20)],True))
        self.assertFalse(counter_disposition([F(1),F(1)],[F(21),F(20)],True))

    def test_syn01_excluded(self):
        with self.assertRaisesRegex(RuntimeError,"HOLD_SYN01"): admission()
        p,_,_=make(CASES[0]);p["case_ref"]="s1.b00"
        with self.assertRaises(BoundaryError): normalize(p)

class Native(unittest.TestCase):
    def test_mixed_independent_third_actual_native(self):
        c=next(c for c in CASES if factors(c)=={"kind":"factorial","bias_mrad":48,"lambda":"0",
             "regime":"mixed","availability":"full","changed":True,"direction":1,"bias_sign":1})
        p,o,l=make(c);out=predict(p,os.environ["BS_PROP_CHECKOUT"])
        r=assess(p,o,l,out)
        self.assertEqual(r["metrics"]["A111T"]["biased_retained"],0)
        self.assertEqual(r["metrics"]["A111T"]["unbiased_retained"],4)
        self.assertEqual(r["metrics"]["A111T"]["prediction_count"],8)
        self.assertLess(F(r["metrics"]["A111T"]["mae_mrad"]),F(r["metrics"]["A111"]["mae_mrad"]))

    def test_uniform_independent_refuses_not_corrects(self):
        c=next(c for c in CASES if factors(c)=={"kind":"factorial","bias_mrad":48,"lambda":"0",
             "regime":"uniform","availability":"full","changed":False,"direction":0,"bias_sign":1})
        p,o,l=make(c);out=predict(p,os.environ["BS_PROP_CHECKOUT"])
        r=assess(p,o,l,out)
        self.assertEqual(r["metrics"]["A111T"]["prediction_count"],0)
        self.assertIsNone(r["metrics"]["A111T"]["mae_mrad"])
        self.assertEqual(r["metrics"]["A111"]["proposal_classification"],"INCORRECT_PROPOSAL")

    def test_third_tamper_rejected_by_verifier(self):
        p,o,l=make(CASES[0]);out=predict(p,os.environ["BS_PROP_CHECKOUT"])
        bad=deepcopy(out);bad["arms"]["A111T"]["attempts"][0]["reasons"]=["T_MISSING"]
        with self.assertRaises(BoundaryError): assess(p,o,l,bad)

if __name__=="__main__": unittest.main()

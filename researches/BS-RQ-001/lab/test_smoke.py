"""Analytic and actual-owner smoke checks; no SYN-01 grid."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import os
import subprocess
import sys
import unittest

from smoke_contract import BoundaryError, canonical, digest, load, validate_visible, q_reasons
from smoke_fixtures import make, packets
from smoke_score import loss, difference, compare, score
from smoke_predict import predict
from run_smoke import run

PROP=os.environ.get("BS_PROP_CHECKOUT")
if not PROP:
    raise RuntimeError("BS_PROP_CHECKOUT required; no fake or skipped owner tests")

class Analytic(unittest.TestCase):
    def test_exact_loss_and_missing(self):
        self.assertEqual(loss(150,160),(F(10),F(10)))
        self.assertEqual(loss(400,0),(F(100),F(100)))
        self.assertEqual(loss(None,None),(F(40),F(40)))
        self.assertEqual(loss(150,None),(F(0),F(100)))

    def test_shared_missing_and_interval_direction(self):
        self.assertEqual(difference(150,150,None),(F(0),F(0)))
        self.assertEqual(difference(150,None,None),(F(-40),F(60)))
        self.assertEqual(difference(None,150,None),(F(-60),F(40)))

    def test_denominator_and_common_rows(self):
        r=compare([F(20),F(60),F(80),F(40)],[F(10),F(30),None,F(20)],[0]*4)
        self.assertEqual(r["delta_bounds_mrad"],["25","25"])
        self.assertEqual(r["coverage_B2"],"3/4")
        self.assertEqual(r["common_count"],3)
        self.assertEqual(r["common_mae_gain_mrad"],"20")
        with self.assertRaises(BoundaryError): compare([1],[1,2],[0])

    def test_deterministic_disjoint_smoke_ids(self):
        a,b=packets(),packets()
        self.assertEqual(canonical(a),canonical(b))
        ids=[r["trial_ref"] for visible,_ in a
             for phase in ("fit","review","counter","queries") for r in visible[phase]]
        self.assertEqual(len(ids),len(set(ids)))
        self.assertEqual(len(a),5)
        self.assertTrue(all(x.startswith("fixture.bs02a0.trial.") for x in ids))

    def test_forbidden_oracle_field_even_if_digest_recomputed(self):
        visible,_=make("clean")
        visible["queries"][0]["y_mrad"]=149
        row=visible["queries"][0]
        row["digest"]=digest({k:v for k,v in row.items() if k!="digest"})
        with self.assertRaises(BoundaryError): validate_visible(visible)

    def test_reference_availability_not_visible(self):
        visible,oracle=make("empty")
        self.assertNotIn("reference",visible)
        self.assertNotIn("actual_revision",visible)
        self.assertTrue(all("y_mrad" not in row for row in visible["queries"]))
        self.assertTrue(all(v is None for v in oracle["reference"].values()))

    def test_overlap_and_tamper_rejected(self):
        visible,_=make("clean")
        visible["review"][0]["group_ref"]=visible["fit"][0]["group_ref"]
        row=visible["review"][0]
        row["digest"]=digest({k:v for k,v in row.items() if k!="digest"})
        with self.assertRaises(BoundaryError): validate_visible(visible)
        visible,_=make("clean")
        visible["review"][0]["z_mrad"]+=1
        with self.assertRaises(BoundaryError): validate_visible(visible)

    def test_known_declared_revision_mismatch_rejected(self):
        visible,_=make("clean")
        row=visible["review"][0]
        row["revision"]="fixture.rev0"
        row["digest"]=digest({k:v for k,v in row.items() if k!="digest"})
        with self.assertRaises(BoundaryError): validate_visible(visible)

    def test_json_guard(self):
        for raw in (b'{"x":1,"x":2}',b'{"x":NaN}',b"x"*65537):
            with self.assertRaises(BoundaryError): load(raw)

    def test_q_r_independent_reasons(self):
        row={"z_mrad":100,"w_mrad":None,"ell":"fixture.rev0"}
        self.assertEqual(q_reasons(row,True,True,"fixture.rev1"),
                         ["Q_MISSING","R_MISMATCH"])

class ActualOwner(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=run(PROP)
        cls.cases={r["visible"]["case_ref"]:r for r in cls.report["cases"]}

    def arm(self,case,arm):
        return self.cases[case]["prediction"]["arms"][arm]

    def test_smoke_scope_and_no_full_mode(self):
        self.assertEqual(self.report["case_count"],5)
        self.assertEqual(self.report["scheduled_queries"],10)
        self.assertEqual(self.report["arm_query_count"],60)
        self.assertFalse(self.report["full_grid_executed"])
        self.assertFalse(self.report["study_result"])
        runner=Path(__file__).with_name("run_smoke.py")
        cp=subprocess.run([sys.executable,"-I","-B",str(runner),"--full"],
                          capture_output=True,timeout=10)
        self.assertNotEqual(cp.returncode,0)

    def test_child_optimization_and_semantic_commitment(self):
        self.assertEqual(self.report["environment"]["optimization"],sys.flags.optimize)
        self.assertEqual(len(self.report["semantic_sha256"]),64)
        for case in self.cases.values():
            self.assertEqual(case["prediction"]["optimization"],sys.flags.optimize)

    def test_actual_frozen_model_does_not_cross_revision(self):
        p=self.arm("clean","B0")["predictions"][0]
        self.assertEqual(p["decision"],"ABSTAIN")
        self.assertEqual(p["native"]["prediction_status"],"OUTSIDE_DECLARED_CONTEXT")
        self.assertIsNone(p["native"]["expected_delta_rad"])

    def test_clean_actual_median_and_counter(self):
        for arm in ("A000","A111"):
            a=self.arm("clean",arm)
            self.assertEqual(F(a["positive_estimate_rad"]),F(3,20))
            self.assertEqual(a["predictions"][0]["decision"],"PREDICT")
        self.assertTrue(self.arm("clean","A111")["counter_pass"])

    def test_lineage_and_quality_have_separate_effects(self):
        self.assertEqual(F(self.arm("lineage","A000")["positive_estimate_rad"]),F(125,1000))
        self.assertEqual(F(self.arm("lineage","A010")["positive_estimate_rad"]),F(149,1000))
        self.assertEqual(F(self.arm("witness","A100")["positive_estimate_rad"]),F(185,2000))
        self.assertEqual(F(self.arm("witness","A010")["positive_estimate_rad"]),F(127,1000))

    def test_counter_refusal_preserves_native_output(self):
        a=self.arm("counter","A111")
        self.assertFalse(a["counter_pass"])
        self.assertEqual(a["predictions"][0]["decision"],"ABSTAIN")
        self.assertEqual(a["predictions"][0]["reason"],"COUNTER_WITHHELD")
        self.assertEqual(a["predictions"][0]["native"]["prediction_status"],"PREDICTED_SYNTHETIC")
        self.assertEqual(F(a["predictions"][0]["native"]["expected_delta_rad"]),F(141,1000))

    def test_empty_fit_uses_native_insufficient_rows(self):
        a=self.arm("empty","A110")
        self.assertIsNone(a["positive_estimate_rad"])
        self.assertEqual(a["predictions"][0]["native"]["prediction_status"],
                         "INSUFFICIENT_TRAINING_ROWS")

    def test_missing_reference_is_not_zero(self):
        metrics=self.cases["empty"]["assessment"]["metrics"]
        self.assertEqual(metrics["A000"]["loss_bounds_mrad"],["0","100"])
        self.assertEqual(metrics["A111"]["loss_bounds_mrad"],["40","40"])
        self.assertIsNone(metrics["A000"]["mae_mrad"])

    def test_no_native_authority_and_oracle_not_passed(self):
        for case in self.cases.values():
            self.assertFalse(case["assessment"]["study_result"])
            for arm in case["prediction"]["arms"].values():
                for p in arm["predictions"]:
                    self.assertFalse(p["native"]["grants_actuation"])
                    self.assertFalse(p["native"]["prediction_qualified"])
                    self.assertEqual(p["native"]["physical_execution"],"HOLD")
        v,o=make("clean")
        p=predict(v,PROP)
        o["reference"][v["queries"][0]["trial_ref"]]=0
        self.assertEqual(canonical(p),canonical(predict(v,PROP)))
        self.assertNotEqual(score(v,o,p),self.cases["clean"]["assessment"])

    def test_omitted_query_and_error_do_not_become_abstentions(self):
        c=self.cases["clean"]
        altered=deepcopy(c["prediction"])
        altered["arms"]["A000"]["predictions"].pop()
        with self.assertRaises(BoundaryError): score(c["visible"],c["oracle"],altered)
        altered=deepcopy(c["prediction"])
        altered["arms"]["A000"]["predictions"][0]["decision"]="ERROR"
        with self.assertRaises(BoundaryError): score(c["visible"],c["oracle"],altered)

if __name__=="__main__":
    unittest.main()

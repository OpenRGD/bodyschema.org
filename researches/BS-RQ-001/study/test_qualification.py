"""Off-grid interface/owner qualification; no actual SYN-01 rows."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import os
import subprocess
import sys
import unittest
from qualification_packet import normalized_visible,normalized_oracle,rational,ROWS
from qualification_fixtures import make
from qualification_predict import predict
from qualification_run import run,score
from smoke_contract import BoundaryError,canonical,digest

PROP=os.environ.get("BS_PROP_CHECKOUT")
if not PROP:
    raise RuntimeError("actual owner checkout required")

class ClosedPackets(unittest.TestCase):
    def rehash(self,row):
        row["digest"]=digest({k:v for k,v in row.items() if k!="digest"})

    def test_exact_cardinality_and_half_mrad(self):
        v,o=make("fractional")
        p=normalized_visible(v)
        self.assertEqual({phase:len(p[phase]) for phase in ROWS},ROWS)
        self.assertEqual(p["review"][0]["z_mrad"],F(255,2))
        self.assertEqual(normalized_oracle(p,o)["reference"][v["queries"][-1]["trial_ref"]],None)
        self.assertEqual(v["review"][0]["z_mrad"],"255/2")

    def test_rational_canonical_and_nonfinite(self):
        for value in (True,127.5,"127.5","510/4","01","1/3","1/0","1001","NaN","-0"):
            with self.subTest(value=value),self.assertRaises(ValueError):
                rational(value)

    def test_oracle_and_reference_availability_not_visible(self):
        for key in ("latent_y_mrad","reference_mrad","actual_source_revision","available"):
            v,_=make("fractional")
            row=v["queries"][0];row[key]="128";self.rehash(row)
            with self.assertRaises(BoundaryError): normalized_visible(v)

    def test_tamper_and_declared_revision_mismatch(self):
        v,_=make("fractional")
        v["review"][0]["z_mrad"]="126"
        with self.assertRaises(BoundaryError): normalized_visible(v)
        v,_=make("fractional");row=v["review"][0]
        row["revision"]="fixture.rev0";self.rehash(row)
        with self.assertRaises(BoundaryError): normalized_visible(v)

    def test_phase_count_and_alias_rejected(self):
        v,_=make("fractional");v["queries"].pop()
        with self.assertRaises(BoundaryError): normalized_visible(v)
        v,_=make("fractional");v["counter"][0]=deepcopy(v["review"][0])
        with self.assertRaises(BoundaryError): normalized_visible(v)

    def test_actual_grid_identity_not_admitted(self):
        v,_=make("fractional");v["case_ref"]="S1.b00"
        with self.assertRaises(BoundaryError): normalized_visible(v)
        with self.assertRaises(BoundaryError): predict(v,PROP)

class ActualInterface(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt=run(PROP)
        cls.cases={c["visible"]["case_ref"]:c for c in cls.receipt["cases"]}

    def arm(self,case,arm):
        return self.cases[case]["prediction"]["arms"][arm]

    def test_scope_and_child_optimization(self):
        r=self.receipt
        self.assertEqual((r["case_count"],r["fixture_rows"],r["scheduled_queries"],r["arm_query_slots"]),
                         (3,102,24,144))
        self.assertEqual(r["execution_admission"],"HOLD")
        self.assertFalse(r["full_grid_executed"])
        self.assertEqual(r["study_queries_evaluated"],0)
        self.assertEqual(r["optimization"],sys.flags.optimize)
        self.assertTrue(all(c["prediction"]["optimization"]==sys.flags.optimize for c in r["cases"]))

    def test_half_mrad_through_native_fit(self):
        a=self.arm("fractional","A111")
        self.assertEqual(F(a["positive_estimate_rad"]),F(51,400))
        self.assertEqual(a["predictions"][0]["native"]["expected_delta_rad"],"51/400")
        self.assertTrue(a["counter_pass"])
        self.assertEqual(self.arm("fractional","B0")["predictions"][0]["native"]["prediction_status"],
                         "OUTSIDE_DECLARED_CONTEXT")

    def test_lineage_and_q_contrasts(self):
        self.assertEqual(F(self.arm("fractional","A000")["positive_estimate_rad"]),F(81,800))
        self.assertEqual(F(self.arm("fractional","A010")["positive_estimate_rad"]),F(51,400))
        self.assertEqual(F(self.arm("fractional","A100")["positive_estimate_rad"]),F(81,800))
        s=self.cases["fractional"]["score"]
        self.assertEqual(set(s["policy_contrasts"]),{"Q_R0","Q_R1","R_Q0","R_Q1","C"})
        self.assertEqual(s["illustrative_comparison"]["scheduled"],8)
        self.assertEqual(s["illustrative_comparison"]["reference_count"],7)

    def test_withheld_native_candidate_retained(self):
        a=self.arm("withhold","A111")
        self.assertFalse(a["counter_pass"])
        self.assertTrue(all(p["decision"]=="ABSTAIN" and
                            p["native"]["prediction_status"]=="PREDICTED_SYNTHETIC"
                            for p in a["predictions"]))

    def test_insufficient_and_missing_reference(self):
        a=self.arm("insufficient","A110")
        self.assertIsNone(a["positive_estimate_rad"])
        self.assertTrue(all(r["native"]["prediction_status"]=="INSUFFICIENT_TRAINING_ROWS"
                            for r in a["predictions"]))
        m=self.cases["insufficient"]["score"]["metrics"]
        self.assertEqual(m["A000"]["loss_bounds_mrad"],["0","100"])
        self.assertEqual(m["A111"]["loss_bounds_mrad"],["40","40"])
        self.assertIsNone(m["A000"]["mae_mrad"])

    def test_oracle_change_does_not_change_prediction(self):
        c=self.cases["fractional"]
        o=deepcopy(c["oracle"]);o["reference"][c["visible"]["queries"][0]["trial_ref"]]="0"
        self.assertEqual(canonical(predict(c["visible"],PROP)),canonical(c["prediction"]))
        self.assertNotEqual(score(c["visible"],o,c["prediction"]),c["score"])

    def test_refuse_mutated_output_reasons_and_denominator(self):
        c=self.cases["fractional"]
        for mutation in ("omit","error","attempt","counter","authority"):
            out=deepcopy(c["prediction"]);a=out["arms"]["A111"]
            if mutation=="omit": a["predictions"].pop()
            elif mutation=="error": a["predictions"][0]["decision"]="ERROR"
            elif mutation=="attempt": a["attempts"][0]["reasons"]=["R_MISMATCH"]
            elif mutation=="counter": a["counter_pass"]=False
            else: a["predictions"][0]["native"]["grants_actuation"]=True
            with self.subTest(mutation=mutation),self.assertRaises(BoundaryError):
                score(c["visible"],c["oracle"],out)

    def test_no_full_run_option(self):
        p=Path(__file__).with_name("qualification_run.py")
        r=subprocess.run([sys.executable,"-I","-B",str(p),"--full"],capture_output=True,timeout=10)
        self.assertNotEqual(r.returncode,0)

if __name__=="__main__":
    unittest.main()

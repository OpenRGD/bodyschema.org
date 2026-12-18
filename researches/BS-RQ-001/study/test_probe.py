"""Independent authored exploratory design and structural pipeline checks."""
from copy import deepcopy
from fractions import Fraction as F
import os
import unittest
from probe_design import make,normalize,CONDITIONS,condition
from probe_identity import CASES
from probe_predict import predict
from probe_run import run
from block_reporting import manifest_scores
from syn01_candidate import admission,build_candidate_block,aggregate_candidate,refs,CASES as SYN_CASES
from smoke_contract import BoundaryError,digest,canonical
from study_plan import schedule

class Design(unittest.TestCase):
    def test_exact_schedule_and_namespace(self):
        self.assertEqual(len(SYN_CASES),224)
        self.assertEqual(refs("s0.b00","queries",0)["trial_ref"],
                         next(x["trial_ref"] for x in schedule() if x["phase"]=="FINAL"))
        self.assertEqual(len(CASES),20)
        self.assertTrue(all(sum(condition(c)==k for c in CASES)==4 for k in CONDITIONS))
        for c in CASES:
            p,o,l=make(c);normalize(p)
            self.assertEqual(len(l),34)
            self.assertEqual(len(o["reference"]),8)
            self.assertTrue(all(k.startswith("fixture.bsprobe01.") for k in l))

    def test_syn01_admission_hard_hold(self):
        for action,args in ((admission,()),(build_candidate_block,("s0.b00",)),(aggregate_candidate,([],))):
            with self.assertRaisesRegex(RuntimeError,"HOLD_SYN01"):
                action(*args)

    def test_truth_excluded_from_visible(self):
        p,o,l=make("p12")
        self.assertEqual(sum(v is None for v in o["reference"].values()),4)
        self.assertTrue(all("reference_mrad" not in r and "latent_y_mrad" not in r
                            for r in p["queries"]))
        row=p["queries"][0];row["reference_mrad"]="0"
        row["digest"]=digest({k:v for k,v in row.items() if k!="digest"})
        with self.assertRaises(BoundaryError): normalize(p)

    def test_separate_domains(self):
        p,_,_=make("p00");p["case_ref"]="s0.b00"
        with self.assertRaises(BoundaryError): normalize(p)

class Pipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=run(os.environ["BS_PROP_CHECKOUT"])
        cls.records=[r["score"] for r in cls.report["blocks"]]

    def test_complete_run_and_no_syn01(self):
        r=self.report
        self.assertEqual((r["block_count"],r["scheduled"],r["arm_query_slots"]),(20,160,960))
        self.assertEqual(r["syn01_generated"],0)
        self.assertFalse(r["syn01_executed"])
        self.assertFalse(r["scientific_acceptance"])
        self.assertEqual(sum(v["blocks"] for v in r["conditions"].values()),20)

    def test_shared_bias_is_not_magic(self):
        # Both witnesses share the bias; Q cannot detect this common-mode error.
        for r in self.report["blocks"]:
            if condition(r["visible"]["case_ref"])=="shared_error":
                a=r["prediction"]["arms"]
                self.assertEqual(a["A000"]["positive_estimate_rad"],a["A111"]["positive_estimate_rad"])
                self.assertTrue(a["A111"]["counter_pass"])

    def test_missing_and_no_imputation(self):
        g=self.report["conditions"]["missing_witness"]
        self.assertEqual(g["arms"]["A111"]["coverage"],"0")
        self.assertIsNone(g["arms"]["A111"]["mae_mrad"])
        self.assertEqual(g["arms"]["A111"]["loss_bounds_mrad"],["40","40"])
        self.assertEqual(g["arms"]["A000"]["reference_count"],16)

    def test_manifest_rejects_missing_duplicate_and_arm(self):
        for rows in (self.records[:-1],self.records[:-1]+[self.records[0]],list(reversed(self.records))):
            with self.assertRaises(ValueError): manifest_scores(rows,CASES)
        bad=deepcopy(self.records);bad[0]["metrics"].pop("A111")
        with self.assertRaises(ValueError): manifest_scores(bad,CASES)

    def test_primary_scope_not_claimed(self):
        self.assertEqual(self.report["scope"],"EXPLORATORY_SYNTHETIC_PROBE_ONLY")
        self.assertNotIn("candidate_decision",self.report)
        self.assertEqual(set(self.report["all"]["contrasts"]),
                         {"B1_B2","Q_R0","Q_R1","R_Q0","R_Q1","C"})

if __name__=="__main__": unittest.main()

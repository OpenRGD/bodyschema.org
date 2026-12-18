"""Readiness checks, not generation or scoring of the frozen grid."""
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile
from study_plan import config,schedule,preflight,verify_schedule
from draft_mechanism import signs,noise,noise_index,scale_endpoint,rad_decimal
from draft_aggregation import block_contrast,average_blocks,interaction_bounds,candidate_decision
from wheel_lock import make_lock

class Structure(unittest.TestCase):
    def test_exact_pins_and_counts(self):
        r=preflight()
        self.assertEqual(r["counts"]["blocks"],224)
        self.assertEqual(r["counts"]["scheduled_rows"],7616)
        self.assertEqual(r["counts"]["final_queries"],1792)
        self.assertEqual(r["counts"]["primary_final_queries"],768)
        self.assertEqual(r["counts"]["final_arm_query_slots"],10752)
        self.assertEqual(r["generated_observations"],0)
        self.assertEqual(r["evaluated_queries"],0)
        self.assertEqual(r["execution_admission"],"HOLD")

    def test_identity_only_and_determinism(self):
        rows=schedule()
        self.assertEqual(set(rows[0]),{"scenario","block","block_ref","phase","row_index",
                         "trial_ref","source_ref","group_ref","cohort_ref"})
        self.assertEqual(preflight(),preflight())
        self.assertEqual(len({r["trial_ref"] for r in rows}),7616)

    def test_duplicate_or_removed_schedule_rejected(self):
        rows=schedule()
        with self.assertRaises(ValueError):
            verify_schedule(rows[:-1],config())
        rows[-1]=rows[0]
        with self.assertRaises(ValueError):
            verify_schedule(rows,config())

class Arithmetic(unittest.TestCase):
    def test_half_mrad_not_rounded(self):
        self.assertEqual(scale_endpoint(F(102),1,0),F(255,2))
        self.assertEqual(rad_decimal(F(255,2)),"0.1275")
        self.assertEqual(rad_decimal(F(-255,2)),"-0.1275")
        self.assertEqual(rad_decimal(0),"0")
        with self.assertRaises(ValueError): rad_decimal(F(1,3))

    def test_off_grid_noise_primitive_and_s6_pair(self):
        # i=99 is not a study opportunity; no draft_row invocation.
        self.assertEqual(noise(2,1,99),(2,-2,0))
        for p in (0,1,2):
            self.assertEqual(noise(noise_index("S6",3,p),p,99),
                             noise(noise_index("S6",19,p),p,99))
        self.assertNotEqual(noise_index("S6",3,3),noise_index("S6",19,3))
        self.assertEqual(signs(3)[:4],signs(19)[:4])
        self.assertNotEqual(signs(3)[4],signs(19)[4])

    def test_missing_reference_bounds(self):
        b=block_contrast([100,100,None],[100,None,100],[None,None,None])
        self.assertEqual(b["delta_bounds_mrad"],["-100/3","100/3"])
        self.assertEqual(b["common_count"],0)
        self.assertIsNone(b["common_mae_gain_mrad"])

    def test_equal_block_not_row_weight(self):
        a=block_contrast([20],[0],[0])
        b=block_contrast([0]*3,[20]*3,[0]*3)
        r=average_blocks([a,b])
        self.assertEqual(r["delta_bounds_mrad"],["0","0"])
        self.assertEqual(r["common_mae_gain_mrad"],"0")
        self.assertEqual(r["scheduled"],4)

    def test_factorial_interval(self):
        self.assertEqual(interaction_bounds(["-2","3"],["4","7"]),["1","9"])

    def test_candidate_precedence_and_no_accuracy_overclaim(self):
        m={"delta_bounds_mrad":["6","9"],"coverage_B1":"1","coverage_B2":"1",
           "common_coverage":"1","common_mae_gain_mrad":"6"}
        kw=dict(integrity=True,wrong_B1="1/10",wrong_B2="0",correct_B1="1",correct_B2="1")
        self.assertEqual(candidate_decision(m,**kw)["decision"],"SYNTHETIC_DESIGN_SIGNAL")
        self.assertFalse(candidate_decision(m,**kw)["equal_coverage_accuracy_claim"])
        m["delta_bounds_mrad"]=["4","9"]
        self.assertEqual(candidate_decision(m,**kw)["decision"],"INCONCLUSIVE_ON_GRID")
        m["coverage_B2"]="1/2"
        self.assertEqual(candidate_decision(m,**kw)["decision"],"NOT_SUPPORTED_ON_GRID")
        self.assertEqual(candidate_decision({},**(kw|{"integrity":False}))["decision"],"HOLD_INTEGRITY")

class WheelLock(unittest.TestCase):
    def test_metadata_and_exact_hash(self):
        # Tiny artificial ZIP fixture, never installed.
        with TemporaryDirectory() as tmp:
            root=Path(tmp); wheels=root/"wheels"; wheels.mkdir()
            req=root/"req.txt"; req.write_text("demo==1.0\n",encoding="utf-8")
            p=wheels/"demo-1.0-py3-none-any.whl"
            with ZipFile(p,"w") as z:
                z.writestr("demo-1.0.dist-info/METADATA","Name: demo\nVersion: 1.0\n")
            records,lock=make_lock(req,wheels)
            self.assertEqual(len(records),1)
            self.assertIn(records[0]["sha256"],lock)
            req.write_text("demo==2.0\n",encoding="utf-8")
            with self.assertRaises(ValueError): make_lock(req,wheels)

if __name__=="__main__":
    unittest.main()

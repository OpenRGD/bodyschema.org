"""Visible-only subprocess; no generator, scenario labels or scorer truth."""
from pathlib import Path
import argparse
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fractions import Fraction as F
from exp03_identity import *
from exp03_interface import normalize,derive,normalize_derived
from exp03_certificate import certificate,gates,contains
from exact_units import rad_decimal
from native_policy import evaluate_arms
from smoke_contract import canonical,digest,load,MAX_BYTES,validate_native

def native_packet(visible,prop,*,namespace,schema,original):
    return {"schema":schema,"optimization":sys.flags.optimize,"case_ref":visible["case_ref"],
            "visible_sha256":digest(original),"arms":evaluate_arms(visible,prop,
                namespace=namespace,applied_mrad=INPUT,encode_rad=rad_decimal)}

def predict(bundle,prop):
    visible=normalize(bundle)
    raw=native_packet(visible,prop,namespace=NS,schema=PREDICTION_SCHEMA,original=bundle["visible"])
    review=certificate(visible["review"],bundle["declared_lambdas"])
    joint=certificate(visible["review"]+visible["counter"],bundle["declared_lambdas"])
    decision=gates(review,joint)
    derived=None; bias=None; lineage=None; output=None
    if decision=="CANDIDATE":
        derived,lineage,bias=derive(bundle,review)
        output=native_packet(normalize_derived(derived),prop,namespace=DERIVED_NS,
                             schema=DERIVED_PREDICTION_SCHEMA,original=derived)
        a=output["arms"]["A000"]
        values=[validate_native(p["native"]) for p in a["predictions"]]
        if any(v is None for v in values):
            decision="NATIVE_REFUSAL"
        elif not all(any(contains(joint,v-BASE,F(bias),l) for l in bundle["declared_lambdas"])
                         for v in values):
            decision="COUNTER_CANDIDATE_INCOMPATIBLE"
        else:
            decision="BOUNDED_CORRECTED"
    return {"scope":SCOPE,"optimization":sys.flags.optimize,"input_sha256":digest(bundle),
            "raw":raw,"review_certificate":review,"joint_certificate":joint,
            "decision":decision,"derived":derived,"lineage":lineage,"bias_midpoint":bias,
            "derived_native":output,"physical_qualified":False}

def main():
    p=argparse.ArgumentParser(description="fixed EXP-03 predictor; no SYN-01")
    p.add_argument("--prop",required=True);args=p.parse_args()
    print(canonical(predict(load(sys.stdin.buffer.read(MAX_BYTES+1)),args.prop)).decode("ascii"))

if __name__=="__main__": main()

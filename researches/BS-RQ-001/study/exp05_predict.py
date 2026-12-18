"""EXP-05 visible-only native correction; no generator or full evidence store."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import argparse
from fractions import Fraction as F
from exp05_identity import *
from exp05_policy import normalize,verify_transcript
from exp03_interface import derive
from exp03_certificate import contains
from qualification_packet import normalize_packet
from native_policy import evaluate_arms
from exact_units import rad_decimal
from smoke_contract import fields,canonical,digest,load,MAX_BYTES,validate_native

def native_packet(visible,prop,*,namespace,schema,original):
    return {"schema":schema,"optimization":sys.flags.optimize,"case_ref":visible["case_ref"],
            "visible_sha256":digest(original),"arms":evaluate_arms(visible,prop,
                namespace=namespace,applied_mrad=INPUT,encode_rad=rad_decimal)}

def normalize_derived(packet,policy):
    return normalize_packet(packet,schema=derived_schema(policy),cases=CASES,
                            ref_factory=derived_refs(policy),applied=INPUT)

def candidate(bundle,s,policy,prop):
    decision=s["gate"];derived=lineage=bias=native=None
    if decision=="CANDIDATE":
        derived,lineage,bias=derive(bundle,s["review"],ref_factory=derived_refs(policy),
                                    derived_schema=derived_schema(policy))
        native=native_packet(normalize_derived(derived,policy),prop,
                             namespace=derived_ns(policy),schema=derived_prediction_schema(policy),original=derived)
        values=[validate_native(r["native"]) for r in native["arms"]["A000"]["predictions"]]
        if any(v is None for v in values): decision="NATIVE_REFUSAL"
        elif not all(any(contains(s["joint"],v-BASE,F(bias),l) for l in s["lambdas"])
                     for v in values): decision="COUNTER_CANDIDATE_INCOMPATIBLE"
        else: decision="BOUNDED_CORRECTED"
    return {"state":s,"decision":decision,"derived":derived,"lineage":lineage,
            "bias_midpoint":bias,"derived_native":native}

def predict(payload,prop):
    fields(payload,("bundle","transcripts"))
    bundle=payload["bundle"];transcripts=payload["transcripts"]
    fields(transcripts,POLICIES)
    v=normalize(bundle)
    raw=native_packet(v,prop,namespace=NS,schema=RAW_SCHEMA,original=bundle["visible"])
    states={p:verify_transcript(bundle,transcripts[p],p) for p in POLICIES}
    return {"scope":SCOPE,"optimization":sys.flags.optimize,"input_sha256":digest(payload),"raw":raw,
            "candidates":{p:candidate(bundle,s,p,prop) for p,s in states.items()},
            "physical_qualified":False,"scientific_acceptance":False}

def main():
    p=argparse.ArgumentParser(description="fixed EXP-05 visible-only prediction")
    p.add_argument("--prop",required=True);args=p.parse_args()
    print(canonical(predict(load(sys.stdin.buffer.read(MAX_BYTES+1)),args.prop)).decode("ascii"))
if __name__=="__main__": main()

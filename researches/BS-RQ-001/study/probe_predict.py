"""Visible-only exploratory predictor; no generator or oracle import."""
from pathlib import Path
import argparse
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from qualification_packet import normalize_packet
from exact_units import rad_decimal
from native_policy import evaluate_arms
from smoke_contract import load,MAX_BYTES,canonical,digest
# These identity constants contain no scenario or response truth.
from probe_identity import CASES,SCHEMA,PREDICTION_SCHEMA,NS,INPUT,refs

def predict(packet,prop):
    visible=normalize_packet(packet,schema=SCHEMA,cases=CASES,ref_factory=refs,applied=INPUT)
    return {"schema":PREDICTION_SCHEMA,"optimization":sys.flags.optimize,
            "case_ref":visible["case_ref"],"visible_sha256":digest(packet),
            "arms":evaluate_arms(visible,prop,namespace=NS,applied_mrad=INPUT,encode_rad=rad_decimal)}

def main():
    p=argparse.ArgumentParser(description="fixed exploratory probe predictor")
    p.add_argument("--prop",required=True)
    args=p.parse_args()
    print(canonical(predict(load(sys.stdin.buffer.read(MAX_BYTES+1)),args.prop)).decode("ascii"))

if __name__=="__main__": main()

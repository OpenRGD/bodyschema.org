"""Off-grid visible-only subprocess. No generator, oracle or full-run option."""
from pathlib import Path
import argparse
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from qualification_packet import (normalized_visible,NS,INPUT,PREDICTION_SCHEMA)
from exact_units import rad_decimal
from native_policy import evaluate_arms
from smoke_contract import load, MAX_BYTES, canonical, digest

def predict(packet,prop):
    visible=normalized_visible(packet)
    return {"schema":PREDICTION_SCHEMA,"optimization":sys.flags.optimize,
            "case_ref":visible["case_ref"],"visible_sha256":digest(packet),
            "arms":evaluate_arms(visible,prop,namespace=NS,
                                 applied_mrad=INPUT,encode_rad=rad_decimal)}

def main():
    parser=argparse.ArgumentParser(description="fixed off-grid interface qualification")
    parser.add_argument("--prop",required=True)
    args=parser.parse_args()
    packet=load(sys.stdin.buffer.read(MAX_BYTES+1))
    print(canonical(predict(packet,args.prop)).decode("ascii"))

if __name__=="__main__":
    main()

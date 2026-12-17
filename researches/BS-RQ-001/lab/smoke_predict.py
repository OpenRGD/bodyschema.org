"""Smoke predictor; original closed packet and receipt preserved."""
from pathlib import Path
import argparse
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))

from smoke_contract import INPUT_MRAD, MAX_BYTES, canonical, digest, load, rad, validate_visible
from native_policy import evaluate_arms, load_owner

def predict(visible, prop):
    validate_visible(visible)
    return {"schema":"BS-02A0-SMOKE-PREDICTION-V1",
            "optimization":sys.flags.optimize,
            "case_ref":visible["case_ref"],"visible_sha256":digest(visible),
            "arms":evaluate_arms(visible,prop,namespace="fixture.bs02a0",
                                 applied_mrad=INPUT_MRAD,encode_rad=rad)}

def main():
    parser = argparse.ArgumentParser(description="fixed offline smoke predictor")
    parser.add_argument("--prop",required=True)
    args = parser.parse_args()
    visible = load(sys.stdin.buffer.read(MAX_BYTES+1))
    print(canonical(predict(visible,args.prop)).decode("ascii"))

if __name__ == "__main__":
    main()

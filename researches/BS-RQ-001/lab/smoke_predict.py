"""Smoke predictor; reads only the visible packet on stdin."""
from dataclasses import asdict, replace
from fractions import Fraction
from pathlib import Path
import argparse
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))

from smoke_contract import (ARMS, INPUT_MRAD, PARAMS, MAX_BYTES, canonical, digest,
                            load, need, q_reasons, rad, validate_native,
                            validate_visible)
from owner_pins import verify

def load_owner(prop):
    source = verify(prop)
    sys.path.insert(0,str(source))
    from rgd_proprioception import expected_response as module
    need(Path(module.__file__).resolve() == source / "rgd_proprioception" / "expected_response.py",
         "owner module not from verified checkout")
    return module

def predict(visible, prop):
    validate_visible(visible)
    api = load_owner(prop)
    from rgd_proprioception.body_state import BodyScope, JointSlot
    from rgd_proprioception.response_evidence import TrialContext
    from rgd_proprioception.directional_response import SyntheticTrial, REFERENCE_ASSUMPTION
    from rgd_proprioception.conditional_response import ConditionCohort

    def context(revision, ref):
        # One synthetic declared context; case_ref is only an identity.
        return TrialContext(BodyScope("fixture.bs02a0.body."+visible["case_ref"], revision),
                            JointSlot("joint.a","coordinate.a","frame.a","APPLICABLE"),
                            ref,"a"*64,"fixture.bs02a0.condition",
                            "fixture.bs02a0.method","fixture.bs02a0.cal")
    def fit(phase, rows, arm):
        revision = visible["fit_revision"] if phase == "fit" else visible["target_revision"]
        ctx = context(revision,"fixture.bs02a0.anchor."+phase)
        trials = tuple(SyntheticTrial(replace(ctx,trial_ref=row["trial_ref"]),
                        rad(INPUT_MRAD),rad(INPUT_MRAD),rad(0),rad(row["z_mrad"]),
                        "COMPLETE","NOT_REQUESTED") for row in rows)
        cohort = ConditionCohort("fixture.bs02a0.cohort."+arm+"."+phase,ctx,
                                  "fixture.pose","fixture.load",rad(INPUT_MRAD),rad(0),trials)
        return api.fit_expected_response(cohort,reference_assumption=REFERENCE_ASSUMPTION)
    def query(model, row, applied=INPUT_MRAD, before=0):
        q = api.PredictionQuery(context(row["revision"],row["trial_ref"]),
                                "fixture.pose","fixture.load",rad(applied),rad(before))
        native = api.predict_expected_response(model,q)
        validate_native(native)
        return native
    need(sys.flags.optimize in (0,1), "unreviewed optimization level")
    output = {"schema":"BS-02A0-SMOKE-PREDICTION-V1",
              "optimization":sys.flags.optimize,
              "case_ref":visible["case_ref"],"visible_sha256":digest(visible),"arms":{}}
    for arm in ARMS:
        frozen = arm == "B0"
        q,r,c = (False,False,False) if frozen else tuple(ch == "1" for ch in arm[1:])
        phase = "fit" if frozen else "review"
        attempts = []
        chosen = []
        for row in visible[phase]:
            reasons = q_reasons(row,q,r,visible["target_revision"]) if not frozen else []
            attempts.append({"trial_ref":row["trial_ref"],"reasons":reasons})
            if not reasons:
                chosen.append(row)
        model = fit(phase,chosen,arm)
        # Native model contains both directions. No reimplementation of fit.
        positive = next(e for e in model.estimates if e.direction == "POSITIVE")
        c_rows = []
        c_values = []
        c_pass = None
        if c:
            for row in visible["counter"]:
                reasons = q_reasons(row,q,r,visible["target_revision"])
                native = query(model,row) if not reasons else None
                value = validate_native(native) if native is not None else None
                c_rows.append({"trial_ref":row["trial_ref"],"reasons":reasons,
                               "native":native})
                if not reasons:
                    c_values.append(None if value is None else abs(value-row["w_mrad"]))
            c_pass = (len(c_values)>=2 and all(v is not None for v in c_values)
                      and sum(c_values)/len(c_values)<=PARAMS["c"])
        predictions = []
        for row in visible["queries"]:
            native = query(model,row,row["input_mrad"],row["before_mrad"])
            value = validate_native(native)
            withheld = c_pass is False
            decision = "PREDICT" if value is not None and not withheld else "ABSTAIN"
            reason = ("COUNTER_WITHHELD" if withheld else native["prediction_status"])
            predictions.append({"trial_ref":row["trial_ref"],"decision":decision,
                                "reason":reason,"native":native})
        output["arms"][arm] = {"model_ref":model.model_ref,
            "estimates":[asdict(e) for e in model.estimates],
            "positive_estimate_rad":positive.expected_delta_rad,
            "attempts":attempts,"counter_pass":c_pass,"counter_rows":c_rows,
            "predictions":predictions}
    return output

def main():
    parser = argparse.ArgumentParser(description="fixed offline smoke predictor")
    parser.add_argument("--prop",required=True)
    args = parser.parse_args()
    visible = load(sys.stdin.buffer.read(MAX_BYTES+1))
    print(canonical(predict(visible,args.prop)).decode("ascii"))

if __name__ == "__main__":
    main()

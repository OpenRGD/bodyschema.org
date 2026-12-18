"""Shared native fit/predict and Q/R/C policy; not a study runner."""
from dataclasses import asdict, replace
from pathlib import Path
import sys
from smoke_contract import ARMS, EXTENDED_ARMS, need, policy_flags, policy_reasons, counter_disposition, validate_native
from owner_pins import verify

def load_owner(prop):
    source = verify(prop)
    sys.path.insert(0,str(source))
    from rgd_proprioception import expected_response as module
    need(Path(module.__file__).resolve() == source / "rgd_proprioception" / "expected_response.py",
         "owner module not from verified checkout")
    return module

def evaluate_arms(visible, prop, *, namespace, applied_mrad, encode_rad):
    """Internal shared policy; caller must first validate its own closed packet.

    Only the original smoke, off-grid qualification and bounded exploratory
    namespaces are admitted. SYN-01 remains excluded; no operational authority.
    """
    domains={("fixture.bs02a0",250):("clean","lineage","witness","counter","empty"),
             ("fixture.bs02a11",275):("fractional","withhold","insufficient"),
             ("fixture.bsprobe01",325):tuple("p"+str(i).zfill(2) for i in range(20)),
             ("fixture.bsprobe02",350):tuple("e"+str(i).zfill(3) for i in range(227)),
             ("fixture.bsprobe03",375):tuple("x"+str(i).zfill(3) for i in range(116)),
             ("fixture.bsprobe03d",375):tuple("x"+str(i).zfill(3) for i in range(116)),
             ("fixture.bsprobe04",425):tuple("q"+str(i).zfill(3) for i in range(128))}
    for suffix in ("d4","d5","d6"):
        domains[("fixture.bsprobe04"+suffix,425)]=domains[("fixture.bsprobe04",425)]
    domains[("fixture.bsprobe05",450)]=tuple("v"+str(i).zfill(3) for i in range(138))
    for suffix in ("d0","d1","d2","d3"):
        domains[("fixture.bsprobe05"+suffix,450)]=domains[("fixture.bsprobe05",450)]
    need((namespace,applied_mrad) in domains,"unreviewed fixture domain")
    need(type(visible["case_ref"]) is str and
         visible["case_ref"] in domains[(namespace,applied_mrad)],"unreviewed fixture identity")
    api = load_owner(prop)
    from rgd_proprioception.body_state import BodyScope, JointSlot
    from rgd_proprioception.response_evidence import TrialContext
    from rgd_proprioception.directional_response import SyntheticTrial, REFERENCE_ASSUMPTION
    from rgd_proprioception.conditional_response import ConditionCohort

    def context(revision, ref):
        # One synthetic declared context; case_ref is only an identity.
        return TrialContext(BodyScope(namespace+".body."+visible["case_ref"], revision),
                            JointSlot("joint.a","coordinate.a","frame.a","APPLICABLE"),
                            ref,"a"*64,namespace+".condition",
                            namespace+".method",namespace+".cal")
    def fit(phase, rows, arm):
        revision = visible["fit_revision"] if phase == "fit" else visible["target_revision"]
        ctx = context(revision,namespace+".anchor."+phase)
        trials = tuple(SyntheticTrial(replace(ctx,trial_ref=row["trial_ref"]),
                        encode_rad(applied_mrad),encode_rad(applied_mrad),encode_rad(0),encode_rad(row["z_mrad"]),
                        "COMPLETE","NOT_REQUESTED") for row in rows)
        cohort = ConditionCohort(namespace+".cohort."+arm+"."+phase,ctx,
                                  "fixture.pose","fixture.load",encode_rad(applied_mrad),encode_rad(0),trials)
        return api.fit_expected_response(cohort,reference_assumption=REFERENCE_ASSUMPTION)
    def query(model, row, applied=applied_mrad, before=0):
        q = api.PredictionQuery(context(row["revision"],row["trial_ref"]),
                                "fixture.pose","fixture.load",encode_rad(applied),encode_rad(before))
        native = api.predict_expected_response(model,q)
        validate_native(native)
        return native
    need(sys.flags.optimize in (0,1), "unreviewed optimization level")
    output = {}
    arm_set=(EXTENDED_ARMS if namespace in ("fixture.bsprobe02","fixture.bsprobe03","fixture.bsprobe04")
             else ("B0","A000") if namespace in ("fixture.bsprobe03d","fixture.bsprobe04d4",
                                                "fixture.bsprobe04d5","fixture.bsprobe04d6") else ARMS)
    if namespace=="fixture.bsprobe05" or namespace in tuple("fixture.bsprobe05d"+str(i) for i in range(4)):
        arm_set=("B0","A000")
    for arm in arm_set:
        frozen = arm == "B0"
        q,r,c,t = policy_flags(arm)
        phase = "fit" if frozen else "review"
        attempts = []
        chosen = []
        for row in visible[phase]:
            reasons = policy_reasons(row,q,r,t,visible["target_revision"]) if not frozen else []
            attempts.append({"trial_ref":row["trial_ref"],"reasons":reasons})
            if not reasons:
                chosen.append(row)
        model = fit(phase,chosen,arm)
        # Native model contains both directions. No reimplementation of fit.
        positive = next(e for e in model.estimates if e.direction == "POSITIVE")
        c_rows = []
        c_values = []
        t_values = []
        c_pass = None
        if c:
            for row in visible["counter"]:
                reasons = policy_reasons(row,q,r,t,visible["target_revision"])
                native = query(model,row) if not reasons else None
                value = validate_native(native) if native is not None else None
                c_rows.append({"trial_ref":row["trial_ref"],"reasons":reasons,
                               "native":native})
                if not reasons:
                    c_values.append(None if value is None else abs(value-row["w_mrad"]))
                    if t:
                        t_values.append(None if value is None else abs(value-row["t_mrad"]))
            c_pass = counter_disposition(c_values,t_values,t)
        predictions = []
        for row in visible["queries"]:
            native = query(model,row,row["input_mrad"],row["before_mrad"])
            value = validate_native(native)
            withheld = c_pass is False
            decision = "PREDICT" if value is not None and not withheld else "ABSTAIN"
            reason = ("COUNTER_WITHHELD" if withheld else native["prediction_status"])
            predictions.append({"trial_ref":row["trial_ref"],"decision":decision,
                                "reason":reason,"native":native})
        output[arm] = {"model_ref":model.model_ref,
            "estimates":[asdict(e) for e in model.estimates],
            "positive_estimate_rad":positive.expected_delta_rad,
            "attempts":attempts,"counter_pass":c_pass,"counter_rows":c_rows,
            "predictions":predictions}
    return output

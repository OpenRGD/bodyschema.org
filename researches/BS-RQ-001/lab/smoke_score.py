"""Research-only exact score; no estimator, owner status or authority."""
from fractions import Fraction as F
from smoke_contract import (ARMS, PARAMS, REVISIONS, FALSE_FLAGS, digest, fields,
                            mrad, need, validate_native, validate_visible)

def loss(p, y, a=PARAMS["a"], cap=PARAMS["cap"]):
    if p is None:
        return F(a),F(a)
    if y is None:
        return F(0),F(cap)
    v = min(abs(F(p)-y),F(cap))
    return v,v

def difference(p1,p2,y,a=PARAMS["a"]):
    if p1 == p2:
        return F(0),F(0)
    lo1,hi1=loss(p1,y,a)
    lo2,hi2=loss(p2,y,a)
    return lo1-hi2,hi1-lo2

def mean(xs):
    return sum(xs,F(0))/len(xs) if xs else None

def enc(x):
    return None if x is None else str(x)

def validate_oracle(visible, oracle):
    fields(oracle,("case_ref","actual_revision","nominal_mrad","change_mrad","reference"))
    need(oracle["case_ref"] == visible["case_ref"], "oracle case mismatch")
    need(oracle["actual_revision"] in REVISIONS,"oracle revision invalid")
    mrad(oracle["nominal_mrad"]);mrad(oracle["change_mrad"])
    refs = [row["trial_ref"] for row in visible["queries"]]
    fields(oracle["reference"],refs)
    for value in oracle["reference"].values():
        mrad(value,optional=True)

def accepted(row):
    fields(row,("trial_ref","decision","reason","native"))
    value=validate_native(row["native"])
    need(row["trial_ref"] == row["native"]["trial_ref"],"native trial mismatch")
    need(row["decision"] in ("PREDICT","ABSTAIN"),"unexpected decision (not abstention)")
    if row["decision"] == "PREDICT":
        need(value is not None and row["reason"]=="PREDICTED_SYNTHETIC","invalid acceptance")
        return value
    need(row["reason"]=="COUNTER_WITHHELD" or
         (value is None and row["reason"]==row["native"]["prediction_status"]),
         "invalid abstention")
    return None

def compare(p1,p2,y,a=PARAMS["a"]):
    need(len(p1)==len(p2)==len(y) and len(y)>0,"scheduled denominator mismatch")
    diffs=[difference(x,z,t,a) for x,z,t in zip(p1,p2,y)]
    common=[abs(x-t)-abs(z-t) for x,z,t in zip(p1,p2,y)
            if x is not None and z is not None and t is not None]
    n=len(y)
    return {"scheduled":n,"delta_bounds_mrad":[enc(mean([d[0] for d in diffs])),
                                                 enc(mean([d[1] for d in diffs]))],
            "common_count":len(common),"common_mae_gain_mrad":enc(mean(common)),
            "coverage_B1":enc(F(sum(x is not None for x in p1),n)),
            "coverage_B2":enc(F(sum(x is not None for x in p2),n)),
            "reference_count":sum(t is not None for t in y)}

def score(visible,oracle,output):
    validate_visible(visible); validate_oracle(visible,oracle)
    return score_validated(visible,oracle,output,
                           schema="BS-02A0-SMOKE-PREDICTION-V1",
                           input_digest=digest(visible),
                           evidence_class="SMOKE_CONFORMANCE_ONLY")

def score_validated(visible,oracle,output,*,schema,input_digest,evidence_class,arms=ARMS):
    """Internal exact scoring after caller's packet/oracle validation."""
    fields(output,("schema","case_ref","visible_sha256","arms","optimization"))
    need(type(output["optimization"]) is int and output["optimization"] in (0,1),
         "unreviewed child optimization")
    need(output["schema"]==schema and
         output["case_ref"]==visible["case_ref"] and
         output["visible_sha256"]==input_digest,"prediction input binding")
    fields(output["arms"],arms)
    refs=[r["trial_ref"] for r in visible["queries"]]
    y=[oracle["reference"][r] for r in refs]
    metrics={}; values={}
    fit_ref=output["arms"]["B0"]["positive_estimate_rad"]
    need(fit_ref is not None,"smoke fit unavailable")
    historic=F(fit_ref)*1000
    for arm in arms:
        a=output["arms"][arm]
        fields(a,("model_ref","estimates","positive_estimate_rad","attempts",
                  "counter_pass","counter_rows","predictions"))
        rows=a["predictions"]
        need(type(rows) is list and [row["trial_ref"] for row in rows]==refs,
             "missing/reordered/extra scheduled query")
        if arm in ("A111","A111T"):
            need(type(a["counter_pass"]) is bool,"counter disposition missing")
        else:
            need(a["counter_pass"] is None and not a["counter_rows"],"unexpected counter policy")
        for row in rows:
            need(row["native"]["model_ref"]==a["model_ref"],"native model mismatch")
            need((row["reason"]=="COUNTER_WITHHELD")== (a["counter_pass"] is False),
                 "counter status mismatch")
        p=[accepted(row) for row in rows]
        values[arm]=p
        err=[x-t for x,t in zip(p,y) if x is not None and t is not None]
        ls=[loss(x,t) for x,t in zip(p,y)]
        candidate=a["positive_estimate_rad"]
        estimate=F(candidate)*1000 if candidate is not None else None
        if arm=="B0" or estimate is None or a["counter_pass"] is False:
            proposal="NO_PROPOSAL"
        elif abs(estimate-historic)<PARAMS["proposal"]:
            proposal="NO_PROPOSAL"
        else:
            proposal="REVIEW_CHANGE"
        truth_changed=oracle["actual_revision"]!=visible["fit_revision"]
        if proposal=="NO_PROPOSAL":
            classification="MISSED_CHANGE" if truth_changed else "NO_UNNECESSARY_PROPOSAL"
        elif not truth_changed:
            classification="INCORRECT_PROPOSAL"
        else:
            correct=((estimate-historic)*oracle["change_mrad"]>0 and
                     abs(estimate-oracle["nominal_mrad"])<=PARAMS["target_error"])
            classification="CORRECT_PROPOSAL" if correct else "INCORRECT_PROPOSAL"
        metrics[arm]={"scheduled":len(y),"prediction_count":sum(x is not None for x in p),
                      "reference_count":sum(t is not None for t in y),
                      "compared_count":len(err),
                      "mae_mrad":enc(mean([abs(e) for e in err])),
                      "signed_bias_mrad":enc(mean(err)),
                      "max_abs_error_mrad":enc(max(map(abs,err)) if err else None),
                      "exceedance_count":sum(abs(e)>PARAMS["exceedance"] for e in err),
                      "loss_bounds_mrad":[enc(mean([v[0] for v in ls])),
                                           enc(mean([v[1] for v in ls]))],
                      "proposal":proposal,"proposal_classification":classification}
    return {"case_ref":visible["case_ref"],"metrics":metrics,
            "illustrative_comparison":compare(values["A000"],values["A111"],y),
            "sensitivity":{str(a):compare(values["A000"],values["A111"],y,a)
                           for a in (0,20,60,100)},
            "evidence_class":evidence_class,"study_result":False}

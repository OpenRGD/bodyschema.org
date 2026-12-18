"""Scorer: independent synthetic truth is available here, not in the predictor."""
from collections import Counter
from fractions import Fraction as F
from exp03_identity import *
from exp03_interface import normalize,derive,normalize_derived
from exp03_certificate import certificate,gates,contains
from exp03_design import factors,numeric_view
from qualification_packet import normalized_oracle,verify_policy_output
from smoke_contract import digest,fields,need,EXTENDED_ARMS,PARAMS
from smoke_score import accepted,score_validated,compare,loss,mean,enc
from draft_aggregation import average_blocks

POLICIES={"B1":"A000","B2":"A111","B3":"A111T"}
COSTS=(0,20,40,60,100)

def verify(bundle,out):
    v=normalize(bundle)
    fields(out,("scope","optimization","input_sha256","raw","review_certificate",
                "joint_certificate","decision","derived","lineage","bias_midpoint",
                "derived_native","physical_qualified"))
    need(out["scope"]==SCOPE and out["input_sha256"]==digest(bundle)
         and out["physical_qualified"] is False,"output binding")
    verify_policy_output(v,out["raw"],digest(bundle["visible"]),
                         prediction_schema=PREDICTION_SCHEMA,third=True)
    need(out["optimization"]==out["raw"]["optimization"],"raw mode mismatch")
    r=certificate(v["review"],bundle["declared_lambdas"])
    j=certificate(v["review"]+v["counter"],bundle["declared_lambdas"])
    need(out["review_certificate"]==r and out["joint_certificate"]==j,"certificate mismatch")
    decision=gates(r,j)
    values=[None]*8
    if decision=="CANDIDATE":
        p,lin,c=derive(bundle,r)
        need((p,lin,c)==(out["derived"],out["lineage"],out["bias_midpoint"]),"derived lineage mismatch")
        native=out["derived_native"]
        verify_policy_output(normalize_derived(p),native,digest(p),
                             prediction_schema=DERIVED_PREDICTION_SCHEMA,arms=("B0","A000"))
        need(out["optimization"]==native["optimization"],"derived mode mismatch")
        values=[accepted(q) for q in native["arms"]["A000"]["predictions"]]
        if any(x is None for x in values):
            decision="NATIVE_REFUSAL"
        elif not all(any(contains(j,x-BASE,F(c),l) for l in bundle["declared_lambdas"]) for x in values):
            decision="COUNTER_CANDIDATE_INCOMPATIBLE"
        else: decision="BOUNDED_CORRECTED"
    else:
        need(all(out[k] is None for k in ("derived","lineage","bias_midpoint","derived_native")),
             "unexpected correction on unresolved block")
    need(decision==out["decision"],"disposition mismatch")
    return v,values if decision=="BOUNDED_CORRECTED" else [None]*8

def assess(bundle,oracle,ledger,out):
    v,b4=verify(bundle,out);o=normalized_oracle(v,oracle)
    need(set(ledger)=={r["trial_ref"] for p in ("fit","review","counter","queries") for r in v[p]},
         "truth ledger coverage")
    raw=score_validated(v,o,out["raw"],schema=PREDICTION_SCHEMA,
                        input_digest=digest(bundle["visible"]),evidence_class=SCOPE,arms=EXTENDED_ARMS)
    f=factors(v["case_ref"])
    y=[o["reference"][q["trial_ref"]] for q in v["queries"]]
    values={name:[accepted(p) for p in out["raw"]["arms"][arm]["predictions"]]
            for name,arm in POLICIES.items()}
    values["B4"]=b4
    metrics={}
    for name,p in values.items():
        e=[x-t for x,t in zip(p,y) if x is not None and t is not None]
        ls=[loss(x,t) for x,t in zip(p,y)]
        if name!="B4":
            cls=raw["metrics"][POLICIES[name]]["proposal_classification"]
        else:
            est=p[0]
            historic=F(out["raw"]["arms"]["B0"]["positive_estimate_rad"])*1000
            proposed=est is not None and abs(est-historic)>=PARAMS["proposal"]
            if not proposed:
                cls="MISSED_CHANGE" if f["delta"] else "NO_UNNECESSARY_PROPOSAL"
            elif not f["delta"]: cls="INCORRECT_PROPOSAL"
            elif (est-historic)*f["delta"]>0 and abs(est-o["nominal_mrad"])<=PARAMS["target_error"]:
                cls="CORRECT_PROPOSAL"
            else: cls="INCORRECT_PROPOSAL"
        metrics[name]={"scheduled":8,"predictions":sum(x is not None for x in p),
            "compared":len(e),"abs_errors_mrad":[enc(abs(x)) for x in e],
            "loss_bounds_mrad":[enc(mean([x[i] for x in ls])) for i in (0,1)],
            "proposal":cls,"mae_mrad":enc(mean([abs(x) for x in e]))}
    r=out["review_certificate"];j=out["joint_certificate"]
    actual="POSITIVE_CHANGE" if f["delta"]>0 else "NEGATIVE_CHANGE" if f["delta"]<0 else "NO_MATERIAL_CHANGE"
    stable=f["bias"]==f["counter_bias"]
    included=contains(r,f["delta"],f["bias"],f["true_lambda"])
    joint_included=stable and contains(j,f["delta"],f["bias"],f["true_lambda"])
    state_ok=None if r["state"] in ("UNRESOLVED","MODEL_INCONSISTENT") else r["state"]==actual
    bounds=j["delta_bounds"]
    actual_in_projection=bounds is not None and F(bounds[0])<=f["delta"]<=F(bounds[1])
    return {"case_ref":v["case_ref"],"factors":f,"decision":out["decision"],
            "review_state":r["state"],"joint_state":j["state"],"review_hypotheses":r["hypotheses"],
            "joint_hypotheses":j["hypotheses"],"review_delta_bounds":r["delta_bounds"],
            "review_bias_bounds":r["bias_bounds"],"joint_delta_bounds":bounds,
            "joint_bias_bounds":j["bias_bounds"],"truth_in_review_set":included,
            "truth_in_joint_set":joint_included,"true_delta_in_joint_projection":actual_in_projection,
            "constant_model_valid":stable,"declared_lambda_valid":f["true_lambda"] in f["declared_lambdas"],
            "decisive_state_correct":state_ok,"metrics":metrics,
            "B2_B4":compare(values["B2"],b4,y),"B3_B4":compare(values["B3"],b4,y),
            "sensitivity":{str(a):compare(values["B2"],b4,y,a) for a in COSTS}}

def group(rows):
    need(bool(rows),"empty analysis group")
    n=len(rows)*8
    policies={}
    for name in (*POLICIES,"B4"):
        ms=[r["metrics"][name] for r in rows]
        errors=[F(e) for m in ms for e in m["abs_errors_mrad"]]
        policies[name]={"coverage":enc(F(sum(m["predictions"] for m in ms),n)),
                        "compared":len(errors),"mae_mrad":enc(mean(errors)),
                        "max_error_mrad":enc(max(errors) if errors else None),
                        "loss_bounds_mrad":[enc(mean([F(m["loss_bounds_mrad"][i]) for m in ms])) for i in (0,1)],
                        "proposals":dict(Counter(m["proposal"] for m in ms))}
    return {"blocks":len(rows),"scheduled":n,"policies":policies,
            "decision_counts":dict(Counter(r["decision"] for r in rows)),
            "review_state_counts":dict(Counter(r["review_state"] for r in rows)),
            "joint_state_counts":dict(Counter(r["joint_state"] for r in rows)),
            "multiple_review_hypotheses":sum(len(r["review_hypotheses"])>1 for r in rows),
            "truth_in_review":sum(r["truth_in_review_set"] for r in rows),
            "truth_in_joint":sum(r["truth_in_joint_set"] for r in rows),
            "true_delta_in_joint_projection":sum(r["true_delta_in_joint_projection"] for r in rows),
            "wrong_decisive_states":sum(r["decisive_state_correct"] is False for r in rows),
            "B2_B4":average_blocks([r["B2_B4"] for r in rows]),
            "B3_B4":average_blocks([r["B3_B4"] for r in rows]),
            "sensitivity":{str(a):average_blocks([r["sensitivity"][str(a)] for r in rows])
                           for a in COSTS}}

def summarize(blocks):
    rows=[b["score"] for b in blocks]
    need([r["case_ref"] for r in rows]==list(CASES),"complete fixed manifest")
    fac=[r for r in rows if r["factors"]["kind"]=="factorial"]
    need(len(fac)==108,"factorial denominator")
    strata=[]
    for l in LAMBDAS:
        for available in (True,False):
            for assumption in ("known","unknown"):
                chosen=[r for r in fac if (r["factors"]["true_lambda"],r["factors"]["available"],
                                      r["factors"]["assumption"])==(l,available,assumption)]
                need(len(chosen)==9,"stratum count")
                strata.append({"lambda":l,"available":available,"assumption":assumption,**group(chosen)})
    alias=blocks[-2:]
    need(numeric_view(alias[0]["bundle"])==numeric_view(alias[1]["bundle"]),"alias view mismatch")
    a,b=[x["prediction"] for x in alias]
    need(a["review_certificate"]==b["review_certificate"] and a["joint_certificate"]==b["joint_certificate"]
         and a["decision"]==b["decision"],"alias certificate differs")
    for arm in EXTENDED_ARMS:
        sig=lambda p:(p["positive_estimate_rad"],p["counter_pass"],
                       [(r["decision"],r["native"]["expected_delta_rad"]) for r in p["predictions"]])
        need(sig(a["raw"]["arms"][arm])==sig(b["raw"]["arms"][arm]),"alias native signature differs")
    return {"factorial":group(fac),"strata":strata,
            "by_state":{str(d):group([r for r in fac if r["factors"]["delta"]==d]) for d in (-36,0,36)},
            "challenges":{k:group([r for r in rows if r["factors"]["kind"]==k])
                          for k in ("wrong_coupling","counter_drift","alias")},
            "alias_equal_visible_and_policy":True,"inference":"FIXED_DESCRIPTIVE_GRID_ONLY"}

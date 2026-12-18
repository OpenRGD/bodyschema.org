"""Exact scoring, independent synthetic oracle and transcript verification."""
from collections import Counter
from fractions import Fraction as F
from exp04_identity import *
from exp04_policy import normalize,state,verify_transcript
from exp04_predict import normalize_derived
from exp03_interface import derive
from exp03_certificate import contains
from exp04_design import factors,numeric_view
from qualification_packet import normalized_oracle,verify_policy_output
from smoke_contract import digest,fields,need,EXTENDED_ARMS,PARAMS
from smoke_score import accepted,score_validated,compare,loss,mean,enc
from draft_aggregation import average_blocks

RAW={"B1":"A000","B2":"A111","B3":"A111T"}
COSTS=(0,20,40,60,100)
CREDIT_VALUES=(0,2,5)

def verify(payload,out,store):
    fields(payload,("bundle","transcripts"))
    bundle=payload["bundle"];transcripts=payload["transcripts"]
    v=normalize(bundle)
    fields(transcripts,ACQUISITION_POLICIES)
    fields(out,("scope","optimization","input_sha256","raw","candidates",
                "physical_qualified","scientific_acceptance"))
    need(out["scope"]==SCOPE and out["input_sha256"]==digest(payload)
         and out["physical_qualified"] is False and out["scientific_acceptance"] is False,
         "output binding")
    verify_policy_output(v,out["raw"],digest(bundle["visible"]),
                         prediction_schema=RAW_SCHEMA,third=True)
    need(out["optimization"]==out["raw"]["optimization"],"raw mode mismatch")
    fields(out["candidates"],("B4","B5","B6"))
    states={"B4":state(bundle,[],trust_hint=True)}
    for policy in ACQUISITION_POLICIES:
        for entry in transcripts[policy]:
            need(entry["kind"] in store and entry["record"]==store[entry["kind"]],
                 "broker transcript differs from fixed store")
        states[policy]=verify_transcript(bundle,transcripts[policy],policy)
    values={}
    for policy,s in states.items():
        a=out["candidates"][policy]
        fields(a,("state","decision","derived","lineage","bias_midpoint","derived_native"))
        need(a["state"]==s,"qualification state mismatch")
        decision=s["gate"];p=[None]*8
        if decision=="CANDIDATE":
            derived,lineage,c=derive(bundle,s["review"],ref_factory=derived_refs(policy),
                                      derived_schema=derived_schema(policy))
            need((derived,lineage,c)==(a["derived"],a["lineage"],a["bias_midpoint"]),
                 "derived lineage mismatch")
            n=a["derived_native"]
            verify_policy_output(normalize_derived(derived,policy),n,digest(derived),
                                 prediction_schema=derived_prediction_schema(policy),arms=("B0","A000"))
            need(out["optimization"]==n["optimization"],"derived mode mismatch")
            p=[accepted(q) for q in n["arms"]["A000"]["predictions"]]
            if any(x is None for x in p): decision="NATIVE_REFUSAL"
            elif not all(any(contains(s["joint"],x-BASE,F(c),l) for l in s["lambdas"]) for x in p):
                decision="COUNTER_CANDIDATE_INCOMPATIBLE"
            else: decision="BOUNDED_CORRECTED"
        else:
            need(all(a[k] is None for k in ("derived","lineage","bias_midpoint","derived_native")),
                 "unexpected correction")
        need(a["decision"]==decision,"candidate decision mismatch")
        values[policy]=p if decision=="BOUNDED_CORRECTED" else [None]*8
    return v,values

def assess(payload,oracle,ledger,store,out):
    v,values=verify(payload,out,store);o=normalized_oracle(v,oracle)
    need(set(ledger)=={r["trial_ref"] for p in ("fit","review","counter","queries") for r in v[p]},
         "truth ledger coverage")
    raw=score_validated(v,o,out["raw"],schema=RAW_SCHEMA,
                        input_digest=digest(payload["bundle"]["visible"]),evidence_class=SCOPE,
                        arms=EXTENDED_ARMS)
    values.update({name:[accepted(p) for p in out["raw"]["arms"][arm]["predictions"]]
                   for name,arm in RAW.items()})
    f=factors(v["case_ref"])
    y=[o["reference"][q["trial_ref"]] for q in v["queries"]]
    need(all(t is not None for t in y),"final reference inventory")
    historic=F(out["raw"]["arms"]["B0"]["positive_estimate_rad"])*1000
    metrics={}
    for name in POLICIES:
        p=values[name];e=[x-t for x,t in zip(p,y) if x is not None]
        if name in RAW:
            cls=raw["metrics"][RAW[name]]["proposal_classification"]
            spent=0;reads=[];decision="RAW_POLICY";qual=None
        else:
            a=out["candidates"][name];s=a["state"];est=p[0]
            proposed=est is not None and abs(est-historic)>=PARAMS["proposal"]
            if not proposed: cls="MISSED_CHANGE" if f["delta"] else "NO_UNNECESSARY_PROPOSAL"
            elif not f["delta"]: cls="INCORRECT_PROPOSAL"
            elif (est-historic)*f["delta"]>0 and abs(est-o["nominal_mrad"])<=PARAMS["target_error"]:
                cls="CORRECT_PROPOSAL"
            else: cls="INCORRECT_PROPOSAL"
            spent=s["spent"];reads=s["read"];decision=a["decision"]
            actual="POSITIVE_CHANGE" if f["delta"]>0 else "NEGATIVE_CHANGE" if f["delta"]<0 else "NO_MATERIAL_CHANGE"
            review=s["review"];joint=s["joint"]
            contained=contains(review,f["delta"],f["bias"],f["lambda"])
            stable=f["bias"]==f["counter_bias"]
            contained_joint=stable and contains(joint,f["delta"],f["bias"],f["lambda"])
            qual={"qualification":s["qualification"],"hint_status":s["hint_status"],
                  "events":s["scope_events"],"lambdas":s["lambdas"],"review_state":review["state"],
                  "joint_state":joint["state"],"hypotheses":review["hypotheses"],
                  "delta_bounds":review["delta_bounds"],"bias_bounds":review["bias_bounds"],
                  "truth_in_review":contained,"truth_in_joint":contained_joint,
                  "wrong_decisive_state":review["state"] not in ("UNRESOLVED","MODEL_INCONSISTENT")
                                          and review["state"]!=actual,
                  "accepted_outside_joint_truth":decision=="BOUNDED_CORRECTED" and not contained_joint}
        ls={str(cost):enc(mean([loss(x,t,cost)[0] for x,t in zip(p,y)])) for cost in COSTS}
        metrics[name]={"scheduled":8,"predictions":sum(x is not None for x in p),
                       "abs_errors_mrad":[enc(abs(x)) for x in e],"mae_mrad":enc(mean([abs(x) for x in e])),
                       "loss_mrad":ls,"proposal":cls,"credits":spent,"reads":reads,
                       "decision":decision,"qualification":qual}
    return {"case_ref":v["case_ref"],"factors":f,"metrics":metrics,
            "B4_B6":compare(values["B4"],values["B6"],y),
            "B5_B6":compare(values["B5"],values["B6"],y),
            "B2_B6":compare(values["B2"],values["B6"],y)}

def group(rows):
    need(bool(rows),"empty analysis group")
    n=len(rows)*8
    policies={}
    for name in POLICIES:
        ms=[r["metrics"][name] for r in rows]
        errors=[F(e) for m in ms for e in m["abs_errors_mrad"]]
        costs={str(a):enc(mean([F(m["loss_mrad"][str(a)]) for m in ms])) for a in COSTS}
        credit_mean=F(sum(m["credits"] for m in ms),len(rows))
        q=[m["qualification"] for m in ms if m["qualification"] is not None]
        policies[name]={"coverage":enc(F(sum(m["predictions"] for m in ms),n)),
                        "compared":len(errors),"mae_mrad":enc(mean(errors)),
                        "max_error_mrad":enc(max(errors) if errors else None),
                        "loss_mrad":costs,"mean_credits":enc(credit_mean),
                        "total_credits":sum(m["credits"] for m in ms),
                        "reads":dict(Counter(k for m in ms for k in m["reads"])),
                        "proposals":dict(Counter(m["proposal"] for m in ms)),
                        "decisions":dict(Counter(m["decision"] for m in ms)),
                        "adjusted_loss_at_a40":{str(v):enc(F(costs["40"])+v*credit_mean)
                                                for v in CREDIT_VALUES},
                        "hint_status":dict(Counter(x["hint_status"] for x in q)),
                        "qualification":dict(Counter(x["qualification"] for x in q)),
                        "truth_in_review":sum(x["truth_in_review"] for x in q) if q else None,
                        "truth_in_joint":sum(x["truth_in_joint"] for x in q) if q else None,
                        "wrong_decisive_states":sum(x["wrong_decisive_state"] for x in q) if q else None,
                        "accepted_outside_joint_truth":sum(x["accepted_outside_joint_truth"] for x in q) if q else None}
    return {"blocks":len(rows),"scheduled":n,"policies":policies,
            **{name:average_blocks([r[name] for r in rows]) for name in ("B4_B6","B5_B6","B2_B6")}}

def summarize(blocks):
    rows=[b["score"] for b in blocks]
    need([r["case_ref"] for r in rows]==list(CASES),"complete fixed manifest")
    fac=[r for r in rows if r["factors"]["kind"]=="factorial"]
    need(len(fac)==108,"factorial denominator")
    strata=[]
    for l in LAMBDAS:
        for t in (True,False):
            for resources in ("rich","scarce"):
                chosen=[r for r in fac if (r["factors"]["lambda"],r["factors"]["initial_t"],
                       r["factors"]["resources"])==(l,t,resources)]
                need(len(chosen)==9,"stratum count")
                strata.append({"lambda":l,"initial_t":t,"resources":resources,**group(chosen)})
    a,b=blocks[-2:]
    need(numeric_view(a["payload"]["bundle"])==numeric_view(b["payload"]["bundle"]),"alias view mismatch")
    for policy in ("B4","B5","B6"):
        x,y=[r["prediction"]["candidates"][policy] for r in (a,b)]
        # Ignore source identity in qualification events, preserve all numeric and policy dispositions.
        need(x["state"]==y["state"] and x["decision"]==y["decision"],"alias policy differs")
        need(x["bias_midpoint"]==y["bias_midpoint"],"alias correction differs")
        for r in (x,y):
            if r["derived_native"] is not None:
                need(r["derived_native"]["arms"]["A000"]["positive_estimate_rad"] is not None,
                     "unexpected alias candidate")
        if x["derived_native"] is not None:
            need(y["derived_native"] is not None and
                 x["derived_native"]["arms"]["A000"]["positive_estimate_rad"]==
                 y["derived_native"]["arms"]["A000"]["positive_estimate_rad"],"alias native difference")
    return {"factorial":group(fac),"strata":strata,
            "by_resources":{k:group([r for r in fac if r["factors"]["resources"]==k])
                            for k in ("rich","scarce")},
            "by_state":{str(d):group([r for r in fac if r["factors"]["delta"]==d]) for d in (-28,0,28)},
            "challenges":{k:group([r for r in rows if r["factors"]["kind"]==k])
                          for k in ("stale","conflict","deceptive","missing","drift","alias")},
            "alias_equal_visible_and_policy":True,"inference":"FIXED_DESCRIPTIVE_GRID_ONLY"}

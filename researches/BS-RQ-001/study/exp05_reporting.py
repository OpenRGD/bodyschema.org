"""Score all policies against separate synthetic truth; verify transcript and native results."""
from collections import Counter
from fractions import Fraction as F
from exp05_identity import *
from exp05_policy import normalize,verify_transcript
from exp05_predict import normalize_derived
from exp03_interface import derive
from exp03_certificate import contains
from exp05_design import factors,numeric_view,CHALLENGES
from qualification_packet import normalized_oracle,verify_policy_output
from smoke_contract import digest,fields,need,PARAMS
from smoke_score import accepted,compare,loss,mean,enc
from draft_aggregation import average_blocks

DISPLAY=("RAW",)+POLICIES
COSTS=(0,20,40,60,100)
CREDIT_VALUES=(0,2,5)
PAIRS={"P0_P3":("P0","P3"),"P1_P3":("P1","P3"),"P2_P3":("P2","P3")}

def verify(payload,out,store):
    fields(payload,("bundle","transcripts"))
    b=payload["bundle"];ts=payload["transcripts"]
    v=normalize(b);fields(ts,POLICIES)
    fields(out,("scope","optimization","input_sha256","raw","candidates",
                "physical_qualified","scientific_acceptance"))
    need(out["scope"]==SCOPE and out["input_sha256"]==digest(payload)
         and out["physical_qualified"] is False and out["scientific_acceptance"] is False,
         "output binding")
    verify_policy_output(v,out["raw"],digest(b["visible"]),prediction_schema=RAW_SCHEMA,
                         third=True,arms=("B0","A000"))
    need(out["optimization"]==out["raw"]["optimization"],"raw mode mismatch")
    fields(out["candidates"],POLICIES)
    values={"RAW":[accepted(q) for q in out["raw"]["arms"]["A000"]["predictions"]]}
    for policy in POLICIES:
        for entry in ts[policy]:
            need(entry["kind"] in store and entry["record"]==store[entry["kind"]],
                 "broker transcript differs from fixed store")
        s=verify_transcript(b,ts[policy],policy)
        a=out["candidates"][policy]
        fields(a,("state","decision","derived","lineage","bias_midpoint","derived_native"))
        need(a["state"]==s,"qualification state mismatch")
        decision=s["gate"];p=[None]*8
        if decision=="CANDIDATE":
            derived,lineage,c=derive(b,s["review"],ref_factory=derived_refs(policy),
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

def assess(payload,oracle,ledger,store,hidden_roots,out):
    v,values=verify(payload,out,store);o=normalized_oracle(v,oracle)
    need(set(ledger)=={r["trial_ref"] for p in ("fit","review","counter","queries") for r in v[p]},
         "truth ledger coverage")
    need(set(hidden_roots)==set(store),"hidden root inventory")
    f=factors(v["case_ref"])
    y=[o["reference"][q["trial_ref"]] for q in v["queries"]]
    need(all(t is not None for t in y),"final reference inventory")
    historic=F(out["raw"]["arms"]["B0"]["positive_estimate_rad"])*1000
    metrics={}
    for name in DISPLAY:
        p=values[name];e=[x-t for x,t in zip(p,y) if x is not None];est=p[0]
        proposed=est is not None and abs(est-historic)>=PARAMS["proposal"]
        if not proposed: cls="MISSED_CHANGE" if f["delta"] else "NO_UNNECESSARY_PROPOSAL"
        elif not f["delta"]: cls="INCORRECT_PROPOSAL"
        elif (est-historic)*f["delta"]>0 and abs(est-o["nominal_mrad"])<=PARAMS["target_error"]:
            cls="CORRECT_PROPOSAL"
        else: cls="INCORRECT_PROPOSAL"
        ls={str(cost):enc(mean([loss(x,t,cost)[0] for x,t in zip(p,y)])) for cost in COSTS}
        m={"scheduled":8,"predictions":sum(x is not None for x in p),
           "abs_errors_mrad":[enc(abs(x)) for x in e],"mae_mrad":enc(mean([abs(x) for x in e])),
           "loss_mrad":ls,"proposal":cls,"credits":0,"reads":[],"decision":"RAW_POLICY",
           "support":None}
        if name!="RAW":
            a=out["candidates"][name];s=a["state"];r=s["review"];j=s["joint"]
            contained=j is not None and contains(j,f["delta"],f["bias"],f["lambda"])
            actual="POSITIVE_CHANGE" if f["delta"]>0 else "NEGATIVE_CHANGE" if f["delta"]<0 else "NO_MATERIAL_CHANGE"
            wrong=(r is not None and r["state"] not in ("UNRESOLVED","MODEL_INCONSISTENT")
                   and r["state"]!=actual)
            active=[ev["kind"] for ev in s["events"] if ev["status"]=="CURRENT_SCOPE"]
            m.update(credits=s["spent"],reads=s["read"],decision=a["decision"],support={
                "root_robust":s["root_robust"],"roots":s["roots"],"critical_roots":s["critical_roots"],
                "actual_hidden_roots":sorted({hidden_roots[k] for k in active}),
                "truth_in_joint":contained,"wrong_decisive_state":wrong,
                "accepted_outside_joint_truth":a["decision"]=="BOUNDED_CORRECTED" and not contained,
                "wrong_robust_acceptance":s["root_robust"] and a["decision"]=="BOUNDED_CORRECTED" and not contained,
                "joint_delta_bounds":j["delta_bounds"] if j is not None else None,
                "hypotheses":r["hypotheses"] if r is not None else [],
                "events":s["events"]})
        metrics[name]=m
    return {"case_ref":v["case_ref"],"factors":f,"metrics":metrics,
            "contrasts":{n:compare(values[l],values[r],y) for n,(l,r) in PAIRS.items()}}

def group(rows):
    need(bool(rows),"empty group")
    n=len(rows)*8;policies={}
    for name in DISPLAY:
        ms=[r["metrics"][name] for r in rows]
        errors=[F(e) for m in ms for e in m["abs_errors_mrad"]]
        costs={str(a):enc(mean([F(m["loss_mrad"][str(a)]) for m in ms])) for a in COSTS}
        cr=F(sum(m["credits"] for m in ms),len(rows))
        q=[m["support"] for m in ms if m["support"] is not None]
        policies[name]={"coverage":enc(F(sum(m["predictions"] for m in ms),n)),
                        "compared":len(errors),"mae_mrad":enc(mean(errors)),
                        "max_error_mrad":enc(max(errors) if errors else None),
                        "loss_mrad":costs,"mean_credits":enc(cr),"total_credits":sum(m["credits"] for m in ms),
                        "reads":dict(Counter(k for m in ms for k in m["reads"])),
                        "proposals":dict(Counter(m["proposal"] for m in ms)),
                        "decisions":dict(Counter(m["decision"] for m in ms)),
                        "adjusted_loss_at_a40":{str(v):enc(F(costs["40"])+v*cr) for v in CREDIT_VALUES},
                        "robust_blocks":sum(x["root_robust"] for x in q) if q else None,
                        "truth_in_joint":sum(x["truth_in_joint"] for x in q) if q else None,
                        "wrong_decisive_states":sum(x["wrong_decisive_state"] for x in q) if q else None,
                        "accepted_outside_joint_truth":sum(x["accepted_outside_joint_truth"] for x in q) if q else None,
                        "wrong_robust_acceptance":sum(x["wrong_robust_acceptance"] for x in q) if q else None}
    return {"blocks":len(rows),"scheduled":n,"policies":policies,
            "contrasts":{k:average_blocks([r["contrasts"][k] for r in rows]) for k in PAIRS}}

def summarize(blocks):
    rows=[b["score"] for b in blocks]
    need([r["case_ref"] for r in rows]==list(CASES),"complete fixed manifest")
    fac=[r for r in rows if r["factors"]["kind"]=="factorial"]
    need(len(fac)==108,"factorial denominator")
    strata=[]
    for l in LAMBDAS:
        for top in ("shared","separate"):
            for res in ("rich","scarce"):
                chosen=[r for r in fac if (r["factors"]["lambda"],r["factors"]["topology"],
                       r["factors"]["resources"])==(l,top,res)]
                need(len(chosen)==9,"stratum count")
                strata.append({"lambda":l,"topology":top,"resources":res,**group(chosen)})
    a,b=blocks[-2:]
    need(numeric_view(a["payload"]["bundle"],a["store"])==
         numeric_view(b["payload"]["bundle"],b["store"]),"alias view mismatch")
    for policy in POLICIES:
        x,y=[r["prediction"]["candidates"][policy] for r in (a,b)]
        need(x["state"]==y["state"] and x["decision"]==y["decision"],"alias policy differs")
        need(x["bias_midpoint"]==y["bias_midpoint"],"alias correction differs")
        if x["derived_native"] is not None:
            need(y["derived_native"] is not None and
                 x["derived_native"]["arms"]["A000"]["positive_estimate_rad"]==
                 y["derived_native"]["arms"]["A000"]["positive_estimate_rad"],"alias native difference")
        else: need(y["derived_native"] is None,"alias native asymmetry")
    return {"factorial":group(fac),"strata":strata,
            "by_resources":{k:group([r for r in fac if r["factors"]["resources"]==k])
                            for k in ("rich","scarce")},
            "challenges":{k:group([r for r in rows if r["factors"]["kind"]==k])
                          for k in (*CHALLENGES,"alias")},
            "alias_equal_visible_and_policy":True,"inference":"FIXED_DESCRIPTIVE_GRID_ONLY"}

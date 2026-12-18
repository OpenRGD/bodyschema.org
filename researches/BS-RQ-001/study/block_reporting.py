"""Common block and group reporting; exact arithmetic and explicit manifests."""
from collections import Counter
from fractions import Fraction as F
from qualification_packet import normalized_oracle,verify_policy_output
from smoke_contract import digest,need,ARMS
from smoke_score import score_validated,accepted,compare,loss,mean,enc
from draft_aggregation import average_blocks,interaction_bounds,candidate_decision

CONTRASTS={"B1_B2":("A000","A111"),"Q_R0":("A000","A100"),
           "Q_R1":("A010","A110"),"R_Q0":("A000","A010"),
           "R_Q1":("A100","A110"),"C":("A110","A111")}
COSTS=(0,20,40,60,100)

def score_block(packet,oracle,ledger,output,*,normalize,prediction_schema,scope,
                arms=ARMS,contrasts=CONTRASTS,third=False):
    visible=normalize(packet)
    truth=normalized_oracle(visible,oracle)
    verify_policy_output(visible,output,digest(packet),prediction_schema=prediction_schema,third=third)
    baseline=score_validated(visible,truth,output,schema=prediction_schema,
                            input_digest=digest(packet),evidence_class=scope,arms=arms)
    all_refs={r["trial_ref"] for p in ("fit","review","counter","queries") for r in visible[p]}
    need(set(ledger)==all_refs,"source truth ledger coverage")
    values={arm:[accepted(r) for r in a["predictions"]] for arm,a in output["arms"].items()}
    refs=[r["trial_ref"] for r in visible["queries"]]
    y=[truth["reference"][k] for k in refs]
    metrics=baseline["metrics"]
    for arm,a in output["arms"].items():
        p=values[arm]
        signed=[x-t for x,t in zip(p,y) if x is not None and t is not None]
        attempts=a["attempts"]
        stale=[r for r in attempts if ledger[r["trial_ref"]]["stale_source"]]
        clean=[r for r in attempts if not ledger[r["trial_ref"]]["stale_source"]]
        metrics[arm].update({"uncapped_abs_errors_mrad":[enc(abs(v)) for v in signed],
             "signed_errors_mrad":[enc(v) for v in signed],
             "attempted":len(attempts),"accepted":sum(not r["reasons"] for r in attempts),
             "stale_attempted":len(stale),"stale_retained":sum(not r["reasons"] for r in stale),
             "nonstale_attempted":len(clean),"nonstale_retained":sum(not r["reasons"] for r in clean),
             "counter_attempted":len(a["counter_rows"]),
             "counter_compared":sum(r["native"] is not None and r["native"]["expected_delta_rad"] is not None
                                    for r in a["counter_rows"]),
             "abstention_reasons":dict(Counter(r["reason"] for r in a["predictions"] if r["decision"]=="ABSTAIN")),
             "query_losses":[[enc(t) for t in loss(x,ref)] for x,ref in zip(p,y)]})
    return {"case_ref":packet["case_ref"],"metrics":metrics,
            "contrasts":{name:compare(values[l],values[r],y) for name,(l,r) in contrasts.items()},
            "sensitivity":{str(a):compare(values["A000"],values["A111"],y,a) for a in COSTS},
            "visible_sha256":digest(packet),"oracle_sha256":digest({"oracle":oracle,"ledger":ledger}),
            "prediction_sha256":digest({k:v for k,v in output.items() if k!="optimization"}),
            "scope":scope}

def manifest_scores(records, expected, *, arms=ARMS, contrasts=CONTRASTS):
    """No dropping, reordering, duplicates or unplanned block substitutions."""
    need(type(records) is list and [x["case_ref"] for x in records]==list(expected),
         "block manifest mismatch")
    need(len(set(expected))==len(expected),"duplicate planned identity")
    for record in records:
        need(set(record["metrics"])==set(arms) and set(record["contrasts"])==set(contrasts)
             and set(record["sensitivity"])=={str(a) for a in COSTS},"arm/contrast inventory")
        for arm,m in record["metrics"].items():
            need(m["scheduled"]==8 and 0<=m["compared_count"]<=m["prediction_count"]<=8
                 and 0<=m["reference_count"]<=8 and m["compared_count"]<=m["reference_count"],
                 "arm denominator")
        for c in list(record["contrasts"].values())+list(record["sensitivity"].values()):
            need(c["scheduled"]==8,"paired denominator")
    return records

def group(records,*,arms=ARMS,contrast_names=CONTRASTS):
    need(bool(records),"empty group")
    contrasts={name:average_blocks([r["contrasts"][name] for r in records]) for name in contrast_names}
    metrics={}
    for arm in arms:
        ms=[r["metrics"][arm] for r in records]
        pred=sum(m["prediction_count"] for m in ms); n=sum(m["scheduled"] for m in ms)
        errs=[F(x) for m in ms for x in m["uncapped_abs_errors_mrad"]]
        signed=[F(x) for m in ms for x in m["signed_errors_mrad"]]
        need(len(errs)==sum(m["compared_count"] for m in ms)==len(signed),"error count")
        proposal=Counter(m["proposal_classification"] for m in ms)
        why=Counter()
        for m in ms: why.update(m["abstention_reasons"])
        totals={k:sum(m[k] for m in ms) for k in ("attempted","accepted","stale_attempted",
                  "stale_retained","nonstale_attempted","nonstale_retained","counter_attempted",
                  "counter_compared","reference_count","exceedance_count")}
        metrics[arm]={"scheduled":n,"predictions":pred,"coverage":enc(F(pred,n)),
                      "compared":len(errs),"mae_mrad":enc(mean(errs)),
                      "signed_bias_mrad":enc(mean(signed)),
                      "max_abs_error_mrad":enc(max(errs)) if errs else None,
                      "loss_bounds_mrad":[enc(mean([F(m["loss_bounds_mrad"][i]) for m in ms])) for i in (0,1)],
                      "proposal_counts":dict(proposal),"abstention_reasons":dict(why),**totals}
    return {"blocks":len(records),"scheduled":len(records)*8,"arms":metrics,"contrasts":contrasts,
            "sensitivity":{str(a):average_blocks([r["sensitivity"][str(a)] for r in records]) for a in COSTS},
            "qr_interaction_bounds_mrad":interaction_bounds(contrasts["Q_R0"]["delta_bounds_mrad"],
                                                          contrasts["Q_R1"]["delta_bounds_mrad"])}

def syn01_report(records,expected,scenario_of):
    """Candidate full aggregation, no generation or execution authority.

    Called only after future admission and complete manifest verification.
    """
    records=manifest_scores(records,expected)
    need(len(records)==224,"full manifest size")
    partition={s:[r for r in records if scenario_of(r["case_ref"])==s] for s in ("S0","S1","S2","S3","S4","S5","S6")}
    need(all(len(v)==32 for v in partition.values()),"scenario count")
    primary=group(partition["S1"]+partition["S2"]+partition["S4"])
    controls=group(partition["S0"]+partition["S3"])
    def rate(g,arm,klass): return F(g["arms"][arm]["proposal_counts"].get(klass,0),g["blocks"])
    decision=candidate_decision(primary["contrasts"]["B1_B2"],integrity=True,
        wrong_B1=rate(controls,"A000","INCORRECT_PROPOSAL"),
        wrong_B2=rate(controls,"A111","INCORRECT_PROPOSAL"),
        correct_B1=rate(primary,"A000","CORRECT_PROPOSAL"),
        correct_B2=rate(primary,"A111","CORRECT_PROPOSAL"))
    return {"scenarios":{s:group(rows) for s,rows in partition.items()},
            "primary":primary,"negative_controls":controls,"full":group(records),
            "candidate_decision":decision,"scientific_acceptance":False}

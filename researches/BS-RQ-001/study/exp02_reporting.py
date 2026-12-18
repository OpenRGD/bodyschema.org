"""EXP-02 research summaries on complete fixed groups, no inferential claim."""
from fractions import Fraction as F
from collections import Counter
from block_reporting import score_block,manifest_scores,group,CONTRASTS,COSTS
from smoke_contract import EXTENDED_ARMS,need,digest
from smoke_score import accepted,compare,enc
from draft_aggregation import average_blocks
from exp02_design import normalize,factors,SCOPE,numeric_view
from exp02_identity import CASES,PREDICTION_SCHEMA

PAIRS={**CONTRASTS,"B2_B3":("A111","A111T"),"B1_B3":("A000","A111T")}
DISPLAY={"B0":"B0","B1":"A000","B2":"A111","B3":"A111T"}

def assess(packet,oracle,ledger,output):
    r=score_block(packet,oracle,ledger,output,normalize=normalize,
                  prediction_schema=PREDICTION_SCHEMA,scope=SCOPE,
                  arms=EXTENDED_ARMS,contrasts=PAIRS,third=True)
    v=normalize(packet)
    y=[F(oracle["reference"][q["trial_ref"]]) for q in v["queries"]]
    values={arm:[accepted(p) for p in a["predictions"]] for arm,a in output["arms"].items()}
    r["third_sensitivity"]={str(a):compare(values["A111"],values["A111T"],y,a) for a in COSTS}
    r["third_available_review"]=sum(q["t_mrad"] is not None for q in v["review"])
    r["third_available_counter"]=sum(q["t_mrad"] is not None for q in v["counter"])
    for arm,a in output["arms"].items():
        m=r["metrics"][arm]
        attempts=a["attempts"]
        dirty=[x for x in attempts if F(ledger[x["trial_ref"]]["common_bias_mrad"])!=0]
        clean=[x for x in attempts if F(ledger[x["trial_ref"]]["common_bias_mrad"])==0]
        m.update({"biased_attempted":len(dirty),"biased_retained":sum(not x["reasons"] for x in dirty),
                  "unbiased_attempted":len(clean),"unbiased_retained":sum(not x["reasons"] for x in clean),
                  "review_rejection_reasons":dict(Counter(reason for x in attempts for reason in x["reasons"])),
                  "counter_withheld":a["counter_pass"] is False})
    return r

def compact_group(rows):
    g=group(rows,arms=EXTENDED_ARMS,contrast_names=PAIRS)
    arms={}
    for arm,m in g["arms"].items():
        ms=[r["metrics"][arm] for r in rows]
        arms[arm]={**m,**{k:sum(x[k] for x in ms) for k in ("biased_attempted","biased_retained",
                  "unbiased_attempted","unbiased_retained","counter_withheld")}}
    return {**g,"arms":arms,
            "third_available_review":sum(x["third_available_review"] for x in rows),
            "third_available_counter":sum(x["third_available_counter"] for x in rows),
            "third_sensitivity":{str(a):average_blocks([r["third_sensitivity"][str(a)] for r in rows])
                                  for a in COSTS}}

def summarize(blocks):
    rows=[b["score"] for b in blocks]
    manifest_scores(rows,CASES,arms=EXTENDED_ARMS,contrasts=PAIRS)
    fac=[r for r in rows if factors(r["case_ref"])["kind"]=="factorial"]
    need(len(fac)==216,"factorial denominator")
    # Keep fixed strata, including missing third witnesses and unchanged controls.
    strata=[]
    for bias in (24,48):
        for lam in ("0","1/2","1"):
            for regime in ("mixed","uniform"):
                for avail in ("full","partial","absent"):
                    for changed in (False,True):
                        subset=[r for r in fac if all(factors(r["case_ref"])[k]==v for k,v in
                            {"bias_mrad":bias,"lambda":lam,"regime":regime,
                             "availability":avail,"changed":changed}.items())]
                        need(len(subset)==(4 if changed else 2),"stratum denominator")
                        strata.append({"bias_mrad":bias,"lambda":lam,"regime":regime,
                            "availability":avail,"changed":changed,**compact_group(subset)})
    marginal={}
    for key,vals in (("lambda",("0","1/2","1")),("availability",("full","partial","absent")),
                     ("regime",("mixed","uniform")),("bias_mrad",(24,48)),("changed",(False,True))):
        marginal[key]={str(v):compact_group([r for r in fac if factors(r["case_ref"])[key]==v])
                       for v in vals}
    clean={avail:compact_group([r for r in rows if factors(r["case_ref"])["kind"]=="clean"
                               and factors(r["case_ref"])["availability"]==avail])
           for avail in ("full","partial","absent")}
    alias=blocks[-2:]
    need([b["visible"]["case_ref"] for b in alias]==list(CASES[-2:]),"alias identity")
    need(numeric_view(alias[0]["visible"])==numeric_view(alias[1]["visible"]),"alias view mismatch")
    def predictive_signature(b):
        return {arm:{"estimate":a["positive_estimate_rad"],
                     "counter_pass":a["counter_pass"],
                     "decisions":[(r["decision"],r["reason"],r["native"]["expected_delta_rad"])
                                  for r in a["predictions"]]} for arm,a in b["prediction"]["arms"].items()}
    same=predictive_signature(alias[0])==predictive_signature(alias[1])
    need(same and alias[0]["oracle"]["actual_revision"]!=alias[1]["oracle"]["actual_revision"],
         "alias discrimination or truth mismatch")
    return {"factorial":compact_group(fac),"strata":strata,"marginals":marginal,"clean_controls":clean,
            "alias":{"visible_numeric_equal":True,"policy_outputs_equal_except_provenance":same,
                     "cases":[{"case_ref":b["visible"]["case_ref"],"factors":factors(b["visible"]["case_ref"]),
                               "actual_revision":b["oracle"]["actual_revision"],
                               "nominal_mrad":b["oracle"]["nominal_mrad"],
                               "arms":{a:{"estimate_rad":b["prediction"]["arms"][a]["positive_estimate_rad"],
                                          "proposal":b["score"]["metrics"][a]["proposal_classification"]}
                                       for a in EXTENDED_ARMS}} for b in alias]},
            "inference":"FIXED_DESCRIPTIVE_GRID_ONLY"}

"""Draft study analytics, reusing smoke loss/compare. No study invocation."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"lab"))
from smoke_score import compare, mean, enc
from study_plan import need

def rational(value):
    need(type(value) in (str,int,F),"exact rational only")
    return F(value)

def block_contrast(left,right,reference,a=40):
    """Paired complete opportunity set; no imputation or hidden exclusion."""
    vals=lambda x:[None if v is None else rational(v) for v in x]
    need(type(a) is int and 0<=a<=100,"abstention cost")
    return compare(vals(left),vals(right),vals(reference),a)

def average_blocks(blocks):
    """Descriptive equal-block aggregation; caller supplies full fixed set."""
    need(bool(blocks),"empty block set")
    for b in blocks:
        n=b["scheduled"]
        need(type(n) is int and n>0 and 0<=b["common_count"]<=b["reference_count"]<=n,
             "invalid block denominator")
        lo,hi=map(rational,b["delta_bounds_mrad"])
        need(-100<=lo<=hi<=100,"loss bounds")
        for key in ("coverage_B1","coverage_B2"):
            need(0<=rational(b[key])<=1,"coverage")
        need((b["common_mae_gain_mrad"] is None)==(b["common_count"]==0),
             "conditional common support")
    common=[rational(b["common_mae_gain_mrad"]) for b in blocks if b["common_count"]]
    return {"blocks":len(blocks),"scheduled":sum(b["scheduled"] for b in blocks),
            "delta_bounds_mrad":[enc(mean([rational(b["delta_bounds_mrad"][i])
                                           for b in blocks])) for i in (0,1)],
            "coverage_B1":enc(mean([rational(b["coverage_B1"]) for b in blocks])),
            "coverage_B2":enc(mean([rational(b["coverage_B2"]) for b in blocks])),
            "common_count":sum(b["common_count"] for b in blocks),
            "common_block_count":len(common),
            "common_coverage":enc(mean([F(b["common_count"],b["scheduled"]) for b in blocks])),
            "common_mae_gain_mrad":enc(mean(common)),
            "reference_count":sum(b["reference_count"] for b in blocks)}

def interaction_bounds(q_when_r_off,q_when_r_on):
    """Difference of paired Q contrasts, conservative interval arithmetic."""
    l0,h0=map(rational,q_when_r_off)
    l1,h1=map(rational,q_when_r_on)
    need(l0<=h0 and l1<=h1,"contrast order")
    return [enc(l1-h0),enc(h1-l0)]

def candidate_decision(metrics,*,integrity,wrong_B1,wrong_B2,correct_B1,correct_B2):
    """Candidate precedence only; requires reviewer acceptance before use."""
    need(type(integrity) is bool,"explicit integrity")
    if not integrity:
        return {"decision":"HOLD_INTEGRITY","equal_coverage_accuracy_claim":False}
    l,h=map(rational,metrics["delta_bounds_mrad"])
    c1,c2=map(rational,(metrics["coverage_B1"],metrics["coverage_B2"]))
    cc=rational(metrics["common_coverage"])
    w1,w2,t1,t2=map(rational,(wrong_B1,wrong_B2,correct_B1,correct_B2))
    need(l<=h and all(0<=x<=1 for x in (c1,c2,cc,w1,w2,t1,t2)),"invalid metrics")
    coverage_ok=c2>=F(3,4) and c1-c2<=F(1,10) and cc>=F(3,4)
    proposals_ok=w2<=F(1,10) and w2-w1<=F(1,20) and t1-t2<=F(1,10)
    gain=metrics["common_mae_gain_mrad"]
    common_ok=gain is not None and rational(gain)>5
    if not coverage_ok or not proposals_ok or h<=5:
        decision="NOT_SUPPORTED_ON_GRID"
    elif l<=5<h:
        decision="INCONCLUSIVE_ON_GRID"
    elif not common_ok:
        decision="NOT_SUPPORTED_ON_GRID"
    else:
        decision="SYNTHETIC_DESIGN_SIGNAL"
    return {"decision":decision,"coverage_ok":coverage_ok,"proposal_ok":proposals_ok,
            "conditional_common_mae_ok":common_ok,
            "equal_coverage_accuracy_claim":False,
            "coverage_rates_equal":c1==c2,
            "scientific_acceptance":False}

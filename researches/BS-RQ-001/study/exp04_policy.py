"""Closed fixture evidence and deterministic information-seeking policies.

Uses existing exact feasible-set solver. No physical qualification or
autonomous device action. A request reads one pre-generated synthetic record.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"lab"))
from copy import deepcopy
from fractions import Fraction as F
from exp04_identity import *
from exp03_certificate import certificate,gates
from qualification_packet import normalize_packet,rational,ROWS
from smoke_contract import fields,need,digest

def normalize(bundle):
    fields(bundle,("visible","declared_lambda","catalog"))
    need(type(bundle["declared_lambda"]) is str and bundle["declared_lambda"] in LAMBDAS,
         "unqualified coupling hint")
    fields(bundle["catalog"],ORDER)
    need(all(type(v) is bool for v in bundle["catalog"].values()),"catalog availability")
    v=normalize_packet(bundle["visible"],schema=SCHEMA,cases=CASES,
                       ref_factory=refs,applied=INPUT,third=True)
    has_t=[r["t_mrad"] is not None for p in ("review","counter") for r in v[p]]
    need(all(has_t) or not any(has_t),"initial witness completeness")
    need(not(all(has_t) and bundle["catalog"]["T"]),"duplicate witness acquisition")
    return v

def validate_evidence(case,kind,record):
    fields(record,("ref","kind","scope","payload","digest"))
    need(record["kind"]==kind and record["ref"]==evidence_ref(case,kind)
         and record["scope"] in (scope(case),scope(case)+".prior")
         and record["digest"]==digest({k:v for k,v in record.items() if k!="digest"}),
         "evidence identity or integrity")
    p=record["payload"]
    if kind=="Q":
        fields(p,("stimulus_mrad","responses_mrad"))
        need(p["stimulus_mrad"]==str(STIMULUS) and type(p["responses_mrad"]) is list
             and len(p["responses_mrad"])==2,"qualification shape")
        for value in p["responses_mrad"]: rational(value)
    elif kind=="A":
        fields(p,("review","counter"))
        for phase in ("review","counter"):
            need(type(p[phase]) is list and len(p[phase])==2,"direct anchor cardinality")
            for value in p[phase]: rational(value)
    else:
        fields(p,("review","counter"))
        for phase in ("review","counter"):
            need(type(p[phase]) is list and len(p[phase])==ROWS[phase],"witness cardinality")
            for value in p[phase]: rational(value)
    # Digest and matching scope are only local synthetic checks, not authority.
    return record

def qualify(record):
    q=[F(x) for x in record["payload"]["responses_mrad"]]
    return [l for l in LAMBDAS if all(abs(x-F(l)*STIMULUS)<=EPS for x in q)]

def state(bundle,history,*,trust_hint=False):
    """Derive current model only from visible observations and returned records."""
    v=normalize(bundle)
    case=v["case_ref"]; seen=set(); spent=0
    lambdas=[bundle["declared_lambda"]] if trust_hint else list(LAMBDAS)
    qualification="UNQUALIFIED_HINT"
    hint_status="NOT_TESTED"
    direct={"review":[],"counter":[]}
    repeats={"review":[],"counter":[]}
    events=[]
    qualified=False; invalid_q=False
    for entry in history:
        fields(entry,("kind","record"))
        kind=entry["kind"]
        need(kind in ORDER and bundle["catalog"][kind] and kind not in seen,
             "unscheduled or duplicate evidence read")
        seen.add(kind);spent+=COST[kind];need(spent<=BUDGET,"budget exceeded")
        record=validate_evidence(case,kind,entry["record"])
        if record["scope"]!=scope(case):
            events.append({"kind":kind,"status":"STALE_SCOPE"})
            if kind=="Q": qualification="STALE_SCOPE"
            continue
        p=record["payload"]
        if kind=="Q":
            candidates=qualify(record)
            if not candidates:
                qualification="QUALIFICATION_INCONSISTENT";hint_status="INVALID_QUALIFICATION_MODEL"
                invalid_q=True
            else:
                need(len(candidates)==1,"nonseparating qualification stimulus")
                lambdas=candidates;qualified=True;qualification="CONDITIONAL_SINGLETON"
                hint_status="SUPPORTED" if bundle["declared_lambda"] in lambdas else "INVALIDATED"
            events.append({"kind":kind,"status":qualification,"compatible_lambdas":candidates})
        elif kind=="T":
            for phase in ("review","counter"):
                for row,value in zip(v[phase],p[phase]): row["t_mrad"]=F(value)
            events.append({"kind":kind,"status":"TARGET_WITNESS_ADDED"})
        elif kind=="A":
            for phase in ("review","counter"): direct[phase]=[F(x) for x in p[phase]]
            events.append({"kind":kind,"status":"DIRECT_SYNTHETIC_REFERENCE_ADDED"})
        else:
            for phase in ("review","counter"):
                repeats[phase]=[{"z_mrad":F(x),"w_mrad":None,"t_mrad":None} for x in p[phase]]
            events.append({"kind":kind,"status":"REDUNDANT_REPEAT_ADDED"})
    review=v["review"]+repeats["review"]
    counter=v["counter"]+repeats["counter"]
    r=certificate(review,lambdas,direct=direct["review"])
    j=certificate(review+counter,lambdas,direct=direct["review"]+direct["counter"])
    gate=gates(r,j)
    # Joint emptiness is a contradiction even when REVIEW was already wide.
    if not j["regions"]: gate="MODEL_INCONSISTENT"
    if invalid_q: gate="QUALIFICATION_MODEL_INCONSISTENT"
    elif gate=="CANDIDATE" and not (trust_hint or qualified or direct["review"]):
        gate="ASSUMPTION_NOT_QUALIFIED"
    return {"gate":gate,"review":r,"joint":j,"lambdas":lambdas,"qualification":qualification,
            "hint_status":hint_status,"scope_events":events,"spent":spent,"remaining":BUDGET-spent,
            "read":list(seen_kind["kind"] for seen_kind in history),"third_present":any(
                x["t_mrad"] is not None for x in v["review"]),
            "has_direct":bool(direct["review"]),"q_qualified":qualified,
            "physical_qualified":False}

def choose(bundle,history,policy):
    need(policy in ACQUISITION_POLICIES,"unknown acquisition policy")
    s=state(bundle,history)
    if s["gate"] in ("CANDIDATE","MODEL_INCONSISTENT","QUALIFICATION_MODEL_INCONSISTENT"):
        return None,s
    avail={k for k in ORDER if bundle["catalog"][k] and k not in s["read"]
           and COST[k]<=s["remaining"]}
    if policy=="B5":
        # Stronger baseline than random: fixed qualification -> witness -> direct -> repeat.
        return next((k for k in ORDER if k in avail),None),s
    # Structural, non-optimal request heuristic. Never inspect unrequested values.
    if "Q" in avail and (s["third_present"] or "T" in avail):
        return "Q",s
    if s["q_qualified"] and s["lambdas"][0]!="1" and not s["third_present"] and "T" in avail:
        return "T",s
    if "A" in avail:
        return "A",s
    # Q/T without a usable complementary observation do not justify a correction;
    # if no independent reference remains, stop rather than buy redundant repeats.
    return None,s

def verify_transcript(bundle,history,policy):
    need(type(history) is list and len(history)<=len(ORDER),"bounded transcript")
    prefix=[]
    for entry in history:
        fields(entry,("kind","record"))
        expected,_=choose(bundle,prefix,policy)
        need(expected is not None and expected==entry["kind"],"request sequence mismatch")
        prefix.append(entry)
    next_request,s=choose(bundle,prefix,policy)
    need(next_request is None,"incomplete acquisition transcript")
    return s

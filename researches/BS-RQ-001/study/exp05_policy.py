"""Synthetic declared dependency graph, conditional certificates and budget policies.

All graph roots and evidence premises are declared synthetic information.
Disjoint declared roots do not establish true independence.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"lab"))
from fractions import Fraction as F
from exp05_identity import *
from exp03_certificate import certificate,gates
from qualification_packet import normalize_packet,rational
from smoke_contract import need,fields,digest

def graph_roots(graph,node):
    need(type(graph) is dict and 1<=len(graph)<=20,"graph bound")
    def visit(x,active):
        need(x in graph and x not in active,"unknown node or graph cycle")
        parents=graph[x]
        need(type(parents) is list and len(parents)<=4 and len(set(parents))==len(parents),
             "parent inventory")
        if not parents: return {x}
        return set().union(*(visit(p,active|{x}) for p in parents))
    return sorted(visit(node,set()))

def normalize(bundle):
    fields(bundle,("visible","catalog","dependency_graph"))
    fields(bundle["catalog"],ORDER)
    need(all(type(v) is bool for v in bundle["catalog"].values()),"catalog")
    graph=bundle["dependency_graph"]
    need(type(graph) is dict and all(type(k) is str and 0<len(k)<=64 and k.isascii()
                                    for k in graph),"graph identifiers")
    for node in graph: graph_roots(graph,node)
    need(all(k in graph and graph[k] for k in ORDER),"missing route ancestry")
    return normalize_packet(bundle["visible"],schema=SCHEMA,cases=CASES,
                            ref_factory=refs,applied=INPUT,third=True)

def validate_record(bundle,kind,r):
    case=bundle["visible"]["case_ref"]
    fields(r,("ref","kind","scope","route","payload","digest"))
    need(kind in ORDER and r["kind"]==r["route"]==kind and r["ref"]==evidence_ref(case,kind)
         and r["scope"] in (scope(case),scope(case)+".prior")
         and r["digest"]==digest({k:v for k,v in r.items() if k!="digest"}),
         "record identity or commitment")
    p=r["payload"]
    if kind.startswith("Q"):
        fields(p,("stimulus_mrad","responses_mrad"))
        need(p["stimulus_mrad"]==str(STIMULUS) and type(p["responses_mrad"]) is list
             and len(p["responses_mrad"])==2,"qualification shape")
        for value in p["responses_mrad"]: rational(value)
    else:
        fields(p,("review","counter"))
        for phase in ("review","counter"):
            need(type(p[phase]) is list and len(p[phase])==2,"anchor cardinality")
            for value in p[phase]: rational(value)
    return r

def qualify(record):
    q=[F(x) for x in record["payload"]["responses_mrad"]]
    return [l for l in LAMBDAS if all(abs(x-F(l)*STIMULUS)<=EPS for x in q)]

def available_records(bundle,history):
    need(type(history) is list and len(history)<=len(ORDER),"bounded transcript")
    seen=set();spent=0;good=[];events=[]
    for entry in history:
        fields(entry,("kind","record"))
        kind=entry["kind"]
        need(kind in ORDER and bundle["catalog"][kind] and kind not in seen,
             "unscheduled or duplicate record")
        seen.add(kind);spent+=COST[kind];need(spent<=BUDGET,"budget exceeded")
        r=validate_record(bundle,kind,entry["record"])
        roots=graph_roots(bundle["dependency_graph"],kind)
        stale=r["scope"]!=scope(bundle["visible"]["case_ref"])
        events.append({"kind":kind,"roots":roots,"status":"STALE_SCOPE" if stale else "CURRENT_SCOPE"})
        if not stale: good.append((kind,r,roots))
    return good,events,spent

def support(v,records):
    """Intersection of current qualification constraints, no truth labels."""
    allowed=list(LAMBDAS);direct={"review":[],"counter":[]}
    conflict=False
    for kind,r,_ in records:
        if kind.startswith("Q"):
            allowed=[l for l in allowed if l in qualify(r)]
            if not allowed: conflict=True
        else:
            for phase in direct: direct[phase].extend(F(x) for x in r["payload"][phase])
    if conflict:
        return {"gate":"QUALIFICATION_CONFLICT","lambdas":[],"review":None,"joint":None}
    # Each valid Q has a singleton because the three expected responses
    # are separated by 16 mrad, greater than twice the declared error bound.
    need(tuple(allowed)==LAMBDAS or len(allowed)==1,"unexpected coupling subset")
    r=certificate(v["review"],allowed,direct=direct["review"])
    j=certificate(v["review"]+v["counter"],allowed,direct=direct["review"]+direct["counter"])
    gate=gates(r,j)
    if not j["regions"]: gate="MODEL_INCONSISTENT"
    if gate=="CANDIDATE" and not records: gate="UNQUALIFIED"
    return {"gate":gate,"lambdas":allowed,"review":r,"joint":j}

def state(bundle,history,policy):
    need(policy in POLICIES,"unknown policy")
    v=normalize(bundle)
    records,events,spent=available_records(bundle,history)
    full=support(v,records)
    roots=sorted({root for _,_,rr in records for root in rr})
    deletions={}
    critical=[]
    if full["gate"]=="CANDIDATE":
        for root in roots:
            retained=[r for r in records if root not in r[2]]
            alt=support(v,retained)
            # Full feasible set is a subset of each deletion set.
            # Require quantitative narrowness and same body state even after
            # eliminating every record that depends on one declared root.
            ok=(alt["gate"]=="CANDIDATE" and
                alt["review"]["state"]==full["review"]["state"])
            deletions[root]={"dropped":[k for k,_,rr in records if root in rr],
                             "gate":alt["gate"],"review":alt["review"],
                             "joint":alt["joint"],"passes":ok}
            if not ok: critical.append(root)
    robust=full["gate"]=="CANDIDATE" and len(roots)>=2 and not critical
    gate=full["gate"]
    if gate=="CANDIDATE":
        if policy=="P1" and len(records)<2: gate="SECOND_RECORD_REQUIRED"
        elif policy in ("P2","P3") and not robust: gate="ROOT_FRAGILE"
    return {**full,"gate":gate,"full_gate":full["gate"],"policy":policy,
            "record_count":len(records),"roots":roots,"deletions":deletions,
            "critical_roots":critical,"root_robust":robust,
            "read":[e["kind"] for e in history],"spent":spent,"remaining":BUDGET-spent,
            "events":events,"physical_qualified":False}

def choose(bundle,history,policy):
    s=state(bundle,history,policy)
    if s["gate"] in ("CANDIDATE","QUALIFICATION_CONFLICT","MODEL_INCONSISTENT"):
        return None,s
    avail=[k for k in ORDER if bundle["catalog"][k] and k not in s["read"] and COST[k]<=s["remaining"]]
    if not avail: return None,s
    if policy!="P3": return avail[0],s
    if not s["read"] and "Q1" in avail: return "Q1",s
    # Direct anchors can separate delta from bias even at lambda=1;
    # another Q cannot do so when the coupling is already known to be 1.
    useful=[k for k in avail if k.startswith("A") or s["lambdas"]!=["1"]]
    if not useful: return None,s
    if s["full_gate"]=="CANDIDATE":
        deficits=set(s["critical_roots"])
        def benefit(k):
            return len(deficits-set(graph_roots(bundle["dependency_graph"],k)))
        useful=[k for k in useful if benefit(k)>0]
        if not useful: return None,s
        return min(useful,key=lambda k:(-benefit(k),COST[k],ORDER.index(k))),s
    # No narrow candidate yet: prefer a cheap Q if unknown coupling can
    # constrain the existing t, else a direct anchor. No hidden values used.
    if len(s["lambdas"])>1:
        qs=[k for k in useful if k.startswith("Q")]
        if qs: return min(qs,key=lambda k:(COST[k],ORDER.index(k))),s
    anchors=[k for k in useful if k.startswith("A")]
    return (min(anchors,key=lambda k:(COST[k],ORDER.index(k))) if anchors else None),s

def acquire(bundle,store,policy):
    """Broker consults only the requested synthetic record."""
    need(set(store)=={k for k,v in bundle["catalog"].items() if v},"store inventory")
    history=[]
    for _ in range(len(ORDER)+1):
        kind,_=choose(bundle,history,policy)
        if kind is None: return history
        history.append({"kind":kind,"record":store[kind]})
    raise RuntimeError("request loop exceeded")

def verify_transcript(bundle,history,policy):
    prefix=[]
    for entry in history:
        fields(entry,("kind","record"))
        kind,_=choose(bundle,prefix,policy)
        need(kind is not None and kind==entry["kind"],"request sequence mismatch")
        prefix.append(entry)
    kind,s=choose(bundle,prefix,policy)
    need(kind is None,"incomplete acquisition transcript")
    return s

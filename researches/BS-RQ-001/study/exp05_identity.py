"""EXP-05 fixed synthetic domain; no generator or truth."""
from exp03_identity import BASE,EPS,LAMBDAS
NS="fixture.bsprobe05"
SCHEMA="BS-EXP05-V1"
RAW_SCHEMA="BS-EXP05-RAW-V1"
SCOPE="EXPLORATORY_QUALIFICATION_CHAIN_ONLY"
INPUT=450
CASES=tuple("v"+str(i).zfill(3) for i in range(138))
ORDER=("Q1","Q2","A1","A2","Q3")
COST={"Q1":1,"Q2":1,"Q3":2,"A1":2,"A2":2}
BUDGET=5
STIMULUS=32
POLICIES=("P0","P1","P2","P3")
def refs_for(ns,case,phase,i):
    g=ns+"."+case+"."+phase
    return {"trial_ref":g+".trial."+str(i),"source_ref":g+".source."+str(i),"group_ref":g+".group"}
def refs(case,phase,i): return refs_for(NS,case,phase,i)
def derived_ns(policy): return NS+"d"+policy[-1]
def derived_refs(policy): return lambda case,phase,i: refs_for(derived_ns(policy),case,phase,i)
def derived_schema(policy): return "BS-EXP05-"+policy+"-DERIVED"
def derived_prediction_schema(policy): return "BS-EXP05-"+policy+"-NATIVE"
def scope(case): return NS+"."+case+".epoch.current"
def evidence_ref(case,kind): return NS+"."+case+".record."+kind

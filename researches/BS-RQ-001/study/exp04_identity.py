"""EXP-04 synthetic identities and fixed acquisition contract; no truth."""
from exp03_identity import BASE,EPS,LAMBDAS
SCHEMA="BS-EXP04-V1"
RAW_SCHEMA="BS-EXP04-RAW-PREDICTION-V1"
NS="fixture.bsprobe04"
INPUT=425
CASES=tuple("q"+str(i).zfill(3) for i in range(128))
SCOPE="EXPLORATORY_ASSUMPTION_QUALIFICATION_ONLY"
STIMULUS=32
BUDGET=4
COST={"Q":1,"T":1,"A":3,"R":1}
ORDER=("Q","T","A","R")
POLICIES=("B1","B2","B3","B4","B5","B6")
ACQUISITION_POLICIES=("B5","B6")
def scope(case): return NS+"."+case+".source-epoch.current"
def evidence_ref(case,kind): return NS+"."+case+".request."+kind
def refs_for(namespace,case,phase,i):
    g=namespace+"."+case+"."+phase
    return {"trial_ref":g+".trial."+str(i),"source_ref":g+".source."+str(i),
            "group_ref":g+".group"}
def refs(case,phase,i): return refs_for(NS,case,phase,i)
def derived_ns(policy): return NS+"d"+policy[-1]
def derived_schema(policy): return "BS-EXP04-"+policy+"-DERIVED-V1"
def derived_prediction_schema(policy): return "BS-EXP04-"+policy+"-DERIVED-PREDICTION-V1"
def derived_refs(policy):
    return lambda case,phase,i: refs_for(derived_ns(policy),case,phase,i)

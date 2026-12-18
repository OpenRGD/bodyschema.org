"""EXP-03 identity and declared synthetic assumptions; no truth or generator."""
SCHEMA="BS-EXP03-V1"
PREDICTION_SCHEMA="BS-EXP03-RAW-PREDICTION-V1"
DERIVED_SCHEMA="BS-EXP03-DERIVED-V1"
DERIVED_PREDICTION_SCHEMA="BS-EXP03-DERIVED-PREDICTION-V1"
NS="fixture.bsprobe03"
DERIVED_NS="fixture.bsprobe03d"
INPUT=375
BASE=160
EPS=2
BOUND=80
MATERIAL=8
WIDTH=8
LAMBDAS=("0","1/2","1")
CASES=tuple("x"+str(i).zfill(3) for i in range(116))
SCOPE="EXPLORATORY_CONDITIONAL_IDENTIFIABILITY_ONLY"

def _refs(ns,case,phase,i):
    g=ns+"."+case+"."+phase
    return {"trial_ref":g+".trial."+str(i),"source_ref":g+".source."+str(i),
            "group_ref":g+".group"}

def refs(case,phase,i): return _refs(NS,case,phase,i)
def derived_refs(case,phase,i): return _refs(DERIVED_NS,case,phase,i)

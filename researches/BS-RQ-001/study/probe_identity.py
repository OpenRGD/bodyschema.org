"""Identity-only exploratory domain: no mechanism or scorer data."""
SCHEMA="BS-EXP01-V1"
PREDICTION_SCHEMA="BS-EXP01-PREDICTION-V1"
NS="fixture.bsprobe01"
INPUT=325
CASES=tuple("p"+str(i).zfill(2) for i in range(20))
def refs(case,phase,i):
    g=NS+"."+case+"."+phase
    return {"trial_ref":g+".trial."+str(i),"source_ref":g+".source."+str(i),
            "group_ref":g+".group"}

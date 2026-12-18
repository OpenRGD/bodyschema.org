"""Identity-only EXP-02 scope; no scenario or response truth."""
SCHEMA="BS-EXP02-V1"
PREDICTION_SCHEMA="BS-EXP02-PREDICTION-V1"
NS="fixture.bsprobe02"
INPUT=350
CASES=tuple("e"+str(i).zfill(3) for i in range(227))
def refs(case,phase,i):
    g=NS+"."+case+"."+phase
    return {"trial_ref":g+".trial."+str(i),"source_ref":g+".source."+str(i),
            "group_ref":g+".group"}

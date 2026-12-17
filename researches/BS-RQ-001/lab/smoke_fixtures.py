"""Five independently authored smoke cases. Never generate SYN-01."""
from smoke_contract import (CASES, SCHEMA, INPUT_MRAD, REVISIONS, digest,
                            ref_parts, validate_visible)

R0, R1 = REVISIONS

def _row(case, phase, i, revision, **values):
    row = {**ref_parts(case, phase, i), "revision": revision, **values}
    return {**row, "digest": digest(row)}

def make(case):
    # These are independently specified tiny examples, not draws or rows from
    # the frozen 224-block design. "truth" only enters the scorer packet.
    choices = {
        "clean": (R1, [(140,140,R1),(150,150,R1),(160,160,R1)],
                  [(148,148,R1),(152,152,R1)], [149,151], R1,150,55),
        "lineage": (R1, [(100,100,R0),(102,102,R0),(148,148,R1),(150,150,R1)],
                    [(148,148,R1),(150,150,R1)], [150,151], R1,149,54),
        "witness": (R0, [(91,93,R0),(94,95,R0),(160,96,R0),(163,98,R0)],
                    [(93,93,R0),(94,94,R0)], [92,96], R0,95,0),
        "counter": (R1, [(140,140,R1),(142,142,R1)],
                    [(95,95,R1),(96,96,R1)], [95,None], R1,95,1),
        "empty": (R1, [(140,None,None),(141,None,None)],
                  [(140,None,None),(141,None,None)], [None,None], R0,95,0),
    }
    target, review, counter, y, actual_revision, nominal, change = choices[case]
    visible = {"schema":SCHEMA, "case_ref":case, "fit_revision":R0,
               "target_revision":target}
    visible["fit"] = [_row(case,"fit",i,R0,z_mrad=z) for i,z in enumerate((90,100))]
    for phase, values in (("review",review),("counter",counter)):
        visible[phase] = [_row(case,phase,i,target,z_mrad=z,w_mrad=w,ell=ell)
                          for i,(z,w,ell) in enumerate(values)]
    visible["queries"] = [_row(case,"queries",i,target,input_mrad=INPUT_MRAD,before_mrad=0)
                          for i in range(2)]
    oracle = {"case_ref":case, "actual_revision":actual_revision,
              "nominal_mrad":nominal, "change_mrad":change,
              "reference":{row["trial_ref"]:v for row,v in zip(visible["queries"],y)}}
    validate_visible(visible)
    return visible, oracle

def packets():
    return [make(case) for case in CASES]

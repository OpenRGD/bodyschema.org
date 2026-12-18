"""Fixed separate EXP-03 synthetic design; truth never sent to predictor."""
from itertools import product
from fractions import Fraction as F
from exp03_interface import normalize
from assembly import assemble
from exp03_identity import *

GRID=[{"kind":"factorial","delta":d,"bias":c,"true_lambda":l,
       "available":av,"assumption":a,"declared_lambdas":[l] if a=="known" else list(LAMBDAS),
       "counter_bias":c}
      for d,c,l,av,a in product((-36,0,36),(-36,0,36),LAMBDAS,(True,False),("known","unknown"))]
GRID += [{"kind":"wrong_coupling","delta":d,"bias":c,"true_lambda":"1",
          "available":True,"assumption":"wrong_known","declared_lambdas":["0"],"counter_bias":c}
         for d,c in ((0,-36),(0,36),(-36,36),(36,-36))]
GRID += [{"kind":"counter_drift","delta":0,"bias":c,"true_lambda":"0","available":True,
          "assumption":"known","declared_lambdas":["0"],"counter_bias":-c}
         for c in (-36,36)]
GRID += [{"kind":"alias","delta":d,"bias":c,"true_lambda":"1","available":True,
          "assumption":"unknown","declared_lambdas":list(LAMBDAS),"counter_bias":c}
         for d,c in ((36,0),(0,36))]
if len(GRID)!=len(CASES): raise RuntimeError("EXP-03 grid count")

def factors(case):
    if case not in CASES: raise ValueError("fixed EXP-03 identity")
    return dict(GRID[CASES.index(case)])

def make(case):
    f=factors(case);d=f["delta"];c=f["bias"];l=F(f["true_lambda"])
    actual="R1" if d else "R0"
    target="R1" if d or f["kind"]=="alias" else "R0"
    def source(phase,i):
        y=BASE if phase=="FIT" else BASE+d
        b=0 if phase=="FIT" else f["counter_bias"] if phase=="COUNTER" else c
        h={"latent_y_mrad":str(y),"actual_source_revision":"R0" if phase=="FIT" else actual,
           "actual_target_revision":actual,"target_nominal_mrad":str(BASE+d),
           "change_mrad":str(d),"stale_source":False,"common_bias_mrad":str(b)}
        v={"declared_revision":"R0" if phase=="FIT" else target}
        if phase=="FINAL":
            h["reference_mrad"]=str(y+(i%3-1))
            return {**v,"input_mrad":str(INPUT),"before_mrad":"0"},h
        ez=2*(i%2)-1
        z=y+b+ez
        if phase=="FIT": return {**v,"z_mrad":str(z)},h
        w=y+b+(i%3-1)
        t=F(y)+l*b-(i%3-1)
        return {**v,"z_mrad":str(z),"w_mrad":str(w),"ell":target,
                "t_mrad":str(t) if f["available"] else None},h
    p,o,ledger=assemble(case,schema=SCHEMA,ref_factory=refs,source=source,third=True)
    return {"visible":p,"declared_lambdas":f["declared_lambdas"]},o,ledger

def numeric_view(bundle):
    p=bundle["visible"]
    return {"lambdas":bundle["declared_lambdas"],"fit_revision":p["fit_revision"],
            "target_revision":p["target_revision"],
            **{phase:[{k:v for k,v in row.items() if k not in
                        ("trial_ref","source_ref","group_ref","digest")} for row in p[phase]]
               for phase in ("fit","review","counter","queries")}}

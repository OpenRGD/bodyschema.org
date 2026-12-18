"""Fixed EXP-04 design and simulated evidence store. Never imported by predictor."""
from itertools import product
from fractions import Fraction as F
from assembly import assemble
from exp04_identity import *
from smoke_contract import digest
from exp04_policy import normalize,validate_evidence

GRID=[{"kind":"factorial","delta":d,"bias":c,"lambda":l,"initial_t":t,
       "resources":resources,"q_mode":"fresh","counter_bias":c}
      for d,c,l,t,resources in product((-28,0,28),(-44,0,44),LAMBDAS,
                                       (True,False),("rich","scarce"))]
GRID += [{"kind":mode,"delta":d,"bias":c,"lambda":"1","initial_t":mode not in ("stale","missing"),
          "resources":"rich","q_mode":mode,"counter_bias":c}
         for mode,(d,c) in product(("stale","conflict","deceptive","missing"),
                                   ((0,44),(0,-44),(28,-44),(-28,44)))]
GRID += [{"kind":"drift","delta":0,"bias":c,"lambda":"0","initial_t":True,
          "resources":"rich","q_mode":"fresh","counter_bias":-c} for c in (-44,44)]
GRID += [{"kind":"alias","delta":d,"bias":c,"lambda":"1","initial_t":True,
          "resources":"scarce","q_mode":"fresh","counter_bias":c} for d,c in ((28,0),(0,28))]
if len(GRID)!=len(CASES): raise RuntimeError("EXP-04 manifest")

def factors(case):
    if case not in CASES: raise ValueError("fixed EXP-04 identity")
    return dict(GRID[CASES.index(case)])

def make(case):
    f=factors(case);d=f["delta"];c=f["bias"];l=F(f["lambda"])
    actual="R1" if d else "R0"
    target="R1" if d or f["kind"]=="alias" else "R0"
    third={"review":[],"counter":[]};repeat={"review":[],"counter":[]}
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
        z=y+b+2*(i%2)-1
        if phase=="FIT": return {**v,"z_mrad":str(z)},h
        w=y+b+(i%3-1);t=F(y)+l*b-(i%3-1)
        third[phase.lower()].append(str(t));repeat[phase.lower()].append(str(z))
        return {**v,"z_mrad":str(z),"w_mrad":str(w),"ell":target,
                "t_mrad":str(t) if f["initial_t"] else None},h
    p,o,ledger=assemble(case,schema=SCHEMA,ref_factory=refs,source=source,third=True)
    catalog={"Q":f["q_mode"]!="missing","T":not f["initial_t"],
             "A":f["resources"]=="rich","R":True}
    bundle={"visible":p,"declared_lambda":"0","catalog":catalog}
    q=[str(l*STIMULUS-1),str(l*STIMULUS+1)]
    if f["q_mode"]=="conflict": q=["0","32"]
    elif f["q_mode"]=="deceptive": q=["-1","1"]
    anchor={"review":[str(BASE+d-1),str(BASE+d+1)],
            "counter":[str(BASE+d-1),str(BASE+d+1)]}
    payloads={"Q":{"stimulus_mrad":str(STIMULUS),"responses_mrad":q},
              "T":third,"A":anchor,"R":repeat}
    store={}
    for kind in ORDER:
        if not catalog[kind]: continue
        r={"ref":evidence_ref(case,kind),"kind":kind,
           "scope":scope(case)+".prior" if kind=="Q" and f["q_mode"]=="stale" else scope(case),
           "payload":payloads[kind]}
        r["digest"]=digest(r)
        store[kind]=validate_evidence(case,kind,r)
    normalize(bundle)
    return bundle,o,ledger,store

def numeric_view(bundle):
    p=bundle["visible"]
    return {"hint":bundle["declared_lambda"],"catalog":bundle["catalog"],
            "fit_revision":p["fit_revision"],"target_revision":p["target_revision"],
            **{phase:[{k:v for k,v in row.items() if k not in
                      ("trial_ref","source_ref","group_ref","digest")} for row in p[phase]]
               for phase in ("fit","review","counter","queries")}}

"""EXP-02: fixed bias-transmission, contamination and missingness grid."""
from itertools import product
from fractions import Fraction as F
from assembly import assemble
from qualification_packet import normalize_packet
from exp02_identity import CASES,SCHEMA,PREDICTION_SCHEMA,NS,INPUT,refs

SCOPE="EXPLORATORY_WITNESS_DEPENDENCE_ONLY"
# 216 factorial blocks; 9 clean controls; 2 observational-alias blocks.
STATES=((False,0,-1),(False,0,1),(True,-1,-1),(True,-1,1),(True,1,-1),(True,1,1))
GRID=[{"kind":"factorial","bias_mrad":bias,"lambda":str(lam),"regime":regime,
       "availability":avail,"changed":changed,"direction":direction,"bias_sign":sign}
      for bias,lam,regime,avail,(changed,direction,sign) in product(
          (24,48),(F(0),F(1,2),F(1)),("mixed","uniform"),("full","partial","absent"),STATES)]
GRID += [{"kind":"clean","bias_mrad":0,"lambda":"0","regime":"clean","availability":avail,
          "changed":changed,"direction":direction,"bias_sign":1}
         for avail,(changed,direction) in product(("full","partial","absent"),
                                                   ((False,0),(True,-1),(True,1)))]
GRID += [{"kind":"alias","bias_mrad":0 if changed else 36,"lambda":"1","regime":"uniform",
          "availability":"full","changed":changed,"direction":1 if changed else 0,"bias_sign":1}
         for changed in (True,False)]
if len(GRID)!=len(CASES):
    raise RuntimeError("EXP-02 plan count mismatch")

def factors(case):
    if case not in CASES: raise ValueError("fixed EXP-02 case only")
    return dict(GRID[CASES.index(case)])

def make(case):
    f=factors(case)
    changed=f["changed"]
    target="R1" if changed or f["kind"]=="alias" else "R0"
    actual="R1" if changed else "R0"
    base=150
    change=36*f["direction"]
    nominal=base+change
    lam=F(f["lambda"])
    def source(phase,i):
        truth=base if phase=="FIT" else nominal
        y=truth+2*(i%3-1)
        h={"latent_y_mrad":str(y),"actual_source_revision":"R0" if phase=="FIT" else actual,
           "actual_target_revision":actual,"target_nominal_mrad":str(nominal),
           "change_mrad":str(change),"stale_source":False,"common_bias_mrad":"0"}
        v={"declared_revision":"R0" if phase=="FIT" else target}
        if phase=="FINAL":
            h["reference_mrad"]=str(y)
            return {**v,"input_mrad":str(INPUT),"before_mrad":"0"},h
        ez=2*(i%2)-1
        z=y+ez
        if phase=="FIT": return {**v,"z_mrad":str(z)},h
        contaminated=f["regime"]=="uniform" or (f["regime"]=="mixed" and i%3!=0)
        b=f["bias_mrad"]*f["bias_sign"] if contaminated else 0
        h["common_bias_mrad"]=str(b)
        w=y+b
        t=F(y)+lam*b+(i%3-1)
        z+=b
        available=(f["availability"]=="full" or
                   (f["availability"]=="partial" and i%4!=1))
        return {**v,"z_mrad":str(z),"w_mrad":str(w),
                "ell":target,"t_mrad":str(t) if available else None},h
    return assemble(case,schema=SCHEMA,ref_factory=refs,source=source,third=True)

def normalize(packet):
    return normalize_packet(packet,schema=SCHEMA,cases=CASES,ref_factory=refs,
                            applied=INPUT,third=True)

def numeric_view(packet):
    """Ignore provenance identifiers, not declared context or measurement data."""
    return {"fit_revision":packet["fit_revision"],"target_revision":packet["target_revision"],
            **{p:[{k:v for k,v in row.items() if k not in
                    ("trial_ref","source_ref","group_ref","digest")}
                   for row in packet[p]] for p in ("fit","review","counter","queries")}}

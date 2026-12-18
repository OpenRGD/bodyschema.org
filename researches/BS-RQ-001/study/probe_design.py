"""BS-RQ-001-EXP-01: fixed, separate exploratory contrast design.

Not derived from, or a subset of, SYN-01. No claim of independent review.
"""
from fractions import Fraction as F
from assembly import assemble,PHASE_MAP
from qualification_packet import normalize_packet,normalized_oracle

from probe_identity import CASES,SCHEMA,PREDICTION_SCHEMA,NS,INPUT,refs
CONDITIONS=("clean","mixed_independent","shared_error","missing_witness","unchanged_shared")
SCOPE="EXPLORATORY_SYNTHETIC_PROBE_ONLY"

def condition(case):
    if case not in CASES: raise ValueError("fixed exploratory case only")
    return CONDITIONS[CASES.index(case)//4]

def make(case):
    name=condition(case); local=CASES.index(case)%4
    direction=-1 if local<2 else 1
    bias_sign=-1 if local%2==0 else 1
    changed=name!="unchanged_shared"
    target="R1" if changed else "R0"
    base=110; change=35*direction if changed else 0
    nominal=base+change
    def source(phase,i):
        truth=base if phase=="FIT" else nominal
        n=(i%3-1)*2
        y=truth+n
        h={"latent_y_mrad":str(y),"actual_source_revision":"R0" if phase=="FIT" else target,
           "actual_target_revision":target,"target_nominal_mrad":str(nominal),
           "change_mrad":str(change),"stale_source":False}
        v={"declared_revision":"R0" if phase=="FIT" else target}
        if phase=="FINAL":
            h["reference_mrad"]=None if name=="missing_witness" and i%2==0 else str(y)
            return {**v,"input_mrad":str(INPUT),"before_mrad":"0"},h
        z=y+(i%2)*2-1
        if phase=="FIT":
            return {**v,"z_mrad":str(z)},h
        w=y;ell=target
        if name=="mixed_independent" and i%3!=0:
            z+=45*bias_sign
        elif name in ("shared_error","unchanged_shared"):
            z+=45*bias_sign;w+=45*bias_sign
        elif name=="missing_witness":
            w=ell=None
        return {**v,"z_mrad":str(z),"w_mrad":None if w is None else str(w),"ell":ell},h
    return assemble(case,schema=SCHEMA,ref_factory=refs,source=source)

def normalize(packet):
    return normalize_packet(packet,schema=SCHEMA,cases=CASES,ref_factory=refs,applied=INPUT)

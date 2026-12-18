"""EXP-03 closed visible packets and explicit derived synthetic lineage."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"lab"))
from fractions import Fraction as F
from qualification_packet import normalize_packet
from smoke_contract import fields,need,digest,PHASES
from exp03_identity import *

def normalize(bundle):
    fields(bundle,("visible","declared_lambdas"))
    ls=bundle["declared_lambdas"]
    need(type(ls) is list and (tuple(ls)==LAMBDAS or tuple(ls) in
            tuple((x,) for x in LAMBDAS)),"declared coupling inventory")
    return normalize_packet(bundle["visible"],schema=SCHEMA,cases=CASES,
                            ref_factory=refs,applied=INPUT,third=True)

def derive(bundle,review,*,ref_factory=derived_refs,derived_schema=DERIVED_SCHEMA):
    """Bias midpoint computed on REVIEW only; no refit on COUNTER or truth."""
    need(review["narrow"],"correction not bounded")
    c=sum(map(F,review["bias_bounds"]))/2
    raw=bundle["visible"]
    packet={k:raw[k] for k in ("case_ref","fit_revision","target_revision")}
    packet["schema"]=derived_schema
    lineage=[]
    for phase in PHASES:
        packet[phase]=[]
        for i,row in enumerate(raw[phase]):
            new={**ref_factory(raw["case_ref"],phase,i),"revision":row["revision"]}
            offset=c if phase=="review" else F(0)
            if phase=="queries":
                new.update(input_mrad=row["input_mrad"],before_mrad=row["before_mrad"])
            else:
                new["z_mrad"]=str(F(row["z_mrad"])-offset)
                if phase!="fit": new.update(w_mrad=None,ell=None)
            new["digest"]=digest(new)
            packet[phase].append(new)
            lineage.append({"derived_ref":new["trial_ref"],"original_ref":row["trial_ref"],
                "original_visible_sha256":row["digest"],"subtracted_mrad":str(offset),
                "role":"REVIEW_CORRECTION" if phase=="review" else "UNCHANGED_FIXTURE_COPY"})
    return packet,lineage,str(c)

def normalize_derived(packet):
    return normalize_packet(packet,schema=DERIVED_SCHEMA,cases=CASES,
                            ref_factory=derived_refs,applied=INPUT)

"""Closed off-grid packet qualification; no SYN-01 admission."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import re
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"lab"))
from smoke_contract import (fields, need, digest, REVISIONS, PHASES, q_reasons,
                            validate_native, PARAMS, ARMS, EXTENDED_ARMS, policy_flags,
                            policy_reasons, counter_disposition)
from exact_units import rad_decimal

SCHEMA="BS-02A11-OFFGRID-V1"
PREDICTION_SCHEMA="BS-02A11-OFFGRID-PREDICTION-V1"
SCOPE="OFFGRID_INTERFACE_CONFORMANCE_ONLY"
NS="fixture.bs02a11"
CASES=("fractional","withhold","insufficient")
ROWS={"fit":8,"review":12,"counter":6,"queries":8}
INPUT=275

def rational(value,optional=False):
    if optional and value is None:
        return None
    need(type(value) is str and len(value)<=24 and
         re.fullmatch(r"-?\d+(?:/[1-9]\d*)?",value) is not None,"canonical rational required")
    x=F(value)
    need(str(x)==value and abs(x)<=1000,"rational range or spelling")
    rad_decimal(x)  # Reject values not representable in the native decimal ABI.
    return x

def refs(case,phase,i):
    group=NS+"."+case+"."+phase
    return {"trial_ref":group+".trial."+str(i),
            "source_ref":group+".source."+str(i),"group_ref":group+".group"}

def normalized_visible(packet):
    """Strict check before converting a separate copy to exact arithmetic."""
    return normalize_packet(packet,schema=SCHEMA,cases=CASES,ref_factory=refs,applied=INPUT)

def normalize_packet(packet,*,schema,cases,ref_factory,applied,third=False):
    """Shared closed-cardinality validator; explicit domain supplied by wrapper."""
    fields(packet,("schema","case_ref","fit_revision","target_revision",*PHASES))
    need(packet["schema"]==schema and packet["case_ref"] in cases,
         "fixture domain mismatch")
    need(packet["fit_revision"]==REVISIONS[0] and packet["target_revision"] in REVISIONS,
         "revision")
    out=deepcopy(packet)
    unique={k:set() for k in ("trial_ref","source_ref","digest")}
    groups=set()
    for phase in PHASES:
        rows=packet[phase]
        need(type(rows) is list and len(rows)==ROWS[phase],"scheduled phase count")
        phase_groups=set()
        rev=packet["fit_revision"] if phase=="fit" else packet["target_revision"]
        for i,row in enumerate(rows):
            extra=(("input_mrad","before_mrad") if phase=="queries" else
                   ("z_mrad",) if phase=="fit" else ("z_mrad","w_mrad","ell"))
            if third and phase in ("review","counter"):
                extra=(*extra,"t_mrad")
            fields(row,("trial_ref","source_ref","group_ref","revision","digest",*extra))
            for k,v in ref_factory(packet["case_ref"],phase,i).items():
                need(row[k]==v,"fixture identity/phase mismatch")
            need(row["revision"]==rev,"declared revision mismatch")
            need(row["digest"]==digest({k:v for k,v in row.items() if k!="digest"}),
                 "visible commitment mismatch")
            for k in unique:
                need(row[k] not in unique[k],"duplicate identity or digest")
                unique[k].add(row[k])
            phase_groups.add(row["group_ref"])
            norm=out[phase][i]
            if phase=="queries":
                norm["input_mrad"]=rational(row["input_mrad"])
                norm["before_mrad"]=rational(row["before_mrad"])
                need(norm["input_mrad"]==applied and norm["before_mrad"]==0,
                     "unexpected off-grid query")
            else:
                norm["z_mrad"]=rational(row["z_mrad"])
                if phase!="fit":
                    norm["w_mrad"]=rational(row["w_mrad"],optional=True)
                    if third:
                        norm["t_mrad"]=rational(row["t_mrad"],optional=True)
                    need(row["ell"] is None or row["ell"] in REVISIONS,"lineage witness")
        need(not groups.intersection(phase_groups),"cross-phase group overlap")
        groups.update(phase_groups)
    return out

def normalized_oracle(visible,oracle):
    fields(oracle,("case_ref","actual_revision","nominal_mrad","change_mrad","reference"))
    need(oracle["case_ref"]==visible["case_ref"] and oracle["actual_revision"] in REVISIONS,
         "oracle identity")
    fields(oracle["reference"],[r["trial_ref"] for r in visible["queries"]])
    return {**oracle,"nominal_mrad":rational(oracle["nominal_mrad"]),
            "change_mrad":rational(oracle["change_mrad"]),
            "reference":{k:rational(v,optional=True) for k,v in oracle["reference"].items()}}

def verify_policy_output(visible,output,raw_digest,*,prediction_schema=PREDICTION_SCHEMA,third=False,arms=None):
    """Check policy bookkeeping independently of fitting; score is separate.

    No security/authenticity claim. Do not silently count errors as abstentions.
    """
    fields(output,("schema","optimization","case_ref","visible_sha256","arms"))
    need(output["schema"]==prediction_schema and output["case_ref"]==visible["case_ref"]
         and output["visible_sha256"]==raw_digest
         and type(output["optimization"]) is int and output["optimization"] in (0,1),
         "output binding")
    fields(output["arms"],arms if arms is not None else EXTENDED_ARMS if third else ARMS)
    for arm,a in output["arms"].items():
        fields(a,("model_ref","estimates","positive_estimate_rad","attempts",
                  "counter_pass","counter_rows","predictions"))
        need(type(a["model_ref"]) is str and re.fullmatch(r"[a-f0-9]{64}",a["model_ref"]) is not None,
             "native model reference")
        frozen=arm=="B0"
        q,r,c,t=policy_flags(arm)
        phase="fit" if frozen else "review"
        attempts=[{"trial_ref":row["trial_ref"],
                   "reasons":[] if frozen else policy_reasons(row,q,r,t,visible["target_revision"])}
                  for row in visible[phase]]
        need(a["attempts"]==attempts,"attempt identity or policy mismatch")
        estimates=a["estimates"]
        need(type(estimates) is list and len(estimates)==2,"native estimate inventory")
        for e in estimates:
            fields(e,("direction","included_count","expected_delta_rad"))
        need({e["direction"] for e in estimates}=={"POSITIVE","NEGATIVE"},
             "native estimate directions")
        positive=next(e for e in estimates if e["direction"]=="POSITIVE")
        included=sum(not x["reasons"] for x in attempts)
        need(positive["included_count"]==included and
             a["positive_estimate_rad"]==positive["expected_delta_rad"] and
             (a["positive_estimate_rad"] is None)==(included<2),"native fit bookkeeping")
        if c:
            need(type(a["counter_rows"]) is list and len(a["counter_rows"])==ROWS["counter"],
                 "counter denominator")
            errors=[]
            third_errors=[]
            for row,record in zip(visible["counter"],a["counter_rows"]):
                fields(record,("trial_ref","reasons","native"))
                reasons=policy_reasons(row,q,r,t,visible["target_revision"])
                need(record["trial_ref"]==row["trial_ref"] and record["reasons"]==reasons,
                     "counter identity or policy mismatch")
                if reasons:
                    need(record["native"] is None,"excluded counter prediction")
                    continue
                value=validate_native(record["native"])
                need(record["native"]["model_ref"]==a["model_ref"]
                     and record["native"]["trial_ref"]==row["trial_ref"],"counter native binding")
                errors.append(None if value is None else abs(value-row["w_mrad"]))
                if t:
                    third_errors.append(None if value is None else abs(value-row["t_mrad"]))
            expected=counter_disposition(errors,third_errors,t)
            need(a["counter_pass"] is expected,"counter decision mismatch")
        else:
            need(a["counter_pass"] is None and a["counter_rows"]==[],"unexpected counter policy")
        need(type(a["predictions"]) is list and len(a["predictions"])==ROWS["queries"],
             "query denominator")
        for row,record in zip(visible["queries"],a["predictions"]):
            fields(record,("trial_ref","decision","reason","native"))
            value=validate_native(record["native"])
            need(record["trial_ref"]==row["trial_ref"] and
                 record["native"]["trial_ref"]==row["trial_ref"] and
                 record["native"]["model_ref"]==a["model_ref"],"native query binding")
            if value is not None:
                need(record["native"]["expected_delta_rad"]==a["positive_estimate_rad"],
                     "native estimate mismatch")
            withheld=a["counter_pass"] is False
            need(record["decision"]==("PREDICT" if value is not None and not withheld else "ABSTAIN")
                 and record["reason"]==("COUNTER_WITHHELD" if withheld else record["native"]["prediction_status"]),
                 "prediction decision mismatch")

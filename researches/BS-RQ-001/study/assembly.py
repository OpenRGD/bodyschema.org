"""Shared packet assembly: visible original values and separate scorer truth.

No SYN-01 invocation. Pure translation of a caller-supplied row mechanism.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"lab"))
from smoke_contract import digest,need,REVISIONS
from qualification_packet import ROWS

PHASE_MAP={"fit":"FIT","review":"REVIEW","counter":"COUNTER","queries":"FINAL"}
REV={"R0":REVISIONS[0],"R1":REVISIONS[1]}

def assemble(case, *, schema, ref_factory, source, third=False):
    """Return original visible packet, separate oracle and source truth ledger.

    source(phase,index) returns two dictionaries, using draft_row's conventions.
    Source metadata/digest are formed only from visible fields.
    """
    packet={"schema":schema,"case_ref":case,"fit_revision":REV["R0"]}
    ledger={}
    truth=None
    reference={}
    for phase,count in ROWS.items():
        rows=[]
        for i in range(count):
            values,hidden=source(PHASE_MAP[phase],i)
            fields={"declared_revision"}
            fields|=({"input_mrad","before_mrad"} if phase=="queries" else
                     {"z_mrad"} if phase=="fit" else {"z_mrad","w_mrad","ell"})
            if third and phase in ("review","counter"):
                fields.add("t_mrad")
            need(set(values)==fields,"source visible field inventory")
            common={k:hidden[k] for k in ("actual_target_revision","target_nominal_mrad","change_mrad")}
            need(truth is None or truth==common,"inconsistent hidden block truth")
            truth=common
            rev=REV[values["declared_revision"]]
            if phase=="fit":
                need(rev==packet["fit_revision"],"FIT revision")
            else:
                if "target_revision" not in packet:
                    packet["target_revision"]=rev
                need(rev==packet["target_revision"],"mixed declared target revision")
            row={**ref_factory(case,phase,i),"revision":rev}
            for k,v in values.items():
                if k!="declared_revision":
                    row[k]=REV[v] if k=="ell" and v is not None else v
            row["digest"]=digest(row)
            rows.append(row)
            ledger[row["trial_ref"]]=hidden
            if phase=="queries":
                reference[row["trial_ref"]]=hidden["reference_mrad"]
        packet[phase]=rows
    oracle={"case_ref":case,"actual_revision":REV[truth["actual_target_revision"]],
            "nominal_mrad":truth["target_nominal_mrad"],"change_mrad":truth["change_mrad"],
            "reference":reference}
    return packet,oracle,ledger

"""SYN-01 assembly and reporting candidate. Execution remains disabled.

The public formulas are reconstructible; this is a methodological admission
boundary, not a security sandbox. No CI or CLI generates actual study rows.
"""
from assembly import assemble,PHASE_MAP
from study_plan import SCENARIOS,PHASES,row_identity,config,need
from qualification_packet import normalize_packet
from draft_mechanism import draft_row
from block_reporting import syn01_report

SCHEMA="BS-SYN01-CANDIDATE-V1"
CASES=tuple(s.lower()+".b"+str(b).zfill(2) for s in SCENARIOS for b in range(32))

def identity(case):
    need(case in CASES,"unplanned SYN-01 block")
    s,b=case.split(".b")
    return s.upper(),int(b)

def refs(case,phase,i):
    s,b=identity(case)
    r=row_identity(s,b,PHASE_MAP[phase],i)
    return {k:r[k] for k in ("trial_ref","source_ref","group_ref")}

def admission():
    raise RuntimeError("HOLD_SYN01: independent protocol disposition and implementation admission pending")

def build_candidate_block(case):
    admission()  # No runtime flag or caller-supplied approval can enable this revision.
    config()
    s,b=identity(case)
    packet,oracle,ledger=assemble(case,schema=SCHEMA,ref_factory=refs,
            source=lambda p,i:draft_row(s,b,p,i))
    normalize_packet(packet,schema=SCHEMA,cases=CASES,ref_factory=refs,applied=400)
    return packet,oracle,ledger

def aggregate_candidate(records):
    admission()
    config()
    return syn01_report(records,CASES,lambda case:identity(case)[0])

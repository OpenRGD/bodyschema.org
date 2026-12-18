"""BS-02A.1 structural preflight, without data generation or prediction."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "BS-01D.1-synthetic-config.json"
PROTOCOL = ROOT / "BS-01D.1-synthetic-study-freeze.md"
PINS = {CONFIG.name: "34466c229ef51b6d26de7742d9aca2f3aea62861",
        PROTOCOL.name: "69458fcbb3e228dceb9db54c28e6950954f109a7"}
SCENARIOS = ("S0","S1","S2","S3","S4","S5","S6")
PRIMARY = ("S1","S2","S4")
PHASES = (("FIT",8),("REVIEW",12),("COUNTER",6),("FINAL",8))
ARMS = ("B0","A000","A100","A010","A110","A111")

def need(ok, reason):
    if not ok:
        raise ValueError(reason)

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",",":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")

def digest(value):
    return sha256(canonical(value)).hexdigest()

def blob(raw):
    return sha1(("blob "+str(len(raw))).encode("ascii")+b"\0"+raw,
                usedforsecurity=False).hexdigest()

def config():
    for path in (CONFIG,PROTOCOL):
        need(blob(path.read_bytes())==PINS[path.name], "frozen source drift: "+path.name)
    obj=json.loads(CONFIG.read_bytes())
    need(obj["study_id"]=="BS-RQ-001-SYN-01" and obj["version"]=="0.1",
         "unexpected design")
    need(obj["status"]=="PRE_EXECUTION_CANDIDATE_INDEPENDENT_REVIEW_HOLD"
         and all(obj[k] is False for k in ("generated","executed","independent_review",
                                          "preregistered","physical_authorized")),
         "unreviewed state change")
    d=obj["design"]
    need(tuple(d["scenarios"])==SCENARIOS and tuple(d["primary_scenarios"])==PRIMARY
         and tuple(d["phase_rows"].items())==PHASES and tuple(obj["arms"])==ARMS
         and d["blocks_per_scenario"]==32 and d["random_sampling"] is False,
         "unexpected schedule")
    return obj

def row_identity(scenario,b,phase,i):
    block="fixture.syn01."+scenario.lower()+".b"+str(b).zfill(2)
    group=block+"."+phase.lower()
    return {"scenario":scenario,"block":b,"block_ref":block,"phase":phase,
            "row_index":i,"trial_ref":group+".trial."+str(i).zfill(2),
            "source_ref":group+".source."+str(i).zfill(2),
            "group_ref":group+".group","cohort_ref":group+".cohort"}

def schedule():
    """Only intended record identity and role; no observations or outcomes."""
    return [row_identity(s,b,p,i) for s in SCENARIOS for b in range(32)
            for p,n in PHASES for i in range(n)]

def verify_schedule(rows, cfg):
    d=cfg["design"]
    need(len(rows)==d["total_scheduled_rows"], "scheduled row count")
    for field in ("trial_ref","source_ref"):
        keys=[r[field] for r in rows]
        need(len(set(keys))==len(rows) and all(k.isascii() and len(k)<=128 for k in keys),
             "identity collision/bound")
    blocks={(r["scenario"],r["block"]) for r in rows}
    groups={r["group_ref"] for r in rows}
    cohorts={r["cohort_ref"] for r in rows}
    counts={p:sum(r["phase"]==p for r in rows) for p,_ in PHASES}
    need(len(blocks)==d["total_blocks"] and len(groups)==len(blocks)*len(PHASES)
         and len(cohorts)==len(groups), "block or partition identity")
    need(all(counts[p]==len(blocks)*n for p,n in PHASES),"phase denominator")
    need(counts["FINAL"]==d["total_final_rows"],"FINAL denominator")
    primary=sum(r["phase"]=="FINAL" and r["scenario"] in PRIMARY for r in rows)
    need(primary==d["primary_final_rows"] and
         sum(s in PRIMARY for s,b in blocks)==d["primary_blocks"],"primary denominator")
    need(rows==schedule(),"schedule order or field drift")
    return {"blocks":len(blocks),"groups":len(groups),"scheduled_rows":len(rows),
            "phase_counts":counts,"final_queries":counts["FINAL"],
            "primary_final_queries":primary,"final_arm_query_slots":counts["FINAL"]*len(ARMS),
            "primary_arm_query_slots":primary*len(ARMS)}

def preflight():
    cfg=config()
    rows=schedule()
    return {"id":"BS-02A.1-STRUCTURAL-PREFLIGHT","scope":"IDENTITY_SCHEDULE_ONLY",
            "source_blobs":PINS,"schedule_sha256":digest(rows),
            "counts":verify_schedule(rows,cfg),"generated_observations":0,
            "fitted_models":0,"evaluated_queries":0,"full_grid_executed":False,
            "independent_review":False,"preregistered":False,"physical_authorized":False,
            "execution_admission":"HOLD"}

def main():
    parser=argparse.ArgumentParser(description="Structural preflight ONLY; no experiment mode")
    parser.add_argument("--output",required=True)
    args=parser.parse_args()
    report=preflight()
    with Path(args.output).open("xb") as f:
        f.write(canonical(report)+b"\n")
    print("BS_PREFLIGHT "+canonical(report).decode("ascii"))

if __name__=="__main__":
    main()

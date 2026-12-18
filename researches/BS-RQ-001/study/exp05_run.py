"""Bounded EXP-05 run; no SYN-01. Every failure is retained, no retry."""
from pathlib import Path
import argparse
import json
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exp05_identity import *
from exp05_design import make
from exp05_policy import acquire
from exp05_reporting import assess,summarize
from smoke_contract import canonical,digest,need

def run(prop):
    need(sys.flags.optimize in (0,1),"optimization level")
    flags=["-O"] if sys.flags.optimize else []
    child=Path(__file__).resolve().with_name("exp05_predict.py")
    blocks=[]
    for case in CASES:
        bundle,oracle,ledger,store,hidden_roots=make(case)
        payload={"bundle":bundle,"transcripts":{p:acquire(bundle,store,p) for p in POLICIES}}
        cp=subprocess.run([sys.executable,"-I","-B",*flags,str(child),"--prop",str(Path(prop).resolve())],
                          input=canonical(payload),capture_output=True,timeout=60,check=True)
        need(len(cp.stdout)<=4194304,"prediction byte cap")
        result=json.loads(cp.stdout.decode("ascii"))
        need(result["optimization"]==sys.flags.optimize,"child mode mismatch")
        score=assess(payload,oracle,ledger,store,hidden_roots,result)
        blocks.append({"payload":payload,"oracle":oracle,"truth_ledger":ledger,"store":store,
                       "hidden_roots":hidden_roots,"prediction":result,"score":score})
    summary=summarize(blocks)
    return {"id":"BS-RQ-001-EXP-05","scope":SCOPE,"block_count":len(blocks),
            "fixture_rows":len(blocks)*34,"final_queries":len(blocks)*8,
            "comparison_slots":len(blocks)*8*5,"raw_arm_query_slots":len(blocks)*8*2,
            "derived_native_query_slots":sum(16 for b in blocks for r in b["prediction"]["candidates"].values()
                                             if r["derived_native"] is not None),
            "requests":{p:sum(len(b["payload"]["transcripts"][p]) for b in blocks) for p in POLICIES},
            "syn01_executed":False,"syn01_generated":0,"syn01_evaluated":0,
            "independent_review":False,"preregistered":False,"physical_authorized":False,
            "scientific_acceptance":False,"optimization":sys.flags.optimize,
            "semantic_sha256":digest(blocks),"summary":summary,"blocks":blocks}

def main():
    p=argparse.ArgumentParser(description="fixed EXP-05 only, no SYN-01")
    p.add_argument("--prop",required=True);p.add_argument("--output",required=True)
    args=p.parse_args();out=Path(args.output)
    if out.exists(): p.error("output already exists")
    try:
        result=run(args.prop)
    except Exception as exc:
        with out.open("xb") as f:
            f.write(canonical({"id":"BS-RQ-001-EXP-05","status":"ERROR","error_type":type(exc).__name__,
                "scope":SCOPE,"syn01_executed":False,"scientific_acceptance":False})+b"\n")
        raise
    with out.open("xb") as f: f.write(canonical(result)+b"\n")
    print("BS_EXP05_RECEIPT "+canonical({k:v for k,v in result.items() if k not in ("summary","blocks")}).decode("ascii"))
    for s in result["summary"]["strata"]: print("BS_EXP05_STRATUM "+canonical(s).decode("ascii"))
    for k in ("factorial","by_resources","challenges","alias_equal_visible_and_policy"):
        print("BS_EXP05_SUMMARY "+canonical({"section":k,"result":result["summary"][k]}).decode("ascii"))
    for b in result["blocks"]: print("BS_EXP05_CASE "+canonical(b["score"]).decode("ascii"))
if __name__=="__main__": main()

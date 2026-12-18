"""Bounded EXP-04 only; stores complete transcripts, certificates and scores."""
from pathlib import Path
import argparse
import json
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exp04_identity import *
from exp04_design import make
from exp04_broker import acquire
from exp04_reporting import assess,summarize
from smoke_contract import canonical,digest,need

def run(prop):
    need(sys.flags.optimize in (0,1),"optimization level")
    flags=["-O"] if sys.flags.optimize else []
    child=Path(__file__).with_name("exp04_predict.py")
    blocks=[]
    for case in CASES:
        bundle,oracle,ledger,store=make(case)
        payload={"bundle":bundle,"transcripts":{p:acquire(bundle,store,p) for p in ACQUISITION_POLICIES}}
        cp=subprocess.run([sys.executable,"-I","-B",*flags,str(child),"--prop",str(Path(prop).resolve())],
                          input=canonical(payload),capture_output=True,timeout=45,check=True)
        need(len(cp.stdout)<=2097152,"prediction byte cap")
        result=json.loads(cp.stdout.decode("ascii"))
        need(result["optimization"]==sys.flags.optimize,"child mode mismatch")
        score=assess(payload,oracle,ledger,store,result)
        blocks.append({"payload":payload,"oracle":oracle,"truth_ledger":ledger,
                       "synthetic_store":store,"prediction":result,"score":score})
    summary=summarize(blocks)
    return {"id":"BS-RQ-001-EXP-04","scope":SCOPE,"block_count":len(blocks),
            "fixture_rows":len(blocks)*34,"final_queries":len(blocks)*8,
            "comparison_slots":len(blocks)*8*6,"raw_arm_query_slots":len(blocks)*8*7,
            "derived_native_query_slots":sum(16 for b in blocks for r in b["prediction"]["candidates"].values()
                                             if r["derived_native"] is not None),
            "qualification_requests":{p:sum(len(b["payload"]["transcripts"][p]) for b in blocks)
                                      for p in ACQUISITION_POLICIES},
            "syn01_executed":False,"syn01_generated":0,"syn01_evaluated":0,
            "independent_review":False,"preregistered":False,"physical_authorized":False,
            "scientific_acceptance":False,"optimization":sys.flags.optimize,
            "semantic_sha256":digest(blocks),"summary":summary,"blocks":blocks}

def main():
    p=argparse.ArgumentParser(description="fixed EXP-04 only, no SYN-01")
    p.add_argument("--prop",required=True);p.add_argument("--output",required=True)
    args=p.parse_args();out=Path(args.output)
    if out.exists(): p.error("output already exists")
    try:
        result=run(args.prop)
    except Exception as exc:
        with out.open("xb") as f:
            f.write(canonical({"id":"BS-RQ-001-EXP-04","status":"ERROR","error_type":type(exc).__name__,
                "scope":SCOPE,"syn01_executed":False,"scientific_acceptance":False})+b"\n")
        raise
    with out.open("xb") as f: f.write(canonical(result)+b"\n")
    print("BS_EXP04_RECEIPT "+canonical({k:v for k,v in result.items() if k not in ("summary","blocks")}).decode("ascii"))
    for s in result["summary"]["strata"]: print("BS_EXP04_STRATUM "+canonical(s).decode("ascii"))
    for k in ("factorial","by_resources","by_state","challenges","alias_equal_visible_and_policy"):
        print("BS_EXP04_SUMMARY "+canonical({"section":k,"result":result["summary"][k]}).decode("ascii"))
    for b in result["blocks"]: print("BS_EXP04_CASE "+canonical(b["score"]).decode("ascii"))

if __name__=="__main__": main()

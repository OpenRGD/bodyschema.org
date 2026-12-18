"""Bounded EXP-03 only. Retain every original, oracle, certificate and score."""
from pathlib import Path
import argparse
import json
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exp03_identity import *
from exp03_design import make
from exp03_reporting import assess,summarize
from smoke_contract import canonical,digest,need

def run(prop):
    need(sys.flags.optimize in (0,1),"optimization level")
    flags=["-O"] if sys.flags.optimize else []
    child=Path(__file__).with_name("exp03_predict.py")
    blocks=[]
    for case in CASES:
        bundle,oracle,ledger=make(case)
        cp=subprocess.run([sys.executable,"-I","-B",*flags,str(child),"--prop",str(Path(prop).resolve())],
                          input=canonical(bundle),capture_output=True,timeout=30,check=True)
        need(len(cp.stdout)<=1048576,"prediction byte cap")
        result=json.loads(cp.stdout.decode("ascii"))
        need(result["optimization"]==sys.flags.optimize,"child mode mismatch")
        score=assess(bundle,oracle,ledger,result)
        blocks.append({"bundle":bundle,"oracle":oracle,"truth_ledger":ledger,"prediction":result,"score":score})
    summary=summarize(blocks)
    return {"id":"BS-RQ-001-EXP-03","scope":SCOPE,"block_count":len(blocks),
            "fixture_rows":len(blocks)*34,"final_queries":len(blocks)*8,
            "comparison_slots":len(blocks)*8*4,"raw_arm_query_slots":len(blocks)*8*7,
            "corrected_native_query_slots":sum(16 for b in blocks if b["prediction"]["derived_native"] is not None),
            "syn01_executed":False,"syn01_generated":0,"syn01_evaluated":0,
            "independent_review":False,"preregistered":False,"physical_authorized":False,
            "scientific_acceptance":False,"optimization":sys.flags.optimize,
            "semantic_sha256":digest(blocks),"summary":summary,"blocks":blocks}

def main():
    p=argparse.ArgumentParser(description="fixed EXP-03 only, no SYN-01")
    p.add_argument("--prop",required=True);p.add_argument("--output",required=True)
    args=p.parse_args();out=Path(args.output)
    if out.exists(): p.error("output already exists")
    try:
        result=run(args.prop)
    except Exception as exc:
        with out.open("xb") as f:
            f.write(canonical({"id":"BS-RQ-001-EXP-03","status":"ERROR","error_type":type(exc).__name__,
                "scope":SCOPE,"syn01_executed":False,"scientific_acceptance":False})+b"\n")
        raise
    with out.open("xb") as f: f.write(canonical(result)+b"\n")
    print("BS_EXP03_RECEIPT "+canonical({k:v for k,v in result.items() if k not in ("summary","blocks")}).decode("ascii"))
    for s in result["summary"]["strata"]: print("BS_EXP03_STRATUM "+canonical(s).decode("ascii"))
    for k in ("factorial","by_state","challenges","alias_equal_visible_and_policy"):
        print("BS_EXP03_SUMMARY "+canonical({"section":k,"result":result["summary"][k]}).decode("ascii"))
    for b in result["blocks"]: print("BS_EXP03_CASE "+canonical(b["score"]).decode("ascii"))

if __name__=="__main__": main()

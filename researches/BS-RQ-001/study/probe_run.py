"""Execute only the separate bounded exploratory probe, retain all outcomes."""
from pathlib import Path
import argparse
import json
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from probe_design import make,normalize,condition,CONDITIONS,SCOPE
from probe_identity import CASES,PREDICTION_SCHEMA
from smoke_contract import canonical,digest,need
from block_reporting import score_block,manifest_scores,group

def run(prop):
    need(sys.flags.optimize in (0,1),"optimization level")
    flags=["-O"] if sys.flags.optimize else []
    child=Path(__file__).resolve().with_name("probe_predict.py")
    records=[]; complete=[]
    for case in CASES:
        packet,oracle,ledger=make(case)
        proc=subprocess.run([sys.executable,"-I","-B",*flags,str(child),"--prop",str(Path(prop).resolve())],
             input=canonical(packet),capture_output=True,timeout=30,check=True)
        need(len(proc.stdout)<=524288,"prediction byte cap")
        result=json.loads(proc.stdout.decode("ascii"))
        need(result["optimization"]==sys.flags.optimize,"child mode mismatch")
        score=score_block(packet,oracle,ledger,result,normalize=normalize,
                          prediction_schema=PREDICTION_SCHEMA,scope=SCOPE)
        complete.append({"visible":packet,"oracle":oracle,"truth_ledger":ledger,
                         "prediction":result,"score":score})
        records.append(score)
    manifest_scores(records,CASES)
    groups={k:group([r for r in records if condition(r["case_ref"])==k]) for k in CONDITIONS}
    need(all(v["blocks"]==4 for v in groups.values()),"exploratory group balance")
    semantic=[{**x,"prediction":{k:v for k,v in x["prediction"].items() if k!="optimization"}} for x in complete]
    return {"id":"BS-RQ-001-EXP-01","scope":SCOPE,"optimization":sys.flags.optimize,
            "independent_review":False,"preregistered":False,"physical_authorized":False,
            "syn01_executed":False,"syn01_generated":0,"syn01_evaluated":0,
            "scientific_acceptance":False,"block_count":len(records),"scheduled":len(records)*8,
            "arm_query_slots":len(records)*8*6,"semantic_sha256":digest(semantic),
            "conditions":groups,"all":group(records),"blocks":complete}

def main():
    p=argparse.ArgumentParser(description="Fixed exploratory probe only, not SYN-01")
    p.add_argument("--prop",required=True);p.add_argument("--output",required=True)
    args=p.parse_args();out=Path(args.output)
    if out.exists(): p.error("output already exists")
    try:
        result=run(args.prop)
    except Exception as exc:
        # Keep a failure receipt. Never substitute an abstention or retry.
        with out.open("xb") as f:
            f.write(canonical({"id":"BS-RQ-001-EXP-01","scope":SCOPE,"status":"ERROR",
                 "error_type":type(exc).__name__,"syn01_executed":False,"scientific_acceptance":False})+b"\n")
        raise
    with out.open("xb") as f: f.write(canonical(result)+b"\n")
    compact={k:v for k,v in result.items() if k not in ("blocks","all","conditions")}
    print("BS_EXP_RECEIPT "+canonical(compact).decode("ascii"))
    for name,g in result["conditions"].items():
        print("BS_EXP_CONDITION "+canonical({"condition":name,"blocks":g["blocks"],
             "B1":g["arms"]["A000"],"B2":g["arms"]["A111"],
             "contrast":g["contrasts"]["B1_B2"],"sensitivity":g["sensitivity"]}).decode("ascii"))

if __name__=="__main__": main()

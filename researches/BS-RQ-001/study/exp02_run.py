"""One fixed EXP-02 exploratory run; no full-study authorization."""
from pathlib import Path
import argparse
import json
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exp02_design import make,factors,SCOPE
from exp02_identity import CASES
from exp02_reporting import assess,summarize
from smoke_contract import canonical,digest,need,EXTENDED_ARMS

def run(prop):
    need(sys.flags.optimize in (0,1),"optimization level")
    flags=["-O"] if sys.flags.optimize else []
    child=Path(__file__).resolve().with_name("exp02_predict.py")
    blocks=[]
    for case in CASES:
        packet,oracle,ledger=make(case)
        cp=subprocess.run([sys.executable,"-I","-B",*flags,str(child),"--prop",str(Path(prop).resolve())],
                          input=canonical(packet),capture_output=True,timeout=30,check=True)
        need(len(cp.stdout)<=524288,"prediction byte cap")
        result=json.loads(cp.stdout.decode("ascii"))
        need(result["optimization"]==sys.flags.optimize,"child mode mismatch")
        score=assess(packet,oracle,ledger,result)
        blocks.append({"visible":packet,"oracle":oracle,"truth_ledger":ledger,
                       "prediction":result,"score":score})
    summary=summarize(blocks)
    semantic=[{**b,"prediction":{k:v for k,v in b["prediction"].items() if k!="optimization"}} for b in blocks]
    return {"id":"BS-RQ-001-EXP-02","scope":SCOPE,"optimization":sys.flags.optimize,
            "block_count":len(blocks),"fixture_rows":len(blocks)*34,
            "final_queries":len(blocks)*8,"arm_query_slots":len(blocks)*8*len(EXTENDED_ARMS),
            "syn01_executed":False,"syn01_generated":0,"syn01_evaluated":0,
            "independent_review":False,"preregistered":False,"physical_authorized":False,
            "scientific_acceptance":False,"semantic_sha256":digest(semantic),
            "summary":summary,"blocks":blocks}

def main():
    p=argparse.ArgumentParser(description="fixed EXP-02, separate from SYN-01")
    p.add_argument("--prop",required=True);p.add_argument("--output",required=True)
    args=p.parse_args();out=Path(args.output)
    if out.exists(): p.error("output already exists")
    try:
        result=run(args.prop)
    except Exception as exc:
        with out.open("xb") as f:
            f.write(canonical({"id":"BS-RQ-001-EXP-02","status":"ERROR","error_type":type(exc).__name__,
                "scope":SCOPE,"syn01_executed":False,"scientific_acceptance":False})+b"\n")
        raise
    with out.open("xb") as f: f.write(canonical(result)+b"\n")
    print("BS_EXP02_RECEIPT "+canonical({k:v for k,v in result.items() if k not in ("summary","blocks")}).decode("ascii"))
    # Durable compact exact summaries for all strata, arms and costs; full JSON artifact too.
    def compact(g):
        return {"blocks":g["blocks"],"scheduled":g["scheduled"],
                "third_available_review":g["third_available_review"],"third_available_counter":g["third_available_counter"],
                "arms":{a:{k:m[k] for k in ("coverage","mae_mrad","max_abs_error_mrad","compared",
                  "loss_bounds_mrad","proposal_counts","biased_attempted","biased_retained",
                  "unbiased_attempted","unbiased_retained","counter_withheld","abstention_reasons")}
                        for a,m in g["arms"].items()},
                "contrasts":{k:{j:v[j] for j in ("delta_bounds_mrad","common_mae_gain_mrad","common_coverage")}
                             for k,v in g["contrasts"].items()},
                "third_sensitivity":{a:v["delta_bounds_mrad"] for a,v in g["third_sensitivity"].items()}}
    for s in result["summary"]["strata"]:
        print("BS_EXP02_STRATUM "+canonical({k:s[k] for k in ("bias_mrad","lambda","regime","availability","changed")}
                                               | compact(s)).decode("ascii"))
    for key,groups in result["summary"]["marginals"].items():
        for value,g in groups.items():
            print("BS_EXP02_GROUP "+canonical({"factor":key,"value":value,**compact(g)}).decode("ascii"))
    for value,g in result["summary"]["clean_controls"].items():
        print("BS_EXP02_CLEAN "+canonical({"availability":value,**compact(g)}).decode("ascii"))
    print("BS_EXP02_ALIAS "+canonical(result["summary"]["alias"]).decode("ascii"))
    print("BS_EXP02_TOTAL "+canonical(compact(result["summary"]["factorial"])).decode("ascii"))

if __name__=="__main__": main()

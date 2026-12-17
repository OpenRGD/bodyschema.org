"""Fixed interface-conformance driver, not a study runner."""
from pathlib import Path
import argparse
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from qualification_packet import (CASES,SCOPE,PREDICTION_SCHEMA,normalized_visible,
                                  normalized_oracle,verify_policy_output)
from qualification_fixtures import make
from smoke_contract import canonical,digest,need,ARMS
from smoke_score import score_validated,accepted,compare
from draft_aggregation import interaction_bounds
import json

def score(packet,oracle,output):
    visible=normalized_visible(packet)
    truth=normalized_oracle(visible,oracle)
    verify_policy_output(visible,output,digest(packet))
    summary=score_validated(visible,truth,output,schema=PREDICTION_SCHEMA,
                            input_digest=digest(packet),evidence_class=SCOPE)
    values={arm:[accepted(r) for r in a["predictions"]] for arm,a in output["arms"].items()}
    reference=[truth["reference"][r["trial_ref"]] for r in visible["queries"]]
    contrasts={name:compare(values[left],values[right],reference)
               for name,left,right in (("Q_R0","A000","A100"),("Q_R1","A010","A110"),
                                        ("R_Q0","A000","A010"),("R_Q1","A100","A110"),
                                        ("C","A110","A111"))}
    return {**summary,"policy_contrasts":contrasts,
            "qr_interaction_bounds_mrad":interaction_bounds(
                contrasts["Q_R0"]["delta_bounds_mrad"],contrasts["Q_R1"]["delta_bounds_mrad"])}

def run(prop):
    need(sys.flags.optimize in (0,1),"optimization level")
    flags=["-O"] if sys.flags.optimize else []
    child=Path(__file__).resolve().with_name("qualification_predict.py")
    cases=[]
    for case in CASES:
        packet,oracle=make(case)
        cp=subprocess.run([sys.executable,"-I","-B",*flags,str(child),"--prop",str(Path(prop).resolve())],
                          input=canonical(packet),capture_output=True,timeout=30,check=True)
        need(len(cp.stdout)<=524288,"output bound")
        result=json.loads(cp.stdout.decode("ascii"))
        need(result["optimization"]==sys.flags.optimize,"child mode mismatch")
        cases.append({"visible":packet,"oracle":oracle,"prediction":result,
                      "score":score(packet,oracle,result)})
    semantic=[{**c,"prediction":{k:v for k,v in c["prediction"].items() if k!="optimization"}} for c in cases]
    return {"id":"BS-02A.1.1-OFFGRID","scope":SCOPE,"cases":cases,
            "semantic_sha256":digest(semantic),"optimization":sys.flags.optimize,
            "case_count":len(cases),"fixture_rows":sum(sum(len(c["visible"][p]) for p in
                    ("fit","review","counter","queries")) for c in cases),
            "scheduled_queries":sum(len(c["visible"]["queries"]) for c in cases),
            "arm_query_slots":sum(len(c["visible"]["queries"])*len(ARMS) for c in cases),
            "full_grid_executed":False,"study_observations_generated":0,
            "study_queries_evaluated":0,"independent_review":False,
            "physical_authorized":False,"study_result":False,"execution_admission":"HOLD"}

def main():
    p=argparse.ArgumentParser(description="off-grid interface checks only")
    p.add_argument("--prop",required=True);p.add_argument("--output",required=True)
    args=p.parse_args()
    result=run(args.prop)
    with Path(args.output).open("xb") as f:
        f.write(canonical(result)+b"\n")
    print("BS_INTERFACE_RECEIPT "+canonical({k:v for k,v in result.items() if k!="cases"}).decode("ascii"))

if __name__=="__main__":
    main()

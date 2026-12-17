"""No full-grid mode. Only fixed smoke cases and new local JSON receipt."""
from pathlib import Path
import argparse
import json
import os
import subprocess
import sys
import platform
from importlib.metadata import version
sys.path.insert(0,str(Path(__file__).resolve().parent))

from smoke_contract import canonical, digest, need, ARMS
from smoke_fixtures import packets
from smoke_score import score
from owner_pins import verify, PROP, CAL, RI

def run(prop):
    verify(prop)
    need(sys.flags.optimize in (0,1), "unreviewed optimization level")
    mode_flags=["-O"] if sys.flags.optimize else []
    results=[]
    predictor=Path(__file__).resolve().with_name("smoke_predict.py")
    # Child receives only visible bytes. No oracle file/argument or fixture
    # module import in predictor. Public source remains inspectable; this is
    # a data-flow boundary, not a sandbox or independently blind validation.
    for visible, oracle in packets():
        cp=subprocess.run([sys.executable,"-I","-B",*mode_flags,str(predictor),"--prop",str(Path(prop).resolve())],
                          input=canonical(visible),capture_output=True,timeout=30,check=True)
        need(len(cp.stdout)<=524288,"prediction result byte cap")
        result=json.loads(cp.stdout.decode("ascii"))
        need(result["optimization"] == sys.flags.optimize, "child optimization mismatch")
        assessment=score(visible,oracle,result)
        results.append({"visible":visible,"oracle":oracle,"prediction":result,
                        "assessment":assessment,"prediction_sha256":digest(result)})
    semantic_cases=[{k:v for k,v in item.items() if k not in ("prediction","prediction_sha256")}
                    | {"prediction":{k:v for k,v in item["prediction"].items() if k!="optimization"}}
                    for item in results]
    return {"semantic_sha256":digest(semantic_cases),"id":"BS-02A0-SMOKE","study":"BS-RQ-001-SYN-01",
            "evidence_class":"SMOKE_CONFORMANCE_ONLY","full_grid_executed":False,
            "independent_review":False,"preregistered":False,"physical_authorized":False,
            "grants_actuation":False,"study_result":False,"owner_pins":{"PROP":PROP,"CAL":CAL,"RI":RI},
            "environment":{"python":platform.python_version(),"jsonschema":version("jsonschema"),
                           "optimization":sys.flags.optimize},
            "cases":results,"case_count":len(results),
            "scheduled_queries":sum(len(r["visible"]["queries"]) for r in results),
            "arm_query_count":sum(len(r["visible"]["queries"])*len(ARMS) for r in results)}

def main():
    parser=argparse.ArgumentParser(description="fixed BS-02A.0 smoke conformance only")
    parser.add_argument("--prop",required=True)
    parser.add_argument("--output",required=True)
    args=parser.parse_args()
    out=Path(args.output)
    if out.exists():
        parser.error("output already exists")
    report=run(args.prop)
    raw=canonical(report)+b"\n"
    with out.open("xb") as f:
        f.write(raw)
    from hashlib import sha256
    print(json.dumps({k:report[k] for k in ("id","evidence_class","full_grid_executed",
            "case_count","scheduled_queries","arm_query_count")},sort_keys=True))
    print("SMOKE_RECEIPT_SHA256 "+sha256(raw).hexdigest())
    print("SMOKE_SEMANTIC_SHA256 "+report["semantic_sha256"])

if __name__=="__main__":
    main()

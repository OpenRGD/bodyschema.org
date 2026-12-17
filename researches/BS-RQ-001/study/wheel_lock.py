"""Construct a hash-qualified wheel candidate from an acquired wheelhouse."""
import argparse
from email.parser import BytesParser
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile
from study_plan import need, canonical

def norm(s):
    return re.sub(r"[-_.]+","-",s).lower()

def read_requirements(path):
    result={}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        name,version=line.split("==")
        key=norm(name)
        need(key not in result and re.fullmatch(r"[a-z0-9-]+",key) is not None
             and re.fullmatch(r"[A-Za-z0-9.+!-]+",version) is not None,"invalid pin")
        result[key]=version
    need(bool(result),"empty requirements")
    return result

def wheel_record(path):
    raw=path.read_bytes()
    with ZipFile(path) as z:
        names=[n for n in z.namelist() if n.endswith(".dist-info/METADATA")]
        need(len(names)==1 and z.getinfo(names[0]).file_size<1048576,"wheel metadata")
        metadata=BytesParser().parsebytes(z.read(names[0]),headersonly=True)
    return {"name":norm(metadata["Name"]),"version":metadata["Version"],
            "filename":path.name,"sha256":sha256(raw).hexdigest(),"bytes":len(raw)}

def make_lock(req,wheelhouse):
    pins=read_requirements(req)
    files=sorted(Path(wheelhouse).iterdir())
    need(len(files)==len(pins) and all(p.is_file() and p.suffix==".whl" for p in files),
         "wheelhouse must contain exactly one wheel per pin")
    records=[wheel_record(p) for p in files]
    need(len({r["name"] for r in records})==len(records)
         and {r["name"]:r["version"] for r in records}==pins,"wheel pin mismatch")
    records.sort(key=lambda r:r["name"])
    lock="".join(r["name"]+"=="+r["version"]+" --hash=sha256:"+r["sha256"]+"\n"
                 for r in records)
    return records,lock

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--requirements",required=True)
    parser.add_argument("--wheelhouse",required=True)
    parser.add_argument("--lock",required=True)
    parser.add_argument("--receipt",required=True)
    args=parser.parse_args()
    records,lock=make_lock(args.requirements,args.wheelhouse)
    with Path(args.lock).open("x",encoding="utf-8",newline="\n") as f:
        f.write(lock)
    receipt={"status":"OBSERVED_HASH_LOCK_CANDIDATE_NOT_EXECUTION_ADMISSION","wheels":records}
    with Path(args.receipt).open("xb") as f:
        f.write(canonical(receipt)+b"\n")
    print("BS_WHEEL_LOCK "+canonical(receipt).decode("ascii"))

if __name__=="__main__":
    main()

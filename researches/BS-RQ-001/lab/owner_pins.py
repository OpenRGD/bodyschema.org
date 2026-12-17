"""Verify the actual checked-out upstream files before loading owner code."""
from hashlib import sha1
from importlib.metadata import version
from pathlib import Path
import subprocess
import sys
from smoke_contract import need

PROP = "348f86fd97fa19fd911e0ca4a6bc82079416e16a"
CAL = "466a3e1fb24648a6d75d91435a0e439883af0ce0"
RI = "5372f758df79c93fc887f3858d878635447f4a4d"
BLOBS = {
    "__init__.py":"b679bcde0a7522a136274439606f33dce2a8bb77",
    "body_state.py":"5852cfa18e19c87e3c2d0134b024bd755586f5b4",
    "conditional_response.py":"0163ff16f39384fbe1d1b9eb22ad4c3fc438fb31",
    "directional_response.py":"b88133f1ec105367abce2452dbc1f640c281b321",
    "expected_response.py":"56d6ce5ea9a84f6d815b0f461e31615fa781ff40",
    "response_evidence.py":"aad95f134af7931763c882bb37f64106a6bacb50",
}

def git(root, *args):
    return subprocess.check_output(["git","-C",str(root),*args], text=True,
                                   timeout=15).strip()

def blob(path):
    need(path.is_file() and not path.is_symlink(), "expected regular owner file")
    raw = path.read_bytes()
    return sha1(("blob "+str(len(raw))).encode("ascii")+b"\0"+raw,
                usedforsecurity=False).hexdigest()

def verify(root):
    root = Path(root).resolve(strict=True)
    need(git(root,"rev-parse","HEAD") == PROP, "unexpected PROPRIO HEAD")
    need(not git(root,"status","--porcelain","--untracked-files=all","--",
                 "src/rgd_proprioception"), "modified owner source")
    package = root / "src" / "rgd_proprioception"
    need(not package.is_symlink(), "unexpected package symlink")
    tracked = git(root,"ls-files","src/rgd_proprioception").splitlines()
    actual = {str(f.relative_to(root)).replace("\\","/") for f in package.rglob("*")
              if f.is_file() and "__pycache__" not in f.parts}
    need(set(tracked) == actual, "unexpected owner package files")
    for name, expected in BLOBS.items():
        need(blob(package/name) == expected, "owner blob mismatch: "+name)
    need(sys.version_info[:2] in ((3,10),(3,12)), "use reviewed Python 3.10 or 3.12")
    need(version("jsonschema") == "4.23.0", "use upstream jsonschema pin")
    return root / "src"

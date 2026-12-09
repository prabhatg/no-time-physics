"""Read a fetched main checkout, recheck all five originals, and write a local release receipt."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from releasekit.verify_archive import replay

def git(repo, *args):
    return subprocess.check_output(["git","-C",str(repo),*args])

def verify(repo, number, directory):
    head=git(repo,"rev-parse","HEAD").decode().strip()
    remote=git(repo,"rev-parse","refs/remotes/origin/main").decode().strip()
    if head != remote:
        raise ValueError("First fetch public main and check out its exact commit.")
    def blob(name):
        return git(repo,"show",head+":"+name)
    live=blob("docs/evidence.md")
    if live != blob(f"docs/evidence_B{number}.md"):
        raise ValueError("The selected batch is not the live checkpoint in this checkout.")
    expected={}; observed=[]
    canonical=[json.loads(x) for x in blob(f"docs/replay/B{number}.jsonl").decode().splitlines()]
    with tempfile.TemporaryDirectory(prefix="check-prior-release-") as scratch:
        for line in blob(f"docs/B{number}_checksums.sha256").decode().splitlines():
            checksum,name=line.split()
            if name in expected or not name.startswith("project/") or not name.endswith("_experiment.zip"):
                raise ValueError(name)
            local=Path(scratch)/Path(name).name
            data=blob(name)
            if hashlib.sha256(data).hexdigest()!=checksum:
                raise ValueError("Git archive failed SHA-256: "+name)
            local.write_bytes(data)
            observed.append(replay(local))
            expected[name]=checksum
    if len(expected)!=5 or canonical!=observed:
        raise ValueError("Published originals, source histories or clean replay logs differ.")
    directory.mkdir(parents=True,exist_ok=True)
    dest=directory/f"verified-B{number}.json"
    receipt=dict(batch=number,commit=head,original_archives=expected)
    dest.write_text(json.dumps(receipt,indent=2)+"\n")
    print(f"Verified B{number}, five originals at {head}. Receipt {dest}.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("number",type=int)
    p.add_argument("--repo",type=Path,default=Path("repo"))
    p.add_argument("--receipts",type=Path,default=Path("publish"))
    a=p.parse_args()
    verify(a.repo,a.number,a.receipts)

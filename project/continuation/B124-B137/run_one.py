"""Freeze and score one selected local continuation batch after verification of its public predecessor."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch",type=int,choices=range(124,138))
    batch=parser.parse_args().batch
    here=Path(__file__).resolve().parent
    receipt=here/"publish"/f"verified-B{batch-1}.json"
    data=json.loads(receipt.read_text())
    expected=subprocess.check_output(["git","-C",str(here/"repo"),"rev-parse","HEAD"],text=True).strip()
    if data.get("commit")!=expected or len(data.get("original_archives",{}))!=5:
        raise SystemExit("Reverify the public predecessor first.")
    if batch in (124,129,134):
        runner="quantumwork/watch.py"
    elif batch in (125,130,135):
        runner="statwork/watch.py"
    elif batch in (126,131,136):
        runner="gaugework/watch.py"
    elif batch in (127,132,137):
        runner="gravitywork/await_gate.py"
    else:
        runner="lane118/mechanics/watch.py"
    env={**os.environ,"PYTHONDONTWRITEBYTECODE":"1","OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1"}
    subprocess.run([sys.executable,"-B",str(here/runner),str(batch)],cwd=here,env=env,check=True)

if __name__=="__main__":
    main()

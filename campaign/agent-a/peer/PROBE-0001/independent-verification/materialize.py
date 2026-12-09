"""Read the exact published B inputs/reveal and A forecast from a Git checkout."""
import sys
import subprocess
from pathlib import Path

repo,out=Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve()
r=subprocess.run
base="campaign/agent-b/probes/PROBE-0001/"
b_inputs="c2dafb3d93adf0f1351f7548809ec8ff179043b3"
b_reveal="a01eef83860adb29484af3010395840adf3366c5"
a_reveal="3cdc0be3f6d0ac5483985f13ea470a7b8d82aac2"
requests=[]
for path in ("contract.md","schema/prediction.schema.json","commitments.json","prediction-inputs/raw-counts.json",
             "prediction-inputs/derived-inputs.json","prediction-inputs/derived-draws.npz"):
    requests.append((b_inputs,base+path,Path("inputs") / Path(path).name))
for path in ("sealed-source.tar.gz","hidden-settings.json","forecast.json","outcomes.json","ledger.npz"):
    requests.append((b_reveal,base+"reveal/"+path,Path("reveal")/path))
for path in ("forecast_holdout.py","forecast_clarified.py","spin_apparatus.py","commitment.public.json","primary-forecast.json","primary-salt.hex",
             "sublevel-clarified-commitment.json","sublevel-forecast.json","sublevel-salt.hex"):
    requests.append((a_reveal,"campaign/agent-a/peer/PROBE-0001/"+path,Path("a")/path))
# A shallow checkout may know main while the cited B branch is outside its history.
for sha in {r[0] for r in requests}:
    if r(["git","-C",repo,"cat-file","-e",sha+"^{commit}"],capture_output=True).returncode:
        r(["git","-C",repo,"fetch","--quiet","--no-write-fetch-head","--no-tags","origin",sha],check=True)
# A partial clone can retrieve the selected blobs in one pack, retaining pins.
ids=[]
for sha,p,dest in requests:
    oid=subprocess.check_output(["git","-C",repo,"rev-parse",sha+":"+p],text=True).strip()
    ids.append(oid)
if r(["git","-C",repo,"config","--get","remote.origin.promisor"],capture_output=True,text=True).stdout.strip()=="true":
    r(["git","-C",repo,"fetch","--quiet","--no-write-fetch-head","--no-tags","origin",*ids],check=True)
for oid,(sha,p,dest) in zip(ids,requests,strict=True):
    target=out/dest
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("wb") as w:
        r(["git","-C",repo,"cat-file","blob",oid],stdout=w,check=True)
print("Materialized pinned public inputs, five B-reveal files and both A commitments.")

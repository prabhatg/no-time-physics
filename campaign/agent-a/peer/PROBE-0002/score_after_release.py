"""After peer release only: score publicly specified standard stage CSV and pair CSV."""
import argparse
import csv
from pathlib import Path
import json

import numpy as np

root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("stage_csv",help="label,stage_count; raw encoder counts including offset 137; blank count = missing")
parser.add_argument("pairs_csv",help="label_a,label_b; unordered true pairs, four disjoint pairs per bench")
parser.add_argument("output_json")
args=parser.parse_args()
f=json.loads((root/"agent-a-spatial-forecast.json").read_text())["families"]
with Path(args.stage_csv).open() as inp: rows=list(csv.DictReader(inp))
with Path(args.pairs_csv).open() as inp: pairs=list(csv.DictReader(inp))
labels={n for family in f.values() for n in family["order"]}
stage={}
for row in rows:
    key=row["label"]
    if key in stage or key not in labels: raise ValueError(f"Duplicate/unknown stage label: {key}")
    value=row["stage_count"].strip()
    stage[key]=(int(value)-137)*.00031 if value else None
allpairs=[]
for p in pairs:
    left,right=sorted((p["label_a"],p["label_b"]))
    if left not in labels or right not in labels or left==right or left.split("-")[0]!=right.split("-")[0]:
        raise ValueError("Pair labels are invalid or from different benches")
    allpairs.append((left,right))
seen=[key for pair in allpairs for key in pair]
if len(set(seen))!=len(seen): raise ValueError("A specimen appears in more than one registered pair")
result={}
for name,z in f.items():
    ord=z["order"]
    ok=all(stage.get(s) is not None for s in ord)
    y=np.array([stage[s] for s in ord]) if ok else None
    expected_pairs=[(a,b) for a,b in allpairs if a in z["specimens"]]
    covers=[z["specimens"][s]["positive_span_bracket"][0]<=stage[s]<=z["specimens"][s]["positive_span_bracket"][1] for s in ord if stage.get(s) is not None]
    joint=None
    if ok and z["rank_resolved"]:
        centers=np.array([z["specimens"][s]["span"] for s in ord])
        delta=y-centers
        joint=float(delta@np.linalg.solve(np.asarray(z["full_family_covariance"]),delta))
    calls=[]
    for a,b in expected_pairs:
        sign=z["pairs"][a+"/"+b]["sign"]
        eligible=stage.get(a) is not None and stage.get(b) is not None
        if sign and eligible: calls.append(sign*(stage[b]-stage[a])>0)
    joint_ok=(joint<=z["mc_joint_99_cutoff"]) if joint is not None else name=="Z"
    req={"W":24,"I":18,"Z":0}[name]
    pair_ok=(len(calls)>=req and all(calls)) if name!="Z" else len(calls)==0
    complete=ok and len(expected_pairs)==24
    result[name]={"available_stages":len(covers),"supplied_pairs":len(expected_pairs),"true_pair_calls":len(calls),
                 "wrong_calls":len(calls)-sum(calls),"brackets_missed":len(covers)-sum(covers),
                 "joint_Q":joint,"primary_MC_99_cutoff":z.get("mc_joint_99_cutoff"),
                 "descriptive_chi_square99_pass":joint<=73.6826 if joint is not None else None,
                 "status":("pass" if joint_ok and pair_ok and all(covers) else "fail") if complete else "inconclusive",
                 "RMSE_if_identified":float(np.sqrt(np.mean(delta**2))) if joint is not None else None}
Path(args.output_json).write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")

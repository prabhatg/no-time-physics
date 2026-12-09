"""Label-level and true-pair diagnostics for the frozen score; no fitted parameters."""
import csv
import json
from pathlib import Path

here=Path(__file__).resolve().parent
data=json.loads((here/"agent-a-spatial-forecast.json").read_text())["families"]
with (here/"revealed/stages.csv").open() as f: stage={r["label"]:(int(r["stage_count"]) if r["stage_count"] else None) for r in csv.DictReader(f)}
with (here/"revealed/true_pairs.csv").open() as f: pair_rows=list(csv.DictReader(f))
points=[];pairs=[]
for kind,f in data.items():
    for label in f["order"]:
        spec=f["specimens"][label];raw=stage.get(label)
        length=(raw-137)*.00031 if raw is not None else None
        lo,hi=spec["positive_span_bracket"]
        residual=length-spec["span"] if length is not None and spec["span"] is not None else None
        points.append(dict(family=kind,label=label,absolute_action=spec["absolute_action"],raw_encoder_count=raw,
            measured_span=length,forecast_span=spec["span"],forecast_SE=spec["SE"],
            measured_minus_forecast=residual,bracket_lower=lo,bracket_upper=hi,
            bracket_contains=(lo<=length<=hi if length is not None else None),stage_missing=raw is None))
    for p in pair_rows:
        a,b=sorted([p["label_a"],p["label_b"]])
        if a not in f["specimens"]:continue
        fp=f["pairs"][a+"/"+b];ra,rb=stage.get(a),stage.get(b)
        dx=(rb-ra)*.00031 if ra is not None and rb is not None else None
        sign=fp["sign"]
        state=("missing" if dx is None else "abstained" if sign==0 else "correct" if sign*dx>0 else "wrong_or_tied")
        pairs.append(dict(family=kind,label_a=a,label_b=b,measured_b_minus_a=dx,
                           forecast_b_minus_a=fp["difference_second_minus_first"],forecast_SE=fp["SE"],
                           registered_sign=sign,outcome=state))
for file,rows in (("specimen-errors.csv",points),("pair-outcomes.csv",pairs)):
    with (here/file).open("w") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
assert len(points)==144 and len(pairs)==72

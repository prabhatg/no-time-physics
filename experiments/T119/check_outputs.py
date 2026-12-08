"""Independent post-primary integrity checks for the released census and scored tables."""
import csv
import json
import math
from pathlib import Path
import random
from collections import defaultdict

def records(path):
    with Path(path).open() as f:
        return list(csv.DictReader(f))

r=random.Random(3711701)
for row in records("short-contact.csv"):
    repeats=int(row["launches"])
    assert sum(r.random()<.4 for _ in range(repeats))==int(row["reflections"])
study=json.loads(Path("design.json").read_text())["id"]
rows=records("observations.csv")
s=json.loads(Path("summary.json").read_text())
p=0.4013671875
assert s["p"]==p
assert s["matrix_parity"]<5e-14
by_launch=defaultdict(float)
for row in records("raw-moments.csv"):
    if "frequency_index" in row:
        if row["frequency_index"]!="0":
            continue
        by_launch[row["route"],row["deadline"]]+=float(row["exact_re"])
    else:
        by_launch[row["route"],row["deadline"]]+=float(row["reference_probability"])
assert all(abs(m-1)<1e-11 for m in by_launch.values())
if study in ("G181","G182"):
    sums=defaultdict(int)
    for row in records("raw-blocks.csv"):
        sums[row["route"],row["deadline"],row["block"]]+=int(row["launches"])
    assert all(m==4096 for m in sums.values())
for row in rows:
    if "obs_re" in row:
        delta=math.hypot(float(row["pred_re"])-float(row["obs_re"]),
                         float(row["pred_im"])-float(row["obs_im"]))
        limit=.01
    else:
        delta=abs(float(row["predicted"])-float(row["observed"]))
        limit=.02
    assert abs(delta-float(row["absolute_error"]))<1e-11
    assert int(delta<=limit)==int(row["pass"])
print(f"{study} verified calibration census, original launch normalization, scores and decisions")

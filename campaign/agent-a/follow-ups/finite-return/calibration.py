"""Issue 101 post-primary conditional injection test; reread actual port counts."""
import csv
import gzip
import io
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
rng = np.random.Generator(np.random.PCG64(2026121002))
cells = {}
with gzip.open(ROOT / "ports.csv.gz", "rt") as stream:
    for row in csv.DictReader(stream):
        if int(row["budget"]) != 8388608:
            continue
        key = (int(row["u"]), row["world"], int(row["rep"]))
        arm = int(row["moving"])
        a, b = int(row["A"]), int(row["B"])
        plus, minus = (b, a) if int(row["swapped"]) else (a, b)
        counts = cells.setdefault(key, np.zeros((2,2), dtype=int))
        counts[arm] += (plus, minus)

out = io.StringIO(newline="")
write = csv.writer(out, lineterminator="\n").writerow
write(["u","world","rep","rest_plus","rest_minus","lap_plus","lap_minus","adjusted_z","detected"])
summary = {}
for (u, world, rep), observed in cells.items():
    totals = observed.sum(axis=1)
    # Condition only on accepted totals, with fresh independent calibration sign counts.
    plus = rng.binomial(totals, [.5, .51 if world == "reader" else .5])
    reference = np.column_stack((plus, totals-plus))
    z = None
    if observed.min() > 0 and reference.min() > 0:
        difference = np.log(observed) - np.log(reference)
        contrast = difference[1,0] - difference[1,1] - difference[0,0] + difference[0,1]
        z = contrast / math.sqrt((1/observed + 1/reference).sum())
    hit = int(z is not None and z > 2.326348)
    write([u,world,rep,*reference.ravel(),z,hit])
    counts = summary.setdefault(f"{u}-{world}",dict(trials=0, hits=0))
    counts["trials"] += 1
    counts["hits"] += hit
for key, counts in summary.items():
    assert counts["trials"] == 256
    fraction = counts["hits"] / 256
    counts["passed"] = fraction >= .9 if key.endswith("contact") else fraction <= .035
(ROOT / "injection.csv.gz").write_bytes(gzip.compress(out.getvalue().encode(), mtime=0))
(ROOT / "injection.json").write_text(json.dumps(summary, indent=2)+"\n")
print(summary)

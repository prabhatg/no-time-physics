"""Compare raw integer event data and numerical outputs of a clean regeneration."""
import csv
import json
from math import isclose
from pathlib import Path
import sys
import numpy as np

root = Path(__file__).resolve().parent
out = Path(sys.argv[1])
for file in ("modes.csv","clock.csv","exact.csv","exponent.csv","checks.csv"):
    with (root/file).open() as baseline, (out/file).open() as fresh:
        left,right = list(csv.reader(baseline)),list(csv.reader(fresh))
    assert left[0]==right[0] and len(left)==len(right), file
    for i,(a,b) in enumerate(zip(left[1:],right[1:])):
        assert len(a)==len(b)
        for x,y in zip(a,b):
            if x!=y:
                assert isclose(float(x),float(y),rel_tol=1e-10,abs_tol=1e-12),(file,i,x,y)
assert json.loads((root/"graph.json").read_text())==json.loads((out/"graph.json").read_text())
with np.load(root/"trajectories.npz") as a, np.load(out/"trajectories.npz") as b:
    assert set(a.files)==set(b.files)
    for key in a.files:
        assert np.array_equal(a[key],b[key]),key
print("Reproduced all exclusion trajectories, event graph, statistical and exact checks.")

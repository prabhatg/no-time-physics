import csv
from math import isclose
from pathlib import Path
import sys
import numpy as np
root = Path(__file__).resolve().parent
out = Path(sys.argv[1])
for name in ("transfer.csv","sensor.csv","modes.csv","checks.csv"):
    with (root/name).open() as r,(out/name).open() as s:
        a,b=list(csv.reader(r)),list(csv.reader(s))
    assert a[0]==b[0] and len(a)==len(b),name
    for i,(c,d) in enumerate(zip(a,b)):
        assert len(c)==len(d)
        for x,y in zip(c,d):
            if x!=y:
                assert isclose(float(x),float(y),rel_tol=2e-9,abs_tol=2e-10),(name,i,x,y)
with np.load(root/"trajectory_records.npz") as a,np.load(out/"trajectory_records.npz") as b:
    assert set(a.files)==set(b.files)
    for key in a.files:
        np.testing.assert_allclose(a[key],b[key],atol=2e-10,rtol=2e-9)
print("Reproduced elastic collision trajectory records, numerical and transfer scores.")

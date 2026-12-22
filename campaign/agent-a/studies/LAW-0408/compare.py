"""Check all printed tokens. Small last-digit drift allowed for optimization and inverse CDFs."""
import sys, math
from pathlib import Path
file,out=sys.argv[1:]
for left,right in zip(Path(file).read_text().splitlines(),Path(out).read_text().splitlines(),strict=True):
    for a,b in zip(left.split(),right.split(),strict=True):
        if a==b:continue
        x,y=float(a),float(b)
        rel,ab=(1e-7,1e-9)
        if file.startswith("rare"):
            rel,ab=(0,.01)
            if abs(x)>1e30:rel=1e-3  # diagnostic lifetime at a fitted proposal mode only
            if abs(x)>1000:ab=30 # effective size under fitted proposal
        assert math.isclose(x,y,rel_tol=rel,abs_tol=ab),(left,right)

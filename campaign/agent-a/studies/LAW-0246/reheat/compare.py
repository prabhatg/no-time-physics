"""Cross-platform numerical tolerances. Hashes cover the archived logs."""
import math,sys
from pathlib import Path
for a,b in zip(Path(sys.argv[1]).read_text().splitlines(),sys.stdin.read().splitlines(),strict=True):
    for j,(x,y) in enumerate(zip(a.split(),b.split(),strict=True)):
        if x==y: continue
        rel,ab=1e-5,1e-12
        if a[0].isdigit():
            if j in (0,1,2): assert float(x)==float(y)
            if j in (5,6,15,17): rel=.005
            if j in (10,11): ab=1e-4
        if a.startswith('max '): ab=.001 if j>5 else 3.
        if a.startswith('iteration'): ab=3e-5
        if a.startswith('local_velocity'): rel=.01
        assert math.isclose(float(x),float(y),rel_tol=rel,abs_tol=ab),(a,b)

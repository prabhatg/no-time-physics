import math,sys
from pathlib import Path
for a,b in zip(Path(sys.argv[1]).read_text().splitlines(),sys.stdin.read().splitlines(),strict=True):
    if a==b:continue
    for x,y in zip(a.split(),b.split(),strict=True):
        if x==y:continue
        assert not x.lstrip('-').isdigit()
        # Tiny-valued energy densities must retain their relative accuracy.
        tol=0 if sys.argv[1]=='heating.log' else 1e-12
        assert math.isclose(float(x),float(y),rel_tol=2e-6,abs_tol=tol),(a,b)

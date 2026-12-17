from math import isclose
from pathlib import Path
import sys
a,b=[Path(path).read_text().split() for path in sys.argv[1:]]
assert len(a)==len(b)
for i,(x,y) in enumerate(zip(a,b)):
    if x!=y:
        assert isclose(float(x),float(y),abs_tol=2e-6,rel_tol=1e-6), (i,x,y)

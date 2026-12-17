"""Exact categorical checks, precision of the reported table for floating columns."""
import math, sys
want=open(sys.argv[1]).read().split()
got=sys.stdin.read().split()
assert len(want)==len(got)
for i,(x,y) in enumerate(zip(want,got)):
    if x==y:
        continue
    if '.' not in x and 'e-' not in x:
        raise ValueError((i,x,y))
    a,b=float(x),float(y)
    if not (math.isfinite(b) and math.isclose(a,b,rel_tol=1.2e-5,abs_tol=1e-10)):
        raise ValueError((i,x,y))

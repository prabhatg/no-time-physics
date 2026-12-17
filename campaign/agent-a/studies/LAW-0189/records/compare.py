from pathlib import Path
import sys,math
a,b=[Path(x).read_text().split() for x in sys.argv[1:]]
assert len(a)==len(b)
def value(x):return 0 if x=='tiny' else float(x)
for i,(x,y) in enumerate(zip(a,b)):
    if x!=y:
        assert math.isclose(value(x),value(y),rel_tol=5.e-6,abs_tol=5.e-14),(i,x,y)

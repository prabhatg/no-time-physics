"""Match exact tokens literally. Only decimal outputs use a tolerance.
Validation assertions in generating scripts remain primary."""
import re,sys,math
from pathlib import Path
s=Path(sys.argv[1]).read_text()
t=Path(sys.argv[2]).read_text()
pattern=r'(?<![\w.])[-+]?(?:\d+\.\d*(?:e[-+]?\d+)?|\d+e[-+]?\d+)(?![\w.])'
def split(x):
    return re.split('('+pattern+')',x)
a,b=map(split,[s,t])
assert len(a)==len(b)
for i,(p,q) in enumerate(zip(a,b)):
    if p==q:continue
    if i%2==0 or not math.isclose(float(p),float(q),abs_tol=2e-10,rel_tol=2e-8):
        raise AssertionError((sys.argv[1],i,p[-120:],q[-120:]))

"""Only rounded decimal entries may vary. Preserve structure, counts and signs of decisions."""
import re,sys
from pathlib import Path
def parts(path):
    return re.split(r'([-+]?\d+\.\d+(?:e[+-]?\d+)?)',Path(path).read_text())
a,b=map(parts,sys.argv[1:])
if a[::2]!=b[::2]:raise ValueError('text or integer changed')
tol=2.e-5 if sys.argv[1] in ("ions.log","real.log","sym.log","matched.log") else 2.e-7
for x,y in zip(a[1::2],b[1::2]):
    if abs(float(x)-float(y))>tol+abs(float(x))*1e-8:raise ValueError((x,y))
print('matched',sys.argv[1],'within decimal tolerance')

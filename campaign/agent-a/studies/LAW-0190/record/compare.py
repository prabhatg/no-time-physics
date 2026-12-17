from math import isclose
from pathlib import Path
import sys
def cmp(a,b):
    assert len(a)==len(b)
    for x,y in zip(a,b):
        if x==y: continue
        try:
            x1,y1=float(x),float(y)
        except ValueError: raise ValueError((x,y))
        assert isclose(x1,y1,rel_tol=3e-6,abs_tol=1e-13),(x,y)
def logs(p):
    return [x.split() for x in Path(p).read_text().replace('..',' ').splitlines()]
old,new=logs(sys.argv[1]),logs(sys.argv[2])
assert len(old)==len(new)
for a,b in zip(old,new):cmp(a,b)
if "check_rank" in sys.argv[1]:
    print("Finite spectral regression verified")
    sys.exit(0)
chunks=[[],[],[]]
for line in new:
    if line[0]=='face':ix={24:0,36:1,48:2}[int(line[2])]
    if line[0] in ('face','receiver','challenge','control'):
        chunks[ix].append(line[:2]+line[3:])
assert len(chunks[2])==len(chunks[1])
for a,b in zip(chunks[1],chunks[2]):cmp(a,b)
print('Observation tolerance and 36 to 48 quadrature refinement verified')

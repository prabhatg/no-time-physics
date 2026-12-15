"""Reject class changes, compare generated floating values to recorded ones."""
from pathlib import Path
from math import isclose,isnan
import sys
for f in ('refine.txt','raw.txt','period.log','swap.log'):
    a=Path(f).read_text().split()
    b=(Path(sys.argv[1])/f).read_text().split()
    assert len(a)==len(b)
    for x,y in zip(a,b):
        if x==y:continue
        a1,b1=float(x),float(y)
        assert isclose(a1,b1,rel_tol=2e-6,abs_tol=3e-7),(f,x,y)
print('Verified spectra, static signs, density alternatives, critical sizes and axis checks')

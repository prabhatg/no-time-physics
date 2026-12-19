"""Fallback for last-bit numerical differences on other BLAS implementations."""
import sys,re
from pathlib import Path
import numpy as np
a,b=map(Path,sys.argv[1:3])
if a.suffix=='.dat':
    x,y=np.loadtxt(a),np.loadtxt(b)
else:
    def split(f):
        pieces=re.split(r'(?<![\w.])([-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?)(?![\w.])',' '.join(f.read_text().split()))
        return pieces[::2],np.array(pieces[1::2],float)
    h,x=split(a);g,y=split(b)
    assert h==g
assert np.isfinite(x).all() and np.isfinite(y).all() and x.shape==y.shape
np.testing.assert_allclose(x,y,rtol=2e-7,atol=2e-9)
print('roundoff-tolerant match',a)

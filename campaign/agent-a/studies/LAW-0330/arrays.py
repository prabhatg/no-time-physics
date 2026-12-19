"""Compare numeric files including signed zeros and integer-looking rounded floats."""
import sys,numpy as np
from pathlib import Path
def compare(a,b):
    x=np.loadtxt(a,ndmin=2);y=np.loadtxt(b,ndmin=2)
    assert x.shape==y.shape and np.isfinite(x).all() and np.isfinite(y).all()
    np.testing.assert_allclose(x,y,atol=2e-8,rtol=2e-8)
if __name__=='__main__':compare(*sys.argv[1:])

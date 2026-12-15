"""Compare actual records to fixed-platform outputs, with explicit floating tolerance."""
import numpy as np
import sys,re
from pathlib import Path
def close(a,b):
    assert np.isfinite(a).all() and np.isfinite(b).all() and a.shape==b.shape
    return np.allclose(a,b,rtol=1e-7,atol=1e-10)
def records(ref,trial):
    for f in sorted(ref.glob('*.dat')):
        for suffix in ('.dat','.obs'):
            a=np.loadtxt(f.with_suffix(suffix))
            b=np.loadtxt(trial/(f.stem+suffix))
            idx=[0] if suffix=='.dat' else [0,5,6]
            assert np.array_equal(a[:,idx],b[:,idx]) and close(a,b), f.stem+suffix
        for path in (ref,trial):
            g=(path/(f.stem+'.check')).read_text().split()
            assert g[0]=='gauge' and 0<=float(g[1])<1e-7
    assert len(list(ref.glob('*.dat')))==12
    assert close(np.array([0.,1.]),np.array([1e-11,1+1e-9]))
    assert not close(np.array([0.,1.]),np.array([1e-7,1+1e-4]))
    print('Verified 12 streams within observation tolerances')
if sys.argv[1]=='records':
    records(*map(Path,sys.argv[2:]))
else:
    text=[Path(p).read_text() for p in sys.argv[1:]]
    pattern=r'\d+\.\d+'
    assert re.sub(pattern,'@',text[0])==re.sub(pattern,'@',text[1])
    a,b=[np.array(re.findall(pattern,x),float) for x in text]
    assert np.allclose(a,b,rtol=2e-5,atol=2e-5)
    print('Verified operator ranges and exact sample decisions')

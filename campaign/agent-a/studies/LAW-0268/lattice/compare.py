from pathlib import Path
import numpy as np,sys
from cases import cases
d=Path(sys.argv[1])
count=0
for n,args in cases.items():
    for ext in ['log','csv','phase']+(['masks','gw','slice'] if args[-2]!=40 else []):
        name=n+'.'+ext
        a,b=[np.loadtxt(f,delimiter=',' if ext=='csv' else None) for f in [Path(name),d/name]]
        assert a.shape==b.shape and np.isfinite(b).all(),name
        if ext=='gw':
            assert np.allclose(a,b,rtol=.0001,atol=1e-40),name
        else:assert np.allclose(a,b,rtol=1e-5,atol=2e-8),name
        count+=1
assert (d/'summary.log').read_bytes()==Path('summary.log').read_bytes()
print(len(cases),'lattice evolutions and',count,'tables passed')

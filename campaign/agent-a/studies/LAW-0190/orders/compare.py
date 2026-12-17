from pathlib import Path
import sys,numpy as np
for name in ('bands','joint','motif','rival'):
    f=name+'.csv'
    def read(x):return np.genfromtxt(x,delimiter=',',names=True)
    a,b=read(f),read(Path(sys.argv[1])/f)
    assert a.dtype==b.dtype and a.shape==b.shape
    for k in a.dtype.names:
        if k in {'d','N','r','design','band','matched','count','pairs','used','n0','n1','n2'}:
            assert np.array_equal(a[k],b[k])
        else:
            np.testing.assert_allclose(a[k],b[k],rtol=1e-7,atol=1e-9)
    print(name,len(a),'rows verified')

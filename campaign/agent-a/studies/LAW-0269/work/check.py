from pathlib import Path
import sys,numpy as np
d=Path(sys.argv[1])
def records(p):
    return sorted(f.name for f in p.iterdir() if f.suffix in ('.series','.test','.gw','.log'))
assert len(records(d))==21 and records(d)==records(Path('.'))
for n in records(d):
    if n.endswith('.log') and n.split('.')[0] in ['base','fine','seed','fall']:
        for i,j in zip(Path(n).read_text().splitlines(),(d/n).read_text().splitlines(),strict=True):
            assert i.split()[0]==j.split()[0]
            a,b=[np.array(s.split()[1:],float) for s in (i,j)]
            assert np.allclose(a,b,rtol=2e-6,atol=1e-8),n
    else:
        a,b=np.loadtxt(n),np.loadtxt(d/n)
        assert a.shape==b.shape and np.allclose(a,b,rtol=2e-6,atol=1e-38 if n.startswith('gw') else 1e-8),n
print('21 coupled field tables reproduced')

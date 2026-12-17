import sys
from pathlib import Path
import numpy as np
q=Path(sys.argv[1])
files=lambda d:sorted(p.name for p in d.iterdir() if p.suffix in ['.flow','.trace','.par'])
assert files(q)==files(Path('.'))
same=0
for f in files(q):
    if (q/f).read_bytes()==Path(f).read_bytes():same+=1
    else:np.testing.assert_allclose(np.loadtxt(q/f),np.loadtxt(f),rtol=2e-6,atol=1e-10)
assert len(files(q))==49
print('Response files checked 49, byte-identical',same)

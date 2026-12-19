from pathlib import Path
import numpy as np
import os,sys,re
main,ir=map(Path,sys.argv[1:])
def match(f,rtol=2e-6,atol=3e-7):
    p=Path(f);q=(ir if f.startswith('ir.') else main)/f
    if f.endswith('.dat'):
        a=np.loadtxt(p);b=np.loadtxt(q)
        assert a.shape==b.shape and np.isfinite(b).all()
        np.testing.assert_allclose(b,a,rtol=rtol,atol=atol)
        print(f,len(a),'rows passed')
        return
    if p.read_bytes()==q.read_bytes():
        print(f,'identical');return
    if f=='ep.log':raise AssertionError(f)
    pattern=r'(?<![\w.])([-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?)(?![\w.])'
    def parts(path):return re.split(pattern,' '.join(path.read_text().split()))
    a,b=parts(p),parts(q)
    assert a[::2]==b[::2],f
    np.testing.assert_allclose(np.array(a[1::2],float),np.array(b[1::2],float),rtol=rtol,atol=atol)
    print(f,'numeric match')
for f in ['band','area','ir','count','wave']:
    match(f+'.dat');match(f+'.log')
for f in ['optics.log','probes.log','massive.dat','ep.log']:match(f)
match('sky.log',atol=1e-5)
if os.getenv('PP_COV'):match('sky-full.log',atol=1e-5)
else:print('Optional full unbinned check skipped without original covariance')

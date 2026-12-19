"""Optional parent-side input regeneration. The main replay uses rival-input.dat."""
import os,sys
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[var]='1'
from pathlib import Path
from hashlib import sha256
import numpy as np
root=Path(sys.argv[1] if len(sys.argv)>1 else '../LAW-0336').resolve()
pins={
    'reserve.dat':'57c16dec8d15f7e4cdc2c27816a00ca73d2fa8f4aba13076814c7a45dbb32e1a',
    'layers.py':'c61d16b9d0874ff918b92ac03751edc58a0e0ec157169713cae985e8ce06d791',
    'improve.py':'52417d7a34f0ade411ceffc85360c1b8b60c4cf1997a5cc788510210ad3836b2',
    'stable.py':'3876853619fcecc8f2481b4fb086f24a6d79c05faae799586bc90caf27e126c3',
    'tensor.py':'21d159345ca0e8bace9a53906ed915b1b2c583a682758521c42ec099a676c811',
    'trace.py':'d88e877bf613b4c3db9911ab02dc8f127db93b2e21d05458ec651811b840342d'}
for file,digest in pins.items():
    assert sha256((root/file).read_bytes()).hexdigest()==digest,file
sys.path.insert(0,str(root))
from layers import grid
data=np.loadtxt(root/'reserve.dat')
rows=[]
for rho,N in ((65536,512),(262144,680)):
    grid0=grid(N,[[1,-9,16,-8]],rho,range(1,9))[0]
    for i,(a,b) in enumerate(grid0,1):
        rows.append((rho,4,0,i,a,b))
    for r,n,extra,c,q,a,b in data:
        if r==rho and n==192:
            rows.append((r,n,extra,q,a,b))
assert len(rows)==48
np.savetxt('rival-input.dat',rows,fmt='%.12g')

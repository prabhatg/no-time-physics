# Optional regeneration from Zenodo's Ground State delta=1 raw .mat.
from scipy.io import loadmat
from pathlib import Path
from hashlib import sha256
import numpy as np
import sys
f=Path(sys.argv[1])
assert sha256(f.read_bytes()).hexdigest()=='ee4737a8b111ebfebd4502b4bb540ccddc2f049d06d32d01d4009edea863b135'
d=loadmat(f,simplify_cells=True)
m=d['combtomohistory'].astype(int)
r=d['combdatasorted'].astype(np.int64)
assert r.shape==(243,201) and np.all(r[:,0]==np.arange(243))
assert m.shape==(243,51) and np.all(m[:,:46]==m[:,5:])
assert np.all(m[242]==5)
# Keep original row and shot order, unsigned user codebook entries, original 12-bit words.
z=51-np.bitwise_count(r[-1,1:]).astype(int)
w=np.column_stack((m[:,17:22],(r[:,1:]>>17)&4095))
np.savetxt('ion_window.txt',w,fmt='%d',header=' '.join(map(str,z)))

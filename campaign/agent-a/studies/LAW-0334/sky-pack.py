"""Use the original two upstream Pantheon+ files to construct archival inputs."""
import numpy as np, hashlib, sys
from pathlib import Path
data,cov=map(Path,sys.argv[1:])
for p,expected in ((data,'1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8'),(cov,'abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc')):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==expected
z,hel,y=np.loadtxt(data,skiprows=1,usecols=(2,6,8),unpack=True)
C=np.loadtxt(cov,skiprows=1).reshape(len(z),len(z))
sel=z>.01
np.savetxt("sky-selected.dat",np.where(sel)[0],fmt="%d")
C=C[sel][:,sel]
z,hel,y=z[sel],hel[sel],y[sel]
assert abs(C-C.T).max()<1e-10
np.linalg.cholesky(C)
ix=np.digitize(np.log(z),np.linspace(np.log(z.min()),np.log(z.max()),61)[1:-1])
bins,ix=np.unique(ix,return_inverse=True)
W=np.eye(len(bins))[ix].T/C.diagonal()
W/=W.sum(1,keepdims=True)
w=W[ix,np.arange(len(z))]
np.savetxt('sky-plus.dat',np.c_[z,hel,y,ix,w],fmt=['%.10g','%.10g','%.12g','%d','%.16g'],header='zHD zHEL m_b_corr bin normalized_weight')
np.savetxt('sky-pluscov.dat',W@C@W.T,fmt='%.16g')
print('Pantheon+ light curves bins',len(z),len(bins))

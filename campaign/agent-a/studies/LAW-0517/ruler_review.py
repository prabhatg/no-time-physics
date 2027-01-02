"""Exploratory common-ruler null projection, from the independent distance evaluator."""
from acoustic_review import *
z,y=np.loadtxt(folder/'desi_mean.txt',usecols=(0,1),unpack=True)
labels=np.loadtxt(folder/'desi_mean.txt',dtype=str,usecols=2,skiprows=1)
cov=np.loadtxt(folder/'desi_cov.txt')
L=np.linalg.cholesky(cov)
whiten=lambda x: np.linalg.solve(L,x)
obs=whiten(y)
p={k:whiten(predictions(calibrate(k),z,labels)) for k in ('constant','record','rolling')}
for k,h in [('constant','record'),('record','constant'),('rolling','record'),('record','rolling')]:
    u,v=p[k],p[h]
    t=v-(u@v)/(u@u)*u
    assert abs(t@u)<1.e-9
    D=np.linalg.norm(t)
    Z=obs@t/D
    summary(k+'_free_null_vs_'+h+'_fixed_alternative_D_Z_p_power',D,Z,norm.sf(Z),norm.cdf(D-norm.ppf(.99)))

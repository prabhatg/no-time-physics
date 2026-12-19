"""Post-score check. No sample-dependent mass calibration, same μ=1 target."""
from medium import *
from scipy.stats import t as student
data=[]
for j in range(8):
    n=1024; P=np.random.default_rng(333000+100*j+n).uniform(-1,1,(n,2))
    P=P[P[:,0].argsort()]
    A=pair(P);t=P.mean(1);x=(P[:,0]-P[:,1])/2
    y=[]
    for coord in (t,x):
        weight=(1+.6*coord**2)**2
        p=weight/(n*(153/125))
        y.append(response(A,p,1))
        # Flat spurion with common local multiplier reproduces the same p.
        assert np.max(abs((1/(n/weight))/(153/125)-p))<1e-16
    data.append(y[0]-y[1])
print('unadjusted split',*data)
print('mean',np.mean(data),'half95',student.ppf(.975,7)*np.std(data,ddof=1)/np.sqrt(8))

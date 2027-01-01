"""Exploratory positive wavelength-integral bound from adjacent redshift bins."""
import numpy as np
from scipy.optimize import nnls
from shape import data,crit,pw
from math import sqrt,log,log10,exp
b=data['envelope']
V=np.array(b['cov'])
E=np.array(b['edges'])
y=np.array(b['residual'])
D=-np.diff(np.eye(len(y)),axis=0)
W=D@V@D.T
L=np.linalg.cholesky(W).T
flow=np.array(b['flow_z'])
print('flow objects',len(flow),'min max',min(flow),max(flow))
print('mean log ratio (unit gain rate, zcal=.005) %.9f'%exp((np.log1p(flow).mean()-log(1.005))/2))
def solve(label,Z):
    # An upper bound on the covered fraction in each bin. Allow zero calibration distance.
    P=np.array([np.mean((1+Z)*1.25-1>l) if r>.25 else 0. for l,r in zip(E,E[1:])])
    q=np.maximum(P[:-1],P[1:])
    u=q+nnls(L,-L@q)[0]
    assert np.all(np.minimum(np.r_[0,u],np.r_[u,0])>=P-1e-10)
    assert min(W@u)>-1e-9 and abs((W@u)@(u-q))<1e-9
    c=u@D
    assert abs(sum(c))<1e-12
    t=c@y
    s=sqrt(c@V@c)
    goal=5*log10(72.30/69.52)
    print(label,'minimum weights',' '.join('%.7g'%a for a in q))
    print('optimized',' '.join('%.7g'%a for a in u))
    print('obs SE target z upper-mag upper-ratio power',' '.join('%.9g'%v for v in
           (t,s,goal,(t-goal)/s,t+crit*s,10**((t+crit*s)/5),pw(goal/s))))
for f in (.06,.1,.15):solve(str(f),np.array([f]))
solve('equal-host-proxy',flow)

"""Direct state and common-source diagnostics from exactly the same activated cycles."""
import numpy as np
from scipy.special import exp1
import math
rows=[x.split() for x in open('paths.dat')]
for T in (20,30,40):
    shots=[r for r in rows if int(r[0])==T]
    assert len(shots)==64
    allphi=np.array([float(a) for r in shots for a in r[5:]])
    assert np.max(abs(allphi))>0
    # Common electric battery in charge-one path readout. Interfering fluxes -1 and 0.
    print(T,'phases',len(allphi),'winding ambiguities',np.count_nonzero(abs(allphi)>np.pi))
    for width in (1,10,100):
        cohort=np.arange(100,100+width)
        factor=len(np.intersect1d(cohort-1,cohort+1))/width
        assert factor==max(1-2/width,0)
        print(width,'contrast %.8f P+ %.8f'%(factor*.24,.5+.12*factor*np.mean(np.cos(allphi))))
    active=[]
    for j in range(32):
        X=[r for r in shots if int(r[1])==j]
        k=sum(len(r)-5 for r in X)
        active.append(k)
        # An edge crosses the cut twice per activated cycle. One positive mode per pair.
        B=np.kron(np.eye(k),np.array([[1],[-1]]))
        eig=np.linalg.eigvalsh(B@B.T)
        assert np.max(abs(eig[k:]-2))<1.e-12
        assert np.max(abs(eig[:k]))<1.e-12
    # Inclusive equal-phase pair transfer of the squared two-hop term
    for j in range(2):
        X=[r for r in shots if int(r[2])==j]
        n=np.array([int(r[4]) for r in X])
        v=np.array([sum(math.cos(float(x)) for x in r[5:]) for r in X])
        inc=n+.8*v
        assert min(inc)>=0 and np.all(inc<=n*n+1e-12)
        print('orientation',j,'neutral vs charge-one two-hop norm² %.7f %.7f'%(np.mean(n*n),inc.mean()))
r=.5
for h in [r,.1,.01,.001]:
    k=h/(1-h*h)
    e,A=np.linalg.eigh([[0,-k],[-k,1]])
    assert abs(A[1,0]/A[0,0]-h)<1e-13
    print('electric branch r %.4g Wilson %.10f gap %.10f'%(h,h/(3*(1+h*h)),e[1]-e[0]))

import numpy as np
from math import exp, acosh, log
from itertools import permutations
m=.1
r=exp(-4*acosh(1+m*m/2))
labels=[(k-b,b) for k in range(17) for b in range(k+1)]
def coef(a,b):
    return r**(a+b)*2/((a+1)*(b+1)*(a+b+2))
a,b=np.array(labels).T
L=np.array([a+b+2,b+1,a*0]).T
D=np.array([coef(*j) for j in labels])**2
def kernel():
    # Fourier Toeplitz minors for SU(3), including all determinant shifts.
    out=np.zeros((len(labels),len(labels)))
    for shift in range(-18,19):
        for p in permutations(range(3)):
            sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            k=np.abs(L[:,None,:]-L[None,:,p]+shift).sum(axis=-1)
            out+=sign*r**k
    return out/(1-r*r)**2
F=kernel()
assert np.max(abs(F[:,0]-r**(a+b)))<1e-11 and np.max(abs(F-F.T))<1e-10
assert np.min(np.linalg.eigvalsh(F))>0
M=D[:,None]*F*D[None,:]
def W(s):
    # Project once after both multiplications by retaining an extra fusion layer.
    states=[(a,b) for a in range(s+2) for b in range(s+2-a)]
    X=np.array([[int(x in ((p+1,q),(p-1,q+1),(p,q-1))) for p,q in states] for x in states])
    idx=[states.index(x) for x in labels if sum(x)<=s]
    return [(V[np.ix_(idx,idx)]) for V in [(X+X.T)/6,(X@X.T-np.eye(len(states)))/8]]
times=np.array([0,.25,1,2,4])
last=None
for cutoff in [4,6,8,10,12,16]:
    n=sum(a+b<=cutoff)
    # The direct eigensolve loses positive tail modes. Use the Gram factor instead.
    from scipy.linalg import svd
    if cutoff==16:
        old=np.linalg.eigh(M[:n,:n])[0]
        print('Direct symmetric solve nonpositive',len(old[old<=0]))
    V,s,VT=svd(D[:n,None]*np.linalg.cholesky(F[:n,:n]),lapack_driver='gesvd')
    E,U=s[::-1]**2,V[:,::-1]
    assert np.max(abs((U*E)@U.T-M[:n,:n]))<1e-12
    assert min(E)>0
    gaps=np.log(E[-1]/E)
    print('cut',cutoff,n,'largest %.12f min %.6g'%(E[-1],E[0]))
    rows=[]
    for name,V in zip(('fund','adj'),W(cutoff)):
        v=U.T@(V@U[:,-1])
        weights=v*v
        pole=max(np.where((weights>1e-6)&(gaps>1e-10))[0])
        ret=2*weights@np.sin(np.outer(gaps,times))
        assert ret[0]==0 and max(abs(ret))>.001
        assert abs(abs(V[:,0]).sum()-([1/3,1/8][name=='adj']))<1e-12
        rows.append([v[-1],gaps[pole],weights[pole],2*weights@gaps,*ret])
        print(name,*('%.10f'%x for x in rows[-1]))
    if cutoff==16: assert np.max(abs(np.array(last)-rows))<.001
    last=rows
for name,u in [('vac',1),('fund',r/3),('adj',r*r/8)]:
    for size in [0,1,2,4,8]:
        val=[u**(size*t) for t in (1,2,4)]
        cost=-size*log(u)
        assert all(abs(log(x)+cost*t)<1e-11 for x,t in zip(val,(1,2,4)))
        print(name,size,'work %.9f'%cost,*('%.6g'%x for x in val))

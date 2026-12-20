"""Direct Gibbs drive. No mode expansion in constructing the transition."""
import numpy as np
from math import comb,factorial,prod,sqrt
from itertools import product
def compositions(n,l):
    if l==1:
        yield (n,)
    else:
        for k in range(n+1):
            for row in compositions(n-k,l-1): yield (k,)+row
L=N=4
occ=list(compositions(N,L))
M=len(occ)
K=np.array(occ)
gate=1/(1+K)
base=np.array([1/prod(map(factorial,row)) for row in occ])
base/=base.sum()
blocks=[]
for y in occ:
    X=np.array(list(product(*(range(k+1) for k in y))))
    Z=X+np.roll(y-X,1,axis=1)
    assert np.all(Z.sum(axis=1)==N)
    J=np.eye(M)[[occ.index(tuple(k)) for k in Z]]
    split=np.array([prod(map(comb,k,x))/2**N for k,x in zip(Z,X)])
    way=np.array([prod(map(comb,y,x)) for x in X])
    masks=[np.all(X[:,None,b::2]==X[None,:,b::2],axis=2) for b in (1,0)]
    blocks.append((J,split,way,masks))
def kernel(f,h):
    P=np.zeros((M,M))
    for J,split,way,masks in blocks:
        wt=way*np.exp(-h*(J@f))
        E,O=[(a*wt)/(a@wt)[:,None] for a in masks]
        P+=J.T@(split[:,None]*(E@O@E))@J
    pi=base*np.exp(-h*f)
    pi/=pi.sum()
    joint=pi[:,None]*P
    err=max(abs(joint-joint.T).max(),abs(pi@P-pi).max(),abs(P.sum(axis=1)-1).max())
    assert err<1e-10 and P.min()>=0
    return P,err
P0=np.zeros((M,M))
for i,k in enumerate(occ):
    origin=np.repeat(np.arange(L),k)
    for step in product([-1,0,0,1],repeat=N):
        dest=(origin+step)%L
        assert np.all(np.minimum((dest-origin)%L,(origin-dest)%L)<=1)
        P0[i,occ.index(tuple(np.bincount(dest,minlength=L)))]+=4**(-N)
print('sites walkers occupancies orientations',L,N,M,sum(len(b[0]) for b in blocks))
print('mode h lag  predicted/observed modulus  predicted/observed density  max error')
mx=0
for label,r in [('flat',np.ones(4)),('odd',np.array([1,-1,1,-1])),('wave',np.array([sqrt(2),0,-sqrt(2),0]))]:
    f=gate@r
    f-=base@f
    obs=np.array([f,(K-1)@r]).T
    assert np.max(abs(kernel(f,0)[0]-P0))<1e-13
    for h in [.001,.0005]:
        P,ep=kernel(f,h)
        R,em=kernel(f,-h)
        mx=max(mx,ep,em)
        for t in [1,2,4,8]:
            powt=lambda p: np.linalg.matrix_power(p,t)
            pred=[.04,0]-(base*f)@(obs-powt(P0)@obs)/L
            got=[.04,0]+base@(powt(P)-powt(R))@obs/(2*h*L)
            error=max(abs(got-pred))
            print(label,h,t,*['%.10f'%x for x in [pred[0],got[0],pred[1],got[1]]],'%.3e'%error)
            if h==.0005: assert error<1e-6
print('max balance/stationarity/row discrepancy %.3g'%mx)

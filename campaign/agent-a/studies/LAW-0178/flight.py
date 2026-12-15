"""Two implementations on a 17-cube. Numbered indices used to construct ports and by the independent evaluator."""
import numpy as np
from scipy.sparse import coo_matrix
L=17
n=L**3
r=np.arange(n).reshape([L]*3)
plus=[np.roll(r,-1,d).ravel() for d in range(3)]
E,F,S=[],[],[]
for d in range(3):
    u,v=(d+1)%3,(d+2)%3
    for base,dim,sign in [(r.ravel(),u,1),(plus[u],v,1),(plus[v],u,-1),(r.ravel(),v,-1)]:
        E.extend((base+dim*n).tolist())
        F.extend((r.ravel()+d*n).tolist())
        S.extend([sign]*n)
E,F,S=np.array(E),np.array(F),np.array(S)
def scatter(a,b,sign):
    # The actual port rule sees only incidence and signs. No metric, length or clock.
    def group(z): return np.bincount(b,weights=sign*z,minlength=b.max()+1)
    def apply(z):
        t=z-.5*sign*group(z)[b]
        return .5*np.bincount(a,weights=t)[a]-t
    return apply
evolve=scatter(E,F,S)
inc=coo_matrix((S,(F,E)),shape=(3*n,3*n)).tocsr()
A=lambda z:z[E]/2
obs=lambda z:np.bincount(E,weights=z)/2
# initial unit boundary and the identical translated observation
source=inc.getrow(2*n).toarray().ravel()/2
test=inc.getrow(2*n+r[6,0,0]).toarray().ravel()/2
# independent scalar stencil per component, valid in transverse sector only.
def lap(v):
    z=v.reshape(3,L,L,L)
    return (6*z-sum(np.roll(z,j,d) for j in (-1,1) for d in range(1,4))).ravel()
def div(v):
    z=v.reshape(3,L,L,L)
    return sum(z[i]-np.roll(z[i],1,i) for i in range(3))
def corner(v):
    return (v[0],np.sum(v*v),np.max(np.abs(div(v))))
z=A(source)
current=source
last=source-lap(source)/8
first=None
err=0.
print('return same translated flag-norm compressed-power')
for t in range(25):
    est=obs(z)
    assert np.max(np.abs(div(est)))<1e-11
    err=max(err,max(abs(est-current)))
    signal=test@est
    if abs(signal)>1e-12 and first is None: first=t
    if t<5: assert signal==0
    print(t,*('%.12f'%x for x in (source@est,signal,z@z,est@est)))
    assert abs(z@z-1)<1e-11
    z=evolve(z)
    current,last=2*current-lap(current)/4-last,current
assert err<1e-11 and first==5
print('first',first,'max error <1e-11',err<1e-11)
# graph-only light cone propagation from the 16 input flags
ports=(A(source)!=0)
for t in range(7):
    hit=bool(np.any(ports & (A(test)!=0)))
    print('cone',t,hit)
    assert hit==(t>=5)
    ports=np.bincount(E,weights=np.bincount(F,weights=ports)[F])[E]>0

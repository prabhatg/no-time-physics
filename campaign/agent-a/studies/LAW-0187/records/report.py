"""Real contractions use both reflected paths. No pooling between starts."""
import numpy as np
from pathlib import Path
data=np.loadtxt(Path(__file__).with_name('sea.dat'))
assert data.shape==(390,18)
fmt=lambda x:' '.join('%.7g'%z for z in x)
def summarize(m):
    w=np.exp(-2*(m[:,4]-m[:,4].min()));w/=w.sum()
    # t=0,1,2; q=1,2; same, cross
    return w@m[:,5],1/(w@w),(w@m[:,6:]).reshape(3,2,2)

def entropy(x):return -sum(a*np.log(a) for a in x if a>0)
def readout(P,X,d):
    a,b=np.exp(-np.array([4.,4.+d])/16)
    S=(a+b)*P/2
    D=np.sqrt(a*b)*np.exp(-d/4)*abs(X)
    if D>S+1.e-11 or S>P+1.e-11:raise ValueError('unphysical')
    # j recorded on every launch. Reject and propagation loss distinguished.
    groups=[1-P,P-S,(S+D)/2,(S-D)/2]
    assert abs(sum(groups)-1)<1e-10
    return S,1-S,D/S,D,entropy(groups)+np.log(2)

def main(c):
    (g,x),(p,y),(r,z)=c
    return np.array([g,x/g,p,y/p,r,z/r,np.log(g/p),np.log(p/r)])
def jk(obs):
    return np.std(obs,axis=0)*np.sqrt(len(obs)-1)
viol=np.zeros(6,int)
for L,T,start in np.unique(data[:,:3],axis=0).astype(int):
    m=data[(data[:,:3]==[L,T,start]).all(axis=1)]
    w,ess,C=summarize(m)
    if start>=0:
        jack=[summarize(m[np.arange(len(m))//4!=k]) for k in range(8)]
        errW=jk([t[0] for t in jack])
    else:
        assert np.max(abs(C[:,:,0]-C[:,:,1]))<1e-11
        errW=0
    print('case L N start plaquette err ESS',L,T,start,fmt([w,errW,ess]))
    for j in range(2):
        c=C[:,j]
        measured=main(c)
        err=jk([main(z[2][:,j]) for z in jack]) if start>=0 else np.zeros_like(measured)
        print('q P0 V0 P1 V1 P2 V2 log01 log12',j+1,fmt(measured))
        print('block4-jackknife',fmt(err))
        (g,x),(p,y),(r,z)=c
        # Signal positivity at all lags. Convexity also for even/odd superpositions.
        mat=np.column_stack([c[:,0],c[:,0]+c[:,1],c[:,0]-c[:,1]])
        def fails(v):return int(np.min(v)<-1e-12)
        fail=np.array([fails(row) for row in mat]+[
           fails(mat[0]-mat[1]),fails(mat[1]-mat[2]),fails(mat[0]*mat[2]-mat[1]**2)])
        print('fail P0 P1 P2 order01 order12 logconvex',*fail)
        viol+=fail
        assert g<=1 and g>=p>=r>=0
        if fail[0] or fail[1]:continue
        print('raw modular0 modular1',fmt([np.inf if abs(v)>=1 else 2*np.arctanh(abs(v)) for v in (x/g,y/p)]))
        print('bounds successWorkLow high perSuccessLow totalHigh',fmt([p-r,g*(1+1/(T-1))/np.e,1-r/p,1+1/(T-1)-1/T]))
        for d in (0,8):
            print('d survival loss conditional incident nats',d,fmt(readout(p,y,d)))
print('failed-rows P0 P1 P2 order01 order12 logconvex',*viol)

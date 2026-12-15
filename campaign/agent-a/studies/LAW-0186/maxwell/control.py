import ctypes,sys
import numpy as np
from math import comb,pi
from common import sample,diamonds
c=pi/24; T=2; C=1/20
a=[-28,96,-108,40]
R=.55; l=12; norm=np.sqrt(c*T**4*(4*l*l-1)/(pi*pi*l*R*R))
def fields(P,i,j):
    u=P[i].copy();u[:,0]-=1
    v=P[j]-P[i]; dot=lambda x,y:(x*y).sum(1)
    m=-dot(u,v)/dot(v,v); q=1-dot(u+v*m[:,None],u+v*m[:,None])/R**2
    r=np.sqrt(np.maximum(0,q)*R**2/dot(v,v))
    b=np.minimum(m+r,1);g=np.maximum(0,m-r)
    L=(b-g)/2; mid=(b+g)/2
    f=np.zeros(len(i))
    x,w=np.polynomial.legendre.leggauss(l+1)
    d=dot(v,v)
    for xp,wp in zip(x,w):
        f+=wp*np.maximum(0,q-d/R**2*(mid+L*xp-m)**2)**l
    compact=norm*f*np.maximum(L,0)*v[:,2]
    return np.column_stack([(u[:,0]+v[:,0]/2)*v[:,1],(u[:,1]+v[:,1]/2)*v[:,2],
        np.sqrt(15)/2*(u[:,0]**2+u[:,0]*v[:,0]+v[:,0]**2/3)*v[:,1],compact])
def weights(p,n):
    n=np.asarray(n)
    out=np.zeros(len(n))
    for k in range(2,6):
        b=n>=k
        w=np.ones(b.sum())
        for j in range(k-2):
            w*=p*(n[b]-2-j)/(j+1)
        out[b]+=w*(1-p)**(n[b]-k)*a[k-2]/comb(k,2)
    return p**4*2*c/C*out
def calc(P,O):
    def paths(i,j,V):
        Y=np.zeros((len(O),len(O),5))
        A=[np.ascontiguousarray(u,dtype=np.int32) for u in [i,j]]
        V=np.ascontiguousarray(V,dtype=float)
        func(len(O),len(i),*(ctypes.c_void_p(x.ctypes.data) for x in [*A,V,Y]))
        return Y
    i,j=np.nonzero(O); V=fields(P,i,j)
    Y=paths(i,j,V)
    covers=Y[i,j,0]==0
    s,t=np.where(Y[:,:,0]>=2)
    n=Y[s,t,0].astype(int)
    long=(P[t,0]-P[s,0])>.5
    g=Y[s,t,1:].copy()
    del Y
    Z=paths(i[covers],j[covers],V[covers])
    z=Z[s,t,1:]
    assert (Z[s,t,0]<=n).all()
    if len(O)<155:
        _,L,r=diamonds(O)
        v=V[covers]
        sq=(v[L[:,0]]+v[L[:,1]]-v[L[:,2]]-v[L[:,3]])**2
        assert np.allclose(sq.sum(0),z.sum(0),atol=1e-10)
        assert np.allclose(weights(.3,r)@sq,weights(.3,n)@z,atol=1e-10)
        rng=np.random.default_rng(len(i));b=rng.normal(size=len(P))
        assert np.allclose(g,paths(i,j,V+(b[i]-b[j])[:,None])[s,t,1:],rtol=1e-8,atol=1e-9)
    return n,g,z,long
if __name__=='__main__':
    func=ctypes.CDLL(sys.argv[1]).routes
    func.restype=None
    for kind,counts,reps in [('poisson',[128,512,2048],24),('fixed',[81,256,625],12)]:
        for N in counts:
            for rep in range(reps):
                P,O=sample(4,N,rep,kind)
                n,g,z,long=calc(P,O)
                for alpha in [.4,.75,1.]:
                    w=weights(N**(alpha-1),n)/(c*T**4)
                    for key,U in [('all',g),('cover',z)]:
                        m=abs(w)*U[:,0]
                        print(kind,N,rep,len(P),O.sum(),key,alpha,*('%.11g'%x for x in [*(w@U),m.sum(),m@long]),flush=True)

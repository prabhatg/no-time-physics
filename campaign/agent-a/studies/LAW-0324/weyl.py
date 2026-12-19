from order import *
from math import pi
from scipy.special import xlogy
def profile(u,v,a,k,sg):
    return 1+a*np.sin(pi*u)**2*np.sin(pi*v)**2*np.cos(2*pi*k*(u+sg*v))
def draw(rng,n,a,k):
    u=rng.random(n);v=rng.random(n)
    bad=rng.random(n)*(1+a)>profile(u,v,a,k,1)
    while bad.any():
        v[bad]=rng.random(bad.sum())
        z=rng.random(bad.sum())*(1+a)>profile(u[bad],v[bad],a,k,1)
        bad[bad]=z
    return u,v
def entropy(W,I,coef=1):
    z,Q=np.linalg.eigh(W-W.conj())
    ix=abs(z)>=coef*np.sqrt(sum(I))/(4*pi)
    if not ix.any():return 0.
    q=Q[:,ix]
    e=np.linalg.eigvals((q.conj().T@W@q)/z[ix,None])
    assert max(abs(e.imag))<1e-6
    return xlogy(e.real,abs(e.real)).sum()
def obs(u,v):
    n=len(u);idx=np.argsort(u);u=u[idx];v=v[idx]
    C=np.triu(v[:,None]<v,1).astype(float)
    D=.5*(C-C.T)
    E,U=np.linalg.eigh(D.T@D)
    E=np.sqrt(E.clip(0))
    I=(abs(u-.5)<.25)&(abs(v-.5)<.25)
    ix=E>=np.sqrt(n)/(4*np.pi)
    A=U[:,ix];P=A[I]
    Wreg=((P*E[ix]+1j*D[I]@A)@P.T)/2
    S=entropy(Wreg,I)
    i,j=np.where(np.triu((v[:,None]>v)&I[:,None]&I[None,:],1))
    r=np.sqrt(2*(u[j]-u[i])*(v[i]-v[j]))
    def value(a):
        z=(r>a)&(r<a+.05)
        # Re W = |iΔ|/2
        return W[i[z],j[z]].mean(),-np.log(r[z]).mean()/(2*pi)
    W=((U*E)@U.T)/2
    d=np.array(value(.05))-value(.20)
    return [S,*d,np.log1p(E**2).sum()/(2*n),np.linalg.slogdet(np.eye(n)+.25*C@C.T)[1]/n]
if __name__=='__main__':
    for n,k in zip([200,400,800,1600],[20,16,12,8]):
        rng=np.random.default_rng(324800+n);A=[]
        for j in range(k):
            x,y=draw(rng,n,0,3);u,v=draw(rng,n,.9,3)
            A.append([*obs(x,y),*obs(u,v),*obs(u,1-v)])
        A=np.array(A)
        print(n,k,fmt(*A.mean(0)),flush=True)
        assert np.allclose(A,np.loadtxt('weyl%d.dat'%n),rtol=1e-7,atol=2e-8)

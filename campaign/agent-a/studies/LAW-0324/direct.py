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
def entropy(E,U,I,coef=1):
    ix=E>=coef*np.sqrt(len(E))/(4*pi)
    W=(U[I][:,ix]*E[ix])@U[I][:,ix].conj().T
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
    E,U=np.linalg.eigh(.5j*(C-C.T))
    I=(abs(u-.5)<.25)&(abs(v-.5)<.25)
    S=entropy(E,U,I)
    i,j=np.where(np.triu((v[:,None]>v)&I[:,None]&I[None,:],1))
    r=np.sqrt(2*(u[j]-u[i])*(v[i]-v[j]))
    def value(a):
        z=(r>a)&(r<a+.05)
        # Re W = |iΔ|/2
        return W[i[z],j[z]].mean(),-np.log(r[z]).mean()/(2*pi)
    W=((U[:,n//2:].real*E[n//2:])@U[:,n//2:].real.T+(U[:,n//2:].imag*E[n//2:])@U[:,n//2:].imag.T)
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
        save('weyl%d.dat'%n,A)

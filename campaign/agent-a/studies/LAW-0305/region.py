"""Raw local algebra and separate count-ranked projection. No global cut."""
import labs as l
import sj
import numpy as np
from math import pi,sqrt,log
from scipy.linalg import eigh
from scipy.integrate import quad
def put(*x):print(*['%.10g'%s if isinstance(s,(float,np.floating)) else s for s in x],flush=True)
def blocks(V,J,tol):
    a,U=eigh(1j*J)
    h=(a>tol).sum()
    K=U[:,h:len(a)-h]
    # Real orthogonal null-space basis via projector
    if K.shape[1]:
        _,P=eigh((K@K.conj().T).real);K=P[:,-K.shape[1]:]
    else:K=K.real
    X=np.sqrt(2)*np.column_stack((U[:,:h].real,U[:,:h].imag))
    O=np.column_stack([X,K])
    assert np.max(abs(O.T@O-np.eye(len(a))))<1e-6
    Z=K.T@V@K;w,B=eigh(Z);B=B[:,w>tol]
    R=X.T@V@K@B
    T=X.T@V@X-(R/w[w>tol])@R.T
    S=l.entropy(T,X.T@J@X) if h else 0
    return len(w),len(w[w>tol]),.5*np.log(w[w>tol]).sum(),S
def pair(V,J,h,tol):
    a,b,c=[blocks(V[s,s],J[s,s],tol) for s in [slice(None,h),slice(h,None),slice(None)]]
    if a[1]+b[1]!=c[1]:return [a[0]+b[0],c[1],-1,-1]
    return [a[0]+b[0],c[1],a[2]+b[2]-c[2],sum(a[2:])+sum(b[2:])-sum(c[2:])]
def wave(x):
    e=sj.order(x)
    L=l.response(3*(e==1)-4*(e==2))
    return L-L.T,l.state(L,'sj')
def raw():
    for M in [256,768]:
        vals=[]
        for i in range(24):
            g=np.random.default_rng(305000+M+i)
            x=sj.sprinkle(g,g.poisson(M))
            J,V=wave(x)
            A,B=[np.where(abs(x[:,0])+np.linalg.norm(x[:,1:]-[s,0,0],axis=1)<.42)[0] for s in [-.47,.47]]
            I=np.ix_(np.r_[A,B],np.r_[A,B])
            assert abs(J[np.ix_(A,B)]).max()==0
            v,w=[pair(V[I],J[I],len(A),tol) for tol in (1e-9,1e-7)]
            put('pair',M,i,len(A),len(B),*v,*w)
            vals.append(v)
        y=np.array(vals)
        put('raw_summary',M,'singular',sum(y[:,0]>0),'missing',sum(y[:,-1]<0),'medians',*np.median(y,0))
    for D in [12,24]:
        R=3
        def density(s):return 3*s*s/R**3*(1-3*s/(4*R)+s**3/(16*R**3))
        a=quad(lambda s:density(s)/s**2,0,2*R)[0]
        b=quad(lambda s:density(s)*log((D+s)/(D-s))/(2*D*s),0,2*R)[0]
        put('balls',D,a,b,-.5*log(1-(b/a)**2))
def count(n):
    return round(2/(9*pi)*(sqrt(1.510214644222)*(3*n/(2*pi))**.25)**3)
def local():
    put('rank4',count(4))
    out=[]
    for M,i,x,_ in sj.jobs():
        J,V=wave(x)
        radius=abs(x[:,0])+np.linalg.norm(x[:,1:],axis=1)
        for a in [.55,.7,.85]:
            idx=np.where(radius<a)[0]; I=np.ix_(idx,idx);n=len(idx)
            P=count(n)
            if not P:put('missing',M,i,a,n);continue
            u=x[idx]
            mask=np.sum((u[:,None,1:]-u[None,:,1:])**2,axis=2)>(u[:,0,None]-u[:,0])**2
            w,B=eigh(1j*J[I])
            assert w[-P]>1e-8
            cut=B[:,-P:]
            H=2*((cut*w[-P:])@cut.conj().T).imag
            leak=np.linalg.norm(H[mask])/np.linalg.norm(H)
            maxentry=abs(H[mask]).max() if mask.any() else 0
            S=sj.entropy(J[I],V[I]+.5j*J[I],P)
            area=4*pi*(a*(3*M/(2*pi))**.25)**2
            measured=4*pi*(3*n/(2*pi))**.5
            z=[M,i,a,n,P,leak,maxentry,S,S/area,S/measured]
            out.append(z);put('local',*z)
    Y=np.array(out)
    for M in [128,512,2048]:
        for a in [.55,.7,.85]:
            z=Y[(Y[:,0]==M)&(Y[:,2]==a)]
            if not len(z):continue
            eta=z[:,8].mean()
            put('weyl',M,a,len(z),sum(z[:,6]>1e-8),z[:,5].mean(),eta,z[:,8].std()/sqrt(len(z)),1/(4*eta),z[:,9].mean())
if __name__=='__main__':raw();local()

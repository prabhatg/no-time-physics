"""SJ null packets. Implicit antisymmetric D, no dense full diagonalization."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.linalg import eigh_tridiagonal


pi=np.pi
def trial(n,rng,L):
    u=np.sort(rng.random(n));v=rng.random(n)
    ix=v.argsort();back=ix.argsort()
    def D(x):
        def signed(x):return x.sum(0)-2*x.cumsum(0)+x
        return (signed(x)+signed(x[ix])[back])*.25
    def H(x):return -D(D(x))
    count=int(np.sqrt(n)*5.5)//2*2
    gate=np.sqrt(n)/(4*pi)
    e,Q=eigsh(LinearOperator((n,n),matvec=H,dtype=float),k=count,which='LA',tol=1e-12,v0=rng.normal(size=n))
    assert e[0]<gate**2
    Q=Q[:,e>gate**2];s=np.sqrt(e[e>gate**2])
    # D maps the retained subspace to itself, including both real partners.
    V=D(Q)
    assert np.linalg.norm(V-Q@(Q.T@V))<1e-6
    # Weighted finite difference with exact annihilation of constant and v.
    def probe(a,b,h=.065/(2*L)):
        i=np.flatnonzero((abs(u-a)<h)&(abs(v-b)<h))
        wt=np.exp(-2*((u[i]-a)**2+(v[i]-b)**2)/h**2)
        P=np.c_[u[i]-a,v[i]-b,np.ones(len(i))]
        C=np.linalg.pinv(P*wt[:,None])[0]*wt
        assert abs(C@P-[1,0,0]).max()<1e-9
        out=np.zeros(n);out[i]=C
        return out
    # Deflate high modes, then use Gauss-Lanczos on each residual quadratic form.
    def quad(x):
        w=Q.T@x
        lead=(s@w**2)/2
        r=x-Q@w
        norm=np.linalg.norm(r);q=r/norm
        old=0;A=[];B=[]
        def power(y):return y-Q@(Q.T@y)
        def val():
            l,F=eigh_tridiagonal(A,B)
            return lead+norm**2*(F[0]**2@np.sqrt(l.clip(0)))/2
        for j in range(80):
            y=power(H(q))-old
            a=y@q
            y-=a*q
            A.append(a)
            if j==39:coarse=val()
            if j==79:break
            b=np.linalg.norm(y)
            old=b*q;q=y/b;B.append(b)
        return np.array([val(),lead,coarse])
    def packet(d,vert):
        d=d/(2*L);vert=vert/(2*L)
        a=probe(.5-d/2,.5+vert);b=probe(.5+d/2,.5-vert)
        i=a!=0;j=b!=0
        assert abs(a@D(b))<1e-9
        du=abs(u[i,None]-u[j]);dv=abs(v[i,None]-v[j])
        def contract(f):return -a[i]@f@b[j]/(4*pi)
        ref=contract(np.log(du*dv))
        W=(quad(a+b)-quad(a-b))/4
        return W/ref
    return np.array([packet(d,.10) for d in [.16,.22,.28]])

from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import roots_legendre
from flint import arb,arb_mat,ctx
ctx.prec=150
def continuum(L=.5):
    # Half-side L=.5. Normalized continuum population of the same plane-fit stencil.
    h=.065
    def w(x):return np.exp(-2*(x/h)**2)
    norm=2*quad(lambda x:w(x)*x*x,0,h)[0]
    t,U=roots_legendre(80);q=h*t
    y=h*U*q*w(q)/norm
    d=np.array([.16,.22,.28,.16*(1+40*.08**2)])
    ref=np.array([-y@np.log(r+q[:,None]-q)@y/(4*pi) for r in d])
    total=np.zeros(4)
    for i in range(1,16385):
        a=(i-.5)*pi
        b=brentq(lambda x:np.cos(x)-np.sin(x)/(2*x),a-1.,a)
        for x,weight in [(i*pi,1.),(b,1-2*np.cos(b)**2)]:
            Fourier=2*quad(lambda t:w(t)*t,0,h,weight='sin',wvar=x/L,epsabs=1e-14)[0]/norm
            total+=np.cos(x*d/L)*Fourier**2/(8*x*weight)
        if i in (2048,4096,8192,16384):
            X=total/ref
            mul=((1+3*.256)/(1+.256))**2
            if i==8192:last=(X[:3]**2).mean()
            print('diamond modes ratios stress anomaly',i,*X,(X[:3]**2).mean(),(mul*X[-1]-X[0])/(mul-1))
    return (X[:3]**2).mean(),abs(last-(X[:3]**2).mean())
def cross(Y):
    n=len(Y)
    return ((Y.sum(0)**2-(Y**2).sum(0))/(n*(n-1))).mean(0)
def main():
    rng=np.random.default_rng(33101)
    c,e=continuum(8)
    print('L8 and doubling',c,e,'pass',abs(c-.999653)<.000002 and e<.0000005,flush=True)
    vals=[];sig=[]
    for j,L in enumerate([.5,np.sqrt(.5)]):
        t,e=continuum(L)
        for k in [1,2]:
            n=1200*2**j*k
            Y=np.array([trial(n,rng,L) for i in range(12)])
            np.savetxt('order%d%d.dat'%(j,k),Y.reshape(12,-1),fmt='%.15g')
            a=cross(Y)
            sd=np.std([cross(np.delete(Y,i,0)) for i in range(len(Y))],axis=0)*np.sqrt(len(Y)-1)
            print('width n continuum full cut coarse SE residual',L,n,t,*a,sd[0],a[0]-t,flush=True)
            vals.append(a[0]-t);sig.append(sd[0])
    for label,w in [('density',[-1,1,-1,1]),('boundary',[-1,-1,1,1]),('interaction',[2,-2,-2,2])]:
        w=np.array(w)*.5
        print(label,w@vals,np.linalg.norm(w*sig))
if __name__=='__main__':main()

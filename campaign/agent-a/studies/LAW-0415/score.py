"""Four certified starting branches. Reroot with charged draws, no EDM optimization."""
from transfer import *
from scipy.linalg import polar
from scipy.special import ndtr
from scipy.optimize import brentq

from math import hypot
sg=hypot(1.1,.2)
sources=[(.00148,hypot(.00014,.00031)),(.0050,hypot(.0004,.0008))]
def lr(th,y,w):
    a=th*1e13/sg
    b=np.hypot(1,a*w)
    return np.exp(-.5*(a*y/b)**2)/b
def power(th,y,w):
    a=th*1e13/sg
    b=np.hypot(1,a*w)
    return ndtr((-1.959963985-a*y)/b)+ndtr((-1.959963985+a*y)/b)
seeds=np.array([[-.00113045,-.03943533],[1.8740103,1.3529512],[2.4645779,.71205826],[3.1411203,-3.1049038]])
def solve(X):
    U,D=spectra(X);v=lift(X)
    K=v[:,:,None]*v[:,None,:]
    for i in range(3):
        for j in range(3):
            if i!=j:K[:,i,j]-=np.conj(v[:,3-i-j])
    ratio=D[:,None,:]/U[:,:,None]
    d2=D[:,None,:]**2-U[:,:,None]**2
    H=np.stack([(K*ratio**p*d2**n).sum(1) for n in (0,1) for p in (1,-1)],1)
    if len(X)==1:
        h=seeds[None,:,:].copy()
        weights=np.ones((1,4))/4
    else:
        # Re-enumerate instead of tracking branches through a fold.
        def row(F):
            a,b,c=F.T;o=a*0
            return [np.array(l).T for l in [(o,b,-c.conj()),(-a.conj(),o,a),(c,-b.conj(),o)]]
        def mul(l,r):
            out=np.zeros((len(l),l.shape[1]+r.shape[1]-1),complex)
            for i in range(l.shape[1]):out[:,i:i+r.shape[1]]+=l[:,i,None]*r
            return out
        p,q,r=row(H[:,0]);P,Q,R=row(H[:,1])
        e=mul(p,R)-mul(r,P);f=mul(p,Q)-mul(q,P)
        g=mul(e,e)-mul(f,mul(q,R)-mul(r,Q))
        x=np.array([np.roots(l[7:0:-1]) for l in g])
        def poly(l):return sum(l[:,i,None]*x**i for i in range(5))
        y=-poly(e)/poly(f)
        ok=abs(abs(x)-1)<1e-6
        assert np.max(abs(abs(y[ok])-1))<1e-5
        assert np.min(abs(abs(x[~ok])-1))>.00001
        counts=ok.sum(1)
        print('draws with 2,4,6 roots',*(sum(counts==n) for n in (2,4,6)))
        assert np.all(np.isin(counts,[2,4,6]))
        h=np.angle(np.stack([x,y],axis=-1))
        h[~ok]=seeds[0]
        weights=ok/counts[:,None]

    for _ in range(10):
        z=np.exp(1j*np.concatenate((h,-h.sum(-1,keepdims=True)),axis=-1))
        T=H[:,None,:,:]*z[:,:,None,:]
        J=T[:,:,:2,:2].real-T[:,:,:2,2:].real
        F=T.sum(3)
        h-=np.linalg.solve(J,F[:,:,:2].imag[...,None])[...,0]
    assert np.max(abs(F[:,:,:2].imag))<1e-9
    for i in range(h.shape[1]):
        for j in range(i):assert np.all((np.linalg.norm(z[:,i]-z[:,j],axis=1)>1e-5)|(weights[:,i]*weights[:,j]==0))
    a,b=F[:,:,:2].real.transpose(2,0,1)
    u,v=F[:,:,2:].imag.transpose(2,0,1)
    r=(D/U).prod(1)[:,None]
    return (a,b,r,u,-v),z,np.linalg.det(J),weights
def angle(co,x):
    a,b,r,u,v=co
    f=1+x*(a+r*x*(b+x));g=1+x*(b+x*(a+x)/r)
    return -4*x*((u-r*x*v)/f-(v-x*u/r)/g)/(16*np.pi**2)
co,Z,J,_=solve(mu[None,:])
A,D=map(np.diag,spectra(mu));V=build(mu)[-1]
W=polar(np.linalg.solve(A,V@D),side='left')[0]
def delta(B,x):
    return np.max(abs(observable(A+x*B,B+x*A)-mu[:10])/sd[:10])
def fmt(a):return ' '.join('%.7g'%q for q in np.ravel(a))
print('phase Jacobian',fmt(J))
print('P=I phase',fmt(theta(coefficients(mu),1e-6)))
print('current ub,td squared, X eigenvalues (Re then abs Im), maximum charged pull on grids h=1e-6 and 1e-4')
for R in [V.conj().T@np.diag(z.conj()) for z in Z[0]]+[W,V]:
    B=V@D@R.conj().T
    assert abs(np.linalg.det(B).imag)<1e-22 and abs(np.trace(np.linalg.solve(A,B)).imag)<1e-9
    eig=np.sort_complex(np.linalg.eigvals(np.linalg.solve(A,B)))
    print(fmt(abs(R[[0,2],[2,0]])**2),fmt(eig.real),fmt(np.where(abs(eig.imag)<1e-8,0,abs(eig.imag))),
          fmt([max(delta(B,x) for x in np.linspace(-h,h,201)) for h in (1e-6,1e-4)]))
print('shifts',fmt(angle(co,1e-6)))
rng=np.random.default_rng(415)
noise=rng.normal(size=(2100,10));noise=noise[abs(noise).max(1)<=5][:2048]
draw=mu[:10]+noise*sd[:10]
stress,z,j,weights=solve(draw)
print('min abs det',fmt(abs(j).min()))
print('charged quantiles')
q=angle(stress,1e-6).ravel();ix=q.argsort();print(fmt(np.interp([.025,.5,.975],weights.ravel()[ix].cumsum()/len(draw),q[ix])))
def quadavg(c,h,y,w,n):
    k,p=np.polynomial.legendre.leggauss(n)
    # both halves, x = h t^3
    e=0
    for t,g in zip((k+1)/2,p/2):
        x=t**3*h
        e+=1.5*t*t*g*np.mean(((weights*6) if c is stress else 1)*(lr(angle(c,x),y,w)+lr(angle(c,-x),y,w)))
    return e
for y,w in sources:
    a=angle(co,1e-6)
    print('slope and sd',fmt([y,w]))
    print('point likelihood/zero',fmt(lr(a,y,w)),'BF zero/mix %.7g'%(1/lr(a,y,w).mean()))
    print('point powers',fmt(power(a,y,w)))
    x90=brentq(lambda x:power(1e-10*x,y,w)-.9,0,50)*1e-10
    print('theta90 current and 1e-27',fmt([x90,x90*.1/sg]))
    for h in (1e-8,1e-6,1e-4):
        val=quadavg(co,h,y,w,180)
        assert abs(val/quadavg(co,h,y,w,256)-1)<1e-5
        q=brentq(lambda t:t**3*quadavg(co,h*t**3,y,w,140)/val-.90,0,1)
        print('width BF zero/free q90',fmt([h,1/val,h*q**3]))
    print('stress BF',fmt([1/quadavg(stress,1e-6,y,w,n) for n in (80,128)]))

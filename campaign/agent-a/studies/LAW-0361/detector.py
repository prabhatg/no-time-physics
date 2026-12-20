"""Direct propagation, explicitly censored ports, no trial-by-trial access to counts."""
import numpy as np
from scipy.stats import poisson
from scipy.linalg import svd
from math import asin, cos, sqrt, exp, ceil
from pathlib import Path
rng=np.random.default_rng(36104)
phi=asin(3/64); z=np.exp(1j*phi); R=np.exp(64*(cos(phi)-1))
u=np.array([1.,-9,16,-8])/sqrt(402)
def F(t):return np.exp(-t)*(1-9*t+8*t*t-4*t**3/3)
def collision(e):
    T=(1-e)*np.eye(4)+e*np.eye(4,k=-1)
    l,h,r=svd(T)
    d=np.sqrt(1-h*h)
    A=np.block([[T,(l*d)@l.T],[(r.T*d)@r,-T.T]])
    assert np.max(abs(A.T@A-np.eye(8)))<1e-12
    w=np.eye(4)[0]; a=[]; loss=0.
    for j in range(301):
        assert abs(w@w+loss-1)<1e-10
        a.append(u@w)
        v=A@np.r_[w,np.zeros(4)]
        w=v[:4];loss+=v[4:]@v[4:]
    return np.array(a)
def response(t,q,k):
    direct=F(t*q)/sqrt(402)
    relay=F(t*q/2)**2/402
    return direct if k==0 else (direct+k*relay)/2
def score(t,k,s,amp):
    # exact expectation given the two successive numbers of field marks
    n=np.arange(151)
    pair=n[:,None]+n
    w=poisson.pmf(n,32)
    weights=np.outer(w,w); weights/=weights.sum()
    q=1+s*(z-1)
    x=(np.exp(-3j+64*(1-s)*(z-1))*q**pair).imag
    A=amp[pair]
    if k: A=(A+k*np.outer(amp[n],amp[n]))/2
    y=np.stack([((1+A)/2)**2,((1-A)/2)**2,(1-A*A)/2])
    assert np.min(y)>=0 and np.max(abs(y.sum(axis=0)-1))<1e-12
    p=np.einsum('ij,xij,yij->xy',weights,np.stack([(1+x)/2,(1-x)/2]),y)
    Y=np.tile([1.,-1,0],(2,1)); X=np.array([[1.],[-1.]])
    xy=(p*X*Y).sum(); m=(p*Y).sum()
    assert abs(p.sum()-1)<1e-11 and abs((p*X).sum())<1e-11
    ratio=xy/(R*m)
    assert abs(m-response(t,1,k))<1e-11
    assert abs(ratio-(response(t,q,k)/response(t,1,k)).imag)<1e-10
    if k==0:assert abs(ratio-{.25:[0,.034070,.068172],1:[0,-.076200,-.152597]}[t][int(2*s)])<1e-5
    var=(p*Y**2).sum()-xy**2
    # Gaussian five-sigma planning cost, no nuisance profiling
    cost=ceil(25*var/xy**2) if s else 0
    print(t,k,s,*(f'{v:.9f}' for v in (m,xy if s else 0,ratio if s else 0,p[:,2].sum())),cost)
    for N in [10**6,10**8,10**9]:
        a=rng.multinomial(N,p.ravel()).reshape(2,3)
        v=(a*X*Y).sum()/N
        residual=(v-xy)*sqrt(N/var)
        records.append(' '.join(map(str,[t,k,s,N,*a.ravel(),f'{v:.10g}',f'{residual:.7f}'])))
        errors.append(abs(residual))
    return ratio
if __name__=='__main__':
    records=['xi arm s starts ++ +- +0 -+ -- -0 XY z_error'];errors=[]
    print('xi arm s EY EXY Im_ratio silent five_sigma_starts')
    delta=[]
    for t in (.25,1):
        a=collision(t/64)
        for s in (0,.5,1):
            vals=[score(t,k,s,a) for k in (0,1,-1)]
            if s==1:
                assert min(np.sign(vals)*np.sign(vals[0]))==1
                delta.extend(abs(x-vals[0]) for x in vals[1:])
        b=F(t*z)/sqrt(402);g=F(t*z/2)**2/402
        print('relay/direct weight at null EY, null EXY',round(float(-F(t)*sqrt(402)/F(t/2)**2),6),round(float(-b.imag/g.imag),6))
    print('max relay change, max standardized residual',round(max(delta),8),round(max(errors),7))
    assert max(errors)<5 and max(delta)>.001
    Path('trials.dat').write_text(chr(10).join(records)+chr(10))

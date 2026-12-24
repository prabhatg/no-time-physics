"""Common-gap challenge from #982. Uniform mean anomaly, Newtonian trajectories."""
import numpy as np
from scipy.optimize import minimize_scalar,brentq
from scipy.stats import norm
def out(*a):print(*(f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in a))
Pb=np.array([.1022515592973,.322997448918])*86400
ecc=[.087777023,.617133]
err=np.array([.000063,.0016])
def power(delta):
    z=norm.ppf(.975)
    return norm.sf(z-delta)+norm.cdf(-z-delta)
for sd in [*err,.01]:
    out('sigma, 90pct separation, power tie, direct scalar',sd,sd*(norm.ppf(.975)+norm.ppf(.9)),power(0),power(.83385525/sd))
def spectrum(e,N,M):
    m=np.arange(N)*2*np.pi/N
    E=m.copy()
    for _ in range(14):E-=(E-e*np.sin(E)-m)/(1-e*np.cos(E))
    r=np.array([np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),E*0]).T
    I=np.einsum('ni,nj->nij',r,r)
    n=np.arange(1,M+1)
    Q=np.fft.rfft(I,axis=0)[1:M+1]/N
    T=np.trace(Q,axis1=1,axis2=2)
    s=np.sum(abs(Q-T[:,None,None]*np.eye(3)/3)**2,axis=(1,2))*n**6
    w=(s/6+5*abs(T)**2*n**6/36)/s.sum()
    assert abs(w.sum()-1/6-5*e*e*(1+e**2/4)/(576*(1+73*e**2/24+37*e**4/96)))<1e-10
    return w,s/s.sum()
def pieces(x):
    return .5*(1-x)**2*(1+1/x)**2.5,.5*(1+x)**2*np.maximum(1-1/x,0)**2.5
data=np.array([.999963,.9983])
for N,M in [(2048,120),(4096,170)]:
    w,s=np.array([spectrum(e,N,M) for e in ecc]).transpose(1,0,2)
    om=2*np.pi*np.arange(1,M+1)/Pb[:,None]
    ms=(s*om**2).sum(axis=1)
    out('samples, harmonics, raw squared frequencies, B1913/J0737',N,M,*ms,ms[1]/ms[0])
    u=om/om[0,0]
    def ratio(x):return np.sum(w*sum(pieces(u*x)),axis=1)
    for i in range(2):
        f=lambda t:ratio(t)[i]-1
        opt=minimize_scalar(f,bounds=(.01,12),method='bounded')
        roots=[brentq(f,.01,opt.x),brentq(f,opt.x,12)] if opt.fun<0 else []
        out('object, min R, x at min, x at equality',i,1+opt.fun,opt.x,*roots)
    # Rigorous functional monotonicity, floating-point interval endpoints.
    grid=np.geomspace(.01,12,8193)
    lower=[]
    for block in np.array_split(np.arange(len(grid)-1),32):
        a=u*grid[block,None,None]
        b=u*grid[block+1,None,None]
        pa,qa=pieces(a)
        pb,qb=pieces(b)
        low=np.where((a<=1)&(b>=1),0,np.minimum(pa,pb))+qa
        high=np.maximum(pa,pb)+qb
        lo,hi=[(t*w).sum(axis=-1) for t in [low,high]]
        lower.append(np.maximum.reduce([lo-data,data-hi,lo*0]))
    dist=np.concatenate(lower)
    # n=2 alone excludes the two outside intervals
    assert w[0,1]*pieces(.02)[0]>10 and w[0,1]*pieces(24)[1]>10
    for sd in (err,np.full(2,.01)):
        base=np.sum(((data-1)/sd)**2)
        cmin=np.min(((dist/sd)**2).sum(axis=1))
        assert cmin>base
        def fit(x):return np.sum(((ratio(x)-data)/sd)**2)
        opt=min([minimize_scalar(fit,bounds=(grid[i],grid[i+1]),method='bounded') for i in np.argsort(((dist/sd)**2).sum(axis=1))[:12]],key=lambda t:t.fun)
        out('sigma1, chi2 GR, interval min bound, log BF upper, scan x and R',sd[0],base,cmin,(base-cmin)/2,opt.x,*ratio(opt.x))
        A=np.sum(ms*data/sd**2)/np.sum((ms/sd)**2)
        out('raw tau_s, fitted R, max log BF',np.sqrt(A),*(A*ms),(base-np.sum(((A*ms-data)/sd)**2))/2)
        out('direct scalar log BF bound',(base-np.sum(((1.83385524-data)/sd)**2))/2)
# angular recoil forecast in a fixed Newtonian orbit
e=ecc[0]
adot=2/3*(-1.247920e-12)/Pb[0]
jdot=adot*.5*(1-e**2)*(1+7*e**2/8)/(1+73*e**2/24+37*e**4/96)
def edot(f):return (1-e**2)/e*(adot/2-f*jdot)
p,q=edot(1),edot(2/3)
out('edot 90pct separation, power',3.242*6e-16,power(abs(p-q)/6e-16))
out('edot full rotation, orbital only, conditional log BF orbital/full',p,q,((3e-16-p)**2-(3e-16-q)**2)/(2*(6e-16)**2))

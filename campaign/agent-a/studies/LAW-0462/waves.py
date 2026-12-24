"""Normalized units with c=Omega=chi=g=1. Positive retarded spatial residues."""
import numpy as np
from scipy.optimize import minimize_scalar
def F(x,r):
    return sum(.5*(1+s*r*x)**2*np.maximum(1+s/x,0)**2.5 for s in [1,-1])
def out(*a):print(*(f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in a))
def susceptibility(q,z,r,det=0):
    M=np.array([[1-z*z/q,-1],[-1,1+q-z*z+det]])
    j=np.array([r,1-r])
    return j@np.linalg.solve(M,j)
def poles(q,z,r):
    return r*r+sum(.5*(1+s*r*z)**2/(q-z*z-s*z) for s in [1,-1])
rng=np.random.default_rng(462)
for i in range(600):
    k=rng.uniform(.07,3)
    q=k*k
    z=rng.uniform(.1,3)+.02j
    r=rng.uniform(-2,2)
    assert np.isclose(susceptibility(q,z,r),poles(q,z,r),rtol=1e-11)
    assert np.isclose(susceptibility(q,0,r),r*r+1/q)
    assert np.isclose(susceptibility(q,0,r,.2),r*r+1/(q+.2))
    lo,hi=np.sqrt(np.linalg.eigvalsh([[q,-k],[-k,1+q]]))
    assert abs(hi-lo-1)+abs(lo*hi-q)<1e-11
    U,V=rng.uniform(.05,1,2)**2
    y=10**rng.uniform(-3,3)
    q=((U+V)*y+np.sqrt((U-V)**2*y*y+4*U*V*y))/(2*U*V)
    a,b=V*q/y-1,U*q/y-1
    W=U*V*q*(1+U*q-y)/(V*(U*q-y)+U*(V*q-y))
    assert np.isclose(W,(1+a)/(a*(a/(1+a)+b/(1+b))),rtol=1e-7)
    L=max(a,b)
    assert W*(q/y)**2.5>=(1+L)**4.5/(2*L**2)*(1-1e-8)
out('600 complex susceptibility, static, beat, detuning and unequal front checks')
floor=1.8**4.5/(12*.8**2)
fit=minimize_scalar(lambda x:F(x,1)/6,bounds=(.02,4),method='bounded',options={'xatol':1e-12})
out('floor, equal minimum x and ratio',floor,fit.x,fit.fun)
for x in [.01,.1,1.,1.25,2.,10.]:
    out('omega/gap, power/GR for r=1,-1,0 and lower group/c',x,*[F(x,r)/6 for r in [1,-1,0]],2*np.sqrt(x*(1+x))/(1+2*x))
eps=3e-15
xcrit=(1/np.sqrt(eps*(2-eps))-1)/2
out('GW lower group x_min, gap_max_Hz_at100Hz, power at x_min',xcrit,100/xcrit,F(xcrit,1)/6)
for n in [1,2,4,8,13]:
    k=2*np.sin(np.pi*n/32)
    lo,hi=np.sqrt(np.linalg.eigvalsh([[k*k,-k],[-k,1+k*k]]))
    out('32 cells index low high beat inferred pitch',n,lo,hi,hi-lo,2*np.sin(np.pi*n/32)/np.sqrt(lo*hi))
for r in (1,-1):
    out('r, static q=2, outgoing residue at x=1 for w and for source',r,susceptibility(2,0,r),1+r,(1+r)**2/2)

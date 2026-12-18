"""Nonzero trace and proper-time transfer, conditional on continuum coupling."""
from transport import *
from scipy.integrate import solve_ivp
from math import exp,sin
def mode(H,m,xi,k,method):
    w=m+12*H**2*xi
    def rhs(t,u):
        return [u[1],-3*H*u[1]-(w+k*k*exp(-2*H*t))*u[0]]
    y=solve_ivp(rhs,(0,2),[1.,0.],method=method,atol=2e-13,rtol=2e-12)
    assert y.success
    v=y.y[:,-1]
    if k==0:
        h=1.5*H; f=sqrt(w-h*h)
        a=exp(-2*h)*(cos(2*f)+h/f*sin(2*f))
        assert abs(v[0]-a)<1e-10
    return v
for H in [.2,0,.35]:
    for k in [0,1]:
        vec=[]
        for m,xi in [(1.,1/6),(.84,.5)]:
            v=mode(H,m,xi,k,'DOP853')
            z=mode(H,m,xi,k,'Radau')
            assert abs(v-z).max()<1e-9
            vec.extend(v)
        line('FLRW',H,k,*vec,vec[0]-vec[2])
        assert (abs(vec[0]-vec[2])<1e-9)==(H==.2)
# Spatially flat de Sitter and flat patch have a curvature difference.
# The chosen sign convention makes the conformally coupled scalar xi=1/6.
# One static lapse difference and an equal flat energy detuning are indistinguishable.
K=3;p=profile(K);R=np.outer(p,p)
for t in [0,pi/8,pi/4,pi/2,pi]:
    y=coh(R,1,t)
    ratio=1+1/128;T=128*t
    for n in range(-K,K+1):
        assert abs((ratio*n*n+(9-n*n))*T-9*T-n*n*t)<2e-12
    line('delay',t,T,y.real,coh(R,2,t).real,coh(R,1,0).real)
for L,length in [(4,1),(4,2),(7,4/7),(16,.25)]:
    line('route',L,length,L*length,coh(R,1,0).real)
# Maximal phase Fisher information of the pure reference, and the local XX reading.
n=np.arange(-3,4);s=p**2
qfi=4*((n**4)@s-((n*n)@s)**2)
line('QFI',qfi)
for tau in [0,pi/8,pi/4,pi/2]:
    D=np.diff(n*n)
    lam=p[:-1]*p[1:]
    value=lam@np.cos(D*tau)
    der=-lam@(D*np.sin(D*tau))
    info=der**2/(1-value**2)
    assert info<=qfi+1e-10
    line('Fisher',tau,value,der,info)
# A stationary weak-field thought experiment. Rest energy change between compact
# supports at distances 1 and 2. Monopole cancels for a far-field evaluation.
T=shift(K,1)[:7];w=T@p
delta=(w*w)@(n*n)-(s[:-1]@(n[:-1]**2))
line('near and far gravitational potential factors',-delta*(1-1/2),-delta*(1/100-1/101),0.)
# The flux readout can be completely dephased without changing either energy.

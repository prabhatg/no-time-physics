"""Finite test from a continuum proof. Conditional parameters, no measured data."""
from math import pi,cos,sin,atan,exp,log,ceil,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
a,beta,width,center,T=1.,2.,1.,2.,64.
def weight(beta):
    return 1-4*atan(a/beta)/pi
h=weight(beta)
hnum=2*quad(lambda t:beta/(pi*(t*t+beta*beta)),a,beta**2/a)[0]
assert abs(hnum-h)<1e-12
opt=minimize_scalar(lambda x:x/weight(x),bounds=(1.001,10),method='bounded')
print('harmonic weight %.10f ratio %.8f best beta/a %.7f ratio %.7f'%(h,beta/h,opt.x,opt.fun))
M=.4;E=.1
lower=M*exp(-beta*E/h)
tail=8/(pi*width*T)
print('M at least',M,'filtered E at most',E,'lower %.9f truncation %.9f'%(lower,tail))
# Bound on M*E from M<=1. Grid over both sign choices of the first setting.
dx=.125
L=4*E
gap=lower-tail-L*dx/2
points=2*(1+round((beta**2/a-a)/dx))
print('grid',points,'loss %.6f certified finite response %.9f'%(L*dx/2,gap))
# Independently estimate two quadratures using bounded random-sign shots.
# |estimator| <=2, union bound for tests, lower bound on power at one alternative.
alpha=.01
threshold=.08
shots=ceil(8*log(4*points/alpha)/(threshold**2))
miss=exp(-shots*(gap/sqrt(2)-threshold)**2/8)
print('shots per component',shots,'total',2*points*shots,'threshold',threshold,'size upper %.8f power lower %.8f'%(4*points*exp(-shots*threshold**2/8),1-miss))
# Inspect the positive-band filter by direct quadrature.
def kernel(t):return width/(2*pi)*np.sinc(width*t/(2*pi))**2
def taper(p):return max(0,1-abs(p-center)/width)
def chi(p):return quad(lambda t:2*kernel(t)*cos((p-center)*t),0,T,epsabs=1e-10,limit=500)[0]
for p in (-3,-1,0,1,1.5,2,2.5,3,5):
    assert abs(chi(p)-taper(p))<=tail/2
print('finite triangle filter 9 probes')
# Discrete band test. The exact filtered response is a positive-frequency sum.
rng=np.random.default_rng(433)
x=np.r_[np.linspace(1,4,25),-np.linspace(1,4,25)]
y=-4/x
for trial in range(200):
    p=rng.uniform(0,.09,size=(2,16))
    q=rng.uniform(1.5,2.5,size=16)
    weights=rng.dirichlet(np.ones(16))
    w=weights*(1-abs(q-center)/width)
    en=w@p.sum(0)/w.sum()
    phases=x[:,None]*p[0]+y[:,None]*p[1]
    exact=np.exp(1j*phases)@w
    check=w.sum()*exp(-2*en/h)-2*en*dx
    assert abs(exact).max()>=check
    if trial==0:
        # Compute commutator and its negative-frequency part in time domain.
        S=np.outer(np.linspace(-T,T,16385),q)
        ts=np.linspace(-T,T,len(S))
        W=(np.exp(1j*S)*weights)@np.exp(1j*phases.T)
        resp=np.trapezoid((W-W.conj())*(kernel(ts)*np.exp(-1j*center*ts))[:,None],ts,axis=0)
        err=abs(resp-exact).max()
        assert err<tail
        print('direct quadrature error %.9f grid max %.9f'%(err,abs(resp).max()))
print('grid checks 200')

# Simpler proof for the low conditional-mean regime. One real quadrature.
one=M*(1-a*E)-tail
cut=.16
n=ceil(8*log(2/alpha)/cut**2)
print('single pair real response %.9f threshold %.2f shots %d size upper %.9f power lower %.9f'%(
    one,cut,n,2*exp(-n*cut**2/8),1-exp(-n*(one-cut)**2/8)))
assert one>.32021 and n==1656
# Ground |000>, A = XXX. Numbers G_j = p_j |1><1|_j.
# Check sign, both randomized settings and integration of real quadrature.
X=np.array([[0,1],[1,0]],complex)
A=np.kron(np.kron(X,X),X)
v=np.eye(8)[:,0]
states=[(v-1j*s*A@v)/sqrt(2) for s in (1,-1)]
def real_sample(t):
    U=np.diag(np.exp(1j*np.array([.05*(j>>2)-.05*((j>>1)&1)+2*t*(j&1) for j in range(8)])))
    B=U@A@U.conj().T
    mean=sum(s*np.vdot(z,B@z).real for s,z in zip((1,-1),states))
    assert abs(mean+2*sin(2*t))<1e-12
    return -sin(2*t)*mean*kernel(t)
bench=quad(real_sample,-T,T,epsabs=1e-11,limit=500)[0]
assert abs(bench-1)<tail
print('three qubits real quadrature %.9f'%bench)

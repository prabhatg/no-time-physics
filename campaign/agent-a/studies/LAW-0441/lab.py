"""Bench calculations including finite relaxation realization and controls."""
from memory import delta,chi
from scipy.stats import norm
import numpy as np
from scipy.optimize import nnls
def atom(r,w):
    return -1j*w/(r-1j*w)
f=.01
u=delta(f)
r=f*(-u.imag)/u.real
gain=abs(u)**2/u.real
print('matched single pole rate, gain',r,gain)
assert abs(gain*atom(r,f)-u)<1e-12
# A two-pole alternative matches the same low point exactly.
rates=np.array([.002,.05])
z=atom(rates,f)
a=np.linalg.solve(np.array([z.real,z.imag]),[u.real,u.imag])
print('two-pole weights',*a)
assert min(a)>0 and abs(z@a-u)<1e-12
for w in [.01,.04,.16]:
    v=delta(w); y=gain*atom(r,w); t=atom(rates,w)@a
    print('omega, target real loss, one real loss, two real loss',w,v.real,-v.imag,y.real,-y.imag,t.real,-t.imag)
# A finite digital approximation, fit to the known operator (never to measured data)
freq=np.geomspace(.001,.4,30)
for n in (16,32):
    nodes=np.geomspace(1e-5,2,n)
    F=atom(nodes[None,:],freq[:,None])
    obs=np.array([delta(x) for x in freq])
    F=np.vstack([F.real,F.imag,np.ones(n)])
    weights,err=nnls(F,np.r_[obs.real,obs.imag,chi(0)],maxiter=3000)
    dev=max(abs(atom(nodes,x)@weights-delta(x)) for x in [.01,.04,.16])
    print('poles, norm residual, max complex error',n,err,dev)
    assert dev<.001
    if n==16:
        for x,y in zip(nodes,weights):print('rate strength %.8g %.8g'%(x,y))
# Ratios at a fixed bench calibration with illustrative error assumptions
m=-delta(.04).imag
second=-gain*atom(r,.04).imag
edge=(m+second)/2
print('loss cut, z margin, tail',edge,(m-edge-.01)/.02,norm.sf((m-edge-.01)/.02))
# LAW-0440 six-port centered update. Include free space reference with kr=10*w.
h=.2
I=np.eye(6)
A=np.outer(I[0],I[0])
for i,j in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(1,4)]:
    v=I[i]-I[j];A+=np.outer(v,v)
for model in (0,1,2):
    def ratio(w):
        if model==1:
            s=np.sinc(10*w/np.pi)
            return (1-s)/(1+s)
        D=np.diag([1.,0,0,float(model==2),0,0])
        H=np.linalg.inv(A-4*np.sin(w*h/2)**2/h**2*I-1j*np.sin(w*h)*D/h)
        def loss(sign):
            u=H@(I[3]+sign*I[5])
            return np.vdot(u,D@u).real
        return loss(-1)/loss(1)
    vals=[ratio(w) for w in (.005,.01,.02,.04)]
    slopes=np.diff(np.log2(vals))
    print('model, ratios, slopes',model,*(format(x,'.8g') for x in [*vals,*slopes]))
    assert max(abs(slopes-(4-2*model)))<.1
print('slope worst-case error',2*norm.sf((1-.1-.1)/(.8/4)))

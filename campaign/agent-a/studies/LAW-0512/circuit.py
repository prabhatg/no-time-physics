"""Sliwa et al. PRX 5 041020, Fig 3 & Sec III A, passive signal in the pump frame."""
import numpy as np
from itertools import product
from scipy.optimize import brentq
from scipy.stats import norm
from math import pi,log10
C=np.array([.97,.98,.99]) # ab,bc,ca
linewidth=np.array([44.,19.,50.]) # kappa/(2pi), MHz
mode=np.array([9167.,5241.,7174.])
pump=np.array([3928.,1929.1,1998.9])
assert abs(pump[1:].sum()-pump[0])<1.e-10
idx=np.arange(3)
nxt=(idx+1)%3
def legs(c):
    return np.sqrt(c)/(1+np.sqrt(1-c))
def S(t,theta=0.,d=0.,eta=1.):
    x,y,z=t
    # Columns are incident waves. theta=0 favors ab,bc,ca matrix entries.
    L=np.diag(1.-2j*d/linewidth)
    L[idx,nxt]=[-x*np.exp(1j*theta),-y,-z]
    L[nxt,idx]=-L[idx,nxt].conj()
    w=np.sqrt(eta*np.ones(3))
    M=np.eye(3)-2*w[:,None]*np.linalg.inv(L)*w[None,:]
    return M,L
def probs(t,*args):
    P=np.abs(S(t,*args)[0])**2
    return np.array([P[idx,nxt],P[nxt,idx],np.diag(P)])
def scores(X):
    return float(10*np.mean(np.log10(X[0]/X[1])))
def show(*args):print(*(f'{v:.7g}' if isinstance(v,(float,np.floating)) else v for v in args))
a=legs(C)
show('dimensionless under',*a)
show('dimensionless over',*(1/a))
for t0 in (a,1/a):
    for j in range(3):
        assert abs(probs(t0*(idx==j))[0,j]-C[j])<1e-14
for theta,d,eta in product([0.,pi/2,.73,pi,-1.16],[0.,5.5,-13.],[[1.,1.,1.],[.96,.87,.91]]):
    M,L=S(a,theta,d,eta)
    P=abs(M)**2
    u=np.array(eta)
    assert np.linalg.svd(M,compute_uv=False)[0]<1+1.e-12
    D=16*np.prod(a)*np.cos(theta)/abs(np.linalg.det(L))**2
    assert np.max(abs(P[idx,nxt]-P[nxt,idx]-D*u*u[nxt]))<1.e-12
    R=np.diag([-1.,-1.,1.])
    assert np.max(abs(M.T-R@S(a,pi-theta,d,eta)[0]@R))<1.e-12
    phases=np.diag(np.exp(1j*np.array([.7,-.3,1.34])))
    assert np.max(abs(abs(phases@M@phases.conj().T)**2-P))<1.e-12
    if theta==pi/2: assert np.allclose(P.T,P)
    if np.min(u)==1: assert np.allclose(M.conj().T@M,np.eye(3))
    # Identical port permutation and swap only at receiver are distinct.
    Q=np.eye(3)[[1,0,2]]
    assert np.allclose((Q@M@Q.T)@Q,Q@M)
lo=10**(-.5/10)
hi=10**(-18.5/10)
show('nominal bound forward reverse difference',lo,hi,lo-hi)
show('0.1dB reference stress',10**(-.6/10),10**(-18.4/10))
for mask in product([1,-1],repeat=3):
    t=a**mask
    X=probs(t)
    Y=probs(t,pi)
    assert np.allclose(X[0],Y[1]) and np.allclose(X[1],Y[0])
    show(''.join('u' if m==1 else 'o' for m in mask),'F',*X[0],'R',*X[1],'contrast',X[0,0]-X[1,0],'cycle_dB',scores(X),'worst_reflection',max(X[2]))
    assert min(X[0])>.9 and max(X[1])<.1
# Explore interpolation across reported band with no detuning remap.
def margin(d):
    X=probs(a,0.,d)
    return min(min(X[0])-10**(-1/10),.1-max(X[2]),10**(-10.5/10)-max(X[1]))
for d in [0.,5.5,10.]:
    X=probs(a,0.,d)
    show('offset',d,'forward_floor',min(X[0]),'reverse_max',max(X[1]),'reflection_max',max(X[2]))
show('ideal joint bandwidth MHz',2*brentq(margin,0.,20.))
# Bare mode and pump offsets, a reference locked to bare a, residual common shift set to zero
residue=np.array([0.,mode[0]-pump[0]-mode[1],mode[0]-pump[2]-mode[2]])
X=probs(a,0.,residue)
show('bare offset stress',*residue,'F',*X[0],'R',*X[1])
X=probs(a,pi/2)
show('reciprocal',*X[0])
# Measured red and blue traces, Fig 3b near local rejection notches, in pixels.
# entries ab,bc,ca followed by ba,cb,ac. Source geometry in circuit.md.
px=np.array([[730,549],[951,658],[520,766],[514,658],[732,766],[951,549]])
dy=np.array([[-.5,-.5,-1.,67.5,55.5,48.],[62.5,62.5,51.,-.5,0.,-1.]])
for k,trial in enumerate(dy):
    X=10**(-trial.reshape(2,3)*2/53)
    if k: X=X[::-1,:]
    show('trace',k,'F',*X[0],'R',*X[1],'cycle_dB',scores(X),'halfwidth',9*20/53)
    assert min(X[0])*10**(-3*2/53)>.5 and max(X[1])*10**(6*2/53)<.1
crit=norm.isf(.025/24)
show('design separation multiplier',crit+norm.ppf(.9),'max SE', (lo-hi)/(crit+norm.ppf(.9)))

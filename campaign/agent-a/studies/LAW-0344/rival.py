"""Exact normalized oscillator witnesses. Frequencies in π units, h=ℏ=1."""
from fractions import Fraction as F
from math import pi, sin, cos, tanh, sqrt
from collections import defaultdict
import numpy as np
def fold(components, k=1):
    # Canonical signed formal sum of sine values on the unit half-circle.
    coef=defaultdict(F)
    for x,a in components:
        q=(x*k)%2
        if q not in (0,1):
            coef[min(q,2-q)]+=a if q<1 else -a
    return {q:a for q,a in coef.items() if a}
def L(v,k):
    return sum(float(a)*sin(pi*float(x)) for x,a in fold(v,k).items())
def vac(v):
    return sum(a for x,a in v)
def thermal(v):
    return sum(float(a)/tanh(pi*float(x)/2) for x,a in v)/(2*pi)
def verify(v):
    assert all(x>0 and a>0 for x,a in v)
    assert sum(x*a for x,a in v)==1
def summary(v):
    B=L(v,1);C=L(v,2)/(2*B)
    M=(L(v,3)+B)/(4*B)-C*C
    V=B/sqrt(1-C*C)
    return [B,C,M,V,float(vac(v)),V/float(vac(v))-1,thermal(v),L(v,F(1,2)),L(v,F(1,4))]
def fmt(v):
    return ' '.join(f'{x:.10g}' if abs(x)>1.e-14 else '0' for x in v)
p=F(1,2)
modes={
 'single':[(p,F(2))],
 'inband':[(F(1,3),F(1)),(F(2,3),F(1))],
 'split':[(p,F(3,4)),(p+2,F(1,4))],
 'edge':[(p,F(1)),(F(1),F(1,2))],
 'double':[(p,F(1)),(F(2),F(1,4))],
 'four':[(p,F(1)),(F(4),F(1,8))]}
print('model piG1 C defect predicted_2piX actual_2piX relative_error X_beta1 piGhalf piGquarter')
for name,v in modes.items():
    verify(v)
    print(name,fmt(summary(v)))
assert abs(summary(modes['single'])[5])<1e-13
assert summary(modes['inband'])[2]>.249
assert summary(modes['inband'])[5]<-.01
for name in ('split','edge','double','four'):
    v=modes[name]
    assert fold(v)=={p:1}
    for k in range(33):
        assert fold(v,k)==fold(modes['split'],k)
    B,C,d,V,Vtrue,*_=summary(v)
    assert abs(d)<1e-14
    assert 1<=vac(v)<=F(3,2)
assert vac(modes['split'])==1 and vac(modes['edge'])==F(3,2)
assert abs(L(modes['split'],p)-L(modes['edge'],p))>.5
for k in range(33):
    assert fold(modes['double'],p*k)==fold(modes['four'],p*k)
assert abs(L(modes['double'],F(1,4))-L(modes['four'],F(1,4)))>.249
print('hidden pair epsilon 2piX X_beta1 epsilon_times_X_beta1')
for n in (10,100,1000,10000):
    e=F(1,n)
    v=[(p,F(1)),(e,F(1,4)),(2-e,F(1,4))]
    verify(v)
    assert fold(v)=={p:1} and vac(v)==F(3,2)
    print('pair',fmt([float(e),float(vac(v)),thermal(v),float(e)*thermal(v)]))
# Exploratory adversary outside the band. The two-lag formula overestimates.
d=1/(F(1,3)+F(4,3)*F(3,10))
v=[(F(1,3),d),(F(4,3),F(3,10)*d)]
verify(v)
print('signed_fold',fmt(summary(v)))
assert summary(v)[2]<0 and summary(v)[5]>.1
# Exploratory matrix tests with and without hidden modes.
def fun(M,f):
    w,U=np.linalg.eigh(M)
    return (U*f(w))@U.T
for dim in (2,3):
    angles=pi*np.array([.21,.56,.72])[:dim]
    y=np.array([[2.,1.,-1.],[-1.,3.,2.]])[:,:dim]
    y=fun(y@y.T,lambda w:1/np.sqrt(w))@y
    G=[(y*(np.sin(k*angles)/angles))@y.T for k in (1,2,3)]
    B=G[0];A=fun(B,lambda w:1/np.sqrt(w))
    Q=A@G[1]@A/2
    defect=A@(G[2]+B)@A/4-Q@Q
    exact=A@(y/angles)@y.T@A
    gap=exact-fun(Q,lambda w:1/np.sqrt(1-w*w))
    deriv=A@A-fun(Q,lambda w:np.arccos(w)/np.sqrt(1-w*w))
    print('matrix dim',dim,'traces defect gap derivative',fmt(map(np.trace,(defect,gap,deriv))))
    assert min(np.linalg.eigvalsh(M)[0] for M in (defect,gap,deriv))>-1e-12
    if dim==2:
        assert max(np.linalg.norm(M) for M in (defect,gap,deriv))<1e-12
    else:
        assert min(np.trace(M) for M in (defect,gap,deriv))>1e-4
        assert np.linalg.norm(G[0]@G[1]-G[1]@G[0])>1e-4

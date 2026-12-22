"""Diagnostic bounds and identity checks. No neutrino score."""
from fractions import Fraction as Q
from data import interp
from portal import point,PL
from repair import newfields
import numpy as np
from math import hypot
from scipy.optimize import brentq
m,M,*_=point()
x=M/PL
y,sd=interp(m)
u,d,s,c,b,t=y[:6]
q=hypot(y[7],y[8])
def mass_bound(r,b,t,q,s,c,delta):
    w=((1+r*r)*hypot(s,b*q)+2*r*c+2*delta)/((1-r*r)*b)
    # b cos L cos R - s sin L sin R ≤ |D33| ≤ x t + delta
    return b*(1-q*q)*(1-w*w)-s*q*w-r*t-delta
print('central additive lower (weakened cos bound)',round(brentq(lambda v:mass_bound(x,b,t,q,s,c,v),0,.0025),10))
# outward central inputs and bound using fractions
r,b,t,q,s,c,v=map(Q,['.01101','.00860','.593','.0458','.000176','.00202','.0013'])
h=Q('.000434')
assert h*h>s*s+(Q('.00862')*q)**2
w=((1+r*r)*h+2*r*c+2*v)/((1-r*r)*b)
margin=b*b*(1-q*q)*(1-w*w)-(s*q*w+r*t+v)**2
print('central box squared slack for delta .0013',round(float(margin),10))
assert w<1 and margin>0
assert x<=r and y[4]>=b and y[4]<=.00862 and y[5]<=t and hypot(y[7],y[8])<=q and y[2]<=s and y[3]<=c
# Independent necessary conditions using second minors and lepton trace
for M in [1e7,m,1e9,1e12]:
    a=interp(M)[0]
    def features(S):
        l,r,h=S
        return np.sum(S**2),np.linalg.norm([l*r,l*h,r*h])
    U,C=features(a[[0,3,5]])
    D,J=features(a[[1,2,4]])
    E,_=features(a[-3:])
    X=(9*D-E)*2/(8*U+np.sqrt((8*U)**2-4*(9*D-E)*(E-D)))
    q2=a[7]**2+a[8]**2
    bnorm=np.sqrt((E-D)/16)
    upper=(np.sqrt(a[2]**2+a[4]**2*q2)+np.sqrt(X)*a[3])/(1-X)
    print('M %.7g minor L/R %.7g projected skew %.7g upper %.7g'%(M,(1-X*X)*(E-D)/16/(J+X*C),bnorm,upper))
# Lower on the Dirac middle singular value. Testing the light spectrum stays gated.
print('middle neutral lower at central matching GeV %.7g'%(174.1*(y[3]-x*(y[4]+y[-1]))))
for k in [3,7]:
    z=np.loadtxt('repair.txt')[k]
    U,D,E=newfields(z,x)
    P=np.diag(np.exp(z[:3]))/np.sqrt(1+x*x)
    N=P-3*x*(D-x*P)
    assert np.linalg.norm(N-U-x*(E-D))<1e-13
    print('row',k+1,'neutral Dirac singulars GeV',*(f'{a:.7g}' for a in 174.1*np.linalg.svd(N,compute_uv=False)))
# Numerical adversarial stress check of the analytic quark inequality with complex families
rng=np.random.default_rng(410)
def check():
    B=rng.normal(size=(2,3,3))+1j*rng.normal(size=(2,3,3))
    H=B[0]+B[0].T
    A=B[1]-B[1].T
    x=rng.random()*.05
    U=H+x*A;D=x*H+A
    def C(Y):
        j=np.array([0,0,1]);l=np.array([1,2,2])
        return Y[j[:,None],j]*Y[l[:,None],l]-Y[j[:,None],l]*Y[l[:,None],j]
    Y=C(D)-x*x*C(U)
    assert np.linalg.norm((Y+Y.T)/2-(1-x**4)*C(A))<1e-11
    L,(t,c,u),_=np.linalg.svd(U)
    R,(b,s,d),_=np.linalg.svd(D)
    q=np.linalg.norm(L[:,1:].conj().T@R[:,0])
    z=min(1,((1+x*x)*np.sqrt(s*s+(b*b-s*s)*q*q)+2*x*c)/((1-x*x)*b))
    assert s*np.sqrt(max(0,1-q*q)*(1-z*z))-d<=x*(c+u)+b*q*z+1e-12
for _ in range(1000):check()
print('complex controls checked 1000')

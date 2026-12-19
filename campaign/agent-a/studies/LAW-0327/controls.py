"""Relativistic controls, independent of the primary sphere solver."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from math import sqrt,pi,log
from material import setup,eigh
from source import fields,tang,R
def plane(n,s):
    def eq(z,Y):
        h=-n*s*z**(n-1)/(1-s*z**n)
        N,Np=Y
        return Np,.5*h*h*N-h*Np
    # Integrate scaled x=(N-1)/s² so the precision is uniform
    def scaled(z,Y):
        h=-n*z**(n-1)/(1-s*z**n)
        return Y[1],h*h/2*(1+s*s*Y[0])-s*h*Y[1]
    sol=solve_ivp(scaled,[0,1],[0.,0.],rtol=1e-12,atol=1e-14,method='DOP853')
    x,q=sol.y[:,-1]
    y,n1=1+s*s*x,s*s*q
    h=-n*s/(1-s)
    fpp=-s*n*(n-1)/(1-s)
    rho=-2*fpp-h*h
    pz=h*h+2*h*n1/y
    pt=eq(1,(y,n1))[1]/y+h*n1/y+fpp
    assert abs(2*pt+rho)<1e-11
    print('plane n s ratio target longitudinal',n,s,x,n/(4*(2*n-1)),pz)
    if s<.001:assert abs(x-n/(4*(2*n-1)))<.002
for n in (2,4):
    for s in [.01,.001,.0001]:plane(n,s)
# Cosmological vacuum and EM field. J = r² sqrt(F) N_r
for M,Q,L in [(0,0,.0001),(1,.4,0)]:
    def F(r):return 1-2*M/r+Q**2/r**2-L*r*r/3
    def flux(r):return M-Q*Q/r-L*r**3/3
    def src(r):return Q*Q/r**2-L*r**2
    d=quad(src,6,12)[0]
    assert abs(d-(flux(12)-flux(6)))<1e-12
    N=sqrt(F(6))+quad(lambda r:flux(r)/(r*r*sqrt(F(r))),6,12)[0]
    print('EM Lambda flux difference N12 err',Q,L,d,N,N-sqrt(F(12)))
    assert abs(N-sqrt(F(12)))<1e-11
print('RN charge .4 at r6 lapse vs neutral M1.1',sqrt(1-2*1.1/6+.4**2/36),sqrt(1-2*1.1/6))
# Dark fraction f, all radial pressure and necessary angular stress supplied by visible material.
for share in [0.,.4,1.]:
    def gradient(u):
        f,a,A,B,_,_=fields(u)
        return A+2*B*(1-share)
    N=np.sqrt(.8)*np.exp(-quad(gradient,0,1)[0])
    print('fraction with radial mode disabled Ncenter',share,N)
# Flat singlet in a box. Dilation derivative includes support.
T,V,Cas,N=setup(6,np.ones(5))
e,U=eigh(Cas.toarray());U=U[:,abs(e)<1e-9]
T=U.T@(T@U);V=U.T@(V@U)
D=U.T@((N@(.3*(-1.)**np.arange(6)))[:,None]*U)
def spec(z):return np.diff(eigh(np.exp(-z)*T+np.exp(z)*V+D,eigvals_only=True,subset_by_index=(0,1)))[0]
e,W=eigh(T+V+D);P=W.T@(T-V)@W
wall=P[1,1]-P[0,0]
# positive reference energy 2, linear slope wall + curvature 10 over local strains
def rest(z):return 2+wall*z+5*z*z
for h in [.001,.0001,.00001]:
    E=spec(0)+rest(0)
    p=(spec(-h)+rest(-h)-spec(h)-rest(h))/(2*h)
    print('singlet h gap unsupported active supported total with wall active',h,spec(0),spec(0)+wall,E,E+p)
    assert abs(p)<1e-4
# Spherical branch signal test. Smooth pressure increment confined to .6<u<.9.
def delta(u):
    return .005*np.sin(pi*(u-.6)/.3)**2 if .6<u<.9 else 0
def extra(u):return 3*fields(u)[2]*delta(u)
def ratio(u):return np.exp(-quad(extra,u,1,points=[x for x in [.6,.9] if u<x])[0])
print('interior coordinate change, local pair ratio change, exterior change',ratio(.1)-1,ratio(.1)/ratio(.4)-1,ratio(.95)-1)
assert abs(ratio(.1)-ratio(.4))<1e-10 and ratio(.95)==1 and ratio(.1)<1
# Polarized plane TT mode in separate weak-field sector. Unit Courant number.
# Uniform transmitters at i=20 and 60 change, test receiver i=34.
for start in (20,60):
    X=np.zeros((51,111));X[0,start]=1;X[1,start-1]=X[1,start+1]=.5
    for j in range(1,50):
        X[j+1,1:-1]=X[j,:-2]+X[j,2:]-X[j-1,1:-1]
    d=abs(start-34);a=X[:,34]
    assert max(abs(a[:d]))==0 and a[d]==.5
    print('TT distance, first, prefront',d,np.flatnonzero(a)[0],max(abs(a[:d])))
# Illustrate acausality of accessible instantaneous elliptic voltage.
L=2*np.eye(99)-np.eye(99,k=1)-np.eye(99,k=-1)
d=np.zeros(99);d[20]=1;d[21]=-1
v=np.linalg.solve(L,d)
print('same total elliptic dipole shift',v[34])

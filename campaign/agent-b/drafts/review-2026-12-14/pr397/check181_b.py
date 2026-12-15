# Agent B independent checks of LAW-0181 headline numbers.
import numpy as np
from math import asinh, sinh, cosh, log, pi, exp
m=0.1
# 1. Charged scalar on one square (4 sites, diagonal 2+m^2, unit hops, flux theta): 1/det has Fourier weights exp(-a|n|), a=8 asinh(m/2)
a=8*asinh(m/2)
for th in [0.3,1.7,3.0]:
    U=np.exp(1j*th/4); M=(2+m*m)*np.eye(4,dtype=complex)
    for x in range(4): M[(x+1)%4,x]-=U; M[x,(x+1)%4]-=np.conj(U)
    det=np.linalg.det(M).real
    print(f"theta {th}: det {det:.12f}  2cosh(a)-2cos(theta) {2*cosh(a)-2*np.cos(th):.12f}")
n=np.arange(-60,61); th=np.linspace(-pi,pi,4001)[:-1]
w=1/(2*cosh(a)-2*np.cos(th)); c=[np.mean(w*np.cos(k*th)) for k in range(4)]
print("Fourier coefficient ratios c1/c0,c2/c1,c3/c2",[c[i+1]/c[i] for i in range(3)],"exp(-a)",exp(-a))
# 2. Face stiffness and alpha
beta=1/(cosh(a)-1); mobile=0.0422909034
print("a",a,"beta_face",beta,"inverse alpha 4pi(beta+mobile)",4*pi*(beta+mobile))
# square-field mass giving 1/alpha = 137.036 with the same carrier term
from scipy.optimize import brentq
f=lambda ms: 4*pi*(1/(cosh(8*asinh(ms/2))-1)+mobile)-137.036
print("square mass for 1/alpha=137.036:",brentq(f,0.05,0.3))
print("square mass where beta_face=1.0111 (Wilson-action compact U(1) transition):",brentq(lambda ms:1/(cosh(8*asinh(ms/2))-1)-1.0111,0.05,1.0))
for ms in [0.1,0.4]: print("beta_face at m",ms,1/(cosh(8*asinh(ms/2))-1))
# 3. Wilson Euclidean transfer dispersion and A's coefficient formula
def Ew(p,m):
    p=np.asarray(p,float); M=m+np.sum(1-np.cos(p)); S=np.sum(np.sin(p)**2)
    return np.arccosh(1+(S+M*M)/(2*(1+M)))
def Eg(p): return 2*np.arcsinh(np.sqrt(np.sum(np.sin(np.asarray(p,float)/2)**2)))
h=Ew([0,0,0],m); print("rest energy",h,"ln(1+m)",log(1+m))
print("formula sqrt(h(1+1/sinh h)e^-h)",np.sqrt(h*(1+1/sinh(h))*exp(-h)))
for eps in [1e-2,1e-3,1e-4]:
    print("numeric sqrt((E^2-E0^2))/p at p",eps,np.sqrt(Ew([eps,0,0],m)**2-h*h)/eps)
k=2*pi/16
for name,p in [("axial",[k,0,0]),("body",[k,k,k])]:
    print(name,"sqrt(E^2-E0^2)/E_photon",np.sqrt(Ew(p,m)**2-h*h)/Eg(p))
# 4. Photon gas: energy density / T^4, two polarizations, transfer dispersion, side 256, beta=16
L=256; ks=2*pi*np.arange(L)/L; s2=np.sin(ks/2)**2
S=s2[:,None,None]+s2[None,:,None]+s2[None,None,:]; E=2*np.arcsinh(np.sqrt(S)); E=E.ravel()[1:]
for b in [16]:
    u=2*np.sum(E/np.expm1(b*E))/L**3
    print("beta",b,"u*beta^4 transfer",u*b**4,"; continuum pi^2/15",pi**2/15)
    Ec=2*np.sqrt(S).ravel()[1:]; print("   with continuous-time dispersion 2 sqrt(sum sin^2)",2*np.sum(Ec/np.expm1(b*Ec))/L**3*b**4)

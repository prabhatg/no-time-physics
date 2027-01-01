"""Independent of age units. Exploratory finite six-port checks."""
import numpy as np
from scipy.linalg import expm
from math import sin,cos,tan,log,sqrt,exp,pi
from scipy.special import digamma
I=np.eye(6)
P=np.ones((6,6))/6
R=np.roll(I,3,axis=0)
B=(I-R)/2
C=np.exp(-.2j)*P+np.exp(.2j)*B-(I-P-B)
out=abs(C[:,0])**2
assert abs(sum(out)-1)<1e-12
print('launch',*('%.8f'%t for t in out),'nats %.8f'%(-np.dot(out,np.log(out))))
print('six-mode angular entropy deficit nats %.8f'%(digamma(7)-log(6)))
for m in [1,2,4,8,16]:
    print('refinement',m,'inertia/continuum %.10f'%(m*tan(.2/m)/.2))
h=.660938981
for f in [-1/6,0,.1,1/6]:
    y=sqrt(1+.2975*f)
    print('relative matter %.7f rate %.7f volume slope change %.8f'%(f,y,3*(y-1)))
# Clock co-moving by 3/5. Only newly made ticks lost. Window closes at arrival.
print('clock proper fraction',12/15,'directed ruler before and after',6,6*(1-.6**2)**.5)
for eta in [1,.9,.5]:
    print('tick detection',eta,'mean %.6g variance %.6g'%(12*eta,12*eta*(1-eta)))
# Zero net charge on a periodic 3^3 torus. Coin scattering followed by shift.
# One immobile compensator and a positive launch, measured probability currents.
shape=(3,3,3)
d=np.vstack([np.eye(3,dtype=int),-np.eye(3,dtype=int)])
X=np.indices(shape).sum(axis=0)
def roll(z,v):return np.roll(z,tuple(v),axis=(0,1,2))
def evolve(psi,ph):
    c=psi@C.T
    return np.stack([roll(c[...,j]*np.exp(1j*ph[...,j]),q) for j,q in enumerate(d)],axis=-1)
a=np.zeros(shape+(6,),complex)
a[0,0,0,0]=1.
rho0=(abs(a)**2).sum(axis=-1)
E=np.zeros(shape+(3,))
ph=np.zeros(shape+(6,))
g=np.sin(.4+X)
ph2=np.stack([roll(g,-v)-g for v in d],axis=-1)
b=a*np.exp(1j*g[...,None])
for n in range(1,13):
    f=abs(a@C.T)**2
    for j in range(3):
        E[...,j]-=f[...,j]-roll(f[...,j+3],-d[j])
    a=evolve(a,ph)
    b=evolve(b,ph2)
    div=sum(E[...,j]-roll(E[...,j],d[j]) for j in range(3))
    assert np.max(abs(b-a*np.exp(1j*g[...,None])))<1e-12
    assert np.max(abs(div-(abs(a)**2).sum(axis=-1)+rho0))<1e-12
    assert abs(np.linalg.norm(a)-1)<1e-12
print('U1 local conservation and gradient rephasing steps',n,'electric squared %.8g'%np.sum(E**2))
# SU(3) link insertion. Two equal paths with different order. Third color spectator.
x=np.array([[0,1,0],[1,0,0],[0,0,0]],complex)
z=np.diag([1,-1,0])
A=expm(1j*pi/4*x)
def dag(m):return m.conj().T
def reader(F,G):
    return np.trace(dag(F)@G).real/3
for q in [x,z]:
    D=expm(1j*pi/4*q)
    F=A@D
    G=D@A
    chi=reader(F,G)
    L=expm(.45j*(x+z));K=expm(.2j*(x-z))
    assert abs(chi-reader(L@F@dag(K),L@G@dag(K)))<1e-12
    assert abs(np.linalg.det(F)-1)<1e-12
    assert np.linalg.norm(dag(F)@F-np.eye(3))<1e-12
    # Two orthogonal axial path choices, order xy or yx, incident in a third direction.
    # Read equal recombination into same fixed fourth port. Other paths blocked.
    prob=abs(C[2,0]*C[0,1]*C[1,5])**2*2*(1+chi)
    print('SU3 overlap %.8g ideal bright %.8g unconditioned selected-channel probability %.9g'%(chi,(1+chi)/2,prob))
    assert abs(chi-(1 if q is x else 2/3))<1e-12

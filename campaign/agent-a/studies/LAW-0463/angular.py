"""Test the local spin improvement and its radiative normalization."""
import numpy as np
from packet import h,U,V,D,j,small,E,cross,div,eye,tr,out,X
def moment(p):return np.sum(np.cross(X,p),axis=(0,1,2))
def curlv(a):return sum(np.cross(eye[i],D(a,i)) for i in range(3))
# Add an independent compact TT shear to make the packet spin.
from packet import op,f,curl
g=f[...,None,None]*np.array([[0,1,0],[1,0,0],[0,0,0]])
B=op(op(g).swapaxes(-1,-2)).swapaxes(-1,-2)-op(tr(op(g))[...,None,None]*eye)/2
B+=.5*np.roll(B,1,axis=0)
total=lambda a:np.sum(a,axis=(0,1,2))
small(div(B))
A=h
s=cross(B,A)/4
can=np.stack([tr(B@D(A,i))/4 for i in range(3)],-1)
bare=cross(B,curl(A))/4
out("unshifted spin error",np.linalg.norm(moment(bare)-moment(can)-total(s)))
s0=s
C=np.stack([(np.roll(B[...,i,:],1,i)+np.roll(B[...,i,:],-1,i))/2 for i in range(3)],-2)
slat=cross(C,A)/4
s=2*s0-slat
extra=curlv(s)/2
small(total(bare)-total(can))
small(total(extra))
small(div(extra))
small(moment(bare)-moment(can)-total(slat))
small(moment(extra)-total(s))
small(moment(bare+extra)-moment(can)-2*total(s0))
out('packet orbital, lattice spin, bare, corrected z moments',moment(can)[2],total(slat)[2],moment(bare)[2],moment(bare+extra)[2])
# Exact on a band-limited grid. Centered lattice derivatives need split products.
n=33
z=np.arange(n)*2*np.pi/n
a=np.sin(z)+.3*np.cos(3*z)
b=np.cos(2*z)+.2*np.sin(4*z)
def diff(t):return np.fft.ifft(1j*np.fft.fftfreq(n)*n*np.fft.fft(t)).real
small(a*diff(diff(b))-b*diff(diff(a))-diff(a*diff(b)-b*diff(a)))
# Angular average for arbitrary STF sources and circular quadrupole.
rng=np.random.default_rng(463)
m,W=np.polynomial.legendre.leggauss(18)
az=2*np.pi*np.arange(32)/32
Z=np.broadcast_to(m[:,None],(18,32))
d=np.stack([np.sqrt(1-Z**2)*np.cos(az),np.sqrt(1-Z**2)*np.sin(az),Z],-1)
P=eye-d[...,None]*d[...,None,:]
for _ in range(40):
    q=rng.normal(size=(3,3))
    Q=q+q.T-2*tr(q)*eye/3
    T=P@Q@P-P*tr(P@Q)[...,None,None]/2
    small(W@tr(T@T).mean(axis=1)/2-2*tr(Q@Q)/5)
plus=(1+m*m)/2
one=(W@(2*m*plus*m))/(W@(plus**2+m**2))
small(one-2/3)
out('40 STF averages match, one index spin per energy times omega, fraction left',(one),(2-one)/2)

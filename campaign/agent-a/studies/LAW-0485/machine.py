"""Stationary clock and autonomous chain. Independent raw rotations via Cartesian tensors."""
import numpy as np
from math import sqrt, pi, comb
from scipy.linalg import expm
from scipy.spatial.transform import Rotation

def check(a,b):
    assert np.max(np.abs(a-b))<1e-10

def bare(d):
    j=np.array([sqrt((n+1)*(d-n))/2 for n in range(d)])
    return np.diag(j,1)+np.diag(j,-1)

# A six-dimensional symmetric space, Cartesian order 00,11,22,01,02,12
B=np.zeros((9,6))
B[0,0]=B[4,1]=B[8,2]=1
for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):
    B[3*i+j,k+3]=B[3*j+i,k+3]=1/sqrt(2)
S=np.eye(6)
u=np.array([1,1,1,0,0,0])/sqrt(3)
P=np.outer(u,u)
C=np.diag([np.exp(-1j*pi/3)]*3+[1]*3)
roots=np.sort(np.roots([1,-1,.2,-(5-2*sqrt(5))/75]))
R=Rotation.from_rotvec(4*pi/5*np.sqrt(roots)).as_matrix()
turn=B.T@np.kron(R,R)@B
target=np.exp(-2j*pi/3)*(S-2*P)
for gates in [[C,turn]*5,[turn@C]*5,[target]]:
    d=len(gates)
    J=bare(d)
    H=np.zeros((6*(d+1),)*2,dtype=complex)
    for n,g in enumerate(gates):
        H[6*n+6:6*n+12,6*n:6*n+6]=J[n+1,n]*g
    H=H+H.conj().T
    check(np.linalg.eigvalsh(H),np.repeat(np.arange(d+1)-d/2,6))
    for t in np.linspace(0,pi,13):
        U=expm(-1j*t*H)[:,:6]
        check(U.conj().T@H@U,H[:6,:6])
        check(U.conj().T@(H@H)@U,(H@H)[:6,:6])
        check(U[-6:],(-1j*np.sin(t/2))**d*target)
    print("edges",d,"width",d,"T pi, endpoint gate verified, midpoint P %.9f"%(.5**d))

# History with reversed clock energies. Discrete phase measurement and
# continuous conditional state. Clock-system entanglement is essential.
for d in (1,2,5,10,20):
    H=bare(d)
    e,V=np.linalg.eigh(H)
    coeff=V[0]
    check(coeff**2,[comb(d,j)/2**d for j in range(d+1)])
    psi=V*coeff
    check(H@psi-psi*e,0)
    check(np.linalg.norm(psi),1)
    for t in np.linspace(0,pi,17):
        conditional=psi@np.exp(-1j*t*e)
        check(conditional,expm(-1j*t*H)[:,0])
        check(abs(conditional)**2,[comb(d,j)*np.sin(t/2)**(2*j)*np.cos(t/2)**(2*(d-j)) for j in range(d+1)])
    # Two independent histories with common physical time scaled 2:1.
    th=np.linspace(0,pi/2,17)
    p=np.sin(th/2)**2
    check(4*p*(1-p),np.sin(th)**2)
    print("stationary D",d,"phase and shell laws matched")

# Local sign masks: sum over every setting between weak applications.
d=4
H=bare(d).astype(complex)
F=np.eye(d+1,dtype=complex)
F[1:4,1:4]=np.fft.fft(np.eye(3),norm="ortho")
for name,h in [("chain",H),("scrambled",F@H@F.conj().T)]:
    bare2=abs((h@h)[-1,0])**2
    dephased=np.mean([abs((h@np.diag([(-1)**((q>>i)&1) for i in range(5)])@h)[-1,0])**2 for q in range(32)])
    check(dephased,(abs(h)**2@ (abs(h)**2))[-1,0])
    print(name,"two-step raw %.8f masked %.8f"%(bare2,dephased))
# Equal per-link time is incompatible with a global saturated endpoint transfer.
for d in (2,3,5,10,20):
    tau=pi/d
    q=abs(expm(-1j*bare(d)*tau)[1,0])**2
    print("D",d,"first hop at pi/D %.8f supremum %.8f"%(q,(1-1/d)**(d-1)))

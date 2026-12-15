# Agent B independent check of LAW-0179 ring coefficients.
# One particle on a 4-site ring, H(A) = -J sum_e (e^{-i A_e}|b><a| + h.c.), edges 0->1->2->3->0.
import numpy as np
J=1.0
def H(A):
    h=np.zeros((4,4),complex)
    for e in range(4):
        a,b=e,(e+1)%4
        h[b,a]+=-J*np.exp(-1j*A[e]); h[a,b]+=-J*np.exp(1j*A[e])
    return h
# flux stiffness: ground energy vs total flux Phi spread evenly
for Phi in [1e-2,2e-2]:
    E=np.linalg.eigvalsh(H(np.full(4,Phi/4)))[0]
    print("flux",Phi,"(E+2J)/Phi^2",(E+2*J)/Phi**2,"target J/16",J/16)
# current operators j_e = dH/dA_e at A=0, diamagnetic d_e = d2H/dA_e^2
h0=H(np.zeros(4)); w,V=np.linalg.eigh(h0); g=V[:,0]
def dH(e):
    a,b=e,(e+1)%4; j=np.zeros((4,4),complex); d=np.zeros((4,4),complex)
    j[b,a]=1j*J; j[a,b]=-1j*J      # analytic first derivative at A=0
    d[b,a]=J; d[a,b]=J              # analytic second derivative at A=0
    return j,d
js=[dH(e)[0] for e in range(4)]; ds=[dH(e)[1] for e in range(4)]
def K(u,z):
    D=sum(u[e]**2*(g.conj()@ds[e]@g).real for e in range(4))
    M=sum(u[e]*js[e] for e in range(4))
    tot=D
    for n in range(1,4):
        m=abs(V[:,n].conj()@M@g)**2; wn=w[n]-w[0]
        tot-=2*wn*m/(wn**2-z**2)
    return tot
print("gaps",np.round(w-w[0],12))
u=np.array([1,0,-1,0.])   # uniform field along x on a square: (a,b,-a,-b) with a=1,b=0
for z in [1e-3,1e-2]:
    print("z",z,"K/(-z^2)",K(u,z)/(-z**2))
# A's closed form K(z) = J/2 (P0 - z^2 P2/(4J^2-z^2) - z^2 P4/(16J^2-z^2)) applied to u
def Kform(u,z):
    P0=np.ones((4,4))/4
    # gradient space of eigen-spaces: edge gradient B maps site -> edge (head - tail)
    B=np.zeros((4,4))
    for e in range(4): B[e,(e+1)%4]+=1; B[e,e]-=1
    lam,W=np.linalg.eigh(B.T@B)  # site Laplacian eigenvalues 0,2,2,4
    def P(l):
        cols=[B@W[:,i] for i in range(4) if abs(lam[i]-l)<1e-9]
        Q,_=np.linalg.qr(np.array(cols).T); return Q@Q.T
    Km=J/2*(P0-z**2*P(2)/(4*J**2-z**2)-z**2*P(4)/(16*J**2-z**2))
    return u@Km@u
for z in [0.3,1.1,2.7,3.9]:
    print("z",z,"Lehmann",round(K(u,z),12),"closed",round(Kform(u,z),12), "flux-vector",round(K(np.ones(4),z),12),round(Kform(np.ones(4),z),12))
Iface=K(u,1e-3)/(-1e-6)
print("face inertia for u=(1,0,-1,0):",Iface,"; per link (u touches 2 links):",Iface/2,"target 1/(8J)",1/(8*J))
I=4*Iface/2; kappa=2*(J/16)   # 4 faces per edge; energy kappa/2 Phi^2 = J Phi^2/16
print("I",I,"kappa",kappa,"v",np.sqrt(kappa/I),"target J/2")
print("Coulomb -1/(4 pi I r) coefficient",-1/(4*np.pi*I),"= -J/(2 pi)",-J/(2*np.pi))
# neutrality probability for 12 Bernoulli(1/4) corners per vertex at N=1
from math import comb
print("P(12 Bern(1/4)=3)",comb(12,3)*0.25**3*0.75**9)

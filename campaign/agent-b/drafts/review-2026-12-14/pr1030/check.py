# Agent B check of LAW-0484 (#1030)
import numpy as np
from scipy.stats import binom
from scipy.linalg import qr
rng=np.random.default_rng(7)
d=3
# symmetric pair space basis (6-dim) inside C^9
def sym_basis():
    B=[]
    for i in range(3):
        for j in range(i,3):
            v=np.zeros(9,complex); v[3*i+j]+=1; v[3*j+i]+=1; B.append(v/np.linalg.norm(v))
    return np.array(B).T
Q=sym_basis()
W=sum(np.kron(np.eye(3)[i],np.eye(3)[i]) for i in range(3))/np.sqrt(3)
P=np.outer(W,W.conj())
S=Q@Q.conj().T
Ustar=S-2*P
def favg(K):
    Kq=Q.conj().T@K@Q; Uq=Q.conj().T@Ustar@Q
    return (np.trace(Kq.conj().T@Kq).real+abs(np.trace(Uq.conj().T@Kq))**2)/42
print("identity pulse F =",favg(S),"11/21 =",11/21)
best=0
for trial in range(4000):
    m=rng.integers(3,12)
    A=rng.normal(size=(m,3))+1j*rng.normal(size=(m,3)); V,_=np.linalg.qr(A)   # isometry C^3->C^m
    vs=V.conj()           # rows v_s = V^dagger|s>
    z=np.exp(1j*rng.uniform(0,2*np.pi,m))
    K=S.copy()
    for s in range(m):
        vv=np.kron(vs[s],vs[s]); K+= (z[s]-1)*np.outer(vv,vv.conj())
    best=max(best,favg(K))
print("random frozen pulses, max F found:",round(best,6),"(bound 0.523810)")
# 44/64 test
p=11/21; print("P(X>=44 | n=64, p=11/21) =",binom.sf(43,64,p))
# memory-dimension bound
def Dmin(M,h,f):
    t=h+(M-1)*f; return 1+(M-1)**2*(h-f)**2/(t*(M-t))
print("perfect access M=4,8:",Dmin(4,1,0),Dmin(8,1,0),"; noisy M=8 h=.9 f=.02:",round(Dmin(8,.9,.02),3))
# Sagnac mapping (Gaussian envelope V=exp(-x^2/2), x = S/l^2)
for S_,V_ in ((27.5,.992),(27.5,.98542),(55,.98542)):
    x=np.sqrt(-2*np.log(V_)); print(f"S={S_} m^2 V={V_}: l = {np.sqrt(S_/x):.2f} m")

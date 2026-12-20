# Agent B independent checks for LAW-0359 (#760)
import numpy as np
rng=np.random.default_rng(359)
print("1. Return relation B = (dP + dM - dL)/(2 dP) in random reciprocal three-port networks")
def sym_unitary(n):
    Z=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/np.sqrt(2)
    Q,R=np.linalg.qr(Z); U=Q*(np.diag(R)/abs(np.diag(R)))
    return U@U.T              # symmetric (reciprocal) and unitary
worst=0
for _ in range(10000):
    S=sym_unitary(3); T=abs(S)**2
    dP,dL,dM=1-T[0,0],1-T[1,1],1-T[2,2]
    B=(dP+dM-dL)/(2*dP); worst=max(worst,abs(B-T[0,2]/dP))
print("  max error over 10,000 random symmetric unitary networks:",worst)
print("2. It is classical: the same holds for a lossless reciprocal microwave or optical 3-port;")
print("   only reciprocity, closure of the three modes and flux bookkeeping enter.")
worst=0
for _ in range(10000):
    A=rng.random((3,3)); A=(A+A.T)/2           # symmetric transfer probabilities
    np.fill_diagonal(A,0)
    dP,dL,dM=A[0].sum(),A[1].sum(),A[2].sum()
    worst=max(worst,abs((dP+dM-dL)/(2*dP)-A[0,2]/dP))
print("   holds for any symmetric non-negative transfer matrix (no unitarity, no phases):",worst<1e-12)
print("3. A fourth unmeasured port breaks it")
errs=[]
for _ in range(10000):
    S=sym_unitary(4); T=abs(S)**2
    dP,dL,dM=1-T[0,0],1-T[1,1],1-T[2,2]
    errs.append(abs((dP+dM-dL)/(2*dP)-T[0,2]/dP))
print("   median and 90th percentile error with a hidden fourth port:",round(float(np.median(errs)),3),round(float(np.percentile(errs,90)),3))
